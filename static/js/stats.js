// Màn hình Thống kê: sáu con số chính, bảng theo chủ đề, lịch 28 ngày gần đây, lịch sử thi thử.
// Quy ước hiển thị số liệu: chữ và số luôn dùng màu chữ thường; màu chỉ nằm trên vạch và ô,
// và luôn có con số hoặc chú giải đi kèm để không phải đoán nghĩa của màu.

import { h, clear, today, addDays, parseDate, fmtDate } from "./util.js";
import * as store from "./store.js";
import { pageHead, bar, tile, block, emptyState, mockScore } from "./views.js";

const { S } = store;

const WEEK = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"];
const DAYS_BACK = 28;

// Mức của vạch tỉ lệ đúng: từ 80% là vững, 60–79% cần ôn thêm, dưới 60% là yếu.
function accClass(acc) {
  return acc >= 80 ? "ok" : acc >= 60 ? "warn" : "bad";
}

function topicTable() {
  const ts = store.topicStats();
  let order = "course";
  const sortBox = h("div", { class: "pills", role: "group", "aria-label": "Thứ tự các chủ đề" });
  const tbody = h("tbody");

  function draw() {
    clear(sortBox);
    [["course", "Thứ tự học"], ["weak", "Yếu nhất trước"]].forEach(([id, label]) => sortBox.appendChild(h("button", {
      class: "pill" + (order === id ? " on" : ""), type: "button", "aria-pressed": String(order === id),
      onclick: () => { order = id; draw(); },
    }, label)));

    const list = S.content.topics.map((t) => {
      const st = ts[t.id];
      return { t, st, acc: st.seen ? Math.round((st.firstOk / st.seen) * 100) : null };
    });
    // Yếu nhất trước: chủ đề đã làm xếp theo tỉ lệ đúng tăng dần, chủ đề chưa làm nằm cuối.
    if (order === "weak") list.sort((a, b) => (a.acc === null) - (b.acc === null) || a.acc - b.acc);

    clear(tbody);
    for (const { t, st, acc } of list) {
      tbody.appendChild(h("tr", null,
        h("th", { scope: "row" }, h("a", { href: "#/practice/" + t.id }, t.name), h("div", { class: "muted small" }, "Slide " + t.lectures.join(", "))),
        h("td", null, acc === null ? h("span", { class: "muted" }, "Chưa làm")
          : h("div", { class: "acc" }, bar(st.firstOk, st.seen, accClass(acc)), h("span", null, acc + "%"))),
        h("td", { class: "num", "data-label": "Trắc nghiệm" }, Math.min(st.seen, st.qTotal) + "/" + st.qTotal),
        h("td", { class: "num", "data-label": "Code" }, st.exTotal ? st.exPassed + "/" + st.exTotal : h("span", { class: "muted" }, "không có"))));
    }
  }
  draw();

  return block("Theo chủ đề", null,
    h("div", { class: "block-tools" }, h("span", { class: "ctl-label" }, "Xếp theo"), sortBox),
    h("div", { class: "surface table-wrap" }, h("table", { class: "stat-table topics" },
      h("thead", null, h("tr", null,
        h("th", { scope: "col" }, "Chủ đề"), h("th", { scope: "col" }, "Đúng lần đầu"),
        h("th", { scope: "col", class: "num" }, "Trắc nghiệm đã gặp"), h("th", { scope: "col", class: "num" }, "Bài code đạt"))),
      tbody)),
    h("p", { class: "legend muted small" },
      h("span", null, h("i", { class: "key ok" }), "từ 80%: vững"),
      h("span", null, h("i", { class: "key warn" }), "60 đến 79%: cần ôn thêm"),
      h("span", null, h("i", { class: "key bad" }), "dưới 60%: yếu"),
      h("span", null, "Bấm tên chủ đề để vào luyện.")));
}

// Lịch 28 ngày: mỗi ô là một ngày, xếp theo thứ trong tuần. Ô càng đậm là ngày làm càng nhiều.
function heatCalendar() {
  const end = today();
  const start = addDays(end, -(DAYS_BACK - 1));
  const act = S.progress.activity;
  const days = [];
  for (let i = 0; i < DAYS_BACK; i++) {
    const d = addDays(start, i);
    const a = act[d] || {};
    const q = a.q || 0;
    const ex = a.ex || 0;
    const amount = q + ex * 5;
    days.push({ d, q, ex, amount, lvl: amount === 0 ? 0 : amount < 10 ? 1 : amount < 25 ? 2 : 3 });
  }
  const describe = (x) => fmtDate(x.d, true) + ": " + (x.amount ? x.q + " câu trắc nghiệm, " + x.ex + " bài code đạt." : "không học.");
  const active = days.filter((x) => x.amount > 0);
  const resting = active.length ? describe(days[days.length - 1]) : "Chưa có ngày nào có học trong " + DAYS_BACK + " ngày qua.";
  const readout = h("p", { class: "heat-readout" }, resting);

  const grid = h("div", { class: "heatmap", role: "img", "aria-label": DAYS_BACK + " ngày gần đây: có học " + active.length + " ngày. Số liệu từng ngày nằm trong bảng bên dưới." });
  WEEK.forEach((name) => grid.appendChild(h("span", { class: "heat-dow", "aria-hidden": "true" }, name)));
  // Tuần bắt đầu từ thứ Hai: chừa ô trống trước ngày đầu tiên.
  const lead = (parseDate(start).getDay() + 6) % 7;
  for (let i = 0; i < lead; i++) grid.appendChild(h("span", { class: "heat out", "aria-hidden": "true" }));
  for (const x of days) {
    const cell = h("span", { class: "heat l" + x.lvl + (x.d === end ? " now" : ""), title: describe(x), "aria-hidden": "true" }, String(parseDate(x.d).getDate()));
    cell.addEventListener("pointerenter", () => { readout.textContent = describe(x); });
    grid.appendChild(cell);
  }
  grid.addEventListener("pointerleave", () => { readout.textContent = resting; });

  const best = active.reduce((m, x) => (!m || x.amount > m.amount ? x : m), null);
  const facts = h("div", { class: "kv-list heat-facts" },
    h("div", null, h("span", null, "Số ngày có học"), h("b", null, active.length + "/" + DAYS_BACK)),
    h("div", null, h("span", null, "Câu trắc nghiệm đã làm"), h("b", null, String(days.reduce((s, x) => s + x.q, 0)))),
    h("div", null, h("span", null, "Bài code đạt"), h("b", null, String(days.reduce((s, x) => s + x.ex, 0)))),
    best ? h("div", null, h("span", null, "Ngày làm nhiều nhất"), h("b", null, fmtDate(best.d, true))) : null);

  const legend = h("div", { class: "heat-legend muted small" },
    h("i", { class: "heat l0" }), h("span", null, "Không học"),
    h("span", { class: "heat-scale" }, "Ít", h("i", { class: "heat l1" }), h("i", { class: "heat l2" }), h("i", { class: "heat l3" }), "Nhiều"));

  return block(DAYS_BACK + " ngày gần đây", null,
    h("div", { class: "surface pad heat-wrap" },
      h("div", { class: "heat-cal" }, grid, legend),
      h("div", { class: "heat-side" }, readout, facts,
        h("p", { class: "muted small" }, "Độ đậm tính theo số câu trắc nghiệm đã làm; mỗi bài code đạt tính bằng 5 câu."))),
    active.length ? h("details", { class: "fold heat-table" },
      h("summary", null, "Xem số liệu từng ngày"),
      h("div", { class: "table-wrap" }, h("table", { class: "stat-table" },
        h("thead", null, h("tr", null, h("th", { scope: "col" }, "Ngày"), h("th", { scope: "col", class: "num" }, "Câu trắc nghiệm"), h("th", { scope: "col", class: "num" }, "Bài code đạt"))),
        h("tbody", null, active.slice().reverse().map((x) => h("tr", null,
          h("td", null, fmtDate(x.d, true)), h("td", { class: "num" }, String(x.q)), h("td", { class: "num" }, String(x.ex)))))))) : null);
}

// Mọi huy hiệu: cái đã có, và cái chưa có kèm dòng cho biết còn thiếu bao nhiêu.
function badgeGrid() {
  const list = store.badges();
  return block("Huy hiệu", "Đã có " + list.filter((b) => b.got).length + "/" + list.length + ".",
    h("ul", { class: "badges grid" }, list.map((b) => h("li", { class: "badge-row" + (b.got ? " got" : "") },
      h("span", { class: "badge-ic mono", "aria-hidden": "true" }, b.icon),
      h("span", { class: "grow" }, h("b", null, b.name), h("span", { class: "muted small" }, b.got ? b.note : b.note + ", " + b.miss)),
      h("span", { class: "badge-mark mono", "aria-hidden": "true" }, b.got ? "[✓]" : "[ ]"),
      h("span", { class: "sr-only" }, b.got ? "đã có" : "chưa có")))));
}

export function stats() {
  const root = h("div", { class: "page" });
  const tot = store.totals();
  const total = S.content.days.length;
  const done = store.daysDone();
  const streak = store.streak();
  const rong = (S.content.rong && S.content.rong.problems) || [];
  const rongDone = rong.filter((ex) => store.exState(ex.id).passed).length;
  const waiting = Object.keys(S.progress.srs).length;
  const due = store.dueQuestions().length;

  root.appendChild(pageHead("Thống kê", "Tỉ lệ đúng tính theo lần trả lời đầu tiên của mỗi câu, vì đó mới là thứ bài thi đo."));
  root.appendChild(h("div", { class: "tiles" },
    tile("Ngày đã xong", String(done), done < total ? "còn " + (total - done) + " ngày" : "đã đi hết lộ trình", "/" + total),
    tile("Chuỗi ngày học", String(streak), streak ? "ngày liên tiếp" : "học hôm nay để bắt đầu chuỗi"),
    tile("Đúng ngay lần đầu", tot.accuracy === null ? "–" : tot.accuracy + "%", tot.answered ? "trên " + tot.answered + " câu đã làm" : "chưa làm câu nào"),
    tile("Bài code đã đạt", String(tot.exPassed), "bài của buổi học và chủ đề", "/" + tot.exTotal),
    tile("Luyện rồng đã đạt", String(rongDone), "bài trong Bí kíp luyện rồng", "/" + rong.length),
    tile("Câu đang chờ ôn", String(waiting), due ? due + " câu đến hạn hôm nay" : "không có câu nào đến hạn")));

  root.appendChild(topicTable());
  root.appendChild(heatCalendar());
  root.appendChild(badgeGrid());

  const runs = S.progress.mocks.slice().reverse();
  root.appendChild(block("Lịch sử thi thử", null,
    runs.length ? h("div", { class: "surface table-wrap" }, h("table", { class: "stat-table" },
      h("thead", null, h("tr", null, h("th", { scope: "col" }, "Ngày"), h("th", { scope: "col" }, "Đề"),
        h("th", { scope: "col", class: "num" }, "Kết quả"), h("th", { scope: "col", class: "num" }, "Thời gian làm"))),
      h("tbody", null, runs.map((r) => h("tr", null,
        h("td", null, fmtDate(r.at.slice(0, 10), true)),
        h("td", null, r.id === "final" ? "Cuối kỳ" : (S.content.mocks[r.id] || {}).title || r.id),
        h("td", { class: "num" }, h("b", null, mockScore(r))),
        h("td", { class: "num" }, r.minutes + " phút"))))))
      : emptyState("Chưa có lần thi thử nào", "Làm một đề để biết mình đang ở đâu so với mốc đạt.",
        h("a", { class: "btn", href: "#/mock" }, "Tới mục Thi thử"))));
  return root;
}
