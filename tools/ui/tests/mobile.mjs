// Kiểm thử bản Android (mobile/www) trong Chrome: không có máy chủ, Python chạy trong trang (Pyodide).
//   python tools/build_mobile.py
//   UI_STATIC=mobile/www node tools/ui/run.mjs tools/ui/tests/mobile.mjs [thư-mục-ảnh]
// Biến MOBILE_GRADE_ALL=1: chấm lời giải mẫu của MỌI bài (khoảng vài phút) thay vì một mẫu nhỏ.
const B = process.env.BASE;
const assert = (cond, msg) => { if (!cond) throw new Error("ASSERT: " + msg); console.log("  ok:", msg); };

export default async (p) => {
  await p.size(1280, 900);
  await p.goto(B + "#/", 3000);

  // 1. Khởi động không cần máy chủ, tiến độ lấy từ bản đóng gói kèm
  const boot = await p.eval(`(async () => {
    const store = await import('/static/js/store.js');
    return { offline: store.OFFLINE, days: store.S.content.days.length, nav: document.querySelectorAll('.nav-item').length,
      seeded: Object.keys(store.S.progress.days || {}).length, quiz: Object.keys(store.S.progress.quiz || {}).length,
      run: store.RUN_SECONDS, err: !!document.querySelector('.empty') };
  })()`);
  assert(boot.offline === true, "trang chạy ở chế độ ngoại tuyến");
  assert(boot.days === 28 && boot.nav > 5 && !boot.err, "nạp nội dung 28 ngày và vẽ điều hướng");
  const seedExists = (await fetch(B + "seed-progress.json")).ok;
  if (seedExists) assert(boot.quiz > 0, "lần mở đầu lấy tiến độ đóng gói kèm (" + boot.quiz + " câu đã làm)");
  assert(boot.run === 10, "giới hạn chạy thử của bản điện thoại là 10 giây");

  // 2. Python trong trang: chạy, nhập liệu, lỗi, đệ quy, lặp vô hạn
  const t0 = Date.now();
  const r1 = await p.eval(`import('/static/js/store.js').then(s => s.runCode('print(1 + 1)\\nprint("xin chào")', ''))`);
  console.log("  lần chạy đầu (gồm nạp Python):", Date.now() - t0, "ms");
  assert(r1.ok && r1.stdout === "2\nxin chào\n", "chạy code và in tiếng Việt đúng");
  const r2 = await p.eval(`import('/static/js/store.js').then(s => s.runCode('a, b = map(int, input().split())\\nprint(a * b)', '6 7\\n'))`);
  assert(r2.ok && r2.stdout === "42\n", "đọc dữ liệu nhập bằng input()");
  const r3 = await p.eval(`import('/static/js/store.js').then(s => s.runCode('x = int(input())\\ny = int(input())', '5'))`);
  assert(!r3.ok && r3.stderr.includes("EOFError") && r3.stderr.includes("Gợi ý"), "hết dòng nhập: báo EOFError kèm gợi ý");
  const r4 = await p.eval(`import('/static/js/store.js').then(s => s.runCode('a = [1, 2]\\nprint(a[5])', ''))`);
  assert(!r4.ok && /Dòng 2/.test(r4.stderr) && r4.stderr.includes("IndexError"), "lỗi chỉ đúng dòng của bài làm");
  const r5 = await p.eval(`import('/static/js/store.js').then(s => s.runCode('def f(n):\\n    return f(n + 1)\\nf(0)', ''))`);
  assert(!r5.ok && r5.stderr.includes("RecursionError"), "đệ quy vô hạn: báo RecursionError, không làm hỏng Python");
  const r6 = await p.eval(`import('/static/js/store.js').then(s => s.runCode('print("tiếp tục")', ''))`);
  assert(r6.ok && r6.stdout === "tiếp tục\n", "chạy tiếp được sau lỗi đệ quy");
  const r7 = await p.eval(`import('/static/js/store.js').then(s => s.runCode('with open("a.txt", "w") as f:\\n    f.write("abc")\\nprint(open("a.txt").read())', ''))`);
  assert(r7.ok && r7.stdout === "abc\n", "ghi và đọc tệp trong thư mục tạm");
  const r7b = await p.eval(`import('/static/js/store.js').then(s => s.runCode('import os\\nprint(os.path.exists("a.txt"))', ''))`);
  assert(r7b.ok && r7b.stdout === "False\n", "mỗi lần chạy có thư mục tạm riêng, sạch");
  const r8 = await p.eval(`import('/static/js/store.js').then(s => s.runCode('while True:\\n    print("x")', ''))`);
  assert(!r8.ok && r8.stderr.includes("in ra quá nhiều"), "in vô hạn: dừng vì in ra quá nhiều");
  const t1 = Date.now();
  const r9 = await p.eval(`import('/static/js/store.js').then(s => s.runCode('print("bắt đầu")\\nwhile True:\\n    pass', ''))`);
  const loopMs = Date.now() - t1;
  assert(r9.timeout && !r9.ok && r9.stderr.includes("Quá thời gian (10 giây)") && r9.stdout === "bắt đầu\n",
    "lặp vô hạn: dừng sau 10 giây, giữ phần đã in (" + loopMs + " ms)");
  const r10 = await p.eval(`import('/static/js/store.js').then(s => s.runCode('print(sum(range(10)))', ''))`);
  assert(r10.ok && r10.stdout === "45\n", "Python được khởi động lại sau khi bị dừng vì quá giờ");

  // 3. Chấm bài: lời giải mẫu phải đạt, code khởi đầu không được đạt
  const all = !!process.env.MOBILE_GRADE_ALL;
  const g = await p.eval(`(async () => {
    const store = await import('/static/js/store.js');
    const exs = Object.values(store.S.exercises);
    const pick = ${all} ? exs : exs.filter((e, i) => i % 9 === 0 || /^d0[1-3]-|^lr-00[1-5]$/.test(e.id));
    const bad = [], times = [];
    for (const ex of pick) {
      const t = performance.now();
      const r = await store.gradeCode(ex.id, ex.solution);
      times.push([Math.round(performance.now() - t), ex.id]);
      if (!r.ok) bad.push(ex.id + ": " + (r.fatal || JSON.stringify(r.results.find(x => !x.ok)).slice(0, 300)));
    }
    const starter = await store.gradeCode(exs[0].id, exs[0].starter);
    times.sort((a, b) => b[0] - a[0]);
    return { n: pick.length, bad, starterOk: starter.ok, slow: times.slice(0, 5), total: times.reduce((s, x) => s + x[0], 0) };
  })()`);
  console.log("  chấm", g.n, "bài trong", g.total, "ms; chậm nhất:", JSON.stringify(g.slow));
  if (g.bad.length) console.log("  không đạt:\n    " + g.bad.join("\n    "));
  assert(g.bad.length === 0, "lời giải mẫu của " + g.n + " bài đều đạt khi chấm bằng Python trong trang");
  assert(!g.starterOk, "code khởi đầu không đạt");
  const g2 = await p.eval(`(async () => {
    const store = await import('/static/js/store.js');
    const ex = store.S.exercises['d01-e01'];
    const r = await store.gradeCode(ex.id, 'def doi_thoi_gian(s):\\n    print(s)\\n');
    return { passed: r.passed, total: r.total, msg: r.results[0].msg || '', label: r.results[0].label };
  })()`);
  assert(g2.passed === 0 && g2.msg.includes("return"), "bài chỉ print bị chấm sai kèm nhắc dùng return");
  assert(g2.label === "doi_thoi_gian(3725)", "nhãn ca thử giống máy chủ");

  // 4. Câu hỏi số liệu ngẫu nhiên từ kho sinh sẵn
  const gen = await p.eval(`(async () => {
    const store = await import('/static/js/store.js');
    const a = await store.fetchGenerated('loop', 6);
    const b = await store.fetchGenerated('expr', 1, ['gen_ep_kieu']);
    return { n: a.length, levels: a.map(q => q.level), ids: new Set(a.map(q => q.id)).size, gen: a.every(q => q.generated && q.options.length === 4),
      one: b.length, tpl: b[0] && b[0].template };
  })()`);
  assert(gen.n === 6 && gen.ids === 6 && gen.gen, "sinh 6 câu khác nhau cho chủ đề loop");
  assert(gen.levels.every((v, i, a) => !i || a[i - 1] <= v), "câu sinh ra xếp từ dễ đến khó");
  assert(gen.one === 1 && gen.tpl === "gen_ep_kieu", "chọn đúng mẫu cho câu kiểm tra nhanh của một mục");

  // 5. Lưu tiến độ và mở lại
  await p.eval(`(async () => {
    const store = await import('/static/js/store.js');
    store.S.progress.settings.mobileTest = 'đã lưu';
    await store.flush();
  })()`);
  await p.goto(B + "#/", 2500);
  const kept = await p.eval(`import('/static/js/store.js').then(s => s.S.progress.settings.mobileTest)`);
  assert(kept === "đã lưu", "tiến độ còn nguyên sau khi mở lại app");

  // 6. Giao diện: trang bài code chạy thật bằng nút
  await p.goto(B + "#/day/1/code", 2000);
  await p.click(".ex-bar .btn");
  for (let i = 0; i < 40; i++) {
    if (await p.eval(`!!document.querySelector('.out-box, .run-out, pre.out, .ex-out pre')`)) break;
    await p.sleep(250);
  }
  const ui = await p.eval(`({ text: (document.querySelector('[aria-live]') || {}).textContent || '', busy: [...document.querySelectorAll('.ex-bar .btn')].some(b => b.disabled) })`);
  console.log("  vùng kết quả:", JSON.stringify(ui.text.slice(0, 120)));
  assert(!ui.busy, "nút Chạy thử dùng lại được sau khi chạy");
  await p.shot("m1-code-desktop", false);

  // 7. Màn hình điện thoại có cảm ứng: hàng phím phụ dưới trình soạn
  await p.send("Emulation.setDeviceMetricsOverride", { width: 390, height: 844, deviceScaleFactor: 2, mobile: true });
  await p.send("Emulation.setTouchEmulationEnabled", { enabled: true, maxTouchPoints: 5 });
  await p.goto(B + "#/day/1/code", 2000);
  const keys = await p.eval(`(() => {
    const bar = document.querySelector('.ed-keys');
    const ta = document.querySelector('.ed-input');
    ta.focus(); ta.setSelectionRange(0, 0);
    const before = ta.value;
    [...document.querySelectorAll('.ed-key')].find(b => b.textContent === 'Tab').click();
    const tabbed = ta.value.slice(0, 4) === '    ' && ta.value.length === before.length + 4;
    [...document.querySelectorAll('.ed-key')].find(b => b.textContent === ':').click();
    return { shown: !!bar && getComputedStyle(bar).display !== 'none', coarse: matchMedia('(pointer: coarse)').matches,
      tabbed, colon: ta.value.slice(4, 5) === ':', focus: document.activeElement === ta };
  })()`);
  console.log("  phím phụ:", JSON.stringify(keys));
  if (keys.coarse) {
    assert(keys.shown, "màn hình cảm ứng: hiện hàng phím phụ");
    assert(keys.tabbed && keys.colon && keys.focus, "phím Tab và dấu : chèn đúng chỗ, trình soạn giữ tiêu điểm");
  }
  await p.shot("m2-code-phone", false);
  await p.goto(B + "#/", 2000);
  await p.shot("m3-home-phone", false);
  await p.goto(B + "#/docs", 1500);
  const docs = await p.eval(`document.querySelector('.page').textContent.includes('bộ nhớ của app')`);
  assert(docs, "mục Tài liệu nói rõ tiến độ lưu trong app và cách chuyển sang máy khác");
  await p.send("Emulation.setTouchEmulationEnabled", { enabled: false });
};
