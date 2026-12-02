// Bản Android: thay cho máy chủ server.py. store.js chuyển mọi lời gọi api() sang đây khi trang
// được đóng gói bằng tools/build_mobile.py (thẻ meta tdtt-token có giá trị "offline").
//
//   GET  /api/content    nội dung đã xuất sẵn lúc đóng gói (content.json)
//   GET  /api/progress   tiến độ lưu trong bộ nhớ riêng của app
//   POST /api/progress   ghi tiến độ, mỗi ngày giữ một bản sao (14 bản gần nhất), giống máy chủ
//   POST /api/run        chạy code bằng Python trong app (py.js)
//   POST /api/grade      chấm bài
//   GET  /api/generate   câu hỏi số liệu ngẫu nhiên, lấy từ kho sinh sẵn lúc đóng gói (gen-pool.json)
//
// Chạy trong Chrome thường (để kiểm thử) thì tiến độ nằm trong localStorage và tệp sao lưu được tải xuống.

import * as py from "./py.js";

const cap = window.Capacitor && window.Capacitor.isNativePlatform && window.Capacitor.isNativePlatform() ? window.Capacitor : null;
const native = (plugin, method, options) => cap.nativePromise(plugin, method, options || {});

const LS_KEY = "tdtt-progress";
const FILE = "progress.json";
const BACKUP_DIR = "backups";
const KEEP_BACKUPS = 14;

let contentP = null;
let exercises = null;
let poolP = null;

async function getJSON(url) {
  const res = await fetch(url, { cache: "no-store" });
  if (!res.ok) throw new Error("Thiếu tệp " + url + " trong gói app.");
  return res.json();
}

function content() {
  if (!contentP) contentP = getJSON("/content.json");
  return contentP;
}

async function exerciseIndex() {
  if (exercises) return exercises;
  const c = await content();
  const index = {};
  for (const day of c.days) for (const ex of day.exercises || []) index[ex.id] = ex;
  for (const mock of Object.values(c.mocks || {})) for (const ex of mock.exercises || []) index[ex.id] = ex;
  for (const bank of Object.values(c.bank || {})) for (const ex of bank.exercises || []) index[ex.id] = ex;
  for (const ex of (c.rong || {}).problems || []) index[ex.id] = ex;
  exercises = index;
  return index;
}

// ---- Tiến độ ----------------------------------------------------------------

function today() {
  const d = new Date();
  return d.getFullYear() + String(d.getMonth() + 1).padStart(2, "0") + String(d.getDate()).padStart(2, "0");
}

function lsGet() { try { return localStorage.getItem(LS_KEY); } catch (e) { return null; } }
function lsSet(text) { try { localStorage.setItem(LS_KEY, text); } catch (e) { /* đầy hoặc bị chặn: tệp vẫn là bản chính */ } }

function parse(text) {
  if (!text) return null;
  try {
    const data = JSON.parse(text);
    return data && typeof data === "object" && !Array.isArray(data) ? data : null;
  } catch (e) {
    return null;
  }
}

async function readFile(path) {
  try {
    const r = await native("Filesystem", "readFile", { path, directory: "DATA", encoding: "utf8" });
    return r.data;
  } catch (e) {
    return null;
  }
}

async function latestBackup() {
  try {
    const r = await native("Filesystem", "readdir", { path: BACKUP_DIR, directory: "DATA" });
    const names = (r.files || []).map((f) => (typeof f === "string" ? f : f.name)).filter((n) => n.startsWith("progress-")).sort();
    for (const name of names.reverse()) {
      const data = parse(await readFile(BACKUP_DIR + "/" + name));
      if (data) return data;
    }
  } catch (e) { /* chưa có thư mục sao lưu */ }
  return null;
}

async function loadProgress() {
  let data = null;
  if (cap) {
    // Tệp trong bộ nhớ của app là bản chính; localStorage là bản phụ phòng khi tệp bị ghi dở.
    data = parse(await readFile(FILE)) || parse(lsGet()) || await latestBackup();
  } else {
    data = parse(lsGet());
  }
  if (data) return data;
  // Lần mở đầu tiên: bắt đầu từ tiến độ được đóng gói kèm (nếu có), không phải từ con số 0.
  try { return await getJSON("/seed-progress.json"); } catch (e) { return {}; }
}

let lastBackupDay = null;

async function backupOnce() {
  const day = today();
  if (lastBackupDay === day) return;
  lastBackupDay = day;
  const name = BACKUP_DIR + "/progress-" + day + ".json";
  try {
    await native("Filesystem", "stat", { path: name, directory: "DATA" });
    return;   // hôm nay đã có bản sao
  } catch (e) { /* chưa có: tạo */ }
  const current = await readFile(FILE);
  if (!current) return;
  try {
    await native("Filesystem", "writeFile", { path: name, data: current, directory: "DATA", encoding: "utf8", recursive: true });
    const r = await native("Filesystem", "readdir", { path: BACKUP_DIR, directory: "DATA" });
    const names = (r.files || []).map((f) => (typeof f === "string" ? f : f.name)).filter((n) => n.startsWith("progress-")).sort();
    for (const old of names.slice(0, Math.max(0, names.length - KEEP_BACKUPS))) {
      await native("Filesystem", "deleteFile", { path: BACKUP_DIR + "/" + old, directory: "DATA" }).catch(() => {});
    }
  } catch (e) { /* sao lưu hỏng không được làm hỏng việc lưu chính */ }
}

async function saveProgress(data) {
  const text = JSON.stringify(data);
  lsSet(text);
  if (cap) {
    await backupOnce();
    await native("Filesystem", "writeFile", { path: FILE, data: text, directory: "DATA", encoding: "utf8" });
  }
  return { ok: true };
}

// ---- Câu hỏi số liệu ngẫu nhiên (giống app/qgen.py, nhưng chọn từ kho đã sinh sẵn) ----------

function shuffle(arr) {
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}

async function generate(params) {
  if (!poolP) poolP = getJSON("/gen-pool.json");
  const pool = await poolP;
  const topic = params.get("topic") || "";
  const count = Math.max(0, Math.min(40, parseInt(params.get("n") || "6", 10) || 0));
  const only = (params.get("only") || "").split(",").filter(Boolean);
  const byFn = pool[topic] || {};
  const fns = shuffle(Object.keys(byFn).filter((name) => !only.length || only.includes(name)));
  if (!fns.length || count <= 0) return { questions: [] };
  const left = {};
  for (const name of fns) left[name] = shuffle(byFn[name].slice());
  const out = [];
  const seen = new Set();
  for (let attempts = 0; out.length < count && attempts < count * 8; attempts++) {
    const name = fns[attempts % fns.length];
    const q = left[name].pop();
    if (!q) continue;
    const key = q.q + "\u0000" + (q.code || "");
    if (seen.has(key)) continue;
    seen.add(key);
    out.push(JSON.parse(JSON.stringify(q)));
  }
  out.sort((a, b) => a.level - b.level);
  return { questions: out };
}

// ---- Điểm vào: cùng giao diện với api() của store.js -----------------------------------

export async function api(path, body) {
  const url = new URL(path, location.origin);
  switch (url.pathname) {
    case "/api/content":
      return { content: await content(), warning: null };
    case "/api/progress":
      return body === undefined ? loadProgress() : saveProgress(body);
    case "/api/run":
      return py.runCode(String(body.code || ""), String(body.stdin || ""));
    case "/api/grade": {
      const ex = (await exerciseIndex())[String(body.id || "")];
      if (!ex) throw new Error("Không tìm thấy bài tập.");
      return py.grade(ex, String(body.code || ""));
    }
    case "/api/generate":
      return generate(url.searchParams);
    default:
      throw new Error("Không tìm thấy.");
  }
}

export const RUN_SECONDS = py.RUN_SECONDS;

/** Lưu một tệp văn bản cho người học: trên điện thoại mở bảng chia sẻ (lưu vào Drive, gửi Zalo…). */
export async function saveFile(name, text) {
  if (!cap) {
    const blob = new Blob([text], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = name;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
    return;
  }
  const res = await native("Filesystem", "writeFile", { path: name, data: text, directory: "CACHE", encoding: "utf8" });
  await native("Share", "share", { title: name, files: [res.uri], dialogTitle: "Lưu hoặc gửi tệp sao lưu" });
}

// ---- Khởi động -------------------------------------------------------------------------

// Màu chữ và biểu tượng trên thanh trạng thái theo nền sáng/tối của trang.
function syncBars() {
  if (!cap) return;
  const dark = document.documentElement.dataset.theme === "dark";
  native("SystemBars", "setStyle", { style: dark ? "DARK" : "LIGHT" }).catch(() => {});
}
syncBars();
new MutationObserver(syncBars).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });

// Nạp Python khi app đã rảnh, để lần bấm "Chạy thử" đầu tiên không phải chờ vài giây.
setTimeout(() => { py.warm().catch(() => {}); }, 2500);
