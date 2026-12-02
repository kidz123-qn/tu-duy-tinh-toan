"""Tiện ích cho các hàm sinh câu hỏi (GENERATORS trong content/bank/<chủ đề>.py).

Một hàm sinh nhận `rng` (random.Random) và trả về một câu trắc nghiệm với số liệu ngẫu nhiên.
Đáp án đúng luôn lấy bằng cách CHẠY THẬT đoạn code qua `run()`, không tự tính tay.
"""

import contextlib
import io
import os
import sys
import tempfile
import threading

EMPTY = "(không in gì)"
_LOCK = threading.Lock()   # run() đổi stdout và thư mục làm việc của cả tiến trình


def _norm(text):
    lines = [ln.rstrip() for ln in text.replace("\r\n", "\n").split("\n")]
    while lines and lines[-1] == "":
        lines.pop()
    return "\n".join(lines)


def run(code, stdin=""):
    """Chạy `code` và trả về nội dung nó in ra.

    Chương trình không in gì -> "(không in gì)". Chương trình ném ngoại lệ -> "Lỗi TênNgoạiLệ".
    Code chạy trong một thư mục tạm nên có thể tạo và đọc tệp tuỳ ý.
    """
    buf = io.StringIO()
    with _LOCK:
        old_cwd, old_stdin = os.getcwd(), sys.stdin
        with tempfile.TemporaryDirectory(prefix="tdtt_gen_", ignore_cleanup_errors=True) as work:
            os.chdir(work)
            sys.stdin = io.StringIO(stdin)
            try:
                with contextlib.redirect_stdout(buf):
                    exec(compile(code, "<gen>", "exec"), {"__name__": "__main__"})
            except Exception as exc:  # noqa: BLE001 - lỗi của đoạn code chính là đáp án cần hỏi
                return "Lỗi " + type(exc).__name__
            finally:
                os.chdir(old_cwd)
                sys.stdin = old_stdin
    return _norm(buf.getvalue()) or EMPTY


def options(correct, wrong):
    """Ghép 4 phương án: phương án đúng đứng đầu, kèm 3 phương án nhiễu khác nhau lấy từ `wrong`.

    `wrong` nên liệt kê dư (5–8 giá trị), xếp phương án nhiễu "hay bị chọn nhầm" lên trước;
    giá trị trùng với đáp án đúng hoặc trùng nhau sẽ tự bị bỏ qua.
    Trả về (options, answer) để gán thẳng vào câu hỏi.
    """
    out = [_norm(str(correct))]
    for item in wrong:
        text = _norm(str(item))
        if text and text not in out:
            out.append(text)
        if len(out) == 4:
            return out, 0
    raise ValueError("không đủ 3 phương án nhiễu khác nhau cho đáp án %r: %r" % (correct, out))
