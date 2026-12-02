"""Chạy bài làm của người học trong một tiến trình riêng.

Tệp này được sao chép vào thư mục tạm rồi chạy bằng:

    python -X utf8 _runner.py

Thư mục làm việc chứa:
    main.py      bài làm
    _spec.json   {"mode": "script"} hoặc {"mode": "tests", "kind": ..., "tests": [...]}

Chế độ "script": chạy main.py như một chương trình, stdin/stdout nối thẳng ra ngoài.
Chế độ "tests":  chạy từng ca kiểm thử, mỗi kết quả in ra một dòng JSON có tiền tố MARK.
"""

import io
import json
import math
import sys
import traceback

USER_FILE = "main.py"
MARK = "\x1e@@KQ@@"
OUT_LIMIT = 20000

REAL_OUT = sys.stdout
REAL_ERR = sys.stderr


class OutputLimit(BaseException):
    """Bài làm in ra quá nhiều, gần như chắc chắn là lặp vô hạn."""


class LimitedBuffer(io.StringIO):
    def __init__(self, limit=OUT_LIMIT):
        super().__init__()
        self._limit = limit

    def write(self, s):
        if self.tell() + len(s) > self._limit:
            super().write(s[: max(0, self._limit - self.tell())])
            raise OutputLimit()
        return super().write(s)


class LimitedStream:
    """Bọc stdout thật, dừng chương trình khi in vượt quá giới hạn."""

    def __init__(self, stream, limit=OUT_LIMIT):
        self._stream = stream
        self._limit = limit
        self._count = 0
        self.encoding = "utf-8"

    def write(self, s):
        room = self._limit - self._count
        if len(s) > room:
            self._stream.write(s[: max(0, room)])
            self._stream.flush()
            raise OutputLimit()
        self._count += len(s)
        return self._stream.write(s)

    def flush(self):
        self._stream.flush()

    def isatty(self):
        return False


def format_error(exc):
    """Traceback rút gọn: chỉ giữ các khung thuộc bài làm của người học."""
    if isinstance(exc, OutputLimit):
        return "Đã dừng: chương trình in ra quá nhiều (có thể đang lặp vô hạn)."
    if isinstance(exc, SyntaxError) and exc.filename in (USER_FILE, "<test>"):
        line = (exc.text or "").rstrip("\n")
        out = ['  Dòng %s' % exc.lineno]
        if line:
            out.append("    " + line.strip())
        out.append("%s: %s" % (type(exc).__name__, exc.msg))
        return "\n".join(out)
    if isinstance(exc, RecursionError):
        frames = [f for f in traceback.extract_tb(exc.__traceback__) if f.filename == USER_FILE]
        where = ""
        if frames:
            f = frames[-1]
            where = "  Dòng %s, trong %s\n    %s\n" % (f.lineno, f.name, (f.line or "").strip())
        return where + "RecursionError: %s" % exc
    frames = [f for f in traceback.extract_tb(exc.__traceback__) if f.filename == USER_FILE]
    out = []
    for f in frames[-6:]:
        name = "" if f.name == "<module>" else ", trong %s" % f.name
        out.append("  Dòng %s%s" % (f.lineno, name))
        if f.line:
            out.append("    " + f.line.strip())
    msg = str(exc)
    out.append(type(exc).__name__ + (": " + msg if msg else ""))
    return "\n".join(out)


def emit(obj):
    REAL_OUT.write(MARK + json.dumps(obj, ensure_ascii=False) + "\n")
    REAL_OUT.flush()


def short(value, limit=300):
    try:
        if isinstance(value, set) and value:
            # In set theo thứ tự tăng dần để "mong đợi" và "nhận được" dễ so bằng mắt.
            try:
                text = "{" + ", ".join(repr(x) for x in sorted(value)) + "}"
            except TypeError:
                text = repr(value)
        else:
            text = repr(value)
    except Exception as exc:  # __repr__ của người học có thể lỗi
        text = "<không in được: %s>" % type(exc).__name__
    return text if len(text) <= limit else text[: limit - 3] + "..."


def norm_out(text):
    """So sánh output: bỏ khoảng trắng cuối dòng và các dòng trống ở cuối."""
    lines = [ln.rstrip() for ln in text.replace("\r\n", "\n").split("\n")]
    while lines and lines[-1] == "":
        lines.pop()
    return "\n".join(lines)


def same(got, exp):
    """So sánh giá trị: số thực so gần đúng, bool không lẫn với số, cấu trúc so đệ quy."""
    if isinstance(exp, bool) or isinstance(got, bool):
        return type(got) is type(exp) and got == exp
    if isinstance(exp, (int, float)) and isinstance(got, (int, float)):
        if isinstance(exp, float) or isinstance(got, float):
            return math.isclose(got, exp, rel_tol=1e-9, abs_tol=1e-9)
        return got == exp
    if isinstance(exp, (list, tuple)):
        return (type(got) is type(exp) and len(got) == len(exp)
                and all(same(a, b) for a, b in zip(got, exp)))
    if isinstance(exp, dict):
        if not isinstance(got, dict) or set(got.keys()) != set(exp.keys()):
            return False
        return all(same(got[k], exp[k]) for k in exp)
    try:
        return type(got) is type(exp) and bool(got == exp)
    except Exception:
        return False


def write_files(files):
    for name, content in (files or {}).items():
        with open(name, "w", encoding="utf-8", newline="") as fh:
            fh.write(content)


def run_script(src):
    sys.stdout = LimitedStream(REAL_OUT)
    sys.argv = [USER_FILE]
    env = {"__name__": "__main__", "__file__": USER_FILE}
    try:
        exec(compile(src, USER_FILE, "exec"), env)
    except SystemExit:
        pass
    except BaseException as exc:  # noqa: BLE001 - cần bắt mọi thứ để báo lại cho người học
        try:
            sys.stdout.flush()
        except BaseException:
            pass
        REAL_ERR.write(format_error(exc) + "\n")
        REAL_ERR.flush()
        sys.exit(1)
    sys.stdout.flush()


def run_function_test(test, base_env):
    """Một ca thử cho bài dạng hàm/lớp. Trả về dict kết quả."""
    env = dict(base_env)
    res = {"ok": False}
    buf = LimitedBuffer()
    sys.stdout = buf
    sys.stdin = io.StringIO(test.get("stdin", ""))
    write_files(test.get("files"))
    try:
        if test.get("setup"):
            exec(compile(test["setup"], "<test>", "exec"), env)
        if "raises" in test:
            want = test["raises"]
            try:
                eval(compile(test["call"], "<test>", "eval"), env)
            except Exception as exc:  # noqa: BLE001
                names = [c.__name__ for c in type(exc).__mro__]
                res["ok"] = want in names
                res["got"] = "ngoại lệ " + type(exc).__name__
                if not res["ok"]:
                    res["msg"] = "Mong đợi ngoại lệ %s nhưng nhận được %s." % (want, type(exc).__name__)
            else:
                res["got"] = "không có ngoại lệ"
                res["msg"] = "Mong đợi ngoại lệ %s nhưng hàm chạy bình thường." % want
            res["expect"] = "ngoại lệ " + want
            return res

        got = None
        if test.get("call"):
            got = eval(compile(test["call"], "<test>", "eval"), env)
        if "after" in test:
            got = eval(compile(test["after"], "<test>", "eval"), env)
        ok = True
        if "expect" in test:
            exp = eval(compile(test["expect"], "<test>", "eval"), dict(env))
            res["expect"] = short(exp)
            res["got"] = short(got)
            ok = same(got, exp)
            if not ok and got is None and exp is not None:
                res["msg"] = "Hàm trả về None. Bạn đã dùng return chưa (hay mới chỉ print)?"
        if "stdout" in test:
            printed = buf.getvalue()
            res["out_expect"] = norm_out(test["stdout"])
            res["out"] = norm_out(printed)
            if res["out"] != res["out_expect"]:
                ok = False
                res.setdefault("msg", "Nội dung in ra màn hình chưa khớp.")
        res["ok"] = ok
    except OutputLimit as exc:
        res["err"] = format_error(exc)
    except Exception as exc:  # noqa: BLE001
        res["err"] = format_error(exc)
    finally:
        sys.stdout = REAL_OUT
        printed = buf.getvalue()
        if printed and "out" not in res:
            res["printed"] = printed[:1500]
    return res


def run_stdin_test(test, code):
    """Một ca thử cho bài dạng chương trình: nạp stdin, so sánh stdout."""
    res = {"ok": False, "stdin": test.get("stdin", "")}
    buf = LimitedBuffer()
    sys.stdout = buf
    sys.stdin = io.StringIO(test.get("stdin", ""))
    write_files(test.get("files"))
    try:
        exec(code, {"__name__": "__main__", "__file__": USER_FILE})
    except SystemExit:
        pass
    except EOFError:
        res["err"] = ("EOFError: chương trình gọi input() nhiều lần hơn số dòng dữ liệu của ca thử.\n"
                      "Kiểm tra lại cách đọc dữ liệu (mấy dòng, mỗi dòng mấy giá trị).")
    except OutputLimit as exc:
        res["err"] = format_error(exc)
    except Exception as exc:  # noqa: BLE001
        res["err"] = format_error(exc)
    finally:
        sys.stdout = REAL_OUT
    res["out"] = norm_out(buf.getvalue())
    res["out_expect"] = norm_out(test["stdout"])
    if "err" not in res:
        res["ok"] = res["out"] == res["out_expect"]
        if not res["ok"]:
            if res["out"].split() == res["out_expect"].split():
                res["msg"] = "Giá trị đúng nhưng sai cách trình bày (xuống dòng hoặc khoảng trắng)."
            elif res["out_expect"] and res["out_expect"] in res["out"]:
                res["msg"] = ("Output có thừa nội dung. Đừng in lời nhắc trong input(...) "
                              "và đừng in thêm dòng nào ngoài đề yêu cầu.")
    return res


def run_tests(src, spec):
    try:
        code = compile(src, USER_FILE, "exec")
    except SyntaxError as exc:
        emit({"fatal": format_error(exc)})
        return
    tests = spec.get("tests", [])

    if spec.get("kind") == "stdin":
        for i, test in enumerate(tests):
            res = run_stdin_test(test, code)
            res["i"] = i
            emit(res)
        return

    # Dạng hàm/lớp: nạp bài làm một lần rồi gọi từng ca thử.
    buf = LimitedBuffer()
    sys.stdout = buf
    sys.stdin = io.StringIO("")
    base_env = {"__name__": "bailam", "__file__": USER_FILE}
    try:
        exec(code, base_env)
    except EOFError:
        sys.stdout = REAL_OUT
        emit({"fatal": "EOFError: bài này chấm bằng cách gọi hàm, không có dữ liệu nhập.\n"
                       "Hãy bỏ các lệnh input() nằm ngoài hàm."})
        return
    except BaseException as exc:  # noqa: BLE001
        sys.stdout = REAL_OUT
        emit({"fatal": format_error(exc)})
        return
    sys.stdout = REAL_OUT

    for i, test in enumerate(tests):
        res = run_function_test(test, base_env)
        res["i"] = i
        emit(res)


def main():
    with open("_spec.json", encoding="utf-8") as fh:
        spec = json.load(fh)
    with open(USER_FILE, encoding="utf-8") as fh:
        src = fh.read()
    if spec.get("mode") == "tests":
        run_tests(src, spec)
    else:
        write_files(spec.get("files"))
        run_script(src)


if __name__ == "__main__":
    main()
