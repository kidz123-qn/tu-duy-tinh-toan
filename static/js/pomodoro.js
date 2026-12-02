// Đồng hồ Pomodoro nhỏ ở góc trên bên phải: tập trung / nghỉ ngắn / nghỉ dài, tự chuyển phiên,
// âm báo, thông báo của trình duyệt, thời gian trên tiêu đề tab, mục tiêu mỗi ngày.
// Cài đặt và số phiên mỗi ngày lưu trong tiến độ (data/progress.json). Trạng thái đang chạy lưu ở
// trình duyệt (localStorage) nên chuyển mục hay tải lại trang đồng hồ vẫn chạy tiếp.

import { h, clear, icon, today, addDays, toast } from "./util.js";
import { S, save } from "./store.js";
import { play as animate, ms } from "./motion.js";

const KEY = "tdtt-pomo";
const MODES = {
  focus: { label: "Tập trung", tab: "Tập trung" },
  short: { label: "Nghỉ ngắn", tab: "Nghỉ ngắn" },
  long: { label: "Nghỉ dài", tab: "Nghỉ dài" },
};
const DEFAULTS = {
  focus: 25, short: 5, long: 15, every: 4, goal: 4,
  autoBreak: true, autoFocus: false, sound: true, soundStart: true, volume: 80, callBack: true, callAfter: 10, callInBreak: false, notify: false, title: true,
};
const LIMITS = { focus: [1, 180], short: [1, 60], long: [1, 90], every: [2, 12], goal: [1, 24], volume: [0, 100], callAfter: [1, 60] };
const PRESETS = [
  ["Cổ điển 25/5", { focus: 25, short: 5, long: 15, every: 4 }],
  ["Học sâu 50/10", { focus: 50, short: 10, long: 30, every: 3 }],
  ["Ngắn 15/3", { focus: 15, short: 3, long: 10, every: 4 }],
];

let st = null;              // { mode, running, endAt, left, total, round }
let root, timeEl, labelEl, progEl, playBtn, panel;
let open = false;
let settingsOpen = false;
let audio = null;
let flashTimer = null;
const baseTitle = document.title;

// ---- Cài đặt và thống kê (lưu trong tiến độ) ---------------------------------

function cfg() {
  return S.progress.settings.pomo;
}

function duration(mode) {
  return cfg()[mode] * 60000;
}

function dayOf(ms) {
  const d = new Date(ms);
  return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");
}

function record(endedAt, totalMs) {
  const day = dayOf(endedAt);
  const rec = S.progress.pomo[day] || (S.progress.pomo[day] = { n: 0, min: 0 });
  rec.n += 1;
  rec.min += Math.round(totalMs / 60000);
  save();
}

function statsFor(days) {
  let n = 0, min = 0;
  for (let i = 0; i < days; i++) {
    const rec = S.progress.pomo[addDays(today(), -i)];
    if (rec) { n += rec.n || 0; min += rec.min || 0; }
  }
  return { n, min };
}

function fmtMinutes(min) {
  if (min < 60) return min + " phút";
  return Math.floor(min / 60) + " giờ" + (min % 60 ? " " + (min % 60) + " phút" : "");
}

// ---- Trạng thái đồng hồ (lưu ở trình duyệt) -----------------------------------

function load() {
  try {
    const raw = JSON.parse(localStorage.getItem(KEY) || "null");
    if (raw && MODES[raw.mode] && typeof raw.total === "number") return raw;
  } catch (e) { /* trình duyệt chặn lưu trữ: bắt đầu lại từ đầu */ }
  return null;
}

function persist() {
  try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) { /* bỏ qua */ }
}

function fresh(mode, round) {
  const ms = duration(mode);
  return { mode, running: false, endAt: null, left: ms, total: ms, round: round || 0 };
}

function remaining() {
  return st.running ? Math.max(0, st.endAt - Date.now()) : st.left;
}

function untouched() {
  return !st.running && st.left === st.total;
}

function nextAfterFocus(round) {
  return round % cfg().every === 0 ? "long" : "short";
}

// ---- Điều khiển ---------------------------------------------------------------

// Mọi thay đổi trạng thái đi qua đây: lưu, xếp lịch âm báo hết phiên, vẽ lại.
function commit() {
  persist();
  scheduleEnd();
  scheduleCall();
  render();
}

function start() {
  if (st.running) return;
  unlockAudio();
  const beginning = untouched() || st.left <= 0;   // tiếp tục sau khi tạm dừng thì không kêu
  if (st.left <= 0) st = fresh(st.mode, st.round);
  st.running = true;
  st.endAt = Date.now() + st.left;
  if (beginning && cfg().soundStart) play(startKind(st.mode));
  commit();
}

function pause() {
  if (!st.running) return;
  st.left = Math.max(0, st.endAt - Date.now());
  st.running = false;
  st.endAt = null;
  commit();
}

function toggle() {
  if (st.running) pause();
  else start();
}

function reset() {
  st = fresh(st.mode, st.round);
  commit();
}

function setMode(mode) {
  st = fresh(mode, st.round);
  commit();
}

// Bỏ qua phiên hiện tại: không tính là một pomodoro, chuyển sang phiên kế tiếp.
function skip() {
  setMode(st.mode === "focus" ? "short" : "focus");
}

function addMinutes(n) {
  const ms = n * 60000;
  if (st.running) st.endAt += ms;
  else st.left += ms;
  st.total += ms;
  commit();
}

function complete() {
  // Nếu trang đang mở ở nhiều tab, tab khác có thể đã chuyển phiên: theo trạng thái chung.
  const shared = load();
  if (shared && (shared.endAt !== st.endAt || shared.mode !== st.mode)) {
    st = shared;
    scheduleEnd();
    render();
    return;
  }
  const c = cfg();
  const endedAt = st.endAt;
  const stale = Date.now() - endedAt > STALE_MS;   // trang bị đóng lúc hết giờ: không tự chạy tiếp, không kêu
  // Âm báo đã được xếp lịch đúng giờ bằng đồng hồ âm thanh thì không phát lại.
  const heard = soundFor === endedAt;
  pending = [];
  soundFor = null;
  const done = st.mode;
  let next, auto;
  if (done === "focus") {
    record(endedAt, st.total);
    st.round += 1;
    next = nextAfterFocus(st.round);
    auto = c.autoBreak;
  } else {
    next = "focus";
    auto = c.autoFocus;
  }
  st = fresh(next, st.round);
  if (auto && !stale) {
    st.running = true;
    // Tính tiếp từ đúng lúc phiên trước kết thúc: tab bị ẩn có thể làm bộ đếm chạy trễ tới một phút.
    st.endAt = endedAt + st.left;
  }
  if (!heard && !stale) {
    if (c.sound) play("end");
    if (st.running && c.soundStart) play(startKind(next), c.sound ? END_GAP : 0);
  }
  persist();
  scheduleEnd();
  scheduleCall();
  announce(done, next, st.running, stale ? endedAt : null);
  render();
}

function announce(done, next, autoStarted, staleAt) {
  const c = cfg();
  let msg;
  if (done === "focus") {
    const t = statsFor(1);
    msg = "Xong một phiên tập trung (hôm nay " + t.n + "/" + c.goal + "). " + MODES[next].label + " " + c[next] + " phút"
      + (autoStarted ? " đã bắt đầu." : ": bấm Bắt đầu khi sẵn sàng.");
    if (t.n === c.goal) msg += " Bạn đã đạt mục tiêu hôm nay!";
  } else {
    msg = "Hết giờ nghỉ. " + (autoStarted ? "Phiên tập trung mới đã bắt đầu." : "Bấm Bắt đầu để vào phiên tập trung tiếp.");
  }
  if (staleAt) {
    const d = new Date(staleAt);
    msg = MODES[done].label + " đã kết thúc lúc " + d.getHours() + ":" + String(d.getMinutes()).padStart(2, "0") + ". "
      + (done === "focus" ? "Đã tính một pomodoro." : "");
  }
  toast(msg, "ok");
  if (c.notify && "Notification" in window && Notification.permission === "granted" && (document.hidden || !document.hasFocus())) {
    try { new Notification("Pomodoro · " + MODES[done].label, { body: msg, icon: "/static/favicon.svg", tag: "tdtt-pomo" }); } catch (e) { /* bỏ qua */ }
  }
  root.classList.add("flash");
  clearTimeout(flashTimer);
  flashTimer = setTimeout(() => root.classList.remove("flash"), 4000);
}

// ---- Âm báo (tự tạo bằng Web Audio, không cần tệp âm thanh) ---------------------
//   end         hết phiên: chuông cao, hai hồi ba tiếng (khoảng 4 giây)
//   startFocus  bắt đầu phiên tập trung: chuỗi bốn nốt cao đi lên, chơi hai lần (khoảng 2 giây)
//   startBreak  bắt đầu giờ nghỉ: ba nốt ngân dài đi lên, êm hơn (khoảng 3 giây)
// Âm hết phiên được xếp lịch trước trên đồng hồ của AudioContext, nên kêu đúng giờ cả khi tab bị ẩn
// (trình duyệt làm chậm setInterval của tab ẩn, nhưng không làm chậm âm thanh đã xếp lịch).

const STALE_MS = 3 * 60000;
const END_GAP = 4.2;          // giây giữa lúc bắt đầu chuông hết phiên và âm bắt đầu phiên kế
let pending = [];             // các nốt đã xếp lịch cho lúc hết phiên
let soundFor = null;          // endAt của phiên đã được xếp lịch âm báo
let master = null;            // bộ nén đặt trước loa
export const soundLog = [];   // nhật ký âm đã phát hoặc xếp lịch {kind, delay}, dùng khi kiểm thử

// Mỗi tiếng chuông: âm chính cao + bội âm sáng, ngân dài.
const bell = (a, t, f, v) => [
  tone(a, t, f, 1.8, v, "sine"),
  tone(a, t, f * 2, 1.0, v * 0.35, "triangle"),
  tone(a, t, f * 2.76, 0.6, v * 0.2, "sine"),
];

const PATTERNS = {
  end: (a, t, v) => [0, 0.38, 0.76, 1.9, 2.28, 2.66].flatMap((d, i) => bell(a, t + d, i % 3 === 2 ? 1568 : 1318.5, v)),
  startFocus: (a, t, v) => [0, 0.95].flatMap((d) =>
    [1046.5, 1318.5, 1568, 2093].map((f, i) => tone(a, t + d + i * 0.14, f, i === 3 ? 0.7 : 0.4, v * 0.85, "triangle"))),
  callBack: (a, t, v) => [0, 0.55, 1.1, 1.65, 2.2, 2.75].flatMap((d, i) => bell(a, t + d, i % 2 ? 1174.66 : 1568, v)),
  startBreak: (a, t, v) => [783.99, 1046.5, 1318.5].flatMap((f, i) => [
    tone(a, t + i * 0.45, f, 1.6, v * 0.8, "sine"),
    tone(a, t + i * 0.45, f * 2, 0.8, v * 0.2, "sine"),
  ]),
};

function startKind(mode) {
  return mode === "focus" ? "startFocus" : "startBreak";
}

function unlockAudio() {
  const AC = window.AudioContext || window.webkitAudioContext;
  if (!AC) return null;
  if (!audio) {
    audio = new AC();
    // Mọi nốt đi qua một bộ nén: nhiều nốt chồng nhau vẫn to rõ mà không bị rè.
    master = audio.createDynamicsCompressor();
    master.threshold.value = -10;
    master.knee.value = 6;
    master.ratio.value = 8;
    master.connect(audio.destination);
    // Âm thanh chuyển sang trạng thái chạy (thường chậm hơn lời gọi một chút): xếp lại lịch âm báo.
    audio.addEventListener("statechange", () => { if (audio.state === "running") scheduleEnd(); });
  }
  if (audio.state === "suspended") audio.resume().catch(() => {});
  return audio;
}

// Trình duyệt chỉ cho phát âm thanh sau khi người dùng đã thao tác trên trang.
function audible() {
  if (!audio) return false;
  if (audio.state === "running") return true;
  const act = navigator.userActivation;
  return !act || act.isActive;
}

function tone(a, at, freq, dur, vol, type) {
  const osc = a.createOscillator();
  const gain = a.createGain();
  osc.type = type;
  osc.frequency.value = freq;
  gain.gain.setValueAtTime(0.0001, at);
  gain.gain.exponentialRampToValueAtTime(Math.max(vol, 0.0002), at + 0.015);
  gain.gain.exponentialRampToValueAtTime(0.0001, at + dur);
  osc.connect(gain).connect(master || a.destination);
  osc.start(at);
  osc.stop(at + dur + 0.05);
  return osc;
}

function play(kind, delay = 0) {
  soundLog.push({ kind, delay: Math.round(delay * 10) / 10 });
  const vol = (cfg().volume / 100) * 0.55;
  if (vol <= 0 || !audible()) return [];
  return PATTERNS[kind](audio, audio.currentTime + 0.05 + delay, vol);
}

function cancelPending() {
  for (const osc of pending) {
    try { osc.stop(); } catch (e) { /* nốt đã dừng */ }
  }
  pending = [];
  soundFor = null;
}

// Xếp lịch trước âm hết phiên (và âm bắt đầu phiên kế nếu phiên kế tự chạy).
function scheduleEnd() {
  cancelPending();
  const c = cfg();
  if (!st.running || !audible() || (!c.sound && !c.soundStart)) return;
  const delay = (st.endAt - Date.now()) / 1000;
  if (delay < 0.3) return;   // sắp hết giờ: để complete() tự phát
  const next = st.mode === "focus" ? nextAfterFocus(st.round + 1) : "focus";
  const auto = st.mode === "focus" ? c.autoBreak : c.autoFocus;
  if (c.sound) pending.push(...play("end", delay));
  if (auto && c.soundStart) pending.push(...play(startKind(next), delay + (c.sound ? END_GAP : 0)));
  soundFor = st.endAt;
}

// ---- Gọi quay lại khi rời trang -------------------------------------------------
// Rời trang = tab bị ẩn (chuyển tab, thu nhỏ) hoặc cửa sổ trình duyệt mất tiêu điểm (sang ứng dụng khác).
// Sau mỗi `callAfter` phút vắng mặt (tối đa 3 lần): hồi chuông "ding-dong", thông báo trình duyệt (nếu đã bật)
// và tiêu đề tab đổi thành lời nhắc. Âm được xếp lịch trên đồng hồ âm thanh nên kêu đúng giờ dù tab bị ẩn.

const CALL_REPEAT = 3;
let awaySince = null;         // thời điểm bắt đầu rời trang, null khi đang ở trang
let calling = false;          // đã gọi mà người học chưa quay lại
let callPending = [];
let callTimers = [];

function isAway() {
  return document.hidden || !document.hasFocus();
}

function cancelCall() {
  for (const osc of callPending) {
    try { osc.stop(); } catch (e) { /* nốt đã dừng */ }
  }
  callPending = [];
  callTimers.forEach(clearTimeout);
  callTimers = [];
}

function scheduleCall() {
  cancelCall();
  const c = cfg();
  if (awaySince === null || !c.callBack) return;
  if (!c.callInBreak && st.running && st.mode !== "focus") return;   // đang nghỉ: để chuông hết giờ nghỉ gọi
  const step = c.callAfter * 60000;
  for (let k = 1; k <= CALL_REPEAT; k++) {
    const delay = awaySince + k * step - Date.now();
    if (delay <= 0) continue;
    if (audio && audio.state === "running") callPending.push(...play("callBack", delay / 1000));
    callTimers.push(setTimeout(callFired, delay));
  }
}

function awayText() {
  const min = Math.max(1, Math.round((Date.now() - awaySince) / 60000));
  return "Bạn đã rời trang " + min + " phút." + (st.running && st.mode === "focus" ? " Phiên tập trung vẫn đang chạy." : "");
}

function callFired() {
  if (awaySince === null) return;
  calling = true;
  const c = cfg();
  if (c.notify && "Notification" in window && Notification.permission === "granted") {
    try { new Notification("Quay lại học thôi!", { body: awayText(), icon: "/static/favicon.svg", tag: "tdtt-callback", requireInteraction: true }); } catch (e) { /* bỏ qua */ }
  }
  live();
}

function onPresence() {
  if (isAway()) {
    if (awaySince === null) {
      awaySince = Date.now();
      scheduleCall();
    }
    return;
  }
  if (awaySince === null) return;
  if (calling) toast(awayText().replace("đã rời", "vừa rời") + " Tiếp tục nào!", "ok");
  awaySince = null;
  calling = false;
  cancelCall();
  live();
}

// ---- Giao diện ----------------------------------------------------------------

function fmt(ms) {
  const s = Math.ceil(ms / 1000);
  return String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0");
}

// Cập nhật phần thay đổi mỗi giây (không vẽ lại cả bảng).
function live() {
  const left = remaining();
  const pct = st.total ? Math.min(100, Math.max(0, ((st.total - left) / st.total) * 100)) : 0;
  timeEl.textContent = fmt(left);
  progEl.style.transform = "scaleX(" + pct / 100 + ")";
  if (panel) {
    const big = panel.querySelector(".pomo-big");
    if (big) big.textContent = fmt(left);
    const bar = panel.querySelector(".pomo-panel-bar i");
    if (bar) bar.style.transform = "scaleX(" + pct / 100 + ")";
  }
  document.title = calling ? "🔔 Quay lại học nào! · " + baseTitle
    : st.running && cfg().title ? fmt(left) + " " + MODES[st.mode].label + " · " + baseTitle : baseTitle;
}

function tick() {
  if (st.running && Date.now() >= st.endAt) complete();
  live();
}

function render() {
  root.dataset.mode = st.mode;
  root.classList.toggle("running", st.running);
  root.classList.toggle("idle", untouched());
  labelEl.textContent = MODES[st.mode].label;
  clear(playBtn).appendChild(icon(st.running ? "pause" : "play", 14));
  playBtn.title = (st.running ? "Tạm dừng" : "Bắt đầu") + " (Alt+P)";
  playBtn.setAttribute("aria-label", st.running ? "Tạm dừng" : "Bắt đầu");
  root.querySelector(".pomo-main").setAttribute("aria-expanded", open ? "true" : "false");
  if (panel) panel.remove();
  panel = open ? buildPanel() : null;
  if (panel) root.appendChild(panel);
  live();
}

function numberField(key, label, unit) {
  const [lo, hi] = LIMITS[key];
  const input = h("input", { type: "number", min: lo, max: hi, step: 1, value: cfg()[key], "aria-label": label });
  input.addEventListener("change", () => {
    const v = Math.round(Number(input.value));
    cfg()[key] = Number.isFinite(v) ? Math.min(hi, Math.max(lo, v)) : DEFAULTS[key];
    settingsChanged();
  });
  return h("label", { class: "pomo-field" }, h("span", null, label), h("span", { class: "pomo-input" }, input, unit ? h("small", null, unit) : null));
}

function toggleField(key, label, onOn) {
  const box = h("input", { type: "checkbox", checked: !!cfg()[key] });
  box.addEventListener("change", () => {
    if (box.checked && onOn) { onOn(box); return; }
    cfg()[key] = box.checked;
    settingsChanged();
  });
  return h("label", { class: "pomo-check" }, box, h("span", null, label));
}

function askNotify(box) {
  if (!("Notification" in window)) {
    box.checked = false;
    toast("Trình duyệt này không hỗ trợ thông báo.", "bad");
    return;
  }
  if (Notification.permission === "denied") {
    box.checked = false;
    toast("Trình duyệt đang chặn thông báo của trang này. Hãy cho phép trong phần cài đặt trang của trình duyệt.", "bad");
    return;
  }
  Notification.requestPermission().then((perm) => {
    cfg().notify = perm === "granted";
    if (perm !== "granted") toast("Chưa được phép hiện thông báo.", "bad");
    settingsChanged();
  });
}

// Đổi cài đặt: áp dụng ngay cho phiên chưa bắt đầu, phiên đang chạy giữ nguyên tới khi hết.
function settingsChanged() {
  save();
  if (untouched()) st = fresh(st.mode, st.round);
  commit();
}

function buildPanel() {
  const c = cfg();
  const t1 = statsFor(1);
  const t7 = statsFor(7);
  const inCycle = st.round % c.every;
  const status = st.running ? "Đang chạy" : untouched() ? "Sẵn sàng" : "Tạm dừng";

  const tabs = h("div", { class: "pomo-tabs", role: "tablist" }, Object.entries(MODES).map(([id, m]) =>
    h("button", { class: "pill" + (st.mode === id ? " on" : ""), type: "button", role: "tab", "aria-selected": st.mode === id ? "true" : "false", onclick: () => setMode(id) }, m.tab)));

  const dots = h("div", { class: "pomo-dots", title: "Nghỉ dài sau mỗi " + c.every + " phiên tập trung" },
    Array.from({ length: c.every }, (_, i) => h("i", { class: i < inCycle ? "on" : "" })),
    h("span", { class: "muted small" }, st.mode === "focus" ? "Phiên " + (inCycle + 1) + "/" + c.every + " trước nghỉ dài" : inCycle + "/" + c.every + " phiên trong vòng này"));

  const settings = h("details", { class: "pomo-settings", open: settingsOpen },
    h("summary", null, "Cài đặt"),
    h("div", { class: "pomo-presets" }, PRESETS.map(([label, vals]) => h("button", {
      class: "pill" + (Object.entries(vals).every(([k, v]) => c[k] === v) ? " on" : ""), type: "button",
      onclick: () => { Object.assign(c, vals); settingsChanged(); },
    }, label))),
    h("div", { class: "pomo-grid" },
      numberField("focus", "Tập trung", "phút"),
      numberField("short", "Nghỉ ngắn", "phút"),
      numberField("long", "Nghỉ dài", "phút"),
      numberField("every", "Nghỉ dài sau", "phiên"),
      numberField("goal", "Mục tiêu mỗi ngày", "phiên"),
      numberField("callAfter", "Gọi quay lại sau", "phút")),
    toggleField("autoBreak", "Tự bắt đầu giờ nghỉ khi hết phiên tập trung"),
    toggleField("autoFocus", "Tự bắt đầu phiên tập trung khi hết giờ nghỉ"),
    toggleField("title", "Hiện thời gian trên tiêu đề tab"),
    toggleField("notify", "Thông báo của trình duyệt khi đang ở tab khác", askNotify),
    toggleField("sound", "Âm báo khi hết phiên (chuông cao, hai hồi)"),
    toggleField("soundStart", "Âm báo khi bắt đầu phiên (tập trung: chuỗi nốt cao đi lên, nghỉ: ba nốt ngân dài)"),
    toggleField("callBack", "Gọi quay lại khi rời trang quá " + c.callAfter + " phút (chuông ding-dong, nhắc tối đa 3 lần)"),
    toggleField("callInBreak", "Gọi cả khi đang trong giờ nghỉ"),
    h("div", { class: "pomo-volume" + (c.sound || c.soundStart ? "" : " off") },
      h("span", { class: "muted small" }, "Âm lượng"),
      (() => {
        const r = h("input", { type: "range", min: 0, max: 100, step: 5, value: c.volume, "aria-label": "Âm lượng" });
        r.addEventListener("change", () => { c.volume = Number(r.value); save(); unlockAudio(); scheduleEnd(); play("startFocus"); });
        return r;
      })()),
    h("div", { class: "pomo-listen" }, h("span", { class: "muted small" }, "Nghe thử:"),
      [["end", "Hết phiên"], ["startFocus", "Bắt đầu tập trung"], ["startBreak", "Bắt đầu nghỉ"], ["callBack", "Gọi quay lại"]].map(([kind, label]) =>
        h("button", { class: "link-btn", type: "button", onclick: () => { unlockAudio(); play(kind); } }, label))),
    h("button", {
      class: "ghost-btn", type: "button",
      onclick: () => { S.progress.settings.pomo = Object.assign({}, DEFAULTS); settingsChanged(); },
    }, "Khôi phục mặc định"));
  settings.addEventListener("toggle", () => { settingsOpen = settings.open; });

  return h("div", { class: "pomo-panel", role: "dialog", "aria-label": "Đồng hồ Pomodoro" },
    tabs,
    h("div", { class: "pomo-face" },
      h("div", { class: "pomo-big" }, fmt(remaining())),
      h("div", { class: "muted small" }, MODES[st.mode].label + ", " + status)),
    h("div", { class: "bar pomo-panel-bar" }, h("i")),
    h("div", { class: "pomo-actions" },
      h("button", { class: "btn primary", type: "button", onclick: toggle }, icon(st.running ? "pause" : "play", 15), st.running ? "Tạm dừng" : untouched() ? "Bắt đầu" : "Tiếp tục"),
      h("button", { class: "btn", type: "button", onclick: reset, title: "Đặt lại phiên này" }, icon("repeat", 15), "Đặt lại"),
      h("button", { class: "btn", type: "button", onclick: skip, title: "Sang phiên kế tiếp, không tính phiên này" }, icon("arrow", 15), "Bỏ qua"),
      h("button", { class: "btn", type: "button", onclick: () => addMinutes(5), title: "Thêm 5 phút cho phiên này" }, "+5 phút")),
    dots,
    h("div", { class: "pomo-today" },
      h("div", { class: "row-between" }, h("b", null, "Hôm nay: " + t1.n + "/" + c.goal + " phiên"), h("span", { class: "muted small" }, fmtMinutes(t1.min) + " tập trung")),
      h("div", { class: "bar" + (t1.n >= c.goal ? " ok" : "") }, h("i", { style: { transform: "scaleX(" + Math.min(1, t1.n / c.goal) + ")" } })),
      h("div", { class: "muted small" }, "7 ngày qua: " + t7.n + " phiên, " + fmtMinutes(t7.min))),
    st.running && (c.sound || c.soundStart) && !(audio && audio.state === "running")
      ? h("div", { class: "note warn small" }, "Trình duyệt chưa cho phát âm thanh sau khi tải lại trang. Bấm vào trang một lần để bật lại âm báo.")
      : null,
    settings,
    h("div", { class: "muted small" }, "Phím tắt: Alt+P để bắt đầu / tạm dừng."));
}

// Mở/đóng bảng. Bấm chuột (`animated`) thì bảng nở ra từ nút ở góc trên bên phải và thu về đó;
// dùng bàn phím thì tức thì. Lúc đóng nhanh hơn lúc mở.
function setOpen(flag, animated) {
  const closing = open && !flag && animated ? panel : null;
  open = flag;
  if (closing) {
    panel = null;   // để render() không gỡ ngay: bảng cũ tự gỡ sau khi mờ đi
    closing.classList.add("leaving");
    const out = animate(closing, [{ opacity: 1, transform: "scale(1)" }, { opacity: 0, transform: "scale(.97)" }], { duration: ms("--dur-press"), fill: "forwards" });
    if (out) out.finished.then(() => closing.remove(), () => closing.remove());
    else closing.remove();
  }
  render();
  if (flag && animated && panel) animate(panel, [{ opacity: 0, transform: "scale(.96)" }, { opacity: 1, transform: "scale(1)" }], { duration: ms("--dur-fast") });
}

export function initPomodoro() {
  const s = S.progress.settings || (S.progress.settings = {});
  s.pomo = Object.assign({}, DEFAULTS, s.pomo || {});
  if (!S.progress.pomo) S.progress.pomo = {};
  st = load() || fresh("focus", 0);

  timeEl = h("span", { class: "pomo-time" });
  labelEl = h("span", { class: "pomo-label" });
  progEl = h("i", { class: "pomo-prog" });
  playBtn = h("button", { class: "pomo-play", type: "button", onclick: (e) => { e.stopPropagation(); toggle(); } });
  root = h("div", { class: "pomo", id: "pomo" },
    h("div", { class: "pomo-pill" },
      h("button", { class: "pomo-main", type: "button", title: "Đồng hồ Pomodoro", "aria-haspopup": "dialog", onclick: (e) => setOpen(!open, e.detail !== 0) },
        h("span", { class: "pomo-dot" }), timeEl, labelEl),
      playBtn,
      progEl));
  document.body.appendChild(root);

  document.addEventListener("pointerdown", (e) => {
    const t = e.target;
    if (open && !root.contains(t) && !(t instanceof Element && t.closest(".modal-back"))) setOpen(false, true);
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && open) setOpen(false, false);
    if (e.altKey && !e.ctrlKey && !e.metaKey && (e.code === "KeyP" || (e.key || "").toLowerCase() === "p")) { e.preventDefault(); toggle(); }
  });
  // Trang mở ở nhiều tab: tab này theo trạng thái tab kia vừa ghi.
  document.addEventListener("visibilitychange", onPresence);
  window.addEventListener("blur", onPresence);
  window.addEventListener("focus", onPresence);
  window.addEventListener("storage", (e) => {
    if (e.key !== KEY) return;
    const shared = load();
    if (shared) { st = shared; scheduleEnd(); render(); }
  });
  // Sau khi tải lại trang, âm thanh chỉ được bật ở thao tác đầu tiên: bật rồi xếp lại lịch âm báo.
  const wake = () => {
    if (audio && audio.state === "running") return;
    const ctx = unlockAudio();
    if (ctx) ctx.resume().then(() => { scheduleEnd(); if (open) render(); }).catch(() => {});
  };
  document.addEventListener("pointerdown", wake, true);
  document.addEventListener("keydown", wake, true);
  render();
  setInterval(tick, 500);
  tick();
}
