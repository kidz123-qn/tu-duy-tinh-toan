// Các màn hình: Lộ trình, Buổi học, Ôn câu sai, Luyện theo chủ đề, Sân chơi, Tài liệu.
// Hôm nay nằm trong home.js, Thống kê trong stats.js, Luyện rồng trong rong.js, Thi thử trong mock.js.

import { h, clear, mdEl, mdInline, icon, keys, today, fmtDate, shuffle, toast, confirmBox } from "./util.js";
import * as store from "./store.js";
import { quizRunner } from "./quiz.js";
import { exercisePanel, renderRun } from "./exercise.js";
import { createEditor } from "./editor.js";
import { quickCheck } from "./checks.js";
import { routeMini } from "./route.js";
import { splitter } from "./split.js";
import { play, pulse, ms, token, scrollToEl } from "./motion.js";

const { S } = store;

// ---- Mảnh giao diện dùng lại ----------------------------------------------

export function pageHead(title, sub, right) {
  return h("header", { class: "page-head" },
    h("div", null, h("h1", null, title), sub ? h("p", { class: "muted" }, sub) : null),
    right || null);
}

export function bar(value, max, cls) {
  const pct = max ? Math.round((value / max) * 100) : 0;
  return h("div", { class: "bar " + (cls || ""), role: "progressbar", "aria-valuenow": pct, "aria-valuemin": 0, "aria-valuemax": 100 },
    h("i", { style: { transform: "scaleX(" + pct / 100 + ")" } }));
}

/** Ô số liệu: nhãn, con số, dòng phụ. `of` là mẫu số viết nhỏ hơn, ví dụ tile("Ngày đã xong", "2", "còn 26 ngày", "/28"). */
export function tile(label, value, sub, of) {
  return h("div", { class: "tile" },
    h("span", { class: "tile-label" }, label),
    h("b", { class: "tile-value" }, value, of ? h("span", { class: "tile-of" }, of) : null),
    sub ? h("span", { class: "tile-sub" }, sub) : null);
}

/** Một phần của trang: tiêu đề nhỏ, câu dẫn (nếu có) rồi nội dung. Không có khung thẻ. */
export function block(title, sub, ...children) {
  return h("section", { class: "block" }, h("h2", null, title), sub ? h("p", { class: "muted" }, sub) : null, children);
}

/** Trạng thái rỗng hoặc lỗi: chuyện gì đang xảy ra, rồi bấm gì tiếp. */
export function emptyState(title, text, ...actions) {
  return h("div", { class: "empty" }, h("b", null, title), text ? h("p", null, text) : null,
    actions.some(Boolean) ? h("div", { class: "empty-actions" }, actions) : null);
}

export function lectureLinks(day) {
  return (day.lectures || []).map((id) => {
    const lec = S.content.lectures[id];
    return lec ? h("a", { class: "chip link", href: lec.url, target: "_blank", rel: "noopener", title: "Mở slide: " + lec.title }, "Slide " + id) : null;
  });
}

export function topicChips(day, max = 3) {
  const list = day.topics || [];
  const shown = list.slice(0, max).map((t) => (S.topics[t] ? h("span", { class: "chip soft" }, S.topics[t].name) : null));
  if (list.length > max) shown.push(h("span", { class: "chip soft" }, "+" + (list.length - max) + " chủ đề"));
  return shown;
}

export function mockScore(run) {
  return run.id === "final" ? run.score + "/" + run.total + " câu" : run.passed + "/" + run.total + " bài";
}

// Tiến độ của một ngày trong danh sách Lộ trình. Ngày chưa đụng tới thì không hiện gì.
function dayProgress(day) {
  const st = store.dayState(day);
  if (day.type === "mock") {
    const last = st.runs[st.runs.length - 1];
    const text = last ? "Lần gần nhất: " + mockScore(last) : st.started ? "Đang làm dở" : "";
    return text ? h("div", { class: "day-prog" }, h("span", { class: "mini" + (last ? " on" : " part") }, text)) : null;
  }
  if (day.missing) return h("div", { class: "day-prog" }, h("span", { class: "mini" }, "Nội dung đang được bổ sung"));
  if (!st.started && !st.done) return null;
  const item = (full, some, text) => h("span", { class: "mini" + (full ? " on" : some ? " part" : "") }, full ? icon("check", 13) : null, text);
  return h("div", { class: "day-prog" },
    item(st.theory, false, "Lý thuyết"),
    item(st.answered === st.quizTotal, st.answered > 0, "Trắc nghiệm " + st.answered + "/" + st.quizTotal),
    item(st.passed === st.exTotal, st.passed > 0, "Code " + st.passed + "/" + st.exTotal));
}

// ---- Lộ trình -------------------------------------------------------------

export function plan() {
  const root = h("div", { class: "page" });
  const cur = store.currentDay();
  const total = S.content.days.length;
  root.appendChild(pageHead("Lộ trình " + total + " ngày", "Mọi ngày đều mở sẵn: bạn có thể học theo thứ tự khác nếu lớp dạy khác hoặc ngày thi đổi."));
  root.appendChild(h("div", { class: "route-strip" },
    routeMini(cur),
    h("p", { class: "route-where" }, h("b", null, "Đã xong " + store.daysDone() + " trên " + total + " ngày."),
      cur ? [" Buổi hôm nay là ", h("a", { href: "#/day/" + cur.day }, "Ngày " + cur.day), "."] : " Bạn đã đi hết lộ trình.")));

  for (const phase of S.content.phases) {
    const days = phase.days.map(store.dayByNumber);
    const done = days.filter((d) => store.dayState(d).done).length;
    root.appendChild(h("section", { class: "phase" },
      h("div", { class: "phase-head" },
        h("div", null, h("h2", null, phase.title), h("p", { class: "muted" }, phase.desc)),
        h("div", { class: "phase-count" },
          h("span", { class: "muted small" }, h("b", null, String(done)), " trên " + days.length + " ngày"),
          bar(done, days.length))),
      h("div", { class: "day-list" }, days.map((day) => {
        const st = store.dayState(day);
        const isCur = !!cur && cur.day === day.day;
        const cls = "day-row" + (st.done ? " done" : "") + (isCur ? " cur" : "") + (day.type === "mock" ? " mock" : "");
        const slides = (day.lectures || []).length ? "Slide " + day.lectures.join(", ") + ", khoảng " : "Khoảng ";
        return h("a", { class: cls, href: "#/day/" + day.day, "aria-current": isCur ? "step" : null },
          h("span", { class: "day-num" }, String(day.day)),
          h("span", { class: "day-body" },
            h("span", { class: "day-title" }, day.title, isCur ? h("span", { class: "chip here" }, "Hôm nay") : null),
            h("span", { class: "day-meta" }, day.type === "mock" ? h("span", { class: "chip warn" }, "Thi thử") : topicChips(day, 2),
              h("span", { class: "muted small" }, slides + day.minutes + " phút"))),
          st.done ? h("span", { class: "sr-only" }, "Đã xong.") : null,
          dayProgress(day));
      }))));
  }
  return root;
}

// ---- Buổi học -------------------------------------------------------------

// Ngày vừa được đánh dấu hoàn thành; lần vẽ lại ngay sau đó sẽ chạy phần ăn mừng (mỗi ngày một lần).
let justDone = null;

// Hoàn thành một buổi học: trên đường chạy ở đầu trang, trạm của ngày này được tô đầy, mốc vàng "hôm nay"
// trượt sang trạm kế, và ngọn lửa chuỗi ngày ở thanh bên bật một nhịp.
function celebrateDay(root) {
  const mini = root.querySelector(".route.mini");
  if (!mini) return;
  const done = mini.querySelector(".stop.at .stop-dot");
  const next = mini.querySelector(".stop.cur .stop-dot");
  if (done) play(done, [{ opacity: 0.2, transform: "scale(.5)" }, { opacity: 1, transform: "scale(1)" }]);
  if (done && next) {
    const a = done.getBoundingClientRect();
    const b = next.getBoundingClientRect();
    const dx = a.left + a.width / 2 - (b.left + b.width / 2);
    // Trạm kế nằm ngay cạnh thì mốc vàng trượt sang; ở xa (khác hàng, cách nhiều trạm) thì hiện dần tại chỗ.
    if (Math.abs(dx) <= 80 && Math.abs(a.top - b.top) < 12) {
      play(next, [{ transform: "translateX(" + dx + "px)" }, { transform: "none" }], { duration: ms("--dur-slow"), easing: token("--ease-in-out") });
    } else {
      play(next, [{ opacity: 0, transform: "scale(.6)" }, { opacity: 1, transform: "scale(1)" }], { delay: 120 });
    }
  }
  const flame = document.querySelector("#side-streak .icon");
  if (flame) pulse(flame, { scale: 1.3, delay: ms("--dur-base") });
}

// Mục lục của tab Lý thuyết: bấm để cuộn tới mục; mục đang đọc được đánh dấu khi cuộn.
// Địa chỉ trang dùng phần # cho điều hướng, nên mục lục dùng nút cuộn thay cho liên kết neo.
function theoryToc(day) {
  const items = day.theory.map((sec, i) => ({ id: "muc-" + (i + 1), label: sec.h, n: String(i + 1) }));
  if (day.pitfalls && day.pitfalls.length) items.push({ id: "muc-bay", label: "Bẫy thường gặp", n: "!" });
  const buttons = items.map((it) => h("button", {
    class: "toc-item", type: "button", "data-target": it.id,
    onclick: () => {
      const el = document.getElementById(it.id);
      if (el) scrollToEl(el, "start");
    },
  }, h("span", { class: "toc-n mono" }, it.n), h("span", { class: "toc-label" }, it.label)));
  const el = h("aside", { class: "toc", "aria-label": "Mục lục" }, h("div", { class: "lbl" }, "mục lục"), h("nav", null, buttons));
  function mark(id) {
    for (const b of buttons) b.classList.toggle("on", b.dataset.target === id);
  }
  mark(items[0] && items[0].id);
  return {
    el,
    watch(main) {
      if (!("IntersectionObserver" in window)) return;
      const seen = new Map();
      const io = new IntersectionObserver((entries) => {
        if (!el.isConnected) { io.disconnect(); return; }
        for (const en of entries) seen.set(en.target.id, en.isIntersecting ? en.boundingClientRect.top : null);
        // Mục đang đọc: mục có phần nằm trong vùng nhìn và đứng cao nhất.
        const visible = items.filter((it) => seen.get(it.id) !== null && seen.get(it.id) !== undefined);
        if (visible.length) mark(visible[0].id);
      }, { rootMargin: "-20% 0px -55% 0px" });
      for (const it of items) {
        const sec = document.getElementById(it.id);
        if (sec) io.observe(sec);
      }
    },
  };
}

export function dayView(n, tab, sub) {
  const day = store.dayByNumber(n);
  const root = h("div", { class: "page wide" });
  const total = S.content.days.length;
  if (!day) {
    root.appendChild(emptyState("Không tìm thấy ngày học này", "Lộ trình có " + total + " ngày, đánh số từ 1.",
      h("a", { class: "btn", href: "#/plan" }, "Mở lộ trình")));
    return root;
  }
  const prev = day.day > 1 ? "#/day/" + (day.day - 1) : null;
  const next = day.day < total ? "#/day/" + (day.day + 1) : null;

  root.appendChild(h("header", { class: "day-head" },
    h("div", { class: "crumbs" },
      h("a", { href: "#/plan" }, icon("back", 15), "Lộ trình"),
      h("span", { class: "spacer" }),
      prev ? h("a", { href: prev }, icon("back", 15), "Ngày " + (day.day - 1)) : null,
      next ? h("a", { href: next }, "Ngày " + (day.day + 1), icon("arrow", 15)) : null),
    // Mốc vị trí: ngày đang xem nằm ở đâu trên đường chạy (thay cho nhãn "Ngày 3/28").
    h("div", { class: "day-where" },
      h("span", { class: "eyebrow" }, "Ngày " + day.day + " trên " + total + (day.type === "mock" ? ", thi thử" : "")),
      routeMini(store.currentDay(), day.day)),
    h("h1", null, day.title),
    h("div", { class: "chips" }, topicChips(day, 4), lectureLinks(day), h("span", { class: "chip soft" }, "Khoảng " + day.minutes + " phút"))));

  const goals = h("section", { class: "goals-card" }, h("b", null, "Mục tiêu của buổi này"), h("ul", { class: "goals" }, day.goals.map((g) => h("li", null, g))));

  if (day.type === "mock") {
    const st = store.dayState(day);
    root.appendChild(goals);
    root.appendChild(h("section", { class: "card" },
      h("h2", null, "Làm bài thi thử"),
      h("p", { class: "muted" }, "Chuẩn bị giấy nháp, tắt mọi công cụ AI và trình duyệt khác. Đồng hồ sẽ đếm ngược khi bạn bắt đầu."),
      st.runs.length ? h("p", null, "Kết quả các lần trước: " + st.runs.map(mockScore).join(", ") + ".") : null,
      h("a", { class: "btn primary big", href: "#/mock/" + day.mock }, st.started ? "Tiếp tục bài đang làm" : st.runs.length ? "Làm lại đề này" : "Vào phòng thi", icon("arrow", 18))));
    return root;
  }
  if (day.missing) {
    root.appendChild(goals);
    root.appendChild(emptyState("Nội dung của ngày này chưa có", "Tệp bài học của Ngày " + day.day + " chưa nằm trong thư mục content/days. Bạn có thể học ngày khác trước.",
      h("a", { class: "btn", href: "#/plan" }, "Chọn ngày khác")));
    return root;
  }

  const tabs = [
    { id: "theory", label: "1. Lý thuyết" },
    { id: "quiz", label: "2. Trắc nghiệm" },
    { id: "code", label: "3. Lập trình" },
    { id: "done", label: "4. Hoàn thành" },
  ];
  const st0 = store.dayState(day);
  if (!tabs.some((t) => t.id === tab)) {
    tab = !st0.theory ? "theory" : st0.answered < st0.quizTotal ? "quiz" : st0.passed < st0.exTotal ? "code" : "done";
  }

  const tabBar = h("nav", { class: "tabs", "aria-label": "Các phần của buổi học" });
  function drawTabs() {
    const st = store.dayState(day);
    const check = () => [icon("check", 13), h("span", { class: "sr-only" }, "đã xong")];
    const count = {
      theory: st.theory ? check() : null, quiz: st.answered + "/" + st.quizTotal,
      code: st.passed + "/" + st.exTotal, done: st.done ? check() : null,
    };
    clear(tabBar);
    for (const t of tabs) {
      tabBar.appendChild(h("a", { class: "tab" + (t.id === tab ? " on" : ""), href: "#/day/" + day.day + "/" + t.id, "aria-current": t.id === tab ? "page" : null },
        t.label, count[t.id] ? h("span", { class: "tab-count" }, count[t.id]) : null,
        t.id === tab ? h("span", { class: "tab-ink" }) : null));
    }
  }
  drawTabs();
  root.appendChild(tabBar);

  const body = h("div", { class: "tab-body" });
  root.appendChild(body);

  if (tab === "theory") {
    // Hai cột như trình đọc tài liệu của IDE: nội dung bên trái, mục lục dính bên phải.
    const main = h("div", { class: "theory-main" });
    const toc = theoryToc(day);
    body.classList.add("theory-tab");
    body.append(main, toc.el);
    const add = (el) => main.appendChild(el);
    add(goals);
    // Dưới mỗi mục là vài câu kiểm tra nhanh; tổng kết số câu đúng hiện ở cuối trang.
    const tallyNote = h("span", { class: "muted small" }, "Đọc xong hãy thử tự nhắc lại từng mục mà không nhìn, rồi mới làm bài.");
    let qcRight = 0, qcDone = 0;
    const onCheck = (ok) => {
      qcDone++;
      if (ok) qcRight++;
      tallyNote.textContent = "Kiểm tra nhanh: đúng " + qcRight + "/" + qcDone + " câu. "
        + (qcRight === qcDone ? "Bạn đã sẵn sàng làm trắc nghiệm." : "Câu sai sẽ quay lại ở mục Ôn câu sai; nên đọc lại mục đó trước khi làm bài.");
    };
    day.theory.forEach((sec, i) => {
      add(h("section", { class: "card theory", id: "muc-" + (i + 1) },
        h("h2", null, h("span", { class: "sec-num" }, String(i + 1)), sec.h), mdEl(sec.md),
        (sec.ask || []).length ? quickCheck(sec, onCheck) : null));
    });
    if (day.pitfalls && day.pitfalls.length) {
      add(h("section", { class: "card pitfalls", id: "muc-bay" },
        h("h2", null, "Bẫy thường gặp"),
        h("ul", null, day.pitfalls.map((p) => h("li", { html: mdInline(p) })))));
    }
    requestAnimationFrame(() => toc.watch(main));
    add(h("div", { class: "foot-actions" },
      tallyNote,
      h("button", {
        class: "btn primary", type: "button", onclick: () => {
          store.patchDay(day.day, { theory: true });
          location.hash = "#/day/" + day.day + "/quiz";
        },
      }, "Đã đọc xong, làm trắc nghiệm", icon("arrow", 16))));
  } else if (tab === "quiz") {
    body.appendChild(quizRunner({
      questions: day.quiz, resume: true,
      onFinish: drawTabs,
      onAnswer: drawTabs,   // bộ đếm trên thanh tab theo kịp từng câu, kể cả khi trả lời bằng phím
      emptyText: "Ngày này chưa có câu trắc nghiệm. Bạn có thể sang thẳng phần lập trình.",
      extraActions: () => h("a", { class: "btn primary", href: "#/day/" + day.day + "/code" }, "Sang phần lập trình", icon("arrow", 16)),
    }));
  } else if (tab === "code") {
    const exs = day.exercises;
    let k = Math.min(Math.max(Number(sub) || 0, 0), exs.length);
    if (!k) {
      const open = exs.findIndex((e) => !store.exState(e.id).passed);
      k = (open === -1 ? 0 : open) + 1;
    }
    const pills = h("div", { class: "pills" });
    const drawPills = () => {
      clear(pills);
      exs.forEach((e, i) => {
        const passed = store.exState(e.id).passed;
        pills.appendChild(h("a", { class: "pill" + (i + 1 === k ? " on" : "") + (passed ? " ok" : ""), href: "#/day/" + day.day + "/code/" + (i + 1), "aria-current": i + 1 === k ? "page" : null },
          passed ? icon("check", 14) : null, "Bài " + (i + 1), h("span", { class: "muted small" }, "mức " + e.level)));
      });
    };
    drawPills();
    body.appendChild(pills);
    body.appendChild(exercisePanel(exs[k - 1], {
      onPassed: (first) => {
        drawPills();
        drawTabs();
        // Đạt lần đầu: bộ đếm "Lập trình x/y" trên thanh tab nhảy một nhịp để mắt thấy con số vừa tăng.
        if (first) pulse(tabBar.querySelector(".tab.on .tab-count"), { delay: 120 });
      },
    }));
    body.appendChild(h("div", { class: "foot-actions end" },
      k < exs.length
        ? h("a", { class: "btn", href: "#/day/" + day.day + "/code/" + (k + 1) }, "Bài tiếp theo", icon("arrow", 16))
        : h("a", { class: "btn primary", href: "#/day/" + day.day + "/done" }, "Tổng kết buổi học", icon("arrow", 16))));
  } else {
    const st = store.dayState(day);
    const check = (ok, text, link, linkText) => h("li", { class: ok ? "ok" : "" },
      h("span", { class: "ck" }, ok ? icon("check", 15) : null), h("span", { class: "grow" }, text),
      !ok && link ? h("a", { class: "link-btn", href: link }, linkText) : null);
    const due = store.dueQuestions().length;
    body.appendChild(h("section", { class: "card" },
      h("h2", null, "Tổng kết Ngày " + day.day),
      h("ul", { class: "checklist" },
        check(st.theory, "Đọc lý thuyết và các bẫy thường gặp", "#/day/" + day.day + "/theory", "Đọc"),
        check(st.answered === st.quizTotal, "Trắc nghiệm: đã làm " + st.answered + "/" + st.quizTotal + ", đúng ngay lần đầu " + st.correct + " câu", "#/day/" + day.day + "/quiz", "Làm tiếp"),
        check(st.passed === st.exTotal, "Lập trình: đạt " + st.passed + "/" + st.exTotal + " bài", "#/day/" + day.day + "/code", "Làm tiếp")),
      st.done
        ? h("p", { class: "ok-text" }, "Bạn đã đánh dấu hoàn thành ngày này vào " + fmtDate(typeof st.doneAt === "string" ? st.doneAt : today()) + ".")
        : h("p", { class: "muted" }, st.ready ? "Đủ điều kiện để sang ngày mới." : "Nên làm hết trắc nghiệm và đạt ít nhất 2 bài lập trình trước khi sang ngày mới. Bạn vẫn có thể đánh dấu hoàn thành nếu thiếu thời gian."),
      h("div", { class: "row wrap" },
        st.done
          ? h("button", { class: "btn", type: "button", onclick: () => { store.patchDay(day.day, { done: null }); location.hash = "#/day/" + day.day + "/done"; route(); } }, "Bỏ đánh dấu")
          : h("button", { class: "btn primary", type: "button", onclick: () => { store.patchDay(day.day, { done: today() }); toast("Đã hoàn thành Ngày " + day.day + ".", "ok"); justDone = day.day; route(); } }, "Đánh dấu hoàn thành"),
        next ? h("a", { class: "btn", href: next }, "Sang Ngày " + (day.day + 1), icon("arrow", 16)) : null)));
    if (due) {
      body.appendChild(h("div", { class: "note" }, "Bạn còn " + due + " câu sai đến hạn ôn. ", h("a", { href: "#/review" }, "Ôn ngay")));
    }
    if (justDone === day.day) requestAnimationFrame(() => celebrateDay(root));
    justDone = null;
  }
  return root;
}

function route() {
  window.dispatchEvent(new HashChangeEvent("hashchange"));
}

// ---- Ôn câu sai -----------------------------------------------------------

export function review() {
  const root = h("div", { class: "page" });
  const due = store.dueQuestions();
  const missed = store.allMissed();
  root.appendChild(pageHead("Ôn câu sai", "Câu trả lời sai sẽ quay lại sau 1 ngày. Mỗi lần trả lời đúng khi đến hạn, câu đó lên một hộp và lần ôn kế tiếp lùi xa hơn; qua hộp 5 thì rời hàng chờ."));

  // Năm hộp của hàng chờ: mỗi hộp là một khoảng cách ôn.
  const cards = Object.values(S.progress.srs);
  root.appendChild(h("div", { class: "boxes", role: "list", "aria-label": "Số câu đang chờ theo từng hộp" },
    [1, 2, 3, 4, 5].map((b) => {
      const n = cards.filter((c) => c.box === b).length;
      return h("div", { class: "box" + (n ? "" : " none"), role: "listitem" },
        h("b", null, String(n)),
        h("span", { class: "box-name" }, "Hộp " + b),
        h("span", { class: "muted small" }, "ôn lại sau " + store.SRS_GAP[b] + " ngày"));
    })));

  const area = h("div", { class: "review-area" });
  root.appendChild(area);

  function start(list, label) {
    clear(area);
    area.appendChild(h("p", { class: "muted" }, label));
    area.appendChild(quizRunner({ questions: shuffle(list), extraActions: () => h("a", { class: "btn primary", href: "#/" }, "Về trang Hôm nay") }));
  }

  if (due.length) {
    start(due, due.length + " câu đến hạn hôm nay.");
  } else if (missed.length) {
    area.appendChild(emptyState("Hôm nay không có câu nào đến hạn",
      "Còn " + missed.length + " câu đang chờ, lần ôn kế tiếp vào " + fmtDate(store.nextDue(), true) + ".",
      h("button", { class: "btn", type: "button", onclick: () => start(missed, "Ôn trước toàn bộ " + missed.length + " câu đang chờ. Trả lời đúng lúc chưa đến hạn sẽ không làm thay đổi lịch ôn.") }, "Ôn trước toàn bộ"),
      h("a", { class: "btn primary", href: "#/" }, "Về buổi hôm nay")));
  } else {
    area.appendChild(emptyState("Hàng chờ đang trống",
      "Khi bạn trả lời sai một câu trắc nghiệm ở bất kỳ đâu, câu đó sẽ xuất hiện ở đây vào ngày hôm sau.",
      h("a", { class: "btn primary", href: "#/" }, "Về buổi hôm nay")));
  }
  return root;
}

// ---- Luyện theo chủ đề ----------------------------------------------------
// Mỗi chủ đề là một buổi luyện theo trình tự: nhắc lại lý thuyết -> ví dụ mẫu ->
// trắc nghiệm từ cơ bản đến nâng cao -> lập trình từ cơ bản đến nâng cao.

function stepHead(num, title, sub) {
  return h("div", { class: "step-head" }, h("span", { class: "step-num" }, String(num)),
    h("div", null, h("h2", null, title), sub ? h("p", { class: "muted small" }, sub) : null));
}

function topicExercises(topicId) {
  return Object.values(S.exercises).filter((e) => e.topic === topicId && !e.mock && !e.rong)
    .sort((a, b) => a.level - b.level || (a.bank ? 1 : 0) - (b.bank ? 1 : 0) || (a.day || 0) - (b.day || 0));
}

function exerciseHref(e) {
  return e.bank ? "#/practice/" + e.bank + "/code/" + (e.index + 1) : "#/day/" + e.day + "/code/" + (e.index + 1);
}

export function practice(topicId, sub, k) {
  const root = h("div", { class: "page" });
  const stats = store.topicStats();

  if (!topicId || !S.topics[topicId]) {
    root.appendChild(pageHead("Luyện theo chủ đề", "Mỗi chủ đề là một buổi luyện đủ bốn bước: nhắc lại lý thuyết, ví dụ mẫu, trắc nghiệm rồi lập trình, đi từ cơ bản đến nâng cao."));
    root.appendChild(h("div", { class: "topic-grid" }, S.content.topics.map((t) => {
      const st = stats[t.id];
      const info = store.poolInfo(t.id);
      const seen = info.total - info.unseen;
      const acc = st.seen ? Math.round((st.firstOk / st.seen) * 100) : null;
      // Chủ đề yếu: đã làm đủ nhiều để con số có nghĩa mà vẫn đúng dưới 60%.
      const weak = acc !== null && acc < 60 && st.seen >= 5;
      return h("a", { class: "card topic-card", href: "#/practice/" + t.id },
        h("div", { class: "topic-top" }, h("b", null, t.name), h("span", { class: "muted small" }, "Slide " + t.lectures.join(", "))),
        h("div", { class: "topic-acc" + (acc === null ? " none" : "") },
          acc === null ? "Chưa làm" : [h("b", null, acc + "%"), h("span", null, "đúng lần đầu")],
          weak ? h("span", { class: "chip bad" }, "Cần ôn lại") : null),
        bar(seen, info.total),
        h("div", { class: "topic-foot" },
          h("span", null, seen + "/" + info.total + " câu đã gặp"),
          h("span", null, st.exTotal ? "Code " + st.exPassed + "/" + st.exTotal : "Không có code")));
    })));
    return root;
  }

  const topic = S.topics[topicId];
  const bank = S.content.bank[topicId] || { recap: "", examples: [], exercises: [], generators: 0 };
  const exs = topicExercises(topicId);

  // Trang làm một bài lập trình của ngân hàng chủ đề.
  if (sub === "code") {
    const own = (bank.exercises || []);
    const idx = Math.min(Math.max(Number(k) || 1, 1), Math.max(own.length, 1));
    root.className = "page wide";
    root.appendChild(h("div", { class: "crumbs" }, h("a", { href: "#/practice/" + topicId }, icon("back", 15), topic.name)));
    root.appendChild(pageHead("Lập trình: " + topic.name, "Mỗi bài đi theo trình tự: nhắc lại lý thuyết, ví dụ mẫu, rồi mới tới đề bài."));
    if (!own.length) {
      root.appendChild(emptyState("Chủ đề này chưa có bài lập trình riêng", "Các bài code của chủ đề nằm trong buổi học tương ứng.",
        h("a", { class: "btn", href: "#/practice/" + topicId }, "Về chủ đề " + topic.name)));
      return root;
    }
    const pills = h("div", { class: "pills" });
    const drawPills = () => {
      clear(pills);
      own.forEach((e, i) => {
        const passed = store.exState(e.id).passed;
        pills.appendChild(h("a", { class: "pill" + (i + 1 === idx ? " on" : "") + (passed ? " ok" : ""), href: "#/practice/" + topicId + "/code/" + (i + 1), "aria-current": i + 1 === idx ? "page" : null },
          passed ? icon("check", 14) : null, "Bài " + (i + 1), h("span", { class: "muted small" }, "mức " + e.level)));
      });
    };
    drawPills();
    root.appendChild(pills);
    root.appendChild(exercisePanel(own[idx - 1], { onPassed: drawPills }));
    return root;
  }

  const st = stats[topicId];
  const info = store.poolInfo(topicId);
  const days = S.content.days.filter((d) => d.type === "lesson" && d.topics.includes(topicId));
  root.appendChild(h("div", { class: "crumbs" }, h("a", { href: "#/practice" }, icon("back", 15), "Tất cả chủ đề")));
  root.appendChild(pageHead(topic.name, topic.lectures.map((id) => "Slide " + id + ": " + (S.content.lectures[id] || {}).title).join("; ") + "."));
  root.appendChild(h("div", { class: "tiles four" },
    tile("Câu hỏi của chủ đề", String(info.total), info.theory + " câu lý thuyết"),
    tile("Chưa gặp lần nào", String(info.unseen), info.theoryUnseen + " câu lý thuyết"),
    tile("Đúng ngay lần đầu", st.seen ? Math.round((st.firstOk / st.seen) * 100) + "%" : "–", "trên " + st.seen + " câu đã làm"),
    tile("Câu sinh ngẫu nhiên", st.genN ? Math.round((st.genOk / st.genN) * 100) + "%" : "–", st.generators ? "đã làm " + st.genN + " câu, không bao giờ lặp" : "chủ đề này không có")));

  // Bước 1: nhắc lại lý thuyết
  root.appendChild(h("section", { class: "card step" },
    stepHead(1, "Nhắc lại lý thuyết", "Đọc 3–5 phút, rồi thử tự nói lại từng ý mà không nhìn."),
    bank.recap
      ? h("details", { class: "fold", open: !st.seen }, h("summary", null, st.seen ? "Mở phần tóm tắt lý thuyết" : "Tóm tắt lý thuyết của chủ đề"), mdEl(bank.recap))
      : h("p", { class: "muted" }, "Chủ đề này chưa có bản tóm tắt riêng. Xem lại phần lý thuyết trong buổi học bên dưới."),
    h("div", { class: "row wrap" }, h("span", { class: "muted small" }, "Lý thuyết đầy đủ:"),
      days.map((d) => h("a", { class: "chip link", href: "#/day/" + d.day + "/theory" }, "Ngày " + d.day + ": " + d.title)))));

  // Bước 2: ví dụ mẫu
  if ((bank.examples || []).length) {
    root.appendChild(h("section", { class: "card step" },
      stepHead(2, "Ví dụ mẫu", "Câu hỏi kiểu đề thi kèm cách suy luận từng bước. Che lời giải, tự làm, rồi mới so."),
      bank.examples.map((ex, i) => h("details", { class: "fold", open: i === 0 && !st.seen }, h("summary", null, "Ví dụ " + (i + 1) + ": " + ex.title), mdEl(ex.md)))));
  }

  // Bước 3: trắc nghiệm từ cơ bản đến nâng cao
  let mode = "mix";
  let size = 20;
  const area = h("div");
  const modeBox = h("div", { class: "pills" });
  const sizeBox = h("div", { class: "pills" });
  const MODES = [["mix", "Tổng hợp"], ["theory", "Chỉ lý thuyết"], ["code", "Chỉ đọc code"]];
  const hint = h("p", { class: "muted small" });
  const drawControls = () => {
    clear(modeBox);
    MODES.forEach(([id, label]) => modeBox.appendChild(h("button", { class: "pill" + (mode === id ? " on" : ""), type: "button", "aria-pressed": String(mode === id), onclick: () => { mode = id; drawControls(); } }, label)));
    clear(sizeBox);
    [10, 20, 30, 40].forEach((n) => sizeBox.appendChild(h("button", { class: "pill" + (size === n ? " on" : ""), type: "button", "aria-pressed": String(size === n), onclick: () => { size = n; drawControls(); } }, n + " câu")));
    const fresh = mode === "theory" ? info.theoryUnseen : mode === "code" ? info.unseen - info.theoryUnseen : info.unseen;
    hint.textContent = "Ưu tiên câu từng sai, rồi câu chưa gặp (còn " + fresh + " câu), rồi câu lâu nhất chưa gặp lại. "
      + (mode !== "theory" && bank.generators ? "Mỗi lượt có thêm vài câu số liệu sinh ngẫu nhiên, lần nào cũng khác." : "");
  };
  drawControls();
  const startBtn = h("button", { class: "btn primary", type: "button", onclick: start }, "Bắt đầu lượt luyện", icon("arrow", 16));
  async function start() {
    startBtn.disabled = true;
    // Khoảng một phần tư lượt luyện là câu sinh ngẫu nhiên (nếu chủ đề có mẫu sinh).
    const nGen = mode !== "theory" && bank.generators ? Math.max(2, Math.round(size / 4)) : 0;
    const fixed = store.buildSession(topicId, size - nGen, mode);
    const generated = await store.fetchGenerated(topicId, nGen);
    const extra = generated.length < nGen ? store.buildSession(topicId, size, mode).filter((q) => !fixed.includes(q)).slice(0, nGen - generated.length) : [];
    const questions = fixed.concat(extra, generated).sort((a, b) => store.levelOf(a) - store.levelOf(b) || (a.type === "concept" ? 0 : 1) - (b.type === "concept" ? 0 : 1));
    startBtn.disabled = false;
    clear(area).appendChild(quizRunner({
      questions,
      emptyText: "Chưa có câu hỏi nào cho lựa chọn này. Thử đổi sang Tổng hợp ở mục Nội dung phía trên.",
      extraActions: () => h("button", { class: "btn primary", type: "button", onclick: start }, "Làm lượt khác (câu mới)"),
    }));
    scrollToEl(area, "start");
  }
  root.appendChild(h("section", { class: "card step" },
    stepHead(3, "Trắc nghiệm: từ cơ bản đến nâng cao", "Câu được xếp theo mức Cơ bản → Vận dụng → Nâng cao; trong mỗi mức, câu lý thuyết đi trước."),
    h("div", { class: "session-controls" },
      h("div", null, h("span", { class: "ctl-label" }, "Nội dung"), modeBox),
      h("div", null, h("span", { class: "ctl-label" }, "Độ dài"), sizeBox)),
    hint,
    h("div", { class: "row" }, startBtn)));
  root.appendChild(area);

  // Bước 4: lập trình từ cơ bản đến nâng cao
  root.appendChild(h("section", { class: "card step" },
    stepHead(4, "Lập trình: từ cơ bản đến nâng cao", "Mỗi bài mở đầu bằng phần nhắc lý thuyết và một ví dụ mẫu, sau đó mới tới đề."),
    exs.length ? h("div", { class: "ex-list" }, exs.map((e) => {
      const passed = store.exState(e.id).passed;
      return h("a", { class: "ex-row" + (passed ? " ok" : ""), href: exerciseHref(e) },
        h("span", { class: "ck" }, passed ? icon("check", 15) : null),
        h("span", { class: "grow" }, e.title),
        h("span", { class: "chip lvl" + e.level }, "Mức " + e.level),
        h("span", { class: "muted small" }, e.bank ? "Luyện thêm" : "Ngày " + e.day));
    })) : h("p", { class: "muted" }, "Chủ đề này là lý thuyết, không có bài lập trình.")));
  return root;
}

// ---- Sân chơi code --------------------------------------------------------

export function playground() {
  const root = h("div", { class: "page wide" });
  root.appendChild(pageHead("Sân chơi code", "Chạy thử bất kỳ đoạn Python nào: kiểm tra một ví dụ trong slide, thử một ý tưởng, hay tự đặt câu hỏi “đoạn này in ra gì?”."));
  const saved = S.progress.playground || {};
  const out = h("div", { class: "ex-output", "aria-live": "polite" }, h("div", { class: "muted small" }, "Bấm Chạy để xem chương trình in ra gì. Kết quả hiện ở đây."));
  const stdin = h("textarea", { class: "stdin", name: "stdin", autocomplete: "off", translate: "no", rows: 3, spellcheck: "false", placeholder: "Mỗi dòng là một lần input()…" });
  stdin.value = saved.stdin || "";
  const persist = () => { S.progress.playground = { code: editor.value, stdin: stdin.value }; store.save(); };
  stdin.addEventListener("input", persist);
  const btn = h("button", { class: "btn primary", type: "button", title: "Ctrl+Enter", onclick: run }, icon("play", 15), "Chạy");
  const editor = createEditor({
    value: saved.code || '# Viết code Python ở đây rồi bấm Chạy (Ctrl+Enter)\nfor i in range(1, 6):\n    print(i, i ** 2)\n',
    rows: 20, onChange: persist, onRun: run,
  });
  async function run() {
    btn.disabled = true;
    clear(out).appendChild(h("div", { class: "muted small" }, "Đang chạy…"));
    try {
      clear(out).appendChild(renderRun(await store.runCode(editor.value, stdin.value)));
    } catch (err) {
      clear(out).appendChild(h("pre", { class: "out err", text: err.message }));
    }
    btn.disabled = false;
  }
  const box = h("div", { class: "play" });
  box.append(
    h("div", { class: "play-left" },
      h("div", { class: "workbench" }, editor.el,
        h("div", { class: "ex-bar" }, btn, keys("Ctrl", "Enter"), h("span", { class: "spacer" }),
          h("span", { class: "muted small" }, "Giới hạn " + store.RUN_SECONDS + " giây mỗi lần chạy")))),
    splitter(box, { key: "play", initial: 58, min: 36, max: 72 }),
    h("div", { class: "play-right" }, h("label", { class: "stdin-label" }, h("span", null, "Dữ liệu nhập"), stdin), out));
  root.appendChild(box);
  return root;
}

// ---- Tài liệu -------------------------------------------------------------

export function docs() {
  const root = h("div", { class: "page" });
  root.appendChild(pageHead("Tài liệu", "Nguồn gốc của lộ trình và những nơi để đọc, luyện thêm."));

  root.appendChild(block("Slide từng bài giảng", null,
    h("div", { class: "surface lec-list" }, Object.entries(S.content.lectures).map(([id, lec]) => {
      const days = S.content.days.filter((d) => (d.lectures || []).includes(id));
      return h("div", { class: "lec-row" },
        h("a", { class: "lec-link", href: lec.url, target: "_blank", rel: "noopener" }, h("b", null, id), h("span", null, lec.title)),
        days.length ? h("span", { class: "lec-days muted small" }, "Ngày ",
          days.map((d, i) => [i ? ", " : null, h("a", { href: "#/day/" + d.day, title: "Ngày " + d.day + ": " + d.title }, String(d.day))])) : null);
    }))));

  for (const group of S.content.resources) {
    root.appendChild(block(group.group, null,
      h("ul", { class: "surface res-list" }, group.items.map((it) => h("li", null,
        h("a", { href: it.url, target: "_blank", rel: "noopener" }, it.title), h("div", { class: "muted small" }, it.note))))));
  }

  root.appendChild(block("Hình thức đánh giá của học phần", null,
    h("div", { class: "surface table-wrap" }, h("table", { class: "stat-table" },
      h("thead", null, h("tr", null, h("th", { scope: "col" }, "Hạng mục"), h("th", { scope: "col" }, "Tỉ trọng"), h("th", { scope: "col" }, "Hình thức"))),
      h("tbody", null,
        h("tr", null, h("td", null, "Chuyên cần"), h("td", null, "10%"), h("td", null, "Quiz trên Canvas")),
        h("tr", null, h("td", null, "Kỹ năng lập trình hàng tuần"), h("td", null, "30%"), h("td", null, "10 bài test offline")),
        h("tr", null, h("td", null, "Thi tiến độ lần 1 và 2"), h("td", null, "15% + 15%"), h("td", null, "Lập trình offline, không Internet")),
        h("tr", null, h("td", null, "Thi cuối kỳ"), h("td", null, "30%"), h("td", null, "Trắc nghiệm trên giấy, không Internet"))))),
    h("p", { class: "muted small" }, "Theo slide Bài 0 của học kỳ 1 năm 2025–2026. Hãy đối chiếu với thông báo của lớp bạn.")));

  // Trên Android, tệp .json lấy từ Drive hay Zalo thường không mang đúng loại tệp, nên không lọc.
  const fileInput = h("input", { type: "file", accept: store.OFFLINE ? null : "application/json", style: { display: "none" } });
  fileInput.addEventListener("change", async () => {
    const file = fileInput.files[0];
    if (!file) return;
    try {
      const data = JSON.parse(await file.text());
      if (!data || typeof data !== "object" || !data.quiz) throw new Error("Tệp không đúng định dạng tiến độ.");
      const ok = await confirmBox({ title: "Nhập tiến độ từ tệp?", body: "Tiến độ hiện tại sẽ bị thay thế bằng nội dung của tệp.", okText: "Nhập", danger: true });
      if (!ok) return;
      await store.importProgress(data);
      toast("Đã nhập tiến độ.", "ok");
      route();
    } catch (err) {
      toast("Không nhập được: " + err.message, "bad");
    }
    fileInput.value = "";
  });
  root.appendChild(block("Sao lưu tiến độ",
    store.OFFLINE
      ? "Tiến độ được lưu trong bộ nhớ của app, mỗi ngày có một bản sao. Muốn chuyển sang máy tính (hoặc ngược lại): bấm Tải tệp sao lưu rồi gửi tệp sang máy kia, ở đó mở mục Tài liệu và bấm Nhập từ tệp. Xoá app là mất tiến độ, nên hãy sao lưu trước."
      : "Tiến độ được lưu trong tệp data/progress.json của thư mục project, mỗi ngày có một bản sao trong data/backups.",
    h("div", { class: "row wrap" },
      h("button", {
        class: "btn", type: "button", onclick: async () => {
          try {
            await store.saveFile("tien-do-tdtt-" + today() + ".json", JSON.stringify(S.progress, null, 2));
          } catch (err) {
            if (!/cancel/i.test(String(err && err.message))) toast("Không lưu được tệp: " + err.message, "bad");
          }
        },
      }, "Tải tệp sao lưu"),
      h("button", { class: "btn", type: "button", onclick: () => fileInput.click() }, "Nhập từ tệp"), fileInput,
      h("span", { class: "spacer" }),
      h("button", {
        class: "btn danger", type: "button", onclick: async () => {
          const ok = await confirmBox({
            title: "Xoá toàn bộ tiến độ?",
            body: "Mọi câu trả lời, bài làm và lịch sử thi thử sẽ bị xoá. " + (store.OFFLINE
              ? "Bản sao hằng ngày của app vẫn được giữ."
              : "Bản sao lưu hằng ngày trong `data/backups` vẫn được giữ."),
            okText: "Xoá hết", danger: true,
          });
          if (!ok) return;
          await store.resetProgress();
          toast("Đã xoá tiến độ.");
          location.hash = "#/";
        },
      }, "Xoá tiến độ"))));
  return root;
}
