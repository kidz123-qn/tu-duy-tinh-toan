// Kiểm thử mục "Luyện rồng": danh sách, lọc, trang bài, hướng tư duy, đáp án, chấm bài, di động, nền tối.
//   UI_FRESH=1 node tools/ui/run.mjs tools/ui/tests/rong.mjs
//   (cần tiến độ trống: kịch bản xem đáp án và chấm bài 1 như người chưa từng làm)
const B = process.env.BASE;
const assert = (cond, msg) => { if (!cond) throw new Error("ASSERT: " + msg); console.log("  ok:", msg); };

export default async (p) => {
  await p.size(1280, 900);
  await p.goto(B + "#/rong", 2500);
  await p.eval("document.documentElement.dataset.theme = 'light'");
  const info = await p.eval(`(async () => {
    const { S, totals } = await import('/static/js/store.js');
    const probs = S.content.rong.problems;
    return { n: probs.length, rows: document.querySelectorAll('.rong-row').length, parts: document.querySelectorAll('.rong-part').length,
      nav: [...document.querySelectorAll('.nav-item')].some(a => a.textContent.includes('Luyện rồng')),
      head: document.querySelector('.page-head h1').textContent,
      exTotal: totals().exTotal, nonRong: Object.values(S.exercises).filter(e => !e.mock && !e.rong).length,
      first: probs[0] && { num: probs[0].num, title: probs[0].title } };
  })()`);
  console.log("  bài:", info.n, "phần:", info.parts, "bài đầu:", JSON.stringify(info.first));
  assert(info.nav && info.head === "Luyện rồng", "có mục Luyện rồng trên thanh bên và trang danh sách");
  assert(info.n > 0 && info.rows === info.n, "danh sách hiện đủ mọi bài (" + info.rows + ")");
  assert(info.exTotal === info.nonRong, "thống kê lộ trình không tính bài Luyện rồng");
  await p.shot("90-rong-list", false);

  // Lọc theo từ khóa (không dấu) và theo mức
  const f = await p.eval(`(async () => {
    const { S } = await import('/static/js/store.js');
    const t = S.content.rong.problems[0].title;
    const plain = t.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').replace(/đ/g, 'd');
    const inp = document.querySelector('.rong-search');
    inp.value = plain.split(' ')[0]; inp.dispatchEvent(new Event('input'));
    const a = document.querySelectorAll('.rong-row').length;
    inp.value = String(S.content.rong.problems[0].num); inp.dispatchEvent(new Event('input'));
    const b = [...document.querySelectorAll('.rong-row')].map(r => r.dataset.num);
    inp.value = ''; inp.dispatchEvent(new Event('input'));
    [...document.querySelectorAll('.rong-controls .pill')].find(x => x.textContent === 'Mức 1').click();
    const lv = [...document.querySelectorAll('.rong-row .chip')].filter(c => c.className.includes('lvl')).every(c => c.textContent === 'Mức 1');
    [...document.querySelectorAll('.rong-controls .pill')].find(x => x.textContent === 'Mọi mức').click();
    return { a, b, lv, back: document.querySelectorAll('.rong-row').length };
  })()`);
  assert(f.a >= 1 && f.b.includes(String(info.first.num)) && f.lv && f.back === info.n, "lọc theo tên không dấu, theo số bài, theo mức đều đúng");

  // Trang bài đầu tiên
  await p.goto(B + "#/rong/" + info.first.num, 1500);
  const pg = await p.eval(`({
    h1: document.querySelector('.page-head h1').textContent,
    samples: document.querySelectorAll('.sample-grid pre').length,
    think: [...document.querySelectorAll('.help-head b')].map(b => b.textContent),
    next: !!document.querySelector('.rong-nav a.btn'),
  })`);
  assert(pg.h1.startsWith("Bài " + info.first.num + "."), "tiêu đề trang bài: " + pg.h1);
  assert(pg.samples >= 2 && pg.samples % 2 === 0, "ví dụ của sách hiện thành bảng Input/Output (" + pg.samples / 2 + " ví dụ)");
  assert(pg.think.includes("Hướng tư duy") && pg.think.includes("Đáp án"), "có khối Hướng tư duy và Đáp án");

  const steps = await p.eval(`(async () => {
    const btn = () => [...document.querySelectorAll('.help-head .link-btn')].find(b => b.textContent.startsWith('Xem bước'));
    btn().click(); await new Promise(r => setTimeout(r, 100));
    const one = document.querySelectorAll('.hints li').length;
    btn() && btn().click(); await new Promise(r => setTimeout(r, 100));
    return { one, two: document.querySelectorAll('.hints li').length };
  })()`);
  assert(steps.one === 1 && steps.two === 2, "hướng tư duy mở dần từng bước");

  const ans = await p.eval(`(async () => {
    [...document.querySelectorAll('.help-head .link-btn')].find(b => b.textContent === 'Xem đáp án').click();
    await new Promise(r => setTimeout(r, 150));
    const modal = !!document.querySelector('.modal');
    document.querySelector('.modal .btn.primary').click();
    await new Promise(r => setTimeout(r, 150));
    return { modal, code: !!document.querySelector('.help-block pre'), explain: !!document.querySelector('.explain-block .md, .explain-block p') };
  })()`);
  assert(ans.modal && ans.code && ans.explain, "xem đáp án khi chưa làm: hỏi lại, rồi hiện code kèm phân tích");
  await p.shot("91-rong-problem", true);

  // Dán đáp án vào trình soạn và chấm
  const g = await p.eval(`(async () => {
    const { S } = await import('/static/js/store.js');
    const ex = S.content.rong.problems[0];
    const ta = document.querySelector('.ed-input');
    ta.value = ex.solution; ta.dispatchEvent(new Event('input'));
    [...document.querySelectorAll('.ex-bar .btn')].find(b => b.textContent.includes('Chấm bài')).click();
    for (let i = 0; i < 60 && !document.querySelector('.grade-head'); i++) await new Promise(r => setTimeout(r, 100));
    await new Promise(r => setTimeout(r, 300));
    return { head: document.querySelector('.grade-head')?.textContent || '', next: !!document.querySelector('.rong-next') };
  })()`);
  assert(g.head.startsWith("Đạt tất cả"), "chấm đáp án mẫu: " + g.head);
  assert(g.next, "đạt lần đầu thì hiện lối sang bài kế tiếp");

  await p.goto(B + "#/rong", 1500);
  const after = await p.eval(`({ ok: !!document.querySelector('.rong-row.ok[data-num="${info.first.num}"]'), last: !!document.querySelector('.rong-row.last'), prog: document.querySelector('.rong-progress b').textContent })`);
  assert(after.ok && after.last && after.prog.startsWith("Đã đạt 1/"), "danh sách đánh dấu bài đã đạt, tô bài vừa làm: " + after.prog);

  // Điện thoại: không tràn ngang
  await p.size(390, 844);
  for (const url of ["#/rong", "#/rong/" + info.first.num]) {
    await p.goto(B + url, 1200);
    const over = await p.eval("document.documentElement.scrollWidth - document.documentElement.clientWidth");
    assert(over <= 0, "màn hình hẹp không tràn ngang: " + url + " (" + over + ")");
  }
  await p.shot("92-rong-mobile", false);
  await p.size(1280, 900);
  await p.goto(B + "#/rong/" + info.first.num, 1200);
  await p.eval("document.documentElement.dataset.theme = 'dark'");
  await p.shot("93-rong-dark", false);
};
