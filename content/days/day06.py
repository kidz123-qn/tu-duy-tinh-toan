DAY = dict(
    day=6,
    theory=[
        dict(h="Hàm dựng sẵn và tài liệu hàm", md=r'''
**Hàm** (function) là một việc đã được đặt tên: bạn đưa dữ liệu vào, nó làm việc của mình rồi đưa
lại một kết quả. Slide gọi hàm là **bộ biến đổi giá trị**: nhận đầu vào, trả về đầu ra. Bạn đã dùng
hàm từ ngày đầu: `print()`, `input()`, `int()`, `len()` đều là hàm.

> Hình dung hàm như một cái máy: bỏ nguyên liệu vào, lấy sản phẩm ra. Bạn không cần biết bên trong
> máy chạy thế nào, chỉ cần biết nó nhận gì và cho ra gì.

Viết tên hàm kèm cặp ngoặc tròn là **gọi hàm** (call), tức ra lệnh cho nó chạy. Các giá trị đặt
trong ngoặc là đầu vào. Kết quả hàm đưa lại gọi là **giá trị trả về** (return value); khi tính biểu
thức, Python thay cả lời gọi bằng giá trị đó.

```python
print(max(5, 4))            # 5
print(abs(-7))              # 7
print(round(3.14159, 2))    # 3.14
print(round(2.7))           # 3   (bỏ tham số thứ hai thì trả về số nguyên)
x = max(5, 4) + abs(-7)     # hai lời gọi được thay bằng 5 và 7
print(x)                    # 12
```

Python có sẵn nhiều **hàm dựng sẵn** (built-in functions), dùng ngay không cần định nghĩa hay `import`:

| Nhóm | Hàm |
|---|---|
| Chuyển kiểu | `int()`, `float()`, `bool()`, `str()` |
| Thông tin kiểu | `type()` |
| Vào/ra | `input()`, `print()` |
| Tính toán cơ bản | `max()`, `min()`, `abs()`, `round()`, `len()` |

Muốn biết một hàm làm gì, hãy đọc **tài liệu hàm**. Tài liệu cho biết ba thứ: tên hàm và các tham
số, mô tả hành vi và giá trị trả về, ví dụ sử dụng. Trong chế độ tương tác gõ `help(round)` để xem
tài liệu của `round`; `help(__builtins__)` liệt kê mọi hàm dựng sẵn.
'''),
        dict(h="Định nghĩa hàm và gọi hàm", md=r'''
Khi không có hàm dựng sẵn nào làm đúng việc mình cần, bạn tự tạo hàm bằng từ khoá `def`. Có hai
việc tách biệt, xảy ra ở hai thời điểm khác nhau:

- **Định nghĩa hàm** (function definition): dạy cho Python một việc mới và đặt tên cho nó. Lúc này
  thân hàm **chưa chạy**.
- **Gọi hàm** (function call): ra lệnh làm việc đó với dữ liệu cụ thể.

```python
def inches_to_cm(inches):       # phần đầu (header): def, tên hàm, tham số, dấu :
    return inches * 2.54        # thân hàm: các lệnh thụt lề

cm = inches_to_cm(10)           # lời gọi hàm
print(cm)                       # 25.4
```

Python chạy đoạn trên như sau:

1. Gặp `def`: ghi nhớ rằng có một hàm tên `inches_to_cm`. Chưa tính toán gì.
2. Gặp `inches_to_cm(10)`: tạm dừng dòng này, nhảy vào hàm và gán `inches = 10`.
3. Chạy thân hàm: `10 * 2.54` là `25.4`, lệnh `return` mang giá trị này về nơi gọi.
4. Lời gọi được thay bằng `25.4`, nên dòng đó trở thành `cm = 25.4`.

Thứ nằm trong ngoặc ở định nghĩa và ở lời gọi có tên khác nhau:

| | Định nghĩa hàm | Gọi hàm |
|---|---|---|
| Làm gì | Tạo hàm mới, **chưa thực thi** thân hàm | Thực thi hàm đã định nghĩa |
| Trong ngoặc | **Tham số** (parameter): biến đại diện cho đầu vào | **Đối số** (argument): giá trị cụ thể truyền vào |
| Ví dụ | `inches` | `10` |

Tham số là cái tên chờ sẵn; mỗi lần gọi nó nhận giá trị của đối số. Đối số có thể là một biểu thức:
Python tính biểu thức trước rồi mới truyền kết quả vào, nên `inches_to_cm(2 + 3)` truyền `5`.

Vì sao dùng hàm: tổ chức mã theo tên có ý nghĩa; dễ đọc, dễ gỡ lỗi; loại bỏ lặp lại (cần sửa thì
sửa một chỗ); dùng lại được trong chương trình khác.

Hàm phải được định nghĩa **trước** khi được gọi. Số đối số phải khớp số tham số; gọi thiếu hoặc
thừa gây `TypeError`.

> ⚠️ `inches_to_cm` không có ngoặc chỉ là tên của hàm; `inches_to_cm(10)` mới là gọi hàm. Quên cặp
> ngoặc thì hàm không chạy.
'''),
        dict(h="return: đầu ra của hàm", md=r'''
Hàm tính xong thì cần một cách đưa kết quả ra ngoài cho nơi gọi dùng. Đó là việc của `return`. Câu
lệnh `return <biểu thức>` làm hai việc cùng lúc: **xác định giá trị trả về** và **kết thúc hàm ngay**.

```python
def kiem_tra(n):
    if n < 0:
        return "âm"
    return "không âm"       # chỉ tới đây khi n >= 0
    print("xong")           # không bao giờ chạy: nằm sau return
```

Gọi `kiem_tra(-3)`: điều kiện đúng, gặp `return "âm"` nên hàm dừng luôn, các dòng dưới không chạy.
Gọi `kiem_tra(5)`: bỏ qua khối `if` và tới `return "không âm"`. Vì `return` đã kết thúc hàm nên ở
đây không cần `else`.

Chỗ dễ nhầm nhất của bài này là **`return` khác `print()`**:

| | `return x` | `print(x)` |
|---|---|---|
| Giá trị đi đâu | Về **nơi gọi hàm**, để chương trình dùng tiếp | Ra **màn hình**, cho người đọc |
| Dùng tiếp được không | Được: gán vào biến, tính toán, so sánh | Không: chương trình không lấy lại được |
| Hàm có chạy tiếp không | Không, hàm kết thúc | Có |

```python
def cong_in(a, b):
    print(a + b)        # chỉ in, không trả về

def cong(a, b):
    return a + b

x = cong_in(2, 3)       # in 5, nhưng x là None
y = cong(2, 3)          # không in gì, y là 5
print(x, y)             # None 5
```

Hàm **không có `return`**, hoặc chạy hết thân hàm mà không gặp `return` nào, vẫn trả về một giá trị:
giá trị đặc biệt `None`, nghĩa là "không có gì". Vì vậy `x` ở trên là `None`, và nếu viết tiếp
`x + 1` thì gặp `TypeError`.

> ⚠️ Đề bài ghi "hàm **trả về**…" thì phải dùng `return`. Bộ chấm lấy giá trị trả về để so sánh; hàm
> chỉ `print` sẽ bị chấm sai dù màn hình hiện đúng số.
'''),
        dict(h="Đối số theo vị trí và theo tên", md=r'''
Khi hàm có nhiều tham số, Python phải biết đối số nào dành cho tham số nào. Có hai cách ghép:

- **Đối số vị trí** (positional argument): ghép **theo thứ tự**, đối số thứ nhất vào tham số thứ
  nhất, đối số thứ hai vào tham số thứ hai.
- **Đối số từ khoá** (keyword argument): viết `tên_tham_số=giá_trị` để ghép **theo tên**. Khi đó thứ
  tự không còn quan trọng.

```python
def what_to_wear(raining, freezing):
    if raining:
        if freezing:
            return "Waterproof coat"
        return "Umbrella"
    if freezing:
        return "Warm coat"
    return "Sweater"

print(what_to_wear(True, False))                    # Umbrella
print(what_to_wear(raining=False, freezing=True))   # Warm coat
print(what_to_wear(freezing=True, raining=False))   # Warm coat
```

Ở lời gọi đầu, `True` vào `raining` và `False` vào `freezing` chỉ vì chúng đứng theo thứ tự đó. Hai
lời gọi sau ghi rõ tên nên đổi chỗ vẫn cho cùng kết quả, và người đọc nhìn là biết giá trị nào dành
cho tham số nào.

> ⚠️ Viết nhầm thứ tự đối số vị trí thì Python không báo lỗi: `what_to_wear(False, True)` vẫn chạy
> và trả về `Warm coat`. Chương trình chỉ âm thầm cho kết quả sai.

Một số tham số có **giá trị mặc định** (default value), ghi sẵn trong định nghĩa dưới dạng
`tên=giá_trị`. Gọi hàm mà không truyền đối số cho tham số đó thì nó nhận giá trị mặc định. Ví dụ
tài liệu ghi `round(number, ndigits=None)`: `number` là bắt buộc còn `ndigits` có mặc định, nên
`round(2.7)` hay `round(2.75, 1)` đều hợp lệ.
'''),
        dict(h="Ngăn xếp lời gọi (call stack)", md=r'''
Khi một hàm gọi hàm khác, Python phải nhớ hai thứ: mỗi hàm đang giữ những biến nào, và hàm chạy
xong thì quay lại đâu. Nó ghi các thông tin này vào **ngăn xếp lời gọi** (call stack).

Mỗi lần gọi hàm, Python tạo một **khung** (frame) mới đặt lên trên cùng ngăn xếp. Khung chứa tham
số và biến cục bộ (biến tạo trong hàm) của **riêng lần gọi đó**. Hàm kết thúc thì khung của nó bị
xoá, và chương trình **quay lại đúng chỗ đã gọi** để chạy tiếp.

> Giống một chồng đĩa: đĩa đặt lên sau cùng là đĩa được lấy ra trước. Hàm được gọi sau cùng là hàm
> kết thúc trước.

```python
def func_b():
    print("func b")

def func_a():
    print("func a")
    func_b()
    print("lại về func a")

func_a()
```

```text
func a
func b
lại về func a
```

| Thời điểm | Các khung trên ngăn xếp | Chuyện xảy ra |
|---|---|---|
| Gọi `func_a()` | `func_a` | In `func a` |
| `func_a` gọi `func_b()` | `func_a`, trên nó là `func_b` | `func_a` tạm dừng để chờ; in `func b` |
| `func_b` kết thúc | `func_a` | Khung `func_b` bị xoá; `func_a` chạy tiếp, in `lại về func a` |
| `func_a` kết thúc | Không còn khung nào | Quay về chương trình chính |

Hàm đang chạy luôn là hàm có khung nằm trên cùng; các hàm bên dưới đang chờ. Vì mỗi lần gọi có một
khung riêng nên biến của lần gọi này không lẫn với lần gọi khác, và gọi lại một hàm thì các biến
cục bộ của nó được tạo lại từ đầu.
'''),
        dict(h="Biến cục bộ, biến toàn cục và global", md=r'''
Mỗi biến chỉ dùng được trong một vùng nhất định của chương trình, gọi là **phạm vi** (scope) của
biến. Có hai loại:

- **Biến toàn cục** (global variable): tạo ở ngoài mọi hàm, đọc được ở khắp chương trình.
- **Biến cục bộ** (local variable): tạo trong hàm, kể cả tham số. Nó nằm trong khung của lần gọi,
  nên hàm kết thúc là biến mất và bên ngoài hàm không dùng được.

```python
def tinh_thue(gia):
    thue = gia * 0.1     # gia và thue là biến cục bộ
    return thue

print(tinh_thue(200))    # 20.0
print(thue)              # NameError: ra khỏi hàm thì thue không còn
```

Khi trong hàm dùng một tên trùng với biến toàn cục, có ba quy tắc:

1. Hàm **đọc** được biến toàn cục.
2. **Gán** cho một tên trong hàm sẽ tạo ra **biến cục bộ mới**, không đụng tới biến toàn cục cùng tên.
3. Muốn sửa biến toàn cục trong hàm phải khai báo `global`.

```python
counter = 0

def show():
    print(counter)             # đọc biến toàn cục: được

def bad_increment():
    counter = counter + 1      # UnboundLocalError

def good_increment():
    global counter
    counter = counter + 1      # sửa biến toàn cục
```

Vì sao `bad_increment` lỗi? Python xem cả thân hàm trước khi chạy: thấy có lệnh gán cho `counter`
nên coi `counter` là biến cục bộ **trong toàn bộ hàm** (quy tắc 2). Đến lúc chạy, vế phải
`counter + 1` cần đọc biến cục bộ ấy trong khi nó chưa có giá trị, nên báo `UnboundLocalError`.
Dòng `global counter` báo cho Python rằng trong hàm này `counter` là biến toàn cục, nên
`good_increment` chạy được.

> ⚠️ Gán lại tham số trong hàm (`n = n * 2`) chỉ đổi biến cục bộ; biến của nơi gọi giữ nguyên. Muốn
> nơi gọi nhận được kết quả thì dùng `return`.

Lời khuyên của slide: chỉ dùng biến toàn cục cho hằng số hoặc cấu hình chung; còn lại hãy truyền dữ
liệu qua tham số và `return`.
'''),
    ],
    pitfalls=[
        r'''Nhầm `print` với `return`: hàm chỉ `print` thì trả về `None`, nên `x = f()` cho `x` là `None`. Bài chấm tự động thường cần `return`.''',
        r'''Mọi lệnh đứng sau `return` trong cùng khối đều không chạy, vì `return` kết thúc hàm ngay.''',
        r'''Định nghĩa hàm chưa chạy thân hàm. Viết `def` xong mà không gọi thì không có gì xảy ra.''',
        r'''Gán cho một tên trong hàm là tạo biến **cục bộ**; biến toàn cục cùng tên không đổi. Đọc rồi mới gán (`counter = counter + 1`) gây `UnboundLocalError`.''',
        r'''Gán lại tham số trong hàm (`n = n * 2`) không làm đổi biến của nơi gọi. Muốn nơi gọi nhận kết quả thì phải `return`.''',
        r'''Gọi thiếu hoặc thừa đối số gây `TypeError`. Số đối số phải khớp số tham số (trừ tham số có giá trị mặc định).''',
        r'''`f` là bản thân hàm, `f()` mới là gọi hàm. Quên cặp ngoặc thì hàm không chạy.''',
    ],
    quiz=[
        dict(id="d06-q01", topic="func", type="concept",
             q="Trong đoạn code sau, đâu là **đối số** (argument)?",
             code=r'''
def inches_to_feet(inches):
    return inches / 12

feet = inches_to_feet(66)
''',
             options=["66", "inches", "feet", "inches / 12"], answer=0,
             explain=r'''Đối số là giá trị cụ thể truyền vào khi **gọi** hàm: `66`. `inches` là tham số, tức biến đại diện cho đầu vào trong phần định nghĩa. `feet` là biến nhận kết quả.'''),
        dict(id="d06-q02", topic="func", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
print(max(3, 8, 5), min(4, 2), abs(-7), round(3.14159, 2), round(2.7))
''',
             options=["8 2 7 3.14 3", "8 2 7 3.14 2", "8 2 -7 3.14 3", "8 2 7 3.15 3.0"],
             answer=0, verify="stdout",
             explain=r'''`round(3.14159, 2)` làm tròn tới 2 chữ số thập phân: `3.14`. `round(2.7)` không có tham số thứ hai nên trả về số nguyên gần nhất `3`, không phải cắt bỏ thành 2.'''),
        dict(id="d06-q03", topic="func", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def cong(a, b):
    print(a + b)

kq = cong(2, 3)
print(kq)
''',
             options=["5\nNone", "5\n5", "5", "None"], answer=0, verify="stdout",
             explain=r'''Lời gọi `cong(2, 3)` chạy `print` nên in `5`. Hàm không có `return` nên trả về `None`, được gán cho `kq` và in ra ở dòng cuối.'''),
        dict(id="d06-q04", topic="func", type="concept",
             q="Một hàm không có câu lệnh `return`. Lời gọi hàm đó trả về giá trị nào?",
             options=["None", "0", "False", "Lỗi TypeError"], answer=0,
             check=r'''
def f():
    x = 1

print(f())
''',
             explain=r'''Hàm chạy đến dòng cuối rồi tự trả về giá trị đặc biệt `None`. Không có lỗi nào xảy ra, và `None` khác với `0` hay `False`.'''),
        dict(id="d06-q05", topic="func", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def f(x):
    return x * 2
    print("xong")

print(f(4))
''',
             options=["8", "8\nxong", "xong\n8", "None"], answer=0, verify="stdout",
             explain=r'''`return` kết thúc hàm ngay lập tức nên `print("xong")` đứng sau nó không bao giờ chạy. Chỉ có giá trị trả về `8` được in.'''),
        dict(id="d06-q06", topic="func", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def phan_loai(n):
    if n < 0:
        return "âm"
    if n == 0:
        return "không"
    return "dương"

print(phan_loai(-3), phan_loai(0), phan_loai(8))
''',
             options=["âm không dương", "âm dương dương", "dương dương dương", "âm không None"],
             answer=0, verify="stdout",
             explain=r'''Gặp `return` nào trước thì hàm dừng ở đó. Với `-3` dừng ở `return "âm"`; với `0` dừng ở `return "không"`; với `8` cả hai `if` đều sai nên tới `return "dương"`.'''),
        dict(id="d06-q07", topic="func", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def binh_phuong(x):
    return x * x

def tong_binh_phuong(a, b):
    return binh_phuong(a) + binh_phuong(b)

print(tong_binh_phuong(3, 4))
''',
             options=["25", "49", "7", "None"], answer=0, verify="stdout",
             explain=r'''Hàm này gọi hàm khác làm trợ giúp: `binh_phuong(3)` trả về 9, `binh_phuong(4)` trả về 16, cộng lại là 25. Kết quả 49 là do tính `(3 + 4) ** 2`.'''),
        dict(id="d06-q08", topic="func", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def tru(a, b):
    return a - b

print(tru(10, 3), tru(b=10, a=3), tru(3, b=10))
''',
             options=["7 -7 -7", "7 7 -7", "7 -7 7", "7 7 7"], answer=0, verify="stdout",
             explain=r'''Đối số vị trí được ghép theo thứ tự: `a = 10, b = 3`. Khi gọi theo tên thì thứ tự viết không quan trọng: `tru(b=10, a=3)` có `a = 3, b = 10` nên ra `-7`.'''),
        dict(id="d06-q09", topic="func", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def func_b():
    print("b chạy")

def func_a():
    print("a bắt đầu")
    func_b()
    print("a kết thúc")

func_a()
''',
             options=["a bắt đầu\nb chạy\na kết thúc", "b chạy\na bắt đầu\na kết thúc",
                      "a bắt đầu\na kết thúc\nb chạy", "a bắt đầu\nb chạy"],
             answer=0, verify="stdout",
             explain=r'''Định nghĩa hàm không in gì. Khi `func_a` gọi `func_b`, một khung mới được tạo và chạy xong `func_b`; sau đó chương trình quay lại đúng chỗ đã gọi trong `func_a` để chạy dòng còn lại.'''),
        dict(id="d06-q10", topic="func", type="concept",
             q="Với đoạn code của slide (`func_a` gọi `func_b`), khi chương trình đang thực thi dòng `print(\"func b\")` thì trên call stack có khung (frame) của những hàm nào?",
             code=r'''
def func_b():
    print("func b")

def func_a():
    print("func a")
    func_b()

func_a()
''',
             options=["Cả func_a và func_b", "Chỉ func_b", "Chỉ func_a", "Không có khung của hàm nào"],
             answer=0,
             explain=r'''Mỗi lần gọi hàm tạo một khung mới, và khung chỉ bị xoá khi hàm kết thúc. Lúc `func_b` đang chạy, `func_a` chưa kết thúc (đang chờ) nên khung của nó vẫn còn trên ngăn xếp.'''),
        dict(id="d06-q11", topic="func", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 10

def doi():
    x = 99
    print(x)

doi()
print(x)
''',
             options=["99\n10", "99\n99", "10\n10", "10\n99"], answer=0, verify="stdout",
             explain=r'''Lệnh gán `x = 99` trong hàm tạo ra một biến **cục bộ** mới tên `x`. Biến toàn cục `x` không bị đụng tới nên vẫn là 10.'''),
        dict(id="d06-q12", topic="func", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
counter = 0

def tang():
    counter = counter + 1
    print(counter)

tang()
''',
             options=["Lỗi UnboundLocalError", "In ra: 1", "In ra: 0", "Lỗi TypeError"], answer=0,
             verify="error:UnboundLocalError",
             explain=r'''Vì trong hàm có lệnh gán cho `counter`, Python coi `counter` là biến cục bộ. Vế phải đọc biến cục bộ này khi nó chưa có giá trị nên ném `UnboundLocalError`. Sửa bằng `global counter`.'''),
        dict(id="d06-q13", topic="func", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
counter = 0

def tang():
    global counter
    counter = counter + 1

tang()
tang()
print(counter)
''',
             options=["2", "0", "1", "Lỗi UnboundLocalError"], answer=0, verify="stdout",
             explain=r'''Khai báo `global counter` cho phép hàm sửa chính biến toàn cục. Gọi hai lần thì `counter` tăng từ 0 lên 2.'''),
        dict(id="d06-q14", topic="func", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def gap_doi(n):
    n = n * 2
    return n

a = 5
b = gap_doi(a)
print(a, b)
''',
             options=["5 10", "10 10", "5 5", "10 5"], answer=0, verify="stdout",
             explain=r'''Tham số `n` là biến cục bộ của hàm. Gán lại `n` không ảnh hưởng tới biến `a` ở nơi gọi; kết quả chỉ ra ngoài qua `return` và được gán cho `b`.'''),
        dict(id="d06-q15", topic="func", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
def dien_tich(dai, rong):
    return dai * rong

print(dien_tich(5))
''',
             options=["Lỗi TypeError", "In ra: 25", "In ra: 5", "In ra: None"], answer=0,
             verify="error:TypeError",
             explain=r'''Hàm có hai tham số nhưng lời gọi chỉ truyền một đối số, nên Python ném `TypeError` (thiếu đối số `rong`). Python không tự điền giá trị cho tham số còn thiếu.'''),
        dict(id="d06-q16", topic="func", type="concept",
             q="Phát biểu nào đúng về `return` và `print()`?",
             options=["return đưa giá trị về nơi gọi hàm, còn print() chỉ hiển thị ký tự lên màn hình",
                      "return và print() làm cùng một việc, chỉ khác tên",
                      "print() kết thúc hàm ngay lập tức, còn return thì không",
                      "Hàm đã có print() thì không được phép có return"],
             answer=0,
             explain=r'''`return` là câu lệnh chuyển dữ liệu trong bộ nhớ về nơi gọi và kết thúc hàm. `print()` là một hàm chỉ để hiển thị; nó không kết thúc hàm và không tạo ra giá trị trả về.'''),
    ],
    exercises=[
        dict(id="d06-e01", topic="func", level=1, mode="function",
             title="Đổi độ C sang độ F",
             recap=r'''
Định nghĩa hàm: `def <tên_hàm>(<tham_số>):` rồi tới thân hàm thụt lề. **Tham số** là biến đại diện
cho đầu vào; giá trị truyền vào khi gọi là **đối số**.

`return <biểu_thức>` xác định đầu ra và kết thúc hàm. `print()` chỉ hiển thị ký tự lên màn hình;
hàm chỉ `print` mà không `return` thì trả về `None`.
''',
             example=r'''
Ví dụ của slide, đổi inch sang feet:

```python
def inches_to_feet(inches):
    """Trả về số feet tương ứng với số inch cho trước."""
    return inches / 12

chieu_cao = inches_to_feet(66)     # 66 là đối số
print(chieu_cao)                   # 5.5
```

Nhờ `return`, kết quả gán được cho biến và dùng tiếp trong phép tính khác.
''',
             statement=r'''
Viết hàm `c_sang_f(do_c)` đổi nhiệt độ từ độ C sang độ F theo công thức

`F = C × 9 / 5 + 32`

Ví dụ: `c_sang_f(100)` trả về `212.0`, `c_sang_f(0)` trả về `32.0`.

Hàm phải **trả về** kết quả bằng `return` (không `print`).
''',
             starter=r'''
def c_sang_f(do_c):
    """Trả về nhiệt độ tính theo độ F tương ứng với do_c độ C.

    Tham số:
        do_c (float | int): nhiệt độ theo độ C.
    Trả về:
        float: nhiệt độ theo độ F.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def c_sang_f(do_c):
    """Trả về nhiệt độ tính theo độ F tương ứng với do_c độ C."""
    return do_c * 9 / 5 + 32
''',
             hints=["Thân hàm chỉ cần một dòng tính theo công thức.",
                    "Dùng `return`, không dùng `print`: bộ chấm so sánh **giá trị trả về** của hàm.",
                    "`return do_c * 9 / 5 + 32`"],
             tests=[dict(call="c_sang_f(100)", expect="212.0"),
                    dict(call="c_sang_f(0)", expect="32.0"),
                    dict(call="c_sang_f(-40)", expect="-40.0"),
                    dict(call="c_sang_f(37)", expect="98.6"),
                    dict(call="c_sang_f(36.6)", expect="97.88")]),
        dict(id="d06-e02", topic="func", level=2, mode="function",
             title="Đếm số nguyên tố bằng hàm trợ giúp",
             recap=r'''
Một hàm có thể gọi hàm khác làm **hàm trợ giúp**: viết hàm giải bài nhỏ trước, rồi dùng nó trong
hàm giải bài lớn. Mỗi lời gọi tạo một khung (frame) mới trên call stack; hàm kết thúc thì khung
bị xoá và kết quả quay về nơi gọi.

`return` đặt trong vòng lặp sẽ kết thúc hàm **ngay lập tức**. Kết luận kiểu "không có phần tử nào
vi phạm" chỉ được `return` **sau khi vòng lặp chạy hết**.
''',
             example=r'''
Đếm các số chia hết cho 3 trong một đoạn, dùng hàm trợ giúp:

```python
def chia_het_cho_3(n):
    return n % 3 == 0

def dem_chia_het_3(a, b):
    dem = 0
    for n in range(a, b + 1):       # tính cả b
        if chia_het_cho_3(n):       # gọi hàm trợ giúp
            dem += 1
    return dem

print(dem_chia_het_3(1, 10))        # 3  (gồm 3, 6, 9)
```

Bài dưới đây có cùng cấu trúc, nhưng hàm trợ giúp cần một vòng lặp để kiểm tra từng ước.
''',
             statement=r'''
Viết **hai** hàm:

1. `la_so_nguyen_to(n)` trả về `True` nếu `n` là số nguyên tố, ngược lại `False`. Số nguyên tố là
   số nguyên lớn hơn 1 chỉ chia hết cho 1 và chính nó. Các số nhỏ hơn 2 không phải số nguyên tố.
2. `dem_nguyen_to(a, b)` trả về số lượng số nguyên tố trong đoạn từ `a` đến `b` (tính cả hai đầu,
   với `a` ≤ `b`). Hàm này **phải gọi lại** `la_so_nguyen_to`.

Ví dụ: `la_so_nguyen_to(17)` là `True`; `dem_nguyen_to(1, 10)` trả về `4` (gồm 2, 3, 5, 7).

Đây là cách phân rã của tư duy tính toán: giải bài nhỏ trước, rồi dùng nó để giải bài lớn.
''',
             starter=r'''
def la_so_nguyen_to(n):
    """Trả về True nếu n là số nguyên tố, ngược lại False.

    Tham số:
        n (int): số nguyên bất kỳ.
    """
    # Viết code của bạn ở đây
    pass


def dem_nguyen_to(a, b):
    """Trả về số lượng số nguyên tố trong đoạn [a, b].

    Tham số:
        a, b (int): hai đầu của đoạn, a <= b.
    """
    # Viết code của bạn ở đây (gọi la_so_nguyen_to)
    pass
''',
             solution=r'''
def la_so_nguyen_to(n):
    """Trả về True nếu n là số nguyên tố, ngược lại False."""
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False        # tìm thấy ước -> dừng ngay
    return True                 # sau vòng lặp: không có ước nào


def dem_nguyen_to(a, b):
    """Trả về số lượng số nguyên tố trong đoạn [a, b]."""
    dem = 0
    for n in range(a, b + 1):
        if la_so_nguyen_to(n):
            dem += 1
    return dem
''',
             hints=["Trong `la_so_nguyen_to`: nếu `n < 2` thì `return False` ngay. Sau đó thử chia `n` cho các số từ 2 đến `n - 1`.",
                    "Gặp một ước thì `return False` trong vòng lặp; `return True` phải đặt **sau** vòng lặp (xem lại bẫy `return` của Ngày 4).",
                    "`dem_nguyen_to` là mẫu tích luỹ để đếm: lặp `for n in range(a, b + 1)` và tăng biến đếm khi `la_so_nguyen_to(n)` đúng."],
             tests=[dict(call="la_so_nguyen_to(17)", expect="True"),
                    dict(call="la_so_nguyen_to(2)", expect="True"),
                    dict(call="la_so_nguyen_to(1)", expect="False"),
                    dict(call="la_so_nguyen_to(0)", expect="False"),
                    dict(call="la_so_nguyen_to(9)", expect="False"),
                    dict(call="la_so_nguyen_to(25)", expect="False"),
                    dict(call="dem_nguyen_to(1, 10)", expect="4"),
                    dict(call="dem_nguyen_to(10, 20)", expect="4"),
                    dict(call="dem_nguyen_to(14, 16)", expect="0"),
                    dict(call="dem_nguyen_to(2, 2)", expect="1"),
                    dict(call="dem_nguyen_to(1, 100)", expect="25")]),
        dict(id="d06-e03", topic="func", level=3, mode="stdin",
             title="Bảng điểm tổng kết",
             recap=r'''
Hàm giúp tổ chức mã theo tên có ý nghĩa, dễ đọc, dễ gỡ lỗi và chỉ phải sửa một chỗ. Cách chia
thường dùng: mỗi hàm nhỏ **tính và `return`** một giá trị; phần chương trình chính lo **đọc dữ
liệu, gọi hàm và in**.

Biến tạo trong hàm là biến **cục bộ**, chỉ dùng được trong hàm đó; muốn đưa kết quả ra ngoài thì
`return`. In số thực với 1 chữ số thập phân: `f"{x:.1f}"`.
''',
             example=r'''
Đọc `n` hình chữ nhật và in diện tích từng hình, tổ chức bằng hàm:

```python
def dien_tich(dai, rong):
    """Trả về diện tích hình chữ nhật."""
    return dai * rong


def main():
    n = int(input())                              # ví dụ: 2
    for i in range(n):
        dai, rong = input().split()               # ví dụ: 3 4.5
        print(f"{dien_tich(float(dai), float(rong)):.1f}")


main()
```

Hàm `dien_tich` chỉ tính; việc đọc và in nằm trong `main`. Bài dưới đây cần hai hàm tính thay vì một.
''',
             statement=r'''
Điểm tổng kết của một môn = 40% điểm giữa kỳ + 60% điểm cuối kỳ. Sinh viên **đạt** nếu điểm tổng
kết từ 4.0 trở lên.

**Input:**

- Dòng 1: số nguyên `n` (`n` ≥ 0) là số sinh viên.
- `n` dòng tiếp theo, mỗi dòng gồm `<tên> <điểm giữa kỳ> <điểm cuối kỳ>` cách nhau bởi dấu cách.
  Tên là một từ; hai điểm là số thực từ 0 đến 10.

**Output:**

- `n` dòng, mỗi dòng có dạng `<tên>: <điểm tổng kết> - <Đạt hoặc Trượt>`, điểm in với **1 chữ số
  thập phân**.
- Dòng cuối: `Số sinh viên đạt: <k>`.

Ví dụ, với input

```text
3
An 7 8
Binh 3 4.5
Chi 10 9
```

chương trình in ra

```text
An: 7.6 - Đạt
Binh: 3.9 - Trượt
Chi: 9.4 - Đạt
Số sinh viên đạt: 2
```

Yêu cầu luyện tập: tổ chức chương trình thành các hàm nhỏ như trong code khởi đầu. Mỗi hàm làm một
việc và **trả về** kết quả; chỉ hàm `main` mới đọc và in.
''',
             starter=r'''
def diem_tong_ket(giua_ky, cuoi_ky):
    """Trả về điểm tổng kết = 40% giữa kỳ + 60% cuối kỳ."""
    # Viết code của bạn ở đây
    pass


def xep_ket_qua(diem):
    """Trả về "Đạt" nếu diem >= 4.0, ngược lại trả về "Trượt"."""
    # Viết code của bạn ở đây
    pass


def main():
    n = int(input())
    # Viết code của bạn ở đây: đọc n dòng, gọi hai hàm trên, in kết quả


main()
''',
             solution=r'''
def diem_tong_ket(giua_ky, cuoi_ky):
    """Trả về điểm tổng kết = 40% giữa kỳ + 60% cuối kỳ."""
    return 0.4 * giua_ky + 0.6 * cuoi_ky


def xep_ket_qua(diem):
    """Trả về "Đạt" nếu diem >= 4.0, ngược lại trả về "Trượt"."""
    if diem >= 4.0:
        return "Đạt"
    return "Trượt"


def main():
    n = int(input())
    so_dat = 0
    for i in range(n):
        ten, giua_ky, cuoi_ky = input().split()
        diem = diem_tong_ket(float(giua_ky), float(cuoi_ky))
        ket_qua = xep_ket_qua(diem)
        if ket_qua == "Đạt":
            so_dat += 1
        print(f"{ten}: {diem:.1f} - {ket_qua}")
    print("Số sinh viên đạt:", so_dat)


main()
''',
             hints=["Hai hàm nhỏ chỉ tính và `return`: một hàm trả về số, một hàm trả về chuỗi `\"Đạt\"` hoặc `\"Trượt\"`.",
                    "Trong `main`: lặp `n` lần, mỗi lần `ten, gk, ck = input().split()` rồi ép `float` trước khi truyền vào `diem_tong_ket`.",
                    "Dùng một biến đếm số sinh viên đạt (mẫu tích luỹ) và in điểm bằng `f\"{diem:.1f}\"`."],
             tests=[dict(stdin="3\nAn 7 8\nBinh 3 4.5\nChi 10 9\n",
                         stdout="An: 7.6 - Đạt\nBinh: 3.9 - Trượt\nChi: 9.4 - Đạt\nSố sinh viên đạt: 2\n"),
                    dict(stdin="1\nDung 4 4\n", stdout="Dung: 4.0 - Đạt\nSố sinh viên đạt: 1\n"),
                    dict(stdin="2\nEm 0 0\nGiang 2 5\n",
                         stdout="Em: 0.0 - Trượt\nGiang: 3.8 - Trượt\nSố sinh viên đạt: 0\n"),
                    dict(stdin="0\n", stdout="Số sinh viên đạt: 0\n"),
                    dict(stdin="4\nA 10 10\nB 5 3\nC 6.5 7.5\nD 1 7\n",
                         stdout="A: 10.0 - Đạt\nB: 3.8 - Trượt\nC: 7.1 - Đạt\nD: 4.6 - Đạt\nSố sinh viên đạt: 3\n")]),
    ],
)
