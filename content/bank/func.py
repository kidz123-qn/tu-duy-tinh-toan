from genlib import run, options

BANK = dict(
    topic="func",
    recap=r'''
**Vì sao dùng hàm.** Tổ chức mã theo tên có nghĩa, dễ đọc và dễ gỡ lỗi, bỏ lặp lại (sửa một chỗ),
và dùng lại được ở chương trình khác. Python có sẵn **hàm dựng sẵn** như `max`, `min`, `abs`,
`round`, `int`, `type`, `print`, `input`; xem tài liệu bằng `help(round)`.

**Định nghĩa và gọi.** `def ten_ham(tham_so, ...):` là phần đầu (header), các dòng thụt lề là thân.
Câu lệnh `def` chỉ **tạo** hàm, chưa chạy thân; thân chỉ chạy khi **gọi** `ten_ham(doi_so, ...)`.
Tham số (parameter) nằm trong định nghĩa, đối số (argument) nằm trong lời gọi. Đối số truyền theo
vị trí hoặc theo tên: `tru(b=10, a=3)`.

**return.** Xác định giá trị đầu ra và **kết thúc** hàm ngay; lệnh sau `return` bị bỏ qua. Hàm
không có `return` trả về `None`. `return` đưa dữ liệu về nơi gọi, còn `print` chỉ hiện chữ lên màn
hình. Trả nhiều giá trị: `return q, r` (một tuple).

**Call stack.** Mỗi lời gọi tạo một **khung** (frame) mới trên ngăn xếp; hàm kết thúc thì khung bị
xoá và Python quay lại ngay sau chỗ đã gọi.

**Phạm vi biến.** Biến **toàn cục** khai báo ngoài mọi hàm; biến **cục bộ** tạo trong hàm và chỉ
dùng trong hàm đó. Hàm đọc được biến toàn cục, nhưng **gán** một tên trong hàm sẽ tạo biến cục bộ
mới (đọc trước khi gán gây `UnboundLocalError`). Muốn sửa biến toàn cục phải khai báo `global`.
Chỉ nên dùng biến toàn cục cho hằng số hoặc cấu hình chung.

**Mô-đun.** Mỗi tệp `.py` là một mô-đun; tên mô-đun là tên tệp. `import math` rồi gọi `math.sqrt(x)`;
`from math import sqrt` rồi gọi `sqrt(x)`. Khối `if __name__ == "__main__":` chỉ chạy khi tệp được
chạy trực tiếp, không chạy khi tệp bị import.

**Đặc tả và kiểm thử.** Đặc tả viết trong docstring, mô tả **cách dùng** (mục đích, tham số và
tiền điều kiện, giá trị trả về, tác dụng phụ, ví dụ) chứ không mô tả cách cài đặt. `assert <điều kiện>, "thông báo"`
đúng thì chạy tiếp, sai thì ném `AssertionError`. TDD: viết đặc tả → tạo kiểm thử → cài đặt → chạy
kiểm thử → chỉnh sửa tới khi qua hết. Quy tắc 1–2–0: 1 ca thường, 2 ca biên, tạm bỏ qua ca bất thường.
Hộp đen chọn ca thử chỉ từ đặc tả; hộp kính dựa cả vào mã nguồn để phủ mọi nhánh.

```python
def chia(a, b):
    """Trả về (thương nguyên, số dư) của a cho b. Tiền điều kiện: b != 0."""
    return a // b, a % b

q, r = chia(17, 5)
assert (q, r) == (3, 2)
```
''',
    examples=[
        dict(title="print hay return: giá trị trả về là gì?", md=r'''
**Đề:** đoạn code sau in ra gì?

```python
def f(x):
    print(x * 2)

def g(x):
    return x * 2

a = f(3)
b = g(3)
print(a, b)
```

**Cách làm:** chạy theo từng dòng, để ý cái gì **hiện lên màn hình** và cái gì được **trả về**.

1. `a = f(3)`: thân `f` chạy, `print(6)` in ra `6`. `f` không có `return` nên trả về `None`, vậy `a = None`.
2. `b = g(3)`: `g` không in gì, chỉ trả về 6, vậy `b = 6`.
3. `print(a, b)` in `None 6`.

**Đáp án:** hai dòng `6` và `None 6`. Dòng `6` đầu tiên là do `print` bên trong `f`, không phải giá trị của `a`.
'''),
        dict(title="Biến cục bộ, toàn cục và global", md=r'''
**Đề:** đoạn code sau in ra gì?

```python
n = 1

def a():
    n = 5
    return n

def b():
    global n
    n = n + 10
    return n

print(a(), n)
print(b(), n)
```

**Cách làm:**

1. Trong `a`, lệnh gán `n = 5` tạo một biến **cục bộ** tên `n`; biến toàn cục `n` vẫn là 1.
   Dòng đầu in `5 1`.
2. Trong `b`, `global n` nói rằng `n` là biến toàn cục, nên `n = n + 10` sửa thẳng biến toàn cục
   thành 11. Dòng hai in `11 11`.

**Đáp án:** `5 1` rồi `11 11`. Không có `global` mà viết `n = n + 10` thì sẽ gặp `UnboundLocalError`.
'''),
        dict(title="Thứ tự in theo call stack", md=r'''
**Đề:** đoạn code sau in ra gì?

```python
def trong():
    print("B")
    return 2

def ngoai():
    print("A")
    x = trong()
    print("C", x)
    return x + 1

print(ngoai())
```

**Cách làm:** vẽ call stack.

| Bước | Stack (đáy → đỉnh) | In ra |
|---|---|---|
| Gọi `ngoai()` | `ngoai` | `A` |
| `ngoai` gọi `trong()` | `ngoai`, `trong` | `B` |
| `trong` trả 2, khung bị xoá | `ngoai` | |
| `ngoai` chạy tiếp | `ngoai` | `C 2` |
| `ngoai` trả 3, khung bị xoá | (trống) | `3` (do `print` ngoài cùng) |

**Đáp án:** bốn dòng `A`, `B`, `C 2`, `3`. Lệnh `print(ngoai())` phải đợi `ngoai` chạy xong mới có giá trị để in.
'''),
        dict(title="Chọn ca kiểm thử theo quy tắc 1–2–0", md=r'''
**Đề:** hàm `giam_gia(tong)` có đặc tả: "đơn từ 500000 đồng trở lên được giảm 10%, đơn dưới mức đó
không được giảm; `tong` là số nguyên không âm". Hãy chọn các ca kiểm thử.

**Cách làm:**

1. **1 ca thường** (happy path): một đơn phổ biến, ví dụ `tong = 200000` → `200000`.
2. **2 ca biên** quanh ngưỡng 500000: ngay tại ngưỡng `500000` → `450000.0`, và ngay dưới ngưỡng
   `499999` → `499999`. Lỗi kiểu viết `>` thay cho `>=` chỉ lộ ra ở đúng ca biên.
3. **0 ca bất thường**: số âm, chuỗi, số cực lớn tạm bỏ qua vì đặc tả đã loại trừ.

```python
assert giam_gia(200000) == 200000
assert giam_gia(500000) == 450000.0
assert giam_gia(499999) == 499999
```

Đây là kiểm thử **hộp đen**: chỉ cần đặc tả, chưa cần xem thân hàm.
'''),
    ],
    questions=[
        # ---------------- Mức 1: cơ bản ----------------
        dict(id="bk-func-001", topic="func", type="concept", level=1,
             q="Theo slide, lý do nào sau đây là lợi ích của việc dùng hàm?",
             options=["Bỏ lặp lại: khi cần sửa chỉ phải sửa ở một chỗ, và dùng lại được ở chương trình khác",
                      "Chương trình có hàm luôn chạy nhanh hơn chương trình không có hàm",
                      "Python bắt buộc mọi câu lệnh phải nằm trong một hàm",
                      "Đã dùng hàm thì không cần kiểm thử chương trình nữa"], answer=0,
             explain=r'''Slide liệt kê: tổ chức mã theo tên có nghĩa, dễ đọc và gỡ lỗi, loại bỏ lặp lại, dùng lại trong chương trình khác. Hàm không làm chương trình nhanh hơn và vẫn cần được kiểm thử.'''),
        dict(id="bk-func-002", topic="func", type="concept", level=1,
             q="Khi Python chạy tới câu lệnh `def tinh(a, b):` (cùng thân hàm bên dưới), điều gì xảy ra?",
             options=["Hàm `tinh` được tạo ra nhưng thân hàm chưa chạy",
                      "Thân hàm chạy ngay một lần với `a` và `b` bằng 0",
                      "Thân hàm chạy ngay một lần với `a` và `b` bằng `None`",
                      "Python báo lỗi vì `a` và `b` chưa có giá trị"], answer=0,
             check=r'''
log = []
def tinh(a, b):
    log.append("chạy")
    return a + b
if log == []:
    print("Hàm `tinh` được tạo ra nhưng thân hàm chưa chạy")
''',
             explain=r'''Định nghĩa hàm chỉ tạo hàm mới, chưa thực thi. Thân hàm chỉ chạy khi có lời gọi như `tinh(2, 3)`; lúc đó tham số mới nhận giá trị.'''),
        dict(id="bk-func-003", topic="func", type="concept", level=1,
             q="Trong định nghĩa `def doi_km(km):`, tên `km` được gọi là gì?",
             options=["Tham số (parameter)", "Đối số (argument)", "Giá trị trả về", "Biến toàn cục"], answer=0,
             explain=r'''Tên nằm trong ngoặc của **định nghĩa** là tham số: biến đại diện cho đầu vào. Giá trị cụ thể đặt trong ngoặc của **lời gọi**, ví dụ `doi_km(42)`, mới là đối số.'''),
        dict(id="bk-func-004", topic="func", type="concept", level=1,
             q="Hai từ khoá đặc biệt nào được slide nhấn mạnh khi viết một hàm có đầu ra?",
             options=["`def` và `return`", "`function` và `return`", "`def` và `print`", "`func` và `output`"], answer=0,
             explain=r'''Phần đầu hàm bắt đầu bằng từ khoá `def`; đầu ra được xác định bằng từ khoá `return`. `print` là một hàm dựng sẵn chứ không phải từ khoá, và không tạo ra giá trị trả về.'''),
        dict(id="bk-func-005", topic="func", type="concept", level=1,
             q="Khi gặp câu lệnh `return <biểu thức>` trong thân hàm, Python làm gì?",
             options=["Tính biểu thức, đưa giá trị đó về nơi gọi và kết thúc hàm ngay",
                      "In giá trị ra màn hình rồi chạy tiếp các lệnh phía sau",
                      "Lưu giá trị vào một biến toàn cục trùng tên với hàm",
                      "Quay lại dòng đầu của hàm và chạy lại thân hàm"], answer=0,
             check=r'''
log = []
def f():
    return 7
    log.append("sau return")
if f() == 7 and log == []:
    print("Tính biểu thức, đưa giá trị đó về nơi gọi và kết thúc hàm ngay")
''',
             explain=r'''`return` vừa xác định đầu ra vừa kết thúc thực thi hàm, nên các lệnh sau nó bị bỏ qua. Nó không in gì lên màn hình.'''),
        dict(id="bk-func-006", topic="func", type="concept", level=1,
             q="Hàm dựng sẵn (built-in function) là gì?",
             options=["Hàm Python cung cấp sẵn, dùng ngay mà không cần định nghĩa, ví dụ `max`, `round`",
                      "Hàm do bạn tự định nghĩa bằng `def` ở đầu chương trình",
                      "Hàm chỉ dùng được sau khi viết `import math`",
                      "Hàm không nhận tham số nào"], answer=0,
             check=r'''
if max(3, 8) == 8 and round(3.14159, 2) == 3.14:
    print("Hàm Python cung cấp sẵn, dùng ngay mà không cần định nghĩa, ví dụ `max`, `round`")
''',
             explain=r'''`max`, `min`, `abs`, `round`, `int`, `type`, `print`, `input` đều có sẵn. Hàm trong `math` như `sqrt` thì thuộc một mô-đun, phải `import` trước.'''),
        dict(id="bk-func-007", topic="func", type="concept", level=1,
             q="Muốn đọc tài liệu của hàm `round` ngay trong chế độ tương tác của Python, gõ lệnh nào?",
             options=["`help(round)`", "`doc(round)`", "`round.help()`", "`print(round)`"], answer=0,
             explain=r'''Slide dùng `help(round)` để hiển thị tên hàm, tham số và mô tả hành vi. `help` cũng hiển thị docstring của hàm do bạn tự viết.'''),
        dict(id="bk-func-008", topic="func", type="concept", level=1,
             q="Theo slide, đặc tả (specification) của một hàm thường được viết ở đâu?",
             options=["Trong docstring: chuỗi ba nháy đặt ngay dưới dòng `def`",
                      "Trong chú thích `#` ở cuối tệp",
                      "Trong tên của hàm, càng dài càng rõ",
                      "Trong một lệnh `print` ở đầu thân hàm"], answer=0,
             explain=r'''Đặc tả thường viết dưới dạng docstring bằng dấu nháy ba; `help()` sẽ hiển thị nó. Chú thích `#` không được `help()` đọc, còn `print` thì in ra mỗi lần gọi hàm.'''),
        dict(id="bk-func-009", topic="func", type="concept", level=1,
             q="Trong kiểm thử, câu lệnh `assert` được dùng để làm gì?",
             options=["Kiểm tra một điều kiện phải đúng; sai thì báo lỗi ngay để phát hiện sai sót sớm",
                      "Gán giá trị mặc định cho tham số của hàm",
                      "In kết quả của hàm ra màn hình cho dễ xem",
                      "Bỏ qua các lỗi xảy ra trong hàm"], answer=0,
             explain=r'''`assert <điều kiện>, "thông báo"`: điều kiện đúng thì chương trình chạy tiếp, sai thì ném `AssertionError` kèm thông báo. Nhờ vậy một ca kiểm thử sai lộ ra ngay.'''),
        dict(id="bk-func-010", topic="func", type="concept", level=1,
             q="Theo slide, mô-đun (module) trong Python là gì?",
             options=["Tập hợp biến và hàm trong một tệp `.py`, dùng lại bằng `import`",
                      "Một hàm có nhiều hơn ba tham số",
                      "Một thư mục chứa các tệp dữ liệu",
                      "Phần thân của một vòng lặp"], answer=0,
             explain=r'''Lưu code vào tệp `.py` là có một mô-đun; tên mô-đun là tên tệp. Truy cập phần bên trong bằng dấu chấm, ví dụ `math.pi`.'''),
        dict(id="bk-func-011", topic="func", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def lap_phuong(x):
    return x ** 3

print(lap_phuong(2) - lap_phuong(1))
''',
             options=["7", "1", "8", "6"], answer=0, verify="stdout",
             explain=r'''`lap_phuong(2)` trả về 8, `lap_phuong(1)` trả về 1, hiệu là 7.'''),
        dict(id="bk-func-012", topic="func", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def chao(ten):
    return "Xin chào " + ten

loi = chao("An")
print(loi + "!")
''',
             options=["Xin chào An!", "Xin chào ten!", "None!", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''Đối số `"An"` được gán cho tham số `ten`; hàm trả về chuỗi `"Xin chào An"` và chuỗi này được nối thêm `"!"`.'''),
        dict(id="bk-func-013", topic="func", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def f():
    print("trong f")

print("bắt đầu")
f()
print("kết thúc")
''',
             options=["bắt đầu\ntrong f\nkết thúc", "trong f\nbắt đầu\nkết thúc",
                      "bắt đầu\nkết thúc", "bắt đầu\nkết thúc\ntrong f"], answer=0, verify="stdout",
             explain=r'''Định nghĩa `f` ở đầu không in gì. Lệnh chạy theo thứ tự: in "bắt đầu", gọi `f()` thì thân hàm in "trong f", rồi in "kết thúc".'''),
        dict(id="bk-func-014", topic="func", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def f():
    print("A")

print("B")
''',
             options=["B", "A\nB", "B\nA", "(không in gì)"], answer=0, verify="stdout",
             explain=r'''Hàm `f` được định nghĩa nhưng **không** được gọi lần nào, nên `print("A")` không bao giờ chạy.'''),
        dict(id="bk-func-015", topic="func", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = max(4, -7, 2)
y = abs(-7)
print(x, y, x == y)
''',
             options=["4 7 False", "-7 7 True", "4 -7 False", "7 7 True"], answer=0, verify="stdout",
             explain=r'''`max(4, -7, 2)` là 4; `abs(-7)` là 7. Hai giá trị khác nhau nên `x == y` là `False`.'''),
        dict(id="bk-func-016", topic="func", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def tong3(a, b, c):
    return a * 100 + b * 10 + c

print(tong3(1, 2, 3), tong3(c=1, a=2, b=3))
''',
             options=["123 231", "123 123", "123 132", "123 Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''Lời gọi thứ hai truyền theo **tên**: `a = 2`, `b = 3`, `c = 1`, bất kể thứ tự viết. Kết quả là 2·100 + 3·10 + 1 = 231.'''),
        # ---------------- Mức 2: vận dụng ----------------
        dict(id="bk-func-017", topic="func", type="concept", level=2,
             q="Phát biểu nào **sai** về một hàm không có câu lệnh `return`?",
             options=["Gọi hàm đó sẽ gây lỗi vì thiếu giá trị trả về",
                      "Hàm vẫn chạy hết các lệnh trong thân rồi mới kết thúc",
                      "Lời gọi hàm đó trả về giá trị đặc biệt `None`",
                      "Có thể gán kết quả lời gọi cho một biến, biến đó nhận `None`"], answer=0,
             check=r'''
log = []
def f():
    log.append(1)
    log.append(2)
kq = f()
if kq is None and log == [1, 2]:
    print("Gọi hàm đó sẽ gây lỗi vì thiếu giá trị trả về")
''',
             explain=r'''Không có lỗi nào: thực thi kết thúc ở dòng cuối của hàm và trả về `None`. Lỗi chỉ xuất hiện về sau nếu bạn dùng `None` như một số, ví dụ `f() + 1`.'''),
        dict(id="bk-func-018", topic="func", type="concept", level=2,
             q="Hàm `a` gọi hàm `b`. Khi `b` chạy xong, call stack thay đổi thế nào?",
             options=["Khung của `b` bị xoá, Python quay lại chạy tiếp trong `a` ngay sau lời gọi `b()`",
                      "Khung của `a` bị xoá trước, rồi đến khung của `b`",
                      "Cả hai khung bị xoá cùng lúc và chương trình dừng",
                      "Python quay lại dòng đầu tiên của `a` và chạy lại từ đầu"], answer=0,
             explain=r'''Mỗi lời gọi đẩy một khung lên đỉnh stack; hàm kết thúc thì khung của nó bị xoá. Khung bên dưới (của `a`) vẫn nhớ đang dừng ở đâu nên chạy tiếp từ ngay sau lời gọi.'''),
        dict(id="bk-func-019", topic="func", type="concept", level=2,
             q="Vì sao slide khuyên chỉ nên dùng biến toàn cục cho hằng số hoặc cấu hình chung?",
             options=["Vì để các hàm sửa biến toàn cục làm chương trình khó theo dõi và dễ sinh lỗi bất ngờ",
                      "Vì biến toàn cục chỉ được phép chứa số nguyên",
                      "Vì Python giới hạn mỗi chương trình tối đa một biến toàn cục",
                      "Vì hàm không thể đọc giá trị của biến toàn cục"], answer=0,
             explain=r'''Hàm vẫn đọc được biến toàn cục. Vấn đề là nếu nhiều hàm cùng sửa một biến toàn cục, khó biết ai đổi nó lúc nào; truyền dữ liệu qua tham số và `return` rõ ràng hơn.'''),
        dict(id="bk-func-020", topic="func", type="concept", level=2,
             q="Quy tắc nào **đúng** về biến trong hàm (khi không dùng từ khoá `global`)?",
             options=["Gán một tên trong thân hàm sẽ tạo biến cục bộ mới, chỉ tồn tại trong hàm đó",
                      "Hàm không đọc được bất kỳ biến toàn cục nào",
                      "Biến cục bộ vẫn dùng được ở ngoài sau khi hàm kết thúc",
                      "Mọi biến tạo trong hàm tự động trở thành biến toàn cục"], answer=0,
             check=r'''
def f():
    t = 5
    return t
f()
try:
    t
except NameError:
    print("Gán một tên trong thân hàm sẽ tạo biến cục bộ mới, chỉ tồn tại trong hàm đó")
''',
             explain=r'''Biến cục bộ sinh ra khi hàm chạy và mất đi khi khung của hàm bị xoá; dùng nó ở ngoài gây `NameError`. Hàm vẫn **đọc** được biến toàn cục, chỉ không gán được nếu thiếu `global`.'''),
        dict(id="bk-func-021", topic="func", type="concept", level=2,
             q="So sánh `import math` và `from math import sqrt`. Phát biểu nào đúng?",
             options=["Cách đầu gọi bằng `math.sqrt(x)`, cách sau gọi thẳng `sqrt(x)`",
                      "Cả hai cách đều chỉ gọi được bằng `sqrt(x)`",
                      "`from math import sqrt` vẫn phải gọi bằng `math.sqrt(x)`",
                      "`import math` chỉ dùng được trong chế độ tương tác"], answer=0,
             check=r'''
import math
from math import sqrt
if math.sqrt(16) == sqrt(16) == 4.0:
    print("Cách đầu gọi bằng `math.sqrt(x)`, cách sau gọi thẳng `sqrt(x)`")
''',
             explain=r'''`import math` đưa tên `math` vào chương trình, truy cập bên trong bằng dấu chấm. `from math import sqrt` đưa thẳng tên `sqrt` vào, nên gọi không cần tiền tố.'''),
        dict(id="bk-func-022", topic="func", type="concept", level=2,
             q="Khối `if __name__ == \"__main__\":` ở cuối một tệp dùng để làm gì?",
             options=["Chỉ chạy đoạn code bên trong khi tệp được chạy trực tiếp, không chạy khi tệp bị import",
                      "Bắt buộc phải có thì Python mới chạy được tệp",
                      "Đặt tên mô-đun thành `__main__` cho mọi tệp khác dùng",
                      "Chỉ chạy đoạn code bên trong khi tệp được import từ tệp khác"], answer=0,
             explain=r'''Khi chạy `python ten_tep.py`, biến `__name__` của tệp là `"__main__"`; khi bị import, `__name__` là tên tệp. Nhờ vậy các lời gọi thử nghiệm không tự chạy khi người khác import hàm của bạn.'''),
        dict(id="bk-func-023", topic="func", type="concept", level=2,
             q="Theo slide, đặc tả của một hàm mô tả điều gì?",
             options=["Cách dùng hàm: làm gì, nhận gì (kèm tiền điều kiện), trả về gì",
                      "Từng dòng code trong thân hàm hoạt động ra sao",
                      "Hàm chạy mất bao nhiêu mili giây",
                      "Tên người viết và ngày viết hàm"], answer=0,
             explain=r'''Slide nhấn mạnh: đặc tả mô tả **cách dùng**, không phải cách cài đặt; người viết phải tưởng tượng mình là người dùng hàm.'''),
        dict(id="bk-func-024", topic="func", type="concept", level=2,
             q="Theo TDD, bạn viết đặc tả và các ca kiểm thử cho `fib(n)` trước, thân hàm tạm là `return 0`. Lần chạy kiểm thử đầu tiên cho kết quả thế nào là bình thường?",
             options=["Một số kiểm thử thất bại, vì hàm chưa được cài đặt",
                      "Mọi kiểm thử đều phải qua ngay từ lần đầu",
                      "Python báo lỗi cú pháp vì thân hàm quá ngắn",
                      "Không chạy được kiểm thử khi hàm chưa viết xong"], answer=0,
             explain=r'''Trong TDD, test được viết trước nên thất bại lúc đầu là đúng kỳ vọng (slide: "Chạy test → thất bại"). Sau đó mới cài đặt và chỉnh sửa tới khi qua hết.'''),
        dict(id="bk-func-025", topic="func", type="concept", level=2,
             q="Khi một kiểm thử thất bại, slide khuyên việc gì **trước tiên**?",
             options=["Đọc kỹ thông báo lỗi, xác định ca nào thất bại và vì sao",
                      "Sửa thử vài dòng ngẫu nhiên rồi chạy lại cho nhanh",
                      "Xoá ca kiểm thử bị thất bại cho chương trình chạy qua",
                      "Viết lại toàn bộ hàm từ đầu"], answer=0,
             explain=r'''Slide: "Đừng hoảng & đừng sửa bừa — đọc kỹ thông báo lỗi — xác định ca nào thất bại & vì sao". Xoá test chỉ che giấu lỗi chứ không sửa được nó.'''),
        dict(id="bk-func-026", topic="func", type="concept", level=2,
             q="Trong quy tắc kiểm thử 1–2–0, chữ số **0** nghĩa là gì?",
             options=["Tạm bỏ qua các trường hợp hiếm hoặc không hợp lệ, bổ sung sau nếu cần",
                      "Hàm đơn giản thì không cần ca kiểm thử nào",
                      "Luôn phải thử với đầu vào bằng 0",
                      "Số ca kiểm thử thất bại phải bằng 0"], answer=0,
             explain=r'''1 là ca thường (happy path), 2 là hai ca biên (tại ranh giới và ngay ngoài ranh giới), 0 là tạm chưa xét ca bất thường (outliers) để tiết kiệm công sức.'''),
        dict(id="bk-func-027", topic="func", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 3

def f(x):
    x = x * 2
    return x

print(f(5), x)
''',
             options=["10 3", "10 10", "6 3", "10 5"], answer=0, verify="stdout",
             explain=r'''Tham số `x` của `f` là biến cục bộ, nhận giá trị 5 từ đối số; gán lại nó không ảnh hưởng biến toàn cục `x = 3`.'''),
        dict(id="bk-func-028", topic="func", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def a():
    print("a")
    return 1

def b():
    print("b")
    return 2

print(a() + b())
''',
             options=["a\nb\n3", "3\na\nb", "a\nb\n12", "b\na\n3"], answer=0, verify="stdout",
             explain=r'''Để tính `a() + b()`, Python gọi `a()` trước (in `a`), rồi `b()` (in `b`), cộng 1 + 2 rồi mới đưa 3 cho `print` ngoài cùng.'''),
        dict(id="bk-func-029", topic="func", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def chan_dau_tien(lst):
    for x in lst:
        if x % 2 == 0:
            return x

print(chan_dau_tien([3, 5, 8, 6]), chan_dau_tien([1, 3]))
''',
             options=["8 None", "8 -1", "6 None", "8 0"], answer=0, verify="stdout",
             explain=r'''Gặp số chẵn đầu tiên là 8 thì `return` ngay. Với `[1, 3]`, vòng lặp chạy hết mà không gặp `return` nào, nên hàm trả về `None`.'''),
        dict(id="bk-func-030", topic="func", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def chia(a, b):
    return a // b, a % b

q, r = chia(17, 5)
print(q, r, chia(9, 3))
''',
             options=["3 2 (3, 0)", "3 2 3 0", "3.4 2 (3, 0)", "3 2 [3, 0]"], answer=0, verify="stdout",
             explain=r'''`return a // b, a % b` trả về một tuple. Gán `q, r = ...` tách tuple thành hai biến; còn in thẳng `chia(9, 3)` thì hiện cả tuple `(3, 0)`.'''),
        dict(id="bk-func-031", topic="func", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def them(ds):
    ds.append(0)

a = [1]
them(a)
them(a)
print(a)
''',
             options=["[1, 0, 0]", "[1]", "[1, 0]", "None"], answer=0, verify="stdout",
             explain=r'''Tham số `ds` trỏ tới **chính** list `a`, nên `ds.append(0)` sửa thẳng `a`. Gọi hai lần thì thêm hai số 0.'''),
        dict(id="bk-func-032", topic="func", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def f(x):
    print("x =", x)
    return x + 1

y = f(f(1))
print(y)
''',
             options=["x = 1\nx = 2\n3", "x = 2\nx = 1\n3", "x = 1\n3", "x = 1\nx = 2\n2"], answer=0,
             verify="stdout",
             explain=r'''Lời gọi bên trong `f(1)` chạy trước: in `x = 1` và trả về 2. Sau đó `f(2)` in `x = 2` và trả về 3, gán cho `y`.'''),
        dict(id="bk-func-033", topic="func", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
print(tinh(2))

def tinh(x):
    return x * 10
''',
             options=["Lỗi NameError", "In ra 20", "In ra None", "Lỗi TypeError"], answer=0,
             verify="error:NameError",
             explain=r'''Python chạy từ trên xuống: khi gặp `tinh(2)`, câu lệnh `def tinh` chưa chạy nên tên `tinh` chưa tồn tại. Hàm phải được định nghĩa trước khi gọi.'''),
        dict(id="bk-func-034", topic="func", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
def chia_doi(n):
    assert n % 2 == 0, "n phải chẵn"
    return n // 2

print(chia_doi(10))
print(chia_doi(7))
''',
             options=["In ra 5, rồi Lỗi AssertionError", "In ra 5 và 3",
                      "In ra 5 và 3.5", "Lỗi AssertionError ngay, chưa in gì"], answer=0,
             verify="error:AssertionError",
             explain=r'''Lời gọi đầu thoả điều kiện nên in 5. Với 7, `7 % 2 == 0` sai nên `assert` ném `AssertionError` với thông báo "n phải chẵn" trước khi kịp `return`.'''),
        dict(id="bk-func-035", topic="func", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
tong = 0

def cong(x):
    global tong
    tong += x
    return tong

cong(4)
print(cong(6), tong)
''',
             options=["10 10", "6 10", "10 0", "6 0"], answer=0, verify="stdout",
             explain=r'''Nhờ `global`, hàm sửa thẳng biến toàn cục: sau `cong(4)` là 4, sau `cong(6)` là 10. Kết quả trả về và biến toàn cục cùng là 10.'''),
        dict(id="bk-func-036", topic="func", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def la_chan(n):
    return n % 2 == 0

print(la_chan(4), not la_chan(7), la_chan(4) + la_chan(6))
''',
             options=["True True 2", "True False 2", "True True True", "4 7 10"], answer=0, verify="stdout",
             explain=r'''Hàm trả về giá trị `bool`. `not la_chan(7)` là `not False`, tức `True`. Cộng hai giá trị `True` thì Python coi mỗi `True` là 1, nên được 2.'''),
        dict(id="bk-func-037", topic="func", type="fill", level=2,
             q="Hàm `trung_binh(a, b)` cần **trả về** trung bình cộng để nơi gọi dùng tiếp. Điền gì vào chỗ `____`?",
             code=r'''
def trung_binh(a, b):
    ____ (a + b) / 2

diem = trung_binh(7, 9)
print(diem + 1)
''',
             options=["return", "print", "assert", "global"], answer=0,
             check=r'''
def trung_binh(a, b):
    return (a + b) / 2
if trung_binh(7, 9) + 1 == 9.0:
    print("return")
''',
             explain=r'''Chỉ `return` đưa giá trị về nơi gọi. Dùng `print` thì `diem` nhận `None` và `diem + 1` gây `TypeError`.'''),
        # ---------------- Mức 3: nâng cao ----------------
        dict(id="bk-func-038", topic="func", type="concept", level=3,
             q="Với `x = 5` khai báo ở ngoài, hàm `def f(): return x * 2` gọi được và trả về 10, nhưng `def g(): x = x + 1` thì gây `UnboundLocalError`. Giải thích nào đúng?",
             options=["Hàm được đọc biến toàn cục; nhưng có lệnh gán `x = ...` trong `g` nên `x` thành biến cục bộ của `g`, và nó bị đọc trước khi có giá trị",
                      "Hàm `f` tự tạo bản sao của `x`, còn `g` thì không",
                      "Phép cộng không được dùng với biến toàn cục, chỉ phép nhân được",
                      "`g` lỗi vì hàm không có `return` thì không được dùng biến"], answer=0,
             check=r'''
x = 5
def f():
    return x * 2
def g():
    x = x + 1
try:
    g()
except UnboundLocalError:
    if f() == 10:
        print("Hàm được đọc biến toàn cục; nhưng có lệnh gán `x = ...` trong `g` nên `x` thành biến cục bộ của `g`, và nó bị đọc trước khi có giá trị")
''',
             explain=r'''Python quyết định một tên là cục bộ nếu trong hàm có lệnh **gán** cho nó. Trong `g`, vế phải `x + 1` đọc `x` cục bộ lúc chưa gán nên lỗi. Thêm `global x` vào đầu `g` thì sửa được.'''),
        dict(id="bk-func-039", topic="func", type="concept", level=3,
             q="Kiểm thử hộp kính (glass box) khác kiểm thử hộp đen (black box) ở điểm nào?",
             options=["Hộp kính dựa cả vào mã nguồn để chọn ca thử, ví dụ chọn đủ ca để mọi nhánh `if` đều chạy",
                      "Hộp kính chỉ dùng được cho hàm không có tham số",
                      "Hộp kính chạy kiểm thử mà không cần biết kết quả mong đợi",
                      "Hộp kính chỉ đọc đặc tả, còn hộp đen đọc cả mã nguồn"], answer=0,
             explain=r'''Hộp đen: không biết nội dung hàm, chọn ca thử chỉ từ đặc tả. Hộp kính: biết nội dung hàm, chọn ca thử dựa trên cả đặc tả lẫn mã nguồn, nên phủ được từng nhánh cụ thể.'''),
        dict(id="bk-func-040", topic="func", type="concept", level=3,
             q="Tệp `test_fib.py` có ba hàm kiểm thử chứa toàn lệnh `assert`, và gọi cả ba ở cuối tệp. Chạy tệp mà màn hình **không in gì**. Điều đó nghĩa là gì?",
             options=["Mọi lệnh `assert` đều đúng: assert đúng thì chương trình chạy tiếp và không in gì",
                      "Các hàm kiểm thử chưa hề được gọi",
                      "Python đã tự động tắt mọi lệnh `assert`",
                      "Có lỗi nhưng `assert` đã giấu thông báo lỗi đi"], answer=0,
             check=r'''
def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
def test_first_two():
    assert fib(0) == 0
    assert fib(1) == 1
def test_small_numbers():
    assert fib(2) == 1
    assert fib(3) == 2
def test_large_number():
    assert fib(10) == 55
test_first_two()
test_small_numbers()
test_large_number()
print("Mọi lệnh `assert` đều đúng: assert đúng thì chương trình chạy tiếp và không in gì")
''',
             explain=r'''Assert đúng thì im lặng; chỉ khi sai mới có `AssertionError` kèm traceback. Vì vậy "không in gì" chính là dấu hiệu mọi ca kiểm thử đã qua.'''),
        dict(id="bk-func-041", topic="func", type="concept", level=3,
             q="Hàm có đặc tả `\"\"\"Trả về điểm trung bình của lst. Điều kiện: lst không rỗng.\"\"\"`. Một bạn gọi hàm với `[]` và gặp `ZeroDivisionError`. Theo cách nghĩ về đặc tả, lỗi này thuộc về ai?",
             options=["Người gọi hàm, vì đã vi phạm tiền điều kiện ghi trong đặc tả",
                      "Người viết hàm, vì hàm phải chạy đúng với mọi đầu vào",
                      "Python, vì không tự trả về 0 khi chia cho 0",
                      "Không ai cả, vì đây không phải là lỗi"], answer=0,
             explain=r'''Tiền điều kiện là "hợp đồng" giữa người viết và người dùng hàm: hàm chỉ hứa chạy đúng khi điều kiện được thoả. Người viết có thể thêm `assert len(lst) > 0` để lỗi lộ ra sớm và rõ ràng hơn.'''),
        dict(id="bk-func-042", topic="func", type="concept", level=3,
             q="`main()` gọi `tinh()`, `tinh()` gọi `cong()`. Lúc đang chạy bên trong `cong()`, call stack gồm những khung nào (từ đáy lên đỉnh)?",
             options=["`main` → `tinh` → `cong`", "`cong` → `tinh` → `main`",
                      "`main` → `cong`", "Chỉ có `cong`"], answer=0,
             explain=r'''Khung được đẩy lên theo thứ tự gọi: `main` ở đáy, `cong` ở đỉnh. Các khung bên dưới vẫn còn vì `main` và `tinh` chưa kết thúc, chúng đang chờ `cong` trả kết quả.'''),
        dict(id="bk-func-043", topic="func", type="concept", level=3,
             q="Theo kiểm thử hộp kính, bộ ca thử nào tốt hơn cho hàm dưới đây: (A) `5, 7, 9` hay (B) `-1, 0, 4`?",
             code=r'''
def phan_loai(n):
    if n < 0:
        return "âm"
    elif n == 0:
        return "không"
    else:
        return "dương"
''',
             options=["Bộ B, vì mỗi ca đi vào một nhánh khác nhau",
                      "Bộ A, vì dùng toàn số lớn hơn",
                      "Như nhau, vì bộ nào cũng có ba ca",
                      "Không cần bộ nào, vì hàm quá ngắn"], answer=0,
             check=r'''
def phan_loai(n):
    if n < 0:
        return "âm"
    elif n == 0:
        return "không"
    else:
        return "dương"
if len({phan_loai(n) for n in (-1, 0, 4)}) == 3 and len({phan_loai(n) for n in (5, 7, 9)}) == 1:
    print("Bộ B, vì mỗi ca đi vào một nhánh khác nhau")
''',
             explain=r'''Cả ba ca của bộ A đều rơi vào nhánh `else`, hai nhánh còn lại không bao giờ được chạy thử. Bộ B phủ đủ ba nhánh.'''),
        dict(id="bk-func-044", topic="func", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def c():
    print("c")

def b():
    print("b1")
    c()
    print("b2")

def a():
    b()
    print("a")

a()
c()
''',
             options=["b1\nc\nb2\na\nc", "a\nb1\nc\nb2\nc", "b1\nb2\nc\na\nc", "b1\nc\nb2\na"], answer=0,
             verify="stdout",
             explain=r'''`a()` gọi `b()` trước khi in gì: `b` in `b1`, gọi `c` in `c`, quay lại in `b2`; xong `b` thì `a` mới in `a`. Cuối cùng lời gọi `c()` ở ngoài in thêm một `c`.'''),
        dict(id="bk-func-045", topic="func", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 1

def f():
    x = 2
    return g()

def g():
    return x * 10

print(f())
''',
             options=["10", "20", "2", "Lỗi NameError"], answer=0, verify="stdout",
             explain=r'''`x = 2` trong `f` là biến cục bộ **của `f`**, hàm `g` không thấy nó. `g` không có biến `x` riêng nên đọc biến toàn cục `x = 1`, trả về 10.'''),
        dict(id="bk-func-046", topic="func", type="bug", level=3,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
def tri_tuyet_doi(x):
    if x > 0:
        return x
    elif x < 0:
        return -x

print(tri_tuyet_doi(-4) + tri_tuyet_doi(0))
''',
             options=["Lỗi TypeError", "In ra 4", "In ra 0", "In ra None"], answer=0,
             verify="error:TypeError",
             explain=r'''Với `x = 0`, cả hai điều kiện đều sai và hàm chạy hết thân mà không gặp `return`, nên trả về `None`. Phép `4 + None` gây `TypeError`. Đây là ca biên mà quy tắc 1–2–0 giúp phát hiện.'''),
        dict(id="bk-func-047", topic="func", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def f(a, b):
    a = a + [3]
    b.append(3)

x = [1]
y = [1]
f(x, y)
print(x, y)
''',
             options=["[1] [1, 3]", "[1, 3] [1, 3]", "[1] [1]", "[1, 3] [1]"], answer=0, verify="stdout",
             explain=r'''`a + [3]` tạo một list **mới** rồi gán cho tham số `a`, nên `x` không đổi. Còn `b.append(3)` sửa chính list mà `y` đang trỏ tới.'''),
        dict(id="bk-func-048", topic="func", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
dem = 0

def tang():
    global dem
    dem += 1
    return dem

def hai_lan():
    tang()
    return tang()

print(hai_lan(), hai_lan(), dem)
''',
             options=["2 4 4", "2 2 4", "2 4 2", "1 2 4"], answer=0, verify="stdout",
             explain=r'''Mỗi lần `hai_lan()` gọi `tang()` hai lần và trả về kết quả của lần thứ hai. Lần đầu `dem` lên 1, 2 (trả 2); lần sau lên 3, 4 (trả 4). Cuối cùng `dem` là 4.'''),
        dict(id="bk-func-049", topic="func", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def kiem_tra(n):
    print("kt", n)
    return n > 2

def dau_tien(lst):
    for x in lst:
        if kiem_tra(x):
            return x
    return None

print(dau_tien([1, 3, 5]))
''',
             options=["kt 1\nkt 3\n3", "kt 1\nkt 3\nkt 5\n3", "3", "kt 3\n3"], answer=0, verify="stdout",
             explain=r'''Mỗi lần gọi `kiem_tra` đều in một dòng. Với 1: in `kt 1`, trả `False`. Với 3: in `kt 3`, trả `True` nên `dau_tien` `return 3` ngay, không xét tới 5.'''),
        dict(id="bk-func-050", topic="func", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

print(fib(0), fib(1), fib(6))
''',
             options=["0 1 8", "1 1 13", "0 1 5", "0 0 8"], answer=0, verify="stdout",
             explain=r'''Sau mỗi lượt, `a` tiến một số trong dãy 0, 1, 1, 2, 3, 5, 8, … `fib(0)` không lặp lần nào nên trả 0; sau 6 lượt `a` là 8.'''),
    ],
    exercises=[
        dict(id="bk-func-e01", topic="func", level=1, mode="function",
             title="Chỉ số BMI",
             recap=r'''
Một hàm có đầu ra phải **trả về** kết quả bằng `return`, không phải `print`: nơi gọi sẽ dùng giá trị
đó để tính tiếp. `round(x, n)` làm tròn `x` tới `n` chữ số thập phân.

Viết đặc tả trong docstring: hàm làm gì, tham số là gì, trả về gì.
''',
             example=r'''
Hàm tính diện tích hình tròn, làm tròn 2 chữ số:

```python
import math

def dien_tich_tron(r):
    """Trả về diện tích hình tròn bán kính r, làm tròn 2 chữ số thập phân."""
    return round(math.pi * r ** 2, 2)

print(dien_tich_tron(2))        # 12.57
```

Không có `print` nào bên trong hàm: in ra hay dùng tiếp là việc của nơi gọi.
''',
             statement=r'''
Viết hàm `bmi(can_nang, chieu_cao)` trả về chỉ số BMI = cân nặng (kg) chia cho bình phương chiều cao
(m), **làm tròn 1 chữ số thập phân**.

Ví dụ: `bmi(60, 1.7)` trả về `20.8` vì 60 / 1.7² ≈ 20.76.

Hàm phải **trả về** số, không in ra màn hình.
''',
             starter=r'''
def bmi(can_nang, chieu_cao):
    """Trả về chỉ số BMI, làm tròn 1 chữ số thập phân.

    Tham số:
        can_nang (float): cân nặng (kg), > 0.
        chieu_cao (float): chiều cao (m), > 0.
    Trả về:
        float: can_nang / chieu_cao ** 2, làm tròn 1 chữ số.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def bmi(can_nang, chieu_cao):
    """Trả về chỉ số BMI, làm tròn 1 chữ số thập phân."""
    return round(can_nang / chieu_cao ** 2, 1)
''',
             hints=["Bình phương chiều cao viết là `chieu_cao ** 2`.",
                    "Làm tròn bằng `round(gia_tri, 1)`.",
                    "Dùng `return` để trả kết quả; `print` sẽ làm hàm trả về `None`."],
             tests=[dict(call="bmi(60, 1.7)", expect="20.8"),
                    dict(call="bmi(50, 1.6)", expect="19.5"),
                    dict(call="bmi(90, 1.8)", expect="27.8"),
                    dict(call="bmi(45, 1.5)", expect="20.0"),
                    dict(call="bmi(100, 2)", expect="25.0")]),
        dict(id="bk-func-e02", topic="func", level=2, mode="function",
             title="Số hoàn hảo bằng hàm trợ giúp",
             recap=r'''
Chia bài toán thành các hàm nhỏ (phân rã): một **hàm trợ giúp** làm một việc rõ ràng, hàm chính
**gọi lại** hàm trợ giúp thay vì viết lại cùng một đoạn code.

Mỗi lời gọi hàm tạo một khung mới trên call stack; khi hàm trợ giúp `return`, kết quả được đưa về
đúng chỗ đã gọi trong hàm chính.
''',
             example=r'''
Đếm số phần tử chẵn của list bằng hàm trợ giúp `la_chan`:

```python
def la_chan(n):
    return n % 2 == 0

def dem_chan(lst):
    dem = 0
    for x in lst:
        if la_chan(x):          # gọi lại hàm trợ giúp
            dem += 1
    return dem

print(dem_chan([1, 4, 6, 7]))   # 2
```

Bài dưới đây cũng gồm một hàm trợ giúp và một hàm chính dùng lại nó.
''',
             statement=r'''
**Ước thực sự** của `n` là các ước dương nhỏ hơn `n`. Ví dụ ước thực sự của 12 là 1, 2, 3, 4, 6.

Viết hai hàm:

1. `tong_uoc(n)` trả về tổng các ước thực sự của số nguyên `n ≥ 1` (với `n = 1` thì tổng là 0).
2. `la_hoan_hao(n)` trả về `True` nếu `n` bằng tổng các ước thực sự của nó, ngược lại `False`.
   Hàm này phải **gọi** `tong_uoc`.

Ví dụ: `tong_uoc(12)` trả về `16`; `la_hoan_hao(6)` trả về `True` vì 1 + 2 + 3 = 6.
''',
             starter=r'''
def tong_uoc(n):
    """Trả về tổng các ước dương nhỏ hơn n. Điều kiện: n là số nguyên >= 1."""
    # Viết code của bạn ở đây
    pass


def la_hoan_hao(n):
    """Trả về True nếu n bằng tổng các ước thực sự của nó. Điều kiện: n >= 1."""
    # Gọi lại tong_uoc
    pass
''',
             solution=r'''
def tong_uoc(n):
    """Trả về tổng các ước dương nhỏ hơn n. Điều kiện: n là số nguyên >= 1."""
    tong = 0
    for d in range(1, n):
        if n % d == 0:
            tong += d
    return tong


def la_hoan_hao(n):
    """Trả về True nếu n bằng tổng các ước thực sự của nó. Điều kiện: n >= 1."""
    return tong_uoc(n) == n
''',
             hints=["Duyệt `d` từ 1 đến `n - 1` bằng `range(1, n)`; `d` là ước khi `n % d == 0`.",
                    "`tong_uoc` dùng mẫu tích luỹ với `tong = 0`, nên `tong_uoc(1)` tự ra 0.",
                    "`la_hoan_hao` chỉ cần một dòng: `return tong_uoc(n) == n`."],
             tests=[dict(call="tong_uoc(12)", expect="16"),
                    dict(call="tong_uoc(1)", expect="0"),
                    dict(call="tong_uoc(7)", expect="1"),
                    dict(call="la_hoan_hao(6)", expect="True"),
                    dict(call="la_hoan_hao(28)", expect="True"),
                    dict(call="la_hoan_hao(12)", expect="False"),
                    dict(call="la_hoan_hao(1)", expect="False")]),
        dict(id="bk-func-e03", topic="func", level=3, mode="function",
             title="Điểm tổng kết có kiểm tra tiền điều kiện",
             recap=r'''
**Tiền điều kiện** là điều đầu vào phải thoả để hàm chạy đúng, ghi trong đặc tả. Kiểm tra nó ở
đầu hàm bằng `assert <điều kiện>, "thông báo"`: sai thì ném `AssertionError` ngay, lỗi lộ ra sớm và rõ.

Hàm có thể trả về nhiều giá trị bằng `return a, b` (một tuple). Khi xếp loại theo nhiều ngưỡng,
dùng chuỗi `if`–`elif`–`else` xét từ ngưỡng cao xuống thấp.
''',
             example=r'''
Tính phần trăm có kiểm tra tiền điều kiện:

```python
def phan_tram(dat, tong):
    """Trả về dat / tong tính theo %, làm tròn 1 chữ số. Điều kiện: 0 <= dat <= tong, tong > 0."""
    assert tong > 0, "tong phải dương"
    assert 0 <= dat <= tong, "dat phải nằm trong [0, tong]"
    return round(dat / tong * 100, 1)

print(phan_tram(3, 8))      # 37.5
phan_tram(9, 8)             # AssertionError: dat phải nằm trong [0, tong]
```
''',
             statement=r'''
Viết hàm `tong_ket(cc, gk, ck)` nhận điểm chuyên cần, giữa kỳ, cuối kỳ (thang 10).

- **Tiền điều kiện:** mỗi điểm nằm trong đoạn `[0, 10]`. Kiểm tra bằng `assert`; vi phạm thì
  hàm phải ném `AssertionError`.
- Điểm tổng kết = 0.1 × cc + 0.3 × gk + 0.6 × ck, **làm tròn 1 chữ số thập phân**.
- Xếp loại dựa trên điểm **đã làm tròn**: `"A"` nếu ≥ 8.5, `"B"` nếu ≥ 7.0, `"C"` nếu ≥ 5.5,
  `"D"` nếu ≥ 4.0, còn lại `"F"`.
- Trả về tuple `(diem, xep_loai)`.

Ví dụ: `tong_ket(8, 6, 5)` trả về `(5.6, "C")`; `tong_ket(11, 5, 5)` ném `AssertionError`.
''',
             starter=r'''
def tong_ket(cc, gk, ck):
    """Trả về (điểm tổng kết làm tròn 1 chữ số, xếp loại chữ).

    Tham số:
        cc, gk, ck (int | float): điểm chuyên cần, giữa kỳ, cuối kỳ.
    Tiền điều kiện:
        0 <= cc, gk, ck <= 10 (vi phạm thì ném AssertionError).
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def tong_ket(cc, gk, ck):
    """Trả về (điểm tổng kết làm tròn 1 chữ số, xếp loại chữ)."""
    assert 0 <= cc <= 10, "cc phải trong [0, 10]"
    assert 0 <= gk <= 10, "gk phải trong [0, 10]"
    assert 0 <= ck <= 10, "ck phải trong [0, 10]"
    diem = round(0.1 * cc + 0.3 * gk + 0.6 * ck, 1)
    if diem >= 8.5:
        loai = "A"
    elif diem >= 7.0:
        loai = "B"
    elif diem >= 5.5:
        loai = "C"
    elif diem >= 4.0:
        loai = "D"
    else:
        loai = "F"
    return diem, loai
''',
             hints=["Ba dòng `assert` đầu hàm, mỗi dòng kiểm tra một điểm bằng `0 <= x <= 10`.",
                    "Làm tròn trước rồi mới xếp loại: `diem = round(..., 1)`.",
                    "Xét các ngưỡng từ cao xuống thấp bằng `if`–`elif`–`else`, cuối cùng `return diem, loai`."],
             tests=[dict(call="tong_ket(8, 6, 5)", expect="(5.6, 'C')"),
                    dict(call="tong_ket(10, 10, 10)", expect="(10.0, 'A')"),
                    dict(call="tong_ket(0, 0, 0)", expect="(0.0, 'F')"),
                    dict(call="tong_ket(7, 7, 7)", expect="(7.0, 'B')"),
                    dict(call="tong_ket(9, 8, 9)", expect="(8.7, 'A')"),
                    dict(call="tong_ket(5, 4, 3)", expect="(3.5, 'F')"),
                    dict(call="tong_ket(11, 5, 5)", raises="AssertionError"),
                    dict(call="tong_ket(5, -1, 5)", raises="AssertionError")]),
    ],
)


# ---- Hàm sinh câu hỏi số liệu ngẫu nhiên --------------------------------------

def gen_print_return(rng):
    """print trong hàm so với giá trị trả về; hàm thiếu return trả về None."""
    a, b, n = rng.randint(2, 5), rng.randint(1, 9), rng.randint(2, 9)
    co_return = rng.random() < 0.6
    dong3 = f"    return x + {b}" if co_return else f"    x + {b}"
    code = f"def f(x):\n    print(x * {a})\n{dong3}\n\ny = f({n})\nprint(y)"
    dung = run(code)
    sai = [f"{n + b}\n{n * a}", f"{n * a}", f"{n * a}\nNone", f"{n * a}\n{n + b}", f"{n + b}",
           f"{n * a}\n{n * a}", "None", f"{n * a + b}"]
    opts, ans = options(dung, sai)
    if co_return:
        explain = (f"Gọi `f({n})` thì lệnh `print` trong hàm in `{n * a}` trước, rồi hàm trả về `{n + b}` "
                   f"và gán cho `y`; dòng `print(y)` in `{n + b}`. In ra màn hình và trả về giá trị là hai việc khác nhau.")
    else:
        explain = (f"Hàm in `{n * a}`, nhưng dòng `x + {b}` chỉ tính rồi bỏ đi vì không có `return`. "
                   f"Hàm chạy hết thân mà không gặp `return` thì trả về `None`, nên `print(y)` in `None`.")
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=1, explain=explain)


def gen_global_local(rng):
    """Gán trong hàm tạo biến cục bộ; muốn đổi biến toàn cục phải khai báo global."""
    A, B, C = rng.randint(1, 9), rng.randint(10, 30), rng.randint(1, 5)
    co_global = rng.random() < 0.5
    than = (f"    global x\n" if co_global else "") + f"    x = {B}\n    return x + {C}"
    code = f"x = {A}\n\ndef doi():\n{than}\n\ny = doi()\nprint(x, y)"
    dung = run(code)
    sai = [f"{B} {B + C}", f"{A} {B + C}", f"{A} {A + C}", f"{B} {A + C}", f"{B + C} {B + C}", f"{A} {B}"]
    opts, ans = options(dung, sai)
    if co_global:
        explain = f"`global x` khiến lệnh `x = {B}` trong hàm gán vào biến **toàn cục**, nên sau lời gọi `x` đã thành `{B}`; hàm trả về `{B + C}`."
    else:
        explain = (f"Lệnh `x = {B}` trong hàm tạo một biến **cục bộ** mới, không đụng tới biến toàn cục. "
                   f"Bên ngoài `x` vẫn là `{A}`; hàm trả về `{B} + {C} = {B + C}`.")
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2, explain=explain)


def gen_call_order(rng):
    """Thứ tự in khi hàm gọi hàm (theo call stack)."""
    m, k = rng.randint(2, 9), rng.randint(2, 5)
    if rng.random() < 0.5:
        goi, kq = "g(n) + 1", m * k + 1
    else:
        goi, kq = "g(n + 1) * 2", (m + 1) * k * 2
    code = (f"def g(n):\n    print(n)\n    return n * {k}\n\n"
            f"def f(n):\n    print(n + 1)\n    return {goi}\n\nprint(f({m}))")
    dung = run(code)
    dong = dung.split("\n")
    sai = ["\n".join([dong[1], dong[0], dong[2]]), "\n".join([dong[0], dong[2]]), "\n".join([dong[2], dong[0], dong[1]]),
           "\n".join(dong[:2]), "\n".join([dong[0], dong[1], str(kq - 1)]), "\n".join([dong[0], str(m), str(kq)])]
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2,
                explain=(f"`f({m})` chạy trước: in `{dong[0]}`. Tới `return {goi}`, Python phải gọi `g` để có giá trị, "
                         f"nên `g` in `{dong[1]}`. `g` trả về, `f` tính xong giá trị `{kq}` và trả về; lúc đó `print` "
                         f"bên ngoài mới in `{kq}`. Khung của `f` vẫn nằm trên call stack trong lúc `g` chạy."))


def gen_return_som(rng):
    """return kết thúc hàm ngay: thứ tự các lệnh if quyết định kết quả."""
    d, t = rng.randint(2, 5), rng.randint(6, 15)
    xs = rng.sample(range(1, 31), 3)
    code = (f'def loai(n):\n    if n % {d} == 0:\n        return "A"\n    if n > {t}:\n        return "B"\n    return "C"\n\n'
            f"print(loai({xs[0]}), loai({xs[1]}), loai({xs[2]}))")
    dung = run(code)
    dung_ds = dung.split()
    nguoc = ["B" if n > t else ("A" if n % d == 0 else "C") for n in xs]      # quên rằng return dừng hàm ngay
    sai = [" ".join(nguoc)]
    for i in range(3):
        for chu in "ABC":
            if chu != dung_ds[i]:
                bien = list(dung_ds)
                bien[i] = chu
                sai.append(" ".join(bien))
    opts, ans = options(dung, sai)
    giai = "; ".join(f"`loai({n})` → `{r}`" for n, r in zip(xs, dung_ds))
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=3,
                explain=(f"Các điều kiện được xét theo thứ tự và `return` kết thúc hàm ngay. Số chia hết cho {d} trả về `A` "
                         f"kể cả khi nó lớn hơn {t}. {giai}."))


def gen_keyword_args(rng):
    """Đối số theo vị trí, theo tên và tham số có giá trị mặc định."""
    B, C, x, y = rng.sample(range(1, 10), 4)
    kieu = rng.choice(["ten_c", "vi_tri", "dao_ten"])
    goi = {"ten_c": f"tinh({x}, c={y})", "vi_tri": f"tinh({x}, {y})", "dao_ten": f"tinh(c={y}, a={x})"}[kieu]
    code = f"def tinh(a, b={B}, c={C}):\n    return a * 100 + b * 10 + c\n\nprint({goi})"
    dung = run(code)
    sai = [x * 100 + y * 10 + C, x * 100 + B * 10 + y, x * 100 + B * 10 + C, y * 100 + B * 10 + x,
           y * 100 + x * 10 + C, x * 100 + y * 10 + y, y * 100 + B * 10 + C]
    opts, ans = options(dung, sai)
    giai = {"ten_c": f"`{x}` gán cho `a` theo vị trí, `c={y}` gán theo tên, còn `b` lấy giá trị mặc định `{B}`",
            "vi_tri": f"hai đối số theo vị trí gán lần lượt cho `a` và `b` (`a={x}`, `b={y}`), `c` lấy mặc định `{C}`",
            "dao_ten": f"đối số theo tên gán đúng tham số trùng tên bất kể thứ tự viết: `a={x}`, `c={y}`, `b` lấy mặc định `{B}`"}[kieu]
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2,
                explain=f"Ở lời gọi `{goi}`: {giai}. Kết quả `{dung}`.")


GENERATORS = [gen_print_return, gen_global_local, gen_call_order, gen_return_som, gen_keyword_args]
