// Mục "Luyện rồng": bộ bài lập trình cơ bản "Bí kíp luyện rồng" (codefun.vn), viết lại cho Python.
// #/rong        danh sách bài theo phần, lọc theo trạng thái / mức / từ khóa
// #/rong/<số>   làm một bài (số là số thứ tự bài in trong sách)

import { h, clear, mdEl, icon } from "./util.js";
import * as store from "./store.js";
import { exercisePanel } from "./exercise.js";
import { pageHead, bar } from "./views.js";
import { enter } from "./motion.js";

const { S } = store;

// Bộ lọc giữ nguyên khi chuyển qua lại giữa danh sách và bài, trong một lần mở trang.
const view = { status: "all", level: 0, query: "", last: null };

const STATUS = [["all", "Tất cả"], ["todo", "Chưa đạt"], ["doing", "Đang làm dở"], ["done", "Đã đạt"]];
const LEVELS = [[0, "Mọi mức"], [1, "Mức 1"], [2, "Mức 2"], [3, "Mức 3"]];

function problems() {
  return (S.content.rong && S.content.rong.problems) || [];
}

function partsOf() {
  return (S.content.rong && S.content.rong.parts) || [];
}

function href(ex) {
  return "#/rong/" + ex.num;
}

function plain(text) {
  return String(text || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/đ/g, "d");
}

function statusOf(ex) {
  const st = store.exState(ex.id);
  if (st.passed) return "done";
  if (st.tries || (st.code && st.code !== ex.starter)) return "doing";
  return "todo";
}

function matches(ex) {
  const st = statusOf(ex);
  if (view.status === "todo" && st === "done") return false;
  if (view.status === "doing" && st !== "doing") return false;
  if (view.status === "done" && st !== "done") return false;
  if (view.level && ex.level !== view.level) return false;
  const q = plain(view.query.trim());
  if (q && !(String(ex.num) === q || plain(ex.title).includes(q))) return false;
  return true;
}

function row(ex) {
  const st = statusOf(ex);
  return h("a", { class: "ex-row rong-row" + (st === "done" ? " ok" : "") + (view.last === ex.num ? " last" : ""), href: href(ex), "data-num": ex.num },
    h("span", { class: "ck" }, st === "done" ? icon("check", 15) : null),
    h("span", { class: "rong-num" }, String(ex.num)),
    h("span", { class: "grow" }, ex.title),
    st === "doing" ? h("span", { class: "chip soft" }, "Đang làm") : null,
    h("span", { class: "chip lvl" + ex.level }, "Mức " + ex.level));
}

function randomTodo() {
  const pool = problems().filter((ex) => statusOf(ex) !== "done" && (!view.level || ex.level === view.level));
  if (!pool.length) return null;
  return pool[Math.floor(Math.random() * pool.length)];
}

export function rongList() {
  const root = h("div", { class: "page" });
  const all = problems();
  const src = (S.content.rong && S.content.rong.source) || {};
  const done = all.filter((ex) => statusOf(ex) === "done").length;

  const pickBtn = h("button", {
    class: "btn primary", type: "button", onclick: () => {
      const ex = randomTodo();
      if (ex) location.hash = href(ex);
    },
  }, icon("play", 15), "Làm một bài chưa đạt");
  root.appendChild(pageHead("Luyện rồng",
    (src.title || "Bí kíp luyện rồng") + ": " + all.length + " bài lập trình cơ bản, viết lại cho Python. Mỗi bài có hướng tư duy mở dần từng bước và đáp án kèm phân tích.",
    all.length ? pickBtn : null));

  if (!all.length) {
    root.appendChild(h("div", { class: "note warn" }, "Chưa có bài nào trong content/rong/."));
    return root;
  }

  root.appendChild(h("section", { class: "rong-intro" },
    h("div", { class: "rong-progress" },
      h("b", null, "Đã đạt " + done + "/" + all.length + " bài"),
      bar(done, all.length, "ok")),
    src.note ? mdEl(src.note) : null,
    h("p", { class: "muted small" }, "Nguồn: " + (src.title || "") + (src.author ? " – " + src.author : "") + (src.site ? " – " + src.site : "") + ".")));

  // Bộ lọc
  const statusBox = h("div", { class: "pills" });
  const levelBox = h("div", { class: "pills" });
  const search = h("input", {
    class: "rong-search", type: "search", name: "tim-bai", autocomplete: "off", spellcheck: "false",
    "aria-label": "Tìm bài theo tên hoặc số bài", placeholder: "Tìm theo tên hoặc số bài…", value: view.query,
  });
  const list = h("div", { class: "rong-parts" });

  function drawControls() {
    clear(statusBox);
    STATUS.forEach(([id, label]) => statusBox.appendChild(h("button", {
      class: "pill" + (view.status === id ? " on" : ""), type: "button",
      onclick: () => { view.status = id; drawControls(); drawList(); },
    }, label)));
    clear(levelBox);
    LEVELS.forEach(([lv, label]) => levelBox.appendChild(h("button", {
      class: "pill" + (view.level === lv ? " on" : ""), type: "button",
      onclick: () => { view.level = lv; drawControls(); drawList(); },
    }, label)));
  }

  function drawList() {
    clear(list);
    const filtering = view.status !== "all" || view.level || view.query.trim();
    let shown = 0;
    // Mở sẵn phần đang học: phần đầu tiên còn bài chưa đạt, hoặc mọi phần khi đang lọc.
    const current = partsOf().find((p) => all.some((ex) => ex.part === p.id && statusOf(ex) !== "done"));
    for (const part of partsOf()) {
      const mine = all.filter((ex) => ex.part === part.id);
      if (!mine.length) continue;
      const rows = mine.filter(matches);
      shown += rows.length;
      if (filtering && !rows.length) continue;
      const ok = mine.filter((ex) => statusOf(ex) === "done").length;
      const open = !!filtering || (current && current.id === part.id) || mine.some((ex) => ex.num === view.last);
      list.appendChild(h("details", { class: "card rong-part", open },
        h("summary", null,
          h("div", { class: "rong-part-head" },
            h("b", null, part.title),
            h("span", { class: "muted small" }, ok + "/" + mine.length + " bài đã đạt")),
          bar(ok, mine.length, "ok")),
        part.intro ? h("details", { class: "fold rong-recap" }, h("summary", null, "Kiến thức Python cần cho phần này"), mdEl(part.intro)) : null,
        h("div", { class: "ex-list" }, rows.map(row))));
    }
    if (!shown) {
      list.appendChild(h("div", { class: "empty" },
        h("b", null, "Không có bài nào khớp bộ lọc."),
        h("p", null, "Thử bỏ bớt điều kiện, hoặc tìm theo số bài in trong sách."),
        h("button", { class: "btn", type: "button", onclick: () => {
          view.status = "all"; view.level = 0; view.query = ""; search.value = "";
          drawControls(); drawList();
        } }, "Xoá bộ lọc")));
    }
  }

  search.addEventListener("input", () => { view.query = search.value; drawList(); });
  drawControls();
  drawList();

  root.appendChild(h("div", { class: "rong-controls" },
    h("div", null, h("span", { class: "ctl-label" }, "Trạng thái"), statusBox),
    h("div", null, h("span", { class: "ctl-label" }, "Độ khó"), levelBox),
    search));
  root.appendChild(list);

  // Quay lại danh sách thì cuộn tới bài vừa làm.
  if (view.last !== null) {
    setTimeout(() => {
      const el = list.querySelector('[data-num="' + view.last + '"]');
      if (el) el.scrollIntoView({ block: "center" });
    }, 0);
  }
  return root;
}

export function rongProblem(num) {
  const all = problems();
  const idx = all.findIndex((ex) => String(ex.num) === String(num));
  if (idx < 0) return rongList();
  const ex = all[idx];
  view.last = ex.num;
  const part = partsOf().find((p) => p.id === ex.part) || { title: "" };
  const root = h("div", { class: "page wide" });

  const prev = all[idx - 1];
  const next = all[idx + 1];
  const navBtns = () => h("div", { class: "rong-nav" },
    prev ? h("a", { class: "btn", href: href(prev) }, icon("back", 15), "Bài " + prev.num) : h("span"),
    h("a", { class: "ghost-btn", href: "#/rong" }, "Danh sách bài"),
    next ? h("a", { class: "btn", href: href(next) }, "Bài " + next.num, icon("arrow", 15)) : h("span"));

  root.appendChild(h("div", { class: "crumbs" }, h("a", { href: "#/rong" }, icon("back", 15), "Luyện rồng"),
    part.title ? h("span", { class: "crumb-here muted" }, icon("chevron", 13), part.title) : null));
  root.appendChild(pageHead("Bài " + ex.num + ". " + ex.title, null, navBtns()));
  root.appendChild(exercisePanel(ex, {
    hideTitle: true,
    onPassed: (first) => {
      if (first && next) {
        const note = h("div", { class: "note ok rong-next" }, "Đã đạt bài " + ex.num + ". ",
          h("a", { href: href(next) }, "Sang bài " + next.num + ": " + next.title + " →"));
        root.appendChild(note);
        enter(note, { delay: 120 });
      }
    },
  }));
  return root;
}
