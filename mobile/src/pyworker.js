// Web Worker chạy Python (Pyodide) cho bản Android, thay cho tiến trình `python _runner.py` của máy chủ.
//
// Nhận: { id, code, spec, stdin }   (spec là chuỗi JSON, cùng định dạng _spec.json của sandbox_runner.py)
// Gửi:  { type: "ready" } khi đã nạp xong Python
//       { type: "out" | "err", id, text } từng đoạn stdout/stderr ngay khi chương trình in ra
//       { type: "done", id, rc }  khi chạy xong (rc: mã thoát như của một tiến trình)
//       { type: "fatal", id, message } khi chính Python bị hỏng (ví dụ tràn ngăn xếp WebAssembly):
//       luồng chính sẽ bỏ worker này và tạo worker mới.
//
// Giới hạn thời gian do luồng chính lo: quá giờ thì nó huỷ cả worker (terminate), giống máy chủ kill tiến trình.

/* global loadPyodide */
importScripts("/pyodide/pyodide.js");

let py = null;
let jobId = null;
let outDec = new TextDecoder("utf-8");
let errDec = new TextDecoder("utf-8");

// Chạy sandbox_runner.py trong một thư mục tạm riêng, rồi dọn dẹp trạng thái mà bài làm có thể đã đổi.
const WRAPPER = String.raw`
import io, os, runpy, shutil, sys

_tdtt_n = [0]

def _tdtt_job(code, spec_json, stdin_text):
    _tdtt_n[0] += 1
    work = "/tmp/tdtt_%d" % _tdtt_n[0]
    os.makedirs(work, exist_ok=True)
    with open(work + "/main.py", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(code)
    with open(work + "/_spec.json", "w", encoding="utf-8") as fh:
        fh.write(spec_json)
    old_cwd, old_in, limit = os.getcwd(), sys.stdin, sys.getrecursionlimit()
    old_argv, old_path = list(sys.argv), list(sys.path)
    old_mods = set(sys.modules)
    os.chdir(work)
    sys.stdin = io.StringIO(stdin_text)
    rc = 0
    try:
        runpy.run_path("/tdtt/_runner.py", run_name="__main__")
    except SystemExit as exc:
        c = exc.code
        rc = 0 if c is None else (c if isinstance(c, int) else 1)
    except BaseException as exc:
        sys.__stderr__.write("%s: %s\n" % (type(exc).__name__, exc))
        rc = 1
    finally:
        sys.stdout, sys.stderr, sys.stdin = sys.__stdout__, sys.__stderr__, old_in
        sys.setrecursionlimit(limit)
        sys.argv[:] = old_argv
        sys.path[:] = old_path
        # Mô-đun do bài làm tự viết (ví dụ tệp .py nó tạo ra) không được sống sang lần chạy sau.
        for name in set(sys.modules) - old_mods:
            mod = sys.modules.get(name)
            if getattr(mod, "__file__", "") and str(mod.__file__).startswith("/tmp/"):
                del sys.modules[name]
        try:
            os.chdir(old_cwd)
        except OSError:
            os.chdir("/")
        shutil.rmtree(work, ignore_errors=True)
        try:
            sys.__stdout__.flush()
            sys.__stderr__.flush()
        except Exception:
            pass
    return rc
`;

async function boot() {
  py = await loadPyodide({ indexURL: "/pyodide/", checkAPIVersion: true });
  const src = await (await fetch("/py/sandbox_runner.py", { cache: "no-store" })).text();
  py.FS.mkdirTree("/tdtt");
  py.FS.writeFile("/tdtt/_runner.py", src);
  py.setStdout({ write: (buf) => { send("out", outDec.decode(buf, { stream: true })); return buf.length; } });
  py.setStderr({ write: (buf) => { send("err", errDec.decode(buf, { stream: true })); return buf.length; } });
  py.runPython(WRAPPER);
  // In ra từng dòng ngay khi có, để khi bị dừng vì quá giờ vẫn còn phần output đã in.
  py.runPython("import sys\ntry:\n    sys.stdout.reconfigure(line_buffering=True)\nexcept Exception:\n    pass");
  postMessage({ type: "ready" });
}

function send(type, text) {
  if (text) postMessage({ type, id: jobId, text });
}

const booting = boot().catch((err) => {
  postMessage({ type: "boot-error", message: String(err && err.message || err) });
  throw err;
});

self.onmessage = async (e) => {
  const { id, code, spec, stdin } = e.data;
  try { await booting; } catch (err) { return; }
  jobId = id;
  outDec = new TextDecoder("utf-8");
  errDec = new TextDecoder("utf-8");
  let rc;
  try {
    const job = py.globals.get("_tdtt_job");
    rc = job(code, spec, stdin || "");
    job.destroy();
  } catch (err) {
    // Lỗi ở đây là lỗi của chính Python (không phải của bài làm): worker này không dùng tiếp được.
    postMessage({ type: "fatal", id, message: String(err && err.message || err).slice(0, 500) });
    return;
  }
  send("out", outDec.decode());
  send("err", errDec.decode());
  postMessage({ type: "done", id, rc });
};
