"""Máy chủ cục bộ cho trang ôn tập Tư duy tính toán (UET.COM1050).

    python server.py                    mở http://127.0.0.1:8000 trong trình duyệt
    python server.py --background       chạy nền, không cần giữ cửa sổ mở (start.bat dùng cách này)
    python server.py --stop             dừng máy chủ đang chạy (stop.bat)
    python server.py --status           xem máy chủ có đang chạy không
    python server.py --port 9000        dùng cổng khác
    python server.py --no-browser       không tự mở trình duyệt

Mỗi thư mục dữ liệu chỉ có một máy chủ: chạy lại khi đã có bản đang chạy thì mở lại bản đó.

Chỉ dùng thư viện chuẩn. Máy chủ chỉ lắng nghe trên 127.0.0.1 và chỉ nhận yêu cầu
từ chính trang của nó, vì nó có chức năng chạy code Python do người học viết.
"""

import argparse
import datetime
import http.client
import json
import os
import secrets
import shutil
import signal
import subprocess
import sys
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "app"))

import content_loader  # noqa: E402
import grader  # noqa: E402
import qgen  # noqa: E402

STATIC = os.path.join(ROOT, "static")
DATA = os.path.join(ROOT, "data")
PROGRESS = os.path.join(DATA, "progress.json")
BACKUPS = os.path.join(DATA, "backups")

MIME = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "text/javascript; charset=utf-8",
    ".json": "application/json; charset=utf-8",
    ".svg": "image/svg+xml",
    ".png": "image/png",
    ".ico": "image/x-icon",
    ".woff2": "font/woff2",
    ".ttf": "font/ttf",
}

APP_ID = "tdtt"
MAX_BODY = 2 * 1024 * 1024
TOKEN = secrets.token_urlsafe(24)   # main() thay bằng mã phiên đã lưu, xem load_token()


def load_token():
    """Mã phiên được giữ qua các lần khởi động lại.

    Nếu mỗi lần chạy sinh mã mới thì tab đang mở sẵn trong trình duyệt sẽ bị từ chối
    khi lưu tiến độ, cho tới khi người học tải lại trang.
    """
    path = os.path.join(DATA, "session_token")
    try:
        with open(path, encoding="ascii") as fh:
            token = fh.read().strip()
        if len(token) >= 24:
            return token
    except OSError:
        pass
    token = secrets.token_urlsafe(24)
    try:
        with open(path, "w", encoding="ascii") as fh:
            fh.write(token)
    except OSError:
        pass   # không ghi được thì dùng mã tạm cho lần chạy này
    return token


class Content:
    """Nội dung khóa học, tự nạp lại khi tệp trong content/ thay đổi."""

    def __init__(self):
        self.lock = threading.Lock()
        self.mtime = None
        self.payload = None    # JSON đã mã hoá sẵn của toàn bộ nội dung, gửi thẳng cho trình duyệt
        self.index = {}        # id bài tập -> bài tập, dùng khi chấm
        self.lessons = 0
        self.error = None

    def refresh(self):
        """Nạp lại nếu tệp nội dung đã đổi. Chỉ mã hoá JSON một lần cho mỗi lần đổi."""
        with self.lock:
            mtime = content_loader.content_mtime()
            if mtime != self.mtime:
                try:
                    data = content_loader.load_all()
                    self.index = content_loader.index_exercises(data)
                    self.lessons = sum(1 for d in data["days"] if d["type"] == "lesson" and not d.get("missing"))
                    self.payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
                    self.error = None
                except Exception as exc:  # noqa: BLE001 - tệp nội dung hỏng không được làm sập máy chủ
                    self.error = "%s: %s" % (type(exc).__name__, exc)
                    if self.payload is None:
                        raise
                self.mtime = mtime

    def response(self):
        self.refresh()
        warning = json.dumps(self.error, ensure_ascii=False).encode("utf-8")
        return b'{"content":' + self.payload + b',"warning":' + warning + b"}"


CONTENT = Content()
PROGRESS_LOCK = threading.Lock()


def read_progress():
    with PROGRESS_LOCK:
        if not os.path.exists(PROGRESS):
            return {}
        try:
            with open(PROGRESS, encoding="utf-8") as fh:
                data = json.load(fh)
            return data if isinstance(data, dict) else {}
        except (OSError, ValueError):
            return {}


def write_progress(data):
    """Ghi tiến độ an toàn: ghi ra tệp tạm rồi đổi tên; mỗi ngày giữ một bản sao lưu."""
    with PROGRESS_LOCK:
        os.makedirs(BACKUPS, exist_ok=True)
        if os.path.exists(PROGRESS):
            stamp = datetime.date.today().strftime("%Y%m%d")
            backup = os.path.join(BACKUPS, "progress-%s.json" % stamp)
            if not os.path.exists(backup):
                shutil.copyfile(PROGRESS, backup)
                old = sorted(f for f in os.listdir(BACKUPS) if f.startswith("progress-"))
                for name in old[:-14]:
                    os.remove(os.path.join(BACKUPS, name))
        tmp = PROGRESS + ".tmp"
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False)
        os.replace(tmp, PROGRESS)


class Handler(BaseHTTPRequestHandler):
    server_version = "TDTT/1.0"
    protocol_version = "HTTP/1.1"
    # Trình duyệt giữ sẵn vài kết nối rảnh; mỗi kết nối chiếm một luồng. Hết 60 giây không có
    # yêu cầu mới thì đóng để luồng được giải phóng (trình duyệt tự mở lại khi cần).
    timeout = 60

    def log_message(self, fmt, *args):  # im lặng, chỉ in lỗi máy chủ
        if args and str(args[1] if len(args) > 1 else "").startswith("5"):
            sys.stderr.write("%s %s\n" % (self.address_string(), fmt % args))

    # ---- tiện ích -------------------------------------------------------
    def send_bytes(self, body, ctype, status=200, cache="no-store"):
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", cache)
        self.send_header("X-Content-Type-Options", "nosniff")
        if self.close_connection:
            self.send_header("Connection", "close")
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, obj, status=200):
        self.send_bytes(json.dumps(obj, ensure_ascii=False).encode("utf-8"),
                        "application/json; charset=utf-8", status)

    def local_request(self):
        """Chỉ chấp nhận yêu cầu gửi tới đúng địa chỉ cục bộ của máy chủ này."""
        port = self.server.server_address[1]
        allowed = {"127.0.0.1:%d" % port, "localhost:%d" % port}
        if self.headers.get("Host", "") not in allowed:
            return False
        origin = self.headers.get("Origin")
        if origin and origin not in {"http://" + a for a in allowed}:
            return False
        return True

    def read_body(self):
        """Đọc hết phần thân của yêu cầu. Trả về None nếu không đọc được.

        Phải làm việc này TRƯỚC khi quyết định từ chối: kết nối HTTP/1.1 được dùng lại, nên
        phần thân chưa đọc sẽ bị hiểu nhầm thành dòng đầu của yêu cầu kế tiếp (lỗi 400).
        """
        try:
            length = int(self.headers.get("Content-Length", ""))
        except ValueError:
            length = -1
        if length < 0 or length > MAX_BODY:
            self.close_connection = True   # không đọc phần thân thì không được dùng lại kết nối
            return None
        return self.rfile.read(length)

    def parse_json(self, raw):
        if "application/json" not in self.headers.get("Content-Type", ""):
            raise ValueError("Yêu cầu phải là JSON.")
        data = json.loads(raw.decode("utf-8"))
        if not isinstance(data, dict):
            raise ValueError("Dữ liệu không hợp lệ.")
        return data

    # ---- GET ------------------------------------------------------------
    def do_GET(self):
        if not self.local_request():
            return self.send_json({"error": "Từ chối."}, 403)
        path = urlparse(self.path).path
        try:
            if path in ("/", "/index.html"):
                return self.serve_index()
            if path.startswith("/static/"):
                return self.serve_static(path[len("/static/"):])
            if path == "/api/content":
                return self.send_bytes(CONTENT.response(), "application/json; charset=utf-8")
            if path == "/api/progress":
                return self.send_json(read_progress())
            if path == "/api/generate":
                # Câu hỏi sinh tự động: mỗi seed cho một bộ số liệu khác, nên luyện lại không lặp.
                query = parse_qs(urlparse(self.path).query)
                topic = query.get("topic", [""])[0]
                count = max(0, min(40, int(query.get("n", ["6"])[0] or 0)))
                seed = query.get("seed", ["0"])[0][:40]
                only = [name for name in query.get("only", [""])[0].split(",") if name][:10]
                CONTENT.refresh()
                return self.send_json({"questions": qgen.generate(content_loader.GENERATORS, topic, count, seed, only)})
            if path == "/api/health":
                return self.send_json({"ok": True, "app": APP_ID, "pid": os.getpid(),
                                       "python": sys.version.split()[0]})
            if path == "/favicon.ico":
                return self.serve_static("favicon.svg")
            self.send_json({"error": "Không tìm thấy."}, 404)
        except Exception as exc:  # noqa: BLE001
            self.send_json({"error": "%s: %s" % (type(exc).__name__, exc)}, 500)

    def serve_index(self):
        with open(os.path.join(STATIC, "index.html"), encoding="utf-8") as fh:
            html = fh.read().replace("__TOKEN__", TOKEN)
        self.send_bytes(html.encode("utf-8"), MIME[".html"])

    def serve_static(self, rel):
        full = os.path.normpath(os.path.join(STATIC, rel))
        if not full.startswith(STATIC + os.sep) or not os.path.isfile(full):
            return self.send_json({"error": "Không tìm thấy."}, 404)
        ext = os.path.splitext(full)[1].lower()
        ctype = MIME.get(ext, "application/octet-stream")
        # Phông chữ không đổi giữa các lần chạy nên cho trình duyệt giữ lại một ngày; mọi thứ khác luôn tải mới.
        cache = "max-age=86400" if ext in (".woff2", ".ttf") else "no-store"
        with open(full, "rb") as fh:
            self.send_bytes(fh.read(), ctype, cache=cache)

    # ---- POST -----------------------------------------------------------
    def do_POST(self):
        raw = self.read_body()
        if raw is None:
            return self.send_json({"error": "Dữ liệu gửi lên quá lớn hoặc thiếu Content-Length."}, 413)
        if not self.local_request() or self.headers.get("X-TDTT-Token") != TOKEN:
            return self.send_json({"error": "Phiên làm việc không hợp lệ. Hãy tải lại trang."}, 403)
        path = urlparse(self.path).path
        try:
            body = self.parse_json(raw)
            if path == "/api/progress":
                write_progress(body)
                return self.send_json({"ok": True})
            if path == "/api/run":
                code = str(body.get("code", ""))
                return self.send_json(grader.run_code(code, str(body.get("stdin", ""))))
            if path == "/api/shutdown":
                self.close_connection = True
                self.send_json({"ok": True})
                threading.Thread(target=self.server.shutdown, daemon=True).start()
                return None
            if path == "/api/grade":
                CONTENT.refresh()
                ex = CONTENT.index.get(str(body.get("id", "")))
                if ex is None:
                    return self.send_json({"error": "Không tìm thấy bài tập."}, 404)
                return self.send_json(grader.grade(ex, str(body.get("code", ""))))
            self.send_json({"error": "Không tìm thấy."}, 404)
        except ValueError as exc:
            self.send_json({"error": str(exc)}, 400)
        except Exception as exc:  # noqa: BLE001
            self.send_json({"error": "%s: %s" % (type(exc).__name__, exc)}, 500)


def make_server(port, tries=20):
    last = None
    for candidate in range(port, port + tries):
        try:
            return ThreadingHTTPServer(("127.0.0.1", candidate), Handler)
        except OSError as exc:
            last = exc
    raise SystemExit("Không mở được cổng nào từ %d đến %d: %s" % (port, port + tries - 1, last))


# ---- Vòng đời: một bản chạy duy nhất, chạy nền, dừng ------------------------

def state_path():
    return os.path.join(DATA, "server.json")


def local_call(port, path, body=None, timeout=1.5):
    """Gọi thẳng máy chủ trên 127.0.0.1 (không qua proxy). Trả về dict hoặc ném OSError/ValueError."""
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=timeout)
    try:
        if body is None:
            conn.request("GET", path)
        else:
            conn.request("POST", path, json.dumps(body).encode("utf-8"),
                         {"Content-Type": "application/json", "X-TDTT-Token": load_token()})
        return json.loads(conn.getresponse().read().decode("utf-8"))
    finally:
        conn.close()


def running_instance():
    """Thông tin bản đang chạy với cùng thư mục dữ liệu ({"pid", "port"}), hoặc None."""
    try:
        with open(state_path(), encoding="utf-8") as fh:
            state = json.load(fh)
        port = int(state["port"])
    except (OSError, ValueError, KeyError, TypeError):
        return None
    # Máy chủ đang bận (ví dụ vừa thức dậy sau khi máy ngủ) có thể trả lời chậm hơn một lần chờ ngắn.
    # Báo nhầm "không chạy" thì start.bat sẽ mở thêm bản thứ hai ở cổng khác, nên thử lại vài lần trước khi kết luận.
    health = None
    for attempt in range(3):
        try:
            health = local_call(port, "/api/health", timeout=1.5 + attempt * 1.5)
            break
        except ConnectionRefusedError:
            return None          # không có gì nghe ở cổng đó: chắc chắn không chạy, khỏi chờ
        except (OSError, ValueError):
            time.sleep(0.2)
    if not isinstance(health, dict):
        return None
    if health.get("app") == APP_ID and health.get("pid") == state.get("pid"):
        return state
    return None


def url_of(state):
    return "http://127.0.0.1:%d/" % state["port"]


def stop_instance(state):
    """Dừng bản đang chạy: yêu cầu nó tự tắt, quá 5 giây chưa tắt thì kết thúc tiến trình."""
    try:
        local_call(state["port"], "/api/shutdown", {})
    except (OSError, ValueError):
        pass
    for _ in range(50):
        if running_instance() is None:
            return True
        time.sleep(0.1)
    try:
        os.kill(int(state["pid"]), signal.SIGTERM)
    except OSError:
        pass
    time.sleep(0.5)
    return running_instance() is None


def start_background(port):
    """Chạy máy chủ thành tiến trình riêng, không cửa sổ, sống độc lập với cửa sổ đã gọi nó."""
    log_path = os.path.join(DATA, "server.log")
    if os.path.exists(log_path) and os.path.getsize(log_path) > 512 * 1024:
        os.remove(log_path)
    cmd = [sys.executable, os.path.abspath(__file__), "--no-browser", "--port", str(port), "--data-dir", DATA]
    with open(log_path, "a", encoding="utf-8") as log:
        common = dict(stdin=subprocess.DEVNULL, stdout=log, stderr=log, cwd=ROOT, close_fds=True)
        if os.name == "nt":
            flags = subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP
            try:   # tách khỏi nhóm tiến trình của cửa sổ gọi, nếu hệ thống cho phép
                proc = subprocess.Popen(cmd, creationflags=flags | subprocess.CREATE_BREAKAWAY_FROM_JOB, **common)
            except OSError:
                proc = subprocess.Popen(cmd, creationflags=flags, **common)
        else:
            proc = subprocess.Popen(cmd, start_new_session=True, **common)
    for _ in range(150):
        state = running_instance()
        if state:
            return state
        if proc.poll() is not None:
            break
        time.sleep(0.1)
    raise SystemExit("Máy chủ không khởi động được. Xem chi tiết trong " + log_path)


def serve(port, open_browser):
    """Chạy máy chủ trong tiến trình này cho tới khi bị dừng."""
    global TOKEN
    TOKEN = load_token()
    CONTENT.refresh()
    server = make_server(port)
    state = {"pid": os.getpid(), "port": server.server_address[1], "started": datetime.datetime.now().isoformat(timespec="seconds")}
    with open(state_path(), "w", encoding="utf-8") as fh:
        json.dump(state, fh)
    url = url_of(state)
    print("Tư duy tính toán — trang ôn tập")
    print("  Địa chỉ : " + url)
    print("  Nội dung: %d ngày học, %d bài lập trình" % (CONTENT.lessons, len(CONTENT.index)))
    print("  Tiến độ : " + PROGRESS)
    print("Nhấn Ctrl+C để dừng.", flush=True)
    if open_browser:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nĐã dừng.")
    finally:
        server.server_close()
        try:
            with open(state_path(), encoding="utf-8") as fh:
                mine = json.load(fh).get("pid") == os.getpid()
            if mine:
                os.remove(state_path())
        except (OSError, ValueError):
            pass


def main():
    parser = argparse.ArgumentParser(description="Trang ôn tập Tư duy tính toán (chạy cục bộ).")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--no-browser", action="store_true", help="không tự mở trình duyệt")
    parser.add_argument("--data-dir", help="thư mục lưu tiến độ (mặc định: data/ trong project)")
    parser.add_argument("--background", action="store_true",
                        help="chạy nền: không cần giữ cửa sổ này mở; dừng bằng --stop")
    parser.add_argument("--stop", action="store_true", help="dừng máy chủ đang chạy")
    parser.add_argument("--status", action="store_true", help="cho biết máy chủ có đang chạy không")
    args = parser.parse_args()

    global DATA, PROGRESS, BACKUPS
    if args.data_dir:
        DATA = os.path.abspath(args.data_dir)
        PROGRESS = os.path.join(DATA, "progress.json")
        BACKUPS = os.path.join(DATA, "backups")

    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass

    os.makedirs(DATA, exist_ok=True)
    existing = running_instance()

    if args.status:
        print("Đang chạy tại %s (pid %s)." % (url_of(existing), existing["pid"]) if existing else "Máy chủ không chạy.")
        return 0 if existing else 1
    if args.stop:
        if not existing:
            print("Máy chủ không chạy.")
            return 0
        ok = stop_instance(existing)
        print("Đã dừng máy chủ." if ok else "Không dừng được máy chủ (pid %s)." % existing["pid"])
        return 0 if ok else 1

    if existing:
        # Không chạy bản thứ hai trên cổng khác: dùng lại bản đang chạy.
        print("Máy chủ đã chạy sẵn tại " + url_of(existing))
        if not args.no_browser:
            webbrowser.open(url_of(existing))
        return 0

    if args.background:
        state = start_background(args.port)
        print("Máy chủ đang chạy nền tại " + url_of(state))
        print("Có thể đóng cửa sổ này. Dừng máy chủ bằng stop.bat hoặc: python server.py --stop")
        if not args.no_browser:
            webbrowser.open(url_of(state))
        return 0

    serve(args.port, not args.no_browser)
    return 0


if __name__ == "__main__":
    sys.exit(main())
