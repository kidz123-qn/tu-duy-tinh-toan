// Tiện ích chuyển động dùng chung. Không thư viện ngoài: View Transitions API và Web Animations API.
//
// Mức chuyển động (thuộc tính data-motion trên <html>, CSS dựa vào đó):
//   full    đầy đủ
//   reduce  nhẹ: chỉ đổi độ mờ, không dịch chuyển
//   off     tắt hẳn
// Người học chọn trong trang (localStorage "tdtt-motion"); chưa chọn thì theo cài đặt của hệ điều hành.
// Thời lượng và đường cong luôn đọc từ biến CSS trong tokens.css, không viết số trực tiếp ở đây.

const KEY = "tdtt-motion";
const LEVELS = ["full", "reduce", "off"];
const osReduce = window.matchMedia("(prefers-reduced-motion: reduce)");
const root = document.documentElement;

/** Lựa chọn đã lưu: "auto" (theo hệ điều hành) hoặc một mức cụ thể. */
export function motionChoice() {
  try {
    const v = localStorage.getItem(KEY);
    return LEVELS.includes(v) ? v : "auto";
  } catch (e) {
    return "auto";
  }
}

/** Mức đang áp dụng: "full" | "reduce" | "off". */
export function motionLevel() {
  const choice = motionChoice();
  return choice === "auto" ? (osReduce.matches ? "reduce" : "full") : choice;
}

export function applyMotion() {
  root.dataset.motion = motionLevel();
}

export function setMotion(choice) {
  try {
    if (LEVELS.includes(choice)) localStorage.setItem(KEY, choice);
    else localStorage.removeItem(KEY);
  } catch (e) { /* trình duyệt chặn lưu trữ: chỉ áp dụng cho lần mở này */ }
  applyMotion();
}

osReduce.addEventListener("change", applyMotion);

// Mục gập (<details>) mở/đóng bằng phím thì không chạy hiệu ứng: gắn data-instant (CSS tắt transition)
// từ lúc nhấn Enter / dấu cách trên <summary> cho tới khi mục đổi trạng thái xong. Bấm chuột thì gỡ cờ.
const summaryOf = (e) => (e.target instanceof HTMLElement && e.target.tagName === "SUMMARY" ? e.target.parentElement : null);
document.addEventListener("keydown", (e) => {
  const d = (e.key === "Enter" || e.key === " ") && summaryOf(e);
  if (d) d.dataset.instant = "";
}, true);
document.addEventListener("pointerdown", (e) => {
  const d = e.target instanceof Element && e.target.closest("summary");
  if (d && d.parentElement) delete d.parentElement.dataset.instant;
}, true);
document.addEventListener("toggle", (e) => {
  const d = e.target;
  if (d instanceof HTMLElement && "instant" in d.dataset) requestAnimationFrame(() => requestAnimationFrame(() => delete d.dataset.instant));
}, true);

// Thao tác gần nhất đến từ bàn phím hay con trỏ. Việc làm bằng phím (Enter, phím tắt, Alt+mũi tên…) lặp lại
// rất nhiều lần mỗi buổi học nên luôn tức thì: nơi nào sắp chạy hiệu ứng thì hỏi byKeyboard() trước.
let lastInput = "";   // chưa có thao tác nào (vừa tải trang, hoặc mã tự đổi trang)
document.addEventListener("keydown", () => { lastInput = "key"; }, true);
document.addEventListener("pointerdown", () => { lastInput = "pointer"; }, true);

export function byKeyboard() {
  return lastInput === "key";
}

/** Thao tác gần nhất là bấm bằng con trỏ. Đổi trang chỉ mờ chuyển trong trường hợp này. */
export function byPointer() {
  return lastInput === "pointer";
}

/** Sự kiện bấm này có được kèm hiệu ứng không: chỉ khi bấm bằng con trỏ (click do phím sinh ra có detail = 0). */
export function fromPointer(e) {
  return !!e && e.detail !== 0 && !byKeyboard();
}

/** Cuộn tới một phần tử: mượt khi người học vừa bấm bằng con trỏ và mức chuyển động là đầy đủ; còn lại thì tới ngay. */
export function scrollToEl(el, block = "nearest") {
  el.scrollIntoView({ block, behavior: motionLevel() === "full" && byPointer() ? "smooth" : "auto" });
}

/** Đọc một biến CSS, ví dụ token("--ease-out"). */
export function token(name) {
  return getComputedStyle(root).getPropertyValue(name).trim();
}

/** Đọc một biến thời lượng ("220ms", ".2s") ra mili giây. */
export function ms(name) {
  const v = token(name);
  const n = parseFloat(v);
  if (!Number.isFinite(n)) return 0;
  return v.endsWith("ms") ? n : n * 1000;
}

/**
 * Đổi nội dung có mờ chuyển (View Transition): ảnh chụp cũ của trang mờ đi trong lúc ảnh mới hiện ra.
 * Phần nào giống hệt nhau trước và sau (thanh bên, đồng hồ) thì trông như đứng yên.
 * `kind` đặt data-vt trên <html> để CSS chọn thời lượng ("page" hoặc "theme").
 * Tắt chuyển động hoặc trình duyệt không hỗ trợ: gọi `update` ngay và trả về null.
 */
export function viewTransition(update, kind = "page") {
  if (motionLevel() === "off" || !document.startViewTransition) {
    update();
    return null;
  }
  root.dataset.vt = kind;
  const t = document.startViewTransition(update);
  // Lần chuyển bị lần sau chen ngang thì trình duyệt báo AbortError qua `ready`; đó không phải lỗi.
  t.ready.catch(() => {});
  t.finished.finally(() => {
    if (root.dataset.vt === kind) delete root.dataset.vt;
  });
  return t;
}

/** Chạy một chuyển động WAAPI. Mức "off": bỏ qua. Mức "reduce": chỉ giữ phần đổi độ mờ, bỏ thời gian trễ. */
export function play(el, keyframes, options = {}) {
  const level = motionLevel();
  if (level === "off" || !el || !el.animate) return null;
  let frames = keyframes;
  const opts = { duration: ms("--dur-base"), easing: token("--ease-out"), fill: "backwards", ...options };
  if (level === "reduce") {
    frames = keyframes.map((k) => (k.opacity === undefined ? {} : { opacity: k.opacity }));
    if (!frames.some((k) => k.opacity !== undefined)) return null;
    opts.delay = 0;
  }
  return el.animate(frames, opts);
}

/** Xuất hiện: mờ dần và nhích lên `rise` px. */
export function enter(el, { rise = 6, ...options } = {}) {
  return play(el, [{ opacity: 0, transform: "translateY(" + rise + "px)" }, { opacity: 1, transform: "none" }], options);
}

/** Vẽ ra từ trái sang phải (dấu tích). Không có ở mức "reduce". */
export function wipe(el, options = {}) {
  return play(el, [{ clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0 0 0)" }], { duration: ms("--dur-fast"), ...options });
}

/** Nhấn mạnh một nhịp: phóng lên rồi về lại. Không có ở mức "reduce". */
export function pulse(el, { scale = 1.12, ...options } = {}) {
  return play(el, [{ transform: "scale(1)" }, { transform: "scale(" + scale + ")", offset: 0.4 }, { transform: "scale(1)" }],
    { duration: ms("--dur-slow"), ...options });
}

/**
 * Cho một nhóm phần tử xuất hiện lần lượt. Khoảng cách giữa các phần tử ngắn dần (không đều như máy đếm nhịp),
 * tổng thời gian trễ không vượt `cap`; từ phần tử thứ `lead` trở đi thì vào cùng lúc với phần tử thứ `lead`,
 * nên danh sách dài không bắt người học phải chờ.
 */
export function stagger(els, keyframes, { step = 60, cap = 320, lead = 8, ...options } = {}) {
  const list = Array.from(els);
  const n = Math.min(list.length, lead);
  const total = Math.min(cap, step * (n - 1));
  const base = options.delay || 0;
  return list.map((el, i) => {
    const t = n > 1 ? Math.min(i, n - 1) / (n - 1) : 0;
    return play(el, keyframes, { ...options, delay: base + Math.round(total * (1 - (1 - t) * (1 - t))) });
  });
}

/** Đếm số từ `from` tới `to` trong phần tử `el`. Không ở mức "full": hiện luôn số cuối. */
export function countUp(el, from, to, { duration = 600, format = (n) => String(Math.round(n)) } = {}) {
  if (motionLevel() !== "full" || from === to) {
    el.textContent = format(to);
    return;
  }
  el.textContent = format(from);
  const start = performance.now();
  const step = (now) => {
    if (!el.isConnected) { el.textContent = format(to); return; }
    const p = Math.min(1, (now - start) / duration);
    const eased = 1 - Math.pow(1 - p, 4);
    el.textContent = format(from + (to - from) * eased);
    if (p < 1) requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
}
