// Kiểm thử đồng hồ Pomodoro: chạy/tạm dừng, tiêu đề tab, cài đặt, hết giờ tự chuyển phiên, phiên cũ, di động, phòng thi.
//   UI_FRESH=1 CHROME_FLAGS="--autoplay-policy=no-user-gesture-required" node tools/ui/run.mjs tools/ui/tests/pomodoro.mjs
//   (cần tiến độ trống: kịch bản đếm số phiên trong ngày)
const B = process.env.BASE;
const assert = (cond, msg) => { if (!cond) throw new Error("ASSERT: " + msg); console.log("  ok:", msg); };
const pill = (p) => p.eval(`({ time: document.querySelector('.pomo-time').textContent, label: document.querySelector('.pomo-label').textContent,
  running: document.querySelector('.pomo').classList.contains('running'), mode: document.querySelector('.pomo').dataset.mode, title: document.title,
  shown: getComputedStyle(document.querySelector('.pomo')).display !== 'none' })`);

export default async (p) => {
  await p.size(1280, 900);
  await p.goto(B + "#/", 2000);
  await p.eval("localStorage.removeItem('tdtt-pomo'); localStorage.setItem('tdtt-theme', 'light')");
  await p.goto(B + "?r=0#/", 2000);
  let s = await pill(p);
  assert(s.time === "25:00" && s.label === "Tập trung" && !s.running, "mặc định 25:00 Tập trung, chưa chạy: " + JSON.stringify(s));

  await p.click(".pomo-play");
  await p.sleep(2300);
  s = await pill(p);
  assert(s.running && /^24:5\d$/.test(s.time) && s.title.startsWith(s.time + " Tập trung"), "bấm chạy: đếm ngược và hiện trên tiêu đề tab (" + s.title + ")");

  await p.click(".pomo-main");
  await p.sleep(200);
  const pan = await p.eval(`({ open: !!document.querySelector('.pomo-panel'), big: document.querySelector('.pomo-big').textContent,
    btns: [...document.querySelectorAll('.pomo-actions .btn')].map(b => b.textContent) })`);
  assert(pan.open && pan.btns[0] === "Tạm dừng", "mở bảng điều khiển: " + pan.btns.join(" | "));
  await p.shot("94-pomo-panel", false);
  await p.eval("document.querySelector('.pomo-actions .btn.primary').click()");
  await p.sleep(1200);
  s = await pill(p);
  const t1 = s.time;
  await p.sleep(1200);
  s = await pill(p);
  assert(!s.running && s.time === t1 && s.title.startsWith("Tư duy tính toán"), "tạm dừng: đứng yên, tiêu đề trở lại bình thường");

  // Đổi cài đặt: phiên đang dở giữ nguyên, Đặt lại thì dùng thời lượng mới; cài đặt lưu vào tiến độ
  const set = await p.eval(`(async () => {
    const d = document.querySelector('.pomo-settings'); d.open = true; d.dispatchEvent(new Event('toggle'));
    const inp = document.querySelector('.pomo-field input');
    inp.value = '2'; inp.dispatchEvent(new Event('change'));
    await new Promise(r => setTimeout(r, 100));
    const kept = document.querySelector('.pomo-time').textContent;
    [...document.querySelectorAll('.pomo-actions .btn')].find(b => b.textContent.includes('Đặt lại')).click();
    await new Promise(r => setTimeout(r, 100));
    const { S } = await import('/static/js/store.js');
    await new Promise(r => setTimeout(r, 900));
    const saved = await (await fetch('/api/progress')).json();
    return { kept, after: document.querySelector('.pomo-time').textContent, mem: S.progress.settings.pomo.focus, disk: saved.settings && saved.settings.pomo && saved.settings.pomo.focus,
      stillOpen: !!document.querySelector('.pomo-settings[open]') };
  })()`);
  assert(set.kept === t1 && set.after === "02:00" && set.mem === 2 && set.disk === 2 && set.stillOpen, "cài đặt áp dụng cho phiên mới và được lưu: " + JSON.stringify(set));

  // Preset
  const pre = await p.eval(`(async () => {
    [...document.querySelectorAll('.pomo-presets .pill')].find(b => b.textContent.startsWith('Học sâu')).click();
    await new Promise(r => setTimeout(r, 100));
    return { time: document.querySelector('.pomo-time').textContent, on: document.querySelector('.pomo-presets .pill.on')?.textContent };
  })()`);
  assert(pre.time === "50:00" && pre.on.startsWith("Học sâu"), "chọn mẫu Học sâu 50/10");
  await p.eval(`[...document.querySelectorAll('.pomo-presets .pill')].find(b => b.textContent.startsWith('Cổ điển')).click()`);

  // Hết giờ khi đang mở trang: tính 1 phiên, tự sang nghỉ ngắn và chạy luôn
  const before = await p.eval(`import('/static/js/store.js').then(m => { const r = m.S.progress.pomo[Object.keys(m.S.progress.pomo).sort().pop()]; return r ? r.n : 0; })`);
  await p.eval(`localStorage.setItem('tdtt-pomo', JSON.stringify({ mode: 'focus', running: true, endAt: Date.now() + 1500, left: 0, total: 1500000, round: 0 }))`);
  await p.goto(B + "?r=1#/plan", 1200);
  await p.sleep(1800);
  s = await pill(p);
  const done = await p.eval(`(async () => { const m = await import('/static/js/store.js'); const { today } = await import('/static/js/util.js');
    return { n: (m.S.progress.pomo[today()] || {}).n || 0, min: (m.S.progress.pomo[today()] || {}).min || 0, toast: document.getElementById('toast').textContent, flash: document.querySelector('.pomo').classList.contains('flash') }; })()`);
  console.log("  toast:", done.toast);
  assert(done.n === before + 1 && done.min >= 25, "hết phiên tập trung: tính 1 pomodoro (" + done.n + " phiên, " + done.min + " phút)");
  assert(s.mode === "short" && s.running && done.flash && done.toast.includes("Xong một phiên tập trung"), "tự chuyển sang nghỉ ngắn và chạy, có thông báo");

  // Phiên đã hết từ lâu khi trang đóng: vẫn tính, nhưng không tự chạy phiên kế
  await p.eval(`localStorage.setItem('tdtt-pomo', JSON.stringify({ mode: 'focus', running: true, endAt: Date.now() - 600000, left: 0, total: 1500000, round: 3 }))`);
  await p.goto(B + "?r=2#/plan", 1500);
  s = await pill(p);
  const stale = await p.eval(`(async () => { const m = await import('/static/js/store.js'); const { today } = await import('/static/js/util.js'); return { n: (m.S.progress.pomo[today()] || {}).n, toast: document.getElementById('toast').textContent }; })()`);
  assert(stale.n === done.n + 1 && s.mode === "long" && !s.running && s.time === "15:00", "phiên hết khi đóng trang: tính, chuyển nghỉ dài sau phiên thứ 4, chờ bấm Bắt đầu (" + stale.toast + ")");

  // Alt+P
  await p.key("p", 1);
  await p.sleep(1300);
  s = await pill(p);
  assert(s.running, "Alt+P bắt đầu / tạm dừng");
  await p.key("p", 1);

  // Phòng thi thử: ẩn đồng hồ
  const mid = await p.eval(`import('/static/js/store.js').then(m => Object.keys(m.S.content.mocks)[0])`);
  await p.goto(B + "#/mock/" + mid, 1200);
  s = await pill(p);
  assert(!s.shown, "ẩn trong phòng thi thử (" + mid + ")");

  // Điện thoại: đồng hồ ở góc trên, thanh tab ở đáy: không tràn ngang, không đè nhau, mục đang mở (hoặc nút Thêm) hiện đủ
  await p.size(390, 844);
  await p.goto(B + "#/practice", 1200);
  const mob = await p.eval(`(() => { const a = document.querySelector('.pomo').getBoundingClientRect(); const n = document.getElementById('nav').getBoundingClientRect(); const it = [...document.querySelectorAll('#nav .nav-item.on')].find(e => e.getClientRects().length).getBoundingClientRect();
    return { over: document.documentElement.scrollWidth - document.documentElement.clientWidth, overlap: !(n.right <= a.left || n.left >= a.right || n.bottom <= a.top || n.top >= a.bottom),
      itemVisible: it.left >= n.left - 1 && it.right <= n.right + 1, right: a.right }; })()`);
  assert(mob.over <= 0 && !mob.overlap && mob.itemVisible && mob.right <= 390, "màn hình hẹp: không tràn, đồng hồ không đè thanh điều hướng, mục đang chọn hiện đủ " + JSON.stringify(mob));
  await p.click(".pomo-main");
  await p.sleep(200);
  const mp = await p.eval(`(() => { const r = document.querySelector('.pomo-panel').getBoundingClientRect(); return { l: r.left, r: r.right }; })()`);
  assert(mp.l >= 0 && mp.r <= 390, "bảng điều khiển nằm gọn trong màn hình hẹp " + JSON.stringify(mp));
  await p.shot("95-pomo-mobile", false);
  await p.size(1280, 900);
  await p.goto(B + "#/", 1200);
  await p.eval("document.documentElement.dataset.theme = 'dark'");
  await p.click(".pomo-main");
  await p.sleep(200);
  await p.shot("96-pomo-dark", false);
  await p.eval("localStorage.removeItem('tdtt-pomo')");
};
