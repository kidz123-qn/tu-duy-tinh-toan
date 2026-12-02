# Quy ước thiết kế

Tài liệu này ghi lại các quyết định về giao diện và chuyển động của trang, để lần sửa sau không phải đoán.
Giá trị cụ thể luôn nằm trong `static/css/tokens.css`; ở đây chỉ nói mỗi giá trị dùng để làm gì.

## 1. Phong cách IDE và bốn nguyên tắc

Từ 1/12/2026 trang mang dáng một trình soạn code (người học chọn, xem mockup ở `mockups/giao-dien-ide/`):

- **Khung trang** (hướng A "Workbench"): thanh biểu tượng bên trái (`.act`), cây lộ trình 28 ngày dạng thư mục
  (`#tree`, mỗi ngày là một "tệp"), các bước của buổi học là tab tệp, thanh trạng thái dưới đáy (`#statusbar`).
- **Trang Hôm nay** (hướng B "Terminal"): mỗi khối mở bằng một dòng lệnh (`$ tdtt hom-nay`, `$ git log --graph`…);
  lộ trình hiện như lịch sử git (ngày xong = xanh, hôm nay = HEAD màu vàng, kỳ thi = tag).
- **Nền tối là mặc định**; nền sáng vẫn có (nút ở thanh biểu tượng).

1. **Một điểm nhấn: lộ trình 28 ngày** ở ba dạng: cây lộ trình (mọi trang), lịch sử git (Hôm nay), đường chạy thu nhỏ
   (đầu trang Lộ trình và Buổi học). Mọi thứ còn lại giữ yên tĩnh.
2. **Bớt thẻ.** Khung thẻ (`.card`) chỉ dành cho vật thể tương tác: một câu hỏi, một bài, một đề thi.
   Nội dung để đọc thì dùng `.block` (tiêu đề + nội dung trên nền trang) và `.surface` (mặt trắng cho bảng, danh sách).
3. **Code là nhân vật chính.** Chữ đơn cách chỉ dùng cho code. Khối code và trình soạn được ưu tiên chỗ.
4. **Yên tĩnh khi làm bài.** Lúc gõ code, trong phòng thi thử, và mọi thao tác bằng phím đều không có hiệu ứng.

## 2. Màu

| Vai trò | Biến | Dùng cho |
|---|---|---|
| Chữ | `--fg` | Chữ, trạm và số ngày đã xong |
| Khung IDE | `--chrome` | Thanh biểu tượng, cây lộ trình, thanh tab, thanh trạng thái |
| Xanh lá "chạy" | `--ink` | Nút chính của mỗi màn hình (nút "chạy"), chữ `--ink-fg` |
| Xanh dương | `--accent` | Liên kết, lựa chọn đang bật (pill, radio, phương án đang chọn), viền focus |
| Vàng Python | `--hi` (chữ: `--hi-text`) | Chỉ một nghĩa: **bạn đang ở đây** (ngày hôm nay/HEAD, mục điều hướng và tab đang mở, câu đang làm, mục lục đang đọc) |
| Đạt / Sai | `--ok`, `--bad` | Kết quả chấm và việc đã xong: câu đúng/sai, ca thử, bài đã đạt, ngày đã xong, huy hiệu đã có |
| Cảnh báo | `--warn` | Nhắc việc cần chú ý (đến hạn ôn, bẫy thường gặp, mức "cần ôn thêm") |
| Lượng | `--heat-1..3` | Thang xanh lá kiểu "commit" cho lịch hoạt động (Hôm nay, Thống kê): nền sáng càng đậm, nền tối càng sáng là càng nhiều |

Quy tắc đi kèm:

- Mức độ khó (Mức 1–3) không tô xanh/đỏ: dùng chip trung tính có ba vạch.
- Chữ và con số luôn dùng màu chữ thường. Màu nằm trên vạch, ô, chấm; và luôn có số hoặc chú giải đi cùng.
- Chữ đặt trên nền `--ok` / `--bad` dùng `--on-ok` / `--on-bad` (hai nền sáng tối khác nhau).
- Không viết mã màu trực tiếp trong CSS của màn hình; thêm biến vào `tokens.css` cho cả hai nền.

## 3. Chữ, khoảng cách, bo góc

- Phông chữ đọc: **Be Vietnam Pro**. Phông đơn cách: **JetBrains Mono** (một tệp biến thiên), dùng cho code và khung IDE:
  nhãn `.lbl`, dòng lệnh `.cmd`, tab, cây lộ trình, thanh trạng thái, số liệu. Cả hai nằm trong `static/fonts/`, không tải
  từ mạng. Luôn tắt ghép ký tự (`font-variant-ligatures: none`) để `>=` không thành `≥`.
- Thang cỡ: 13 / 15 / 17 / 20 / 26 / 34 (`--fs-xs` … `--fs-2xl`). Văn bản lý thuyết tối đa khoảng 72 ký tự một dòng.
- Số trong cột và bộ đếm dùng `tabular-nums`; con số lớn đứng một mình (ô số liệu) thì không.
- Bo góc theo cấp: 5 (chip, ô nhỏ) / 8 (nút, ô nhập) / 10 (khối lớn). Bóng đổ chỉ cho thứ nổi trên trang
  (Pomodoro, hộp thoại, thông báo, bảng chọn, thanh phòng thi).
- Nhãn của khung IDE viết thường (`lộ trình`, `mục lục`), không in hoa. Câu chữ: không IN HOA, không nối bằng dấu chấm giữa ("A · B"); dùng dấu phẩy hoặc viết thành câu.
  Dấu ba chấm là `…`, ngoặc kép là `“ ”`.
- Cấp tiêu đề: mỗi trang một `h1`; khối ngay dưới nó là `h2` (CSS thu nhỏ cỡ chữ khi nằm trong thẻ); Markdown bắt đầu từ `h3`.

## 4. Thành phần

| Thành phần | Quy ước |
|---|---|
| Nút | `.btn` cao tối thiểu 40px (44px trên màn cảm ứng). Mỗi màn hình một `.btn.primary` màu mực cho việc chính |
| Nút chỉ có biểu tượng | `.icon-btn`, luôn có `aria-label` và `title` |
| Phím tắt | `keys("Ctrl", "Enter")` trong `util.js`; in ngay trên nút hoặc cạnh thứ nó điều khiển; ẩn trên màn cảm ứng |
| Trạng thái rỗng / lỗi | `emptyState(tiêu đề, giải thích, ...nút)` trong `views.js`: nói chuyện gì đang xảy ra rồi đưa nút đi tiếp |
| Ô số liệu | `tile(nhãn, số, dòng phụ, mẫu số)` trong dải `.tiles`; ô nào cũng có dòng phụ để cao bằng nhau |
| Vạch tỉ lệ | `bar(giá trị, tối đa, mức)`; phần tô dài ra bằng `scaleX`, không đổi `width` |
| Khối dòng lệnh | `cmd(lệnh, đối số, tiêu đề)` trong `home.js`: dòng `$ lệnh` chỉ để trang trí (`aria-hidden`), tiêu đề thật là `h2` ẩn |
| Thanh tiến độ một dòng | `meter(nhãn, tỉ lệ, giá trị, liên kết, lớp)` trong `home.js`; `next` = bước nên làm tiếp, `goal` = mục tiêu ngày |
| Huy hiệu | `store.badges()`: điều kiện và dòng "còn thiếu" tính từ tiến độ; Hôm nay hiện 6, Thống kê hiện đủ |
| Mục tiêu ngày | `store.todayGoal()`: mặc định 20 câu và 2 bài (`settings.goal`) |
| Vạch chia hai cột | `splitter(lưới, { key })` trong `split.js`; kéo được, có phím mũi tên, nhớ vị trí |
| Lựa chọn nhỏ | Nhóm radio (`role="radiogroup"`), cập nhật tại chỗ để không mất tiêu điểm |

Tên class đang được JavaScript và kiểm thử dùng (`.pomo-play`, `.rong-row`, `.nav-item`, `.grade-head`…) thì giữ nguyên:
đổi kiểu tại chỗ, chỉ thêm class mới.

## 5. Chuyển động

**Biến** (mọi chuyển động chỉ dùng các giá trị này):

| Biến | Giá trị | Dùng cho |
|---|---|---|
| `--ease-out` | `cubic-bezier(0.23, 1, 0.32, 1)` | Xuất hiện, biến mất, phản hồi thao tác |
| `--ease-in-out` | `cubic-bezier(0.77, 0, 0.175, 1)` | Vật di chuyển trên màn hình (gạch chân tab, mốc vàng) |
| `--ease-drawer` | `cubic-bezier(0.32, 0.72, 0, 1)` | Bảng trượt lên từ đáy |
| `--dur-press` | 120ms | Nhấn nút; mọi thứ rời đi |
| `--dur-page` | 140ms | Mờ chuyển khi đổi trang |
| `--dur-fast` | 160ms | Bảng nhỏ mọc ra, dấu tích, từng ca thử |
| `--dur-base` | 220ms | Mặc định: mục gập, hộp thoại, giải thích, đổi nền |
| `--dur-slow` | 320ms | Thông báo, bảng đáy, vạch tỉ lệ, mốc vàng trượt |

**Quy tắc:**

1. Chỉ chuyển động `transform` và `opacity` (ngoại lệ: chiều cao của mục gập, `clip-path` cho dấu tích).
2. Không `transition: all`, không `ease-in`, không bắt đầu từ `scale(0)`.
3. **Thao tác bằng phím thì tức thì.** Trước khi chạy hiệu ứng, hỏi `fromPointer(e)` hoặc `byPointer()` trong `motion.js`.
   Ngoại lệ duy nhất là hai khoảnh khắc hiếm (đạt bài lần đầu, xong buổi học): chúng chạy dù dùng phím hay chuột.
4. Rời đi nhanh hơn xuất hiện. Bảng nhỏ mọc ra từ đúng chỗ nút bấm (`transform-origin`); hộp thoại thì ở giữa.
5. Một nhóm phần tử hiện lần lượt thì khoảng cách ngắn dần, tổng không quá 0,3 giây, và không chặn thao tác (`stagger()`).
6. Kiểu `:hover` nằm trong `@media (hover: hover)`.

**Ba mức** (thuộc tính `data-motion` trên `<html>`, người học chọn ở chân thanh bên, lưu ở `localStorage` khoá `tdtt-motion`):

| Mức | Ý nghĩa |
|---|---|
| `full` | Mọi hiệu ứng |
| `reduce` | Chỉ đổi độ mờ; bỏ dịch chuyển, co giãn, độ trễ. `play()` tự lọc; trong CSS, phần dịch chuyển đặt dưới `[data-motion="full"]` |
| `off` | Không hiệu ứng nào |

Chưa chọn thì theo cài đặt "giảm chuyển động" của hệ điều hành.

**Các chuyển động đang có:**

| Chỗ | Chuyển động | Vì sao |
|---|---|---|
| Nút bấm | Lún `scale(.97)`, 120ms | Phản hồi |
| Đổi trang, đổi nền | Cả trang mờ chuyển 140ms / 220ms (View Transitions) | Tránh nội dung nhảy |
| Tab buổi học | Vạch vàng ở mép trên tab trượt 220ms | Liên hệ không gian |
| Mục gập | Chiều cao + độ mờ 220ms, mũi tên xoay | Chỉ trạng thái |
| Trắc nghiệm | Dấu tích vẽ ra 160ms, giải thích hiện 220ms sau 60ms | Phản hồi |
| Chấm bài code | Dòng tổng kết trước, các ca thử theo sau | Phản hồi |
| Đạt bài lần đầu | Nhãn "Đã đạt" nở ra, bộ đếm nhảy một nhịp | Niềm vui nhỏ, hiếm |
| Xong buổi học | Trạm tô đầy, mốc vàng trượt sang trạm kế, ngọn lửa bật một nhịp | Ăn mừng, mỗi ngày một lần |
| Kết quả thi thử | Điểm đếm lên 0,6 giây | Hiếm |
| Thông báo, hộp thoại, bảng Pomodoro, bảng chọn, bảng "Thêm" | Xuất hiện từ đúng hướng của nó, rời đi cùng hướng | Liên hệ không gian |
| Lúc tải trang | Khung xương nhịp sáng tối | Chờ có hình |

**Cố ý không có:** gõ code và tô màu cú pháp, mọi phím tắt, sang câu trắc nghiệm kế, danh sách và bộ lọc 413 bài,
chữ số đồng hồ, phòng thi thử, thanh và ô ở Thống kê, hiệu ứng khi cuộn, nâng thẻ khi rê chuột.

## 6. Khả năng tiếp cận

- Viền focus (`:focus-visible`) ở mọi phần tử tương tác; có nút "Tới nội dung chính".
- Tương phản chữ đạt mức AA ở cả hai nền, kể cả chữ trên ô lịch (kiểm thử đo trực tiếp).
- Vùng bấm tối thiểu 40px; trên màn cảm ứng nút 44px, ô câu hỏi 40px.
- Hộp thoại giữ tiêu điểm bên trong và trả lại khi đóng; Escape luôn đóng ngay.
- Thông báo dùng `aria-live`; vùng kết quả chạy thử / chấm bài cũng vậy.
- Kéo vạch chia có phương án bằng phím. Khối code mang `translate="no"` để trình duyệt không tự dịch.

## 7. Màn hình hẹp

- Dưới 1100px: trang bài code thành một cột, vạch chia ẩn.
- Dưới 1180px: tab Lý thuyết bỏ mục lục bên phải.
- Dưới 860px: thanh biểu tượng thành thanh tab dưới đáy (mục có `tab: true` trong `app.js`) và bảng "Thêm"; cây lộ trình
  và thanh trạng thái ẩn; thanh tiến độ ở Hôm nay xếp hai dòng;
  bảng chủ đề ở Thống kê thành danh sách; đường chạy thu nhỏ chỉ để xem.

## 8. Kiểm thử giao diện

```
node tools/ui/all.mjs                 # mọi kịch bản, khoảng 6 phút
node tools/ui/all.mjs quick           # bỏ hai kịch bản dài
node tools/ui/run.mjs tools/ui/shots.mjs <thư-mục>   # chụp mọi màn hình (sáng, tối, di động)
node tools/ui/compare.mjs <trước> <sau>              # so hai bộ ảnh từng điểm ảnh
```

| Kịch bản | Kiểm gì |
|---|---|
| `shell` | Khung trang, thanh bên, thông báo, hộp thoại, mục gập, mức chuyển động |
| `screens` | Từng màn hình: đường chạy thu nhỏ, phím tắt, vạch chia, kết quả chấm, Thống kê, trạng thái rỗng, quy ước chữ |
| `motion` | Từng chuyển động: đúng thời lượng và đường cong, bằng phím thì tức thì, mức Giảm / Tắt |
| `perf` | Khung hình và tác vụ dài khi cuộn 413 bài, đổi trang, trả lời, chấm bài, kéo vạch chia |
| `rong`, `rong-sweep` | Mục Luyện rồng; mở lần lượt cả 413 trang bài |
| `pomodoro`, `sounds`, `callback` | Đồng hồ, âm báo, gọi quay lại học |

Mỗi kịch bản chạy trên một máy chủ thử riêng (cổng 8765) với dữ liệu tạm, nên tiến độ thật trong `data/progress.json`
không bị đụng tới. Sau khi sửa giao diện: chạy `quick`, chụp lại ảnh và xem bằng mắt ở cả nền sáng, nền tối và di động.

## 9. Chỗ cố ý không theo hướng dẫn chung

- **Ngày tháng tự định dạng** ("Thứ Hai, 23/11") thay vì `Intl.DateTimeFormat`: trang chỉ có tiếng Việt.
- **Bộ lọc không nằm trong địa chỉ trang:** trang chỉ có một người dùng trên một máy; bộ lọc Luyện rồng được giữ trong suốt lần mở trang.
- **Không chặn cuộn quá đà của trình duyệt** (`overscroll-behavior` trên `<html>`): làm vậy sẽ tắt luôn cử chỉ vuốt để quay lại.
- **Mờ chuyển khi đổi trang áp lên cả trang**, không riêng vùng nội dung: tách riêng thì nội dung bị trượt dọc khi trang cũ đang cuộn dở.
