// Điểm khởi động: nạp dữ liệu, điều hướng theo hash, vẽ thanh bên (màn hình rộng) và thanh tab dưới đáy (màn hình hẹp).

import { h, clear, icon, fmtDate } from "./util.js";
import * as store from "./store.js";
import * as views from "./views.js";
import { dashboard } from "./home.js";
import { stats } from "./stats.js";
import { mockList, mockView, stopTimer } from "./mock.js";
import { rongList, rongProblem } from "./rong.js";
import { EXAM_NAMES } from "./route.js";
import { initPomodoro } from "./pomodoro.js";
import { viewTransition, byPointer, fromPointer, play, ms, token, motionChoice, setMotion } from "./motion.js";

const root = document.documentElement;
const main = document.getElementById("main");
const nav = document.getElementById("nav");
const tree = document.getElementById("tree");

// Mục có `tab: true` nằm trên thanh tab của màn hình hẹp; các mục còn lại nằm trong bảng "Thêm".
const NAV = [
  { group: "Học", items: [
    { id: "", label: "Hôm nay", icon: "home", tab: true },
    { id: "plan", label: "Lộ trình", icon: "map", also: ["day"], tab: true },
    { id: "review", label: "Ôn câu sai", icon: "repeat", badge: () => store.dueQuestions().length, tab: true },
  ] },
  { group: "Luyện", items: [
    { id: "practice", label: "Luyện theo chủ đề", icon: "target" },
    { id: "rong", label: "Luyện rồng", icon: "fire", tab: true },
    { id: "mock", label: "Thi thử", icon: "clock" },
    { id: "play", label: "Sân chơi code", icon: "code" },
  ] },
  { group: "Theo dõi", items: [
    { id: "stats", label: "Thống kê", icon: "chart" },
    { id: "docs", label: "Tài liệu", icon: "book" },
  ] },
];
const ALL = NAV.flatMap((g) => g.items);

const currentSection = () => location.hash.replace(/^#\/?/, "").split("/")[0] || "";
const isOn = (item, section) => item.id === section || (item.also || []).includes(section);
const isMini = () => root.dataset.side === "mini";

function navLink(item, section, extraClass) {
  const on = isOn(item, section);
  const count = item.badge ? item.badge() : 0;
  return h("a", {
    class: "nav-item" + (on ? " on" : "") + (extraClass ? " " + extraClass : ""), href: "#/" + item.id,
    title: item.label, "aria-current": on ? "page" : null,
  }, icon(item.icon), h("span", { class: "nav-label" }, item.label),
  count ? h("span", { class: "badge", title: count + " câu đến hạn ôn" }, String(count)) : null);
}

function drawNav(section) {
  clear(nav);
  for (const group of NAV) {
    nav.appendChild(h("div", { class: "nav-group", role: "group", "aria-label": group.group },
      h("div", { class: "nav-group-label", "aria-hidden": "true" }, group.group),
      group.items.map((item) => navLink(item, section, item.tab ? "bar-item" : ""))));
  }
  // Màn hình hẹp: mục không có chỗ trên thanh tab nằm sau nút "Thêm"; nút sáng lên khi đang ở một mục như vậy.
  const inMore = ALL.some((item) => !item.tab && isOn(item, section));
  nav.appendChild(h("button", {
    class: "nav-item bar-item nav-more" + (inMore ? " on" : ""), type: "button", "aria-haspopup": "dialog", "aria-expanded": sheet ? "true" : "false",
    onclick: () => (sheet ? closeSheet() : openSheet()),
  }, icon("more"), h("span", { class: "nav-label" }, "Thêm")));

  drawTree(section);
  drawStatus();
}

// ---- Cây lộ trình (màn hình rộng): mỗi ngày học là một "tệp" trong thư mục giai đoạn -----------

const treeOpen = {};   // giai đoạn người học tự mở/đóng trong lần mở trang này: id -> true/false

function drawTree(section) {
  if (!S().content) return;
  const cur = store.currentDay();
  const parts = location.hash.replace(/^#\/?/, "").split("/");
  const viewing = section === "day" ? Number(parts[1]) : null;
  const keep = tree.scrollTop;
  clear(tree);
  tree.appendChild(h("div", { class: "tree-head" }, h("span", { class: "lbl" }, "lộ trình"),
    h("span", { class: "lbl" }, store.daysDone() + "/" + S().content.days.length)));
  for (const phase of S().content.phases) {
    const open = phase.id in treeOpen ? treeOpen[phase.id] : !cur || phase.days.includes(cur.day) || (viewing && phase.days.includes(viewing));
    const done = phase.days.filter((n) => store.dayState(store.dayByNumber(n)).done).length;
    const box = h("details", { class: "tree-phase", open: open ? true : null },
      h("summary", null, icon("chevron", 13), h("span", null, "giai-doan-" + phase.id + "/"), h("span", { class: "tree-tag" }, done + "/" + phase.days.length)));
    box.addEventListener("toggle", () => { treeOpen[phase.id] = box.open; });
    for (const n of phase.days) {
      const day = store.dayByNumber(n);
      const st = store.dayState(day);
      const isCur = !!cur && cur.day === n;
      const mark = st.done ? "✓" : isCur ? "▸" : st.started ? "•" : "";
      const state = st.done ? "đã xong" : isCur ? "buổi hôm nay" : st.started ? "đang học dở" : "chưa học";
      const last = n === phase.days[phase.days.length - 1];
      box.appendChild(h("a", {
        class: "tree-item" + (st.done ? " done" : "") + (isCur ? " cur" : "") + (!st.done && !isCur && st.started ? " started" : "") + (viewing === n ? " at" : ""),
        href: "#/day/" + n, title: "Ngày " + n + ": " + day.title + " (" + state + ")", "aria-current": viewing === n ? "page" : null,
      }, h("span", { class: "tree-mark", "aria-hidden": "true" }, mark), h("span", { class: "tree-n" }, String(n).padStart(2, "0")),
      h("span", { class: "tree-name" }, day.type === "mock" ? "Thi thử: " + day.title.replace(/^Thi thử\s*/, "") : day.title),
      isCur ? h("span", { class: "tree-tag head" }, "hôm nay") : last ? h("span", { class: "tree-tag exam" }, EXAM_NAMES[phase.id] ? "kỳ thi" : "hết") : null));
    }
    tree.appendChild(box);
  }
  tree.scrollTop = keep;
}

// ---- Thanh trạng thái: Python, chuỗi ngày, ngày đang học, câu đến hạn, kỳ thi ------------------

const S = () => store.S;
const bar = document.getElementById("statusbar");

function drawStatus() {
  if (!S().content) return;
  const run = bar.querySelector(".sb-run");
  if (!run.firstChild) run.append(h("i", { "aria-hidden": "true" }), store.OFFLINE ? "Python trong app" : "Python trên máy");
  const cur = store.currentDay();
  bar.querySelector(".sb-day").textContent = cur ? "ngày " + cur.day + "/" + S().content.days.length : "đã xong lộ trình";
  const due = store.dueQuestions().length;
  const dueEl = bar.querySelector(".sb-due");
  dueEl.textContent = due ? due + " câu đến hạn ôn" : "";
  const exam = bar.querySelector(".sb-exam");
  clear(exam);
  const date = S().progress.settings.examDate;
  const left = store.examCountdown();
  if (date && left >= 0) {
    const phase = S().content.phases.find((p) => cur && p.days.includes(cur.day)) || S().content.phases[0];
    exam.append((EXAM_NAMES[phase.id] || "Kỳ thi") + ": " + fmtDate(date) + ", ", h("b", null, left ? "còn " + left + " ngày" : "hôm nay"));
  }

  const streak = store.streak();
  const box = document.getElementById("side-streak");
  if (box.dataset.streak === String(streak)) return;   // không đổi thì giữ nguyên (hiệu ứng trên ngọn lửa không bị cắt ngang)
  box.dataset.streak = String(streak);
  clear(box);
  box.title = streak ? "Chuỗi " + streak + " ngày học liên tiếp" : "Hôm nay chưa học";
  box.classList.toggle("none", !streak);
  box.appendChild(icon("fire", 16));
  if (streak) box.append(h("span", { class: "streak-word" }, "chuỗi "), h("b", null, String(streak)), h("span", { class: "streak-word" }, " ngày"));
  else box.appendChild(h("span", { class: "streak-word" }, "hôm nay chưa học"));
}

// ---- Bảng "Thêm" trên màn hình hẹp ------------------------------------------

let sheet = null;

function closeSheet(instant) {
  if (!sheet) return;
  const el = sheet;
  sheet = null;
  if (instant || root.dataset.motion === "off") el.remove();
  else {
    el.classList.add("leaving");
    setTimeout(() => el.remove(), 320);
  }
  const more = nav.querySelector(".nav-more");
  if (more) more.setAttribute("aria-expanded", "false");
}

function openSheet() {
  const section = currentSection();
  const themeRow = h("button", { class: "nav-item", type: "button", onclick: (e) => { toggleTheme(e); closeSheet(); } },
    icon(root.dataset.theme === "dark" ? "sun" : "moon"),
    h("span", { class: "nav-label" }, root.dataset.theme === "dark" ? "Đổi sang nền sáng" : "Đổi sang nền tối"));
  sheet = h("div", { class: "sheet-back", onclick: (e) => { if (e.target === e.currentTarget) closeSheet(); } },
    h("div", { class: "sheet", role: "dialog", "aria-modal": "true", "aria-label": "Các mục khác" },
      h("div", { class: "sheet-list" }, ALL.filter((item) => !item.tab).map((item) => navLink(item, section))),
      h("div", { class: "sheet-foot" }, themeRow,
        h("div", { class: "sheet-row" }, h("span", { class: "ctl-label" }, "Chuyển động"), motionChooser(true)))));
  document.body.appendChild(sheet);
  const more = nav.querySelector(".nav-more");
  if (more) more.setAttribute("aria-expanded", "true");
}

document.addEventListener("keydown", (e) => {
  if (e.key !== "Escape") return;
  if (sheet) closeSheet(true);   // đóng bằng phím: tức thì
  if (prefs) { closePrefs(true); prefsBtn.focus(); }
});

// ---- Mức chuyển động: Theo máy / Đầy đủ / Giảm / Tắt ---------------------------

const MOTION = [
  ["auto", "Theo máy", () => "Theo cài đặt của máy, hiện là " + (window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "giảm" : "đầy đủ")],
  ["full", "Đầy đủ", () => "Mọi hiệu ứng của trang"],
  ["reduce", "Giảm", () => "Chỉ mờ dần, không dịch chuyển"],
  ["off", "Tắt", () => "Không có hiệu ứng nào"],
];

// Nhóm lựa chọn kiểu radio. `compact`: một hàng nút (bảng "Thêm" trên màn hình hẹp); không thì danh sách có chú thích.
function motionChooser(compact) {
  const group = h("div", { class: "choice" + (compact ? " compact" : ""), role: "radiogroup", "aria-label": "Mức chuyển động" });
  const items = MOTION.map(([id, label, note]) => h("button", { class: "choice-item", type: "button", role: "radio", onclick: () => pick(id) },
    h("span", { class: "choice-dot" }),
    h("span", { class: "choice-text" }, h("b", null, label), compact ? null : h("span", { class: "muted small" }, note()))));
  // Cập nhật tại chỗ (không dựng lại nút) để tiêu điểm bàn phím không bị mất sau mỗi lần chọn.
  function sync() {
    const cur = motionChoice();
    items.forEach((el, i) => {
      const on = MOTION[i][0] === cur;
      el.setAttribute("aria-checked", String(on));
      el.tabIndex = on ? 0 : -1;
    });
  }
  function pick(id) {
    setMotion(id);
    sync();
  }
  group.addEventListener("keydown", (e) => {
    const step = e.key === "ArrowDown" || e.key === "ArrowRight" ? 1 : e.key === "ArrowUp" || e.key === "ArrowLeft" ? -1 : 0;
    if (!step) return;
    e.preventDefault();
    const i = (items.indexOf(document.activeElement) + step + items.length) % items.length;
    pick(MOTION[i][0]);
    items[i].focus();
  });
  group.append(...items);
  sync();
  return group;
}

// Bảng nhỏ mọc ra từ nút ở chân thanh bên (gốc co giãn ở góc dưới bên trái, sát nút).
const prefsBtn = document.getElementById("prefs-btn");
let prefs = null;

function outsidePrefs(e) {
  if (prefs && !prefs.contains(e.target) && !prefsBtn.contains(e.target)) closePrefs(false);
}

function closePrefs(instant) {
  if (!prefs) return;
  const el = prefs;
  prefs = null;
  prefsBtn.setAttribute("aria-expanded", "false");
  document.removeEventListener("pointerdown", outsidePrefs, true);
  // Rời đi nhanh hơn lúc xuất hiện; đóng bằng phím thì biến mất ngay.
  const out = instant ? null : play(el, [{ opacity: 1, transform: "scale(1)" }, { opacity: 0, transform: "scale(.97)" }], { duration: ms("--dur-press"), fill: "forwards" });
  if (!out) { el.remove(); return; }
  el.classList.add("leaving");
  out.finished.then(() => el.remove(), () => el.remove());
}

function openPrefs(animated) {
  // Bảng nằm gọn theo mép thanh bên, ngay trên nút; gốc co giãn đặt đúng ở tâm nút để bảng trông như mọc ra từ đó.
  const r = prefsBtn.getBoundingClientRect();
  const left = Math.max(8, Math.min(r.left, 12));
  prefs = h("div", {
    class: "pop", role: "dialog", "aria-label": "Mức chuyển động",
    style: { left: left + "px", bottom: window.innerHeight - r.top + 8 + "px", transformOrigin: r.left + r.width / 2 - left + "px 100%" },
  }, h("div", { class: "pop-title" }, "Chuyển động"), motionChooser(false));
  document.body.appendChild(prefs);
  prefsBtn.setAttribute("aria-expanded", "true");
  document.addEventListener("pointerdown", outsidePrefs, true);
  prefs.addEventListener("focusout", (e) => {
    if (prefs && e.relatedTarget && !prefs.contains(e.relatedTarget) && e.relatedTarget !== prefsBtn) closePrefs(true);
  });
  if (animated) play(prefs, [{ opacity: 0, transform: "scale(.96)" }, { opacity: 1, transform: "scale(1)" }], { duration: ms("--dur-fast") });
  else prefs.querySelector('[aria-checked="true"]').focus();   // mở bằng phím: đưa tiêu điểm vào lựa chọn đang bật
}

prefsBtn.addEventListener("click", (e) => (prefs ? closePrefs(!fromPointer(e)) : openPrefs(fromPointer(e))));

// ---- Điều hướng ---------------------------------------------------------------

// Đổi trang bằng con trỏ: trang cũ mờ đi trong lúc trang mới hiện ra (thanh bên giống hệt nhau nên trông như đứng yên).
// Tức thì trong các trường hợp còn lại: lần vẽ đầu tiên, vẽ lại tại chỗ (sự kiện do mã phát ra), thao tác bằng phím,
// và khi địa chỉ đổi mà người học chưa bấm gì.
function render(e) {
  if (e && e.isTrusted && byPointer()) viewTransition(() => draw(true), "page");
  else draw(false);
}

// Gạch chân vàng của tab đang mở (trang Buổi học): trượt từ tab cũ sang tab mới.
function tabInk() {
  const el = main.querySelector(".tab.on .tab-ink");
  return el ? { el, box: el.getBoundingClientRect() } : null;
}

function slideInk(from) {
  const to = tabInk();
  if (!from || !to || !to.box.width) return;
  if (Math.abs(to.box.top - from.top) > 2 || Math.abs(to.box.left - from.left) < 1) return;   // khác hàng hoặc không đổi chỗ
  play(to.el, [{ transform: "translateX(" + (from.left - to.box.left) + "px) scaleX(" + from.width / to.box.width + ")" }, { transform: "none" }],
    { duration: ms("--dur-base"), easing: token("--ease-in-out") });
}

function draw(animated) {
  stopTimer();
  closeSheet(true);
  closePrefs(true);
  const parts = location.hash.replace(/^#\/?/, "").split("/").filter(Boolean).map(decodeURIComponent);
  const section = parts[0] || "";
  let view;
  try {
    if (section === "") view = dashboard();
    else if (section === "plan") view = views.plan();
    else if (section === "day") view = views.dayView(parts[1], parts[2], parts[3]);
    else if (section === "review") view = views.review();
    else if (section === "practice") view = views.practice(parts[1], parts[2], parts[3]);
    else if (section === "rong") view = parts[1] ? rongProblem(parts[1]) : rongList();
    else if (section === "mock") view = parts[1] ? mockView(parts[1]) : mockList();
    else if (section === "play") view = views.playground();
    else if (section === "stats") view = stats();
    else if (section === "docs") view = views.docs();
    else view = dashboard();
  } catch (err) {
    console.error(err);
    view = h("div", { class: "page" }, views.emptyState("Trang này đang gặp lỗi khi hiển thị",
      "Chi tiết: " + err.message + ". Tiến độ của bạn không bị ảnh hưởng. Thử tải lại, hoặc về trang Hôm nay.",
      h("button", { class: "btn", type: "button", onclick: () => location.reload() }, "Tải lại trang"),
      h("a", { class: "btn primary", href: "#/" }, "Về trang Hôm nay")));
  }
  const ink = animated ? tabInk() : null;
  clear(main).appendChild(view);
  // Trong phòng thi thử đã có đồng hồ riêng: ẩn Pomodoro (vẫn chạy ngầm) để không che thanh nộp bài.
  document.body.dataset.view = section === "mock" && parts[1] ? "exam" : section || "home";
  drawNav(section);
  if (render.last !== location.hash.split("/").slice(0, 3).join("/")) window.scrollTo(0, 0);
  render.last = location.hash.split("/").slice(0, 3).join("/");
  if (ink) slideInk(ink.box);
}

// Số câu đến hạn trên thanh bên thay đổi khi người học trả lời, nên vẽ lại định kỳ nhẹ nhàng.
main.addEventListener("click", () => setTimeout(() => drawNav(currentSection()), 50));

// ---- Nền sáng/tối, thu gọn thanh bên, bỏ qua tới nội dung ----------------------

const themeBtn = document.getElementById("theme-btn");
const sideBtn = document.getElementById("side-btn");

function remember(key, value) {
  try { localStorage.setItem(key, value); } catch (e) { /* trình duyệt chặn lưu trữ: chỉ áp dụng cho lần mở này */ }
}

function labelButton(btn, name, text) {
  clear(btn).appendChild(icon(name, 18));
  btn.title = text;
  btn.setAttribute("aria-label", text);
}

function drawTools() {
  const dark = root.dataset.theme === "dark";
  labelButton(themeBtn, dark ? "sun" : "moon", dark ? "Đổi sang nền sáng" : "Đổi sang nền tối");
  labelButton(prefsBtn, "sliders", "Mức chuyển động");
  labelButton(sideBtn, "panel", isMini() ? "Hiện cây lộ trình" : "Ẩn cây lộ trình");
  sideBtn.setAttribute("aria-pressed", isMini() ? "true" : "false");
}

// Đổi nền bằng con trỏ: cả trang mờ chuyển sang màu mới thay vì nháy. Bằng phím: tức thì.
function toggleTheme(e) {
  const apply = () => {
    const next = root.dataset.theme === "dark" ? "light" : "dark";
    root.dataset.theme = next;
    remember("tdtt-theme", next);
    document.querySelector('meta[name="theme-color"]').content = next === "dark" ? "#0e131b" : "#f4f6f9";   // khớp --bg
    drawTools();
  };
  if (fromPointer(e)) viewTransition(apply, "theme");
  else apply();
}

themeBtn.addEventListener("click", toggleTheme);
sideBtn.addEventListener("click", () => {
  root.dataset.side = isMini() ? "full" : "mini";
  remember("tdtt-side", root.dataset.side);
  drawTools();
  drawNav(currentSection());
});
document.getElementById("skip-btn").addEventListener("click", () => main.focus());
drawTools();

async function boot() {
  try {
    await store.init();
  } catch (err) {
    clear(main).appendChild(h("div", { class: "page" }, views.emptyState("Chưa tải được nội dung học",
      err.message + (store.OFFLINE ? " Hãy đóng hẳn app rồi mở lại."
        : " Hãy chắc rằng cửa sổ chạy lệnh python server.py vẫn đang mở, rồi tải lại trang."),
      h("button", { class: "btn primary", type: "button", onclick: () => location.reload() }, "Tải lại trang"))));
    return;
  }
  window.addEventListener("hashchange", render);
  render();
  initPomodoro();
}

boot();
