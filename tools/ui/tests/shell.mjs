// Khung trang kiểu IDE và thành phần dùng chung: thanh biểu tượng, cây lộ trình, thanh trạng thái, thu gọn,
// thanh tab màn hình hẹp và bảng "Thêm",
// thông báo xếp chồng, hộp thoại, mục gập, bảng Pomodoro, thanh tiến độ, mức chuyển động.
//   node tools/ui/run.mjs tools/ui/tests/shell.mjs

const B = process.env.BASE;
const assert = (cond, msg) => { if (!cond) throw new Error("ASSERT: " + msg); console.log("  ok:", msg); };

export default async (p) => {
  await p.size(1440, 900);
  await p.goto(B + "#/", 2500);
  await p.eval("localStorage.setItem('tdtt-theme','light'); localStorage.setItem('tdtt-motion','full'); localStorage.removeItem('tdtt-side'); localStorage.removeItem('tdtt-pomo')");
  const html = await p.eval(`fetch(${JSON.stringify(B)}).then(r => r.text())`);
  assert(html.includes('class="sk sk-title"') && html.includes("Đang tải nội dung…"), "trang có khung xương hiện trong lúc tải");
  await p.goto(B + "?t=1#/", 2000);

  // ---- Thanh biểu tượng, cây lộ trình, thanh trạng thái ----
  const nav = await p.eval(`(() => {
    const vis = (e) => e.getClientRects().length > 0;
    const items = [...document.querySelectorAll('#nav .nav-item')];
    const hs = items.filter(vis).map(e => Math.round(e.getBoundingClientRect().height));
    const tree = document.getElementById('tree');
    return { groups: document.querySelectorAll('#nav .nav-group').length,
      shown: items.filter(vis).map(e => e.textContent.trim()), titles: items.filter(vis).every(e => e.title && e.getAttribute('aria-label') !== '' ),
      labelsVisible: [...document.querySelectorAll('#nav .nav-label')].filter(e => e.getBoundingClientRect().width > 2).length,
      moreShown: vis(document.querySelector('.nav-more')),
      on: document.querySelector('#nav .nav-item.on').textContent.trim(), sameHeight: new Set(hs).size === 1,
      act: document.querySelector('.act').getBoundingClientRect().width, side: document.querySelector('.side').getBoundingClientRect().width,
      treeDays: tree.querySelectorAll('.tree-item').length, treeCur: tree.querySelectorAll('.tree-item.cur').length, treeHead: !!tree.querySelector('.tree-tag.head'),
      status: document.getElementById('statusbar').textContent, statusFixed: getComputedStyle(document.getElementById('statusbar')).position,
      skip: !!document.getElementById('skip-btn'), theme: document.getElementById('theme-btn').getAttribute('aria-label'), sideBtn: document.getElementById('side-btn').getAttribute('aria-label') }; })()`);
  assert(nav.groups === 3 && nav.shown.length === 9 && !nav.moreShown && nav.on.startsWith("Hôm nay") && nav.sameHeight,
    "thanh biểu tượng: ba nhóm, đủ 9 mục, không có nút Thêm, các mục cao bằng nhau");
  assert(nav.labelsVisible === 0 && nav.titles, "chỉ hiện biểu tượng; tên mục nằm trong title và cho trình đọc màn hình");
  assert(nav.act === 56 && nav.side === 56 + 264, "thanh biểu tượng 56px, cây lộ trình 264px (" + nav.side + ")");
  assert(nav.treeDays === 28 && nav.treeHead, "cây lộ trình có đủ 28 ngày và nhãn hôm nay (" + nav.treeCur + " ngày hiện tại)");
  assert(nav.statusFixed === "fixed" && /Python/.test(nav.status), "thanh trạng thái cố định dưới đáy: " + nav.status.replace(/\s+/g, " ").trim());
  assert(nav.skip && nav.theme === "Đổi sang nền tối" && nav.sideBtn === "Ẩn cây lộ trình", "nút chỉ có biểu tượng đều có nhãn: " + nav.theme + " / " + nav.sideBtn);

  await p.click("#side-btn");
  let mini = await p.eval(`({ side: document.querySelector('.side').getBoundingClientRect().width, attr: document.documentElement.dataset.side,
    tree: document.getElementById('tree').getClientRects().length, title: document.querySelector('#nav .nav-item').title,
    saved: localStorage.getItem('tdtt-side'), pressed: document.getElementById('side-btn').getAttribute('aria-pressed') })`);
  assert(mini.side === 56 && mini.attr === "mini" && mini.tree === 0 && mini.title === "Hôm nay" && mini.pressed === "true", "thu gọn: ẩn cây lộ trình, còn thanh biểu tượng 56px");
  await p.goto(B + "?t=2#/rong/4", 1500);
  mini = await p.eval(`({ attr: document.documentElement.dataset.side, side: document.querySelector('.side').getBoundingClientRect().width })`);
  assert(mini.attr === "mini" && mini.side === 56, "tải lại trang vẫn giữ trạng thái thu gọn");
  await p.click("#side-btn");
  assert(await p.eval(`document.documentElement.dataset.side === 'full' && localStorage.getItem('tdtt-side') === 'full'`), "bấm lần nữa: hiện lại cây lộ trình");
  await p.goto(B + "?t=2b#/day/2/theory", 1500);
  const at = await p.eval(`({ at: [...document.querySelectorAll('#tree .tree-item.at')].map(e => e.getAttribute('href')), cur: document.querySelector('#tree .tree-item.at').getAttribute('aria-current') })`);
  assert(at.at.join() === "#/day/2" && at.cur === "page", "cây lộ trình đánh dấu ngày đang xem");

  await p.click("#theme-btn");
  assert(await p.eval(`document.documentElement.dataset.theme === 'dark' && document.getElementById('theme-btn').getAttribute('aria-label') === 'Đổi sang nền sáng'`), "nút đổi nền: sang tối, nhãn đổi theo");
  await p.click("#theme-btn");

  // ---- Thông báo ----
  await p.goto(B + "?t=3#/plan", 1500);
  const t1 = await p.eval(`import('/static/js/util.js').then(async (u) => {
    u.toast('một'); u.toast('hai', 'ok'); u.toast('ba', 'bad'); u.toast('bốn', 'ok');
    const els = [...document.querySelectorAll('#toast .toast')];
    return { n: els.length, texts: els.map(e => e.textContent), kinds: els.map(e => e.className), icons: els.map(e => !!e.querySelector('svg')),
      live: document.getElementById('toast').getAttribute('aria-live'), dur: getComputedStyle(els[0]).transitionDuration }; })`);
  assert(t1.n === 3 && t1.texts.join(",") === "hai,ba,bốn", "thông báo xếp chồng, tối đa 3 cái, cũ nhất bị thay: " + t1.texts.join(", "));
  assert(t1.icons.every(Boolean) && t1.kinds[1].includes("bad") && t1.live === "polite" && t1.dur.includes("0.32s"), "thông báo có biểu tượng, vùng aria-live, thời lượng theo token (" + t1.dur + ")");
  await p.sleep(3900);
  let left = await p.eval(`[...document.querySelectorAll('#toast .toast')].map(e => e.textContent)`);
  assert(left.join(",") === "ba", "thông báo thường tự tắt sau 3,2 giây, thông báo lỗi ở lại lâu hơn (còn: " + left.join(", ") + ")");
  await p.sleep(2200);
  // Trang đang ẩn: không đếm giờ, thông báo chờ người học quay lại
  await p.eval(`(() => { let hidden = true; Object.defineProperty(document, 'hidden', { configurable: true, get: () => hidden });
    window.__show = () => { hidden = false; document.dispatchEvent(new Event('visibilitychange')); }; })()`);
  await p.eval(`import('/static/js/util.js').then(u => u.toast('chờ bạn', 'ok'))`);
  await p.sleep(3800);
  assert(await p.eval(`document.querySelectorAll('#toast .toast').length === 1`), "trang đang ẩn: thông báo không tự tắt");
  await p.eval("window.__show()");
  await p.sleep(3900);
  assert(await p.eval(`document.querySelectorAll('#toast .toast').length === 0`), "quay lại trang: thông báo tắt sau đúng thời gian");

  // ---- Hộp thoại ----
  await p.goto(B + "?t=4#/plan", 1500);
  const m1 = await p.eval(`import('/static/js/util.js').then(async (u) => {
    const opener = document.querySelector('#nav .nav-item'); opener.focus();
    window.__leaked = 0; document.addEventListener('keydown', () => { window.__leaked++; });
    window.__answer = 'chưa'; u.confirmBox({ title: 'Thử hộp thoại', body: 'Nội dung', okText: 'Được' }).then(v => { window.__answer = v; });
    const d = document.querySelector('.modal');
    return { role: d.getAttribute('role'), labelled: document.getElementById(d.getAttribute('aria-labelledby')).textContent, focus: document.activeElement.textContent,
      backDur: getComputedStyle(document.querySelector('.modal-back')).transitionDuration }; })`);
  assert(m1.role === "dialog" && m1.labelled === "Thử hộp thoại" && m1.focus === "Được" && m1.backDur.includes("0.22s"), "hộp thoại: có tiêu đề gắn nhãn, tiêu điểm vào nút chính, nền mờ dần theo token");
  await p.key("Tab");
  const f1 = await p.eval("document.activeElement.textContent");
  await p.key("Tab");
  const f2 = await p.eval("document.activeElement.textContent");
  assert(f1 === "Huỷ" && f2 === "Được", "phím Tab chỉ đi vòng trong hộp thoại (" + f1 + " → " + f2 + ")");
  await p.key("Escape");
  await p.sleep(100);
  const m2 = await p.eval(`({ gone: !document.querySelector('.modal-back'), answer: window.__answer, leaked: window.__leaked, focusBack: document.activeElement === document.querySelector('#nav .nav-item') || document.activeElement.classList.contains('nav-item') })`);
  assert(m2.gone && m2.answer === false && m2.leaked === 0, "Escape đóng tức thì, trả lời Huỷ, phím không lọt xuống trang");

  // ---- Mục gập ----
  await p.goto(B + "?t=5#/rong/4", 1500);
  await p.eval(`(() => { const d = document.createElement('details'); d.id = 'probe'; d.innerHTML = '<summary>Thử</summary><p>Nội dung</p>'; document.querySelector('.page').appendChild(d); })()`);
  const d1 = await p.eval(`(() => { const d = document.getElementById('probe'); const cs = getComputedStyle(d, '::details-content');
    return { props: cs.transitionProperty, dur: cs.transitionDuration, marker: getComputedStyle(d.querySelector('summary'), '::after').width }; })()`);
  assert(d1.props.includes("block-size") && d1.props.includes("opacity") && d1.dur.includes("0.22s"), "mục gập: chiều cao và độ mờ chuyển trong 220ms (" + d1.props + ")");
  // Kéo dài hiệu ứng lên 3 giây để đo: đang chuyển thì độ mờ của phần nội dung nằm giữa 0 và 1.
  const probe = `(() => { const d = document.getElementById('probe'); return { open: d.open, opacity: Number(getComputedStyle(d, '::details-content').opacity) }; })()`;
  await p.eval("document.documentElement.style.setProperty('--dur-base', '3000ms'); document.querySelector('#probe summary').focus()");
  await p.key("Enter");
  const d2 = await p.eval(probe);
  assert(d2.open && d2.opacity === 1, "mở mục gập bằng phím: tức thì, không chạy hiệu ứng");
  await p.mouseClick("#probe summary");
  await p.sleep(120);
  const d3 = await p.eval(probe);
  assert(!d3.open && d3.opacity > 0 && d3.opacity < 1, "đóng mục gập bằng chuột: nội dung mờ dần (độ mờ đang là " + d3.opacity.toFixed(2) + ")");
  await p.eval("document.documentElement.style.removeProperty('--dur-base')");

  // ---- Bảng Pomodoro ----
  await p.mouseClick(".pomo-main");
  const p1 = await p.eval(`(() => { const el = document.querySelector('.pomo-panel'); const a = el && el.getAnimations()[0];
    return { open: !!el, anim: !!a, dur: a && a.effect.getTiming().duration, origin: el && getComputedStyle(el).transformOrigin, w: el && el.offsetWidth }; })()`);
  assert(p1.open && p1.anim && p1.dur === 160, "bấm chuột mở bảng Pomodoro: nở ra trong 160ms");
  assert(p1.origin === p1.w + "px 0px", "bảng nở từ góc trên bên phải, nơi có nút (" + p1.origin + ")");
  await p.sleep(250);
  await p.mouseAt(400, 500);
  const p2 = await p.eval(`(() => { const el = document.querySelector('.pomo-panel'); return { leaving: !!el && el.classList.contains('leaving') }; })()`);
  await p.sleep(250);
  assert(p2.leaving && await p.eval("!document.querySelector('.pomo-panel')"), "bấm ra ngoài: bảng mờ đi rồi được gỡ");
  await p.click(".pomo-main");   // click() không phải chuột thật: coi như dùng bàn phím
  assert(await p.eval(`(() => { const el = document.querySelector('.pomo-panel'); return !!el && el.getAnimations().length === 0; })()`), "mở bảng bằng bàn phím: tức thì, không hiệu ứng");
  await p.key("Escape");
  assert(await p.eval("!document.querySelector('.pomo-panel')"), "Escape đóng bảng tức thì");

  // ---- Thanh tiến độ và phản hồi khi nhấn ----
  await p.goto(B + "?t=6#/plan", 1500);
  const b1 = await p.eval(`(() => { const i = document.querySelector('.bar i'); const cs = getComputedStyle(i); const btn = document.createElement('button'); btn.className = 'btn'; document.body.appendChild(btn);
    const bt = getComputedStyle(btn); const r = { tf: i.style.transform, prop: cs.transitionProperty, width: i.style.width, press: bt.transitionProperty.split(', ')[0] + ' ' + bt.transitionDuration.split(', ')[0] }; btn.remove(); return r; })()`);
  assert(b1.tf.startsWith("scaleX(") && b1.prop === "transform" && !b1.width, "thanh tiến độ dài ra bằng transform, không đổi width (" + b1.tf + ")");
  assert(b1.press === "transform 0.12s", "nút lún khi nhấn trong 120ms (" + b1.press + ")");

  // ---- Mức chuyển động ----
  await p.eval("localStorage.setItem('tdtt-motion','reduce')");
  await p.goto(B + "?t=7#/rong/4", 1500);
  const r1 = await p.eval(`(() => { const d = document.createElement('details'); d.innerHTML = '<summary>x</summary><p>y</p>'; document.querySelector('.page').appendChild(d);
    return { level: document.documentElement.dataset.motion, props: getComputedStyle(d, '::details-content').transitionProperty }; })()`);
  assert(r1.level === "reduce" && !r1.props.includes("block-size") && r1.props.includes("opacity"), "mức nhẹ: mục gập chỉ đổi độ mờ, không đổi chiều cao (" + r1.props + ")");
  await p.eval("localStorage.setItem('tdtt-motion','off')");
  await p.goto(B + "?t=8#/rong/4", 1500);
  const o1 = await p.eval(`(() => { const b = document.querySelector('.btn'); return { level: document.documentElement.dataset.motion, dur: getComputedStyle(b).transitionDuration, anim: getComputedStyle(document.querySelector('.pomo-dot')).animationName }; })()`);
  assert(o1.level === "off" && /^0s(, 0s)*$/.test(o1.dur) && o1.anim === "none", "mức tắt: không còn chuyển động nào (" + o1.dur + ")");
  await p.eval("localStorage.setItem('tdtt-motion','full')");

  // ---- Màn hình hẹp: thanh tab dưới đáy và bảng Thêm ----
  await p.size(390, 844);
  await p.goto(B + "?t=9#/practice", 1800);
  const mob = await p.eval(`(() => { const vis = (e) => e.getClientRects().length > 0; const side = document.querySelector('.side').getBoundingClientRect(); const pomo = document.querySelector('.pomo').getBoundingClientRect();
    const items = [...document.querySelectorAll('#nav .nav-item')].filter(vis);
    return { labels: items.map(e => e.querySelector('.nav-label').textContent), bottom: Math.round(side.bottom), top: Math.round(side.top), fixed: getComputedStyle(document.querySelector('.side')).position,
      over: document.documentElement.scrollWidth - document.documentElement.clientWidth, overlap: !(side.right <= pomo.left || side.left >= pomo.right || side.bottom <= pomo.top || side.top >= pomo.bottom),
      moreOn: document.querySelector('.nav-more').classList.contains('on'), minH: Math.min(...items.map(e => e.getBoundingClientRect().height)),
      pad: parseFloat(getComputedStyle(document.querySelector('.page')).paddingBottom), brand: vis(document.querySelector('.brand')) }; })()`);
  assert(mob.fixed === "fixed" && mob.bottom === 844 && mob.labels.join("|") === "Hôm nay|Lộ trình|Ôn câu sai|Luyện rồng|Thêm", "màn hình hẹp: thanh tab cố định dưới đáy với " + mob.labels.join(", "));
  assert(mob.over <= 0 && !mob.overlap && mob.minH >= 48 && mob.pad >= 844 - mob.top, "không tràn ngang, không đè Pomodoro, vùng bấm ≥ 48px, nội dung không bị thanh tab che");
  assert(mob.moreOn, "đang ở mục nằm trong Thêm (Luyện theo chủ đề): nút Thêm sáng lên");
  await p.mouseClick(".nav-more");
  await p.sleep(450);
  const sh = await p.eval(`(() => { const s = document.querySelector('.sheet'); if (!s) return null; const r = s.getBoundingClientRect();
    return { items: [...s.querySelectorAll('.sheet-list .nav-item')].map(e => e.textContent.trim()), on: s.querySelector('.nav-item.on').textContent.trim(), bottom: Math.round(r.bottom),
      theme: s.querySelector('.sheet-foot .nav-item').textContent.trim(), expanded: document.querySelector('.nav-more').getAttribute('aria-expanded'), ease: getComputedStyle(s).transitionTimingFunction }; })()`);
  assert(sh && sh.items.join("|") === "Luyện theo chủ đề|Thi thử|Sân chơi code|Thống kê|Tài liệu" && sh.on === "Luyện theo chủ đề" && sh.bottom === 844, "bảng Thêm trượt lên từ đáy với 5 mục còn lại");
  assert(sh.theme === "Đổi sang nền tối" && sh.expanded === "true" && sh.ease.includes("0.32, 0.72"), "bảng Thêm có nút đổi nền, nút Thêm báo đang mở, dùng đường cong của bảng trượt");
  await p.key("Escape");
  assert(await p.eval("!document.querySelector('.sheet')"), "Escape đóng bảng Thêm tức thì");
  await p.mouseClick(".nav-more");
  await p.sleep(400);
  await p.clickText(".sheet .nav-item", "Thống kê");
  await p.sleep(500);
  assert(await p.eval("location.hash === '#/stats' && !document.querySelector('.sheet')"), "chọn một mục trong bảng Thêm: sang trang đó và bảng đóng lại");
  await p.eval("localStorage.removeItem('tdtt-motion'); localStorage.removeItem('tdtt-side')");
};
