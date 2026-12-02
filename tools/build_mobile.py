"""Đóng gói trang ôn tập thành app Android chạy ngoại tuyến (Capacitor + Pyodide).

    python tools/build_mobile.py              chỉ dựng mobile/www (để thử trong Chrome)
    python tools/build_mobile.py --apk        dựng mobile/www rồi build tệp APK
    python tools/build_mobile.py --apk --install   build xong cài luôn qua USB (adb)
    python tools/build_mobile.py --no-seed    không đóng gói kèm tiến độ hiện tại

Bản Android không có máy chủ: nội dung được xuất sẵn thành JSON, câu hỏi số liệu ngẫu nhiên được sinh
sẵn thành một kho lớn, còn chạy và chấm code dùng Python chạy trong app (Pyodide, xem mobile/src/py.js).
Trang trên máy tính (server.py, static/) không bị ảnh hưởng.

Cần: Node.js (đã chạy `npm install` trong mobile/), JDK 21, Android SDK. Đường dẫn mặc định:
  JAVA_HOME         C:\\Program Files\\OpenJDK\\jdk-21
  ANDROID_HOME      E:\\Android\\Sdk
  GRADLE_USER_HOME  E:\\Android\\gradle-home
(đặt biến môi trường cùng tên để đổi).
"""

import argparse
import datetime
import json
import os
import random
import re
import shutil
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOBILE = os.path.join(ROOT, "mobile")
WWW = os.path.join(MOBILE, "www")
SRC = os.path.join(MOBILE, "src")
ANDROID = os.path.join(MOBILE, "android")
DIST = os.path.join(MOBILE, "dist")
APK_NAME = "tu-duy-tinh-toan.apk"

sys.path.insert(0, os.path.join(ROOT, "app"))
import content_loader  # noqa: E402
import qgen  # noqa: E402

PYODIDE_FILES = ("pyodide.js", "pyodide.asm.js", "pyodide.asm.wasm", "python_stdlib.zip", "pyodide-lock.json")
POOL_PER_TEMPLATE = 40      # số biến thể sinh sẵn cho mỗi mẫu câu hỏi
POOL_SEEDS = 160            # số hạt giống thử tối đa cho mỗi mẫu

ENV_DEFAULTS = {
    "JAVA_HOME": r"C:\Program Files\OpenJDK\jdk-21",
    "ANDROID_HOME": r"E:\Android\Sdk",
    "GRADLE_USER_HOME": r"E:\Android\gradle-home",
}


def say(msg):
    print(msg, flush=True)


def write_json(path, data):
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(data, fh, ensure_ascii=False, separators=(",", ":"))
    return os.path.getsize(path)


# ---- mobile/www -----------------------------------------------------------------------

def build_pool():
    """Kho câu hỏi số liệu ngẫu nhiên: chủ đề -> tên mẫu -> các biến thể khác nhau."""
    pool, total, weak = {}, 0, []
    for topic, fns in content_loader.GENERATORS.items():
        pool[topic] = {}
        for fn in fns:
            seen, items = set(), []
            for seed in range(POOL_SEEDS):
                if len(items) >= POOL_PER_TEMPLATE:
                    break
                try:
                    q = qgen.build(topic, fn, random.Random("%s|%s|%d" % (topic, fn.__name__, seed)).randrange(10 ** 9))
                except Exception:  # noqa: BLE001 - mẫu nào hỏng với hạt giống này thì bỏ qua, như qgen.generate
                    continue
                key = (q["q"], q.get("code", ""))
                if key in seen:
                    continue
                seen.add(key)
                items.append(q)
            if len(items) < 8:
                weak.append("%s.%s (%d)" % (topic, fn.__name__, len(items)))
            pool[topic][fn.__name__] = items
            total += len(items)
    return pool, total, weak


def build_www(seed_progress):
    started = time.time()
    if os.path.isdir(WWW):
        shutil.rmtree(WWW)
    os.makedirs(WWW)

    # Giao diện: chép nguyên static/, thêm các tệp chỉ dành cho bản Android.
    shutil.copytree(os.path.join(ROOT, "static"), os.path.join(WWW, "static"))
    for name in ("offline.js", "py.js", "pyworker.js"):
        shutil.copy2(os.path.join(SRC, name), os.path.join(WWW, "static", "js", name))
    shutil.copy2(os.path.join(SRC, "mobile.css"), os.path.join(WWW, "static", "css", "mobile.css"))

    with open(os.path.join(ROOT, "static", "index.html"), encoding="utf-8") as fh:
        html = fh.read()
    html = html.replace("__TOKEN__", "offline")
    if '<link rel="stylesheet" href="/static/css/motion.css">' not in html:
        raise SystemExit("Không tìm thấy chỗ chèn mobile.css trong static/index.html")
    html = html.replace('<link rel="stylesheet" href="/static/css/motion.css">',
                        '<link rel="stylesheet" href="/static/css/motion.css">\n'
                        '  <link rel="stylesheet" href="/static/css/mobile.css">')
    with open(os.path.join(WWW, "index.html"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(html)

    # Nội dung khóa học, xuất đúng như máy chủ gửi cho trình duyệt.
    data = content_loader.load_all()
    size = write_json(os.path.join(WWW, "content.json"), data)
    lessons = sum(1 for d in data["days"] if d["type"] == "lesson" and not d.get("missing"))
    say("  nội dung: %d ngày học, %d bài Luyện rồng, %.1f MB" % (lessons, len(data["rong"]["problems"]), size / 1e6))

    pool, total, weak = build_pool()
    size = write_json(os.path.join(WWW, "gen-pool.json"), pool)
    say("  kho câu sinh sẵn: %d câu từ %d mẫu, %.1f MB" % (total, sum(len(v) for v in pool.values()), size / 1e6))
    if weak:
        say("  cảnh báo, mẫu có ít biến thể: " + ", ".join(weak))

    # Bộ chạy bài: dùng nguyên tệp của máy chủ để kết quả chấm giống hệt nhau.
    os.makedirs(os.path.join(WWW, "py"))
    shutil.copy2(os.path.join(ROOT, "app", "sandbox_runner.py"), os.path.join(WWW, "py", "sandbox_runner.py"))

    pyo_src = os.path.join(MOBILE, "node_modules", "pyodide")
    if not os.path.isdir(pyo_src):
        raise SystemExit("Chưa có Pyodide. Chạy `npm install` trong thư mục mobile/ trước.")
    os.makedirs(os.path.join(WWW, "pyodide"))
    for name in PYODIDE_FILES:
        shutil.copy2(os.path.join(pyo_src, name), os.path.join(WWW, "pyodide", name))

    progress = os.path.join(ROOT, "data", "progress.json")
    if seed_progress and os.path.exists(progress):
        shutil.copy2(progress, os.path.join(WWW, "seed-progress.json"))
        say("  kèm tiến độ hiện tại làm điểm xuất phát (chỉ dùng khi app chưa có tiến độ)")

    total_size = sum(os.path.getsize(os.path.join(b, f)) for b, _d, fs in os.walk(WWW) for f in fs)
    say("Đã dựng mobile/www: %.1f MB, %.0f giây" % (total_size / 1e6, time.time() - started))


# ---- Android -------------------------------------------------------------------------

def tool_env():
    env = dict(os.environ)
    for key, value in ENV_DEFAULTS.items():
        env.setdefault(key, value)
    env["ANDROID_SDK_ROOT"] = env["ANDROID_HOME"]
    env["PATH"] = os.path.join(env["JAVA_HOME"], "bin") + os.pathsep + env["PATH"]
    return env


def run(cmd, cwd, env, quiet=False):
    say("  > " + " ".join(cmd))
    proc = subprocess.run(cmd, cwd=cwd, env=env, shell=(os.name == "nt"),
                          stdout=subprocess.PIPE if quiet else None, stderr=subprocess.STDOUT if quiet else None,
                          text=True, encoding="utf-8", errors="replace")
    if proc.returncode != 0:
        if quiet and proc.stdout:
            print(proc.stdout[-6000:])
        raise SystemExit("Lệnh thất bại (mã %d): %s" % (proc.returncode, " ".join(cmd)))
    return proc.stdout


def write_text(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


ICON_BG = "#2d5be3"
# Biểu tượng của trang (static/favicon.svg): hai dấu ngoặc nhọn và một dấu gạch chéo, nét trắng.
ICON_STROKES = [((11, 10), (6, 16), (11, 22)), ((21, 10), (26, 16), (21, 22)), ((18, 8), (14, 24))]

ADAPTIVE_ICON = """<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/ic_launcher_background"/>
    <foreground android:drawable="@drawable/ic_launcher_fg"/>
    <monochrome android:drawable="@drawable/ic_launcher_fg"/>
</adaptive-icon>
"""


def icon_vector():
    """Lớp trước của biểu tượng thích ứng (108dp, phần nhìn thấy chắc chắn là vòng tròn 66dp ở giữa)."""
    scale, shift = 2.3, 54 - 16 * 2.3
    paths = []
    for stroke in ICON_STROKES:
        d = "M%g,%g " % stroke[0] + " ".join("L%g,%g" % p for p in stroke[1:])
        paths.append('        <path android:pathData="%s" android:strokeColor="#FFFFFF" android:strokeWidth="2.4"\n'
                     '              android:strokeLineCap="round" android:strokeLineJoin="round"/>' % d)
    return ('<?xml version="1.0" encoding="utf-8"?>\n'
            '<vector xmlns:android="http://schemas.android.com/apk/res/android"\n'
            '    android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">\n'
            '    <group android:scaleX="%g" android:scaleY="%g" android:translateX="%g" android:translateY="%g">\n%s\n'
            '    </group>\n</vector>\n') % (scale, scale, shift, shift, "\n".join(paths))


def icon_png(size, rounded):
    """Biểu tượng kiểu cũ cho Android 7 (không hỗ trợ biểu tượng thích ứng), vẽ bằng Pillow."""
    from PIL import Image, ImageDraw
    k = 4                                   # vẽ to gấp 4 rồi thu nhỏ để nét mịn
    big = size * k
    img = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    pad = big * 0.04
    if rounded:
        d.ellipse([pad, pad, big - pad, big - pad], fill=ICON_BG)
    else:
        d.rounded_rectangle([pad, pad, big - pad, big - pad], radius=big * 0.2, fill=ICON_BG)
    unit = (big - 2 * pad) / 32 * 0.9
    off = big / 2 - 16 * unit
    width = max(1, round(2.4 * unit))
    for stroke in ICON_STROKES:
        pts = [(off + x * unit, off + y * unit) for x, y in stroke]
        d.line(pts, fill="white", width=width, joint="curve")
        for x, y in (pts[0], pts[-1]):
            r = width / 2
            d.ellipse([x - r, y - r, x + r, y + r], fill="white")
    return img.resize((size, size), Image.LANCZOS)


def customize_android():
    """Biểu tượng, màn hình chờ, tên phiên bản: ghi đè các tệp mẫu của Capacitor sau mỗi lần `cap add`."""
    res = os.path.join(ANDROID, "app", "src", "main", "res")
    write_text(os.path.join(res, "values", "ic_launcher_background.xml"),
               '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'
               '    <color name="ic_launcher_background">%s</color>\n</resources>\n' % ICON_BG)
    write_text(os.path.join(res, "drawable", "ic_launcher_fg.xml"), icon_vector())
    for name in ("ic_launcher.xml", "ic_launcher_round.xml"):
        write_text(os.path.join(res, "mipmap-anydpi-v26", name), ADAPTIVE_ICON)
    for density, px in (("mdpi", 48), ("hdpi", 72), ("xhdpi", 96), ("xxhdpi", 144), ("xxxhdpi", 192)):
        folder = os.path.join(res, "mipmap-" + density)
        os.makedirs(folder, exist_ok=True)
        icon_png(px, False).save(os.path.join(folder, "ic_launcher.png"))
        icon_png(px, True).save(os.path.join(folder, "ic_launcher_round.png"))
        fg = os.path.join(folder, "ic_launcher_foreground.png")
        if os.path.exists(fg):
            os.remove(fg)          # lớp trước giờ là hình vector ic_launcher_fg

    # Màn hình chờ: nền trùng màu trang thay cho logo Capacitor.
    for base, dirs, files in os.walk(res):
        for f in files:
            if f.startswith("splash.") and f.endswith(".png"):
                os.remove(os.path.join(base, f))
    write_text(os.path.join(res, "drawable", "splash.xml"),
               '<?xml version="1.0" encoding="utf-8"?>\n'
               '<layer-list xmlns:android="http://schemas.android.com/apk/res/android">\n'
               '    <item><color android:color="#f3f5f8"/></item>\n</layer-list>\n')

    # Vẽ tràn dưới thanh trạng thái trên mọi bản Android (Android 15+ đã bắt buộc), để nền trang phủ cả vùng đó;
    # mobile/src/mobile.css chừa chỗ bằng env(safe-area-inset-*).
    app_id = json.load(open(os.path.join(MOBILE, "capacitor.config.json"), encoding="utf-8"))["appId"]
    write_text(os.path.join(ANDROID, "app", "src", "main", "java", *app_id.split("."), "MainActivity.java"),
               "package %s;\n\n"
               "import android.os.Bundle;\n"
               "import androidx.activity.EdgeToEdge;\n"
               "import com.getcapacitor.BridgeActivity;\n\n"
               "public class MainActivity extends BridgeActivity {\n"
               "    @Override\n"
               "    public void onCreate(Bundle savedInstanceState) {\n"
               "        EdgeToEdge.enable(this);\n"
               "        super.onCreate(savedInstanceState);\n"
               "    }\n"
               "}\n" % app_id)

    # Mã phiên bản tăng theo thời gian build, để bản mới luôn cài đè được lên bản cũ.
    gradle = os.path.join(ANDROID, "app", "build.gradle")
    with open(gradle, encoding="utf-8") as fh:
        text = fh.read()
    if "androidx.activity:activity:" not in text:
        text = text.replace('    implementation "androidx.appcompat:appcompat:$androidxAppCompatVersion"\n',
                            '    implementation "androidx.appcompat:appcompat:$androidxAppCompatVersion"\n'
                            '    implementation "androidx.activity:activity:$androidxActivityVersion"\n')
    now = datetime.datetime.now()
    code = int((now - datetime.datetime(2026, 1, 1)).total_seconds() // 60)
    text = re.sub(r"versionCode \d+", "versionCode %d" % code, text)
    text = re.sub(r'versionName "[^"]*"', 'versionName "%s"' % now.strftime("%Y.%m.%d-%H%M"), text)
    write_text(gradle, text)

    props = os.path.join(ANDROID, "gradle.properties")
    with open(props, encoding="utf-8") as fh:
        text = fh.read()
    # Máy ít RAM trống: giới hạn bộ nhớ của Gradle.
    text = re.sub(r"(?m)^org\.gradle\.jvmargs=.*$", "org.gradle.jvmargs=-Xmx1536m -Dfile.encoding=UTF-8", text)
    write_text(props, text)


def build_apk(env, install):
    npx = "npx.cmd" if os.name == "nt" else "npx"
    if not os.path.isdir(ANDROID):
        run([npx, "cap", "add", "android"], MOBILE, env)
    write_text(os.path.join(ANDROID, "local.properties"),
               "sdk.dir=" + env["ANDROID_HOME"].replace("\\", "\\\\").replace(":", "\\:") + "\n")
    run([npx, "cap", "sync", "android"], MOBILE, env)
    customize_android()
    gradlew = os.path.join(ANDROID, "gradlew.bat" if os.name == "nt" else "gradlew")
    run([gradlew, "assembleDebug", "--no-daemon", "--console=plain", "-q"], ANDROID, env)
    built = os.path.join(ANDROID, "app", "build", "outputs", "apk", "debug", "app-debug.apk")
    os.makedirs(DIST, exist_ok=True)
    out = os.path.join(DIST, APK_NAME)
    shutil.copy2(built, out)
    say("Đã build APK: %s (%.1f MB)" % (out, os.path.getsize(out) / 1e6))
    if install:
        adb = os.path.join(env["ANDROID_HOME"], "platform-tools", "adb.exe" if os.name == "nt" else "adb")
        run([adb, "install", "-r", out], MOBILE, env)
        say("Đã cài lên điện thoại.")


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    parser = argparse.ArgumentParser(description="Đóng gói trang ôn tập thành app Android.")
    parser.add_argument("--apk", action="store_true", help="build tệp APK sau khi dựng mobile/www")
    parser.add_argument("--install", action="store_true", help="cài APK lên điện thoại đang cắm USB (adb)")
    parser.add_argument("--no-seed", action="store_true", help="không đóng gói kèm data/progress.json")
    args = parser.parse_args()
    build_www(seed_progress=not args.no_seed)
    if args.apk or args.install:
        build_apk(tool_env(), args.install)


if __name__ == "__main__":
    main()
