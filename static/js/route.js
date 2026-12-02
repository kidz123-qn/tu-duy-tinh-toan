// Đường chạy 28 ngày: mỗi ngày học là một trạm, cuối mỗi giai đoạn là lá cờ kỳ thi.
// routeTrack: bản đầy đủ của màn hình Hôm nay. routeMini: bản thu nhỏ ở đầu trang Lộ trình và Buổi học.
// Cùng một quy ước ở mọi nơi: trạm tô đầy = đã xong, trạm vàng = buổi hôm nay, đoạn đường đậm = đã đi qua.

import { h, icon } from "./util.js";
import * as store from "./store.js";

const { S } = store;

// Kỳ thi ở cuối mỗi giai đoạn của lộ trình (khoá theo id giai đoạn trong content/curriculum.py).
export const EXAM_NAMES = { 1: "Thi tiến độ 1", 2: "Thi tiến độ 2 và cuối kỳ" };

function stop(n, cur, focus) {
  const day = store.dayByNumber(n);
  const st = store.dayState(day);
  const isCur = !!cur && cur.day === n;
  const state = st.done ? "đã xong" : isCur ? "buổi hôm nay" : st.started ? "đang học dở" : "chưa học";
  return {
    day, done: st.done, isCur,
    label: "Ngày " + n + ": " + day.title + " (" + state + ")",
    cls: ["stop", st.done && "done", isCur && "cur", !st.done && !isCur && st.started && "started",
      (!cur || n < cur.day) && "past", day.type === "mock" && "mock", focus === n && "at"].filter(Boolean).join(" "),
  };
}

/** Bản đầy đủ: trạm hôm nay to, có số ngày và nhãn "Hôm nay"; lá cờ có tên kỳ thi. */
export function routeTrack(cur) {
  const total = S.content.days.length;
  const nav = h("nav", { class: "route", "aria-label": "Đường chạy " + total + " ngày" });
  for (const phase of S.content.phases) {
    const row = h("ol", { class: "route-phase" });
    let phaseDone = true;
    for (const n of phase.days) {
      const s = stop(n, cur);
      if (!s.done) phaseDone = false;
      row.appendChild(h("li", { class: s.cls },
        h("a", { href: "#/day/" + n, title: s.label, "aria-label": s.label, "aria-current": s.isCur ? "step" : null },
          h("span", { class: "stop-dot" }, s.isCur ? String(n) : null)),
        s.isCur ? h("span", { class: "stop-label" }, "Hôm nay") : null));
    }
    const name = EXAM_NAMES[phase.id] || "Kỳ thi";
    row.appendChild(h("li", { class: "stop flag" + (phaseDone ? " past" : "") },
      h("span", { class: "stop-flag" }, icon("flag", 18)),
      h("span", { class: "stop-label" }, name)));
    nav.appendChild(row);
  }
  return nav;
}

/**
 * Bản thu nhỏ, không có chữ: dùng làm mốc "bạn đang ở đâu trên lộ trình" ở đầu trang.
 * @param cur    buổi hôm nay (store.currentDay())
 * @param focus  số của ngày đang xem; trạm đó có thêm vòng viền
 */
export function routeMini(cur, focus) {
  const total = S.content.days.length;
  const nav = h("nav", { class: "route mini", "aria-label": "Vị trí trên lộ trình " + total + " ngày" });
  for (const phase of S.content.phases) {
    const row = h("ol", { class: "route-phase" });
    let phaseDone = true;
    for (const n of phase.days) {
      const s = stop(n, cur, focus);
      if (!s.done) phaseDone = false;
      row.appendChild(h("li", { class: s.cls },
        h("a", { href: "#/day/" + n, title: s.label, "aria-label": s.label, "aria-current": focus === n ? "page" : s.isCur ? "step" : null },
          h("span", { class: "stop-dot" }))));
    }
    const name = EXAM_NAMES[phase.id] || "Kỳ thi";
    row.appendChild(h("li", { class: "stop flag" + (phaseDone ? " past" : ""), title: name },
      h("span", { class: "stop-flag" }, icon("flag", 13)),
      h("span", { class: "sr-only" }, name)));
    nav.appendChild(row);
  }
  return nav;
}
