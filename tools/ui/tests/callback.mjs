// Kiểm thử "gọi quay lại khi rời trang": xếp lịch chuông 10/20/30 phút, huỷ khi quay lại, bỏ qua giờ nghỉ,
// gọi thật sau 1 phút (tiêu đề tab đổi, chào khi quay lại).
//   UI_FRESH=1 CHROME_FLAGS="--autoplay-policy=no-user-gesture-required" node tools/ui/run.mjs tools/ui/tests/callback.mjs   (có một đoạn chờ thật 62 giây)
const B = process.env.BASE;
const assert = (cond, msg) => { if (!cond) throw new Error("ASSERT: " + msg); console.log("  ok:", msg); };
const log = (p) => p.eval(`import('/static/js/pomodoro.js').then(m => m.soundLog.map(x => x.kind + '@' + x.delay))`);
const clearLog = (p) => p.eval(`import('/static/js/pomodoro.js').then(m => { m.soundLog.length = 0; })`);
const away = (p, v) => p.eval(`window.__setAway(${v})`);
const calls = (l) => l.filter((x) => x.startsWith("callBack@"));

export default async (p) => {
  await p.size(1280, 900);
  await p.goto(B + "?c=0#/", 2000);
  await p.eval("localStorage.removeItem('tdtt-pomo')");
  await p.goto(B + "?c=1#/", 2000);
  // Giả lập rời trang / quay lại: thay document.hidden và document.hasFocus
  await p.eval(`(() => { let a = false; Object.defineProperty(document, 'hidden', { configurable: true, get: () => a });
    document.hasFocus = () => !a; window.__setAway = (v) => { a = v; document.dispatchEvent(new Event('visibilitychange')); }; })()`);
  await away(p, false);
  await p.click(".pomo-play");            // vào phiên tập trung (bật luôn âm thanh)
  await p.sleep(400);
  await clearLog(p);

  await away(p, true);
  await p.sleep(200);
  let l = await log(p);
  assert(calls(l).join(" ") === "callBack@600 callBack@1200 callBack@1800", "rời trang khi đang tập trung: hẹn chuông gọi ở phút 10, 20, 30 (" + calls(l).join(" ") + ")");

  await away(p, false);
  await clearLog(p);
  await away(p, true);
  await p.sleep(200);
  l = await log(p);
  assert(calls(l).length === 3 && calls(l)[0] === "callBack@600", "quay lại rồi rời tiếp: đếm lại từ đầu");
  await away(p, false);

  // Giờ nghỉ: mặc định không gọi; bật "Gọi cả khi đang nghỉ" thì gọi
  await p.click(".pomo-main");
  await p.sleep(200);
  await p.eval(`[...document.querySelectorAll('.pomo-tabs .pill')].find(b => b.textContent === 'Nghỉ ngắn').click()`);
  await p.eval(`document.querySelector('.pomo-actions .btn.primary').click()`);
  await clearLog(p);
  await away(p, true);
  await p.sleep(200);
  l = await log(p);
  assert(calls(l).length === 0, "đang nghỉ: không gọi quay lại (" + l.join(" ") + ")");
  await away(p, false);
  const labels = await p.eval(`(() => { const d = document.querySelector('.pomo-settings'); d.open = true; d.dispatchEvent(new Event('toggle'));
    return [...document.querySelectorAll('.pomo-check span')].map(s => s.textContent).filter(t => t.startsWith('Gọi')); })()`);
  assert(labels.length === 2 && labels[0].includes("10 phút"), "cài đặt có hai công tắc gọi quay lại: " + labels.join(" | "));
  await p.eval(`[...document.querySelectorAll('.pomo-check')].find(l => l.textContent.startsWith('Gọi cả khi')).querySelector('input').click()`);
  await p.sleep(150);
  await clearLog(p);
  await away(p, true);
  await p.sleep(200);
  l = await log(p);
  assert(calls(l).length === 3, "bật gọi cả khi nghỉ: có hẹn chuông");
  await away(p, false);
  await p.eval(`[...document.querySelectorAll('.pomo-check')].find(l => l.textContent.startsWith('Gọi cả khi')).querySelector('input').click()`);

  // Nghe thử có âm gọi quay lại
  await clearLog(p);
  await p.eval(`[...document.querySelectorAll('.pomo-listen .link-btn')].find(b => b.textContent === 'Gọi quay lại').click()`);
  l = await log(p);
  assert(l.join(" ") === "callBack@0", "nghe thử âm gọi quay lại");

  // Gọi thật: đặt 1 phút, vào phiên tập trung, rời trang, chờ
  await p.eval(`(() => { const inp = [...document.querySelectorAll('.pomo-field')].find(f => f.textContent.startsWith('Gọi quay lại sau')).querySelector('input');
    inp.value = '1'; inp.dispatchEvent(new Event('change')); })()`);
  await p.sleep(150);
  await p.eval(`[...document.querySelectorAll('.pomo-tabs .pill')].find(b => b.textContent === 'Tập trung').click()`);
  await p.eval(`document.querySelector('.pomo-actions .btn.primary').click()`);
  await p.sleep(200);
  await p.eval(`document.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }))`);   // đóng bảng điều khiển
  await clearLog(p);
  await away(p, true);
  await p.sleep(300);
  l = await log(p);
  assert(calls(l)[0] === "callBack@60", "đặt 1 phút: hẹn chuông ở giây 60 (" + calls(l).join(" ") + ")");
  console.log("  … chờ 62 giây");
  await p.sleep(62000);
  const t = await p.eval("document.title");
  assert(t.startsWith("🔔 Quay lại học nào!"), "sau 1 phút vắng mặt: tiêu đề tab gọi quay lại (" + t + ")");
  await away(p, false);
  await p.sleep(700);
  const back = await p.eval(`({ title: document.title, toast: document.getElementById('toast').textContent })`);
  assert(!back.title.startsWith("🔔") && back.toast.includes("vừa rời trang 1 phút"), "quay lại: tiêu đề trở lại, có lời chào (" + back.toast + ")");
  await p.eval("document.querySelector('.pomo-play').click(); localStorage.removeItem('tdtt-pomo')");
};
