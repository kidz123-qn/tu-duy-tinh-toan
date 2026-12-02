# Tư duy tính toán — trang ôn tập mỗi ngày

Trang web chạy trên máy của bạn để ôn học phần Tư duy tính toán (UET.COM1050, Python):
lộ trình 28 ngày, trắc nghiệm đoán kết quả, bài lập trình được chấm tự động, ôn lại câu sai
theo lịch, và thi thử có bấm giờ. Lộ trình chi tiết ở [CURRICULUM.md](CURRICULUM.md).

## Chạy

Cần Python 3.10 trở lên, không cần cài thêm gì.

**Cách thường dùng (Windows):** bấm đúp `start.bat`. Máy chủ chạy nền và trình duyệt tự mở
<http://127.0.0.1:8000>. Không cần giữ cửa sổ nào mở; muốn dừng thì bấm đúp `stop.bat`.
Bấm `start.bat` khi máy chủ đã chạy thì chỉ mở lại trang, không chạy thêm bản thứ hai.

Hoặc dùng dòng lệnh:

```
python server.py --background     # chạy nền (giống start.bat)
python server.py --status         # đang chạy không, ở địa chỉ nào
python server.py --stop           # dừng (giống stop.bat)
python server.py                  # chạy ngay trong cửa sổ này, dừng bằng Ctrl+C
```

| Tuỳ chọn | Ý nghĩa |
|---|---|
| `--port 9000` | Dùng cổng khác (mặc định 8000; nếu bận sẽ tự thử các cổng kế tiếp) |
| `--no-browser` | Không tự mở trình duyệt |
| `--data-dir <thư mục>` | Lưu tiến độ ở nơi khác |

Máy chủ rất nhẹ (khoảng 30–35 MB RAM). Khi chạy nền, nhật ký lỗi nằm ở `data/server.log`.

Trang không cần Internet: không tải phông chữ hay thư viện nào từ bên ngoài.

## Có gì trong trang

| Mục | Dùng để |
|---|---|
| Hôm nay | Buổi học hôm nay theo từng bước, mục tiêu ngày, lộ trình dạng lịch sử git, câu đến hạn ôn, lịch hoạt động 12 tuần, huy hiệu |
| Lộ trình | 28 ngày chia hai giai đoạn; ngày nào cũng mở được |
| Buổi học | Bốn bước: lý thuyết → trắc nghiệm → lập trình → hoàn thành. Dưới mỗi mục lý thuyết có 2–3 câu kiểm tra nhanh, chọn lại mỗi lần mở trang |
| Ôn câu sai | Câu trả lời sai quay lại sau 1 ngày, rồi 2, 4, 7, 14 ngày nếu trả lời đúng |
| Luyện theo chủ đề | Buổi luyện 4 bước: nhắc lại lý thuyết → ví dụ mẫu → trắc nghiệm từ cơ bản đến nâng cao → lập trình. Ưu tiên câu chưa gặp; có câu số liệu sinh ngẫu nhiên để không thuộc đáp án |
| Luyện rồng | Bộ bài lập trình cơ bản "Bí kíp luyện rồng" (codefun.vn) viết lại cho Python, xếp theo 7 phần của sách. Mỗi bài: ví dụ của sách, chấm tự động, hướng tư duy mở dần từng bước, đáp án kèm phân tích. Lọc theo trạng thái, mức, tên hoặc số bài |
| Thi thử | Ba đề lập trình 90 phút và đề trắc nghiệm cuối kỳ 40 câu trong 60 phút |
| Sân chơi code | Chạy thử bất kỳ đoạn Python nào |
| Thống kê | Sáu con số chính, tỉ lệ đúng theo chủ đề (xếp được theo chủ đề yếu nhất), lịch 28 ngày gần đây, lịch sử thi thử |
| Tài liệu | Slide từng bài giảng, nguồn đọc thêm, hình thức đánh giá, sao lưu và nhập lại tiến độ |
| Đồng hồ Pomodoro | Góc trên bên phải của mọi trang (`Alt+P` để mở): phiên tập trung, nghỉ ngắn, nghỉ dài, âm báo |

Phím tắt trong trình soạn code: `Ctrl+Enter` chạy thử, `Ctrl+Shift+Enter` chấm bài,
`Tab` / `Shift+Tab` thụt lề. Trong trắc nghiệm: phím `A`–`E` hoặc `1`–`5` chọn phương án, `Enter` kiểm tra
và sang câu kế. Mọi thao tác bằng phím đều tức thì, không có hiệu ứng.

## Giao diện

- **Kiểu IDE:** bên trái là thanh biểu tượng (điều hướng) và cây lộ trình 28 ngày; dưới đáy là thanh trạng thái
  (chuỗi ngày học, ngày đang học, câu đến hạn, số ngày tới kỳ thi). Rê chuột lên biểu tượng để xem tên mục.
- **Nền tối / sáng:** nền tối là mặc định; nút mặt trời ở cuối thanh biểu tượng đổi sang nền sáng.
- **Ẩn cây lộ trình:** nút dưới cùng của thanh biểu tượng ẩn cây lộ trình để rộng chỗ gõ code.
- **Vạch chia kéo được** giữa đề bài và trình soạn (kéo chuột, hoặc phím mũi tên khi vạch đang được chọn;
  bấm đúp để về mặc định). Trang nhớ vị trí đã chọn.
- **Mức chuyển động:** nút thanh trượt ở cuối thanh biểu tượng có bốn lựa chọn: Theo máy, Đầy đủ, Giảm (chỉ mờ dần,
  không dịch chuyển) và Tắt.
- **Điện thoại và màn hình hẹp:** thanh tab dưới đáy gồm Hôm nay, Lộ trình, Ôn câu sai, Luyện rồng và nút
  "Thêm" cho các mục còn lại.

Quy ước thiết kế (màu, chữ, chuyển động, cách kiểm thử giao diện) nằm ở [DESIGN.md](DESIGN.md).

## Bản Android (chạy ngoại tuyến trên điện thoại)

Tệp cài đặt: `mobile/dist/tu-duy-tinh-toan.apk`. App chạy hoàn toàn trên điện thoại, không cần máy tính
hay Internet: nội dung đóng gói sẵn, code Python chạy và được chấm ngay trong app (Pyodide, Python 3.13
biên dịch sang WebAssembly), dùng đúng bộ chạy bài `app/sandbox_runner.py` của máy chủ.

**Cài lên điện thoại:** gửi tệp APK sang điện thoại (Zalo, Google Drive, cáp USB…), mở tệp, cho phép
"cài ứng dụng không rõ nguồn gốc" khi được hỏi. Bản mới cài đè lên bản cũ, tiến độ giữ nguyên.

**Tiến độ:** lưu trong bộ nhớ của app, mỗi ngày giữ một bản sao. Lần mở đầu tiên app bắt đầu từ tiến độ của
máy tính tại lúc đóng gói. Sau đó hai bên là hai bản riêng; muốn chuyển, dùng mục Tài liệu: *Tải tệp sao lưu*
ở máy này (trên điện thoại sẽ mở bảng chia sẻ) rồi *Nhập từ tệp* ở máy kia. Gỡ app là mất tiến độ trên điện thoại.

**Khác với bản máy tính:**
- Giới hạn thời gian: 10 giây mỗi lần chạy thử, 20 giây mỗi lần chấm (máy tính: 5 và 6 giây), vì Python
  trong WebAssembly trên điện thoại chậm hơn. Lần chạy đầu tiên sau khi mở app chờ thêm vài giây để nạp Python.
- Câu hỏi số liệu ngẫu nhiên lấy từ kho khoảng 2.700 câu sinh sẵn lúc đóng gói (máy tính sinh mới mỗi lần).
- Màn hình cảm ứng có hàng phím phụ dưới trình soạn code: Tab, bỏ thụt lề và các dấu hay dùng trong Python.
- Đồng hồ Pomodoro không gửi thông báo hệ thống (WebView của Android không hỗ trợ); âm báo vẫn kêu khi app đang mở.

**Đóng gói lại sau khi sửa nội dung hoặc giao diện:**

```
cd mobile && npm install && cd ..       # lần đầu
python tools/build_mobile.py --apk      # dựng mobile/www rồi build APK (lần đầu Gradle tải khoảng 1 GB)
python tools/build_mobile.py --apk --install   # build xong cài luôn qua cáp USB (bật Gỡ lỗi USB)
python tools/build_mobile.py            # chỉ dựng mobile/www để thử trong Chrome
UI_STATIC=mobile/www node tools/ui/run.mjs tools/ui/tests/mobile.mjs   # kiểm thử bản điện thoại
```

Cần Node.js, JDK 21 và Android SDK (mặc định ở `E:\Android\Sdk`, xem đầu tệp `tools/build_mobile.py`).
Mã nguồn riêng của bản Android nằm trong `mobile/src/`: `offline.js` thay cho máy chủ, `py.js` và
`pyworker.js` chạy và chấm code, `mobile.css` chừa chỗ cho thanh trạng thái.

## Tiến độ được lưu ở đâu

`data/progress.json`. Mỗi ngày máy chủ giữ một bản sao trong `data/backups/` (14 bản gần nhất).
Mục Tài liệu có nút tải tệp sao lưu, nhập lại và xoá tiến độ.

## Cấu trúc thư mục

```
server.py              máy chủ HTTP (chỉ dùng thư viện chuẩn)
app/
  content_loader.py    nạp nội dung từ content/
  grader.py            chạy và chấm bài trong tiến trình riêng, có giới hạn thời gian
  qgen.py, genlib.py   sinh câu hỏi có số liệu ngẫu nhiên (đáp án lấy bằng cách chạy code thật)
  sandbox_runner.py    đoạn mã chạy bên trong tiến trình đó
content/
  curriculum.py        khung 28 ngày, chủ đề, cấu hình đề cuối kỳ
  days/dayNN.py        lý thuyết, trắc nghiệm, bài lập trình của từng ngày
  checks/dayNN.py      kho câu kiểm tra nhanh cho từng mục lý thuyết của ngày đó
  bank/<chủ đề>.py     ngân hàng luyện tập theo chủ đề: tóm tắt, ví dụ, câu hỏi theo mức, hàm sinh câu hỏi
  rong/parts.py        nguồn và các phần của bộ "Bí kíp luyện rồng"
  rong/rNN.py          bài của bộ đó theo thứ tự trong sách (đề, đáp án, hướng tư duy, ca thử)
  mocks.py             ba đề thi thử lập trình
  reserve.py           câu trắc nghiệm dự trữ cho đề cuối kỳ
  FORMAT.md            quy ước viết nội dung
static/                giao diện (HTML, CSS, JavaScript thuần; không thư viện ngoài, không bước build)
  index.html           khung trang; đặt nền sáng/tối và mức chuyển động trước khi vẽ
  css/tokens.css       màu, chữ, bo góc, thời lượng và đường cong chuyển động (mọi tệp khác chỉ dùng các biến này)
  css/base.css         nền tảng và khung trang (thanh bên, thanh tab màn hình hẹp)
  css/components.css   nút, chip, thẻ, code, mục gập, trình soạn, Pomodoro, thông báo, hộp thoại
  css/views.css        kiểu riêng của từng màn hình và phần cho màn hình hẹp, màn hình cảm ứng
  css/motion.css       chuyển động khai báo bằng CSS, theo ba mức full / reduce / off
  fonts/               phông Be Vietnam Pro và JetBrains Mono (giấy phép OFL), dùng được khi không có Internet
  js/app.js            khởi động, điều hướng, thanh bên, bảng chọn mức chuyển động
  js/store.js          dữ liệu và tiến độ; js/util.js: tạo phần tử, Markdown, thông báo, hộp thoại
  js/motion.js         mức chuyển động và các hàm chuyển động dùng chung
  js/home.js, views.js, stats.js, rong.js, mock.js    các màn hình
  js/quiz.js, checks.js, exercise.js, editor.js       trắc nghiệm, kiểm tra nhanh, bài code, trình soạn
  js/route.js, split.js, pomodoro.js                  đường chạy thu nhỏ, vạch chia kéo được, đồng hồ
tools/validate.py      kiểm tra nội dung
tools/test_grader.py   kiểm thử bộ chấm
tools/test_server.py   kiểm thử máy chủ HTTP
tools/ui/              kiểm thử giao diện bằng Chrome không màn hình (cần Node.js và Chrome)
tools/build_mobile.py  đóng gói bản Android
mobile/                bản Android: src/ (mã riêng), www/ (thư mục web được dựng), android/ (dự án Gradle), dist/ (tệp APK)
DESIGN.md              quy ước thiết kế và chuyển động
```

## Sửa hoặc thêm nội dung

Nội dung là các tệp Python chỉ chứa dữ liệu, mô tả ở [content/FORMAT.md](content/FORMAT.md).
Máy chủ tự nạp lại khi tệp thay đổi, chỉ cần tải lại trang. Sau khi sửa, chạy:

```
python tools/validate.py            # tất cả
python tools/validate.py 4 5        # chỉ ngày 4 và 5
python tools/validate.py rong        # bộ Luyện rồng (hoặc rong:r03 cho một tệp)
```

Bộ kiểm tra chạy thật từng câu "đoạn code in ra gì?" để đối chiếu đáp án, và chạy lời giải mẫu
của từng bài lập trình qua mọi ca thử. Các câu khái niệm thuần (không có code để chạy) không được
máy đối chiếu; nếu thấy câu nào sai so với bài giảng của lớp, hãy sửa trong tệp ngày tương ứng.

Kiểm thử riêng bộ chấm (bài sai, lỗi cú pháp, lặp vô hạn phải bị bắt đúng cách):

```
python tools/test_grader.py
python tools/test_server.py     # máy chủ HTTP: từ chối đúng cách, lưu tiến độ, giữ mã phiên
```

Kiểm thử giao diện (khoảng 6 phút; mỗi kịch bản tự mở một máy chủ thử ở cổng 8765 với dữ liệu tạm,
không đụng tới tiến độ thật):

```
node tools/ui/all.mjs               # mọi kịch bản
node tools/ui/all.mjs quick         # bỏ hai kịch bản dài
node tools/ui/all.mjs motion perf   # chỉ các kịch bản nêu tên
```

## An toàn

Máy chủ chạy code Python do bạn viết, nên nó chỉ lắng nghe trên `127.0.0.1` và chỉ nhận yêu cầu
từ chính trang của nó (kiểm tra địa chỉ, nguồn gốc và mã phiên). Code của bạn chạy bằng chính
Python trên máy, trong một thư mục tạm, với giới hạn 5 giây và (trên Windows) trần 384 MB bộ nhớ,
tối đa 2 bài chạy cùng lúc; nó **không** bị cô lập khỏi hệ thống tệp, nên đừng dán vào đây code
lạ mà bạn không hiểu.

## Nguồn

Nội dung bám theo slide chính thức của học phần, học kỳ 1 năm 2025–2026:
<https://uet-iai-course.github.io/computational-thinking/2526-1/>. Câu hỏi và bài tập do trang
này tự biên soạn dựa trên slide, không phải đề thi thật.
