// Trình soạn code tối giản: textarea trong suốt đặt trên một lớp <pre> đã tô màu cú pháp.
// Không phụ thuộc thư viện ngoài để trang chạy được khi không có Internet.

import { h, highlightPy } from "./util.js";

const INDENT = "    ";

function insertText(ta, text) {
  // execCommand giữ được lịch sử hoàn tác (Ctrl+Z); setRangeText là phương án dự phòng.
  ta.focus();
  let ok = false;
  try { ok = document.execCommand("insertText", false, text); } catch (e) { ok = false; }
  if (!ok) {
    const start = ta.selectionStart;
    ta.setRangeText(text, start, ta.selectionEnd, "end");
    ta.dispatchEvent(new Event("input", { bubbles: true }));
  }
}

function lineStart(value, pos) {
  // pos = 0: lastIndexOf(…, -1) vẫn xét ký tự đầu tiên, nên văn bản mở đầu bằng dòng trống sẽ cho sai cột.
  return pos <= 0 ? 0 : value.lastIndexOf("\n", pos - 1) + 1;
}

export function createEditor({ value = "", onChange, onRun, rows = 16, readOnly = false } = {}) {
  const gutter = h("div", { class: "ed-gutter", "aria-hidden": "true" });
  const code = h("code");
  const pre = h("pre", { class: "ed-hl", "aria-hidden": "true" }, code);
  const ta = h("textarea", {
    class: "ed-input", spellcheck: "false", wrap: "off", autocapitalize: "off", autocomplete: "off",
    autocorrect: "off", "aria-label": "Trình soạn code Python", readonly: readOnly,
  });
  const wrap = h("div", { class: "ed-wrap" }, pre, ta);
  const root = h("div", { class: "editor", translate: "no", style: { height: rows * 21 + 26 + "px" } }, gutter, wrap);
  // Hàng phím phụ cho màn hình cảm ứng (CSS chỉ hiện nó khi pointer: coarse). `box` dùng display: contents
  // nên trên máy tính bố cục giữ nguyên như khi chỉ có `.editor`.
  const bar = readOnly ? null : keyBar();
  const box = h("div", { class: "editor-box" }, root, bar);

  let lastLines = 0;

  function render() {
    const text = ta.value;
    code.innerHTML = highlightPy(text) + "\n";
    const lines = text.split("\n").length;
    if (lines !== lastLines) {
      let nums = "";
      for (let i = 1; i <= lines; i++) nums += i + "\n";
      gutter.textContent = nums;
      lastLines = lines;
    }
    syncScroll();
  }

  function syncScroll() {
    pre.scrollTop = ta.scrollTop;
    pre.scrollLeft = ta.scrollLeft;
    gutter.scrollTop = ta.scrollTop;
  }

  function indentSelection(outdent) {
    const value = ta.value;
    const start = lineStart(value, ta.selectionStart);
    const end = ta.selectionEnd;
    const block = value.slice(start, end);
    const lines = block.split("\n");
    const changed = lines.map((ln) => {
      if (!outdent) return INDENT + ln;
      const m = ln.match(/^ {1,4}|^\t/);
      return m ? ln.slice(m[0].length) : ln;
    });
    const firstDelta = changed[0].length - lines[0].length;
    const selStart = Math.max(start, ta.selectionStart + firstDelta);
    ta.setSelectionRange(start, end);
    insertText(ta, changed.join("\n"));
    ta.setSelectionRange(selStart, start + changed.join("\n").length);
  }

  function tab() {
    const value = ta.value;
    const pos = ta.selectionStart;
    if (ta.selectionEnd !== pos && value.slice(pos, ta.selectionEnd).includes("\n")) indentSelection(false);
    else insertText(ta, " ".repeat(4 - ((pos - lineStart(value, pos)) % 4)));
  }

  function keyBar() {
    // Bàn phím ảo của điện thoại không có Tab và phải chuyển trang mới gõ được các dấu này.
    const KEYS = [
      ["Tab", "Thụt lề", tab], ["⇤", "Bỏ thụt lề", () => indentSelection(true)],
      [":"], ["("], [")"], ["["], ["]"], ['"'], ["'"], ["="], ["_"], ["#"], ["+"], ["-"], ["*"], ["/"], ["%"], ["<"], [">"],
    ];
    return h("div", { class: "ed-keys", role: "toolbar", "aria-label": "Phím phụ" }, KEYS.map(([label, name, act]) => {
      const b = h("button", { class: "ed-key", type: "button", tabindex: "-1", "aria-label": name || label, translate: "no" }, label);
      // Không để nút lấy tiêu điểm: bàn phím ảo giữ nguyên và con trỏ trong trình soạn không bị mất.
      b.addEventListener("pointerdown", (e) => e.preventDefault());
      b.addEventListener("click", () => {
        if (document.activeElement !== ta) ta.focus();
        if (act) act();
        else insertText(ta, label);
      });
      return b;
    }));
  }

  ta.addEventListener("keydown", (e) => {
    if (readOnly) return;
    const value = ta.value;
    const pos = ta.selectionStart;
    const hasSel = ta.selectionEnd !== pos;

    if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
      e.preventDefault();
      if (onRun) onRun(e.shiftKey);
      return;
    }
    if (e.key === "Tab") {
      e.preventDefault();
      if (e.shiftKey) indentSelection(true);
      else tab();
      return;
    }
    if (e.key === "Enter" && !e.ctrlKey && !e.altKey) {
      e.preventDefault();
      const start = lineStart(value, pos);
      const before = value.slice(start, pos);
      let indent = before.match(/^[ \t]*/)[0];
      if (/:\s*(#.*)?$/.test(before)) indent += INDENT;
      else if (/^\s*(return|break|continue|pass|raise)\b/.test(before) && indent.length >= 4) indent = indent.slice(4);
      insertText(ta, "\n" + indent);
      return;
    }
    if (e.key === "Backspace" && !hasSel) {
      const start = lineStart(value, pos);
      const before = value.slice(start, pos);
      if (before.length && /^ +$/.test(before)) {
        e.preventDefault();
        const remove = before.length % 4 || 4;
        ta.setSelectionRange(pos - remove, pos);
        insertText(ta, "");
      }
    }
  });

  ta.addEventListener("input", () => {
    render();
    if (onChange) onChange(ta.value);
  });
  ta.addEventListener("scroll", syncScroll);

  ta.value = value;
  render();

  return {
    el: box,
    get value() { return ta.value; },
    set value(v) { ta.value = v; render(); },
    focus() { ta.focus(); },
    refresh: render,
  };
}
