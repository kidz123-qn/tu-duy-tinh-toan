// Màn hình Hôm nay, kiểu "phiên dòng lệnh": mỗi khối mở bằng một lệnh ($ tdtt hom-nay, $ git log…).
// Buổi học hôm nay và tiến độ từng bước, mục tiêu ngày, lộ trình dạng lịch sử git, câu đến hạn ôn,
// lịch hoạt động 12 tuần và huy hiệu.

import { h, clear, icon, today, fmtDate } from "./util.js";
import * as store from "./store.js";
import { pageHead, topicChips, lectureLinks, mockScore } from "./views.js";
import { EXAM_NAMES } from "./route.js";

const { S } = store;

// Dòng lệnh ở đầu mỗi khối. Chỉ để trang trí nên trình đọc màn hình bỏ qua; tiêu đề thật của khối là h2 ẩn.
function cmd(text, arg, title) {
  return [h("p", { class: "cmd", "aria-hidden": "true" }, h("span", { class: "cmd-ps" }, "$ "), h("b", null, text), arg ? " " + arg : null),
    title ? h("h2", { class: "sr-only" }, title) : null];
}

// Còn bao nhiêu ngày tới kỳ thi và cần học nhanh cỡ nào; hoặc ô đặt ngày thi.
function examNote(cur) {
  const box = h("div", { class: "route-note" });
  function draw(editing) {
    clear(box);
    const left = store.examCountdown();
    const date = S.progress.settings.examDate;
    if (!date || editing) {
      const input = h("input", { type: "date", class: "input", name: "ngay-thi", autocomplete: "off", value: date || "", min: today(), "aria-label": "Ngày thi" });
      box.appendChild(h("div", { class: "grow" },
        h("b", null, "Kỳ thi gần nhất của bạn là ngày nào?"),
        h("p", { class: "muted small" }, "Đặt ngày thi để trang tính số buổi cần học mỗi ngày.")));
      box.appendChild(h("div", { class: "row" }, input,
        h("button", { class: "btn primary", type: "button", onclick: () => { store.setExamDate(input.value); draw(false); } }, "Lưu ngày thi"),
        date ? h("button", { class: "btn", type: "button", onclick: () => draw(false) }, "Huỷ") : null));
      return;
    }
    const phase = S.content.phases.find((p) => cur && p.days.includes(cur.day)) || S.content.phases[0];
    const remain = phase.days.filter((n) => !store.dayState(store.dayByNumber(n)).done).length;
    const when = fmtDate(date, true);
    let lead, rest;
    if (left < 0) {
      lead = "Ngày thi " + when + " đã qua.";
      rest = " Hãy đặt ngày của kỳ thi tiếp theo.";
    } else if (left === 0) {
      lead = "Thi hôm nay.";
      rest = " Chỉ nên ôn nhẹ các câu sai và đọc lại phần Bẫy thường gặp.";
    } else {
      lead = "Còn " + left + " ngày";
      rest = " tới kỳ thi " + when + ". ";
      if (!remain) rest += "Bạn đã học xong giai đoạn này: dùng thời gian còn lại để thi thử và ôn câu sai.";
      else {
        const per = remain / left;
        rest += "Còn " + remain + " buổi của giai đoạn " + phase.id + ". " + (per <= 1.05
          ? "Mỗi ngày một buổi là kịp."
          : "Để kịp, cần khoảng " + (Math.ceil(per * 10) / 10).toString().replace(".", ",") + " buổi mỗi ngày: hãy gộp các buổi bạn đã vững.");
      }
    }
    box.appendChild(h("p", { class: "grow" }, h("b", { class: "route-days" + (left >= 0 && left <= 3 ? " hot" : "") }, lead), rest));
    box.appendChild(h("button", { class: "ghost-btn", type: "button", onclick: () => draw(true) }, "Đổi ngày thi"));
  }
  draw(false);
  return box;
}

// Các bước của buổi hôm nay, theo đúng thứ tự nên làm. Bước đầu tiên chưa xong là việc tiếp theo.
function sessionSteps(cur, due) {
  const st = store.dayState(cur);
  const base = "#/day/" + cur.day;
  const steps = [{
    label: "Ôn câu sai đến hạn", href: "#/review", done: !due.length,
    state: due.length ? due.length + " câu" : "Không có câu nào",
    cta: "Ôn " + due.length + " câu đến hạn",
  }];
  if (cur.type === "mock") {
    const last = st.runs[st.runs.length - 1];
    steps.push({
      label: "Làm bài thi thử", href: base, done: st.done,
      state: last ? "Lần gần nhất: " + mockScore(last) : st.started ? "Đang làm dở" : "Chưa làm",
      cta: st.started ? "Làm tiếp bài thi thử" : "Mở bài thi thử",
    });
  } else if (cur.missing) {
    steps.push({ label: "Nội dung đang được bổ sung", href: base, done: false, state: "", cta: "Mở Ngày " + cur.day });
  } else {
    steps.push(
      { label: "Đọc lý thuyết", href: base + "/theory", done: st.theory, state: st.theory ? "Đã đọc" : "Chưa đọc", cta: "Đọc lý thuyết" },
      {
        label: "Trắc nghiệm", href: base + "/quiz", done: st.answered === st.quizTotal,
        state: st.answered + "/" + st.quizTotal + " câu", cta: st.answered ? "Làm tiếp trắc nghiệm" : "Làm trắc nghiệm",
      },
      {
        label: "Lập trình", href: base + "/code", done: st.passed === st.exTotal,
        state: st.passed + "/" + st.exTotal + " bài đạt", cta: st.passed ? "Làm tiếp bài lập trình" : "Làm bài lập trình",
      },
      {
        label: "Tổng kết buổi học", href: base + "/done", done: st.done,
        state: st.ready ? "Đủ điều kiện" : "", cta: "Tổng kết và hoàn thành Ngày " + cur.day,
      });
  }
  return steps;
}


// Thanh tiến độ một dòng: tên, vạch, số. `cls`: "next" cho bước nên làm tiếp, "goal" cho mục tiêu ngày.
function meter(label, ratio, value, href, cls) {
  const inner = [h("span", { class: "m-label" }, label),
    h("span", { class: "m-track", "aria-hidden": "true" }, h("i", { style: { transform: "scaleX(" + Math.max(0, Math.min(1, ratio)) + ")" } })),
    h("span", { class: "m-val" }, value)];
  return href ? h("a", { class: "meter " + (cls || ""), href }, inner) : h("div", { class: "meter " + (cls || "") }, inner);
}

function todayBlock(cur, due) {
  const sec = h("section", { class: "cmd-block today" }, cmd("tdtt hom-nay", null, null));
  if (!cur) {
    sec.append(h("h2", { class: "today-title" }, "Bạn đã hoàn thành cả " + S.content.days.length + " ngày"),
      h("p", { class: "muted" }, "Giữ phong độ cho tới ngày thi: thi thử lại và ôn các câu từng sai."),
      h("div", { class: "today-cta" }, h("a", { class: "btn primary big", href: "#/mock" }, "Thi thử"),
        due.length ? h("a", { class: "btn big", href: "#/review" }, "Ôn " + due.length + " câu đến hạn") : null));
    return sec;
  }
  const steps = sessionSteps(cur, due);
  const next = steps.find((s) => !s.done) || steps[steps.length - 1];
  sec.append(h("div", { class: "today-head" },
    h("div", { class: "grow" },
      h("p", { class: "today-meta mono" }, fmtDate(today(), true) + ", ngày " + cur.day + "/" + S.content.days.length + ", khoảng " + cur.minutes + " phút"),
      h("h2", { class: "today-title" }, cur.title),
      h("div", { class: "chips" }, topicChips(cur), lectureLinks(cur))),
    h("div", { class: "today-cta" },
      h("a", { class: "btn primary big", href: next.href }, icon("play", 15), next.cta),
      h("a", { class: "btn big", href: "#/plan" }, "Lộ trình"))));

  const st = store.dayState(cur);
  const box = h("div", { class: "term" });
  for (const s of steps) {
    let ratio = s.done ? 1 : 0;
    if (s.href.endsWith("/quiz")) ratio = st.quizTotal ? st.answered / st.quizTotal : 0;
    if (s.href.endsWith("/code")) ratio = st.exTotal ? st.passed / st.exTotal : 0;
    if (s.href === "#/review") ratio = s.done ? 1 : 0;
    box.appendChild(meter(s.label.toLowerCase(), ratio, s.state || (s.done ? "xong" : ""), s.href, s === next ? "next" : s.done ? "done" : ""));
  }
  const g = store.todayGoal();
  box.appendChild(meter("mục tiêu hôm nay", g.ratio, g.q + "/" + g.goal.q + " câu, " + g.ex + "/" + g.goal.ex + " bài", null, "goal" + (g.done ? " done" : "")));
  sec.append(box, examNote(cur));
  return sec;
}

// Lộ trình dạng `git log --graph`: kỳ thi sắp tới ở trên, rồi các ngày kế tiếp, hôm nay (HEAD), các ngày đã xong.
function logBlock(cur) {
  const sec = h("section", { class: "cmd-block" }, cmd("git log --graph", "lo-trinh", "Lộ trình 28 ngày"));
  const total = S.content.days.length;
  const at = cur ? cur.day : total + 1;
  const phase = S.content.phases.find((p) => p.days.includes(at)) || S.content.phases[S.content.phases.length - 1];
  const examDay = phase.days[phase.days.length - 1];
  const rows = [];
  const push = (n, gap) => {
    const day = store.dayByNumber(n);
    const st = store.dayState(day);
    rows.push({ n, day, st, gap });
  };
  if (examDay > at + 2) { push(examDay, true); }
  for (let n = Math.min(at + 2, total); n >= Math.max(1, at - 3); n--) push(n, false);
  const list = h("ol", { class: "glog" });
  for (const r of rows) {
    const isCur = cur && r.n === cur.day;
    const cls = r.st.done ? "done" : isCur ? "head" : "todo";
    const tags = [];
    if (isCur) tags.push(h("span", { class: "ref head" }, "HEAD → hôm nay"));
    if (r.n === phase.days[phase.days.length - 1] || r.n === examDay) tags.push(h("span", { class: "ref exam" }, EXAM_NAMES[phase.id] || "kỳ thi"));
    list.appendChild(h("li", { class: "glog-row " + cls + (r.gap ? " gap" : "") },
      h("a", { href: "#/day/" + r.n },
        h("span", { class: "glog-dot", "aria-hidden": "true" }),
        h("span", { class: "glog-n mono" }, "ngay-" + String(r.n).padStart(2, "0")),
        h("span", { class: "glog-msg" }, r.day.title, h("span", { class: "sr-only" }, r.st.done ? " (đã xong)" : isCur ? " (hôm nay)" : "")),
        tags.length ? h("span", { class: "glog-refs" }, tags) : null)));
  }
  sec.append(list, h("a", { class: "link-btn mono", href: "#/plan" }, "xem cả " + total + " ngày"));
  return sec;
}

function reviewBlock(due) {
  return h("section", { class: "cmd-block" }, cmd("tdtt on-tap", null, "Câu sai đến hạn ôn"),
    h("div", { class: "big-line" }, h("b", { class: "big-num mono" }, String(due.length)), h("span", { class: "muted" }, due.length ? "câu sai đến hạn ôn" : "không có câu nào đến hạn")),
    due.length ? h("a", { class: "btn", href: "#/review" }, "Ôn ngay") : h("p", { class: "muted small" }, "Câu trả lời sai sẽ quay lại đây sau 1, 2, 4, 7, 14 ngày."));
}

const WEEKDAYS = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"];

function activityBlock() {
  const cells = store.activityWeeks(12);
  const learned = cells.filter((c) => c.n > 0).length;
  const grid = h("div", { class: "heat-grid", role: "img", "aria-label": "Lịch hoạt động 12 tuần: " + learned + " ngày có học. Ô càng đậm là học càng nhiều." },
    WEEKDAYS.map((d, i) => h("span", { class: "heat-day", style: { gridRow: String(i + 1) }, "aria-hidden": "true" }, i % 2 ? "" : d)),
    cells.map((c) => h("span", { class: "heat-cell l" + c.level + (c.future ? " future" : "") + (c.date === today() ? " now" : ""), title: fmtDate(c.date, true) + (c.n ? ": " + c.n + " điểm hoạt động" : ": chưa học") })));
  const streak = store.streak();
  return h("section", { class: "cmd-block" }, cmd("tdtt hoat-dong", "--12-tuan", "Hoạt động 12 tuần"),
    h("div", { class: "heat-wrap" }, grid),
    h("div", { class: "heat-foot" },
      h("span", null, "chuỗi ", h("b", { class: "warn-text" }, streak + " ngày"), ", dài nhất " + store.bestStreak()),
      h("span", { class: "heat-legend", "aria-hidden": "true" }, "ít", [0, 1, 2, 3].map((l) => h("i", { class: "heat-cell l" + l })), "nhiều")));
}

function badgeBlock() {
  const list = store.badges();
  const got = list.filter((b) => b.got);
  // Đã có xếp trước; trong số chưa có, cái gần đạt nhất (ít thiếu nhất) lên trước để biết nên nhắm cái nào.
  const shown = got.concat(list.filter((b) => !b.got)).slice(0, 6);
  return h("section", { class: "cmd-block" }, cmd("tdtt huy-hieu", null, "Huy hiệu"),
    h("p", { class: "muted small" }, "Đã có " + got.length + "/" + list.length),
    h("ul", { class: "badges" }, shown.map((b) => h("li", { class: "badge-row" + (b.got ? " got" : "") },
      h("span", { class: "badge-ic mono", "aria-hidden": "true" }, b.icon),
      h("span", { class: "grow" }, h("b", null, b.name), h("span", { class: "muted small" }, b.got ? b.note : b.note + ", " + b.miss)),
      h("span", { class: "badge-mark mono", "aria-hidden": "true" }, b.got ? "[✓]" : "[ ]"),
      h("span", { class: "sr-only" }, b.got ? "đã có" : "chưa có")))),
    list.length > 6 ? h("a", { class: "link-btn mono", href: "#/stats" }, "xem cả " + list.length + " huy hiệu trong Thống kê") : null);
}

export function dashboard() {
  const cur = store.currentDay();
  const due = store.dueQuestions();
  const root = h("div", { class: "page home" });
  root.appendChild(pageHead("Hôm nay", null));
  root.firstChild.classList.add("sr-only");
  if (S.warning) root.appendChild(h("div", { class: "note warn" }, "Một tệp nội dung đang lỗi nên trang dùng bản đã nạp trước đó: " + S.warning));
  root.appendChild(todayBlock(cur, due));
  root.appendChild(h("div", { class: "home-grid" },
    h("div", { class: "home-main" }, logBlock(cur), h("section", { class: "cmd-block rules" }, cmd("cat", "quy-tac.txt", "Ba quy tắc khi luyện"),
      h("ol", null,
        h("li", null, "Không dùng AI, không tra mạng trong lúc làm bài: bài thi tiến độ và cuối kỳ đều offline."),
        h("li", null, "Tự gõ từng dòng code. Đọc lời giải mà không gõ lại thì gần như không nhớ."),
        h("li", null, "Câu nào sai phải gặp lại: ôn câu sai trước khi học bài mới.")))),
    h("div", { class: "home-side" }, reviewBlock(due), activityBlock(), badgeBlock())));
  return root;
}
