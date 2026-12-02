// Mở lần lượt mọi bài Luyện rồng: trang vẽ được, có bảng ví dụ, không lỗi hiển thị, không tràn ngang.
//   node tools/ui/run.mjs tools/ui/tests/rong-sweep.mjs   (khoảng 1 phút)
const B = process.env.BASE;
const assert = (cond, msg) => { if (!cond) throw new Error("ASSERT: " + msg); console.log("  ok:", msg); };
export default async (p) => {
  await p.size(1280, 900);
  await p.goto(B + "#/rong", 2500);
  const res = await p.eval(`(async () => {
    const { S } = await import('/static/js/store.js');
    const bad = [];
    for (const ex of S.content.rong.problems) {
      location.hash = '#/rong/' + ex.num;
      await new Promise(r => setTimeout(r, 60));
      const h1 = document.querySelector('.page-head h1')?.textContent || '';
      const warn = document.querySelector('.note.warn');
      const samples = document.querySelectorAll('.sample-grid pre').length;
      const stmt = document.querySelector('.ex-left .md')?.textContent.length || 0;
      const over = document.documentElement.scrollWidth - document.documentElement.clientWidth;
      if (!h1.startsWith('Bài ' + ex.num + '.') || warn || samples < 2 || stmt < 30 || over > 0) bad.push(ex.num + ':' + [h1.slice(0, 20), !!warn, samples, stmt, over].join('/'));
    }
    return { n: S.content.rong.problems.length, bad };
  })()`);
  assert(res.bad.length === 0, "mọi trang bài hiển thị đúng (" + res.n + " bài)" + (res.bad.length ? ": " + res.bad.slice(0, 15).join(" ") : ""));
};
