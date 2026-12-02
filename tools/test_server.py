"""Kiểm thử máy chủ HTTP: python tools/test_server.py

Chạy một máy chủ thật trên cổng riêng với thư mục dữ liệu tạm, rồi gửi yêu cầu tới nó.
"""

import http.client
import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import time
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class Server:
    def __init__(self, data_dir):
        self.port = free_port()
        self.proc = subprocess.Popen(
            [sys.executable, os.path.join(ROOT, "server.py"), "--no-browser",
             "--port", str(self.port), "--data-dir", data_dir],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(100):
            try:
                self.get("/api/health")
                return
            except OSError:
                time.sleep(0.1)
        raise RuntimeError("máy chủ không khởi động được")

    def conn(self):
        return http.client.HTTPConnection("127.0.0.1", self.port, timeout=15)

    def get(self, path):
        c = self.conn()
        c.request("GET", path)
        r = c.getresponse()
        body = r.read()
        c.close()
        return r.status, body

    def token(self):
        _status, body = self.get("/")
        return re.search(r'name="tdtt-token" content="([^"]+)"', body.decode("utf-8")).group(1)

    def post(self, path, obj, token, conn=None):
        c = conn or self.conn()
        c.request("POST", path, json.dumps(obj).encode("utf-8"),
                  {"Content-Type": "application/json", "X-TDTT-Token": token})
        r = c.getresponse()
        body = r.read()
        if conn is None:
            c.close()
        return r.status, json.loads(body)

    def stop(self):
        self.proc.terminate()
        self.proc.wait(timeout=10)


class ServerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix="tdtt_test_", ignore_cleanup_errors=True)
        cls.srv = Server(cls.tmp.name)
        cls.tok = cls.srv.token()

    @classmethod
    def tearDownClass(cls):
        cls.srv.stop()
        cls.tmp.cleanup()

    def test_rejected_post_does_not_poison_the_connection(self):
        # Lỗi đã gặp: máy chủ từ chối POST mà không đọc phần thân, nên phần thân bị coi là
        # yêu cầu kế tiếp trên cùng kết nối và trình duyệt nhận trang "400 Bad request syntax".
        c = self.srv.conn()
        status, body = self.srv.post("/api/progress", {"v": 1, "note": "x" * 5000}, "ma-phien-cu", conn=c)
        self.assertEqual(status, 403)
        self.assertIn("error", body)
        c.request("GET", "/")
        r = c.getresponse()
        page = r.read().decode("utf-8")
        c.close()
        self.assertEqual(r.status, 200)
        self.assertIn("<title>", page)

    def test_oversized_post_closes_the_connection(self):
        c = self.srv.conn()
        c.putrequest("POST", "/api/progress")
        c.putheader("Content-Type", "application/json")
        c.putheader("X-TDTT-Token", self.tok)
        c.putheader("Content-Length", str(50 * 1024 * 1024))
        c.endheaders()
        r = c.getresponse()
        r.read()
        self.assertEqual(r.status, 413)
        self.assertEqual(r.getheader("Connection"), "close")
        c.close()
        self.assertEqual(self.srv.get("/api/health")[0], 200)

    def test_progress_round_trip_keeps_vietnamese_text(self):
        data = {"v": 1, "ex": {"d01-e01": {"code": 'print("Đổi tổng số giây")\n'}}}
        self.assertEqual(self.srv.post("/api/progress", data, self.tok)[0], 200)
        status, body = self.srv.get("/api/progress")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body), data)

    def test_run_and_grade(self):
        status, res = self.srv.post("/api/run", {"code": "print(input()[::-1])", "stdin": "abc\n"}, self.tok)
        self.assertEqual((status, res["stdout"]), (200, "cba\n"))
        code = "def la_nam_nhuan(nam):\n    return (nam % 4 == 0 and nam % 100 != 0) or nam % 400 == 0\n"
        status, res = self.srv.post("/api/grade", {"id": "d01-e02", "code": code}, self.tok)
        self.assertEqual(status, 200)
        self.assertTrue(res["ok"], res)

    def test_rong_problems_are_served_and_graded(self):
        # Bộ "Bí kíp luyện rồng" có trong nội dung gửi cho trình duyệt và chấm được theo id.
        status, body = self.srv.get("/api/content")
        self.assertEqual(status, 200)
        rong = json.loads(body)["content"]["rong"]
        self.assertTrue(rong["parts"])
        if not rong["problems"]:
            self.skipTest("chưa có bài trong content/rong/")
        ex = rong["problems"][0]
        status, res = self.srv.post("/api/grade", {"id": ex["id"], "code": ex["solution"]}, self.tok)
        self.assertEqual(status, 200)
        self.assertTrue(res["ok"], res)
        status, res = self.srv.post("/api/grade", {"id": ex["id"], "code": "print(0)\n"}, self.tok)
        self.assertFalse(res["ok"])

    def test_generated_questions_differ_by_seed_and_are_reproducible(self):
        def fetch(seed):
            status, body = self.srv.get("/api/generate?topic=expr&n=6&seed=" + seed)
            self.assertEqual(status, 200)
            return json.loads(body)["questions"]
        first, again, other = fetch("a1"), fetch("a1"), fetch("b2")
        self.assertEqual(len(first), 6)
        self.assertEqual(first, again, "cùng seed phải cho cùng câu hỏi")
        self.assertNotEqual([q["code"] for q in first], [q["code"] for q in other], "seed khác phải cho câu khác")
        for q in first:
            self.assertTrue(q["generated"])
            self.assertEqual(len(q["options"]), 4)
            self.assertIn(q["level"], (1, 2, 3))
        levels = [q["level"] for q in first]
        self.assertEqual(levels, sorted(levels), "câu sinh ra xếp từ dễ đến khó")
        status, body = self.srv.get("/api/generate?topic=khong-co&n=5&seed=x")
        self.assertEqual((status, json.loads(body)["questions"]), (200, []))
        # Câu kiểm tra nhanh của một mục lý thuyết chỉ lấy từ mẫu được chỉ định.
        for seed in ("s1", "s2", "s3"):
            status, body = self.srv.get("/api/generate?topic=loop&n=1&only=gen_sua_tai_cho&seed=" + seed)
            got = json.loads(body)["questions"]
            self.assertEqual((status, len(got), got[0]["template"]), (200, 1, "gen_sua_tai_cho"))
        status, body = self.srv.get("/api/generate?topic=loop&n=1&only=khong_co&seed=x")
        self.assertEqual(json.loads(body)["questions"], [])

    def test_foreign_origin_and_host_are_refused(self):
        c = self.srv.conn()
        c.request("POST", "/api/run", b'{"code": "print(1)"}',
                  {"Content-Type": "application/json", "X-TDTT-Token": self.tok, "Origin": "http://evil.example"})
        self.assertEqual(c.getresponse().status, 403)
        c.close()
        c = self.srv.conn()
        c.request("GET", "/", headers={"Host": "evil.example"})
        self.assertEqual(c.getresponse().status, 403)
        c.close()

    def test_static_path_cannot_escape(self):
        self.assertEqual(self.srv.get("/static/..%2Fserver.py")[0], 404)

    def test_second_start_reuses_the_running_server(self):
        # Chạy lại khi đã có bản đang chạy: không mở thêm cổng mới, chỉ báo địa chỉ bản cũ.
        out = cli(self.tmp.name, "--no-browser", "--port", str(free_port()))
        self.assertEqual(out.returncode, 0, out.stdout)
        self.assertIn("127.0.0.1:%d" % self.srv.port, out.stdout)


def cli(data_dir, *args):
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    return subprocess.run([sys.executable, os.path.join(ROOT, "server.py"), "--data-dir", data_dir, *args],
                          capture_output=True, text=True, encoding="utf-8", timeout=40, env=env)


class LifecycleTest(unittest.TestCase):
    def test_background_status_stop_and_token_persistence(self):
        with tempfile.TemporaryDirectory(prefix="tdtt_test_", ignore_cleanup_errors=True) as data:
            self.assertEqual(cli(data, "--status").returncode, 1, "ban đầu chưa có máy chủ")
            port = free_port()
            try:
                started = cli(data, "--background", "--no-browser", "--port", str(port))
                self.assertEqual(started.returncode, 0, started.stdout + started.stderr)
                self.assertIn("chạy nền", started.stdout)

                # Lệnh --background đã thoát mà máy chủ vẫn sống: nó không phụ thuộc cửa sổ gọi nó.
                c = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
                c.request("GET", "/")
                page = c.getresponse().read().decode("utf-8")
                c.close()
                token1 = re.search(r'name="tdtt-token" content="([^"]+)"', page).group(1)

                status = cli(data, "--status")
                self.assertEqual(status.returncode, 0)
                self.assertIn(str(port), status.stdout)

                stopped = cli(data, "--stop")
                self.assertEqual(stopped.returncode, 0, stopped.stdout)
                self.assertEqual(cli(data, "--status").returncode, 1)
                self.assertFalse(os.path.exists(os.path.join(data, "server.json")), "tệp trạng thái đã được dọn")

                # Khởi động lại: tab đang mở vẫn dùng được vì mã phiên không đổi.
                again = cli(data, "--background", "--no-browser", "--port", str(port))
                self.assertEqual(again.returncode, 0, again.stdout + again.stderr)
                c = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
                c.request("GET", "/")
                page = c.getresponse().read().decode("utf-8")
                c.close()
                self.assertEqual(re.search(r'name="tdtt-token" content="([^"]+)"', page).group(1), token1)
            finally:
                cli(data, "--stop")


if __name__ == "__main__":
    unittest.main(verbosity=1)
