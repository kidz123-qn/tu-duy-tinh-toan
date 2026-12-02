// Chụp các màn hình chính (sáng, tối, di động) để so trước/sau khi sửa giao diện.
//   node tools/ui/run.mjs tools/ui/shots.mjs [thư-mục-ảnh]
// Ảnh đặt tên ui-NN-<màn>.png. Chạy hai lần vào hai thư mục rồi so bằng tools/ui/compare.mjs.

const B = process.env.BASE;

export default async (p) => {
  const go = async (hash, name, wait = 900, full = false) => {
    await p.goto(B + "?u=" + name + "#/" + hash, wait);
    await p.shot("ui-" + name, full);
  };
  await p.size(1440, 900);
  await p.goto(B + "#/", 2500);
  await p.eval("localStorage.setItem('tdtt-theme','light'); localStorage.removeItem('tdtt-pomo'); localStorage.setItem('tdtt-motion','off')");
  await go("", "01-home", 1800, true);
  await go("plan", "02-plan");
  await go("day/3", "03-day");
  await go("practice", "04-practice");
  await go("rong", "05-rong");
  await go("rong/4", "06-rong-problem", 1200, true);
  await go("mock", "07-mock");
  await go("stats", "08-stats", 900, true);
  await go("review", "09-review");
  await go("play", "10-play");
  await go("docs", "11-docs");
  await p.eval("localStorage.setItem('tdtt-theme','dark')");
  await go("", "12-home-dark", 1500);
  await go("day/3", "13-day-dark");
  await go("rong/4", "16-rong-problem-dark", 1200);
  await p.eval("localStorage.setItem('tdtt-theme','light')");
  await p.size(390, 844);
  await go("", "14-home-mobile", 1500);
  await go("rong/4", "15-rong-mobile", 1200);
  await go("day/3", "17-day-mobile");

  // Các trạng thái của khung trang và thành phần dùng chung
  await p.goto(B + "?u=sheet#/practice", 1200);
  await p.click(".nav-more");
  await p.sleep(200);
  await p.shot("ui-24-mobile-sheet");
  await p.size(1440, 900);
  await p.eval("localStorage.setItem('tdtt-side','mini')");
  await go("rong/4", "20-side-mini", 1200);
  await p.eval("localStorage.removeItem('tdtt-side')");
  await p.goto(B + "?u=states#/day/3/code", 1500);
  await p.eval(`import('/static/js/util.js').then((u) => { u.toast('Đã lưu ngày thi.'); u.toast('Đạt tất cả ca thử.', 'ok'); u.toast('Chưa lưu được tiến độ: mất kết nối tới máy chủ.', 'bad'); })`);
  await p.click(".pomo-main");
  await p.sleep(200);
  await p.shot("ui-22-toasts-pomo");
  await p.key("Escape");
  await p.eval(`import('/static/js/util.js').then((u) => { u.confirmBox({ title: 'Đặt lại code?', body: 'Bài làm hiện tại của bạn sẽ được thay bằng code khởi đầu.', okText: 'Đặt lại', danger: true }); })`);
  await p.sleep(200);
  await p.shot("ui-21-modal");
  await p.key("Escape");

  // Các trạng thái của từng màn hình (dữ liệu chỉ ghi vào bản sao tạm của máy chủ thử)
  await p.goto(B + "?u=grade#/rong/4", 1500);
  await p.eval(`(async () => {
    const ta = document.querySelector('.ed-input');
    ta.value = ['n = int(input())', 'print(n)', ''].join(String.fromCharCode(10)); ta.dispatchEvent(new Event('input'));
    [...document.querySelectorAll('.ex-bar .btn')].find(b => b.textContent.includes('Chấm bài')).click();
    for (let i = 0; i < 80 && !document.querySelector('.grade-head'); i++) await new Promise(r => setTimeout(r, 100));
  })()`);
  await p.sleep(400);
  await p.shot("ui-30-grade-fail", true);
  await p.goto(B + "?u=quiz#/day/3/quiz", 1200);
  await p.key("1");
  await p.key("Enter");
  await p.sleep(200);
  await p.shot("ui-31-quiz-answered");
  const topic = await p.eval("import('/static/js/store.js').then((m) => m.S.content.topics[0].id)");
  await go("practice/" + topic, "32-practice-topic", 900, true);
  await go("mock/final", "33-mock-intro");
  await go("day/999", "34-day-missing");
  await p.eval("localStorage.setItem('tdtt-theme','dark')");
  await go("plan", "35-plan-dark");
  await go("stats", "36-stats-dark", 900, true);
  await go("review", "37-review-dark");
  await p.eval("localStorage.setItem('tdtt-theme','light')");
  await p.size(390, 844);
  await go("plan", "38-plan-mobile");
  await go("stats", "39-stats-mobile", 900, true);
  await go("review", "40-review-mobile");
  await go("practice", "41-practice-mobile");
  await go("docs", "42-docs-mobile");

  // Bảng chọn mức chuyển động: trong bảng "Thêm" (màn hình hẹp) và mọc ra từ nút ở chân thanh bên (màn hình rộng)
  await p.goto(B + "?u=prefs-m#/plan", 1200);
  await p.click(".nav-more");
  await p.sleep(300);
  await p.shot("ui-51-mobile-sheet-motion");
  await p.size(1440, 900);
  await p.goto(B + "?u=prefs#/day/3/quiz", 1200);
  await p.click("#prefs-btn");
  await p.sleep(200);
  await p.shot("ui-50-motion-chooser");
  await p.key("Escape");
};
