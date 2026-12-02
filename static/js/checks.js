// Kiểm tra nhanh dưới mỗi mục lý thuyết: 2–3 câu ngắn, bấm một phương án là chấm ngay.
// Bộ câu được chọn lại mỗi lần mở trang (ưu tiên câu vừa sai, câu chưa gặp), và mục nào có mẫu
// sinh thì một câu là câu số liệu ngẫu nhiên, nên luyện lại nhiều lần cũng không thuộc đáp án.

import { h, clear, mdInline, icon, newSeed } from "./util.js";
import { recordAnswer, pickChecks, fetchGenerated } from "./store.js";
import { questionBody, renderOption, optionOrder, answerFeedback } from "./quiz.js";
import { fromPointer } from "./motion.js";

const LETTERS = ["A", "B", "C", "D", "E"];

// Mục dài (nhiều ý) được hỏi 3 câu, mục ngắn 2 câu.
export function checkCount(sec) {
  const want = (sec.md || "").length >= 700 ? 3 : 2;
  return Math.min(want, (sec.ask || []).length + ((sec.gen || []).length ? 1 : 0));
}

/**
 * @param sec       mục lý thuyết (có ask: câu cố định, gen: ["chủ_đề.tên_mẫu", ...])
 * @param onAnswer  (ok) => void, gọi sau mỗi câu trả lời
 */
export function quickCheck(sec, onAnswer) {
  const pool = sec.ask || [];
  const gens = sec.gen || [];
  const count = checkCount(sec);
  const root = h("div", { class: "qc" });
  if (!count) return root;

  const list = h("div", { class: "qc-list" });
  const tally = h("span", { class: "qc-tally" });
  let shown = [];
  let results = new Map();   // id -> đúng/sai trong lượt đang hiện
  let token = 0;
  let seed = newSeed();

  function updateTally() {
    const done = [...results.values()];
    tally.textContent = done.length ? "Đúng " + done.filter(Boolean).length + "/" + done.length : count + " câu";
    tally.className = "qc-tally" + (done.length === shown.length && done.length ? (done.every(Boolean) ? " ok" : " bad") : "");
  }

  function item(q, num) {
    const el = h("div", { class: "qc-item" });
    const order = optionOrder(q, seed);
    let done = null;

    function render() {
      clear(el);
      const [text, ...rest] = questionBody(q);
      el.appendChild(h("div", { class: "qc-head" },
        h("span", { class: "qc-num" }, String(num)), text,
        q.generated ? h("span", { class: "chip soft", title: "Số liệu của câu này được sinh ngẫu nhiên, mỗi lần một khác" }, "Số liệu ngẫu nhiên") : null));
      el.appendChild(h("div", { class: "qc-body" }, rest));
      el.appendChild(h("div", { class: "opts qc-opts", role: "group" }, order.map((orig, pos) => {
        let cls = "opt";
        if (done) cls += orig === q.answer ? " correct" : orig === done.sel ? " wrong" : " dim";
        return h("button", { class: cls, type: "button", disabled: !!done, onclick: (e) => answer(orig, e) },
          h("span", { class: "opt-key" }, LETTERS[pos]), renderOption(q, q.options[orig]),
          done && orig === q.answer ? h("span", { class: "opt-mark" }, icon("check", 16)) : null,
          done && orig === done.sel && orig !== q.answer ? h("span", { class: "opt-mark" }, icon("x", 16)) : null);
      })));
      if (done) {
        el.appendChild(h("div", { class: "explain " + (done.ok ? "ok" : "bad") },
          h("b", null, done.ok ? "Chính xác. " : "Chưa đúng. "), h("span", { html: mdInline(q.explain) })));
      }
    }

    function answer(sel, e) {
      if (done) return;
      done = { sel, ok: sel === q.answer };
      results.set(q.id, done.ok);
      recordAnswer(q, done.ok, sel);
      render();
      if (fromPointer(e)) answerFeedback(el);
      updateTally();
      if (onAnswer) onAnswer(done.ok);
    }

    render();
    return el;
  }

  async function draw() {
    const my = ++token;
    const avoid = new Set(shown.map((q) => q.id));
    const nGen = gens.length ? 1 : 0;
    seed = newSeed();
    results = new Map();
    shown = pickChecks(pool, count - nGen, avoid);
    clear(list);
    shown.forEach((q, i) => list.appendChild(item(q, i + 1)));
    updateTally();
    if (!nGen) return;

    const holder = h("div", { class: "qc-item qc-wait" }, h("span", { class: "muted small" }, "Đang tạo câu có số liệu ngẫu nhiên…"));
    list.appendChild(holder);
    const [topic, name] = gens[Math.floor(Math.random() * gens.length)].split(".");
    const got = await fetchGenerated(topic, 1, [name]);
    if (my !== token) return;
    // Máy chủ không sinh được câu thì lấy thêm một câu cố định chưa hiện.
    const q = got[0] || pickChecks(pool.filter((x) => !shown.includes(x)), 1, avoid)[0];
    if (!q) { holder.remove(); return; }
    shown.push(q);
    holder.replaceWith(item(q, shown.length));
    updateTally();
  }

  root.appendChild(h("div", { class: "qc-top" },
    h("b", null, "Kiểm tra nhanh"), tally,
    h("span", { class: "spacer" }),
    pool.length + (gens.length ? 1 : 0) > count
      ? h("button", { class: "ghost-btn", type: "button", title: "Chọn bộ câu khác cho mục này", onclick: draw }, icon("repeat", 15), "Đổi câu khác")
      : null));
  root.appendChild(list);
  draw();
  return root;
}
