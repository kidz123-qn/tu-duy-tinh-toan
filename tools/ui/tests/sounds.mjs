// Kiểm thử âm báo Pomodoro: âm bắt đầu phiên, âm hết phiên xếp lịch trước, không phát trùng, nghe thử, tắt âm.
//   UI_FRESH=1 CHROME_FLAGS="--autoplay-policy=no-user-gesture-required" node tools/ui/run.mjs tools/ui/tests/sounds.mjs
const B = process.env.BASE;
const assert = (cond, msg) => { if (!cond) throw new Error("ASSERT: " + msg); console.log("  ok:", msg); };
const log = (p) => p.eval(`import('/static/js/pomodoro.js').then(m => m.soundLog.map(x => x.kind + '@' + x.delay))`);
const clearLog = (p) => p.eval(`import('/static/js/pomodoro.js').then(m => { m.soundLog.length = 0; })`);
const audio = (p) => p.eval(`(() => { try { return new (window.AudioContext)().state; } catch (e) { return 'none'; } })()`);

export default async (p) => {
  await p.size(1280, 900);
  await p.goto(B + "?s=0#/", 2000);
  await p.eval("localStorage.removeItem('tdtt-pomo')");
  await p.goto(B + "?s=1#/", 2000);
  await clearLog(p);

  // 1. Bấm chạy: âm bắt đầu tập trung ngay, âm hết phiên + âm bắt đầu nghỉ xếp lịch sau 25 phút
  await p.click(".pomo-play");
  await p.sleep(400);
  let l = await log(p);
  console.log("  log:", l.join(" "));
  assert(l[0] === "startFocus@0", "bắt đầu phiên tập trung: phát âm bắt đầu");
  const endAt = l.find((x) => x.startsWith("end@"));
  const brk = l.find((x) => x.startsWith("startBreak@"));
  assert(endAt && Math.abs(parseFloat(endAt.split("@")[1]) - 1500) < 2, "xếp lịch sẵn tiếng chuông hết phiên sau 25 phút (" + endAt + ")");
  assert(brk && Math.abs(parseFloat(brk.split("@")[1]) - 1504.2) < 2, "xếp lịch âm bắt đầu nghỉ ngay sau tiếng chuông (" + brk + ")");

  // 2. Tạm dừng rồi tiếp tục: không phát lại âm bắt đầu, xếp lại lịch hết phiên
  await clearLog(p);
  await p.click(".pomo-play");
  await p.sleep(1200);
  await p.click(".pomo-play");
  await p.sleep(300);
  l = await log(p);
  assert(!l.some((x) => x.startsWith("startFocus")) && l.some((x) => x.startsWith("end@")), "tiếp tục sau tạm dừng: không kêu lại, chỉ xếp lại lịch (" + l.join(" ") + ")");

  // 3. Hết phiên khi đang mở trang: chuông kêu đúng lịch, complete() không phát trùng
  await p.eval(`localStorage.setItem('tdtt-pomo', JSON.stringify({ mode: 'focus', running: true, endAt: Date.now() + 2500, left: 0, total: 1500000, round: 0 }))`);
  await p.goto(B + "?s=2#/plan", 900);
  await clearLog(p);
  await p.eval("document.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }))");   // thao tác đầu tiên sau khi tải lại
  await p.sleep(300);
  const scheduled = await log(p);
  await p.sleep(2600);
  l = await log(p);
  console.log("  log:", l.join(" "));
  const st = await p.eval(`JSON.parse(localStorage.getItem('tdtt-pomo'))`);
  assert(scheduled.some((x) => x.startsWith("end@1") || x.startsWith("end@2")), "sau thao tác đầu tiên, tiếng chuông được xếp lịch theo giờ còn lại (" + scheduled.join(" ") + ")");
  assert(!l.slice(scheduled.length).some((x) => x === "end@0" || x.startsWith("startBreak@4.2")), "khi hết phiên không phát trùng âm đã xếp lịch");
  assert(st.mode === "short" && st.running, "tự chuyển sang nghỉ ngắn");
  assert(l.slice(scheduled.length).some((x) => x.startsWith("end@") && parseFloat(x.split("@")[1]) > 290), "xếp lịch tiếng chuông cho hết giờ nghỉ");

  // 4. Trang chưa được bật âm thanh (không thao tác): hết phiên vẫn ghi nhận, không xếp lịch trước
  await p.eval(`localStorage.setItem('tdtt-pomo', JSON.stringify({ mode: 'short', running: true, endAt: Date.now() + 1500, left: 0, total: 300000, round: 1 }))`);
  await p.goto(B + "?s=3#/plan", 900);
  await clearLog(p);
  await p.sleep(1800);
  l = await log(p);
  const st2 = await p.eval(`JSON.parse(localStorage.getItem('tdtt-pomo'))`);
  assert(st2.mode === "focus" && !st2.running && l.join(" ") === "end@0", "hết giờ nghỉ khi chưa xếp lịch: phát chuông lúc hết (" + l.join(" ") + "), chờ bấm bắt đầu");

  // 5. Bảng cài đặt: hai công tắc âm, nghe thử ba âm
  await p.click(".pomo-main");
  await p.sleep(200);
  await clearLog(p);
  const ui = await p.eval(`(async () => {
    const d = document.querySelector('.pomo-settings'); d.open = true; d.dispatchEvent(new Event('toggle'));
    const labels = [...document.querySelectorAll('.pomo-check span')].map(s => s.textContent);
    for (const b of document.querySelectorAll('.pomo-listen .link-btn')) b.click();
    return labels.filter(t => t.startsWith('Âm báo'));
  })()`);
  l = await log(p);
  assert(ui.length === 2, "có hai công tắc: " + ui.join(" | "));
  assert(l.join(" ") === "end@0 startFocus@0 startBreak@0 callBack@0", "nghe thử đủ bốn âm (" + l.join(" ") + ")");
  await p.shot("97-pomo-sound-settings", false);

  // 6. Tắt âm bắt đầu: bấm chạy không kêu, vẫn xếp lịch chuông hết phiên
  await p.eval(`(() => { const box = [...document.querySelectorAll('.pomo-check')].find(l => l.textContent.startsWith('Âm báo khi bắt đầu')).querySelector('input'); box.click(); })()`);
  await p.sleep(200);
  await clearLog(p);
  await p.eval("document.querySelector('.pomo-actions .btn.primary').click()");
  await p.sleep(300);
  l = await log(p);
  assert(!l.some((x) => x.startsWith("start")) && l.some((x) => x.startsWith("end@")), "tắt âm bắt đầu: chỉ còn chuông hết phiên (" + l.join(" ") + ")");
  await p.eval("document.querySelector('.pomo-actions .btn.primary').click()");
  await p.eval("localStorage.removeItem('tdtt-pomo')");
};
