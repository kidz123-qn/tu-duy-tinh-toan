from genlib import run, options

BANK = dict(
    topic="lib",
    recap=r'''
**Thư viện** là tập hợp các module chứa hàm, lớp, phương thức để tái sử dụng code. Có hai loại:

| Loại | Đặc điểm | Ví dụ |
|---|---|---|
| Thư viện chuẩn | Có sẵn trong mọi bản cài Python | `math`, `random`, `datetime` |
| Thư viện ngoài | Phải cài bằng `pip` từ PyPI | `pandas`, `matplotlib`, `numpy` |

Slide gợi ý: ưu tiên thư viện chuẩn khi đủ dùng, dùng thư viện ngoài khi cần năng lực chuyên sâu.

**`math`:** `pi`, `e`; `ceil` (làm tròn lên), `floor` (làm tròn xuống), `trunc` (cắt phần thập phân, về
phía 0 — khác `floor` với số âm); `pow` luôn trả về `float`; `sqrt` cần đối số không âm.

**`random`:** `random()` cho số thực trong `[0, 1)`; `randint(a, b)` gồm **cả** `a` và `b`;
`choice(dãy)` chọn một phần tử; `shuffle(list)` xáo **tại chỗ** và trả về `None`.

**`datetime`:** `datetime.now()`; `date(năm, tháng, ngày)`, `time(giờ, phút, giây)`,
`datetime(...)`; `timedelta(days=..., hours=..., weeks=...)` là một **khoảng thời gian**, cộng trừ được
với ngày giờ; hiệu hai ngày là một `timedelta` (`.days`). `strftime` đổi thời gian thành chuỗi:
`%Y` năm, `%m` tháng, `%d` ngày, `%H` giờ, `%M` phút, `%S` giây, `%A` tên thứ.

**`pip`:** `pip install <gói>`, `pip list`, `pip uninstall <gói>`, `pip install --upgrade <gói>` (cẩn thận tương thích).

**matplotlib** (`import matplotlib.pyplot as plt`): chuẩn bị dữ liệu → vẽ → `plt.show()`.
`plot` (đường: biến thiên theo trục liên tục), `bar` (cột: so sánh nhóm rời rạc), `pie` (tròn: tỉ trọng
phần trong tổng, `autopct` hiện phần trăm), `hist` (phân phối, `bins` là số khoảng). Thêm
`title`, `xlabel`, `ylabel`; `label=...` + `legend()` khi có nhiều đường.

**pandas** (`import pandas as pd`): `Series` (values + index), `DataFrame` (bảng hàng × cột).
Tạo từ CSV (`pd.read_csv`), dict, Series. `head`/`tail`; `.loc` theo **nhãn** (slice gồm biên phải),
`.iloc` theo **vị trí** (slice không gồm biên phải), `[ ]` theo ngữ cảnh; boolean mask `s[s > 0]`;
`sort_values(by=...)`; `apply(f, axis=1)` theo từng hàng; `df.plot(kind=...)` dựa trên matplotlib.
''',
    examples=[
        dict(title="Làm tròn với số âm", md=r'''
**Đề:** `print(math.floor(-2.3), math.ceil(-2.3), math.trunc(-2.3), round(-2.3))` in ra gì?

**Cách làm:** hình dung trục số, `-2.3` nằm giữa `-3` và `-2`.

| Hàm | Quy tắc | Kết quả |
|---|---|---|
| `floor` | về số nguyên **nhỏ hơn** (sang trái) | `-3` |
| `ceil` | về số nguyên **lớn hơn** (sang phải) | `-2` |
| `trunc` | bỏ phần thập phân, **về phía 0** | `-2` |
| `round` | về số nguyên **gần nhất** | `-2` |

**Đáp án:** `-3 -2 -2 -2`. Với số dương, `floor` và `trunc` cho cùng kết quả; khác nhau chỉ ở số âm.
'''),
        dict(title="Cộng ngày bằng timedelta", md=r'''
**Đề:** hạn nộp là 10 ngày sau ngày 25/02/2028. In hạn nộp dạng `dd/mm/yyyy`.

```python
from datetime import date, timedelta

han = date(2028, 2, 25) + timedelta(days=10)
print(han.strftime("%d/%m/%Y"))
```

**Cách làm:** năm 2028 chia hết cho 4 (và không chia hết cho 100) nên là năm nhuận, tháng 2 có 29 ngày.
Từ 25/02 cộng 4 ngày tới 29/02, thêm 6 ngày nữa là 06/03. `timedelta` tự lo việc sang tháng và năm nhuận.

**Đáp án:** `06/03/2028`. `%d`, `%m` luôn viết đủ hai chữ số.
'''),
        dict(title="Chọn đúng loại biểu đồ", md=r'''
**Đề:** với mỗi yêu cầu, chọn hàm matplotlib phù hợp.

1. Nhiệt độ trung bình 12 tháng trong năm → `plt.plot`: dữ liệu biến thiên theo **thời gian**, liên tục.
2. Số sinh viên của 5 khoa → `plt.bar`: so sánh các **nhóm rời rạc**.
3. Cơ cấu chi tiêu một tháng (ăn, ở, đi lại, giải trí) → `plt.pie`: **tỉ trọng** từng phần trong tổng.
4. Điểm thi của 800 sinh viên, muốn biết khoảng điểm nào đông nhất → `plt.hist`: **phân phối** của một
   biến liên tục.

**Mẹo nhớ:** hỏi "trục ngang là gì?". Thời gian → `plot`; tên nhóm → `bar`; khoảng giá trị → `hist`;
không có trục, chỉ có "phần trong tổng" → `pie`.
'''),
    ],
    questions=[
        # ---- Mức 1: cơ bản --------------------------------------------------
        dict(id="bk-lib-001", topic="lib", type="concept", level=1,
             q="Theo slide, **thư viện** (library) trong Python là gì?",
             options=["Một tập hợp các module chứa hàm, lớp, phương thức để tái sử dụng",
                      "Một tệp văn bản lưu dữ liệu của chương trình",
                      "Một chương trình dùng để soạn thảo code Python",
                      "Danh sách các từ khoá của ngôn ngữ Python"], answer=0,
             explain=r'''Mục tiêu của thư viện là tái sử dụng code, tăng hiệu quả và tiếp cận các chức năng chuyên biệt, ví dụ `math`, `datetime`, `pandas`.'''),
        dict(id="bk-lib-002", topic="lib", type="concept", level=1,
             q="Thư viện chuẩn khác thư viện ngoài ở điểm nào?",
             options=["Thư viện chuẩn có sẵn trong mọi bản cài Python; thư viện ngoài phải cài thêm bằng trình quản lý gói như pip",
                      "Thư viện chuẩn chạy nhanh hơn, thư viện ngoài chạy chậm hơn",
                      "Thư viện chuẩn phải trả phí, thư viện ngoài thì miễn phí",
                      "Thư viện chuẩn chỉ dùng được trên Windows"], answer=0,
             explain=r'''Đây đúng là cách slide phân loại: `math`, `random`, `datetime` dùng ngay được; `pandas`, `matplotlib`, `numpy` cần `pip install`.'''),
        dict(id="bk-lib-003", topic="lib", type="concept", level=1,
             q="Thư viện nào sau đây **có sẵn** khi cài Python, không cần `pip install`?",
             options=["`math`", "`pandas`", "`matplotlib`", "`numpy`"], answer=0,
             explain=r'''`math` thuộc thư viện chuẩn. Ba thư viện còn lại là thư viện ngoài, phải cài từ PyPI.'''),
        dict(id="bk-lib-004", topic="lib", type="concept", level=1,
             q="`pip` tải các thư viện ngoài từ kho nào?",
             options=["PyPI (Python Package Index)", "GitHub của trường", "Microsoft Store", "Thư mục cài đặt Python trên máy"], answer=0,
             explain=r'''pip là hệ thống quản lý gói chuẩn của Python, kết nối tới PyPI và tự xử lý các gói phụ thuộc khi cài.'''),
        dict(id="bk-lib-005", topic="lib", type="concept", level=1,
             q="Lệnh nào **liệt kê** các gói đã cài cùng phiên bản của chúng?",
             options=["`pip list`", "`pip install`", "`pip uninstall`", "`pip show-all`"], answer=0,
             explain=r'''Theo bảng lệnh trong slide: `pip list` để kiểm tra môi trường, `pip uninstall` để gỡ, `pip install --upgrade` để nâng cấp.'''),
        dict(id="bk-lib-006", topic="lib", type="concept", level=1,
             q="Hằng số `math.pi` có giá trị gì?",
             options=["Số π ≈ 3,14159, dùng cho đường tròn, mặt cầu", "Số e ≈ 2,71828, cơ số của logarit tự nhiên",
                      "Căn bậc hai của 2 ≈ 1,41421", "Tỉ lệ vàng ≈ 1,61803"], answer=0,
             check=r'''
import math
if abs(math.pi - 3.14159) < 1e-5:
    print("Số π ≈ 3,14159, dùng cho đường tròn, mặt cầu")
''',
             explain=r'''Slide nêu hai hằng số của `math`: `math.pi` (π) và `math.e` (số e, nền tảng của logarit tự nhiên).'''),
        dict(id="bk-lib-007", topic="lib", type="concept", level=1,
             q="Đối tượng `timedelta` trong thư viện `datetime` biểu diễn điều gì?",
             options=["Một khoảng thời gian, có thể cộng hoặc trừ với ngày giờ",
                      "Một thời điểm cụ thể gồm ngày và giờ",
                      "Tên của thứ trong tuần",
                      "Múi giờ của máy tính"], answer=0,
             explain=r'''Ví dụ `today + timedelta(days=7)` cho ngày sau một tuần. Thời điểm cụ thể là `datetime`; tên thứ lấy bằng `strftime("%A")`.'''),
        dict(id="bk-lib-008", topic="lib", type="concept", level=1,
             q="`random.choice(ds)` làm gì?",
             options=["Chọn ngẫu nhiên **một** phần tử của dãy `ds`",
                      "Xáo trộn thứ tự các phần tử của `ds`",
                      "Trả về một số thực ngẫu nhiên trong khoảng [0, 1)",
                      "Chọn ngẫu nhiên một chỉ số của `ds`"], answer=0,
             explain=r'''Ví dụ trong slide: `random.choice(["Rock", "Paper", "Scissors"])`. Xáo trộn là `shuffle`, số thực trong [0, 1) là `random()`.'''),
        dict(id="bk-lib-009", topic="lib", type="concept", level=1,
             q="Cách import nào là **quy ước phổ biến** khi dùng matplotlib để vẽ biểu đồ?",
             options=["`import matplotlib.pyplot as plt`", "`import matplotlib as plt`",
                      "`from matplotlib import plt`", "`import pyplot`"], answer=0,
             explain=r'''Các hàm vẽ nằm trong module `pyplot` của matplotlib, thường đặt tên tắt là `plt`, rồi gọi `plt.plot`, `plt.bar`, `plt.show`...'''),
        dict(id="bk-lib-010", topic="lib", type="concept", level=1,
             q="Tên viết tắt (alias) phổ biến khi import pandas là gì?",
             options=["`import pandas as pd`", "`import pandas as pa`", "`import pandas as df`", "`import pandas as np`"], answer=0,
             explain=r'''`pd` là quy ước của cộng đồng (`pd.Series`, `pd.DataFrame`, `pd.read_csv`). `np` thường dành cho numpy, còn `df` thường là tên biến của một DataFrame.'''),
        dict(id="bk-lib-011", topic="lib", type="concept", level=1,
             q="Theo slide, quy trình vẽ biểu đồ cơ bản với matplotlib gồm những bước nào?",
             options=["Chuẩn bị dữ liệu → gọi hàm vẽ phù hợp (như `plt.plot`, `plt.bar`) → hiển thị bằng `plt.show()`",
                      "Gọi `plt.show()` → chuẩn bị dữ liệu → gọi hàm vẽ",
                      "Cài matplotlib → mở Excel → xuất ảnh",
                      "Gọi hàm vẽ → lưu tệp CSV → đọc lại tệp CSV"], answer=0,
             explain=r'''Slide nhấn mạnh mục tiêu là làm rõ thông điệp, không chỉ "vẽ cho đẹp": dữ liệu trước, chọn đúng loại biểu đồ, rồi hiển thị.'''),
        dict(id="bk-lib-012", topic="lib", type="concept", level=1,
             q="Biểu đồ **đường** (`plt.plot`) thích hợp nhất để thể hiện điều gì?",
             options=["Sự biến thiên của dữ liệu theo một trục liên tục, thường là thời gian",
                      "Tỉ trọng của từng phần trong tổng thể",
                      "So sánh số lượng giữa các nhóm rời rạc",
                      "Phân phối của một biến theo từng khoảng giá trị"], answer=0,
             explain=r'''Tỉ trọng là biểu đồ tròn, so sánh nhóm rời rạc là biểu đồ cột, phân phối là histogram.'''),
        dict(id="bk-lib-013", topic="lib", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
import math
print(math.trunc(9.99), round(9.99), int(9.99))
''',
             options=["9 10 9", "10 10 10", "9 9 9", "9 10 10"], answer=0, verify="stdout",
             explain=r'''`trunc` và `int` đều cắt bỏ phần thập phân nên ra `9`; chỉ `round` làm tròn tới số nguyên gần nhất là `10`.'''),
        dict(id="bk-lib-014", topic="lib", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
import math
print(math.sqrt(49), math.pi > 3.14)
''',
             options=["7.0 True", "7 True", "7.0 False", "49 True"], answer=0, verify="stdout",
             explain=r'''`math.sqrt` luôn trả về số thực nên in `7.0`, không phải `7`. `math.pi` ≈ 3.14159 lớn hơn 3.14.'''),
        dict(id="bk-lib-015", topic="lib", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
import datetime
d = datetime.date(2025, 9, 2)
print(d.year, d.month, d.day)
''',
             options=["2025 9 2", "2025 09 02", "2 9 2025", "2025-09-02"], answer=0, verify="stdout",
             explain=r'''`date(năm, tháng, ngày)`: các thuộc tính `year`, `month`, `day` là số nguyên nên in không có số 0 ở đầu. Dạng `2025-09-02` là khi in thẳng đối tượng `d`.'''),

        # ---- Mức 2: vận dụng ------------------------------------------------
        dict(id="bk-lib-016", topic="lib", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
from datetime import date
print((date(2026, 3, 1) - date(2026, 2, 1)).days)
''',
             options=["28", "29", "30", "31"], answer=0, verify="stdout",
             explain=r'''Hiệu hai ngày là một `timedelta`; `.days` là số ngày. Năm 2026 không nhuận nên tháng 2 có 28 ngày.'''),
        dict(id="bk-lib-017", topic="lib", type="concept", level=2,
             q="`math.trunc(x)` khác `math.floor(x)` khi nào?",
             options=["Khi `x` là số âm có phần thập phân: `trunc` về phía 0, còn `floor` làm tròn xuống",
                      "Khi `x` là số dương: `trunc` làm tròn lên",
                      "Khi `x` là số nguyên: `floor` trả về số thực",
                      "Không bao giờ, hai hàm luôn cho cùng kết quả"], answer=0,
             check=r'''
import math
if math.trunc(-2.5) == -2 and math.floor(-2.5) == -3 and math.trunc(2.5) == math.floor(2.5):
    print("Khi `x` là số âm có phần thập phân: `trunc` về phía 0, còn `floor` làm tròn xuống")
''',
             explain=r'''Với `x = -2.5`: `trunc` cắt phần thập phân thành `-2`, `floor` về số nguyên nhỏ hơn là `-3`. Với số dương hai hàm cho cùng kết quả.'''),
        dict(id="bk-lib-018", topic="lib", type="concept", level=2,
             q="`random.random()` trả về giá trị trong khoảng nào?",
             options=["Số thực trong khoảng [0, 1): có thể bằng 0 nhưng luôn nhỏ hơn 1",
                      "Số nguyên 0 hoặc 1",
                      "Số thực trong khoảng [0, 1], có thể bằng đúng 1",
                      "Số nguyên bất kỳ do máy chọn"], answer=0,
             explain=r'''`random()` cho số thực ngẫu nhiên từ 0 (có thể bằng) tới dưới 1. Muốn số nguyên trong một khoảng thì dùng `randint(a, b)`, khi đó **gồm cả** hai biên.'''),
        dict(id="bk-lib-019", topic="lib", type="concept", level=2,
             q="Phương thức `strftime` của đối tượng thời gian dùng để làm gì?",
             options=["Chuyển đối tượng thời gian thành **chuỗi** theo một mẫu định dạng",
                      "Lấy thời điểm hiện tại của máy",
                      "Cộng một khoảng thời gian vào ngày giờ",
                      "Đổi múi giờ của đối tượng thời gian"], answer=0,
             explain=r'''Ví dụ `today.strftime("%m/%d/%Y")`. Thời điểm hiện tại là `datetime.now()`, cộng khoảng thời gian dùng `timedelta`.'''),
        dict(id="bk-lib-020", topic="lib", type="concept", level=2,
             q="Trong `strftime`, mã `%m` và `%M` lần lượt có nghĩa là gì?",
             options=["Tháng (01–12) và phút (00–59)", "Phút và tháng", "Tháng và mili giây", "Cả hai đều là tháng"], answer=0,
             check=r'''
from datetime import datetime
t = datetime(2026, 4, 1, 10, 25)
if t.strftime("%m %M") == "04 25":
    print("Tháng (01–12) và phút (00–59)")
''',
             explain=r'''Mã định dạng phân biệt hoa thường: `%m` tháng, `%M` phút; tương tự `%d` ngày, `%H` giờ, `%S` giây, `%Y` năm đủ bốn chữ số.'''),
        dict(id="bk-lib-021", topic="lib", type="concept", level=2,
             q="Mã định dạng nào trong `strftime` cho **tên thứ trong tuần** (ví dụ `Monday`)?",
             options=["`%A`", "`%d`", "`%M`", "`%m`"], answer=0,
             check=r'''
from datetime import date
if date(2026, 11, 16).strftime("%A") == "Monday":
    print("`%A`")
''',
             explain=r'''Theo bảng mã của slide: `%A` là tên thứ. `%d` là ngày trong tháng (01–31), `%M` là phút, `%m` là tháng.'''),
        dict(id="bk-lib-022", topic="lib", type="concept", level=2,
             q="`plt.bar` và `plt.hist` khác nhau thế nào?",
             options=["`bar` so sánh các nhóm rời rạc đã biết; `hist` chia một biến liên tục thành các khoảng rồi đếm tần suất",
                      "`bar` vẽ đường nối các điểm; `hist` vẽ hình tròn",
                      "`hist` chỉ dùng cho dữ liệu chuỗi; `bar` chỉ dùng cho số",
                      "Hai hàm giống hệt nhau, chỉ khác tên"], answer=0,
             explain=r'''`bar(categories, values)` nhận sẵn các nhóm và giá trị. `hist(data, bins=...)` nhận dữ liệu thô rồi tự chia khoảng để thể hiện **phân phối**.'''),
        dict(id="bk-lib-023", topic="lib", type="concept", level=2,
             q="Biểu đồ **tròn** (`plt.pie`) phù hợp nhất với dữ liệu nào?",
             options=["Cơ cấu chi tiêu một tháng: tỉ lệ tiền nhà, ăn uống, đi lại trong tổng chi",
                      "Giá vàng theo từng ngày trong một năm",
                      "Điểm thi của 1000 sinh viên chia theo khoảng điểm",
                      "Chiều cao và cân nặng của từng sinh viên"], answer=0,
             explain=r'''Biểu đồ tròn thể hiện **phần trong tổng**. Giá theo ngày dùng biểu đồ đường, phân phối điểm dùng histogram.'''),
        dict(id="bk-lib-024", topic="lib", type="concept", level=2,
             q="Các lệnh `plt.title`, `plt.xlabel`, `plt.ylabel` dùng để làm gì?",
             options=["Thêm tiêu đề cho biểu đồ và tên cho trục ngang, trục dọc",
                      "Chọn màu cho các đường trong biểu đồ",
                      "Lưu biểu đồ thành tệp ảnh",
                      "Tạo chú giải phân biệt các đường dữ liệu"], answer=0,
             explain=r'''Slide gọi đây là "tăng khả năng đọc": thêm bối cảnh cho biểu đồ. Chú giải là `plt.legend()` (kết hợp `label=...`).'''),
        dict(id="bk-lib-025", topic="lib", type="concept", level=2,
             q="Trong `plt.hist(data, bins=30)`, tham số `bins` có ý nghĩa gì?",
             options=["Số khoảng giá trị (số cột) mà dữ liệu được chia ra", "Số điểm dữ liệu được vẽ",
                      "Độ rộng của biểu đồ tính theo pixel", "Số màu khác nhau được dùng"], answer=0,
             explain=r'''Histogram chia miền giá trị thành `bins` khoảng rồi đếm số phần tử rơi vào mỗi khoảng. Nhiều khoảng thì chi tiết hơn nhưng có thể rời rạc khó nhìn.'''),
        dict(id="bk-lib-026", topic="lib", type="concept", level=2,
             q="Theo slide, **DataFrame** của pandas là gì?",
             options=["Một bảng gồm hàng và cột, có thể xem như nhiều Series dùng chung một index",
                      "Một list chứa các số đã sắp xếp",
                      "Một tệp CSV được lưu trên đĩa",
                      "Một biểu đồ cột vẽ bằng matplotlib"], answer=0,
             explain=r'''Slide gọi DataFrame là "trái tim" của pandas: thuận tiện để lọc, nối, nhóm, sắp xếp và thống kê dữ liệu bảng.'''),
        dict(id="bk-lib-027", topic="lib", type="concept", level=2,
             q="`df.head(5)` trả về gì?",
             options=["5 hàng đầu tiên của DataFrame", "5 cột đầu tiên của DataFrame",
                      "Hàng có nhãn bằng 5", "5 hàng cuối cùng của DataFrame"], answer=0,
             explain=r'''`head(n)` lấy nhanh n hàng đầu, `tail(n)` lấy n hàng cuối. Đây là cách xem nhanh dữ liệu vừa đọc vào.'''),
        dict(id="bk-lib-028", topic="lib", type="concept", level=2,
             q="Lệnh nào tạo DataFrame từ tệp `elections.csv`?",
             options=['`pd.read_csv("elections.csv")`', '`pd.DataFrame("elections.csv")`',
                      '`open("elections.csv").DataFrame()`', '`pd.Series.read("elections.csv")`'], answer=0,
             explain=r'''Ví dụ trong slide: `elections = pd.read_csv("elections.csv")` rồi `print(elections.head())`.'''),
        dict(id="bk-lib-029", topic="lib", type="concept", level=2,
             q='Với `pd.DataFrame({"Fruit": ["Strawberry", "Orange"], "Price": [5.49, 3.99]})`, mỗi key của dict trở thành gì?',
             options=["Tên một **cột** của bảng", "Tên một **hàng** của bảng", "Một Series riêng không thuộc bảng", "Nhãn index của bảng"], answer=0,
             explain=r'''Đây là cách tạo "dạng cột" trong slide: key là tên cột, list đi kèm là các giá trị của cột đó. Cách "dạng hàng" là truyền một list các dict, mỗi dict là một bản ghi.'''),
        dict(id="bk-lib-030", topic="lib", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
from datetime import datetime, timedelta
t = datetime(2026, 12, 31, 22, 30)
t2 = t + timedelta(hours=3)
print(t2.year, t2.day, t2.hour)
''',
             options=["2027 1 1", "2026 31 25", "2026 31 1", "2027 1 25"], answer=0, verify="stdout",
             explain=r'''22 giờ 30 cộng 3 giờ là 1 giờ 30 sáng **ngày hôm sau**, tức 01/01/2027. `timedelta` tự xử lý việc qua ngày, qua tháng, qua năm.'''),
        dict(id="bk-lib-031", topic="lib", type="output", level=2,
             q="Mỗi hộp chứa được 4 chiếc bánh. Đoạn code sau in ra gì?",
             code=r'''
import math
banh = 10
hop = math.ceil(banh / 4)
print(hop, banh // 4)
''',
             options=["3 2", "2 2", "3 3", "2.5 2"], answer=0, verify="stdout",
             explain=r'''`10 / 4 = 2.5`; `ceil` làm tròn lên thành 3: cần 3 hộp để chứa hết bánh. `//` làm tròn xuống thành 2, tức chỉ có 2 hộp đầy.'''),
        dict(id="bk-lib-032", topic="lib", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
import math
print(math.pow(10, 2) == 100, type(math.pow(10, 2)).__name__)
''',
             options=["True float", "True int", "False float", "False int"], answer=0, verify="stdout",
             explain=r'''`math.pow` luôn trả về `float` (`100.0`). So sánh `100.0 == 100` vẫn là `True` vì Python so giá trị số, không so kiểu.'''),
        dict(id="bk-lib-033", topic="lib", type="output", level=2,
             q="Đoạn code sau in ra gì? (Kết quả không phụ thuộc vào thứ tự sau khi xáo trộn.)",
             code=r'''
import random
ds = [3, 1, 2]
random.shuffle(ds)
print(sorted(ds), len(ds), sum(ds))
''',
             options=["[1, 2, 3] 3 6", "[3, 1, 2] 3 6", "None 3 6", "[1, 2, 3] 0 0"], answer=0, verify="stdout",
             explain=r'''`shuffle` đổi thứ tự các phần tử **tại chỗ** nhưng không thêm, bớt hay đổi giá trị. Vì vậy sau khi sắp xếp vẫn là `[1, 2, 3]`, độ dài 3, tổng 6.'''),
        dict(id="bk-lib-034", topic="lib", type="concept", level=2,
             q="Theo gợi ý của slide, khi nào nên dùng thư viện ngoài thay vì thư viện chuẩn?",
             options=["Khi cần năng lực chuyên sâu mà thư viện chuẩn không đáp ứng đủ",
                      "Luôn luôn, vì thư viện ngoài mới hơn",
                      "Không bao giờ, vì thư viện ngoài không an toàn",
                      "Chỉ khi máy tính không có kết nối Internet"], answer=0,
             explain=r'''Slide gợi ý ưu tiên thư viện chuẩn khi đủ dùng (không phải cài thêm gì), dùng thư viện ngoài khi cần chức năng chuyên sâu như xử lý bảng lớn (pandas) hay vẽ biểu đồ (matplotlib).'''),
        dict(id="bk-lib-035", topic="lib", type="concept", level=2,
             q="Vì sao slide nhắc cẩn thận khi dùng `pip install --upgrade <gói>`?",
             options=["Vì phiên bản mới có thể không tương thích với code hoặc các gói khác đang dùng",
                      "Vì lệnh này xoá toàn bộ các gói khác",
                      "Vì lệnh này chỉ chạy được một lần",
                      "Vì lệnh này cài lại Python từ đầu"], answer=0,
             explain=r'''Nâng cấp lên bản mới nhất có thể làm thay đổi cách hàm hoạt động hoặc xung đột với gói phụ thuộc. Bảng lệnh pip của slide đánh dấu đây là thao tác cần cẩn thận.'''),

        # ---- Mức 3: nâng cao ------------------------------------------------
        dict(id="bk-lib-036", topic="lib", type="concept", level=3,
             q="`df.loc[...]` và `df.iloc[...]` khác nhau cơ bản ở điểm nào?",
             options=["`.loc` chọn theo **nhãn** của hàng và cột; `.iloc` chọn theo **vị trí** số nguyên bắt đầu từ 0",
                      "`.loc` chỉ chọn được hàng; `.iloc` chỉ chọn được cột",
                      "`.loc` nhanh hơn nên dùng cho bảng lớn; `.iloc` dùng cho bảng nhỏ",
                      "Hai cách giống nhau, chỉ là hai tên gọi"], answer=0,
             explain=r'''Cả hai đều chọn được hàng lẫn cột (`df.loc[row_labels, column_labels]`, `df.iloc[row_integers, column_integers]`). Khác biệt là nhãn hay vị trí, kéo theo khác biệt về slice: `.loc` gồm biên phải, `.iloc` thì không.'''),
        dict(id="bk-lib-037", topic="lib", type="concept", level=3,
             q='DataFrame `df` có ba hàng với nhãn index là `"x"`, `"y"`, `"z"`. Biểu thức nào lấy hàng có nhãn `"y"`?',
             options=['`df.loc["y"]`', '`df.iloc["y"]`', '`df["y"]`', "`df.loc[1]`"], answer=0,
             explain=r'''Nhãn thì dùng `.loc`. `.iloc` chỉ nhận vị trí số nguyên (`df.iloc[1]` mới đúng); `df["y"]` hiểu là chọn **cột** tên `"y"`; `df.loc[1]` tìm nhãn `1`, không tồn tại.'''),
        dict(id="bk-lib-038", topic="lib", type="concept", level=3,
             q='`df["Price"]` và `df[["Price"]]` khác nhau thế nào?',
             options=["Một nhãn cột trả về một Series; một **danh sách** nhãn cột trả về một DataFrame (ở đây chỉ có một cột)",
                      "Hai cách cho kết quả giống hệt nhau",
                      'Cách thứ hai gây lỗi vì thừa dấu ngoặc vuông',
                      "Cách thứ nhất lấy hàng, cách thứ hai lấy cột"], answer=0,
             explain=r'''Toán tử `[ ]` của DataFrame hiểu theo ngữ cảnh: một nhãn cột → Series; danh sách nhãn cột → DataFrame. Slide nhắc lỗi hay gặp là quên ngoặc vuông bên trong khi chọn nhiều cột: `df[["Year", "Result"]]`.'''),
        dict(id="bk-lib-039", topic="lib", type="concept", level=3,
             q="Với một Series số `s`, biểu thức `s > 0` tạo ra gì, và `s[s > 0]` dùng nó thế nào?",
             options=["Một Series các giá trị True/False cùng index (boolean mask); `s[s > 0]` giữ lại các phần tử ứng với True",
                      "Một số nguyên đếm số phần tử dương; `s[s > 0]` lấy phần tử ở vị trí đó",
                      "Giá trị True nếu mọi phần tử đều dương",
                      "Một list các chỉ số dương; `s[s > 0]` gây lỗi"], answer=0,
             explain=r'''Phép so sánh áp dụng cho **từng** phần tử, tạo boolean mask. Dùng mask làm chỉ số là cách lọc theo điều kiện của pandas, như ví dụ `mask = s > 0`, `s[mask]` trong slide.'''),
        dict(id="bk-lib-040", topic="lib", type="concept", level=3,
             q='Gọi `df.sort_values(by="Price")` mà không gán kết quả cho biến nào. Điều gì đúng?',
             options=["Kết quả là một DataFrame **mới** sắp xếp tăng dần theo `Price`; `df` ban đầu không thay đổi",
                      "`df` được sắp xếp tại chỗ và hàm trả về `None`",
                      "`df` được sắp xếp giảm dần theo `Price`",
                      "Lệnh gây lỗi vì thiếu tham số `ascending`"], answer=0,
             explain=r'''Mặc định `sort_values` sắp xếp tăng dần (`ascending=True`) và trả về bản mới. Muốn giữ kết quả phải gán: `df2 = df.sort_values(by="Price")`. Khác với `list.sort()` vốn sửa tại chỗ.'''),
        dict(id="bk-lib-041", topic="lib", type="concept", level=3,
             q="Vì sao muốn dùng `df.plot(kind=\"line\")` của pandas thì phải cài cả matplotlib?",
             options=["Vì chức năng vẽ của pandas được xây dựng dựa trên matplotlib",
                      "Vì pandas không đọc được tệp CSV nếu thiếu matplotlib",
                      "Vì `kind` là một hàm của matplotlib",
                      "Không cần, pandas tự vẽ được mà không cần thư viện nào khác"], answer=0,
             explain=r'''Slide ghi rõ "Vẽ biểu đồ trực tiếp: dựa trên matplotlib; cần cài cả hai". Sau `df.plot(...)` vẫn gọi `plt.show()` để hiển thị.'''),
        dict(id="bk-lib-042", topic="lib", type="concept", level=3,
             q="Theo slide, vì sao pandas xử lý dữ liệu bảng nhanh hơn viết vòng lặp thuần trên list?",
             options=["Nhờ các phép toán được vector hoá: áp dụng một lần cho cả cột thay vì từng phần tử bằng vòng lặp Python",
                      "Vì pandas tự xoá bớt dữ liệu không cần thiết",
                      "Vì pandas chạy trên máy chủ Internet",
                      "Vì DataFrame không cho phép chứa số thực"], answer=0,
             explain=r'''Slide: pandas "tối ưu nhờ phép toán vector hoá (nhanh hơn vòng lặp thuần)". Vì thế với dữ liệu lớn, nên dùng các phép toán trên cả cột thay vì tự duyệt từng dòng.'''),
        dict(id="bk-lib-043", topic="lib", type="concept", level=3,
             q='Trong ví dụ biểu đồ tròn của slide có lệnh `plt.axis("equal")`. Lệnh này để làm gì?',
             options=["Giữ tỉ lệ hai trục bằng nhau để hình tròn không bị kéo méo thành hình elip",
                      "Chia các lát của biểu đồ thành phần bằng nhau",
                      "Hiển thị phần trăm trên mỗi lát",
                      "Xoay biểu đồ về góc 0 độ"], answer=0,
             explain=r'''Phần trăm trên lát là `autopct`, góc bắt đầu là `startangle`. `axis("equal")` chỉ đảm bảo một đơn vị trên trục ngang và trục dọc dài như nhau.'''),
        dict(id="bk-lib-044", topic="lib", type="concept", level=3,
             q="Một `Series` của pandas khác một list thông thường ở điểm nào?",
             options=["Mỗi giá trị đi kèm một nhãn (index), nên chọn được theo nhãn, theo danh sách nhãn hoặc theo điều kiện",
                      "Series không chứa được số âm",
                      "Series không có thứ tự",
                      "Series chỉ chứa được chuỗi"], answer=0,
             explain=r'''Series = values + index. Ví dụ slide: `s = pd.Series([4, -2, 0, 6], index=["a", "b", "c", "d"])` rồi `s["a"]`, `s[["a", "c"]]`, `s[s > 0]`.'''),
        dict(id="bk-lib-045", topic="lib", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
from datetime import date, timedelta
d = date(2028, 2, 28) + timedelta(days=2)
print(d.month, d.day)
''',
             options=["3 1", "3 2", "2 30", "3 0"], answer=0, verify="stdout",
             explain=r'''2028 là năm nhuận nên tháng 2 có ngày 29: 28/02 + 1 ngày = 29/02, + 2 ngày = 01/03. Nếu quên năm nhuận sẽ ra `3 2`.'''),
        dict(id="bk-lib-046", topic="lib", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
import datetime
print(datetime.date(2026, 11, 20).strftime("%A"))
''',
             options=["Friday", "Thursday", "Saturday", "20"], answer=0, verify="stdout",
             explain=r'''`%A` cho tên thứ trong tuần (tiếng Anh). Ngày 20/11/2026 là thứ Sáu. Ngày trong tháng mới là `%d`.'''),
        dict(id="bk-lib-047", topic="lib", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
import math
r = 2
print(round(math.pi * r ** 2, 2), math.floor(math.e))
''',
             options=["12.57 2", "12.56 2", "12.57 3", "25.13 2"], answer=0, verify="stdout",
             explain=r'''Diện tích hình tròn π·2² ≈ 12.566, làm tròn 2 chữ số là `12.57` (không phải cắt thành 12.56). `math.e` ≈ 2.718 nên `floor` ra 2. `25.13` là chu vi 2πr.'''),
        dict(id="bk-lib-048", topic="lib", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
from datetime import datetime
a = datetime(2026, 5, 1, 8, 0)
b = datetime(2026, 5, 3, 6, 0)
d = b - a
print(d.days, d.seconds // 3600)
''',
             options=["1 22", "2 -2", "2 22", "1 46"], answer=0, verify="stdout",
             explain=r'''Từ 8 giờ ngày 1 tới 6 giờ ngày 3 là 1 ngày 22 giờ (thiếu 2 giờ nữa mới đủ 2 ngày). `timedelta` lưu phần ngày trong `.days` và phần lẻ trong `.seconds` (luôn không âm), nên `.days` là 1 và phần giờ là 22.'''),
    ],
    exercises=[
        dict(id="bk-lib-e01", topic="lib", level=1, mode="function",
             title="Khoảng cách giữa hai điểm",
             recap=r'''
Muốn dùng thư viện chuẩn thì `import` ở đầu chương trình, rồi gọi hàm qua tên module:
`import math` → `math.sqrt(x)` (căn bậc hai, trả về `float`).

`round(x, n)` làm tròn tới `n` chữ số thập phân. `x ** 2` là bình phương.
''',
             example=r'''
Cạnh huyền của tam giác vuông theo định lý Pythagoras (ví dụ trong slide):

```python
import math

def canh_huyen(a, b):
    return math.sqrt(a ** 2 + b ** 2)

print(canh_huyen(3, 4))     # 5.0
```
''',
             statement=r'''
Viết hàm `khoang_cach(x1, y1, x2, y2)` trả về khoảng cách giữa hai điểm `(x1, y1)` và `(x2, y2)` trên mặt
phẳng, **làm tròn 2 chữ số thập phân**. Công thức: căn bậc hai của `(x2 - x1)² + (y2 - y1)²`.

Ví dụ: `khoang_cach(0, 0, 3, 4)` trả về `5.0`; `khoang_cach(0, 0, 1, 1)` trả về `1.41`.
''',
             starter=r'''
import math


def khoang_cach(x1, y1, x2, y2):
    """Trả về khoảng cách giữa (x1, y1) và (x2, y2), làm tròn 2 chữ số thập phân."""
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
import math


def khoang_cach(x1, y1, x2, y2):
    """Trả về khoảng cách giữa (x1, y1) và (x2, y2), làm tròn 2 chữ số thập phân."""
    d = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    return round(d, 2)
''',
             hints=["Tính hiệu toạ độ theo từng trục, bình phương rồi cộng lại.",
                    "Lấy căn bằng `math.sqrt(...)` và làm tròn bằng `round(..., 2)`."],
             tests=[dict(call="khoang_cach(0, 0, 3, 4)", expect="5.0"),
                    dict(call="khoang_cach(1, 1, 1, 1)", expect="0.0"),
                    dict(call="khoang_cach(0, 0, 1, 1)", expect="1.41"),
                    dict(call="khoang_cach(-1, -2, 2, 2)", expect="5.0"),
                    dict(call="khoang_cach(2, 3, 5, 9)", expect="6.71")]),
        dict(id="bk-lib-e02", topic="lib", level=2, mode="function",
             title="Đếm số ngày giữa hai ngày",
             recap=r'''
`datetime.date(năm, tháng, ngày)` tạo một ngày (chú ý thứ tự: **năm trước**). Lấy hai ngày trừ nhau được
một `timedelta`; thuộc tính `.days` là số ngày chênh lệch (âm nếu ngày sau sớm hơn ngày trước).

Thư viện tự tính đúng số ngày của từng tháng và năm nhuận, không cần tự viết.
''',
             example=r'''
Một sự kiện cách hôm nay bao nhiêu tuần (làm tròn xuống)?

```python
import datetime

def so_tuan(nam, thang, ngay, hom_nay):
    su_kien = datetime.date(nam, thang, ngay)
    return (su_kien - hom_nay).days // 7

print(so_tuan(2026, 12, 25, datetime.date(2026, 11, 20)))   # 35 ngày -> 5
```
''',
             statement=r'''
Viết hàm `dem_ngay(d1, m1, y1, d2, m2, y2)` trả về số ngày từ ngày `d1/m1/y1` tới ngày `d2/m2/y2`
(kết quả âm nếu ngày thứ hai sớm hơn). Dùng thư viện `datetime`.

Ví dụ: `dem_ngay(19, 11, 2026, 3, 12, 2026)` trả về `14`.
''',
             starter=r'''
import datetime


def dem_ngay(d1, m1, y1, d2, m2, y2):
    """Trả về số ngày từ d1/m1/y1 tới d2/m2/y2 (âm nếu ngày thứ hai sớm hơn)."""
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
import datetime


def dem_ngay(d1, m1, y1, d2, m2, y2):
    """Trả về số ngày từ d1/m1/y1 tới d2/m2/y2 (âm nếu ngày thứ hai sớm hơn)."""
    a = datetime.date(y1, m1, d1)
    b = datetime.date(y2, m2, d2)
    return (b - a).days
''',
             hints=["Tạo hai đối tượng `datetime.date(năm, tháng, ngày)`; chú ý đổi thứ tự tham số cho đúng.",
                    "Lấy ngày thứ hai trừ ngày thứ nhất rồi trả về `.days`."],
             tests=[dict(call="dem_ngay(19, 11, 2026, 3, 12, 2026)", expect="14"),
                    dict(call="dem_ngay(1, 1, 2026, 1, 2, 2026)", expect="31"),
                    dict(call="dem_ngay(5, 5, 2026, 5, 5, 2026)", expect="0"),
                    dict(call="dem_ngay(31, 12, 2025, 1, 1, 2026)", expect="1"),
                    dict(call="dem_ngay(1, 3, 2024, 28, 2, 2024)", expect="-2",
                         label="dem_ngay(1, 3, 2024, 28, 2, 2024)  # 2024 nhuận, ngày thứ hai sớm hơn"),
                    dict(call="dem_ngay(1, 1, 2028, 1, 1, 2029)", expect="366")]),
        dict(id="bk-lib-e03", topic="lib", level=3, mode="function",
             title="Lịch học hằng tuần",
             recap=r'''
`timedelta(weeks=k)` (hoặc `days=7 * k`) là khoảng thời gian k tuần; cộng vào một `date` được ngày sau
k tuần, tự sang tháng, sang năm.

`d.strftime("%d/%m/%Y")` đổi ngày thành chuỗi `dd/mm/yyyy`, ngày và tháng luôn đủ hai chữ số.

Tách chuỗi `"5/1/2026"` bằng `split("/")` được list chuỗi; nhớ `int(...)` trước khi tạo `date`.
''',
             example=r'''
In ngày của 3 lần uống thuốc, mỗi lần cách nhau 2 ngày:

```python
from datetime import date, timedelta

bat_dau = date(2026, 11, 29)
for i in range(3):
    print((bat_dau + timedelta(days=2 * i)).strftime("%d/%m/%Y"))
# 29/11/2026, 01/12/2026, 03/12/2026
```
''',
             statement=r'''
Viết hàm `lich_hoc(bat_dau, so_buoi)`:

- `bat_dau` là chuỗi ngày dạng `ngày/tháng/năm` (ngày, tháng có thể có hoặc không có số 0 ở đầu);
- `so_buoi` là số buổi học, mỗi buổi cách nhau đúng **1 tuần**, buổi đầu tiên vào ngày `bat_dau`.

Trả về list ngày của các buổi học, mỗi ngày là chuỗi dạng `dd/mm/yyyy`.

Ví dụ: `lich_hoc("25/12/2026", 2)` trả về `["25/12/2026", "01/01/2027"]`.
''',
             starter=r'''
import datetime


def lich_hoc(bat_dau, so_buoi):
    """Trả về list ngày (chuỗi dd/mm/yyyy) của so_buoi buổi học cách nhau 1 tuần."""
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
import datetime


def lich_hoc(bat_dau, so_buoi):
    """Trả về list ngày (chuỗi dd/mm/yyyy) của so_buoi buổi học cách nhau 1 tuần."""
    ngay, thang, nam = bat_dau.split("/")
    dau = datetime.date(int(nam), int(thang), int(ngay))
    kq = []
    for i in range(so_buoi):
        buoi = dau + datetime.timedelta(weeks=i)
        kq.append(buoi.strftime("%d/%m/%Y"))
    return kq
''',
             hints=["Tách `bat_dau` bằng `split(\"/\")` rồi đổi từng phần sang `int` để tạo `datetime.date(nam, thang, ngay)`.",
                    "Buổi thứ `i` (đếm từ 0) là `dau + datetime.timedelta(weeks=i)`.",
                    "Đổi mỗi ngày sang chuỗi bằng `strftime(\"%d/%m/%Y\")` rồi thêm vào list."],
             tests=[dict(call='lich_hoc("05/01/2026", 3)', expect='["05/01/2026", "12/01/2026", "19/01/2026"]'),
                    dict(call='lich_hoc("25/12/2026", 2)', expect='["25/12/2026", "01/01/2027"]'),
                    dict(call='lich_hoc("24/02/2028", 2)', expect='["24/02/2028", "02/03/2028"]',
                         label='lich_hoc("24/02/2028", 2)  # 2028 nhuận'),
                    dict(call='lich_hoc("1/9/2026", 1)', expect='["01/09/2026"]',
                         label='lich_hoc("1/9/2026", 1)  # đầu vào không có số 0 ở đầu'),
                    dict(call='lich_hoc("10/10/2026", 0)', expect="[]")]),
    ],
)


# ---- Hàm sinh câu hỏi số liệu ngẫu nhiên --------------------------------------

def gen_lam_tron(rng):
    """floor, ceil, trunc và round trên số dương hoặc số âm."""
    x = rng.randint(1, 9) + rng.choice([0.2, 0.3, 0.4, 0.6, 0.7, 0.8])
    if rng.random() < 0.6:
        x = -x
    x = round(x, 1)
    code = f"import math\nx = {x}\nprint(math.floor(x), math.ceil(x), math.trunc(x), round(x))"
    dung = run(code)
    import math as _m
    f, c, t, r = _m.floor(x), _m.ceil(x), _m.trunc(x), round(x)
    sai = [f"{c} {f} {t} {r}", f"{t} {c} {t} {r}", f"{f} {c} {f} {r}", f"{f} {c} {t} {t}", f"{f} {c} {c} {r}",
           f"{t} {t} {t} {t}", f"{f} {c} {t} {f}"]
    opts, ans = options(dung, sai)
    am = " Với số âm, `trunc` (về phía 0) khác `floor` (sang trái trên trục số)." if x < 0 else ""
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2,
                explain=(f"`{x}` nằm giữa `{f}` và `{c}`: `floor` lấy số nhỏ hơn ({f}), `ceil` lấy số lớn hơn ({c}), "
                         f"`trunc` bỏ phần thập phân ({t}), `round` lấy số gần nhất ({r}).{am}"))


def gen_cong_ngay(rng):
    """Cộng timedelta vào một ngày rồi định dạng bằng strftime."""
    import datetime as _dt
    y, m = rng.choice([2025, 2026, 2027, 2028]), rng.randint(1, 12)
    d = rng.randint(20, 28)
    k = rng.randint(5, 40)
    code = (f"from datetime import date, timedelta\n"
            f"d = date({y}, {m}, {d}) + timedelta(days={k})\nprint(d.strftime(\"%d/%m/%Y\"))")
    dung = run(code)
    goc = _dt.date(y, m, d)
    kq = goc + _dt.timedelta(days=k)
    fmt = lambda x: x.strftime("%d/%m/%Y")
    sai = [fmt(kq + _dt.timedelta(days=1)), fmt(kq - _dt.timedelta(days=1)), kq.strftime("%m/%d/%Y"),
           f"{d + k:02d}/{m:02d}/{y}", fmt(kq + _dt.timedelta(days=2)), f"{kq.day}/{kq.month}/{kq.year}"]
    opts, ans = options(dung, sai)
    nhuan = " Năm này nhuận, tháng 2 có 29 ngày." if y % 4 == 0 and m <= 2 else ""
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2,
                explain=(f"Cộng {k} ngày vào {fmt(goc)}: `timedelta` tự chuyển sang tháng (và năm) kế tiếp khi vượt số ngày "
                         f"của tháng, cho {dung}.{nhuan} `%d` và `%m` luôn viết đủ hai chữ số, và `%d` đứng trước `%m`."))


def gen_hieu_ngay(rng):
    """Hiệu hai ngày: .days của timedelta, có thể qua tháng 2 hay năm nhuận."""
    import datetime as _dt
    y = rng.choice([2025, 2026, 2027, 2028])
    a = _dt.date(y, rng.randint(1, 3), rng.randint(1, 28))
    b = a + _dt.timedelta(days=rng.randint(10, 70))
    code = (f"from datetime import date\n"
            f"a = date({a.year}, {a.month}, {a.day})\nb = date({b.year}, {b.month}, {b.day})\nprint((b - a).days)")
    dung = run(code)
    v = int(dung)
    tho = (b.month - a.month) * 30 + (b.day - a.day)
    sai = [v + 1, v - 1, tho, -v, v + 2, (b.month - a.month) * 31 + (b.day - a.day)]
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=3,
                explain=(f"Hiệu hai `date` là một `timedelta`; `.days` đếm chính xác số ngày theo lịch, kể cả tháng 2 "
                         f"({'29' if y % 4 == 0 else '28'} ngày năm {y}). Kết quả {v}; ước lượng mỗi tháng 30 ngày sẽ sai."))


GENERATORS = [gen_lam_tron, gen_cong_ngay, gen_hieu_ngay]
