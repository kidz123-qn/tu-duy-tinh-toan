// Khung làm trắc nghiệm kiểu luyện tập: mỗi lần một câu, chấm ngay và giải thích.

import { h, clear, mdInline, codeBlock, shuffle, newSeed, icon, keys } from "./util.js";
import { S, recordAnswer, levelOf } from "./store.js";
import { fromPointer, wipe, play, enter, ms } from "./motion.js";

const LETTERS = ["A", "B", "C", "D", "E"];
const TYPE_LABEL = { output: "Đoán kết quả", concept: "Lý thuyết", bug: "Tìm lỗi", fill: "Điền chỗ trống" };
const LEVEL_LABEL = { 1: "Cơ bản", 2: "Vận dụng", 3: "Nâng cao" };

// Phương án là output của chương trình thì hiển thị nguyên văn bằng phông đơn cách.
export function isMono(q, text) {
  if (text.includes("\n")) return true;
  if (q.mono !== undefined) return !!q.mono;
  return q.verify === "stdout" || (!!q.check && q.type === "output");
}

export function optionOrder(q, seed) {
  return shuffle(q.options.map((_, i) => i), seed + q.id);
}

export function renderOption(q, text) {
  if (isMono(q, text)) return h("span", { class: "opt-text mono", text });
  return h("span", { class: "opt-text", html: mdInline(text) });
}

// Phản hồi sau khi chấm một câu, chỉ khi bấm bằng con trỏ (trả lời bằng phím thì mọi thứ hiện ngay):
// dấu tích của đáp án đúng được vẽ ra, phần giải thích hiện lên liền sau. Màu của các phương án đổi tức thì.
export function answerFeedback(scope) {
  const right = scope.querySelector(".opt.correct .opt-mark");
  const wrong = scope.querySelector(".opt.wrong .opt-mark");
  const explain = scope.querySelector(".explain");
  if (right) wipe(right);
  if (wrong) play(wrong, [{ opacity: 0 }, { opacity: 1 }], { duration: ms("--dur-press") });
  if (explain) enter(explain, { rise: 4, delay: 60 });
}

export function questionBody(q) {
  return [
    h("div", { class: "q-text", html: mdInline(q.q) }),
    q.code ? codeBlock(q.code) : null,
    q.stdin ? h("div", { class: "q-stdin" }, h("span", null, "Dữ liệu nhập: "), h("code", { text: q.stdin.replace(/\n$/, "").replace(/\n/g, " ⏎ ") })) : null,
  ];
}

/**
 * @param questions  danh sách câu hỏi
 * @param resume     true: hiển thị lại các câu đã trả lời trước đó (dùng cho bài hằng ngày)
 * @param onFinish   gọi khi người học xem bảng kết quả
 * @param onAnswer   gọi sau mỗi câu trả lời (để nơi khác cập nhật bộ đếm)
 * @param extraActions  (summary) => các nút bổ sung ở màn kết quả
 */
export function quizRunner({ questions, resume = false, onFinish, onAnswer, extraActions, emptyText }) {
  const root = h("div", { class: "quiz" });
  if (!questions.length) {
    root.appendChild(h("div", { class: "empty" }, emptyText || "Chưa có câu hỏi nào ở đây."));
    return root;
  }

  let seed = newSeed();
  let answers = {};      // id -> { sel, ok }
  let idx = 0;
  let picked = null;
  let finished = false;
  let reported = false;   // onFinish chỉ gọi một lần cho mỗi lượt làm

  function loadResume() {
    answers = {};
    if (!resume) return;
    for (const q of questions) {
      const rec = S.progress.quiz[q.id];
      if (rec && rec.sel !== undefined) answers[q.id] = { sel: rec.sel, ok: rec.sel === q.answer, old: true };
    }
  }

  function firstOpen() {
    const i = questions.findIndex((q) => !answers[q.id]);
    return i === -1 ? questions.length : i;
  }

  function strip() {
    return h("div", { class: "q-strip", role: "group", "aria-label": "Danh sách câu hỏi" },
      questions.map((q, i) => {
        const a = answers[q.id];
        const cls = "q-dot" + (a ? (a.ok ? " ok" : " bad") : "") + (i === idx && !finished ? " cur" : "");
        const state = a ? (a.ok ? ", đúng" : ", sai") : ", chưa làm";
        return h("button", {
          class: cls, type: "button", title: "Câu " + (i + 1) + state, "aria-label": "Câu " + (i + 1) + state,
          "aria-current": i === idx && !finished ? "true" : null,
          onclick: () => { finished = false; idx = i; picked = null; draw(); },
        }, String(i + 1));
      }));
  }

  function drawQuestion() {
    const q = questions[idx];
    const done = answers[q.id];
    const order = optionOrder(q, seed);
    const topic = S.topics[q.topic];

    const opts = h("div", { class: "opts", role: "radiogroup" }, order.map((orig, pos) => {
      let cls = "opt";
      if (done) {
        if (orig === q.answer) cls += " correct";
        else if (orig === done.sel) cls += " wrong";
        else cls += " dim";
      } else if (picked === orig) cls += " picked";
      return h("button", {
        class: cls, type: "button", role: "radio", "aria-checked": String(picked === orig), disabled: !!done,
        onclick: () => { picked = orig; draw(); },
      }, h("span", { class: "opt-key" }, LETTERS[pos]), renderOption(q, q.options[orig]),
        done && orig === q.answer ? h("span", { class: "opt-mark" }, icon("check", 16)) : null,
        done && orig === done.sel && orig !== q.answer ? h("span", { class: "opt-mark" }, icon("x", 16)) : null);
    }));

    const isLast = idx === questions.length - 1;
    const allDone = questions.every((x) => answers[x.id]);
    let action;
    if (!done) {
      action = h("button", { class: "btn primary", type: "button", disabled: picked === null, onclick: check }, "Kiểm tra", keys("Enter"));
    } else if (allDone) {
      action = h("button", { class: "btn primary", type: "button", onclick: () => { finished = true; draw(); } }, "Xem kết quả", keys("Enter"));
    } else {
      action = h("button", { class: "btn primary", type: "button", onclick: next }, isLast ? "Tới câu chưa làm" : "Câu tiếp theo", keys("Enter"));
    }
    const last = LETTERS[q.options.length - 1];

    return h("div", { class: "card q-card" },
      h("div", { class: "q-head" },
        h("span", { class: "q-num" }, "Câu " + (idx + 1) + "/" + questions.length),
        h("span", { class: "chip" }, TYPE_LABEL[q.type] || "Câu hỏi"),
        h("span", { class: "chip lvl" + levelOf(q) }, LEVEL_LABEL[levelOf(q)]),
        topic ? h("span", { class: "chip soft" }, topic.name) : null,
        q.generated ? h("span", { class: "chip soft", title: "Số liệu của câu này được sinh ngẫu nhiên, mỗi lượt luyện một khác" }, "Số liệu ngẫu nhiên") : null),
      questionBody(q),
      opts,
      done ? h("div", { class: "explain " + (done.ok ? "ok" : "bad") },
        h("b", null, done.ok ? "Chính xác. " : "Chưa đúng. "),
        h("span", { html: mdInline(q.explain) })) : null,
      h("div", { class: "q-actions" },
        h("span", { class: "hint-keys" }, done ? null
          : ["Chọn bằng phím ", keys("A"), "–", keys(last), " hoặc ", keys("1"), "–", keys(String(q.options.length))]),
        action));
  }

  function drawSummary() {
    const total = questions.length;
    const right = questions.filter((q) => answers[q.id] && answers[q.id].ok).length;
    const wrong = questions.filter((q) => answers[q.id] && !answers[q.id].ok);
    const pct = Math.round((right / total) * 100);
    const verdict = pct >= 85 ? "Rất tốt, bạn nắm chắc phần này." : pct >= 65 ? "Khá ổn. Xem lại các câu sai bên dưới rồi làm lại." : "Phần này còn yếu. Đọc lại lý thuyết rồi làm lại các câu sai.";
    const summary = { total, right, wrong: wrong.map((q) => q.id) };
    if (onFinish && !reported) { reported = true; onFinish(summary); }
    return h("div", { class: "card q-summary" },
      h("div", { class: "score-row" },
        h("div", { class: "score-big " + (pct >= 65 ? "ok" : "bad") }, right + "/" + total),
        h("div", null, h("b", null, pct + "% đúng"), h("p", { class: "muted" }, verdict))),
      wrong.length ? h("div", { class: "wrong-list" },
        h("p", { class: "muted" }, wrong.some((q) => !q.generated)
          ? "Các câu sai đã được đưa vào mục Ôn câu sai và sẽ quay lại vào ngày mai (trừ câu có số liệu ngẫu nhiên):"
          : "Các câu bạn làm sai:"),
        wrong.map((q) => h("button", { class: "wrong-item", type: "button", onclick: () => { finished = false; idx = questions.indexOf(q); draw(); } },
          h("span", { class: "q-dot bad" }, String(questions.indexOf(q) + 1)),
          h("span", { html: mdInline(q.q) })))) : null,
      h("div", { class: "q-actions" },
        wrong.length ? h("button", { class: "btn", type: "button", onclick: () => redo(wrong) }, "Làm lại câu sai") : null,
        h("button", { class: "btn", type: "button", onclick: () => redo(null) }, "Làm lại tất cả"),
        extraActions ? extraActions(summary) : null));
  }

  function check(e) {
    const q = questions[idx];
    if (picked === null || answers[q.id]) return;
    const ok = picked === q.answer;
    answers[q.id] = { sel: picked, ok };
    recordAnswer(q, ok, picked);
    picked = null;
    draw();
    if (fromPointer(e)) answerFeedback(root);
    if (onAnswer) onAnswer(ok);
  }

  function next() {
    picked = null;
    const after = questions.findIndex((q, i) => i > idx && !answers[q.id]);
    if (after !== -1) idx = after;
    else {
      const open = firstOpen();
      if (open < questions.length) idx = open;
      else finished = true;
    }
    draw();
  }

  function redo(subset) {
    // Làm lại: xoá câu trả lời trong phiên (lịch sử thống kê vẫn giữ lần trả lời đầu tiên).
    seed = newSeed();
    const ids = new Set((subset || questions).map((q) => q.id));
    for (const id of ids) delete answers[id];
    finished = false;
    reported = false;
    picked = null;
    idx = firstOpen();
    draw();
  }

  function draw() {
    clear(root);
    root.appendChild(strip());
    root.appendChild(finished ? drawSummary() : drawQuestion());
  }

  function onKey(e) {
    if (!root.isConnected) { document.removeEventListener("keydown", onKey); return; }
    if (finished || e.ctrlKey || e.metaKey || e.altKey) return;
    const tag = (e.target.tagName || "").toLowerCase();
    if (tag === "textarea" || tag === "input" || tag === "select") return;
    // Tiêu điểm đang ở một nút hay liên kết ngoài khung trắc nghiệm (tab của buổi học, thanh bên…): phím thuộc về nơi đó.
    if (e.target instanceof Element && !root.contains(e.target) && e.target.closest("a[href], button, summary, [role='radio'], [role='separator']")) return;
    const q = questions[idx];
    if (!q) return;
    const done = answers[q.id];
    if (e.key === "Enter") {
      e.preventDefault();
      if (!done) check();
      else if (questions.every((x) => answers[x.id])) { finished = true; draw(); }
      else next();
      return;
    }
    if (done) return;
    let pos = -1;
    if (/^[1-5]$/.test(e.key)) pos = Number(e.key) - 1;
    else if (/^[a-eA-E]$/.test(e.key)) pos = e.key.toLowerCase().charCodeAt(0) - 97;
    if (pos >= 0 && pos < q.options.length) {
      picked = optionOrder(q, seed)[pos];
      draw();
    }
  }
  document.addEventListener("keydown", onKey);

  loadResume();
  idx = firstOpen();
  if (idx >= questions.length) { idx = 0; finished = true; }
  draw();
  return root;
}
