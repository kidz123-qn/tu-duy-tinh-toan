// Chuyển động theo khoảnh khắc: mờ chuyển khi đổi trang và đổi nền, gạch chân trượt giữa các tab, phản hồi khi trả lời
// trắc nghiệm, kết quả chấm hiện lần lượt, ăn mừng khi đạt bài và khi xong buổi học, vẽ đường chạy lần đầu mở trang,
// điểm thi thử đếm lên, và bảng chọn mức chuyển động (Theo máy / Đầy đủ / Giảm / Tắt).
// Mỗi chuyển động được kiểm ba điều: đúng thời lượng và đường cong trong tokens.css, thao tác bằng phím thì tức thì,
// và mức Giảm / Tắt bỏ đúng phần cần bỏ.
//   UI_FRESH=1 node tools/ui/run.mjs tools/ui/tests/motion.mjs

const B = process.env.BASE;
const assert = (cond, msg) => { if (!cond) throw new Error("ASSERT: " + msg); console.log("  ok:", msg); };
const EASE_OUT = "cubic-bezier(0.23, 1, 0.32, 1)";
const EASE_IN_OUT = "cubic-bezier(0.77, 0, 0.175, 1)";
const CTRL_SHIFT = 10;

// Máy ghi: chép lại mọi lần trang gọi element.animate() (phần tử, phần tử giả, thời lượng, độ trễ, đường cong, thuộc tính)
// và mọi lần gọi document.startViewTransition(). Ghi lúc gọi nên hiệu ứng ngắn mấy cũng không lọt.
const RECORD = `(() => {
  if (window.__rec) return;
  window.__rec = []; window.__vt = 0;
  const names = (el) => (el ? ' ' + [...el.classList].join(' ') + ' ' : '');
  const real = Element.prototype.animate;
  Element.prototype.animate = function (frames, o) {
    window.__rec.push({ cls: names(this), up: names(this.parentElement), id: this.id, tag: this.tagName.toLowerCase(), pseudo: o.pseudoElement || '',
      dur: o.duration, delay: o.delay || 0, easing: o.easing, props: [...new Set(frames.flatMap((k) => Object.keys(k)))].filter((k) => k !== 'offset').sort().join('+') });
    return real.call(this, frames, o);
  };
  const vt = document.startViewTransition.bind(document);
  document.startViewTransition = (cb) => {
    window.__vt++;
    const t = vt(cb);
    // Lúc các hiệu ứng mờ chuyển vừa sẵn sàng: chép lại thời lượng, đường cong (nằm ở khung hình chính vì khai báo trong CSS) và kiểu chuyển.
    t.ready.then(() => {
      window.__fade = { kind: document.documentElement.dataset.vt, events: getComputedStyle(document.documentElement, '::view-transition').pointerEvents,
        list: document.getAnimations().filter((a) => (a.effect.pseudoElement || '').startsWith('::view-transition-'))
          .map((a) => ({ pseudo: a.effect.pseudoElement, dur: a.effect.getTiming().duration, easing: (a.effect.getKeyframes()[0] || {}).easing })) };
    }, () => {});
    return t;
  };
})()`;
const has = (list, cls) => list.filter((a) => a.cls.includes(" " + cls + " "));

export default async (p) => {
  const open = async (url, wait = 1500) => { await p.goto(B + url, wait); await p.eval(RECORD); };
  const take = () => p.eval(`(() => { const r = window.__rec; window.__rec = []; return r; })()`);
  const vts = () => p.eval(`(() => { const n = window.__vt; window.__vt = 0; return n; })()`);
  const nav = (id) => '#nav .nav-item[href="#/' + id + '"]';

  await p.size(1440, 900);
  await p.goto(B + "#/", 2500);
  await p.eval(`localStorage.setItem('tdtt-theme', 'light'); localStorage.setItem('tdtt-motion', 'full')`);
  // Dữ liệu mẫu trên máy chủ thử: hai ngày đầu đã xong, nên buổi hôm nay là Ngày 3.
  await p.eval(`import('/static/js/store.js').then((m) => { const d = new Date().toISOString().slice(0, 10); m.patchDay(1, { theory: true, done: d }); m.patchDay(2, { theory: true, done: d }); })`);
  await p.sleep(300);
  await open("?m=1#/plan", 2000);

  // ---- Đổi trang: mờ chuyển 140ms khi bấm bằng con trỏ ----
  await p.mouseClick(nav(""));
  await p.sleep(900);
  const fade = await p.eval(`window.__fade`);
  let st = await p.eval(`location.hash`);
  assert((await vts()) === 1 && fade.kind === "page" && st === "#/", "bấm mục trên thanh bên: trang đổi bằng một lần mờ chuyển");
  assert(fade.list.length >= 3 && fade.list.every((x) => x.dur === 140 && x.easing === EASE_OUT) && fade.events === "none", "mờ chuyển dài 140ms, đường cong ease-out mạnh, không chặn thao tác trong lúc chuyển");

  // ---- Trang Hôm nay (kiểu dòng lệnh): không có hiệu ứng vẽ đường chạy ----
  let a = await take();
  assert(a.filter((x) => x.cls.includes(" stop ") || x.cls.includes(" stop-dot ")).length === 0, "trang Hôm nay mới không còn hiệu ứng vẽ đường chạy");
  await p.mouseClick(nav("plan"));
  await p.sleep(300);
  await p.mouseClick(nav(""));
  await p.sleep(300);
  a = await take();
  assert((await vts()) === 2, "đi qua lại hai trang bằng con trỏ: mỗi lần một lần mờ chuyển");

  // ---- Thao tác bằng phím: đổi trang tức thì ----
  await p.eval(`document.querySelector(${JSON.stringify(nav("plan"))}).focus()`);
  await p.key("Enter");
  await p.sleep(100);
  st = await p.eval(`location.hash`);
  assert(st === "#/plan" && (await vts()) === 0, "nhấn Enter trên mục điều hướng: trang đổi ngay, không mờ chuyển");

  // ---- Tab của buổi học: gạch chân trượt sang tab mới ----
  await open("?m=2#/day/3/theory");
  const ink0 = await p.eval(`(() => { const el = document.querySelector('.tab-ink'); return { n: document.querySelectorAll('.tab-ink').length, h: el.getBoundingClientRect().height, color: getComputedStyle(el).backgroundColor }; })()`);
  assert(ink0.n === 1 && ink0.h === 2 && ink0.color === "rgb(255, 212, 59)", "tab đang mở có một vạch vàng dày 2px ở mép trên (tab tệp kiểu IDE)");
  await p.mouseClick(".tabs .tab", 1);
  await p.sleep(350);
  a = has(await take(), "tab-ink");
  assert(a.length === 1 && a[0].dur === 220 && a[0].easing === EASE_IN_OUT && a[0].props === "transform", "bấm tab khác: gạch chân trượt 220ms, đường cong ease-in-out (vật di chuyển trên màn hình)");
  await p.eval(`document.querySelectorAll('.tabs .tab')[0].focus()`);
  await p.key("Enter");
  await p.sleep(100);
  a = await take();
  assert(a.length === 0 && (await p.eval(`location.hash`)) === "#/day/3/theory", "đổi tab bằng phím: gạch chân nhảy ngay sang tab mới" + (a.length ? " → " + JSON.stringify(a) : ""));

  // ---- Trắc nghiệm: phản hồi sau khi chấm một câu ----
  await open("?m=3#/day/3/quiz");
  await p.mouseClick(".q-card .opt", 0);
  await p.mouseClick(".q-actions .btn.primary");
  a = await take();
  const ex = has(a, "explain");
  const mark = has(a, "opt-mark");
  assert(ex.length === 1 && ex[0].dur === 220 && ex[0].delay === 60 && ex[0].easing === EASE_OUT && ex[0].props === "opacity+transform", "bấm Kiểm tra: phần giải thích hiện lên 220ms, trễ 60ms sau dấu chấm");
  assert(mark.length >= 1 && mark.every((x) => x.delay === 0 && x.dur <= 160), "dấu tích / dấu sai hiện trước, trong " + mark.map((x) => x.dur).join("/") + "ms");
  await p.sleep(350);
  await p.key("Enter");   // sang câu kế
  await p.key("1");
  await p.key("Enter");
  await p.sleep(60);
  a = await take();
  st = await p.eval(`({ explain: !!document.querySelector('.explain'), num: document.querySelector('.q-num').textContent })`);
  assert(st.explain && st.num.startsWith("Câu 2/") && a.length === 0, "trả lời bằng phím: kết quả và giải thích hiện ngay, không hiệu ứng");
  // Kiểm tra nhanh dưới mục lý thuyết dùng chung một kiểu phản hồi.
  await open("?m=3b#/day/3/theory");
  await p.mouseClick(".qc-item .opt", 0);
  a = await take();
  assert(has(a, "explain").length === 1 && has(a, "opt-mark").length >= 1, "kiểm tra nhanh trong lý thuyết: cùng kiểu phản hồi");

  // ---- Chấm bài code ----
  const typeCode = (lines) => p.eval(`(() => { const ta = document.querySelector('.ed-input'); ta.value = ${JSON.stringify(lines)}.join(String.fromCharCode(10)); ta.dispatchEvent(new Event('input')); })()`);
  const waitGrade = () => p.eval(`(async () => { for (let i = 0; i < 100 && !document.querySelector('.grade-head'); i++) await new Promise((r) => setTimeout(r, 30)); return !!document.querySelector('.grade-head'); })()`);
  await open("?m=4#/rong/4");
  await typeCode(["n = int(input())", "print(n)", ""]);
  await p.eval(`(() => { const label = document.querySelector('.ex-bar .btn.primary .btn-label'); window.__labels = [];
    new MutationObserver(() => window.__labels.push(label.textContent + '|' + label.parentElement.getAttribute('aria-busy'))).observe(label, { childList: true, characterData: true, subtree: true }); })()`);
  await p.mouseClick(".ex-bar .btn.primary");
  assert(await waitGrade(), "bấm Chấm bài: có kết quả");
  const clickable = await p.eval(`(() => { const t = document.querySelectorAll('.grade-result > .test')[4]; const was = t.open; t.querySelector('summary').click(); return t.open !== was; })()`);
  a = await take();
  const head = has(a, "grade-head");
  const rows = has(a, "test").sort((x, y) => x.delay - y.delay);
  const gaps = rows.slice(1).map((x, i) => x.delay - rows[i].delay);
  const fill = a.filter((x) => x.tag === "i" && x.up.includes(" bar "));
  const labels = await p.eval(`({ seen: window.__labels, now: document.querySelector('.ex-bar .btn.primary').textContent, busy: document.querySelector('.ex-bar .btn.primary').getAttribute('aria-busy') })`);
  assert(labels.seen[0] === "Đang chấm…|true" && labels.now === "Chấm bài" && labels.busy === "false", "trong lúc chờ, nút tự ghi \"Đang chấm…\" rồi trở lại như cũ");
  assert(head.length === 1 && head[0].dur === 220 && head[0].delay === 0 && fill.length === 1 && fill[0].dur === 320 && fill[0].props === "transform", "dòng tổng kết đi trước (220ms), vạch tỉ lệ dài ra trong 320ms");
  assert(rows.length === 5 && rows[0].delay === 60 && rows.every((x) => x.dur === 160 && x.props === "opacity+transform") && rows[rows.length - 1].delay <= 300, "năm ca thử theo sau, ca cuối bắt đầu ở " + rows[rows.length - 1].delay + "ms");
  assert(gaps.every((g, i) => g > 0 && (i === 0 || g < gaps[i - 1])), "khoảng cách giữa các ca ngắn dần, không đều như máy đếm nhịp: " + gaps.join(", ") + "ms");
  assert(clickable, "ca thử cuối bấm được ngay trong lúc hiệu ứng còn chạy");
  await p.sleep(400);
  await take();
  await p.eval(`document.querySelector('.ed-input').focus()`);
  await p.key("Enter", CTRL_SHIFT);
  await p.sleep(80);
  assert(await waitGrade(), "chấm bằng Ctrl+Shift+Enter: có kết quả");
  await p.sleep(80);
  a = await take();
  assert(a.length === 0, "chấm bằng phím tắt: kết quả hiện ngay, không hiệu ứng");

  // Đạt lần đầu: nhãn "Đã đạt" nở ra, lối sang bài kế tiếp hiện dần (kể cả khi chấm bằng phím tắt).
  await open("?m=5#/rong/1");
  await p.eval(`import('/static/js/store.js').then((m) => { const ta = document.querySelector('.ed-input'); ta.value = m.S.content.rong.problems[0].solution; ta.dispatchEvent(new Event('input')); ta.focus(); })`);
  await p.key("Enter", CTRL_SHIFT);
  await p.sleep(80);
  assert(await waitGrade(), "chấm đáp án mẫu của bài 1");
  await p.sleep(150);
  a = await take();
  const badge = a.filter((x) => x.cls.includes(" chip ") && x.cls.includes(" ok "));
  assert(badge.length === 1 && badge[0].dur === 220 && has(a, "rong-next").length === 1 && has(a, "test").length === 0, "đạt lần đầu: nhãn Đã đạt nở ra 220ms và lối sang bài kế hiện dần; các ca thử vẫn tức thì vì chấm bằng phím");

  // ---- Hoàn thành buổi học ----
  await open("?m=6#/day/3/done");
  await p.mouseClick(".tab-body .btn.primary");
  await p.sleep(150);   // quá mốc 50ms mà thanh bên tự vẽ lại: hiệu ứng trên ngọn lửa phải còn nguyên
  a = await take();
  st = await p.eval(`({ at: document.querySelector('.route.mini .stop.at').className, cur: document.querySelector('.route.mini .stop.cur a').getAttribute('href'),
    flame: document.querySelector('#side-streak .icon').getAnimations().length })`);
  const stops = a.filter((x) => x.cls.includes(" stop-dot "));
  const slide = stops.find((x) => x.props === "transform");
  const filled = stops.find((x) => x.props === "opacity+transform");
  const flame = a.filter((x) => x.tag === "svg" && x.up.includes(" side-streak "));
  assert((await vts()) === 0 && st.at.includes("done") && st.cur === "#/day/4", "đánh dấu hoàn thành: trang vẽ lại tại chỗ (không mờ chuyển), mốc hôm nay sang Ngày 4");
  assert(filled && filled.dur === 220 && slide && slide.dur === 320 && slide.easing === EASE_IN_OUT, "trạm vừa xong được tô đầy (220ms), mốc vàng trượt sang trạm kế (320ms, ease-in-out)");
  assert(flame.length === 1 && flame[0].delay === 220 && flame[0].dur === 320 && st.flame === 1, "ngọn lửa chuỗi ngày bật một nhịp sau đó (trễ 220ms) và không bị thanh bên vẽ lại cắt ngang");
  await p.sleep(700);

  // ---- Đổi nền ----
  await vts();
  await p.mouseClick("#theme-btn");
  await p.sleep(450);
  const tfade = await p.eval(`window.__fade`);
  st = await p.eval(`document.documentElement.dataset.theme`);
  assert((await vts()) === 1 && tfade.kind === "theme" && st === "dark" && tfade.list.length >= 3 && tfade.list.every((x) => x.dur === 220), "đổi nền bằng con trỏ: cả trang mờ chuyển trong 220ms");
  await p.eval(`document.getElementById('theme-btn').focus()`);
  await p.key("Enter");
  await p.sleep(80);
  st = await p.eval(`document.documentElement.dataset.theme`);
  assert((await vts()) === 0 && st === "light", "đổi nền bằng phím: đổi ngay, không mờ chuyển");

  // ---- Điểm thi thử đếm lên ----
  await open("?m=7#/mock/final", 1200);
  await p.clickText(".btn.primary", "Bắt đầu tính giờ");
  await p.sleep(300);
  // Trả lời đúng 12 câu đầu để điểm khác 0 (ghi thẳng vào bài đang làm trên máy chủ thử).
  await p.eval(`import('/static/js/store.js').then((m) => { const run = m.S.progress.mockState.final; run.qids.slice(0, 12).forEach((id) => { run.answers[id] = m.S.questions[id].answer; }); })`);
  await p.clickText(".exam-bar .btn.primary", "Nộp bài");
  await p.sleep(250);
  const counted = await p.eval(`(async () => {
    document.querySelector('.modal .btn.primary').click();
    for (let i = 0; i < 50 && !document.querySelector('.score-big'); i++) await new Promise((r) => setTimeout(r, 10));
    const el = document.querySelector('.score-big');
    const seen = [el.textContent];
    for (let i = 0; i < 45; i++) { await new Promise((r) => setTimeout(r, 20)); if (seen[seen.length - 1] !== el.textContent) seen.push(el.textContent); }
    const m = await import('/static/js/store.js');
    const run = m.S.progress.mocks[m.S.progress.mocks.length - 1];
    return { final: el.textContent, expect: run.score + '/' + run.total, nums: seen.map((t) => parseInt(t, 10)), tab: getComputedStyle(el).fontVariantNumeric };
  })()`);
  // Lấy mẫu mỗi 20ms nên có thể lỡ vài khung hình đầu: chỉ đòi dãy số bắt đầu thấp, chỉ tăng, và dừng đúng điểm thật.
  const rising = counted.nums.every((v, i) => i === 0 || v > counted.nums[i - 1]);
  assert(counted.final === counted.expect && counted.final.startsWith("12/") && counted.nums[0] <= 5 && rising && counted.nums.length >= 5 && counted.tab === "tabular-nums",
    "kết quả thi thử: điểm đếm lên qua " + counted.nums.length + " bước (" + counted.nums.join(", ") + ") và dừng đúng ở " + counted.final + ", chữ số đều cột nên không giật");

  // ---- Bảng chọn mức chuyển động ----
  await open("?m=8#/plan");
  const btn = await p.eval(`({ label: document.getElementById('prefs-btn').getAttribute('aria-label'), popup: document.getElementById('prefs-btn').getAttribute('aria-haspopup') })`);
  assert(btn.label === "Mức chuyển động" && btn.popup === "dialog", "chân thanh bên có nút Mức chuyển động");
  await p.mouseClick("#prefs-btn");
  await p.sleep(220);
  const grow = has(await take(), "pop");
  const pop = await p.eval(`(() => { const el = document.querySelector('.pop'); const r = el.getBoundingClientRect(); const b = document.getElementById('prefs-btn').getBoundingClientRect();
    return { items: [...el.querySelectorAll('[role=radio]')].map((x) => x.querySelector('b').textContent + ':' + x.getAttribute('aria-checked')).join(' '),
      above: r.bottom <= b.top, origin: getComputedStyle(el).transformOrigin, h: r.height, cx: b.left + b.width / 2 - r.left, expanded: document.getElementById('prefs-btn').getAttribute('aria-expanded'),
      note: el.querySelector('[role=radio] .small').textContent, over: document.documentElement.scrollWidth - document.documentElement.clientWidth }; })()`);
  assert(pop.items === "Theo máy:false Đầy đủ:true Giảm:false Tắt:false" && pop.above && pop.expanded === "true" && pop.note.includes("hiện là đầy đủ") && pop.over <= 0, "bảng chọn mở phía trên nút, có bốn mức, đang bật Đầy đủ");
  const [ox, oy] = pop.origin.split(" ").map(parseFloat);
  assert(grow.length === 1 && grow[0].dur === 160 && grow[0].props === "opacity+transform" && Math.abs(ox - pop.cx) < 1 && Math.abs(oy - pop.h) < 1, "bảng nở ra từ đúng chỗ nút bấm trong 160ms" + (grow.length === 1 ? "" : " → " + JSON.stringify(grow) + " " + pop.origin + " / " + pop.h));
  await p.mouseClick(".pop [role=radio]", 3);
  st = await p.eval(`({ level: document.documentElement.dataset.motion, saved: localStorage.getItem('tdtt-motion'), open: !!document.querySelector('.pop'),
    checked: document.querySelector('.pop [aria-checked=true] b').textContent })`);
  assert(st.level === "off" && st.saved === "off" && st.open && st.checked === "Tắt", "chọn Tắt: áp dụng ngay và được lưu, bảng vẫn mở để so sánh");
  // Mức Tắt: không còn hiệu ứng nào, kể cả khi bấm bằng con trỏ.
  await vts(); await take();
  await p.mouseClick(nav("review"));
  await p.sleep(80);
  st = await p.eval(`({ hash: location.hash, running: document.getAnimations().length, pop: !!document.querySelector('.pop') })`);
  a = await take();
  assert(st.hash === "#/review" && (await vts()) === 0 && a.length === 0 && st.running === 0 && !st.pop, "mức Tắt: đổi trang không mờ chuyển, không có chuyển động nào chạy");
  // Mở bằng phím: tiêu điểm vào lựa chọn đang bật; mũi tên đổi mức; Escape đóng ngay và trả tiêu điểm về nút.
  await p.eval(`document.getElementById('prefs-btn').focus()`);
  await p.key("Enter");
  await p.sleep(80);
  st = await p.eval(`document.activeElement.querySelector('b')?.textContent`);
  assert(st === "Tắt" && (await take()).length === 0, "mở bảng bằng phím: hiện ngay, tiêu điểm nằm ở mức đang bật");
  await p.key("ArrowUp");
  st = await p.eval(`({ level: document.documentElement.dataset.motion, focus: document.activeElement.querySelector('b')?.textContent, tab: [...document.querySelectorAll('.pop [role=radio]')].map((x) => x.tabIndex).join(',') })`);
  assert(st.level === "reduce" && st.focus === "Giảm" && st.tab === "-1,-1,0,-1", "phím mũi tên lên: chuyển sang Giảm");
  await p.key("Escape");
  st = await p.eval(`({ open: !!document.querySelector('.pop'), focus: document.activeElement.id })`);
  assert(!st.open && st.focus === "prefs-btn", "Escape: bảng đóng ngay, tiêu điểm về lại nút");

  // Mức Giảm: vẫn mờ chuyển (chỉ đổi độ mờ), bỏ mọi dịch chuyển.
  await vts();
  await p.mouseClick(nav("plan"));
  await p.sleep(300);
  assert((await vts()) === 1, "mức Giảm: đổi trang vẫn mờ chuyển (chỉ đổi độ mờ)");
  await open("?m=9#/day/4/theory");
  await p.mouseClick(".tabs .tab", 1);
  await p.sleep(350);
  a = await take();
  assert(has(a, "tab-ink").length === 0, "mức Giảm: gạch chân của tab không trượt");
  await p.mouseClick(".q-card .opt", 0);
  await p.mouseClick(".q-actions .btn.primary");
  a = await take();
  const calm = has(a, "explain");
  assert(calm.length === 1 && calm[0].delay === 0 && a.every((x) => x.props === "opacity"), "mức Giảm: phần giải thích chỉ mờ dần, không trễ; không hiệu ứng nào dùng tới dịch chuyển");

  // "Theo máy": bỏ lựa chọn đã lưu, theo cài đặt của hệ điều hành.
  await p.sleep(300);
  await p.mouseClick("#prefs-btn");
  await p.sleep(150);
  await p.mouseClick(".pop [role=radio]", 0);
  await p.media({ "prefers-reduced-motion": "reduce" });
  await p.sleep(120);
  const os1 = await p.eval(`({ saved: localStorage.getItem('tdtt-motion'), level: document.documentElement.dataset.motion })`);
  await p.media({ "prefers-reduced-motion": "no-preference" });
  await p.sleep(120);
  const os2 = await p.eval(`document.documentElement.dataset.motion`);
  assert(os1.saved === null && os1.level === "reduce" && os2 === "full", "chọn Theo máy: không lưu mức riêng, trang đổi theo cài đặt giảm chuyển động của hệ điều hành");
  await take();
  await p.mouseAt(800, 300);
  await p.sleep(300);
  const out = has(await take(), "pop");
  assert(!(await p.eval(`!!document.querySelector('.pop')`)) && out.length === 1 && out[0].dur === 120, "bấm ra ngoài: bảng đóng, rời đi nhanh hơn lúc xuất hiện (120ms so với 160ms)");

  // Màn hình hẹp: lựa chọn nằm trong bảng "Thêm".
  await p.size(390, 844);
  await open("?m=10#/plan", 1200);
  await p.click(".nav-more");
  await p.sleep(450);
  const sheet = await p.eval(`(() => { const items = [...document.querySelectorAll('.sheet .choice.compact [role=radio]')];
    return { n: items.length, h: Math.min(...items.map((x) => x.getBoundingClientRect().height)), over: document.documentElement.scrollWidth - document.documentElement.clientWidth }; })()`);
  await p.clickText(".sheet .choice [role=radio]", "Giảm");
  st = await p.eval(`({ level: document.documentElement.dataset.motion, checked: document.querySelector('.sheet [aria-checked=true]').textContent })`);
  assert(sheet.n === 4 && sheet.h >= 40 && sheet.over <= 0 && st.level === "reduce" && st.checked === "Giảm", "di động: bảng Thêm có hàng chọn mức chuyển động, nút cao " + Math.round(sheet.h) + "px");
  await p.eval(`localStorage.setItem('tdtt-motion', 'full')`);

  const errors = p.logs.filter((l) => /error|exception|abort/i.test(l));
  assert(errors.length === 0, "không có lỗi trong bảng điều khiển" + (errors.length ? ": " + errors.slice(0, 3).join(" | ") : ""));
};
