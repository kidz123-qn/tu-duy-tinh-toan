// Chạy và chấm bài trong app (bản Android), cùng cách làm và cùng định dạng kết quả với app/grader.py.
//
//   runCode(code, stdin)   -> { stdout, stderr, timeout, ok, ms }
//   grade(ex, code)        -> { fatal, results, passed, total, ok, timeout, ms }
//
// Python chạy trong một Web Worker (pyworker.js). Mỗi lần chỉ chạy một bài. Quá thời gian thì worker bị
// huỷ và tạo lại, giống máy chủ dừng tiến trình chạy bài làm.

const MARK = "\x1e@@KQ@@";
const MAX_CODE_CHARS = 60000;
// Điện thoại chạy Python trong WebAssembly chậm hơn máy tính vài lần, nên giới hạn rộng hơn máy chủ (5 và 6 giây).
// Đo trên Chrome máy tính: bài chấm lâu nhất (lr-323) mất 1,8 giây; 20 giây chừa chỗ cho điện thoại chậm.
export const RUN_SECONDS = 10;
export const GRADE_SECONDS = 20;

let worker = null;
let ready = null;
let current = null;     // bài đang chạy: { id, out, err, resolve, timer, start }
let seq = 0;
let queue = Promise.resolve();

function spawn() {
  worker = new Worker("/static/js/pyworker.js");
  ready = new Promise((resolve, reject) => {
    worker.onmessage = (e) => {
      const m = e.data;
      if (m.type === "ready") return resolve();
      if (m.type === "boot-error") return reject(new Error("Không khởi động được Python: " + m.message));
      if (!current || m.id !== current.id) return;
      if (m.type === "out") current.out += m.text;
      else if (m.type === "err") current.err += m.text;
      else if (m.type === "done") finish({ rc: m.rc, timedOut: false });
      else if (m.type === "fatal") {
        // Python bị hỏng (thường do đệ quy quá sâu làm tràn ngăn xếp): bỏ worker, lần sau tạo lại.
        kill();
        finish({ rc: 1, timedOut: false, crashed: m.message });
      }
    };
    worker.onerror = (e) => {
      if (current) { kill(); finish({ rc: 1, timedOut: false, crashed: e.message || "lỗi worker" }); }
      else reject(new Error("Không khởi động được Python: " + (e.message || "lỗi worker")));
    };
  });
  ready.catch(() => { worker = null; });
}

function kill() {
  if (worker) worker.terminate();
  worker = null;
  ready = null;
}

function finish(extra) {
  const job = current;
  if (!job) return;
  current = null;
  clearTimeout(job.timer);
  job.resolve(Object.assign({ out: job.out, err: job.err, ms: Math.round(performance.now() - job.start) }, extra));
}

/** Nạp Python sẵn (gọi lúc rảnh) để lần chạy đầu tiên không phải chờ. */
export function warm() {
  if (!worker) spawn();
  return ready;
}

/** Chạy sandbox_runner.py với `spec`; trả về { out, err, rc, timedOut, crashed, ms }. */
function launch(code, spec, stdin, seconds) {
  const task = queue.then(async () => {
    await warm();
    return new Promise((resolve) => {
      const id = ++seq;
      current = { id, out: "", err: "", resolve, start: performance.now() };
      current.timer = setTimeout(() => { kill(); finish({ rc: null, timedOut: true }); }, seconds * 1000);
      worker.postMessage({ id, code, spec: JSON.stringify(spec), stdin: stdin || "" });
    });
  });
  queue = task.catch(() => {});
  return task;
}

export async function runCode(code, stdin) {
  if (code.length > MAX_CODE_CHARS) return { stdout: "", stderr: "Bài làm quá dài.", timeout: false, ok: false, ms: 0 };
  const r = await launch(code, { mode: "script", files: {} }, stdin, RUN_SECONDS);
  let err = r.err;
  if (r.timedOut) {
    err = (err ? err + "\n" : "") + "Quá thời gian (" + RUN_SECONDS + " giây). Chương trình có thể đang lặp vô hạn "
      + "hoặc đang chờ input() mà không có dữ liệu.";
  } else if (r.crashed) {
    err = (err ? err + "\n" : "") + crashText();
  } else if (err.includes("EOFError")) {
    err += "\nGợi ý: chương trình gọi input() nhưng ô Dữ liệu nhập đã hết dòng.";
  } else if (err.includes("MemoryError")) {
    err += "\nChương trình dùng quá nhiều bộ nhớ. Thường là do một vòng lặp cứ thêm mãi vào list hoặc chuỗi mà không dừng.";
  }
  return {
    stdout: r.out.slice(0, 40000), stderr: err.replace(/^\n+|\n+$/g, "").slice(0, 8000),
    timeout: r.timedOut, ok: r.rc === 0 && !r.timedOut && !r.crashed, ms: r.ms,
  };
}

function crashText() {
  return "Python bị dừng đột ngột, thường do đệ quy quá sâu hoặc dùng quá nhiều bộ nhớ. "
    + "Hãy kiểm tra trường hợp dừng (base case) và các vòng lặp.";
}

/** Nhãn ngắn gọn mô tả ca thử (giống grader.describe_test). */
function describeTest(ex, test) {
  if (test.label) return test.label;
  if (ex.mode === "stdin") {
    const text = (test.stdin || "").replace(/\n+$/, "");
    return text ? "Input:\n" + text : "Không có input";
  }
  const parts = [];
  if (test.files) parts.push("# tệp có sẵn: " + Object.keys(test.files).join(", "));
  if (test.setup) parts.push(test.setup.trim());
  if (test.call) parts.push(test.call.trim());
  if (test.after) parts.push("→ kiểm tra: " + test.after.trim());
  return parts.join("\n");
}

export async function grade(ex, code) {
  const tests = ex.tests || [];
  const labels = tests.map((t) => describeTest(ex, t));
  if (code.length > MAX_CODE_CHARS) return { fatal: "Bài làm quá dài.", results: [], passed: 0, total: tests.length, ok: false, ms: 0 };
  const r = await launch(code, { mode: "tests", kind: ex.mode || "function", tests }, "", GRADE_SECONDS);

  const results = {};
  let fatal = null;
  for (const line of r.out.split("\n")) {
    if (!line.startsWith(MARK)) continue;
    let item;
    try { item = JSON.parse(line.slice(MARK.length)); } catch (e) { continue; }
    if ("fatal" in item) fatal = item.fatal;
    else if ("i" in item) results[item.i] = item;
  }
  const ordered = labels.map((label, i) => {
    let item = results[i];
    if (!item) {
      if (fatal) item = { i, ok: false, skipped: true };
      else if (r.timedOut) item = { i, ok: false, err: "Quá thời gian. Có thể hàm đang lặp vô hạn ở ca thử này hoặc ca trước đó." };
      else if (r.crashed) item = { i, ok: false, err: crashText() };
      else item = { i, ok: false, err: r.err.trim().slice(-800) || "Chương trình dừng bất thường." };
    }
    item.label = label;
    return item;
  });
  const passed = ordered.filter((x) => x.ok).length;
  return {
    fatal, results: ordered, passed, total: ordered.length,
    ok: fatal === null && passed === ordered.length && ordered.length > 0, timeout: r.timedOut, ms: r.ms,
  };
}
