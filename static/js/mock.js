// Thi thử: đề lập trình (Tiến độ 1, 2) và đề trắc nghiệm cuối kỳ. Có đồng hồ đếm ngược,
// không gợi ý, không lời giải cho tới khi nộp bài. Bài đang làm được lưu để tải lại trang không mất.

import { h, clear, mdEl, mdInline, codeBlock, icon, fmtClock, fmtDate, newSeed, confirmBox, toast } from "./util.js";
import * as store from "./store.js";
import { exercisePanel, renderGrade } from "./exercise.js";
import { optionOrder, renderOption, questionBody } from "./quiz.js";
import { pageHead, bar, mockScore } from "./views.js";
import { countUp } from "./motion.js";

const { S } = store;
const LETTERS = ["A", "B", "C", "D", "E"];
const FINAL_PASS = 32;

let timer = null;

export function stopTimer() {
  if (timer) clearInterval(timer);
  timer = null;
}

function startTimer(startedAt, minutes, clockEl, onTimeUp) {
  stopTimer();
  const tick = () => {
    const left = minutes * 60 - (Date.now() - startedAt) / 1000;
    clockEl.textContent = fmtClock(left);
    clockEl.classList.toggle("hot", left < 300);
    if (left <= 0) { stopTimer(); onTimeUp(); }
  };
  tick();
  timer = setInterval(tick, 1000);
}

function runsTable(id) {
  const runs = store.mockRuns(id);
  if (!runs.length) return null;
  return h("div", { class: "runs" }, h("span", { class: "muted small" }, "Các lần trước: "),
    runs.slice(-4).map((r) => h("span", { class: "chip soft" }, fmtDate(r.at.slice(0, 10)) + ": " + mockScore(r))));
}

// ---- Danh sách đề ---------------------------------------------------------

export function mockList() {
  const root = h("div", { class: "page" });
  root.appendChild(pageHead("Thi thử", "Làm trong điều kiện giống phòng thi: bấm giờ, không gợi ý, không AI, không tra mạng."));
  const final = S.content.final;
  const total = Object.values(final.counts).reduce((a, b) => a + b, 0);
  const cards = Object.entries(S.content.mocks).map(([id, mock]) => ({
    id, title: mock.title, kind: "Lập trình", meta: mock.exercises.length + " bài, " + mock.minutes + " phút", intro: mock.intro,
  }));
  cards.push({
    id: "final", title: "Thi thử Cuối kỳ", kind: "Trắc nghiệm", meta: total + " câu, " + final.minutes + " phút",
    intro: "Trắc nghiệm toàn khóa, phân bố theo chủ đề như đề giấy. Không được chạy code: hãy truy vết trên giấy nháp.",
  });
  if (!Object.keys(S.content.mocks).length) {
    root.appendChild(h("div", { class: "note warn" }, "Chưa có đề thi thử lập trình (thiếu content/mocks.py)."));
  }
  root.appendChild(h("div", { class: "mock-grid" }, cards.map((c) => {
    const doing = !!S.progress.mockState[c.id];
    return h("section", { class: "card mock-card" },
      h("div", { class: "chips" }, h("span", { class: "chip " + (c.kind === "Trắc nghiệm" ? "warn" : "") }, c.kind), h("span", { class: "chip soft" }, c.meta)),
      h("h2", null, c.title),
      h("div", { class: "mock-intro muted grow", html: mdInline(c.intro || "") }),
      runsTable(c.id),
      h("a", { class: "btn primary", href: "#/mock/" + c.id }, doing ? "Tiếp tục bài đang làm" : "Vào phòng thi", icon("arrow", 16)));
  })));
  return root;
}

export function mockView(id) {
  stopTimer();
  if (id === "final") return finalExam();
  if (S.content.mocks[id]) return codingExam(id);
  const root = h("div", { class: "page" });
  root.appendChild(h("div", { class: "empty" },
    h("b", null, "Không tìm thấy đề thi này"),
    h("p", null, "Đường dẫn có thể đã cũ. Các đề hiện có nằm trong mục Thi thử."),
    h("a", { class: "btn", href: "#/mock" }, "Về danh sách đề")));
  return root;
}

// ---- Đề lập trình ---------------------------------------------------------

function codingExam(id) {
  const mock = S.content.mocks[id];
  const root = h("div", { class: "page wide" });

  function intro() {
    clear(root);
    root.appendChild(h("div", { class: "crumbs" }, h("a", { href: "#/mock" }, icon("back", 15), "Danh sách đề")));
    root.appendChild(pageHead(mock.title, mock.exercises.length + " bài, " + mock.minutes + " phút"));
    root.appendChild(h("section", { class: "card" },
      mdEl(mock.intro || ""),
      h("ul", { class: "rules-list" },
        h("li", null, "Đồng hồ chạy liên tục kể cả khi bạn đóng trang; hết giờ bài sẽ tự nộp."),
        h("li", null, "Được chạy thử chương trình bao nhiêu lần tuỳ ý, nhưng không có gợi ý và không biết kết quả chấm cho tới khi nộp."),
        h("li", null, "Mỗi bài chỉ được tính khi qua hết các ca thử. Đọc kỹ đề, tự nghĩ ca biên trước khi nộp.")),
      runsTable(id),
      h("div", { class: "row" },
        h("button", { class: "btn primary big", type: "button", onclick: () => {
          S.progress.mockState[id] = { startedAt: Date.now(), codes: {} };
          store.save();
          running();
        } }, "Bắt đầu tính giờ", icon("arrow", 18)))));
  }

  function running() {
    clear(root);
    const state = S.progress.mockState[id];
    let k = 0;
    const clock = h("b", { class: "clock" });
    const tabs = h("div", { class: "pills" });
    const panel = h("div");

    const draw = () => {
      clear(tabs);
      mock.exercises.forEach((ex, i) => {
        const touched = state.codes[ex.id] && state.codes[ex.id] !== ex.starter;
        tabs.appendChild(h("button", { class: "pill" + (i === k ? " on" : "") + (touched ? " part" : ""), type: "button", onclick: () => { k = i; draw(); } },
          "Bài " + (i + 1), h("span", { class: "muted small" }, "mức " + ex.level)));
      });
      const ex = mock.exercises[k];
      clear(panel).appendChild(exercisePanel(ex, {
        exam: true,
        getCode: () => state.codes[ex.id],
        setCode: (code) => { state.codes[ex.id] = code; store.save(); },
      }));
    };

    const submitBtn = h("button", { class: "btn primary", type: "button", onclick: async () => {
      const ok = await confirmBox({ title: "Nộp bài?", body: "Sau khi nộp bạn sẽ thấy kết quả chấm và lời giải, không sửa bài được nữa.", okText: "Nộp bài" });
      if (ok) submit(false);
    } }, "Nộp bài");

    root.appendChild(h("div", { class: "exam-bar" },
      h("div", null, h("b", null, mock.title), h("div", { class: "muted small" }, "Không gợi ý, không tra cứu")),
      h("span", { class: "spacer" }),
      h("div", { class: "clock-box" }, icon("clock", 16), clock),
      h("button", { class: "ghost-btn", type: "button", onclick: async () => {
        const ok = await confirmBox({ title: "Huỷ lần thi này?", body: "Bài đang làm sẽ bị xoá và không được ghi vào lịch sử.", okText: "Huỷ lần thi", danger: true });
        if (!ok) return;
        stopTimer();
        delete S.progress.mockState[id];
        store.save();
        intro();
      } }, "Huỷ"),
      submitBtn));
    root.appendChild(tabs);
    root.appendChild(panel);
    draw();
    startTimer(state.startedAt, mock.minutes, clock, () => { toast("Hết giờ. Bài được nộp tự động."); submit(true); });

    async function submit(timeUp) {
      stopTimer();
      submitBtn.disabled = true;
      const graded = [];
      const status = h("div", { class: "card" }, h("b", null, "Đang chấm bài…"));
      clear(panel).appendChild(status);
      for (let i = 0; i < mock.exercises.length; i++) {
        const ex = mock.exercises[i];
        const code = state.codes[ex.id] || ex.starter;
        status.textContent = "Đang chấm bài " + (i + 1) + "/" + mock.exercises.length + "…";
        let res;
        try {
          res = await store.gradeCode(ex.id, code);
        } catch (err) {
          res = { fatal: err.message, results: [], passed: 0, total: (ex.tests || []).length, ok: false };
        }
        graded.push({ ex, code, res });
        store.patchExercise(ex.id, Object.assign({ code }, res.ok ? { passed: true } : {}));
      }
      const elapsed = Math.min(mock.minutes, Math.max(1, Math.round((Date.now() - state.startedAt) / 60000)));
      store.addMockRun({
        id, at: new Date().toISOString(), minutes: elapsed, timeUp,
        passed: graded.filter((g) => g.res.ok).length, total: graded.length,
        detail: graded.map((g) => ({ id: g.ex.id, passed: g.res.passed, total: g.res.total, ok: g.res.ok })),
      });
      results(graded, elapsed);
    }
  }

  function results(graded, elapsed) {
    clear(root);
    const passed = graded.filter((g) => g.res.ok).length;
    root.appendChild(h("div", { class: "crumbs" }, h("a", { href: "#/mock" }, icon("back", 15), "Danh sách đề")));
    root.appendChild(pageHead("Kết quả: " + mock.title, "Làm trong " + elapsed + " phút"));
    // Điểm đếm từ 0 lên: khoảnh khắc hiếm, mỗi lần thi một lần.
    const big = h("div", { class: "score-big " + (passed >= 3 ? "ok" : "bad") }, passed + "/" + graded.length);
    requestAnimationFrame(() => countUp(big, 0, passed, { format: (v) => Math.round(v) + "/" + graded.length }));
    root.appendChild(h("section", { class: "card q-summary" },
      h("div", { class: "score-row" },
        big,
        h("div", null, h("b", null, passed >= 3 ? "Đạt mốc 3/4 bài." : "Chưa đạt mốc 3/4 bài."),
          h("p", { class: "muted" }, "Với mỗi bài trượt: đọc ca thử bị sai, tự sửa trong mục luyện tập, rồi mới so với lời giải mẫu.")))));
    graded.forEach((g, i) => {
      const topic = S.topics[g.ex.topic];
      const day = S.content.days.find((d) => d.type === "lesson" && d.topics.includes(g.ex.topic));
      root.appendChild(h("section", { class: "card" },
        h("div", { class: "row" },
          h("h2", { class: "grow" }, "Bài " + (i + 1) + ". " + g.ex.title),
          h("span", { class: "chip " + (g.res.ok ? "ok" : "bad") }, g.res.ok ? "Đạt" : "Chưa đạt")),
        h("details", null, h("summary", null, "Đề bài"), mdEl(g.ex.statement)),
        h("details", { open: !g.res.ok }, h("summary", null, "Kết quả chấm"), renderGrade(g.res, g.ex)),
        h("details", null, h("summary", null, "Bài làm của bạn"), codeBlock(g.code)),
        h("details", null, h("summary", null, "Lời giải mẫu"), codeBlock(g.ex.solution)),
        !g.res.ok && topic && day ? h("p", { class: "muted small" }, "Chủ đề cần ôn: ", h("a", { href: "#/practice/" + topic.id }, topic.name), " (bắt đầu từ ", h("a", { href: "#/day/" + day.day }, "Ngày " + day.day), ").") : null));
    });
    root.appendChild(h("div", { class: "row" },
      h("button", { class: "btn", type: "button", onclick: intro }, "Làm lại đề này"),
      h("a", { class: "btn primary", href: "#/" }, "Về trang Hôm nay")));
    window.scrollTo(0, 0);
  }

  if (S.progress.mockState[id]) running(); else intro();
  return root;
}

// ---- Đề trắc nghiệm cuối kỳ -----------------------------------------------

function finalExam() {
  const cfg = S.content.final;
  const total = Object.values(cfg.counts).reduce((a, b) => a + b, 0);
  const root = h("div", { class: "page" });

  function intro() {
    clear(root);
    root.appendChild(h("div", { class: "crumbs" }, h("a", { href: "#/mock" }, icon("back", 15), "Danh sách đề")));
    root.appendChild(pageHead("Thi thử Cuối kỳ", total + " câu trắc nghiệm, " + cfg.minutes + " phút"));
    const have = Object.values(S.questions).length;
    root.appendChild(h("section", { class: "card" },
      h("p", null, "Đề được rút ngẫu nhiên theo tỉ lệ từng chủ đề, ưu tiên các câu bạn chưa từng gặp và các câu bạn từng sai."),
      h("ul", { class: "rules-list" },
        h("li", null, "Làm như thi giấy: không chạy code, không mở slide. Dùng giấy nháp để truy vết biến."),
        h("li", null, "Có thể đánh dấu câu để xem lại và đổi đáp án cho tới khi nộp."),
        h("li", null, "Câu sai và câu bỏ trống sẽ được đưa vào mục Ôn câu sai. Mốc cần đạt: " + FINAL_PASS + "/" + total + ".")),
      have < total ? h("div", { class: "note warn" }, "Ngân hàng câu hỏi hiện chỉ có " + have + " câu nên đề có thể ngắn hơn " + total + " câu.") : null,
      runsTable("final"),
      h("div", { class: "row" },
        h("button", { class: "btn primary big", type: "button", onclick: () => {
          S.progress.mockState.final = { startedAt: Date.now(), qids: store.pickFinalExam(), answers: {}, flags: {}, seed: newSeed() };
          store.save();
          running();
        } }, "Bắt đầu tính giờ", icon("arrow", 18)))));
  }

  function running() {
    clear(root);
    const state = S.progress.mockState.final;
    const qs = state.qids.map((qid) => S.questions[qid]).filter(Boolean);
    let idx = 0;
    const clock = h("b", { class: "clock" });
    const count = h("span", { class: "muted small" });
    const nav = h("div", { class: "q-strip exam" });
    const card = h("div");

    const draw = () => {
      const answered = qs.filter((q) => state.answers[q.id] !== undefined).length;
      count.textContent = "Đã trả lời " + answered + "/" + qs.length;
      clear(nav);
      qs.forEach((q, i) => {
        const cls = "q-dot" + (state.answers[q.id] !== undefined ? " done" : "") + (state.flags[q.id] ? " flag" : "") + (i === idx ? " cur" : "");
        nav.appendChild(h("button", { class: cls, type: "button", onclick: () => { idx = i; draw(); } }, String(i + 1)));
      });
      const q = qs[idx];
      const order = optionOrder(q, state.seed);
      clear(card).appendChild(h("div", { class: "card q-card" },
        h("div", { class: "q-head" }, h("span", { class: "q-num" }, "Câu " + (idx + 1) + "/" + qs.length),
          state.flags[q.id] ? h("span", { class: "chip warn" }, "Đã đánh dấu") : null),
        questionBody(q),
        h("div", { class: "opts" }, order.map((orig, pos) => h("button", {
          class: "opt" + (state.answers[q.id] === orig ? " picked" : ""), type: "button",
          onclick: () => { state.answers[q.id] = orig; store.save(); draw(); },
        }, h("span", { class: "opt-key" }, LETTERS[pos]), renderOption(q, q.options[orig])))),
        h("div", { class: "q-actions" },
          h("button", { class: "btn", type: "button", disabled: idx === 0, onclick: () => { idx--; draw(); } }, "Câu trước"),
          h("button", { class: "btn", type: "button", onclick: () => { state.flags[q.id] = !state.flags[q.id]; store.save(); draw(); } },
            icon("flag", 15), state.flags[q.id] ? "Bỏ đánh dấu" : "Đánh dấu xem lại"),
          h("span", { class: "spacer" }),
          h("button", { class: "btn primary", type: "button", disabled: idx === qs.length - 1, onclick: () => { idx++; draw(); } }, "Câu sau", icon("arrow", 16)))));
    };

    root.appendChild(h("div", { class: "exam-bar" },
      h("div", null, h("b", null, "Thi thử Cuối kỳ"), h("div", null, count)),
      h("span", { class: "spacer" }),
      h("div", { class: "clock-box" }, icon("clock", 16), clock),
      h("button", { class: "ghost-btn", type: "button", onclick: async () => {
        const ok = await confirmBox({ title: "Huỷ lần thi này?", body: "Các câu đã chọn sẽ bị xoá và không được ghi vào lịch sử.", okText: "Huỷ lần thi", danger: true });
        if (!ok) return;
        stopTimer();
        delete S.progress.mockState.final;
        store.save();
        intro();
      } }, "Huỷ"),
      h("button", { class: "btn primary", type: "button", onclick: async () => {
        const blank = qs.filter((q) => state.answers[q.id] === undefined).length;
        const ok = await confirmBox({ title: "Nộp bài?", body: blank ? "Bạn còn **" + blank + " câu chưa trả lời**. Câu bỏ trống được tính là sai." : "Bạn đã trả lời hết các câu.", okText: "Nộp bài" });
        if (ok) submit(false);
      } }, "Nộp bài")));
    root.appendChild(nav);
    root.appendChild(card);
    draw();
    startTimer(state.startedAt, cfg.minutes, clock, () => { toast("Hết giờ. Bài được nộp tự động."); submit(true); });

    function submit(timeUp) {
      stopTimer();
      const byTopic = {};
      const detail = [];
      let score = 0;
      for (const q of qs) {
        const sel = state.answers[q.id];
        const ok = sel === q.answer;
        if (ok) score++;
        const t = byTopic[q.topic] || (byTopic[q.topic] = [0, 0]);
        t[1]++;
        if (ok) t[0]++;
        detail.push({ id: q.id, sel: sel === undefined ? null : sel });
        store.recordAnswer(q, ok, sel === undefined ? null : sel);
      }
      const elapsed = Math.min(cfg.minutes, Math.max(1, Math.round((Date.now() - state.startedAt) / 60000)));
      const run = { id: "final", at: new Date().toISOString(), minutes: elapsed, timeUp, score, total: qs.length, byTopic, detail, seed: state.seed };
      store.addMockRun(run);
      results(run);
    }
  }

  function results(run) {
    clear(root);
    const qs = run.detail.map((d) => ({ q: S.questions[d.id], sel: d.sel })).filter((x) => x.q);
    const pass = run.score >= Math.round((FINAL_PASS / total) * run.total);
    root.appendChild(h("div", { class: "crumbs" }, h("a", { href: "#/mock" }, icon("back", 15), "Danh sách đề")));
    root.appendChild(pageHead("Kết quả Thi thử Cuối kỳ", "Làm trong " + run.minutes + " phút" + (run.timeUp ? " (hết giờ)" : "")));
    const big = h("div", { class: "score-big " + (pass ? "ok" : "bad") }, run.score + "/" + run.total);
    requestAnimationFrame(() => countUp(big, 0, run.score, { format: (v) => Math.round(v) + "/" + run.total }));
    root.appendChild(h("section", { class: "card q-summary" },
      h("div", { class: "score-row" },
        big,
        h("div", null, h("b", null, pass ? "Đạt mốc " + FINAL_PASS + "/" + total + "." : "Chưa đạt mốc " + FINAL_PASS + "/" + total + "."),
          h("p", { class: "muted" }, "Xem bảng theo chủ đề: chủ đề nào dưới 70% thì vào mục Luyện theo chủ đề.")))));

    root.appendChild(h("section", { class: "card" }, h("h2", null, "Theo chủ đề"),
      h("div", { class: "topic-bars" }, S.content.topics.filter((t) => run.byTopic[t.id]).map((t) => {
        const [ok, n] = run.byTopic[t.id];
        const pct = Math.round((ok / n) * 100);
        return h("a", { class: "topic-bar", href: "#/practice/" + t.id },
          h("span", { class: "grow" }, t.name), h("b", { class: pct >= 70 ? "ok-text" : "bad-text" }, ok + "/" + n), bar(ok, n, pct >= 70 ? "ok" : "bad"));
      }))));

    let onlyWrong = true;
    const list = h("div");
    const toggle = h("button", { class: "btn", type: "button", onclick: () => { onlyWrong = !onlyWrong; drawList(); } });
    const drawList = () => {
      toggle.textContent = onlyWrong ? "Hiện cả câu đúng" : "Chỉ hiện câu sai";
      clear(list);
      qs.forEach(({ q, sel }, i) => {
        const ok = sel === q.answer;
        if (onlyWrong && ok) return;
        const order = optionOrder(q, run.seed || "");
        list.appendChild(h("div", { class: "card q-card review" },
          h("div", { class: "q-head" }, h("span", { class: "q-num" }, "Câu " + (i + 1)),
            h("span", { class: "chip " + (ok ? "ok" : "bad") }, ok ? "Đúng" : sel === null ? "Bỏ trống" : "Sai"),
            S.topics[q.topic] ? h("span", { class: "chip soft" }, S.topics[q.topic].name) : null),
          questionBody(q),
          h("div", { class: "opts" }, order.map((orig, pos) => h("div", { class: "opt static" + (orig === q.answer ? " correct" : orig === sel ? " wrong" : " dim") },
            h("span", { class: "opt-key" }, LETTERS[pos]), renderOption(q, q.options[orig])))),
          h("div", { class: "explain " + (ok ? "ok" : "bad") }, h("span", { html: mdInline(q.explain) }))));
      });
      if (!list.firstChild) list.appendChild(h("div", { class: "card empty" }, "Không có câu sai nào."));
    };
    root.appendChild(h("div", { class: "row" }, h("h2", { class: "grow" }, "Xem lại bài làm"), toggle));
    root.appendChild(list);
    drawList();
    root.appendChild(h("div", { class: "row" },
      h("button", { class: "btn", type: "button", onclick: intro }, "Làm đề khác"),
      h("a", { class: "btn primary", href: "#/review" }, "Tới mục Ôn câu sai")));
    window.scrollTo(0, 0);
  }

  if (S.progress.mockState.final) running(); else intro();
  return root;
}
