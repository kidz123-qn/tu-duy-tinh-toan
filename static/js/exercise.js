// Khung làm bài lập trình: đề bài, trình soạn code, chạy thử, chấm bằng ca kiểm thử.

import { h, clear, mdEl, mdInline, codeBlock, icon, confirmBox, toast, keys } from "./util.js";
import { S, runCode, gradeCode, exState, patchExercise } from "./store.js";
import { createEditor } from "./editor.js";
import { splitter } from "./split.js";
import { fromPointer, enter, play, stagger, ms, scrollToEl } from "./motion.js";

const LEVELS = { 1: "Mức 1: dễ", 2: "Mức 2: vừa", 3: "Mức 3: thử thách" };

function pre(text, cls) {
  return h("pre", { class: "out " + (cls || ""), translate: "no", text });
}

// Nhãn của ca thử trên một dòng: "Input:" + dữ liệu, hoặc các lệnh nối bằng dấu chấm phẩy.
function oneLine(label) {
  return String(label).split("\n").map((s) => s.trim()).filter(Boolean)
    .reduce((acc, line) => (acc ? acc + (acc.endsWith(":") ? " " : "; ") + line : line), "");
}

// Hai khối đặt cạnh nhau để so bằng mắt: bên trái là kết quả đúng, bên phải là kết quả của bài làm.
// Chỉ tô đỏ bên phải khi hai bên thật sự khác nhau (ca thử có thể trượt vì lý do khác, ví dụ lỗi khi chạy).
function compare(wantLabel, want, gotLabel, got, ok) {
  const differs = !ok && String(want).trimEnd() !== String(got).trimEnd();
  return h("div", { class: "io-grid two" },
    h("div", null, h("div", { class: "out-label" }, wantLabel), pre(want)),
    h("div", null, h("div", { class: "out-label" + (differs ? " bad" : "") }, gotLabel), pre(got, differs ? "err" : "")));
}

// Output nhiều dòng: chỉ ra dòng đầu tiên khác nhau, không tính khoảng trắng cuối dòng.
function diffNote(want, got) {
  const a = String(want).trimEnd().split("\n");
  const b = String(got).trimEnd().split("\n");
  const n = Math.max(a.length, b.length);
  if (n < 2) return null;
  for (let i = 0; i < n; i++) {
    if ((a[i] || "").trimEnd() === (b[i] || "").trimEnd()) continue;
    const text = i >= b.length ? "Output của bạn thiếu từ dòng " + (i + 1) + "."
      : i >= a.length ? "Output của bạn thừa từ dòng " + (i + 1) + "."
        : "Hai output khác nhau từ dòng " + (i + 1) + ".";
    return h("div", { class: "muted small diff-note" }, text);
  }
  return null;
}

export function renderRun(res) {
  const box = h("div", { class: "run-result" });
  if (res.stdout) box.appendChild(h("div", null, h("div", { class: "out-label" }, "Output"), pre(res.stdout)));
  if (res.stderr) box.appendChild(h("div", null, h("div", { class: "out-label bad" }, "Lỗi"), pre(res.stderr, "err")));
  if (!res.stdout && !res.stderr) {
    box.appendChild(h("div", { class: "muted small" }, "Chương trình chạy xong và không in gì. Nếu bài yêu cầu viết hàm, hãy thêm một lệnh như print(ten_ham(...)) ở cuối để xem kết quả, hoặc bấm Chấm bài."));
  }
  box.appendChild(h("div", { class: "muted small" }, "Thời gian chạy: " + res.ms + " ms"));
  return box;
}

// Kết quả chấm hiện ra theo một nhịp (chỉ khi bấm nút bằng con trỏ; chấm bằng Ctrl+Shift+Enter thì hiện ngay):
// dòng tổng kết đi trước và vạch tỉ lệ dài ra, các ca thử theo sau với khoảng cách ngắn dần, tất cả xong trong khoảng 0,3 giây.
// Ca thử bấm được ngay từ lúc xuất hiện, không phải chờ hiệu ứng.
function revealGrade(box) {
  const head = box.querySelector(".grade-head");
  if (!head) return;
  enter(head, { rise: 6 });
  const fill = head.querySelector(".bar i");
  if (fill) play(fill, [{ transform: "scaleX(0)" }, { transform: fill.style.transform || "scaleX(0)" }], { duration: ms("--dur-slow") });
  stagger(box.querySelectorAll(".grade-result > .test"), [{ opacity: 0, transform: "translateY(4px)" }, { opacity: 1, transform: "none" }],
    { delay: 60, step: 50, cap: 240, lead: 8, duration: ms("--dur-fast") });
}

export function renderGrade(res, ex) {
  const box = h("div", { class: "grade-result" });
  const pct = res.total ? Math.round((res.passed / res.total) * 100) : 0;
  box.appendChild(h("div", { class: "grade-head " + (res.ok ? "ok" : "bad") },
    h("b", null, res.ok ? "Đạt tất cả " + res.total + " ca thử" : "Đạt " + res.passed + "/" + res.total + " ca thử"),
    h("div", { class: "bar" }, h("i", { style: { transform: "scaleX(" + pct / 100 + ")" } }))));
  if (res.fatal) {
    box.appendChild(h("div", null, h("div", { class: "out-label bad" }, "Bài làm chưa chạy được"), pre(res.fatal, "err")));
    return box;
  }
  res.results.forEach((r, i) => {
    const row = h("details", { class: "test " + (r.ok ? "ok" : "bad"), open: !r.ok && i === res.results.findIndex((x) => !x.ok) });
    row.appendChild(h("summary", null,
      h("span", { class: "test-mark" }, icon(r.ok ? "check" : "x", 15)),
      h("span", { class: "test-name" }, "Ca " + (i + 1)),
      h("code", { class: "test-label", text: oneLine(r.label) })));
    const body = h("div", { class: "test-body" });
    if (r.msg) body.appendChild(h("div", { class: "test-msg" }, r.msg));
    const spec = (ex.tests || [])[i] || {};
    for (const [name, text] of Object.entries(spec.files || {})) {
      body.appendChild(h("div", null, h("div", { class: "out-label" }, "Tệp có sẵn: " + name), pre(text || "(tệp rỗng)")));
    }
    let note = null;
    if (ex.mode === "stdin") {
      body.appendChild(h("div", null, h("div", { class: "out-label" }, "Input"), pre(r.stdin || "(không có)")));
      body.appendChild(compare("Output mong đợi", r.out_expect || "", "Output của bạn", r.out || "(không in gì)", r.ok));
      if (!r.ok && r.out) note = diffNote(r.out_expect || "", r.out);
    } else {
      if (r.label.includes("\n")) body.appendChild(pre(r.label));
      if (r.expect !== undefined) {
        body.appendChild(compare("Mong đợi", r.expect, "Nhận được", r.got === undefined ? "(không có)" : r.got, r.ok));
      }
      if (r.out_expect !== undefined) {
        body.appendChild(compare("Phải in ra", r.out_expect, "Bạn in ra", r.out || "(không in gì)", r.ok));
        if (!r.ok && r.out) note = diffNote(r.out_expect, r.out);
      }
      if (r.printed) body.appendChild(h("div", null, h("div", { class: "out-label" }, "Nội dung hàm đã in ra"), pre(r.printed)));
    }
    if (note) body.appendChild(note);
    if (r.err) body.appendChild(h("div", null, h("div", { class: "out-label bad" }, "Lỗi khi chạy"), pre(r.err, "err")));
    if (r.skipped) body.appendChild(h("div", { class: "muted small" }, "Chưa chạy vì bài làm có lỗi."));
    row.appendChild(body);
    box.appendChild(row);
  });
  return box;
}

// Trình tự học: nhắc lại lý thuyết -> ví dụ mẫu -> đề bài. Trong phòng thi thì chỉ có đề bài.
function guide(ex, exam, passed) {
  if (exam || (!ex.recap && !ex.example)) return null;
  const step = (num, title, body, open) => h("details", { class: "guide", open },
    h("summary", null, h("span", { class: "guide-num" }, num), title), mdEl(body));
  return h("div", { class: "guides" },
    ex.recap ? step("1", "Nhắc lại lý thuyết", ex.recap, !passed) : null,
    ex.example ? step("2", "Ví dụ mẫu", ex.example, !passed) : null,
    h("div", { class: "guide-head" }, h("span", { class: "guide-num" }, ex.recap && ex.example ? "3" : "2"), "Đề bài: áp dụng"));
}

// Ví dụ của đề dạng stdin (bộ Luyện rồng): các ca đầu tiên, hiện thành bảng Input/Output.
function stdinSamples(ex) {
  const tests = (ex.tests || []).slice(0, ex.samples || 0);
  if (!tests.length) return null;
  return h("div", { class: "samples" },
    h("div", { class: "out-label" }, "Ví dụ trong sách"),
    h("div", { class: "sample-grid" },
      h("div", { class: "out-label" }, "Input"), h("div", { class: "out-label" }, "Output"),
      tests.flatMap((t) => [pre(t.stdin || "(không có)"), pre(t.stdout || "(không in gì)")])));
}

function sampleTests(ex) {
  if (ex.mode === "stdin") return stdinSamples(ex);   // đề ngày học dạng stdin đã có ví dụ trong đề bài
  const tests = (ex.tests || []).slice(0, 2);
  if (!tests.length) return null;
  const rows = tests.map((t) => {
    const lines = [];
    if (t.setup) lines.push(t.setup);
    if (t.call) lines.push(t.call + (t.expect !== undefined && !t.after ? "   # → " + t.expect : ""));
    if (t.after) lines.push(t.after + "   # → " + t.expect);
    if (t.raises) lines[lines.length - 1] += "   # → ném " + t.raises;
    return lines.join("\n");
  });
  return h("div", { class: "samples" }, h("div", { class: "out-label" }, "Ca thử mẫu"), codeBlock(rows.join("\n")));
}

/**
 * @param ex    bài tập
 * @param opts  exam: true thì ẩn gợi ý, lời giải và nút chấm bài
 *              hideTitle: trang đã có tên bài ở tiêu đề thì không lặp lại trong khung đề
 *              getCode/setCode: nơi lưu bản nháp (mặc định lưu vào tiến độ của bài)
 *              onPassed: gọi khi qua hết ca thử lần đầu
 */
export function exercisePanel(ex, opts = {}) {
  const exam = !!opts.exam;
  const getCode = opts.getCode || (() => exState(ex.id).code);
  const setCode = opts.setCode || ((code) => patchExercise(ex.id, { code }));

  const state = exState(ex.id);
  let hintsShown = exam ? 0 : (state.hints || 0);
  let solutionShown = false;
  let busy = false;

  // aria-live: trình đọc màn hình đọc kết quả chạy thử và kết quả chấm khi chúng xuất hiện.
  const output = h("div", { class: "ex-output", "aria-live": "polite" }, h("div", { class: "muted small" },
    exam ? "Bấm Chạy thử để chạy chương trình của bạn. Bài sẽ được chấm khi bạn nộp."
      : "Bấm Chạy thử để xem chương trình in ra gì, hoặc Chấm bài để chạy các ca kiểm thử."));
  const editor = createEditor({
    value: getCode() || ex.starter, rows: Math.max(11, Math.min(20, (ex.starter || "").split("\n").length + 5)),
    onChange: (code) => setCode(code),
    onRun: (shift) => (shift && !exam ? grade() : run()),
  });
  const firstStdin = ex.mode === "stdin" && ex.tests && ex.tests[0] ? ex.tests[0].stdin || "" : "";
  const stdin = h("textarea", {
    class: "stdin", name: "stdin", autocomplete: "off", translate: "no", rows: ex.mode === "stdin" ? 3 : 2, spellcheck: "false", placeholder: "Mỗi dòng là một lần input()…",
  });
  stdin.value = firstStdin;

  const runBtn = h("button", { class: "btn", type: "button", title: "Ctrl+Enter", onclick: () => run() }, icon("play", 15), h("span", { class: "btn-label" }, "Chạy thử"));
  const gradeBtn = exam ? null : h("button", { class: "btn primary", type: "button", title: "Ctrl+Shift+Enter", onclick: (e) => grade(e) },
    icon("check", 15), h("span", { class: "btn-label" }, "Chấm bài"));
  const badge = h("span", { class: "chip ok", style: { display: state.passed && !exam ? "" : "none" } }, "Đã đạt");
  // Dòng tổng kết cạnh nút Chấm bài: kết quả lần chấm vừa rồi, hoặc lần tốt nhất trước đó nếu bài chưa đạt.
  const score = h("span", { class: "chip soft ex-score", role: "status" });
  function drawScore(res) {
    const st = exState(ex.id);
    const total = (ex.tests || []).length;
    let text = "";
    let kind = "soft";
    if (res && !res.fatal) {
      text = res.passed + "/" + res.total + " ca đạt";
      kind = res.ok ? "ok" : "bad";
    } else if (!exam && st.tries && !st.passed && total) {
      text = "Tốt nhất " + (st.best || 0) + "/" + total + " ca";
    }
    score.className = "chip ex-score " + kind;
    score.textContent = text;
    score.style.display = text ? "" : "none";
  }
  drawScore(null);

  // Trong lúc chờ máy chủ, nút vừa bấm tự nói nó đang làm gì ("Đang chấm…").
  function setBusy(flag, label, btn) {
    busy = flag;
    for (const [b, idle] of [[runBtn, "Chạy thử"], [gradeBtn, "Chấm bài"]]) {
      if (!b) continue;
      b.disabled = flag;
      b.setAttribute("aria-busy", String(flag && b === btn));
      b.querySelector(".btn-label").textContent = flag && b === btn ? label : idle;
    }
    if (flag) { clear(output); output.appendChild(h("div", { class: "muted small" }, label)); }
  }

  async function run() {
    if (busy) return;
    setBusy(true, "Đang chạy…", runBtn);
    try {
      const res = await runCode(editor.value, stdin.value);
      clear(output).appendChild(renderRun(res));
      scrollToEl(output);
    } catch (err) {
      clear(output).appendChild(pre(err.message, "err"));
    }
    setBusy(false);
  }

  async function grade(e) {
    if (busy) return;
    const animated = fromPointer(e);
    setBusy(true, "Đang chấm…", gradeBtn);
    try {
      const res = await gradeCode(ex.id, editor.value);
      clear(output).appendChild(renderGrade(res, ex));
      if (animated) revealGrade(output);
      drawScore(res);
      scrollToEl(output);
      const prev = exState(ex.id);
      const patch = { code: editor.value, tries: (prev.tries || 0) + 1, best: Math.max(prev.best || 0, res.passed) };
      if (res.ok) patch.passed = true;
      const first = res.ok && !prev.passed;
      patchExercise(ex.id, patch);
      if (res.ok) {
        badge.style.display = "";
        if (first) {
          toast("Đạt tất cả ca thử. Hãy so với lời giải mẫu để học thêm cách viết.", "ok");
          // Đạt lần đầu là việc hiếm (mỗi bài một lần), nên nhãn "Đã đạt" nở ra dù chấm bằng nút hay bằng phím tắt.
          play(badge, [{ opacity: 0, transform: "scale(.9)" }, { opacity: 1, transform: "scale(1)" }]);
        }
        if (opts.onPassed) opts.onPassed(first);
        drawHelp();
      }
    } catch (err) {
      clear(output).appendChild(pre(err.message, "err"));
    }
    setBusy(false);
  }

  async function reset() {
    const ok = await confirmBox({ title: "Đặt lại code?", body: "Bài làm hiện tại của bạn sẽ được thay bằng code khởi đầu.", okText: "Đặt lại", danger: true });
    if (!ok) return;
    editor.value = ex.starter;
    setCode(ex.starter);
  }

  const help = h("div", { class: "ex-help" });

  function drawHelp() {
    clear(help);
    if (exam) return;
    const hints = ex.hints || [];
    const passed = !!exState(ex.id).passed;
    // Bộ Luyện rồng gọi gợi ý là "Hướng tư duy" và lời giải là "Đáp án" (kèm phần phân tích).
    const think = !!ex.rong;
    if (hints.length) {
      const list = h("ol", { class: "hints" }, hints.slice(0, hintsShown).map((t) => h("li", { html: mdInline(t) })));
      help.appendChild(h("div", { class: "help-block" },
        h("div", { class: "help-head" }, icon("bulb", 16), h("b", null, think ? "Hướng tư duy" : "Gợi ý"),
          hintsShown < hints.length ? h("button", {
            class: "link-btn", type: "button", onclick: () => {
              hintsShown++;
              patchExercise(ex.id, { hints: Math.max(hintsShown, exState(ex.id).hints || 0) });
              drawHelp();
            },
          }, think ? (hintsShown ? "Xem bước tiếp (" + hintsShown + "/" + hints.length + ")" : "Xem bước đầu tiên")
            : hintsShown ? "Xem gợi ý tiếp (" + hintsShown + "/" + hints.length + ")" : "Xem gợi ý đầu tiên")
            : h("span", { class: "muted small" }, think ? "Đã hiện hết các bước" : "Đã hiện hết gợi ý")),
        hintsShown ? list : h("p", { class: "muted small" }, think
          ? "Tự nghĩ ít nhất 5 phút trước khi mở. Mỗi bước chỉ hé thêm một ý: từ hiểu đề, tới ý tưởng, tới cách cài đặt."
          : "Thử ít nhất 5 phút trước khi mở gợi ý. Trong phòng thi sẽ không có ai gợi ý cho bạn.")));
    }
    const solBtn = h("button", {
      class: "link-btn", type: "button", onclick: async () => {
        if (!solutionShown && !passed) {
          const ok = await confirmBox({
            title: "Xem lời giải khi chưa làm xong?",
            body: "Xem lời giải quá sớm sẽ làm mất cơ hội luyện tập. Nếu đã thử nghiêm túc, hãy đọc hiểu rồi **tự gõ lại** chứ đừng sao chép.",
            okText: "Vẫn xem",
          });
          if (!ok) return;
          patchExercise(ex.id, { peeked: true });
        }
        solutionShown = !solutionShown;
        drawHelp();
      },
    }, solutionShown ? (think ? "Ẩn đáp án" : "Ẩn lời giải") : (think ? "Xem đáp án" : "Xem lời giải mẫu"));
    help.appendChild(h("div", { class: "help-block" },
      h("div", { class: "help-head" }, icon("book", 16), h("b", null, think ? "Đáp án" : "Lời giải mẫu"), solBtn),
      solutionShown ? codeBlock(ex.solution) : null,
      solutionShown && ex.explain ? h("div", { class: "explain-block" }, h("div", { class: "out-label" }, "Phân tích đáp án"), mdEl(ex.explain)) : null));
  }
  drawHelp();

  const topic = S.topics[ex.topic];
  const box = h("div", { class: "exercise" });
  box.append(
    h("div", { class: "ex-left" },
      h("div", { class: "ex-title" },
        opts.hideTitle ? null : h("h2", null, ex.title),
        h("div", { class: "chips" },
          h("span", { class: "chip lvl" + ex.level }, LEVELS[ex.level]),
          h("span", { class: "chip soft" }, ex.mode === "stdin" ? "Đọc input, in output" : "Viết hàm theo đặc tả"),
          topic ? h("span", { class: "chip soft" }, topic.name) : null,
          badge)),
      guide(ex, exam, !!state.passed),
      mdEl(ex.statement),
      sampleTests(ex),
      help),
    splitter(box, { key: "code", initial: 42 }),
    h("div", { class: "ex-right" },
      // Bàn làm việc: trình soạn và thanh lệnh là một khối liền nhau.
      h("div", { class: "workbench" },
        editor.el,
        h("div", { class: "ex-bar" }, runBtn, gradeBtn, score,
          h("span", { class: "spacer" }),
          h("button", { class: "ghost-btn", type: "button", onclick: reset }, "Đặt lại code"))),
      h("div", { class: "ex-keys muted small" },
        keys("Ctrl", "Enter"), " chạy thử",
        exam ? null : [", ", keys("Ctrl", "Shift", "Enter"), " chấm bài"],
        ", ", keys("Tab"), " thụt lề"),
      h("label", { class: "stdin-label" }, h("span", null, "Dữ liệu nhập cho Chạy thử"), stdin),
      output));
  return box;
}
