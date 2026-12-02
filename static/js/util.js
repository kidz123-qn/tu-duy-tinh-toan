// Tiện ích dùng chung: tạo phần tử DOM, ngày tháng, xáo trộn, tô màu Python, Markdown rút gọn.

export function h(tag, attrs, ...children) {
  const el = document.createElement(tag);
  if (attrs) {
    for (const [key, value] of Object.entries(attrs)) {
      if (value === null || value === undefined || value === false) continue;
      if (key === "class") el.className = value;
      else if (key === "html") el.innerHTML = value;
      else if (key === "text") el.textContent = value;
      else if (key === "style" && typeof value === "object") Object.assign(el.style, value);
      else if (key === "dataset") Object.assign(el.dataset, value);
      else if (key.startsWith("on") && typeof value === "function") el.addEventListener(key.slice(2).toLowerCase(), value);
      else if (value === true) el.setAttribute(key, "");
      else el.setAttribute(key, value);
    }
  }
  append(el, children);
  return el;
}

function append(el, children) {
  for (const child of children) {
    if (child === null || child === undefined || child === false) continue;
    if (Array.isArray(child)) append(el, child);
    else if (child instanceof Node) el.appendChild(child);
    else el.appendChild(document.createTextNode(String(child)));
  }
}

export function clear(el) {
  while (el.firstChild) el.removeChild(el.firstChild);
  return el;
}

export function esc(text) {
  return String(text).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}

// ---- Ngày tháng (theo giờ máy người dùng) ---------------------------------

export function isoDate(d) {
  const p = (n) => String(n).padStart(2, "0");
  return d.getFullYear() + "-" + p(d.getMonth() + 1) + "-" + p(d.getDate());
}

export function today() {
  return isoDate(new Date());
}

export function parseDate(s) {
  const [y, m, d] = s.split("-").map(Number);
  return new Date(y, m - 1, d);
}

export function addDays(s, n) {
  const d = parseDate(s);
  d.setDate(d.getDate() + n);
  return isoDate(d);
}

export function daysBetween(a, b) {
  return Math.round((parseDate(b) - parseDate(a)) / 86400000);
}

const WEEKDAYS = ["Chủ nhật", "Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy"];

export function fmtDate(s, withWeekday) {
  const d = parseDate(s);
  const base = d.getDate() + "/" + (d.getMonth() + 1);
  return withWeekday ? WEEKDAYS[d.getDay()] + ", " + base : base;
}

export function fmtClock(sec) {
  sec = Math.max(0, Math.floor(sec));
  const m = Math.floor(sec / 60);
  const s = sec % 60;
  return String(m).padStart(2, "0") + ":" + String(s).padStart(2, "0");
}

// ---- Xáo trộn có hạt giống (để thứ tự phương án ổn định khi tải lại trang) ----

function hashStr(s) {
  let x = 2166136261;
  for (let i = 0; i < s.length; i++) {
    x ^= s.charCodeAt(i);
    x = Math.imul(x, 16777619);
  }
  return x >>> 0;
}

function mulberry32(a) {
  return function () {
    a |= 0; a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

export function shuffle(list, seed) {
  const rnd = seed === undefined ? Math.random : mulberry32(hashStr(String(seed)));
  const out = list.slice();
  for (let i = out.length - 1; i > 0; i--) {
    const j = Math.floor(rnd() * (i + 1));
    [out[i], out[j]] = [out[j], out[i]];
  }
  return out;
}

export function newSeed() {
  return Math.random().toString(36).slice(2, 10);
}

// ---- Tô màu cú pháp Python ------------------------------------------------

const KEYWORDS = new Set(("and as assert async await break class continue def del elif else except finally for from " +
  "global if import in is lambda nonlocal not or pass raise return try while with yield").split(" "));
const CONSTS = new Set(["True", "False", "None"]);
const BUILTINS = new Set(("abs all any bool dict enumerate float input int isinstance iter len list map max min next " +
  "open print range repr reversed round set sorted str sum super tuple type zip help id " +
  "ValueError TypeError IndexError KeyError ZeroDivisionError FileNotFoundError AssertionError RecursionError " +
  "NameError AttributeError StopIteration Exception IOError EOFError KeyboardInterrupt UnboundLocalError").split(" "));

const PY_TOKEN = new RegExp([
  "(?:[rRbBfFuU]{1,2})?(?:\"\"\"[\\s\\S]*?(?:\"\"\"|$)|'''[\\s\\S]*?(?:'''|$))",   // chuỗi ba nháy
  "#[^\\n]*",                                                                       // chú thích
  "(?:[rRbBfFuU]{1,2})?(?:\"(?:\\\\.|[^\"\\\\\\n])*\"?|'(?:\\\\.|[^'\\\\\\n])*'?)", // chuỗi thường
  "\\b0[xXbBoO][0-9a-fA-F_]+\\b|\\b\\d[\\d_]*(?:\\.\\d+)?(?:[eE][+-]?\\d+)?\\b",    // số
  "@?[A-Za-z_\\u00C0-\\u1EF9][\\w\\u00C0-\\u1EF9]*",                                // định danh
].map((p) => "(" + p + ")").join("|"), "g");

export function highlightPy(code) {
  let out = "";
  let last = 0;
  let prevWord = "";
  PY_TOKEN.lastIndex = 0;
  let m;
  while ((m = PY_TOKEN.exec(code)) !== null) {
    if (m[0] === "") { PY_TOKEN.lastIndex++; continue; }
    out += esc(code.slice(last, m.index));
    last = m.index + m[0].length;
    const tok = m[0];
    let cls = "";
    if (m[1] !== undefined || m[3] !== undefined) cls = "s";
    else if (m[2] !== undefined) cls = "c";
    else if (m[4] !== undefined) cls = "n";
    else if (tok[0] === "@") cls = "d";
    else if (prevWord === "def" || prevWord === "class") cls = "f";
    else if (KEYWORDS.has(tok)) cls = "k";
    else if (CONSTS.has(tok)) cls = "b";
    else if (BUILTINS.has(tok) && code[last] === "(" || tok === "self") cls = "u";
    else if (BUILTINS.has(tok) && /Error|Exception|StopIteration|KeyboardInterrupt/.test(tok)) cls = "u";
    if (m[5] !== undefined) prevWord = tok; else if (m[2] === undefined) prevWord = "";
    out += cls ? '<span class="t-' + cls + '">' + esc(tok) + "</span>" : esc(tok);
  }
  return out + esc(code.slice(last));
}

export function codeBlock(code, lang) {
  const plain = lang && lang !== "python" && lang !== "py";
  const pre = h("pre", { class: "code" + (plain ? " plain" : ""), translate: "no" });   // code không được để trình duyệt tự dịch
  pre.appendChild(h("code", { html: plain ? esc(code) : highlightPy(code) }));
  return pre;
}

// ---- Markdown rút gọn -----------------------------------------------------

export function mdInline(text) {
  const spans = [];
  let s = String(text).replace(/`([^`\n]+)`/g, (_, code) => {
    spans.push("<code>" + esc(code) + "</code>");
    return "\u0000" + (spans.length - 1) + "\u0000";
  });
  s = esc(s);
  s = s.replace(/\[([^\]\n]+)\]\((https?:[^)\s]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>');
  s = s.replace(/&lt;(https?:[^\s&]+)&gt;/g, '<a href="$1" target="_blank" rel="noopener">$1</a>');
  s = s.replace(/\*\*(?=\S)([^\n]+?)(?<=\S)\*\*/g, "<strong>$1</strong>");
  s = s.replace(/(^|[\s(])\*(?=\S)([^*\n]+?)(?<=\S)\*(?=[\s).,;:!?]|$)/g, "$1<em>$2</em>");
  return s.replace(/\u0000(\d+)\u0000/g, (_, i) => spans[Number(i)]);
}

function splitRow(line) {
  // Tách ô của bảng, bỏ qua dấu | nằm trong `code` hoặc đã được escape.
  const cells = [];
  let cur = "";
  let inCode = false;
  const body = line.trim().replace(/^\|/, "").replace(/\|$/, "");
  for (let i = 0; i < body.length; i++) {
    const ch = body[i];
    if (ch === "`") inCode = !inCode;
    if (ch === "\\" && body[i + 1] === "|") { cur += "|"; i++; continue; }
    if (ch === "|" && !inCode) { cells.push(cur.trim()); cur = ""; continue; }
    cur += ch;
  }
  cells.push(cur.trim());
  return cells;
}

export function md(text) {
  const lines = String(text).replace(/\r\n/g, "\n").split("\n");
  const out = [];
  let i = 0;
  const isBlockStart = (ln) => /^(```|#{2,4} |> ?|\s*[-*] |\s*\d+\. |\|)/.test(ln);
  while (i < lines.length) {
    const line = lines[i];
    if (!line.trim()) { i++; continue; }
    const fence = line.match(/^```(\w*)\s*$/);
    if (fence) {
      const buf = [];
      i++;
      while (i < lines.length && !/^```\s*$/.test(lines[i])) buf.push(lines[i++]);
      i++;
      const lang = fence[1] || "python";
      const plain = lang !== "python" && lang !== "py";
      out.push('<pre class="code' + (plain ? " plain" : "") + '"><code>' +
        (plain ? esc(buf.join("\n")) : highlightPy(buf.join("\n"))) + "</code></pre>");
      continue;
    }
    const head = line.match(/^(#{2,4}) (.*)$/);
    if (head) {
      const level = Math.min(6, head[1].length + 1);
      out.push("<h" + level + ">" + mdInline(head[2]) + "</h" + level + ">");
      i++;
      continue;
    }
    if (/^\|/.test(line) && i + 1 < lines.length && /^\|?\s*:?-{2,}/.test(lines[i + 1])) {
      const header = splitRow(line);
      i += 2;
      const rows = [];
      while (i < lines.length && /^\|/.test(lines[i])) rows.push(splitRow(lines[i++]));
      out.push('<div class="table-wrap"><table><thead><tr>' + header.map((c) => "<th>" + mdInline(c) + "</th>").join("") +
        "</tr></thead><tbody>" + rows.map((r) => "<tr>" + r.map((c) => "<td>" + mdInline(c) + "</td>").join("") + "</tr>").join("") +
        "</tbody></table></div>");
      continue;
    }
    if (/^> ?/.test(line)) {
      const buf = [];
      while (i < lines.length && /^> ?/.test(lines[i])) buf.push(lines[i++].replace(/^> ?/, ""));
      const body = buf.join(" ");
      const warn = /^⚠️?\s*/.test(body);
      out.push('<div class="note' + (warn ? " warn" : "") + '">' + mdInline(body.replace(/^⚠️?\s*/, "")) + "</div>");
      continue;
    }
    const bullet = /^\s*[-*] /;
    const numbered = /^\s*\d+\. /;
    if (bullet.test(line) || numbered.test(line)) {
      const ordered = numbered.test(line);
      const re = ordered ? numbered : bullet;
      const items = [];
      while (i < lines.length && (re.test(lines[i]) || (/^\s{2,}\S/.test(lines[i]) && items.length))) {
        if (re.test(lines[i])) items.push(lines[i].replace(re, ""));
        else items[items.length - 1] += " " + lines[i].trim();
        i++;
      }
      const tag = ordered ? "ol" : "ul";
      out.push("<" + tag + ">" + items.map((it) => "<li>" + mdInline(it) + "</li>").join("") + "</" + tag + ">");
      continue;
    }
    const buf = [];
    while (i < lines.length && lines[i].trim() && !isBlockStart(lines[i])) buf.push(lines[i++].trim());
    if (!buf.length) { buf.push(lines[i++].trim()); }
    out.push("<p>" + mdInline(buf.join(" ")) + "</p>");
  }
  return out.join("\n");
}

export function mdEl(text, cls) {
  return h("div", { class: "md" + (cls ? " " + cls : ""), html: md(text) });
}

// ---- Thông báo ngắn và hộp xác nhận ---------------------------------------

const motionOff = () => document.documentElement.dataset.motion === "off";

// Gỡ một phần tử sau khi hiệu ứng rời đi (lớp "leaving" trong CSS) chạy xong; `instant` thì gỡ ngay.
function leave(el, instant) {
  if (instant || motionOff()) { el.remove(); return; }
  el.classList.add("leaving");
  el.addEventListener("transitionend", (e) => { if (e.target === el) el.remove(); });
  setTimeout(() => el.remove(), 450);   // phòng khi trình duyệt không bắn transitionend
}

// Thông báo ngắn: đi lên từ đáy màn hình và rời đi cũng về đáy. Nhiều thông báo thì xếp chồng, mới nhất ở dưới.
const TOAST_MAX = 3;
const toasts = [];

function dismissToast(t, instant) {
  const i = toasts.indexOf(t);
  if (i < 0) return;
  toasts.splice(i, 1);
  clearTimeout(t.timer);
  leave(t.el, instant);
}

// Trang đang ẩn thì chưa đếm giờ: thông báo (ví dụ "hết phiên Pomodoro") phải còn đó khi người học quay lại.
function armToast(t) {
  clearTimeout(t.timer);
  if (!document.hidden) t.timer = setTimeout(() => dismissToast(t), t.ms);
}

document.addEventListener("visibilitychange", () => toasts.forEach(armToast));

export function toast(message, kind) {
  const box = document.getElementById("toast");
  while (toasts.length >= TOAST_MAX) dismissToast(toasts[0], true);
  const t = { ms: kind === "bad" ? 5200 : 3200, timer: null };
  t.el = h("div", { class: "toast" + (kind ? " " + kind : ""), onclick: () => dismissToast(t) },
    kind === "ok" ? icon("check", 16) : kind === "bad" ? icon("x", 16) : null,
    h("span", null, message));
  toasts.push(t);
  box.appendChild(t.el);
  armToast(t);
}

let modalSeq = 0;

export function confirmBox({ title, body, okText = "Đồng ý", cancelText = "Huỷ", danger = false }) {
  return new Promise((resolve) => {
    const root = document.getElementById("modal-root");
    const opener = document.activeElement;
    const titleId = "modal-title-" + (++modalSeq);
    let closed = false;
    // Đóng bằng bàn phím thì tức thì; đóng bằng chuột thì mờ dần nhanh.
    const close = (value, instant) => {
      if (closed) return;
      closed = true;
      document.removeEventListener("keydown", onKey, true);
      leave(back, instant);
      if (opener && opener.isConnected && opener.focus) opener.focus();
      resolve(value);
    };
    const byKey = (e) => e.detail === 0;   // Enter/Space trên nút sinh ra click có detail = 0
    const okBtn = h("button", { class: "btn " + (danger ? "danger" : "primary"), type: "button", onclick: (e) => close(true, byKey(e)) }, okText);
    const cancelBtn = h("button", { class: "btn", type: "button", onclick: (e) => close(false, byKey(e)) }, cancelText);
    const dialog = h("div", { class: "modal", role: "dialog", "aria-modal": "true", "aria-labelledby": titleId },
      h("h2", { id: titleId }, title),
      body ? h("p", { html: mdInline(body) }) : null,
      h("div", { class: "modal-actions" }, cancelBtn, okBtn));
    const back = h("div", { class: "modal-back", onclick: (e) => { if (e.target === e.currentTarget) close(false); } }, dialog);
    // Khi hộp thoại mở: phím không lọt xuống trang (phím tắt trắc nghiệm, Pomodoro), Tab chỉ đi vòng trong hộp.
    const onKey = (e) => {
      e.stopPropagation();
      if (e.key === "Escape") {
        e.preventDefault();
        close(false, true);
      } else if (e.key === "Tab") {
        const stops = [cancelBtn, okBtn];
        const at = stops.indexOf(document.activeElement);
        e.preventDefault();
        stops[(at + (e.shiftKey ? stops.length - 1 : 1)) % stops.length].focus();
      }
    };
    root.appendChild(back);
    document.addEventListener("keydown", onKey, true);
    okBtn.focus();
  });
}

// ---- Biểu tượng -----------------------------------------------------------

const ICONS = {
  home: "M3 11l9-8 9 8M5 10v10h5v-6h4v6h5V10",
  map: "M9 4L3 6v14l6-2 6 2 6-2V4l-6 2-6-2zM9 4v14M15 6v14",
  repeat: "M17 2l4 4-4 4M3 11V9a3 3 0 013-3h15M7 22l-4-4 4-4M21 13v2a3 3 0 01-3 3H3",
  target: "M12 21a9 9 0 100-18 9 9 0 000 18zM12 16a4 4 0 100-8 4 4 0 000 8zM12 12h.01",
  clock: "M12 21a9 9 0 100-18 9 9 0 000 18zM12 7v5l3 2",
  code: "M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16",
  chart: "M4 20V10M10 20V4M16 20v-7M22 20H2",
  book: "M4 5a2 2 0 012-2h13v16H6a2 2 0 00-2 2V5zM4 19a2 2 0 012-2h13",
  check: "M5 12l5 5 9-10",
  x: "M6 6l12 12M18 6L6 18",
  play: "M7 4l12 8-12 8V4z",
  pause: "M8 5v14M16 5v14",
  flag: "M5 21V4h11l-1.5 4L16 12H5",
  bulb: "M9 18h6M10 21h4M12 3a6 6 0 00-3.5 10.9c.6.5.9 1.2 1 2.1h5c.1-.9.4-1.6 1-2.1A6 6 0 0012 3z",
  arrow: "M5 12h14M13 6l6 6-6 6",
  back: "M19 12H5M11 6l-6 6 6 6",
  fire: "M12 3c1 3 4 4.5 4 8a4 4 0 01-8 0c0-1.5.5-2.5 1.5-3.5C9.5 9 10 11 11 11c0-3-1-5 1-8zM8 15a4 4 0 008 0",
  sun: "M12 16.5a4.5 4.5 0 100-9 4.5 4.5 0 000 9zM12 2.5v2M12 19.5v2M4.6 4.6L6 6M18 18l1.4 1.4M2.5 12h2M19.5 12h2M4.6 19.4L6 18M18 6l1.4-1.4",
  moon: "M20 14.2A8 8 0 019.8 4a7.5 7.5 0 1010.2 10.2z",
  panel: "M4 5h16v14H4zM9.5 5v14",
  more: "M5 13a1 1 0 100-2 1 1 0 000 2zM12 13a1 1 0 100-2 1 1 0 000 2zM19 13a1 1 0 100-2 1 1 0 000 2z",
  chevron: "M9 6l6 6-6 6",
  sliders: "M4 7h9M17 7h3M4 17h3M11 17h9M13 7a2 2 0 104 0 2 2 0 00-4 0zM7 17a2 2 0 104 0 2 2 0 00-4 0z",
};

/** Phím tắt viết trong giao diện: keys("Ctrl", "Enter") cho ra hai ô phím đặt cạnh nhau. Ẩn trên màn hình cảm ứng. */
export function keys(...names) {
  return h("span", { class: "keys" }, names.map((n) => h("kbd", { class: "kbd" }, n)));
}

export function icon(name, size = 18) {
  const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
  svg.setAttribute("viewBox", "0 0 24 24");
  svg.setAttribute("width", size);
  svg.setAttribute("height", size);
  svg.setAttribute("fill", "none");
  svg.setAttribute("stroke", "currentColor");
  svg.setAttribute("stroke-width", "1.8");
  svg.setAttribute("stroke-linecap", "round");
  svg.setAttribute("stroke-linejoin", "round");
  svg.setAttribute("aria-hidden", "true");
  svg.classList.add("icon");
  const path = document.createElementNS("http://www.w3.org/2000/svg", "path");
  path.setAttribute("d", ICONS[name] || "");
  svg.appendChild(path);
  return svg;
}
