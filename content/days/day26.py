DAY = dict(
    day=26,
    theory=[
        dict(h="Thư viện chuẩn, thư viện ngoài và pip", md=r'''
**Thư viện** (library) là một tập hợp các module chứa hàm, lớp, phương thức mà người khác đã viết và
kiểm thử sẵn. Thay vì tự viết lại hàm tính căn hay hàm vẽ biểu đồ, bạn `import` rồi gọi. Mục tiêu:
tái sử dụng code, tăng hiệu quả, tiếp cận chức năng chuyên biệt.

| Loại | Mô tả | Ví dụ |
|---|---|---|
| Thư viện chuẩn | Có sẵn trong mọi bản cài Python, `import` là dùng ngay | `math`, `random`, `datetime` |
| Thư viện ngoài | Phải cài thêm bằng trình quản lý gói | `pandas`, `matplotlib`, `numpy` |

Khác biệt lộ ra ngay ở dòng `import`: trên máy vừa cài Python, `import math` chạy được, còn
`import pandas` báo `ModuleNotFoundError` cho tới khi bạn cài nó.

**pip** là hệ thống quản lý gói chuẩn của Python, tức chương trình lo việc tải và cài thư viện
ngoài. Nó kết nối tới **PyPI** (Python Package Index), kho thư viện khổng lồ trên mạng, và tự xử lý
các gói phụ thuộc (dependencies) khi cài đặt. Gói phụ thuộc là thư viện mà một thư viện khác cần có
thì mới chạy được: `matplotlib` dùng `numpy` để tính toán, nên cài `matplotlib` thì pip tự cài luôn
`numpy`.

| Lệnh | Tác dụng |
|---|---|
| `pip install pandas` | Cài thư viện |
| `pip list` | Liệt kê các gói đã cài và phiên bản |
| `pip uninstall pandas` | Gỡ cài đặt |
| `pip install --upgrade pandas` | Nâng cấp lên phiên bản mới nhất (cẩn thận tính tương thích) |

> ⚠️ Các lệnh `pip` được gõ trong **cửa sổ dòng lệnh** (Terminal, PowerShell), không viết trong tệp
> `.py`. Cài xong rồi mới `import` trong code.

Gợi ý của slide: ưu tiên thư viện chuẩn khi đủ dùng; dùng thư viện ngoài khi cần năng lực chuyên sâu.
'''),
        dict(h="math: hằng số, làm tròn, lũy thừa và căn", md=r'''
`math` là thư viện chuẩn chứa các hằng số và hàm toán học mà toán tử thông thường không có.

```python
import math

math.pi              # 3.14159...  dùng cho đường tròn, mặt cầu
math.e               # 2.71828...  cơ số của logarit tự nhiên

math.ceil(4.1)       # 5     làm tròn LÊN
math.floor(4.9)      # 4     làm tròn XUỐNG
math.trunc(4.9)      # 4     cắt phần thập phân
math.trunc(-4.1)     # -4    (trong khi math.floor(-4.1) là -5)

math.pow(2, 3)       # 8.0   LUÔN trả về float
2 ** 3               # 8
math.sqrt(25)        # 5.0   căn bậc hai, cần x >= 0
```

Ba hàm làm tròn dễ lẫn nhất. Hãy hình dung trục số: `floor` luôn đi sang **trái** (về số nguyên nhỏ
hơn), `ceil` luôn đi sang **phải**, còn `trunc` đi **về phía 0**, giống `int()`.

| `x` | `math.floor(x)` | `math.ceil(x)` | `math.trunc(x)` |
|---|---|---|---|
| `4.9` | 4 | 5 | 4 |
| `4.1` | 4 | 5 | 4 |
| `-4.1` | -5 | -4 | -4 |

Với số dương, đi sang trái cũng là đi về 0, nên `trunc` và `floor` cho cùng kết quả. Với số âm thì
khác nhau vì `floor` đi về phía âm vô cùng còn `trunc` chỉ cắt bỏ phần thập phân. Cả ba đều **không**
làm tròn tới số gần nhất: `math.ceil(4.1)` là 5 dù 4.1 gần 4 hơn.

Hai hàm còn lại trả về `float` kể cả khi kết quả tròn: `math.pow(2, 3)` là `8.0` trong khi `2 ** 3`
là `8`, và `math.sqrt(25)` là `5.0`. Gọi `math.sqrt` với số âm thì gặp `ValueError`.

```python
a, b = 3, 4
canh_huyen = math.sqrt(math.pow(a, 2) + math.pow(b, 2))   # 5.0 (định lý Pythagoras)
chu_vi = 2 * math.pi * 5                                   # chu vi đường tròn bán kính 5
```

Lệnh `import math` chỉ tạo ra một tên duy nhất là `math`; các hàm nằm **bên trong** nó. Vì vậy phải
gọi kèm tên module: `math.sqrt(25)`. Viết trần `sqrt(25)` sẽ gây `NameError`.
'''),
        dict(h="random: mô phỏng ngẫu nhiên", md=r'''
`random` sinh ra các giá trị ngẫu nhiên: mỗi lần chạy cho một kết quả khác, nên không thể ghi sẵn
output của các ví dụ dưới đây. Nó dùng cho mô phỏng khoa học, trò chơi, sinh dữ liệu kiểm thử.

```python
import random

random.random()           # số thực ngẫu nhiên trong khoảng [0, 1)
random.randint(1, 10)     # số nguyên từ 1 đến 10, GỒM cả 1 và 10

random.choice(["Rock", "Paper", "Scissors"])   # chọn 1 phần tử của dãy

my_list = [1, 2, 3, 4, 5]
random.shuffle(my_list)   # xáo trộn TẠI CHỖ (in-place), trả về None
print(my_list)            # ví dụ: [3, 1, 5, 2, 4]
```

| Hàm | Trả về | Cần nhớ |
|---|---|---|
| `random.random()` | Số thực trong `[0, 1)` | Có thể bằng 0, không bao giờ bằng 1 |
| `random.randint(a, b)` | Số nguyên từ `a` đến `b` | Gồm **cả hai biên** |
| `random.choice(dãy)` | Một phần tử của dãy | Dãy gốc không đổi |
| `random.shuffle(list)` | `None` | Chính list truyền vào bị xáo trộn |

Ký hiệu `[0, 1)` đọc là: ngoặc vuông thì gồm biên, ngoặc tròn thì không. Muốn khoảng rộng hơn thì
nhân lên: `random.random() * 10` nằm trong `[0, 10)`.

Hai điểm hay bị hỏi:

- `randint(a, b)` gồm **cả hai biên**, khác với `range(a, b)` không gồm `b`. Tung một xúc xắc là
  `random.randint(1, 6)`.
- `shuffle` thay đổi chính list được truyền vào và không trả về list mới, giống `list.sort()`. Viết
  `my_list = random.shuffle(my_list)` sẽ làm `my_list` thành `None`: `shuffle` xáo xong thì trả về
  `None`, và phép gán đem chính `None` đó đặt vào `my_list`.
'''),
        dict(h="datetime: ngày, giờ, timedelta và strftime", md=r'''
Thư viện chuẩn `datetime` có sẵn các kiểu dữ liệu cho thời gian, để bạn không phải tự nhớ tháng nào
có bao nhiêu ngày. Có hai loại cần phân biệt:

| Kiểu | Biểu diễn | Loại |
|---|---|---|
| `date` | Một ngày (năm, tháng, ngày) | Thời điểm |
| `time` | Một giờ trong ngày (giờ, phút, giây) | Thời điểm |
| `datetime` | Ngày kèm giờ | Thời điểm |
| `timedelta` | Độ dài một quãng thời gian | **Khoảng thời gian** |

```python
import datetime

datetime.datetime.now()                    # thời điểm hiện tại: YYYY-MM-DD HH:MM:SS.microseconds
datetime.date(2023, 12, 25)                # đối tượng ngày (năm, tháng, ngày)
datetime.time(12, 0, 0)                    # đối tượng giờ (giờ, phút, giây)
datetime.datetime(2024, 7, 4, 9, 30, 0)    # ngày + giờ
```

Chỗ dễ rối: **module** tên `datetime` chứa một **lớp** cũng tên `datetime`. Viết `import datetime`
thì phải gọi `datetime.datetime(...)` (module rồi tới lớp); viết `from datetime import datetime` thì
gọi thẳng `datetime(...)` như ví dụ dưới.

`timedelta` biểu diễn một **khoảng thời gian** (`days`, `seconds`, `minutes`, `hours`, `weeks`) và
có thể cộng/trừ với `datetime`: thời điểm cộng khoảng thời gian ra thời điểm mới. `strftime` đổi
thời gian thành chuỗi theo mẫu:

```python
from datetime import datetime, timedelta

d = datetime(2026, 11, 19, 20, 30)
print(d + timedelta(days=14))            # 2026-12-03 20:30:00
print(d.strftime("%d/%m/%Y %H:%M"))      # 19/11/2026 20:30
print(d.strftime("%A"))                  # Thursday
```

Ở dòng `print` đầu, Python tự lo việc sang tháng: 19 cộng 14 là 33, tháng 11 có 30 ngày, nên kết quả
là ngày 3 tháng 12. Ở dòng thứ hai, `strftime` đi qua chuỗi mẫu, thay mỗi mã `%…` bằng thành phần
tương ứng của `d` và giữ nguyên các ký tự khác như `/`, `:` và dấu cách.

| Mã | Ý nghĩa | Ví dụ |
|---|---|---|
| `%Y` | Năm đầy đủ | 2026 |
| `%m` | Tháng (01–12) | 11 |
| `%d` | Ngày (01–31) | 19 |
| `%H` | Giờ (00–23) | 20 |
| `%M` | Phút (00–59) | 30 |
| `%S` | Giây (00–59) | 09 |
| `%A` | Tên thứ trong tuần | Thursday |

> ⚠️ Dễ nhầm: `%m` (chữ thường) là **tháng**, `%M` (chữ hoa) là **phút**. Gõ nhầm thì Python không
> báo lỗi, chỉ in ra con số sai.
'''),
        dict(h="matplotlib: trực quan hóa dữ liệu", md=r'''
Trực quan hóa giúp truyền đạt thông tin hiệu quả ("một hình hơn ngàn lời"), nhìn nhanh xu hướng và
điểm bất thường (outliers). `matplotlib` là thư viện vẽ biểu đồ 2D phổ biến, thường dùng module
`pyplot` với bí danh `plt`:

```python
import matplotlib.pyplot as plt
```

Quy trình ba bước: **chuẩn bị dữ liệu** → **vẽ** bằng hàm phù hợp → **hiển thị** bằng `plt.show()`.

Chọn hàm vẽ theo câu hỏi mà biểu đồ cần trả lời:

| Biểu đồ | Hàm | Dùng khi | Câu hỏi nó trả lời |
|---|---|---|---|
| Đường (line) | `plt.plot(x, y)` | Biến thiên theo một trục liên tục, thường là thời gian | Tăng hay giảm theo thời gian? |
| Cột (bar) | `plt.bar(categories, values)` | So sánh các nhóm rời rạc | Nhóm nào lớn hơn? |
| Tròn (pie) | `plt.pie(sizes, labels=..., autopct=...)` | Tỉ trọng "phần trong tổng" | Mỗi phần chiếm bao nhiêu? |
| Histogram | `plt.hist(data, bins=...)` | Phân phối của một biến liên tục (tần suất theo khoảng) | Giá trị tập trung ở khoảng nào? |

> ⚠️ Biểu đồ cột và histogram trông giống nhau nhưng khác nghĩa. Ở `bar`, mỗi cột là một nhóm có
> tên và chiều cao do bạn đưa vào. Ở `hist`, mỗi cột là một khoảng giá trị, và chiều cao là số phần
> tử rơi vào khoảng đó, do thư viện tự đếm.

```python
plt.plot(x, y1, label="sin")
plt.plot(x, y2, label="cos")
plt.title("Sine and Cosine")      # tiêu đề
plt.xlabel("Angle (radians)")     # nhãn trục x
plt.ylabel("Amplitude")           # nhãn trục y
plt.legend()                      # chú giải, dựa trên label=... của từng đường
plt.show()
```

Đối chiếu với ba bước: `x`, `y1`, `y2` là các list đã chuẩn bị từ trước (bước 1). Hai lệnh
`plt.plot` vẽ hai đường lên **cùng một hình**, và các lệnh `title`, `xlabel`, `ylabel`, `legend` thêm
chú thích cho hình đó (bước 2). Tới `plt.show()` hình mới hiện ra (bước 3); thiếu lệnh này thì chương
trình chạy xong mà không thấy gì.

`label="sin"` mới chỉ đặt tên cho đường; phải gọi `plt.legend()` thì bảng chú giải mới xuất hiện.
Trong `plt.pie`, tham số `autopct` (ví dụ `"%1.1f%%"`) hiển thị **phần trăm** trên từng lát. Trong
`plt.hist`, tham số `bins` là số khoảng chia.
'''),
        dict(h="pandas: Series và DataFrame", md=r'''
`pandas` (bí danh `pd`) là công cụ tiêu chuẩn để xử lý dữ liệu bảng (Excel, CSV). Nó có hai kiểu dữ
liệu chính:

- **Series**: cấu trúc 1 chiều gồm **values** (dãy giá trị) và **index** (nhãn của từng giá trị).
  Có thể coi là một list mà mỗi phần tử có thêm một cái tên.
- **DataFrame**: một bảng (hàng × cột), có thể coi là nhiều Series chung index, mỗi cột là một
  Series. Tạo từ CSV (`pd.read_csv("elections.csv")`), từ dict (key là tên cột), hoặc từ Series.

```python
import pandas as pd

s = pd.Series([4, -2, 0, 6], index=["a", "b", "c", "d"])
s["a"]             # 4
s[["a", "c"]]      # chọn theo danh sách nhãn
s[s > 0]           # lọc bằng boolean mask: còn lại a và d

df = pd.DataFrame({"Fruit": ["Strawberry", "Orange"], "Price": [5.49, 3.99]})
```

Dòng `s[s > 0]` chạy theo hai bước. Trước hết `s > 0` so sánh **từng giá trị** với 0 và cho ra một
Series toàn `True`/`False`, gọi là boolean mask: a là `True`, b và c là `False`, d là `True`. Sau đó
`s[...]` chỉ giữ những vị trí có `True`, tức a (4) và d (6).

Với DataFrame, có ba cách trích xuất, khác nhau ở chỗ chỉ hàng và cột **bằng gì**:

| Cách trích xuất | Dựa trên | Slice |
|---|---|---|
| `df.loc[hàng, cột]` | **Nhãn** (label) của hàng và cột | **Gồm** cả biên phải |
| `df.iloc[hàng, cột]` | **Vị trí** số nguyên, bắt đầu từ 0 | **Không gồm** biên phải |
| `df[...]` | Tùy ngữ cảnh, chỉ nhận 1 đối số | Slice số hàng, không gồm biên phải |

Ví dụ với một DataFrame `df` có ba hàng mang nhãn `"a"`, `"b"`, `"c"` và hai cột `Fruit`, `Price`:

| Lệnh | Lấy được |
|---|---|
| `df.loc["a", "Price"]` | Ô ở hàng nhãn `a`, cột tên `Price` |
| `df.iloc[0, 1]` | Cũng ô đó: hàng thứ 0, cột thứ 1 |
| `df.loc["a":"b"]` | Hai hàng `a` và `b` |
| `df.iloc[0:1]` | Một hàng `a`, giống slice của list |

`df[3:7]` lấy các hàng 3, 4, 5, 6; `df["Year"]` lấy một cột; `df[["Year", "Result"]]` lấy nhiều cột
(nhớ hai lớp ngoặc vuông). Lấy nhanh vài dòng đầu/cuối: `df.head(n)`, `df.tail(n)`.

Một số phương thức khác: `df.sort_values(by="Price")` sắp xếp theo giá trị; `df.apply(f, axis=1)`
áp dụng hàm `f` cho **từng hàng**; `df.plot(x=..., y=..., kind="line")` vẽ biểu đồ trực tiếp (dựa
trên matplotlib, `kind` có thể là `line`, `bar`, `pie`, `hist`).
'''),
    ],
    pitfalls=[
        r'''`math.pow(2, 3)` trả về `8.0` (luôn là float), còn `2 ** 3` trả về `8`. `math.sqrt(25)` cũng là float: `5.0`.''',
        r'''Với số âm, `math.trunc(-4.1)` là `-4` nhưng `math.floor(-4.1)` là `-5`. `trunc` cắt bỏ, `floor` làm tròn xuống.''',
        r'''`random.randint(1, 10)` có thể trả về cả 1 lẫn 10. Đừng suy theo `range(1, 10)`.''',
        r'''`random.shuffle(ds)` xáo trộn tại chỗ và trả về `None`. Viết `ds = random.shuffle(ds)` là làm mất list.''',
        r'''Trong `strftime`, `%m` là tháng còn `%M` là phút; `%Y` là năm 4 chữ số; `%d` là ngày.''',
        r'''Slice của `.loc` **gồm** biên phải, còn slice của `.iloc` và `[ ]` thì **không gồm**: `df.loc[0:3]` có 4 hàng, `df.iloc[0:3]` có 3 hàng.''',
        r'''Chọn nhiều cột phải có hai lớp ngoặc vuông: `df[["Year", "Result"]]`. Quên lớp ngoặc trong là lỗi rất hay gặp.''',
    ],
    quiz=[
        dict(id="d26-q01", topic="lib", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
import math
print(math.ceil(4.1), math.floor(4.9), math.trunc(-4.7), math.floor(-4.7))
''',
             options=["5 4 -4 -5", "5 4 -5 -5", "4 5 -4 -5", "5 4 -4 -4"], answer=0, verify="stdout",
             explain=r'''`ceil` làm tròn lên (5), `floor` làm tròn xuống (4). Với số âm, `trunc(-4.7)` chỉ cắt phần thập phân nên là `-4`, còn `floor(-4.7)` đi về phía âm vô cùng nên là `-5`.'''),
        dict(id="d26-q02", topic="lib", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
import math
print(math.pow(2, 3), 2 ** 3, math.sqrt(25))
''',
             options=["8.0 8 5.0", "8 8 5", "8.0 8.0 5.0", "8 8 5.0"], answer=0, verify="stdout",
             explain=r'''`math.pow` luôn trả về `float` (`8.0`), toán tử `**` với hai số nguyên trả về `int` (`8`), và `math.sqrt` trả về `float` (`5.0`).'''),
        dict(id="d26-q03", topic="lib", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
import math
a, b = 6, 8
c = math.sqrt(a ** 2 + b ** 2)
print(c, math.ceil(c / 3))
''',
             options=["10.0 4", "10 3", "10.0 3", "100.0 34"], answer=0, verify="stdout",
             explain=r'''Theo định lý Pythagoras, `c = sqrt(36 + 64) = 10.0` (kiểu float). `c / 3` xấp xỉ 3.33 và `math.ceil` làm tròn **lên** thành 4.'''),
        dict(id="d26-q04", topic="lib", type="concept",
             q="`random.randint(1, 6)` có thể trả về những giá trị nào?",
             options=["Các số nguyên từ 1 đến 6, gồm cả 1 và 6",
                      "Các số nguyên từ 1 đến 5",
                      "Các số thực trong khoảng [1, 6)",
                      "Các số nguyên từ 2 đến 5"],
             answer=0,
             explain=r'''`randint(a, b)` trả về số nguyên ngẫu nhiên gồm **cả hai biên**. Slide: `random.randint(1, 10)` trả về số nguyên từ 1 đến 10. Số thực trong [0, 1) là kết quả của `random.random()`.'''),
        dict(id="d26-q05", topic="lib", type="output",
             q="Đoạn code sau in ra gì? (Kết quả không phụ thuộc vào thứ tự xáo trộn.)",
             code=r'''
import random
ds = [1, 2, 3, 4]
kq = random.shuffle(ds)
print(kq, len(ds), sorted(ds))
''',
             options=["None 4 [1, 2, 3, 4]", "[1, 2, 3, 4] 4 [1, 2, 3, 4]",
                      "None 0 []", "True 4 [1, 2, 3, 4]"],
             answer=0, verify="stdout",
             explain=r'''`random.shuffle` xáo trộn **tại chỗ** và trả về `None`, nên `kq` là `None`. List `ds` vẫn đủ 4 phần tử, chỉ đổi thứ tự; `sorted(ds)` sắp lại thành `[1, 2, 3, 4]`.'''),
        dict(id="d26-q06", topic="lib", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
from datetime import datetime, timedelta
d = datetime(2026, 12, 25, 9, 30)
han = d + timedelta(days=10)
print(han.strftime("%d/%m/%Y"))
''',
             options=["04/01/2027", "35/12/2026", "01/04/2027", "04/01/27"], answer=0, verify="stdout",
             explain=r'''Cộng `timedelta(days=10)` vào 25/12/2026 thì sang năm mới: 04/01/2027. `%d` là ngày, `%m` là tháng, `%Y` là năm đủ 4 chữ số.'''),
        dict(id="d26-q07", topic="lib", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
import datetime
t = datetime.datetime(2026, 3, 7, 14, 5, 9)
print(t.strftime("%Y-%m-%d %H:%M"))
''',
             options=["2026-03-07 14:05", "2026-05-07 14:03", "2026-3-7 14:5", "2026-03-07 02:05"],
             answer=0, verify="stdout",
             explain=r'''`%m` (chữ thường) là tháng `03`, `%M` (chữ hoa) là phút `05`; các mã này luôn in đủ hai chữ số. `%H` là giờ theo hệ 24 nên là `14`.'''),
        dict(id="d26-q08", topic="lib", type="concept",
             q="Lệnh nào cài thư viện `pandas` từ PyPI?",
             options=["`pip install pandas`", "`pip list pandas`", "`import pandas`", "`python install pandas`"],
             answer=0,
             explain=r'''`pip install <tên_thư_viện>` tải và cài gói từ PyPI. `pip list` chỉ liệt kê các gói đã cài; `import pandas` là câu lệnh Python để dùng thư viện **sau khi** đã cài.'''),
        dict(id="d26-q09", topic="lib", type="concept",
             q="Thư viện nào sau đây **không** thuộc thư viện chuẩn của Python (phải cài thêm bằng pip)?",
             options=["pandas", "math", "random", "datetime"], answer=0,
             explain=r'''`math`, `random`, `datetime` có sẵn trong mọi bản cài Python. `pandas` (cũng như `matplotlib`, `numpy`) là thư viện ngoài, cài bằng `pip install`.'''),
        dict(id="d26-q10", topic="lib", type="concept",
             q="Muốn **so sánh doanh số của 5 sản phẩm** (các nhóm rời rạc), hàm matplotlib nào phù hợp nhất?",
             options=["`plt.bar(categories, values)`", "`plt.plot(x, y)`", "`plt.hist(data, bins=30)`",
                      "`plt.legend()`"],
             answer=0,
             explain=r'''Biểu đồ cột dùng để so sánh các nhóm rời rạc (categories). `plt.plot` hợp với biến thiên theo trục liên tục như thời gian, `plt.hist` hợp với phân phối của một biến liên tục.'''),
        dict(id="d26-q11", topic="lib", type="concept",
             q="Muốn xem **phân phối** điểm thi của 1000 sinh viên (có bao nhiêu sinh viên trong từng khoảng điểm), nên dùng loại biểu đồ nào?",
             options=["Histogram: `plt.hist`", "Biểu đồ đường: `plt.plot`", "Biểu đồ tròn: `plt.pie`",
                      "Biểu đồ cột cho từng sinh viên: `plt.bar`"],
             answer=0,
             explain=r'''Histogram hiển thị phân phối của một biến liên tục: tần suất theo từng khoảng (số khoảng đặt bằng `bins`). Nó cho thấy độ lệch, đỉnh và độ trải rộng của dữ liệu.'''),
        dict(id="d26-q12", topic="lib", type="concept",
             q="Biểu đồ có hai đường `sin` và `cos`. Làm thế nào để hiện **chú giải** (legend) phân biệt hai đường?",
             options=["Gắn `label=...` cho mỗi lệnh `plt.plot` rồi gọi `plt.legend()`",
                      "Gọi `plt.title(\"sin, cos\")`",
                      "Gọi `plt.xlabel` hai lần, mỗi lần một tên",
                      "Thêm tham số `autopct` vào `plt.plot`"],
             answer=0,
             explain=r'''Mỗi đường được đặt tên qua `label=...`, sau đó `plt.legend()` vẽ bảng chú giải. `plt.title` chỉ đặt tiêu đề, `plt.xlabel` đặt nhãn trục x, còn `autopct` là tham số của `plt.pie`.'''),
        dict(id="d26-q13", topic="lib", type="concept",
             q="Trong lệnh `plt.pie(sizes, labels=labels, autopct=\"%1.1f%%\")`, tham số `autopct` dùng để làm gì?",
             options=["Hiển thị phần trăm trên từng lát của biểu đồ tròn",
                      "Tự động chọn màu cho từng lát",
                      "Xoay biểu đồ theo một góc bắt đầu",
                      "Đặt tiêu đề cho biểu đồ"],
             answer=0,
             explain=r'''Slide: `autopct` hiển thị phần trăm lên từng lát. Xoay biểu đồ là việc của `startangle`, màu là `colors`, tiêu đề là `plt.title`.'''),
        dict(id="d26-q14", topic="lib", type="concept",
             q="Một `Series` của pandas gồm hai thành phần nào?",
             options=["values (dãy giá trị) và index (nhãn của từng giá trị)",
                      "rows (hàng) và columns (cột)",
                      "keys (khóa) và items (cặp khóa, giá trị)",
                      "head (phần đầu) và tail (phần cuối)"],
             answer=0,
             explain=r'''Series là cấu trúc 1 chiều gồm **values** và **index**. Hàng và cột là cấu trúc của DataFrame; `head`, `tail` là phương thức lấy vài dòng đầu/cuối.'''),
        dict(id="d26-q15", topic="lib", type="concept",
             q="Sau khi chạy đoạn code sau, kết quả được in ra gồm những nhãn nào?",
             code=r'''
import pandas as pd

s = pd.Series([4, -2, 0, 6], index=["a", "b", "c", "d"])
mask = s > 0
print(s[mask])
''',
             options=["a và d", "a, c và d", "chỉ b", "a, b, c và d"], answer=0,
             explain=r'''`s > 0` tạo boolean mask: `True` ở `a` (4) và `d` (6), `False` ở `b` (-2) và `c` (0 không lớn hơn 0). `s[mask]` chỉ giữ các phần tử có mask `True`.'''),
        dict(id="d26-q16", topic="lib", type="concept",
             q="DataFrame `df` có 10 hàng với index mặc định 0, 1, 2, …, 9. `df.loc[0:3]` và `df.iloc[0:3]` lần lượt trả về bao nhiêu hàng?",
             options=["4 hàng và 3 hàng", "3 hàng và 3 hàng", "3 hàng và 4 hàng", "4 hàng và 4 hàng"],
             answer=0,
             explain=r'''`.loc` làm việc theo nhãn và slice **gồm cả biên phải**: các hàng nhãn 0, 1, 2, 3. `.iloc` làm việc theo vị trí và slice **không gồm biên phải**, giống list: các vị trí 0, 1, 2.'''),
        dict(id="d26-q17", topic="lib", type="concept",
             q="Với DataFrame `elections`, biểu thức `elections[3:7]` trả về gì?",
             options=["Các hàng ở vị trí 3, 4, 5, 6", "Các hàng ở vị trí 3, 4, 5, 6, 7",
                      "Các cột thứ 3 đến thứ 6", "Giá trị ở hàng 3, cột 7"],
             answer=0,
             explain=r'''Với `[ ]`, một slice số được hiểu là **cắt theo hàng** và biên phải bị loại trừ, nên lấy các hàng 3, 4, 5, 6.'''),
        dict(id="d26-q18", topic="lib", type="concept",
             q="Cách viết nào chọn đúng hai cột `Year` và `Result` của DataFrame `df`?",
             options=['`df[["Year", "Result"]]`', '`df["Year", "Result"]`',
                      '`df("Year", "Result")`', '`df.iloc["Year", "Result"]`'],
             answer=0,
             explain=r'''Chọn nhiều cột bằng `[ ]` phải truyền vào **một list** tên cột, tức là có hai lớp ngoặc vuông. Slide cảnh báo: lỗi hay gặp là quên ngoặc vuông bên trong. `.iloc` thì chỉ nhận vị trí số nguyên.'''),
        dict(id="d26-q19", topic="lib", type="concept",
             q="Lệnh `df.apply(f, axis=1)` áp dụng hàm `f` như thế nào?",
             options=["Cho từng hàng của DataFrame", "Cho từng cột của DataFrame",
                      "Chỉ cho hàng đầu tiên", "Một lần duy nhất cho cả bảng"],
             answer=0,
             explain=r'''Với DataFrame, `axis=1` nghĩa là chạy theo **hàng**: mỗi lần `f` nhận một hàng. Ví dụ slide dùng cách này để tính `Price * Quantity + 10` cho từng dòng sản phẩm.'''),
    ],
    exercises=[
        dict(id="d26-e01", topic="lib", level=1, mode="function",
             title="Mua dây chằng cột",
             recap=r'''
Thư viện chuẩn `math` có sẵn trong mọi bản cài Python, chỉ cần `import math` rồi gọi qua dấu chấm.

| Hàm | Ý nghĩa | Ví dụ |
|---|---|---|
| `math.sqrt(x)` | căn bậc hai, trả về `float` | `math.sqrt(25)` → `5.0` |
| `math.ceil(x)` | làm tròn **lên**, trả về `int` | `math.ceil(4.1)` → `5` |
| `math.floor(x)` | làm tròn **xuống**, trả về `int` | `math.floor(4.9)` → `4` |
| `math.trunc(x)` | cắt phần thập phân | `math.trunc(-4.1)` → `-4` |
| `math.pow(a, b)` | lũy thừa, **luôn** trả về `float` | `math.pow(2, 3)` → `8.0` |

Định lý Pythagoras: cạnh huyền `c = sqrt(a² + b²)`.
''',
             example=r'''
Một tấm vải dài `d` mét được cắt thành các khăn dài `k` mét. Hỏi được bao nhiêu khăn **trọn vẹn**,
và cần mua thêm ít nhất bao nhiêu mét nữa để cắt được `n` khăn:

```python
import math

def so_khan(d, k):
    return math.floor(d / k)          # chỉ đếm khăn trọn vẹn: làm tròn xuống

def met_can_mua(n, k, d):
    thieu = n * k - d
    return max(0, math.ceil(thieu))   # mua theo mét nguyên: làm tròn lên

print(so_khan(10, 1.5))               # 6
print(met_can_mua(8, 1.5, 10))        # 2
```

Chọn hàm làm tròn theo ngữ cảnh: "đủ dùng" thì làm tròn lên, "trọn vẹn" thì làm tròn xuống.
''',
             statement=r'''
Một cột thẳng đứng cao `chieu_cao` mét. Người ta căng một sợi dây thẳng từ **đỉnh cột** xuống một
điểm trên mặt đất cách **chân cột** `khoang_cach` mét. Cửa hàng chỉ bán dây theo **mét nguyên**.

Viết hàm `so_met_day(chieu_cao, khoang_cach)` trả về số mét dây ít nhất phải mua (kiểu `int`).
Độ dài dây là cạnh huyền của tam giác vuông, sau đó làm tròn **lên**.

Ví dụ: `so_met_day(5, 5)` trả về `8` vì cạnh huyền dài khoảng 7.07 mét.

Dùng `math.sqrt` và `math.ceil`.
''',
             starter=r'''
import math


def so_met_day(chieu_cao, khoang_cach):
    """Trả về số mét dây (số nguyên) cần mua để căng từ đỉnh cột xuống đất.

    Tham số:
        chieu_cao (float): chiều cao cột, >= 0.
        khoang_cach (float): khoảng cách từ chân cột tới điểm neo, >= 0.
    Trả về:
        int: độ dài cạnh huyền, làm tròn lên.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
import math


def so_met_day(chieu_cao, khoang_cach):
    """Trả về số mét dây (số nguyên) cần mua để căng từ đỉnh cột xuống đất."""
    canh_huyen = math.sqrt(chieu_cao ** 2 + khoang_cach ** 2)   # định lý Pythagoras
    return math.ceil(canh_huyen)                                # làm tròn lên, trả về int
''',
             hints=["Cạnh huyền: `math.sqrt(chieu_cao ** 2 + khoang_cach ** 2)`.",
                    "Làm tròn lên bằng `math.ceil(...)`; hàm này trả về `int`. Đừng dùng `round` hay `int()` vì chúng có thể làm tròn xuống."],
             tests=[dict(call="so_met_day(5, 5)", expect="8"),
                    dict(call="so_met_day(3, 4)", expect="5"),
                    dict(call="so_met_day(6, 8)", expect="10"),
                    dict(call="so_met_day(1, 1)", expect="2"),
                    dict(call="so_met_day(0, 7)", expect="7"),
                    dict(call="so_met_day(2.5, 6)", expect="7"),
                    dict(call="so_met_day(10, 0.5)", expect="11"),
                    dict(call="type(so_met_day(3, 4)).__name__", expect="'int'")]),
        dict(id="d26-e02", topic="lib", level=2, mode="function",
             title="Hạn nộp bài",
             recap=r'''
Thư viện `datetime` quản lý ngày giờ:

- `datetime.date(năm, tháng, ngày)` tạo một ngày; `datetime.datetime(...)` tạo ngày kèm giờ.
- `datetime.timedelta(days=...)` là một **khoảng thời gian**; cộng/trừ được với ngày, và Python tự
  lo việc sang tháng, sang năm, năm nhuận.
- Hiệu hai ngày là một `timedelta`; thuộc tính `.days` cho số ngày.
- `strftime(mẫu)` đổi ngày thành chuỗi: `%d` ngày (2 chữ số), `%m` tháng, `%Y` năm 4 chữ số,
  `%H` giờ, `%M` phút, `%S` giây, `%A` tên thứ.
''',
             example=r'''
Tính một người đã sống được bao nhiêu ngày tính tới một ngày cho trước, và in ngày sinh theo dạng
`yyyy-mm-dd`:

```python
import datetime

def so_ngay_da_song(sinh, hom_nay):
    return (hom_nay - sinh).days          # hiệu hai date là timedelta

sinh = datetime.date(2008, 3, 15)
print(so_ngay_da_song(sinh, datetime.date(2008, 4, 15)))   # 31
print(sinh.strftime("%Y-%m-%d"))                           # 2008-03-15
```

Bài dưới đây làm chiều ngược lại: **cộng** một `timedelta` vào một ngày rồi định dạng kết quả.
''',
             statement=r'''
Giảng viên giao bài vào ngày `ngay`/`thang`/`nam` và cho `so_ngay` ngày để làm.

Viết hàm `han_nop(nam, thang, ngay, so_ngay)` trả về **chuỗi** biểu diễn ngày hết hạn theo định dạng
`dd/mm/yyyy` (ngày và tháng luôn đủ hai chữ số).

Ví dụ: `han_nop(2026, 12, 25, 10)` trả về `"04/01/2027"`.

Dùng `datetime.date`, `datetime.timedelta` và `strftime`; không tự tính số ngày của từng tháng.
''',
             starter=r'''
import datetime


def han_nop(nam, thang, ngay, so_ngay):
    """Trả về ngày hết hạn (chuỗi dd/mm/yyyy) sau so_ngay ngày kể từ ngày giao bài.

    Tham số:
        nam, thang, ngay (int): ngày giao bài, là một ngày hợp lệ.
        so_ngay (int): số ngày được làm, >= 0.
    Trả về:
        str: ví dụ "04/01/2027".
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
import datetime


def han_nop(nam, thang, ngay, so_ngay):
    """Trả về ngày hết hạn (chuỗi dd/mm/yyyy) sau so_ngay ngày kể từ ngày giao bài."""
    ngay_giao = datetime.date(nam, thang, ngay)
    ngay_han = ngay_giao + datetime.timedelta(days=so_ngay)
    return ngay_han.strftime("%d/%m/%Y")
''',
             hints=["Tạo ngày giao bài: `datetime.date(nam, thang, ngay)`.",
                    "Cộng thêm khoảng thời gian: `ngay_giao + datetime.timedelta(days=so_ngay)`.",
                    "Định dạng bằng `strftime(\"%d/%m/%Y\")`: `%d` là ngày, `%m` là tháng (chữ thường), `%Y` là năm 4 chữ số."],
             tests=[dict(call="han_nop(2026, 12, 25, 10)", expect="'04/01/2027'"),
                    dict(call="han_nop(2026, 11, 19, 14)", expect="'03/12/2026'"),
                    dict(call="han_nop(2024, 2, 28, 1)", expect="'29/02/2024'"),
                    dict(call="han_nop(2026, 2, 28, 1)", expect="'01/03/2026'"),
                    dict(call="han_nop(2026, 1, 1, 0)", expect="'01/01/2026'"),
                    dict(call="han_nop(2026, 12, 31, 365)", expect="'31/12/2027'")]),
    ],
)
