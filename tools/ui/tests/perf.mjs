// Đo hiệu năng ở những chỗ nặng nhất: cuộn danh sách 413 bài Luyện rồng, đổi trang từ danh sách đó (có mờ chuyển),
// trả lời trắc nghiệm, chấm bài (các ca thử hiện lần lượt) và kéo vạch chia của trang bài code.
// Mỗi kịch bản ghi thời gian giữa hai khung hình liên tiếp và các tác vụ dài (long task) của luồng chính.
// Ngưỡng đặt rộng vì máy chạy thử không có màn hình thật: mục đích là bắt được hồi quy lớn, không phải đo chính xác.
//   UI_FRESH=1 node tools/ui/run.mjs tools/ui/tests/perf.mjs

const B = process.env.BASE;
const assert = (cond, msg) => { if (!cond) throw new Error("ASSERT: " + msg); console.log("  ok:", msg); };

const METER = `(() => {
  if (window.__perf) return;
  const perf = window.__perf = { frames: [], long: [], on: false };
  new PerformanceObserver((list) => { if (perf.on) for (const e of list.getEntries()) perf.long.push(Math.round(e.duration)); }).observe({ entryTypes: ['longtask'] });
  perf.start = () => { perf.frames = []; perf.long = []; perf.on = true; let last = performance.now();
    const tick = (now) => { if (!perf.on) return; perf.frames.push(now - last); last = now; requestAnimationFrame(tick); }; requestAnimationFrame(tick); };
  perf.stop = () => { perf.on = false; const f = perf.frames.slice(1).sort((a, b) => a - b);
    return { n: f.length, p95: Math.round(f[Math.floor(f.length * 0.95)] || 0), max: Math.round(f[f.length - 1] || 0), slow: f.filter((x) => x > 50).length, long: perf.long }; };
})()`;

export default async (p) => {
  const open = async (url, wait = 1500) => { await p.goto(B + url, wait); await p.eval(METER); };
  const measure = async (label, run, { maxLong = 250, maxSlow = 3 } = {}) => {
    await p.eval(`window.__perf.start()`);
    await run();
    const r = await p.eval(`window.__perf.stop()`);
    const worst = r.long.length ? Math.max(...r.long) : 0;
    assert(worst <= maxLong && r.slow <= maxSlow, label + ": " + r.n + " khung hình, p95 " + r.p95 + "ms, chậm nhất " + r.max + "ms, " + r.slow + " khung trên 50ms, tác vụ dài nhất " + worst + "ms");
    return r;
  };
  const drag = async (x, y, dx, steps) => {
    await p.send("Input.dispatchMouseEvent", { type: "mouseMoved", x, y });
    await p.send("Input.dispatchMouseEvent", { type: "mousePressed", x, y, button: "left", clickCount: 1 });
    for (let i = 1; i <= steps; i++) { await p.send("Input.dispatchMouseEvent", { type: "mouseMoved", x: x + (dx * i) / steps, y, button: "left", buttons: 1 }); await p.sleep(16); }
    await p.send("Input.dispatchMouseEvent", { type: "mouseReleased", x: x + dx, y, button: "left", clickCount: 1 });
  };

  await p.size(1440, 900);
  await p.goto(B + "#/", 2500);
  await p.eval(`localStorage.setItem('tdtt-theme', 'light'); localStorage.setItem('tdtt-motion', 'full'); localStorage.removeItem('tdtt-split-code')`);

  // ---- Danh sách 413 bài: mở hết mọi phần rồi cuộn từ đầu tới cuối ----
  await open("?p=1#/rong");
  await p.clickText(".rong-controls .pill", "Chưa đạt");
  await p.sleep(300);
  const list = await p.eval(`({ rows: document.querySelectorAll('.rong-row').length, cv: getComputedStyle(document.querySelector('.rong-row')).contentVisibility, height: document.documentElement.scrollHeight })`);
  assert(list.rows === 413 && list.cv === "auto" && list.height > 10000, "danh sách hiện đủ 413 hàng (trang cao " + list.height + "px); hàng ngoài tầm nhìn không phải dựng (content-visibility: auto)");
  await measure("cuộn hết danh sách 413 bài", () => p.eval(`new Promise((done) => { let n = 0; const step = () => { window.scrollBy(0, 160); if (++n < 110) requestAnimationFrame(step); else done(); }; requestAnimationFrame(step); })`));
  await p.eval(`(() => { const s = document.querySelector('.rong-search'); s.focus(); })()`);
  await measure("gõ vào ô tìm kiếm (lọc 413 bài sau mỗi phím)", async () => { for (const ch of "so ") await p.type(ch); await p.sleep(200); });
  await p.eval(`window.scrollTo(0, 0)`);

  // ---- Đổi trang từ danh sách dài (mờ chuyển 140ms) ----
  await p.mouseClick('#nav .nav-item[href="#/plan"]');
  await p.sleep(100);
  await p.mouseClick('#nav .nav-item[href="#/rong"]');
  await p.sleep(400);
  await measure("đổi trang tới và rời danh sách 413 bài, có mờ chuyển", async () => {
    await p.mouseClick('#nav .nav-item[href="#/stats"]');
    await p.sleep(350);
    await p.mouseClick('#nav .nav-item[href="#/rong"]');
    await p.sleep(450);
  }, { maxLong: 400, maxSlow: 6 });

  // ---- Trắc nghiệm: trả lời ba câu bằng con trỏ ----
  await open("?p=2#/day/1/quiz");
  await measure("trả lời ba câu trắc nghiệm", async () => {
    for (let i = 0; i < 3; i++) {
      await p.mouseClick(".q-card .opt", i % 2);
      await p.mouseClick(".q-actions .btn.primary");
      await p.sleep(320);
      await p.mouseClick(".q-actions .btn.primary");
      await p.sleep(80);
    }
  });

  // ---- Trang bài code: kéo vạch chia, rồi chấm bài ----
  await open("?p=3#/rong/4");
  const kids = await p.eval(`document.querySelectorAll('.exercise *').length`);
  const s = await p.eval(`(() => { const r = document.querySelector('.split').getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + 200 }; })()`);
  await measure("kéo vạch chia qua lại (" + kids + " phần tử trong hai cột)", async () => { await drag(s.x, s.y, 180, 24); await drag(s.x + 180, s.y, -260, 24); });
  const inherit = await p.eval(`({ own: getComputedStyle(document.querySelector('.exercise')).getPropertyValue('--split').trim(), child: getComputedStyle(document.querySelector('.ex-left')).getPropertyValue('--split').trim() })`);
  assert(inherit.own !== "42%" && inherit.child === "42%", "biến --split không kế thừa xuống phần tử con (lưới " + inherit.own + ", con vẫn " + inherit.child + "), nên kéo vạch không bắt cả cây tính lại kiểu");
  await p.eval(`(() => { const ta = document.querySelector('.ed-input'); ta.value = ['n = int(input())', 'print(n)', ''].join(String.fromCharCode(10)); ta.dispatchEvent(new Event('input')); })()`);
  await measure("chấm bài và hiện kết quả lần lượt", async () => {
    await p.mouseClick(".ex-bar .btn.primary");
    await p.eval(`(async () => { for (let i = 0; i < 100 && !document.querySelector('.grade-head'); i++) await new Promise((r) => setTimeout(r, 30)); })()`);
    await p.sleep(450);
  });
  await p.eval(`localStorage.removeItem('tdtt-split-code')`);

  const errors = p.logs.filter((l) => /error|exception/i.test(l));
  assert(errors.length === 0, "không có lỗi trong bảng điều khiển" + (errors.length ? ": " + errors.slice(0, 3).join(" | ") : ""));
};
