// Vạch chia kéo được giữa hai cột (đề bài | trình soạn). Vị trí là phần trăm bề rộng của cột trái,
// lưu ở localStorage theo từng loại trang nên lần sau mở lại vẫn giữ nguyên.
// Kéo bằng chuột hoặc ngón tay; phím mũi tên trái/phải đổi từng 2%; bấm đúp hoặc Home để về mặc định.

import { h } from "./util.js";

const PREFIX = "tdtt-split-";

function load(key, fallback) {
  try {
    const v = parseFloat(localStorage.getItem(PREFIX + key));
    return Number.isFinite(v) ? v : fallback;
  } catch (e) {
    return fallback;
  }
}

function save(key, value) {
  try { localStorage.setItem(PREFIX + key, String(value)); } catch (e) { /* trình duyệt chặn lưu: bỏ qua */ }
}

/**
 * Tạo vạch chia cho `container` (một lưới ba cột: trái | vạch | phải, bề rộng cột trái đọc từ biến --split).
 * Trả về phần tử vạch để đặt vào giữa hai cột.
 * @param key      tên vị trí lưu ("code", "play")
 * @param initial  phần trăm mặc định của cột trái
 * @param min,max  giới hạn kéo; CSS còn chặn thêm để cột phải không hẹp hơn mức dùng được
 */
export function splitter(container, { key, initial = 42, min = 26, max = 64 }) {
  const clamp = (v) => Math.round(Math.min(max, Math.max(min, v)) * 10) / 10;
  let value = clamp(load(key, initial));

  const bar = h("div", {
    class: "split", role: "separator", tabindex: "0", "aria-orientation": "vertical",
    "aria-label": "Độ rộng hai cột", "aria-valuemin": min, "aria-valuemax": max,
    title: "Kéo để đổi độ rộng hai cột. Bấm đúp để về mặc định.",
  }, h("i", { class: "split-grip" }));

  function apply(v) {
    value = clamp(v);
    container.style.setProperty("--split", value + "%");
    bar.setAttribute("aria-valuenow", String(Math.round(value)));
  }

  let dragging = false;
  let grab = 0;   // khoảng từ mép trái của vạch tới điểm bấm, để vạch không giật khi bắt đầu kéo
  bar.addEventListener("pointerdown", (e) => {
    if (e.button !== undefined && e.button !== 0) return;
    dragging = true;
    grab = e.clientX - bar.getBoundingClientRect().left;
    bar.setPointerCapture(e.pointerId);
    bar.classList.add("dragging");
    document.body.classList.add("resizing");
    e.preventDefault();
  });
  bar.addEventListener("pointermove", (e) => {
    if (!dragging) return;
    const rect = container.getBoundingClientRect();
    if (rect.width > 0) apply(((e.clientX - grab - rect.left) / rect.width) * 100);
  });
  const stop = () => {
    if (!dragging) return;
    dragging = false;
    bar.classList.remove("dragging");
    document.body.classList.remove("resizing");
    save(key, value);
  };
  bar.addEventListener("pointerup", stop);
  bar.addEventListener("pointercancel", stop);
  bar.addEventListener("dblclick", () => { apply(initial); save(key, value); });
  bar.addEventListener("keydown", (e) => {
    const step = e.shiftKey ? 6 : 2;
    if (e.key === "ArrowLeft") apply(value - step);
    else if (e.key === "ArrowRight") apply(value + step);
    else if (e.key === "Home") apply(initial);
    else return;
    e.preventDefault();
    save(key, value);
  });

  apply(value);
  return bar;
}
