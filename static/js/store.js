// Trạng thái ứng dụng: nội dung khóa học, tiến độ người học, ôn lặp lại ngắt quãng.

import { today, addDays, daysBetween, shuffle, toast } from "./util.js";

let TOKEN = document.querySelector('meta[name="tdtt-token"]').content;

// Bản Android (tools/build_mobile.py) không có máy chủ: mã phiên là "offline" và mọi lời gọi api()
// được xử lý ngay trong app bởi static/js/offline.js (tệp này chỉ có trong bản đó).
export const OFFLINE = TOKEN === "offline";
let local = null;
const offline = async () => (local = local || await import("./offline.js"));

// Máy chủ được khởi động lại có thể dùng mã phiên khác với mã trong tab đang mở.
// Trang cùng nguồn gốc đọc lại được mã mới từ trang chủ, nên không bắt người học tải lại trang.
async function refreshToken() {
  try {
    const html = await (await fetch("/", { cache: "no-store" })).text();
    const m = html.match(/name="tdtt-token" content="([^"]+)"/);
    if (m && m[1] !== TOKEN) { TOKEN = m[1]; return true; }
  } catch (err) { /* máy chủ đang tắt: để lời gọi chính báo lỗi */ }
  return false;
}

export const S = {
  content: null,
  progress: null,
  questions: {},   // id -> câu hỏi (kèm day, reserve)
  exercises: {},   // id -> bài lập trình (kèm day, index, mock)
  topics: {},      // id -> chủ đề
  warning: null,
};

// Câu trả lời đúng khi đến hạn sẽ lên hộp kế tiếp; khoảng cách ôn (ngày) theo hộp.
// Số ngày chờ trước lần ôn kế tiếp, theo hộp của câu hỏi.
export const SRS_GAP = { 1: 1, 2: 2, 3: 4, 4: 7, 5: 14 };

async function api(path, body) {
  if (OFFLINE) return (await offline()).api(path, body);
  const send = () => fetch(path, body === undefined ? {} : {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-TDTT-Token": TOKEN },
    body: JSON.stringify(body),
  });
  let res;
  try {
    res = await send();
    if (res.status === 403 && body !== undefined && await refreshToken()) res = await send();
  } catch (err) {
    throw new Error("Không kết nối được máy chủ. Hãy kiểm tra cửa sổ đang chạy `python server.py`.");
  }
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.error || "Lỗi máy chủ (" + res.status + ").");
  return data;
}

function emptyProgress() {
  return { v: 1, settings: { examDate: null }, days: {}, quiz: {}, srs: {}, ex: {}, gen: {}, mocks: [], mockState: {}, activity: {}, playground: {}, pomo: {} };
}

export async function init() {
  const [contentRes, progress] = await Promise.all([api("/api/content"), api("/api/progress")]);
  S.content = contentRes.content;
  S.warning = contentRes.warning;
  S.progress = Object.assign(emptyProgress(), progress);
  for (const key of ["settings", "days", "quiz", "srs", "ex", "gen", "mockState", "activity", "playground", "pomo"]) {
    if (!S.progress[key] || typeof S.progress[key] !== "object") S.progress[key] = {};
  }
  if (!Array.isArray(S.progress.mocks)) S.progress.mocks = [];

  for (const t of S.content.topics) S.topics[t.id] = t;
  for (const day of S.content.days) {
    const quiz = day.quiz || [];
    // Câu trong ngày xếp từ dễ đến khó, nên vị trí trong ngày cho biết mức độ khi câu chưa ghi level.
    quiz.forEach((q, i) => { S.questions[q.id] = Object.assign(q, { day: day.day, pos: quiz.length ? i / quiz.length : 0 }); });
    (day.exercises || []).forEach((ex, i) => { S.exercises[ex.id] = Object.assign(ex, { day: day.day, index: i }); });
    // Câu kiểm tra nhanh dưới từng mục lý thuyết cũng vào kho chung: sai thì quay lại ở mục Ôn câu sai.
    (day.theory || []).forEach((sec, si) => (sec.ask || []).forEach((q) => {
      S.questions[q.id] = Object.assign(q, { day: day.day, sec: si + 1, quick: true });
    }));
  }
  for (const q of S.content.reserve) S.questions[q.id] = Object.assign(q, { reserve: true });
  for (const [mid, mock] of Object.entries(S.content.mocks)) {
    (mock.exercises || []).forEach((ex, i) => { S.exercises[ex.id] = Object.assign(ex, { mock: mid, index: i }); });
  }
  if (!S.content.bank) S.content.bank = {};
  for (const [tid, bank] of Object.entries(S.content.bank)) {
    (bank.questions || []).forEach((q) => { S.questions[q.id] = Object.assign(q, { bank: true }); });
    (bank.exercises || []).forEach((ex, i) => { S.exercises[ex.id] = Object.assign(ex, { bank: tid, index: i }); });
  }
  // Bộ "Bí kíp luyện rồng": bài riêng một mục, không tính vào thống kê của lộ trình và chủ đề.
  if (!S.content.rong) S.content.rong = { source: {}, parts: [], problems: [] };
  S.content.rong.problems.forEach((ex, i) => { S.exercises[ex.id] = Object.assign(ex, { rong: true, index: i }); });
}

// Mức độ của câu hỏi: 1 cơ bản, 2 vận dụng, 3 nâng cao.
export function levelOf(q) {
  if (q.level) return q.level;
  if (q.pos !== undefined) return q.pos < 1 / 3 ? 1 : q.pos < 2 / 3 ? 2 : 3;
  return 2;
}

// ---- Lưu tiến độ ----------------------------------------------------------

let saveTimer = null;
let saving = Promise.resolve();

export function save() {
  clearTimeout(saveTimer);
  saveTimer = setTimeout(flush, 500);
}

export function flush() {
  clearTimeout(saveTimer);
  const snapshot = JSON.parse(JSON.stringify(S.progress));
  saving = saving.then(() => api("/api/progress", snapshot)).catch((err) => toast("Chưa lưu được tiến độ: " + err.message, "bad"));
  return saving;
}

// Trên điện thoại, app bị đưa xuống nền có thể bị hệ điều hành tắt bất cứ lúc nào: lưu ngay.
if (OFFLINE) {
  document.addEventListener("visibilitychange", () => { if (document.hidden && S.progress) flush(); });
}

window.addEventListener("beforeunload", () => {
  if (!S.progress || OFFLINE) return;
  clearTimeout(saveTimer);
  // keepalive để yêu cầu vẫn được gửi khi tab đang đóng.
  fetch("/api/progress", {
    method: "POST", keepalive: true,
    headers: { "Content-Type": "application/json", "X-TDTT-Token": TOKEN },
    body: JSON.stringify(S.progress),
  }).catch(() => {});
});

export const runCode = (code, stdin) => api("/api/run", { code, stdin: stdin || "" });
export const gradeCode = (id, code) => api("/api/grade", { id, code });

// Giới hạn thời gian mỗi lần chạy thử (giây): máy chủ 5 giây; bản Android chậm hơn nên rộng hơn (xem offline.js).
export const RUN_SECONDS = OFFLINE ? 10 : 5;

/** Lưu tệp văn bản cho người học: máy tính tải xuống; bản Android mở bảng chia sẻ của điện thoại. */
export async function saveFile(name, text) {
  if (OFFLINE) return (await offline()).saveFile(name, text);
  const blob = new Blob([text], { type: "application/json" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = name;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}

// ---- Hoạt động hằng ngày và chuỗi ngày học --------------------------------

function bump(field, n = 1) {
  const day = today();
  const a = S.progress.activity[day] || (S.progress.activity[day] = { q: 0, ok: 0, ex: 0 });
  a[field] = (a[field] || 0) + n;
}

export function streak() {
  const act = S.progress.activity;
  const active = (d) => act[d] && ((act[d].q || 0) + (act[d].ex || 0) > 0);
  let day = today();
  if (!active(day)) day = addDays(day, -1);   // hôm nay chưa học thì chuỗi vẫn tính tới hôm qua
  let n = 0;
  while (active(day)) { n++; day = addDays(day, -1); }
  return n;
}

// ---- Động lực: mục tiêu mỗi ngày, lịch hoạt động, huy hiệu -----------------------------

/** Mục tiêu mỗi ngày: số câu trả lời và số bài code đạt (mặc định 20 câu, 2 bài). */
export function dailyGoal() {
  const g = S.progress.settings.goal || {};
  return { q: g.q || 20, ex: g.ex || 2 };
}

/** Hôm nay đã làm bao nhiêu so với mục tiêu. `done` khi đủ cả hai. */
export function todayGoal() {
  const goal = dailyGoal();
  const a = S.progress.activity[today()] || {};
  const q = a.q || 0, ex = a.ex || 0;
  return { goal, q, ex, done: q >= goal.q && ex >= goal.ex, ratio: Math.min(1, (Math.min(q, goal.q) + Math.min(ex, goal.ex) * 5) / (goal.q + goal.ex * 5)) };
}

/** Chuỗi ngày học liên tiếp dài nhất từ trước tới nay. */
export function bestStreak() {
  const days = Object.keys(S.progress.activity).filter((d) => {
    const a = S.progress.activity[d];
    return (a.q || 0) + (a.ex || 0) > 0;
  }).sort();
  let best = 0, run = 0, prev = null;
  for (const d of days) {
    run = prev && addDays(prev, 1) === d ? run + 1 : 1;
    best = Math.max(best, run);
    prev = d;
  }
  return best;
}

/**
 * Lịch hoạt động `weeks` tuần gần nhất, theo cột tuần (thứ Hai đến Chủ nhật), như biểu đồ đóng góp trên GitHub.
 * Mỗi ô: { date, n, level 0–3, future }. Lượng = số câu trả lời + 5 × số bài code đạt.
 */
export function activityWeeks(weeks) {
  const t = today();
  const dow = (new Date(t + "T00:00:00").getDay() + 6) % 7;   // 0 = thứ Hai
  const start = addDays(t, -dow - (weeks - 1) * 7);
  const cells = [];
  for (let i = 0; i < weeks * 7; i++) {
    const date = addDays(start, i);
    const a = S.progress.activity[date] || {};
    const n = (a.q || 0) + 5 * (a.ex || 0);
    cells.push({ date, n, level: n === 0 ? 0 : n < 10 ? 1 : n < 25 ? 2 : 3, future: date > t });
  }
  return cells;
}

/** Huy hiệu thành tích: mỗi cái có điều kiện tính từ tiến độ, và một dòng cho biết còn thiếu bao nhiêu. */
export function badges() {
  const p = S.progress;
  const passed = Object.entries(p.ex).filter(([, r]) => r.passed);
  const passedDaily = passed.filter(([id]) => S.exercises[id] && !S.exercises[id].rong).length;
  const passedRong = passed.filter(([id]) => S.exercises[id] && S.exercises[id].rong).length;
  const answered = Object.keys(p.quiz).length;
  const best = bestStreak();
  const tot = totals();
  const phase1 = S.content.phases[0].days.filter((n) => dayState(dayByNumber(n)).done).length;
  const pomo = Object.values(p.pomo || {}).reduce((s, d) => s + (d.n || 0), 0);
  const due = dueQuestions().length;
  const left = (have, need, unit) => (have >= need ? null : "còn " + (need - have) + " " + unit);
  const list = [
    { id: "code-dau-tien", icon: ">_", name: "Dòng code đầu tiên", note: "Đạt một bài lập trình", miss: left(passedDaily + passedRong, 1, "bài") },
    { id: "nam-muoi-cau", icon: "50", name: "Năm mươi câu", note: "Trả lời 50 câu", miss: left(answered, 50, "câu") },
    { id: "ba-ngay", icon: "3d", name: "Ba ngày liền", note: "Học 3 ngày liên tiếp", miss: left(best, 3, "ngày") },
    { id: "muoi-bai", icon: "10", name: "Mười bài đạt", note: "Đạt 10 bài của lộ trình", miss: left(passedDaily, 10, "bài") },
    { id: "mot-tuan", icon: "7d", name: "Một tuần liền", note: "Học 7 ngày liên tiếp", miss: left(best, 7, "ngày") },
    { id: "hai-tram-cau", icon: "200", name: "Hai trăm câu", note: "Trả lời 200 câu", miss: left(answered, 200, "câu") },
    { id: "sach-hang-cho", icon: "0!", name: "Sạch hàng chờ", note: "Ôn hết câu sai đến hạn", miss: Object.keys(p.srs).length && !due ? null : due ? "còn " + due + " câu" : "chưa có câu nào để ôn" },
    { id: "chinh-xac", icon: "%", name: "Chắc tay", note: "Đúng ngay lần đầu từ 80% (ít nhất 100 câu)", miss: answered >= 100 && tot.accuracy >= 80 ? null : answered < 100 ? left(answered, 100, "câu") : "đang " + tot.accuracy + "%" },
    { id: "rong-con", icon: "lr", name: "Rồng con", note: "Đạt 10 bài Luyện rồng", miss: left(passedRong, 10, "bài") },
    { id: "thi-thu", icon: "T", name: "Vào phòng thi", note: "Làm xong một đề thi thử", miss: left(p.mocks.length, 1, "đề") },
    { id: "giai-doan-1", icon: "G1", name: "Xong giai đoạn 1", note: "Hoàn thành ngày 1 đến 14", miss: left(phase1, S.content.phases[0].days.length, "ngày") },
    { id: "pomodoro", icon: "25", name: "Mười phiên tập trung", note: "Xong 10 phiên Pomodoro", miss: left(pomo, 10, "phiên") },
  ];
  for (const b of list) b.got = !b.miss;
  return list;
}

// ---- Trắc nghiệm và ôn lặp lại --------------------------------------------

export function recordAnswer(q, ok, sel) {
  const p = S.progress;
  if (q.generated) {
    // Câu sinh ngẫu nhiên chỉ dùng một lần: ghi nhận vào thống kê chủ đề, không đưa vào hàng chờ ôn.
    const g = p.gen[q.topic] || (p.gen[q.topic] = { n: 0, ok: 0 });
    g.n += 1;
    g.ok += ok ? 1 : 0;
    bump("q");
    if (ok) bump("ok");
    save();
    return;
  }
  const rec = p.quiz[q.id] || (p.quiz[q.id] = { first: ok, n: 0, right: 0 });
  rec.n += 1;
  rec.right += ok ? 1 : 0;
  rec.last = ok;
  rec.sel = sel;
  rec.at = today();
  bump("q");
  if (ok) bump("ok");

  const card = p.srs[q.id];
  if (!ok) {
    p.srs[q.id] = { box: 1, due: addDays(today(), 1), miss: ((card && card.miss) || 0) + 1 };
  } else if (card && card.due <= today()) {
    const box = card.box + 1;
    if (box > 5) delete p.srs[q.id];
    else p.srs[q.id] = { box, due: addDays(today(), SRS_GAP[box]), miss: card.miss || 0 };
  }
  save();
}

export function dueQuestions() {
  const now = today();
  return Object.entries(S.progress.srs)
    .filter(([id, card]) => card.due <= now && S.questions[id])
    .sort((a, b) => a[1].box - b[1].box)
    .map(([id]) => S.questions[id]);
}

export function allMissed() {
  return Object.keys(S.progress.srs).filter((id) => S.questions[id]).map((id) => S.questions[id]);
}

export function nextDue() {
  const dues = Object.values(S.progress.srs).map((c) => c.due).sort();
  return dues.length ? dues[0] : null;
}

// ---- Bài lập trình --------------------------------------------------------

export function exState(id) {
  return S.progress.ex[id] || {};
}

export function patchExercise(id, patch) {
  const rec = S.progress.ex[id] || (S.progress.ex[id] = {});
  const wasPassed = !!rec.passed;
  Object.assign(rec, patch);
  if (patch.passed && !wasPassed) { rec.passedAt = today(); bump("ex"); }
  save();
}

// ---- Trạng thái từng ngày -------------------------------------------------

export function dayByNumber(n) {
  return S.content.days.find((d) => d.day === Number(n));
}

export function dayState(day) {
  const p = S.progress;
  const rec = p.days[day.day] || {};
  if (day.type === "mock") {
    const runs = p.mocks.filter((m) => m.id === day.mock);
    return { done: !!rec.done || runs.length > 0, mock: true, runs, started: !!p.mockState[day.mock] };
  }
  const quiz = day.quiz || [];
  const exs = day.exercises || [];
  const answered = quiz.filter((q) => p.quiz[q.id]).length;
  const correct = quiz.filter((q) => p.quiz[q.id] && p.quiz[q.id].first).length;
  const passed = exs.filter((e) => p.ex[e.id] && p.ex[e.id].passed).length;
  const started = !!rec.theory || answered > 0 || exs.some((e) => p.ex[e.id]);
  return {
    theory: !!rec.theory, done: !!rec.done, doneAt: rec.done || null, started,
    quizTotal: quiz.length, answered, correct, exTotal: exs.length, passed,
    ready: answered === quiz.length && quiz.length > 0 && passed >= Math.min(2, exs.length),
  };
}

export function patchDay(n, patch) {
  const rec = S.progress.days[n] || (S.progress.days[n] = {});
  Object.assign(rec, patch);
  save();
}

export function currentDay() {
  return S.content.days.find((d) => !dayState(d).done) || null;
}

export function daysDone() {
  return S.content.days.filter((d) => dayState(d).done).length;
}

// ---- Thống kê theo chủ đề -------------------------------------------------

export function topicStats() {
  const p = S.progress;
  const stats = {};
  for (const t of S.content.topics) {
    const g = p.gen[t.id] || { n: 0, ok: 0 };
    const bank = S.content.bank[t.id];
    stats[t.id] = { qTotal: 0, seen: 0, firstOk: 0, concept: 0, exTotal: 0, exPassed: 0, genN: g.n, genOk: g.ok, generators: bank ? bank.generators : 0 };
  }
  for (const q of Object.values(S.questions)) {
    const st = stats[q.topic];
    if (!st) continue;
    st.qTotal++;
    if (q.type === "concept") st.concept++;
    const rec = p.quiz[q.id];
    if (rec) { st.seen++; if (rec.first) st.firstOk++; }
  }
  for (const ex of Object.values(S.exercises)) {
    const st = stats[ex.topic];
    if (!st || ex.mock || ex.rong) continue;
    st.exTotal++;
    if (p.ex[ex.id] && p.ex[ex.id].passed) st.exPassed++;
  }
  return stats;
}

export function totals() {
  const p = S.progress;
  const answered = Object.values(p.quiz);
  const first = answered.filter((r) => r.first).length;
  const counted = (e) => e && !e.mock && !e.rong;
  const exPassed = Object.entries(p.ex).filter(([id, r]) => r.passed && counted(S.exercises[id])).length;
  return {
    answered: answered.length, firstOk: first,
    accuracy: answered.length ? Math.round((first / answered.length) * 100) : null,
    exPassed, exTotal: Object.values(S.exercises).filter(counted).length,
    qTotal: Object.values(S.questions).length,
  };
}

// ---- Chọn câu hỏi ---------------------------------------------------------

// Thứ tự ưu tiên để không gặp lại câu cũ: câu đang chờ ôn (từng sai) -> câu chưa gặp bao giờ
// -> câu đã gặp, lần gặp càng xa càng được chọn trước.
function byFreshness(a, b) {
  const p = S.progress;
  const rank = (q) => (p.srs[q.id] ? 0 : p.quiz[q.id] ? 2 : 1);
  const ra = rank(a), rb = rank(b);
  if (ra !== rb) return ra - rb;
  if (ra === 2) return (p.quiz[a.id].at || "").localeCompare(p.quiz[b.id].at || "");
  return 0;
}

function topicPool(topicId) {
  return Object.values(S.questions).filter((q) => q.topic === topicId);
}

// Thứ tự trong một lượt luyện: cơ bản -> vận dụng -> nâng cao; trong mỗi mức, câu lý thuyết đi trước.
function byProgression(a, b) {
  return levelOf(a) - levelOf(b) || (a.type === "concept" ? 0 : 1) - (b.type === "concept" ? 0 : 1);
}

/**
 * Một lượt luyện của chủ đề.
 * mode: "mix" (lý thuyết + đọc code), "theory" (chỉ câu lý thuyết), "code" (chỉ câu có code).
 */
export function buildSession(topicId, size, mode) {
  let pool = shuffle(topicPool(topicId));
  if (mode === "theory") pool = pool.filter((q) => q.type === "concept");
  if (mode === "code") pool = pool.filter((q) => q.type !== "concept");
  pool.sort(byFreshness);
  let picked;
  if (mode === "mix") {
    // Giữ tỉ lệ khoảng 45% lý thuyết để phần lý thuyết luôn được ôn.
    const theory = pool.filter((q) => q.type === "concept");
    const code = pool.filter((q) => q.type !== "concept");
    const nTheory = Math.min(theory.length, Math.max(Math.round(size * 0.45), size - code.length));
    picked = theory.slice(0, nTheory).concat(code.slice(0, size - nTheory));
  } else {
    picked = pool.slice(0, size);
  }
  return picked.sort(byProgression);
}

export function poolInfo(topicId) {
  const pool = topicPool(topicId);
  const unseen = pool.filter((q) => !S.progress.quiz[q.id]);
  return {
    total: pool.length, unseen: unseen.length,
    theory: pool.filter((q) => q.type === "concept").length,
    theoryUnseen: unseen.filter((q) => q.type === "concept").length,
  };
}

/**
 * Câu kiểm tra nhanh cho một mục lý thuyết. Thứ tự ưu tiên: câu vừa trả lời sai -> câu chưa gặp ->
 * câu gặp lâu nhất; cùng hạng thì ngẫu nhiên, nên mỗi lần mở trang là một bộ khác.
 * avoid: id các câu nên tránh (đang hiện), chỉ dùng lại khi không còn câu nào khác.
 */
export function pickChecks(pool, count, avoid) {
  const p = S.progress;
  const rank = (q) => {
    const r = p.quiz[q.id];
    return !r ? 1 : r.last === false ? 0 : 2;
  };
  const order = (a, b) => rank(a) - rank(b)
    || (rank(a) === 2 ? (p.quiz[a.id].at || "").localeCompare(p.quiz[b.id].at || "") : 0);
  const skip = avoid || new Set();
  const fresh = shuffle(pool.filter((q) => !skip.has(q.id))).sort(order);
  const again = shuffle(pool.filter((q) => skip.has(q.id))).sort(order);
  return fresh.concat(again).slice(0, Math.max(0, count));
}

// Câu hỏi có số liệu sinh ngẫu nhiên: mỗi lượt là một bộ khác, nên không thể thuộc đáp án.
// only: chỉ dùng các mẫu sinh có tên trong danh sách (câu kiểm tra nhanh của một mục lý thuyết).
export async function fetchGenerated(topicId, count, only) {
  if (count <= 0) return [];
  try {
    const seed = Date.now().toString(36) + Math.random().toString(36).slice(2, 8);
    const res = await api("/api/generate?topic=" + encodeURIComponent(topicId) + "&n=" + count + "&seed=" + seed
      + (only && only.length ? "&only=" + encodeURIComponent(only.join(",")) : ""));
    return res.questions || [];
  } catch (err) {
    return [];   // máy chủ bản cũ hoặc chủ đề chưa có mẫu sinh: lượt luyện vẫn chạy với câu trong ngân hàng
  }
}

export function pickFinalExam() {
  const picked = [];
  for (const [topicId, count] of Object.entries(S.content.final.counts)) {
    // Câu chưa xuất hiện trong bài hằng ngày (dự trữ, ngân hàng chủ đề) được lấy trước.
    const pool = shuffle(topicPool(topicId));
    const fresh = pool.filter((q) => q.reserve || q.bank).sort(byFreshness);
    const daily = pool.filter((q) => !q.reserve && !q.bank).sort(byFreshness);
    picked.push(...fresh.concat(daily).slice(0, count));
  }
  return picked.map((q) => q.id);
}

// ---- Kỳ thi ---------------------------------------------------------------

export function examCountdown() {
  const d = S.progress.settings.examDate;
  if (!d) return null;
  return daysBetween(today(), d);
}

export function setExamDate(value) {
  S.progress.settings.examDate = value || null;
  save();
}

export function mockRuns(id) {
  return S.progress.mocks.filter((m) => m.id === id);
}

export function addMockRun(run) {
  S.progress.mocks.push(run);
  delete S.progress.mockState[run.id];
  const day = S.content.days.find((d) => d.mock === run.id);
  if (day) patchDay(day.day, { done: today() });
  bump("ex", 0);
  save();
}

export function resetProgress() {
  S.progress = emptyProgress();
  return flush();
}

export function importProgress(data) {
  S.progress = Object.assign(emptyProgress(), data);
  return flush();
}
