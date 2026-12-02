# Lộ trình ôn tập Tư duy tính toán (UET.COM1050) — 28 ngày

Lộ trình này được dựng từ slide chính thức của học phần (học kỳ 1, 2025–2026) và
được điều chỉnh theo tình trạng của bạn: **đã nắm cơ bản (if/for đơn giản), yếu từ hàm
và list/dict trở đi, mỗi ngày học 60–90 phút, kỳ thi gần nhất còn dưới 2 tuần**.

## 1. Học phần này thi cái gì?

| Hạng mục | Tỉ trọng | Hình thức |
|---|---|---|
| Chuyên cần | 10% | Quiz trên Canvas |
| Kỹ năng lập trình hàng tuần | 30% | 10 bài test **offline, tự code** |
| Thi tiến độ lần 1 và lần 2 | 15% + 15% | **Lập trình offline, không Internet** |
| Thi cuối kỳ | 30% | **Trắc nghiệm trên giấy**, không Internet |

Hai điều rút ra:

1. **60% điểm là tự viết code khi không có AI và không có mạng.** Đọc slide hay xem lời giải
   không tạo ra kỹ năng này; chỉ có tự gõ, tự chạy, tự sửa lỗi mới tạo ra.
2. **30% điểm là đọc code và đoán kết quả trên giấy.** Thi cuối kỳ không có máy để chạy thử,
   nên phải luyện "chạy code trong đầu": truy vết biến, đếm số lần lặp, nhận ra lỗi.

Vì vậy mỗi buổi học trong lộ trình đều có đủ hai phần: **trắc nghiệm đoán kết quả** và
**bài lập trình được chấm tự động**.

## 2. Nội dung học phần (theo slide)

| Bài | Chủ đề | Ngày học trong lộ trình |
|---|---|---|
| 1 | Giới thiệu Tư duy tính toán (phân rã, nhận dạng mẫu, trừu tượng hóa, thuật toán) | 12 |
| 2 | AI hỗ trợ lập trình (prompt, cạm bẫy, dùng AI có trách nhiệm) | 12 |
| 3 | Toán tử, biểu thức, nhập – xuất | 1, 2 |
| 4 | Câu lệnh điều kiện, truy vết, kiểm thử | 3 |
| 5 | Vòng lặp for, range, mẫu tích luỹ, danh sách lồng nhau | 4, 5 |
| 7 | Hàm, mô-đun, đặc tả, kiểm thử | 6, 7 |
| 8 | List, Tuple, Dictionary | 8, 9, 10 |
| 8a | Iterable và Set | 11 |
| 9 | Tìm kiếm và sắp xếp | 15, 16, 17 |
| 10 | Lớp, phương thức, lớp con | 18, 19 |
| 11 | Đệ quy | 20, 21 |
| 11a | Vòng lặp while | 22 |
| 12 | Ngoại lệ và gỡ lỗi | 23, 24 |
| 13 | Đọc/ghi tệp | 25 |
| 15 | Thư viện Python phổ biến | 26 |

## 3. Cấu trúc một buổi (khoảng 75 phút)

| Thời lượng | Việc làm | Mục đích |
|---|---|---|
| 5 phút | Ôn lại các câu đã sai đến hạn | Lặp lại ngắt quãng: câu sai quay lại sau 1, 2, 4, 7, 14 ngày |
| 12–18 phút | Đọc phần lý thuyết và các bẫy thường gặp | Hiểu từng khái niệm mới: nó dùng để làm gì, Python làm gì từng bước, chỗ nào dễ hiểu sai |
| 20 phút | 12 câu trắc nghiệm, đa số là "đoạn code in ra gì?" | Luyện kỹ năng thi cuối kỳ |
| 35–40 phút | 3 bài lập trình (dễ → vừa → thử thách), chấm tự động | Luyện kỹ năng thi tiến độ |
| 2 phút | Đánh dấu hoàn thành | Giữ chuỗi ngày học |

Quy tắc khi luyện: **không dùng AI, không tra mạng** trong lúc làm bài. Bí thì mở gợi ý từng
bước; chỉ xem lời giải sau khi đã thử nghiêm túc, và tự gõ lại lời giải chứ không dán.

## 4. Giai đoạn 1 — Nước rút cho Thi tiến độ 1 (Ngày 1–14)

Phạm vi: Bài 3 → 8a. Ba ngày đầu đi nhanh vì bạn đã có nền; từ Ngày 4 trở đi là trọng tâm.

| Ngày | Chủ đề | Bài giảng | Sau buổi này bạn làm được |
|---|---|---|---|
| 1 | Biểu thức, kiểu dữ liệu và toán tử | Bài 3 | Tính đúng `/`, `//`, `%`, `**`; thuộc độ ưu tiên; ép kiểu không lỗi |
| 2 | Nhập – xuất và xử lý chuỗi | Bài 3 | Đọc input nhiều giá trị, in đúng định dạng bằng f-string, cắt và tách chuỗi |
| 3 | Rẽ nhánh và thiết kế ca kiểm thử | Bài 4 | Viết if/elif/else lồng nhau; phân biệt nhiều `if` với `elif`; chọn ca thử theo quy tắc 1–2–0 |
| 4 | Vòng lặp for, range và mẫu tích luỹ | Bài 5 | Dùng `range` ba tham số; viết mẫu tích luỹ cho tổng, đếm, lớn nhất, ghép chuỗi |
| 5 | Lặp theo chỉ số, vòng lặp lồng nhau, danh sách 2D | Bài 5 | Sửa list tại chỗ; duyệt bảng 2D; hiểu slicing chỉ sao chép cấp trên cùng |
| 6 | Hàm: tham số, return, phạm vi biến | Bài 7 | Phân biệt `return` và `print`; giải thích `None`, biến cục bộ, `global`, call stack |
| 7 | Mô-đun, đặc tả, assert và TDD | Bài 7 | Viết docstring đúng chuẩn; viết test bằng `assert` trước khi code; làm bài mini thi thử |
| 8 | List chuyên sâu | Bài 8 | Dùng thành thạo slicing và các phương thức; tránh bẫy alias (hai tên, một list) |
| 9 | Tuple, unpacking và list comprehension | Bài 8, 3 | Trả về nhiều giá trị; hoán đổi; viết comprehension có điều kiện |
| 10 | Dictionary | Bài 8 | Tra cứu an toàn bằng `get`; đếm tần suất; duyệt `items()`; dict lồng nhau |
| 11 | Set, Iterable và chọn cấu trúc dữ liệu | Bài 8a | Loại trùng bằng set; phân biệt sequence, iterable, iterator; chọn đúng list/tuple/dict/set |
| 12 | Giải bài toán tổng hợp theo 4 bước tư duy tính toán | Bài 1, 2 | Phân rã một đề bài dài thành các hàm nhỏ; nắm chắc lý thuyết Bài 1–2 cho phần trắc nghiệm |
| 13 | **Thi thử Tiến độ 1 — Đề A** | Bài 3–8a | Làm 4 bài trong 90 phút, không gợi ý, rồi chữa bài |
| 14 | **Thi thử Tiến độ 1 — Đề B** và tổng ôn câu sai | Bài 3–8a | Làm đề thứ hai, dọn sạch hàng chờ câu sai trước ngày thi |

Nếu ngày thi đến sớm hơn 14 ngày: học 2 buổi mỗi ngày ở các Ngày 1–3 (phần bạn đã vững),
giữ nguyên nhịp ở Ngày 4–11, và **không bỏ** hai đề thi thử.

## 5. Giai đoạn 2 — Hoàn thiện cho Thi tiến độ 2 và Cuối kỳ (Ngày 15–28)

Phạm vi: Bài 9 → 15, cộng tổng ôn toàn khóa.

| Ngày | Chủ đề | Bài giảng | Sau buổi này bạn làm được |
|---|---|---|---|
| 15 | Tìm kiếm tuyến tính và nhị phân | Bài 9 | Truy vết `left`, `right`, `mid` từng bước; nêu điều kiện và độ phức tạp của mỗi cách |
| 16 | Bubble, Selection, Insertion sort | Bài 9 | Viết lại ba thuật toán từ trí nhớ; cho biết mảng sau mỗi lượt |
| 17 | Merge sort, Quick sort và độ phức tạp | Bài 9 | Trộn hai dãy đã sắp xếp; truy vết `partition`; thuộc bảng so sánh thuật toán |
| 18 | Lớp, `__init__`, `self`, `__str__`/`__repr__` | Bài 10 | Tự định nghĩa lớp có thuộc tính và phương thức; giải thích lỗi khi quên `self` |
| 19 | Kế thừa, ghi đè, `super()`, `__eq__` | Bài 10 | Áp dụng quy tắc tìm phương thức từ dưới lên; phân biệt `is` và `==`, `isinstance` và `type` |
| 20 | Đệ quy cơ bản | Bài 11 | Chỉ ra base case và recursive case; vẽ call stack; nhận ra đệ quy vô hạn |
| 21 | Fibonacci, dữ liệu lồng nhau, chia để trị | Bài 11 | Đếm số lời gọi đệ quy; xử lý list lồng nhau độ sâu bất kỳ |
| 22 | Vòng lặp while và break | Bài 11a | Thiết kế vòng lặp theo "4 câu hỏi"; truy vết while; đổi for thành while |
| 23 | Ngoại lệ: try, except, finally, raise | Bài 12 | Dự đoán nhánh nào chạy; biết ngoại lệ lan truyền theo call stack |
| 24 | Assert và gỡ lỗi có phương pháp | Bài 12, 4 | Tìm lỗi bằng truy vết (trace) và theo dõi (watch); dùng assert cho tiền điều kiện |
| 25 | Đọc/ghi tệp | Bài 13 | Chọn đúng mode `r`/`w`/`a`; dùng `with`; đọc CSV bằng `split`; dùng `os.path` |
| 26 | Thư viện Python phổ biến | Bài 15 | Thuộc các hàm `math`, `random`, `datetime` hay hỏi; phân biệt `.loc` và `.iloc`; chọn đúng loại biểu đồ |
| 27 | **Thi thử Tiến độ 2** | Bài 9–13 | Làm 4 bài trong 90 phút về tìm kiếm, lớp, đệ quy, ngoại lệ |
| 28 | **Thi thử Cuối kỳ** | Toàn khóa | 40 câu trắc nghiệm trong 60 phút, xem điểm theo từng chủ đề |

## 6. Mốc tự kiểm tra

- **Hết Ngày 7:** làm được bài mini thi thử (2 bài, 30 phút) mà không cần gợi ý.
- **Ngày 13–14:** mỗi đề thi thử Tiến độ 1 đạt từ 3/4 bài trở lên. Bài nào trượt thì quay lại
  đúng ngày học chủ đề đó làm lại bài mức 2 và 3.
- **Ngày 27:** thi thử Tiến độ 2 đạt từ 3/4 bài.
- **Ngày 28:** thi thử Cuối kỳ đạt từ 32/40. Chủ đề nào dưới 70% thì vào mục *Luyện theo chủ đề*.

## 7. Giả định và cách điều chỉnh

- Tôi suy ra kỳ thi gần nhất là **Thi tiến độ lần 1** (lập trình, phạm vi tới Bài 8) dựa trên
  lịch năm học trước: tuần 12 học Bài 7, tuần 13 thi tiến độ. Nếu kỳ thi gần nhất của bạn là
  kỳ khác, mọi ngày trong trang web đều mở sẵn nên bạn có thể học theo thứ tự khác, và dùng mục
  *Luyện theo chủ đề* cùng *Thi thử* cho đúng phạm vi.
- Slide tôi dùng là của học kỳ 1 năm 2025–2026. Nếu giảng viên của bạn thêm hay bớt nội dung,
  hãy ưu tiên theo lớp.
- Hình thức chi tiết của bài thi tiến độ (nộp hàm hay đọc/in dữ liệu) không được công bố, nên
  bài tập có cả hai dạng: viết hàm theo đặc tả, và chương trình đọc `input()` rồi `print()`.

## 8. Nguồn tài liệu

- Slide học phần: <https://uet-iai-course.github.io/computational-thinking/2526-1/>
- Mã nguồn slide: <https://github.com/uet-iai-course/computational-thinking>
- Giáo trình chính, bản đọc miễn phí: Allen Downey, *Think Python* (3rd ed.),
  <https://allendowney.github.io/ThinkPython/>
- Slide học phần dùng nhiều ví dụ theo phong cách môn CS 1110 của Cornell; kho đề thi cũ có lời
  giải của môn đó là nguồn luyện thêm tốt: <https://www.cs.cornell.edu/courses/cs1110/2022sp/exams>
  (đề từ 2017 trở về trước dùng Python 2).
- Xem code chạy từng bước: <https://pythontutor.com/>
- Minh họa thuật toán sắp xếp: <https://visualgo.net/en/sorting>
