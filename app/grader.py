"""Chạy và chấm bài lập trình bằng một tiến trình Python riêng, có giới hạn thời gian.

Hai hàm dùng từ bên ngoài:
    run_code(code, stdin)        -> chạy như một chương trình, trả về stdout/stderr
    grade(exercise, code)        -> chạy các ca kiểm thử của một bài tập
"""

import json
import os
import subprocess
import sys
import tempfile
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
RUNNER_SRC = os.path.join(HERE, "sandbox_runner.py")
MARK = "\x1e@@KQ@@"

RUN_TIMEOUT = 5.0
GRADE_TIMEOUT = 6.0
MAX_CODE_CHARS = 60000
MEMORY_LIMIT_MB = 384          # trần bộ nhớ cho mỗi lần chạy bài làm
RUN_SLOTS = threading.BoundedSemaphore(2)   # tối đa 2 bài chạy cùng lúc


def _cap_memory(proc):
    """Giới hạn bộ nhớ của tiến trình chạy bài làm (Windows: Job Object).

    Một vòng lặp lỗi kiểu `while True: ds.append(...)` có thể ngốn hàng GB trong vài giây và làm
    treo máy. Khi chạm trần, bài làm nhận MemoryError thay vì kéo cả hệ thống xuống.
    Trả về handle cần đóng sau khi tiến trình kết thúc, hoặc None nếu không đặt được giới hạn.
    """
    if os.name != "nt":
        return None
    try:
        import ctypes
        from ctypes import wintypes

        class IoCounters(ctypes.Structure):
            _fields_ = [(name, ctypes.c_ulonglong) for name in (
                "ReadOperationCount", "WriteOperationCount", "OtherOperationCount",
                "ReadTransferCount", "WriteTransferCount", "OtherTransferCount")]

        class BasicLimits(ctypes.Structure):
            _fields_ = [("PerProcessUserTimeLimit", ctypes.c_longlong),
                        ("PerJobUserTimeLimit", ctypes.c_longlong),
                        ("LimitFlags", wintypes.DWORD),
                        ("MinimumWorkingSetSize", ctypes.c_size_t),
                        ("MaximumWorkingSetSize", ctypes.c_size_t),
                        ("ActiveProcessLimit", wintypes.DWORD),
                        ("Affinity", ctypes.c_size_t),
                        ("PriorityClass", wintypes.DWORD),
                        ("SchedulingClass", wintypes.DWORD)]

        class ExtendedLimits(ctypes.Structure):
            _fields_ = [("BasicLimitInformation", BasicLimits),
                        ("IoInfo", IoCounters),
                        ("ProcessMemoryLimit", ctypes.c_size_t),
                        ("JobMemoryLimit", ctypes.c_size_t),
                        ("PeakProcessMemoryUsed", ctypes.c_size_t),
                        ("PeakJobMemoryUsed", ctypes.c_size_t)]

        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel32.CreateJobObjectW.restype = wintypes.HANDLE
        kernel32.CreateJobObjectW.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR]
        kernel32.SetInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
        kernel32.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
        kernel32.CloseHandle.argtypes = [wintypes.HANDLE]

        job = kernel32.CreateJobObjectW(None, None)
        if not job:
            return None
        info = ExtendedLimits()
        # PROCESS_MEMORY (0x100): trần cho từng tiến trình. KILL_ON_JOB_CLOSE (0x2000): đóng handle
        # thì mọi tiến trình con cháu còn sót cũng bị dừng, kể cả khi bài làm tự sinh tiến trình.
        info.BasicLimitInformation.LimitFlags = 0x100 | 0x2000
        info.ProcessMemoryLimit = MEMORY_LIMIT_MB * 1024 * 1024
        ok = kernel32.SetInformationJobObject(job, 9, ctypes.byref(info), ctypes.sizeof(info))
        ok = ok and kernel32.AssignProcessToJobObject(job, int(proc._handle))
        if not ok:
            kernel32.CloseHandle(job)
            return None
        return (kernel32, job)
    except Exception:  # noqa: BLE001 - thiếu giới hạn bộ nhớ thì vẫn chạy được, chỉ kém an toàn hơn
        return None


def _release(cap):
    if cap:
        kernel32, job = cap
        kernel32.CloseHandle(job)


def _child_env():
    env = dict(os.environ)
    env["PYTHONIOENCODING"] = "utf-8"
    env["PYTHONUTF8"] = "1"
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    return env


def _launch(code, spec, stdin, timeout):
    """Chạy bài làm trong thư mục tạm. Trả về (stdout, stderr, returncode, timed_out, ms)."""
    with open(RUNNER_SRC, encoding="utf-8") as fh:
        runner = fh.read()
    with RUN_SLOTS, tempfile.TemporaryDirectory(prefix="tdtt_", ignore_cleanup_errors=True) as work:
        for name, text in (("main.py", code), ("_runner.py", runner),
                           ("_spec.json", json.dumps(spec, ensure_ascii=False))):
            with open(os.path.join(work, name), "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
        flags = 0
        if os.name == "nt":
            flags = subprocess.CREATE_NO_WINDOW
        start = time.perf_counter()
        proc = subprocess.Popen(
            [sys.executable, "-X", "utf8", "_runner.py"],
            cwd=work, env=_child_env(), creationflags=flags,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        )
        cap = _cap_memory(proc)
        timed_out = False
        try:
            out, err = proc.communicate((stdin or "").encode("utf-8"), timeout=timeout)
        except subprocess.TimeoutExpired:
            timed_out = True
            proc.kill()
            out, err = proc.communicate()
        finally:
            _release(cap)
        ms = int((time.perf_counter() - start) * 1000)
        return (out.decode("utf-8", "replace").replace("\r\n", "\n"),
                err.decode("utf-8", "replace").replace("\r\n", "\n"),
                proc.returncode, timed_out, ms)


def run_code(code, stdin="", files=None, timeout=RUN_TIMEOUT):
    """Chạy `code` như một chương trình Python."""
    if len(code) > MAX_CODE_CHARS:
        return dict(stdout="", stderr="Bài làm quá dài.", timeout=False, ok=False, ms=0)
    spec = {"mode": "script", "files": files or {}}
    out, err, rc, timed_out, ms = _launch(code, spec, stdin, timeout)
    if timed_out:
        err = (err + "\n" if err else "") + (
            "Quá thời gian (%g giây). Chương trình có thể đang lặp vô hạn "
            "hoặc đang chờ input() mà không có dữ liệu." % timeout)
    elif "EOFError" in err:
        err += "\nGợi ý: chương trình gọi input() nhưng ô Dữ liệu nhập đã hết dòng."
    elif "MemoryError" in err:
        err += ("\nChương trình dùng quá %d MB bộ nhớ. Thường là do một vòng lặp cứ thêm mãi vào "
                "list hoặc chuỗi mà không dừng." % MEMORY_LIMIT_MB)
    elif rc != 0 and not err.strip():
        err = "Chương trình dừng bất thường, có thể do dùng quá %d MB bộ nhớ." % MEMORY_LIMIT_MB
    return dict(stdout=out[:40000], stderr=err.strip("\n")[:8000], timeout=timed_out,
                ok=(rc == 0 and not timed_out), ms=ms)


def describe_test(ex, test):
    """Nhãn ngắn gọn mô tả ca thử để hiển thị cho người học."""
    if test.get("label"):
        return test["label"]
    if ex.get("mode") == "stdin":
        text = test.get("stdin", "").rstrip("\n")
        return "Input:\n" + text if text else "Không có input"
    parts = []
    if test.get("files"):
        parts.append("# tệp có sẵn: " + ", ".join(test["files"]))
    if test.get("setup"):
        parts.append(test["setup"].strip())
    if test.get("call"):
        parts.append(test["call"].strip())
    if test.get("after"):
        parts.append("→ kiểm tra: " + test["after"].strip())
    return "\n".join(parts)


def grade(ex, code, timeout=GRADE_TIMEOUT):
    """Chấm `code` theo các ca thử của bài tập `ex` (dict lấy từ nội dung)."""
    tests = ex.get("tests", [])
    labels = [describe_test(ex, t) for t in tests]
    if len(code) > MAX_CODE_CHARS:
        return dict(fatal="Bài làm quá dài.", results=[], passed=0, total=len(tests), ok=False, ms=0)
    spec = {"mode": "tests", "kind": ex.get("mode", "function"), "tests": tests}
    out, err, _rc, timed_out, ms = _launch(code, spec, "", timeout)

    results, fatal = {}, None
    for line in out.split("\n"):
        if not line.startswith(MARK):
            continue
        try:
            item = json.loads(line[len(MARK):])
        except ValueError:
            continue
        if "fatal" in item:
            fatal = item["fatal"]
        elif "i" in item:
            results[item["i"]] = item

    ordered = []
    for i, label in enumerate(labels):
        item = results.get(i)
        if item is None:
            if fatal:
                item = dict(i=i, ok=False, skipped=True)
            elif timed_out:
                item = dict(i=i, ok=False, err="Quá thời gian. Có thể hàm đang lặp vô hạn ở ca thử này "
                                               "hoặc ca trước đó.")
            else:
                item = dict(i=i, ok=False, err=(err.strip()[-800:] or "Chương trình dừng bất thường."))
        item["label"] = label
        ordered.append(item)

    passed = sum(1 for r in ordered if r.get("ok"))
    return dict(fatal=fatal, results=ordered, passed=passed, total=len(ordered),
                ok=(fatal is None and passed == len(ordered) and len(ordered) > 0),
                timeout=timed_out, ms=ms)
