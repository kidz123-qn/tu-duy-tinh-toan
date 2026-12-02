// Từng màn hình: đường chạy thu nhỏ ở Lộ trình và Buổi học, phím tắt trên nút trắc nghiệm, vạch chia kéo được
// và kết quả chấm đặt cạnh nhau ở trang bài code, năm hộp của Ôn câu sai, Thống kê (ô số, bảng chủ đề, lịch 28 ngày),
// Tài liệu, trạng thái rỗng, và quy ước chữ (không dấu chấm giữa, không in hoa).
//   UI_FRESH=1 node tools/ui/run.mjs tools/ui/tests/screens.mjs
//   (cần tiến độ trống: kịch bản tự tạo một ngày đã xong và vài câu trả lời trên máy chủ thử)

const B = process.env.BASE;
const assert = (cond, msg) => { if (!cond) throw new Error("ASSERT: " + msg); console.log("  ok:", msg); };
const YELLOW = "rgb(255, 212, 59)";

export default async (p) => {
  await p.size(1440, 900);
  await p.goto(B + "#/", 2500);
  await p.eval(`(() => {
    localStorage.setItem('tdtt-theme', 'light'); localStorage.setItem('tdtt-motion', 'off');
    for (const k of Object.keys(localStorage)) if (k.startsWith('tdtt-split-')) localStorage.removeItem(k);
  })()`);
  // Dữ liệu mẫu trên máy chủ thử: Ngày 1 đã xong, một câu của chủ đề thứ tư trả lời sai.
  await p.eval(`import('/static/js/store.js').then((m) => {
    m.patchDay(1, { theory: true, done: m.S.progress.days[1]?.done || new Date().toISOString().slice(0, 10) });
    const t = m.S.content.topics[3].id;
    const q = Object.values(m.S.questions).find((x) => x.topic === t && !x.generated);
    m.recordAnswer(q, false, (q.answer + 1) % q.options.length);
  })`);
  await p.sleep(400);

  // ---- Lộ trình ----
  await p.goto(B + "?s=1#/plan", 1200);
  const plan = await p.eval(`(() => {
    const cs = (el) => getComputedStyle(el);
    const mini = document.querySelector('.route.mini');
    const cur = document.querySelectorAll('.day-row.cur');
    const done = document.querySelector('.day-row.done');
    return {
      stops: mini.querySelectorAll('.stop:not(.flag)').length, flags: mini.querySelectorAll('.stop.flag').length,
      curStops: mini.querySelectorAll('.stop.cur').length, labels: mini.querySelectorAll('.stop-label').length,
      where: document.querySelector('.route-where').textContent,
      curRows: cur.length, curNum: cs(cur[0].querySelector('.day-num')).backgroundColor, here: cur[0].querySelector('.chip.here')?.textContent,
      curAria: cur[0].getAttribute('aria-current'),
      doneNum: cs(done.querySelector('.day-num')).backgroundColor, fg: cs(document.body).color, doneText: done.querySelector('.day-num').textContent,
      doneProg: done.querySelectorAll('.day-prog .mini').length,
      idleProg: [...document.querySelectorAll('.day-row:not(.done):not(.cur):not(.mock)')].filter((r) => r.querySelector('.day-prog')).length,
      rows: document.querySelectorAll('.day-row').length,
    }; })()`);
  // Ngày được tính là đã đụng tới khi có ít nhất một câu của ngày đó đã trả lời (câu mẫu ở trên thuộc một ngày như vậy).
  const touched = await p.eval(`import('/static/js/store.js').then((m) => m.S.content.days.filter((d) => d.type !== 'mock' && d.day > 2 && (d.missing || m.dayState(d).started)).length)`);
  assert(plan.stops === 28 && plan.flags === 2 && plan.curStops === 1 && plan.labels === 0, "Lộ trình: đường chạy thu nhỏ có 28 trạm, 2 lá cờ, một trạm hôm nay, không chữ");
  assert(plan.where.startsWith("Đã xong 1 trên 28 ngày.") && plan.where.includes("Ngày 2"), "dòng dưới đường chạy: " + plan.where);
  assert(plan.rows === 28 && plan.curRows === 1 && plan.curNum === YELLOW && plan.here === "Hôm nay" && plan.curAria === "step", "hàng của buổi hôm nay: số ngày màu vàng, có nhãn Hôm nay");
  assert(plan.doneNum === plan.fg && plan.doneText === "1" && plan.doneProg === 3, "ngày đã xong: số ngày tô đầy màu mực, vẫn đọc được số, có ba mục tiến độ");
  assert(plan.idleProg === touched && touched <= 1, "ngày chưa đụng tới không hiện tiến độ (" + (26 - touched) + " hàng gọn)");

  // ---- Buổi học ----
  await p.goto(B + "?s=2#/day/5", 1200);
  const day = await p.eval(`(() => {
    const at = document.querySelectorAll('.route.mini .stop.at');
    return { eyebrow: document.querySelector('.day-where .eyebrow').textContent, at: at.length,
      atHref: at[0]?.querySelector('a').getAttribute('href'), atAria: at[0]?.querySelector('a').getAttribute('aria-current'),
      tab: document.querySelector('.tab.on').getAttribute('aria-current'), goalsCard: !!document.querySelector('.goals-card.card'),
      prev: [...document.querySelectorAll('.crumbs a')].map((a) => a.textContent.trim()) }; })()`);
  assert(day.eyebrow === "Ngày 5 trên 28" && day.at === 1 && day.atHref === "#/day/5" && day.atAria === "page", "Buổi học: mốc vị trí thay nhãn cũ, trạm của ngày đang xem có vòng viền");
  assert(day.prev.includes("Ngày 4") && day.prev.includes("Ngày 6") && day.tab === "page" && !day.goalsCard, "đường dẫn tới ngày trước/sau ghi rõ số ngày; mục tiêu không còn khung thẻ");

  // ---- Trắc nghiệm: phím tắt in trên nút, bộ đếm trên tab theo kịp khi trả lời bằng phím ----
  await p.goto(B + "?s=3#/day/2/quiz", 1200);
  let quiz = await p.eval(`({ hint: [...document.querySelectorAll('.hint-keys .kbd')].map((k) => k.textContent).join(' '),
    btn: document.querySelector('.q-actions .btn.primary').textContent, btnKey: document.querySelector('.q-actions .btn.primary .kbd')?.textContent,
    cur: getComputedStyle(document.querySelector('.q-dot.cur')).backgroundColor, count: document.querySelectorAll('.tab-count')[0].textContent,
    dotLabel: document.querySelector('.q-dot').getAttribute('aria-label') })`);
  assert(/^A [B-E] 1 [2-5]$/.test(quiz.hint) && quiz.btnKey === "Enter" && quiz.btn.startsWith("Kiểm tra"), "trắc nghiệm: gợi ý phím chọn (" + quiz.hint + ") và phím Enter in ngay trên nút");
  assert(quiz.cur === YELLOW && quiz.dotLabel === "Câu 1, chưa làm", "ô của câu đang mở màu vàng và có nhãn trạng thái");
  await p.key("2");
  await p.key("Enter");
  await p.sleep(150);
  quiz = await p.eval(`({ count: document.querySelectorAll('.tab-count')[0].textContent, explain: !!document.querySelector('.explain'),
    btn: document.querySelector('.q-actions .btn.primary').textContent, hint: document.querySelectorAll('.hint-keys .kbd').length })`);
  assert(quiz.explain && quiz.count.startsWith("1/") && quiz.btn.startsWith("Câu tiếp theo") && quiz.hint === 0, "trả lời bằng phím: hiện giải thích, bộ đếm trên tab lên " + quiz.count);

  // ---- Trang bài code: vạch chia ----
  await p.goto(B + "?s=4#/rong/4", 1500);
  const geo = () => p.eval(`(() => { const r = (s) => document.querySelector(s).getBoundingClientRect(); const s = r('.split');
    return { left: r('.ex-left').width, right: r('.ex-right').width, x: s.left + s.width / 2, y: s.top + 200, total: r('.exercise').width,
      now: document.querySelector('.split').getAttribute('aria-valuenow'), saved: localStorage.getItem('tdtt-split-code'),
      over: document.documentElement.scrollWidth - document.documentElement.clientWidth }; })()`);
  let g = await geo();
  const sep = await p.eval(`(() => { const s = document.querySelector('.split'); return { role: s.getAttribute('role'), tab: s.tabIndex, label: s.getAttribute('aria-label'), kids: document.querySelector('.exercise').children.length }; })()`);
  assert(sep.role === "separator" && sep.tab === 0 && sep.label && sep.kids === 3, "trang bài code có vạch chia giữa đề và trình soạn, đi tới được bằng phím Tab");
  assert(Math.abs(g.left / g.total - 0.42) < 0.01 && g.now === "42", "mặc định cột đề chiếm 42%: " + Math.round(g.left) + "/" + Math.round(g.total));
  const before = g.left;
  await p.send("Input.dispatchMouseEvent", { type: "mouseMoved", x: g.x, y: g.y });
  await p.send("Input.dispatchMouseEvent", { type: "mousePressed", x: g.x, y: g.y, button: "left", clickCount: 1 });
  for (let i = 1; i <= 6; i++) await p.send("Input.dispatchMouseEvent", { type: "mouseMoved", x: g.x + 20 * i, y: g.y, button: "left", buttons: 1 });
  const mid = await p.eval(`document.body.classList.contains('resizing') && document.querySelector('.split').classList.contains('dragging')`);
  await p.send("Input.dispatchMouseEvent", { type: "mouseReleased", x: g.x + 120, y: g.y, button: "left", clickCount: 1 });
  await p.sleep(100);
  g = await geo();
  assert(mid && Math.abs(g.left - before - 120) <= 3 && Number(g.saved) > 42 && g.over <= 0, "kéo vạch sang phải 120px: cột đề rộng thêm " + Math.round(g.left - before) + "px, vị trí được lưu (" + g.saved + "%)");
  const kept = g.saved;
  await p.goto(B + "?s=5#/rong/5", 1500);
  g = await geo();
  assert(g.saved === kept && Math.abs(g.left / g.total * 100 - Number(kept)) < 1, "sang bài khác vẫn giữ độ rộng đã chọn");
  await p.eval(`document.querySelector('.split').focus()`);
  await p.key("ArrowLeft");
  let k = await geo();
  assert(Math.abs(Number(k.saved) - (Number(kept) - 2)) < 0.11, "phím mũi tên trái thu hẹp cột đề 2%: " + kept + " → " + k.saved);
  await p.key("Home");
  k = await geo();
  assert(k.saved === "42", "phím Home đưa vạch chia về mặc định");
  await p.eval(`localStorage.setItem('tdtt-split-code', '64')`);
  await p.size(1120, 800);
  await p.goto(B + "?s=6#/rong/4", 1500);
  g = await geo();
  assert(g.right >= 379 && g.over <= 0, "cửa sổ hẹp với vị trí đã lưu 64%: cột trình soạn vẫn rộng " + Math.round(g.right) + "px, trang không tràn ngang");
  await p.size(1000, 800);
  await p.sleep(200);
  const one = await p.eval(`({ split: document.querySelector('.split').getClientRects().length, left: document.querySelector('.ex-left').getBoundingClientRect().width,
    right: document.querySelector('.ex-right').getBoundingClientRect().width, over: document.documentElement.scrollWidth - document.documentElement.clientWidth })`);
  assert(one.split === 0 && Math.abs(one.left - one.right) < 1 && one.over <= 0, "dưới 1100px: một cột, vạch chia ẩn");
  await p.eval(`localStorage.removeItem('tdtt-split-code')`);
  await p.size(1440, 900);

  // ---- Trang bài code: tiêu đề, phím tắt, kết quả chấm ----
  await p.goto(B + "?s=7#/rong/4", 1500);
  const head = await p.eval(`({ h1: document.querySelector('.page-head h1').textContent, h3: document.querySelectorAll('.ex-title h2, .ex-title h3').length,
    crumbs: document.querySelector('.crumbs').textContent, keys: [...document.querySelectorAll('.ex-keys .kbd')].map((x) => x.textContent).join(' '),
    score: document.querySelector('.ex-score').getClientRects().length })`);
  assert(head.h1.startsWith("Bài 4.") && head.h3 === 0 && !head.crumbs.includes("·"), "Luyện rồng: tên bài chỉ xuất hiện một lần, đường dẫn không dùng dấu chấm giữa");
  assert(head.keys === "Ctrl Enter Ctrl Shift Enter Tab" && head.score === 0, "phím tắt của trình soạn hiện dưới khung code; chưa chấm thì chưa có dòng tổng kết");
  const grade = await p.eval(`(async () => {
    const ta = document.querySelector('.ed-input');
    ta.value = ['n = int(input())', 'print(n)', 'print(n)', ''].join(String.fromCharCode(10)); ta.dispatchEvent(new Event('input'));
    [...document.querySelectorAll('.ex-bar .btn')].find((b) => b.textContent.includes('Chấm bài')).click();
    for (let i = 0; i < 80 && !document.querySelector('.grade-head'); i++) await new Promise((r) => setTimeout(r, 100));
    await new Promise((r) => setTimeout(r, 300));
    const open = document.querySelector('.test.bad[open]');
    const pair = open.querySelector('.io-grid.two');
    const [a, b] = [...pair.children].map((c) => c.getBoundingClientRect());
    return { head: document.querySelector('.grade-head').textContent, score: document.querySelector('.ex-score').textContent,
      scoreCls: document.querySelector('.ex-score').className, label: open.querySelector('.test-label').textContent,
      sideBySide: Math.abs(a.top - b.top) < 1 && b.left > a.right, labels: [...pair.querySelectorAll('.out-label')].map((x) => x.textContent).join('|'),
      red: pair.children[1].querySelector('pre').classList.contains('err') && !pair.children[0].querySelector('pre').classList.contains('err'),
      note: open.querySelector('.diff-note')?.textContent || '', kv: document.querySelectorAll('.kv').length };
  })()`);
  assert(/^Đạt \d+\/\d+ ca thử$/.test(grade.head) && /^\d+\/\d+ ca đạt$/.test(grade.score) && grade.scoreCls.includes("bad"), "chấm bài sai: dòng tổng kết cạnh nút Chấm bài ghi " + grade.score);
  assert(grade.sideBySide && grade.labels === "Output mong đợi|Output của bạn" && grade.red && grade.kv === 0, "output mong đợi và output của bạn đặt cạnh nhau, chỉ bên của bạn tô đỏ");
  assert(grade.label.startsWith("Input: ") && !grade.label.includes("·") && grade.note.includes("dòng"), "nhãn ca thử gọn trên một dòng (" + grade.label + "); có ghi chú: " + grade.note);
  await p.goto(B + "?s=8#/rong/4", 1500);
  const best = await p.eval(`document.querySelector('.ex-score').textContent`);
  assert(/^Tốt nhất \d+\/\d+ ca$/.test(best), "mở lại bài chưa đạt: nhớ kết quả tốt nhất (" + best + ")");

  // ---- Sân chơi ----
  await p.goto(B + "?s=9#/play", 1200);
  const play = await p.eval(`({ bench: !!document.querySelector('.play .workbench .editor'), split: !!document.querySelector('.play > .split'),
    keys: [...document.querySelectorAll('.play .ex-bar .kbd')].map((x) => x.textContent).join(' ') })`);
  assert(play.bench && play.split && play.keys === "Ctrl Enter", "Sân chơi: trình soạn và thanh lệnh thành một khối, có vạch chia và gợi ý Ctrl Enter");

  // ---- Ôn câu sai ----
  await p.goto(B + "?s=10#/review", 1200);
  const rev = await p.eval(`({ boxes: [...document.querySelectorAll('.boxes .box')].map((b) => b.textContent),
    empty: document.querySelector('.review-area .empty b')?.textContent, cta: [...document.querySelectorAll('.review-area .empty .btn')].map((b) => b.textContent) })`);
  assert(rev.boxes.length === 5 && /^[1-9]Hộp 1ôn lại sau 1 ngày$/.test(rev.boxes[0]) && rev.boxes[4].endsWith("ôn lại sau 14 ngày"), "Ôn câu sai: năm hộp ghi rõ khoảng cách ôn");
  assert(rev.empty === "Hôm nay không có câu nào đến hạn" && rev.cta.join("|") === "Ôn trước toàn bộ|Về buổi hôm nay", "chưa có câu đến hạn: nói rõ tình trạng và đưa hai lối đi tiếp");

  // ---- Luyện theo chủ đề, Thi thử ----
  await p.goto(B + "?s=11#/practice", 1200);
  const prac = await p.eval(`import('/static/js/store.js').then((m) => ({ topics: m.S.content.topics.length, cards: document.querySelectorAll('.topic-card').length,
    acc: [...document.querySelectorAll('.topic-acc b')].map((b) => getComputedStyle(b).color), fg: getComputedStyle(document.body).color,
    lvl: getComputedStyle(document.body).getPropertyValue('--ok') }))`);
  assert(prac.cards === prac.topics && prac.acc.length >= 1 && prac.acc.every((c) => c === prac.fg), "Luyện theo chủ đề: mỗi chủ đề một thẻ, con số tỉ lệ dùng màu chữ thường");
  await p.goto(B + "?s=12#/mock", 1200);
  const mock = await p.eval(`({ cards: document.querySelectorAll('.mock-card').length, text: document.querySelector('#main').innerText,
    lines: [...document.querySelectorAll('.mock-intro')].map((e) => Math.round(e.getBoundingClientRect().height / parseFloat(getComputedStyle(e).lineHeight))) })`);
  assert(mock.cards >= 2 && !mock.text.includes(" · ") && mock.lines.every((n) => n <= 4), "Thi thử: phần giới thiệu trên thẻ gọn trong bốn dòng, không dùng dấu chấm giữa");

  // ---- Thống kê ----
  await p.goto(B + "?s=13#/stats", 1200);
  const st = await p.eval(`(() => {
    const cs = getComputedStyle(document.documentElement);
    const tiles = [...document.querySelectorAll('.tiles .tile')];
    const cells = [...document.querySelectorAll('.heatmap .heat:not(.out)')];
    const rows = () => [...document.querySelectorAll('.stat-table.topics tbody tr')].map((r) => r.querySelector('th a').textContent + ':' + (r.querySelector('.acc span')?.textContent || '-'));
    const first = rows();
    [...document.querySelectorAll('.block-tools .pill')].find((b) => b.textContent === 'Yếu nhất trước').click();
    const weak = rows();
    return { tiles: tiles.length, heights: new Set(tiles.map((t) => Math.round(t.getBoundingClientRect().height))).size, subs: tiles.filter((t) => t.querySelector('.tile-sub')).length,
      tab: getComputedStyle(tiles[0].querySelector('.tile-value')).fontVariantNumeric,
      cells: cells.length, dow: [...document.querySelectorAll('.heat-dow')].map((e) => e.textContent).join(' '), now: cells[cells.length - 1].classList.contains('now'),
      nowCount: document.querySelectorAll('.heat.now').length, legend: document.querySelector('.heat-legend').textContent, readout: document.querySelector('.heat-readout').textContent,
      table: !!document.querySelector('.heat-table table'), first: first[0], weak: weak[0], n: weak.length,
      pressed: [...document.querySelectorAll('.block-tools .pill')].map((b) => b.getAttribute('aria-pressed')).join(','),
      accColor: getComputedStyle(document.querySelector('.acc span')).color, fg: getComputedStyle(document.body).color, keys: document.querySelectorAll('.legend .key').length };
  })()`);
  assert(st.tiles === 6 && st.heights === 1 && st.subs === 6 && st.tab === "normal", "Thống kê: sáu ô số cao bằng nhau, ô nào cũng có dòng phụ, số lớn không dùng chữ số đều cột");
  assert(st.cells === 28 && st.dow === "T2 T3 T4 T5 T6 T7 CN" && st.now && st.nowCount === 1, "lịch 28 ngày: đủ 28 ô xếp theo thứ, ô cuối là hôm nay");
  assert(st.legend.includes("Không học") && st.legend.includes("Ít") && st.legend.includes("Nhiều") && st.table && st.readout.length > 10, "lịch có chú giải, dòng đọc số liệu và bảng số liệu từng ngày");
  assert(st.weak.endsWith(":0%") && st.first !== st.weak && st.pressed === "false,true", "xếp Yếu nhất trước: chủ đề vừa làm sai lên đầu (" + st.weak + ")");
  assert(st.accColor === st.fg && st.keys === 3, "con số tỉ lệ dùng màu chữ thường; màu của vạch có chú giải");
  for (const theme of ["light", "dark"]) {
    const worst = await p.eval(`(() => {
      document.documentElement.dataset.theme = ${JSON.stringify(theme)};
      const probe = document.createElement('span'); document.body.appendChild(probe);
      const rgb = (v) => { probe.style.color = v; return getComputedStyle(probe).color.match(/[\\d.]+/g).slice(0, 3).map(Number); };
      const lum = (c) => { const [r, g, b] = c.map((x) => { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
      const ratio = (a, b) => { const [x, y] = [lum(rgb(a)), lum(rgb(b))].sort((m, n) => n - m); return (x + 0.05) / (y + 0.05); };
      const out = [1, 2, 3].map((i) => ratio('var(--heat-' + i + ')', 'var(--heat-' + i + '-fg)'));
      const steps = [0, 1, 2, 3].map((i) => lum(rgb('var(--heat-' + i + ')')));
      probe.remove();
      return { min: Math.min(...out), mono: steps.every((v, i) => i === 0 || (steps[1] < steps[0] ? v < steps[i - 1] : v > steps[i - 1])) };
    })()`);
    assert(worst.min >= 4.5 && worst.mono, "nền " + (theme === "light" ? "sáng" : "tối") + ": chữ trên ô lịch đủ tương phản (" + worst.min.toFixed(1) + ":1), độ đậm đi một chiều");
  }
  // Tương phản của các cặp màu chữ trên nền dùng khắp trang, ở cả hai nền (mức AA: 4,5 trên 1).
  const PAIRS = [["--fg", "--bg"], ["--fg", "--panel"], ["--muted", "--bg"], ["--muted", "--panel"], ["--muted", "--panel-2"], ["--accent", "--panel"], ["--accent", "--bg"],
    ["--accent", "--accent-soft"], ["--ok", "--panel"], ["--ok", "--ok-soft"], ["--bad", "--panel"], ["--bad", "--bad-soft"], ["--warn", "--panel"], ["--warn", "--warn-soft"],
    ["--hi-fg", "--hi"], ["--ink-fg", "--ink"], ["--on-ok", "--ok"], ["--on-bad", "--bad"], ["--accent-fg", "--accent"]];
  for (const theme of ["light", "dark"]) {
    const low = await p.eval(`(() => {
      document.documentElement.dataset.theme = ${JSON.stringify(theme)};
      const probe = document.createElement('span'); document.body.appendChild(probe);
      const rgb = (v) => { probe.style.color = 'var(' + v + ')'; return getComputedStyle(probe).color.match(/[\\d.]+/g).slice(0, 3).map(Number); };
      const lum = (c) => { const [r, g, b] = c.map((x) => { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
      const out = ${JSON.stringify(PAIRS)}.map(([a, b]) => { const [x, y] = [lum(rgb(a)), lum(rgb(b))].sort((m, n) => n - m); return [a + ' trên ' + b, Math.round(((x + 0.05) / (y + 0.05)) * 10) / 10]; });
      probe.remove();
      return out.filter((x) => x[1] < 4.5);
    })()`);
    assert(low.length === 0, "nền " + (theme === "light" ? "sáng" : "tối") + ": " + PAIRS.length + " cặp màu chữ trên nền đều đạt tương phản 4,5:1" + (low.length ? " → chưa đạt: " + low.map((x) => x.join(" = ")).join("; ") : ""));
  }
  await p.eval(`document.documentElement.dataset.theme = 'light'`);

  // ---- Tài liệu, trạng thái rỗng ----
  await p.goto(B + "?s=14#/docs", 1200);
  const docs = await p.eval(`import('/static/js/store.js').then((m) => ({ lec: Object.keys(m.S.content.lectures).length, rows: document.querySelectorAll('.lec-row').length,
    dayLinks: [...document.querySelectorAll('.lec-days a')].every((a) => /^#\\/day\\/\\d+$/.test(a.getAttribute('href'))), n: document.querySelectorAll('.lec-days a').length,
    cards: document.querySelectorAll('#main .card').length, blocks: document.querySelectorAll('#main .block > h2').length }))`);
  assert(docs.rows === docs.lec && docs.n > 10 && docs.dayLinks && docs.cards === 0 && docs.blocks >= 3, "Tài liệu: mỗi slide một hàng, số ngày là liên kết tới buổi học, không còn khung thẻ");
  await p.goto(B + "?s=15#/day/999", 1000);
  const miss = await p.eval(`({ title: document.querySelector('.empty b')?.textContent, href: document.querySelector('.empty .btn')?.getAttribute('href') })`);
  assert(miss.title === "Không tìm thấy ngày học này" && miss.href === "#/plan", "ngày không tồn tại: nói rõ và đưa nút về lộ trình");
  await p.goto(B + "?s=16#/rong", 1500);
  await p.eval(`(() => { const s = document.querySelector('.rong-search'); s.value = 'zzzzzz'; s.dispatchEvent(new Event('input')); })()`);
  await p.clickText(".rong-parts .empty .btn", "Xoá bộ lọc");
  const cleared = await p.eval(`({ rows: document.querySelectorAll('.rong-row').length, q: document.querySelector('.rong-search').value, card: !!document.querySelector('.rong-intro.card') })`);
  assert(cleared.rows > 50 && cleared.q === "" && !cleared.card, "Luyện rồng: lọc không ra bài nào thì có nút Xoá bộ lọc đưa danh sách trở lại");

  // ---- Quy ước chữ trên mọi màn: không chuỗi "A · B", không chữ in hoa ----
  const topic = await p.eval(`import('/static/js/store.js').then((m) => m.S.content.topics[0].id)`);
  const routes = ["", "plan", "day/2", "day/2/quiz", "day/2/code", "day/2/done", "review", "practice", "practice/" + topic, "rong", "rong/1", "mock", "mock/final", "play", "stats", "docs"];
  const bad = [];
  for (const r of routes) {
    await p.goto(B + "?s=t#/" + r, 700);
    const res = await p.eval(`(() => {
      const main = document.getElementById('main');
      const copy = main.cloneNode(true);
      copy.querySelectorAll('.md, pre, code, .q-text, .opt-text, .explain, .goals, .mock-intro, .phase-head').forEach((e) => e.remove());   // nội dung bài học không thuộc giao diện
      const upper = [...main.querySelectorAll('*')].filter((e) => getComputedStyle(e).textTransform === 'uppercase').length;
      return { dot: copy.textContent.includes(' · '), upper, over: document.documentElement.scrollWidth - document.documentElement.clientWidth };
    })()`);
    if (res.dot || res.upper || res.over > 0) bad.push(r + ":" + JSON.stringify(res));
  }
  assert(bad.length === 0, routes.length + " màn hình: không còn chuỗi nối bằng dấu chấm giữa, không chữ in hoa, không tràn ngang" + (bad.length ? " → " + bad.join(" ") : ""));

  // ---- Màn hình hẹp ----
  await p.size(390, 844);
  await p.goto(B + "?s=m1#/stats", 1200);
  const ms = await p.eval(`(() => { const t = document.querySelector('.stat-table.topics'); const w = t.closest('.table-wrap');
    const row = t.querySelector('tbody tr'); const num = row.querySelectorAll('td.num');
    return { over: document.documentElement.scrollWidth - document.documentElement.clientWidth, fits: t.scrollWidth <= w.clientWidth + 1,
      label: getComputedStyle(num[0], '::before').content, cols: getComputedStyle(document.querySelector('.tiles')).gridTemplateColumns.split(' ').length,
      cal: document.querySelector('.heatmap').getBoundingClientRect().width }; })()`);
  assert(ms.over <= 0 && ms.fits && ms.label.includes("Trắc nghiệm") && ms.cols === 2, "di động: bảng chủ đề thành danh sách vừa màn hình, ô số xếp hai cột");
  await p.goto(B + "?s=m2#/plan", 1200);
  const mp = await p.eval(`(() => { const m = document.querySelector('.route.mini'); const r = m.getBoundingClientRect();
    return { w: r.width, h: r.height, events: getComputedStyle(m).pointerEvents, over: document.documentElement.scrollWidth - document.documentElement.clientWidth,
      boxes: 0 }; })()`);
  assert(mp.h < 40 && mp.w <= 360 && mp.events === "none" && mp.over <= 0, "di động: đường chạy thu nhỏ nằm trên một hàng, chỉ để xem");
  await p.goto(B + "?s=m3#/review", 1200);
  const mr = await p.eval(`(() => { const b = [...document.querySelectorAll('.boxes .box')].map((e) => e.getBoundingClientRect()); return { stacked: b.every((r, i) => i === 0 || r.top > b[i - 1].top), over: document.documentElement.scrollWidth - document.documentElement.clientWidth }; })()`);
  assert(mr.stacked && mr.over <= 0, "di động: năm hộp xếp thành năm hàng");

  // Màn hình cảm ứng: vùng chạm lớn hơn, ẩn gợi ý phím tắt.
  await p.send("Emulation.setTouchEmulationEnabled", { enabled: true, maxTouchPoints: 1 });
  await p.goto(B + "?s=m4#/day/2/quiz", 1200);
  const touch = await p.eval(`({ coarse: matchMedia('(pointer: coarse)').matches, dot: document.querySelector('.q-dot').getBoundingClientRect().width,
    btn: document.querySelector('.q-actions .btn').getBoundingClientRect().height, keys: [...document.querySelectorAll('.keys')].filter((e) => e.getClientRects().length).length })`);
  await p.send("Emulation.setTouchEmulationEnabled", { enabled: false });
  if (touch.coarse) assert(touch.dot >= 40 && touch.btn >= 44 && touch.keys === 0, "màn hình cảm ứng: ô câu hỏi 40px, nút 44px, không hiện gợi ý phím tắt");
  else console.log("  bỏ qua: trình duyệt thử không giả lập được con trỏ cảm ứng");

  const errors = p.logs.filter((l) => /error|exception/i.test(l));
  assert(errors.length === 0, "không có lỗi trong bảng điều khiển" + (errors.length ? ": " + errors.slice(0, 3).join(" | ") : ""));
};
