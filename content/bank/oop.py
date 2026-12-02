from genlib import run, options

BANK = dict(
    topic="oop",
    recap=r'''
**Lớp và đối tượng.** Kiểu của một đối tượng chính là một **lớp** (class); đối tượng là một
**instance** của lớp đó. Tên lớp dùng như một **hàm khởi tạo**: `p = Point3(2, 3, 5)` tạo một đối
tượng mới. Tên lớp thường viết hoa chữ cái đầu.

**Hàm khởi tạo `__init__`** (tên "dunder": hai dấu gạch dưới ở hai đầu) gán thuộc tính ban đầu cho
mọi đối tượng một cách nhất quán, thay vì gán tay `p.x = 2` sau khi tạo (dễ quên, dễ gõ sai tên,
dễ lưu sai kiểu). Với lời gọi `TenLop(args)`, Python: (1) tạo đối tượng mới, (2) gán định danh,
(3) gọi `__init__` với đối tượng mới là tham số đầu, `args` cho các tham số sau (`__init__` phải
trả về `None`), (4) trả về định danh của đối tượng mới.

**Phương thức** là hàm định nghĩa trong lớp, về khái niệm là "thông điệp" gửi tới đối tượng.
Tham số đầu theo quy ước tên `self`, luôn trỏ tới đối tượng nhận lời gọi; `obj.m(x)` tương đương
`TenLop.m(obj, x)`. Quên khai báo `self` gây `TypeError ... takes 0 positional arguments but 1 was given`.

**Biểu diễn chuỗi.** Mặc định đối tượng in ra dạng `<__main__.Point3 object at 0x...>`.
`__repr__` cho lập trình viên (dùng khi gõ ở chế độ tương tác, khi in một list chứa đối tượng);
`__str__` cho người dùng (dùng bởi `print(obj)` và `str(obj)`).

**Kế thừa.** `class InterestAccount(Account):` tạo lớp con thừa hưởng mọi phương thức của lớp cha,
có thể thêm hành vi mới hoặc **ghi đè** (định nghĩa lại) hành vi cũ. Tìm phương thức theo quy tắc
**từ dưới lên**: lớp của đối tượng → lớp cha → … → `object`; không thấy thì `AttributeError`.
`super().__init__(...)` khởi tạo phần trạng thái của lớp cha; `super().m()` gọi bản của lớp cha
để khỏi chép lại code. Lớp con không viết `__init__` thì dùng `__init__` của lớp cha. Mọi lớp đều
kế thừa (trực tiếp hoặc gián tiếp) từ `object`.

| | Ý nghĩa |
|---|---|
| `isinstance(obj, C)` | `True` nếu `obj` là instance của `C` **hoặc lớp con** của `C` |
| `type(obj)` | Lớp trực tiếp của `obj`, không "leo" lên lớp cha |
| `a is b` | Cùng **một** đối tượng trong bộ nhớ? (slide gọi là *equality*) |
| `a == b` | **Tương đương** về nội dung? Python dịch thành `a.__eq__(b)` (*equivalence*) |

`__eq__` mặc định của `object` chính là `is`, nên `Point3(0, 0, 0) == Point3(0, 0, 0)` là `False`
cho tới khi lớp tự định nghĩa `__eq__`. Các toán tử khác cũng ứng với dunder: `+` → `__add__`,
`<` → `__lt__`, `!=` → `__ne__`…
''',
    examples=[
        dict(title="Truy vết trạng thái của hai đối tượng", md=r'''
**Đề:** đoạn code sau in ra gì?

```python
class Quy:
    def __init__(self, ten):
        self.ten = ten
        self.tien = 0

    def gop(self, so):
        self.tien = self.tien + so

a = Quy("lớp")
b = Quy("đoàn")
a.gop(20)
b.gop(5)
a.gop(10)
print(a.tien, b.tien)
```

**Cách làm:** mỗi đối tượng có **bộ thuộc tính riêng**; `self` trong mỗi lời gọi trỏ tới đúng đối
tượng đứng trước dấu chấm. Lập bảng theo từng dòng:

| Dòng | `a.tien` | `b.tien` |
|---|---|---|
| tạo `a`, `b` | 0 | 0 |
| `a.gop(20)` | 20 | 0 |
| `b.gop(5)` | 20 | 5 |
| `a.gop(10)` | 30 | 5 |

**Đáp án:** `30 5`. Sai lầm hay gặp là cộng dồn chung cho cả hai đối tượng (ra `35 35`).
'''),
        dict(title="Quy tắc tìm phương thức từ dưới lên", md=r'''
**Đề:** đoạn code sau in ra gì?

```python
class A:
    def ten(self):
        return "A"
    def chao(self):
        return "Tôi là " + self.ten()

class B(A):
    def ten(self):
        return "B"

class C(B):
    pass

print(C().chao())
```

**Cách làm:** với mỗi lời gọi, tìm phương thức bắt đầu từ **lớp của đối tượng**, rồi đi lên.

1. `C().chao()`: `C` không có `chao` → lên `B`: không có → lên `A`: có. Chạy `A.chao` với `self`
   là đối tượng `C`.
2. Trong `A.chao` gặp `self.ten()`. `self` vẫn là đối tượng `C`, nên lại tìm **từ `C`**: `C` không
   có `ten` → lên `B`: có, trả về `"B"`.

**Đáp án:** `Tôi là B`. Đáp án `Tôi là A` là do nghĩ rằng đang ở trong lớp `A` thì `self.ten()`
gọi bản của `A`; thực ra việc tìm luôn bắt đầu từ lớp thật của đối tượng.
'''),
        dict(title="`==`, `is` và `__eq__`", md=r'''
**Đề:** đoạn code sau in ra gì?

```python
class The:
    def __init__(self, ma):
        self.ma = ma

class TheMoi:
    def __init__(self, ma):
        self.ma = ma
    def __eq__(self, other):
        return self.ma == other.ma

print(The(7) == The(7), TheMoi(7) == TheMoi(7), TheMoi(7) is TheMoi(7))
```

**Cách làm:**

1. `The` không định nghĩa `__eq__` nên dùng bản của `object`, tức là so bằng `is`. Hai lời gọi
   `The(7)` tạo **hai** đối tượng khác nhau → `False`.
2. `TheMoi` có `__eq__` so sánh `ma` → `7 == 7` → `True`.
3. `is` không bao giờ dùng `__eq__`: hai đối tượng vừa tạo là hai đối tượng khác nhau → `False`.

**Đáp án:** `False True False`.
'''),
    ],
    questions=[
        dict(id="bk-oop-001", topic="oop", type="concept", level=1,
             q="Theo slide, quan hệ giữa **lớp** và **đối tượng** là gì?",
             options=["Lớp là kiểu của đối tượng; mỗi đối tượng là một instance của lớp đó",
                      "Đối tượng là kiểu của lớp; mỗi lớp là một instance của đối tượng",
                      "Lớp và đối tượng là hai tên gọi khác nhau của cùng một thứ",
                      "Lớp chỉ chứa dữ liệu, còn đối tượng chỉ chứa phương thức"], answer=0,
             explain=r'''Slide: "Kiểu của một đối tượng chính là một lớp. Một đối tượng là một instance của lớp đó." Một lớp có thể tạo ra nhiều đối tượng khác nhau.'''),
        dict(id="bk-oop-002", topic="oop", type="concept", level=1,
             q="`HopBut` là một lớp. Biểu thức `HopBut()` cho ra gì?",
             options=["Một đối tượng mới (instance) của lớp `HopBut`",
                      "Chính lớp `HopBut`",
                      "Giá trị `None`, vì lớp không trả về gì",
                      "Danh sách mọi đối tượng đã tạo từ lớp `HopBut`"], answer=0,
             check=r'''
class HopBut:
    pass
x = HopBut()
if isinstance(x, HopBut) and x is not HopBut:
    print("Một đối tượng mới (instance) của lớp `HopBut`")
''',
             explain=r'''Tên lớp được dùng như một **hàm khởi tạo** (constructor function): mỗi lần gọi `HopBut()` là một đối tượng mới được tạo ra và trả về.'''),
        dict(id="bk-oop-003", topic="oop", type="concept", level=1,
             q="Về mặt cú pháp, **phương thức** (method) là gì?",
             options=["Một hàm được định nghĩa bên trong lớp",
                      "Một biến được gán bên trong `__init__`",
                      "Một hàm dựng sẵn như `print` hay `len`",
                      "Một lớp được định nghĩa bên trong lớp khác"], answer=0,
             explain=r'''Slide: phương thức về cú pháp là hàm định nghĩa bên trong lớp; về khái niệm là "thông điệp" gửi tới đối tượng. Biến gán trong `__init__` là thuộc tính, không phải phương thức.'''),
        dict(id="bk-oop-004", topic="oop", type="concept", level=1,
             q="Về mặt **khái niệm**, slide mô tả lời gọi phương thức `ctr.incr()` như thế nào?",
             options=["Một thông điệp gửi tới đối tượng, để nó thực hiện hành vi hoặc trả lại một giá trị",
                      "Một lệnh tạo ra đối tượng mới từ lớp",
                      "Một cách khai báo kiểu dữ liệu cho biến `ctr`",
                      "Một lệnh xoá đối tượng khỏi bộ nhớ"], answer=0,
             explain=r'''Gửi thông điệp `incr` tới `ctr`: đối tượng có thể cập nhật trạng thái (như `incr`) hoặc trả lại một giá trị (như `currCount`).'''),
        dict(id="bk-oop-005", topic="oop", type="concept", level=1,
             q="Theo quy ước trong slide, tên lớp nên được viết thế nào?",
             options=["Viết hoa chữ cái đầu, ví dụ `HocSinh`",
                      "Viết thường toàn bộ, ví dụ `hocsinh`",
                      "Viết hoa toàn bộ, ví dụ `HOCSINH`",
                      "Bắt đầu bằng hai dấu gạch dưới, ví dụ `__HocSinh`"], answer=0,
             explain=r'''Bảng tổng kết cú pháp lớp của slide ghi: "Tên lớp thường viết hoa chữ đầu", như `Point3`, `Counter`, `Account`.'''),
        dict(id="bk-oop-006", topic="oop", type="concept", level=1,
             q="Một phương thức có tên **dunder** là phương thức như thế nào?",
             options=["Tên có hai dấu gạch dưới ở cả hai đầu, như `__init__`, `__str__`",
                      "Tên viết hoa toàn bộ, như `INIT`",
                      "Tên bắt đầu bằng một dấu gạch dưới, như `_balance`",
                      "Phương thức không có tham số nào"], answer=0,
             explain=r'''"Dunder" là viết tắt của *double underscore*. Các phương thức dunder dùng cho những nhiệm vụ đặc biệt gắn với cơ chế riêng của Python (khởi tạo, in, so sánh…).'''),
        dict(id="bk-oop-007", topic="oop", type="concept", level=1,
             q="Vì sao slide khuyên khởi tạo thuộc tính trong `__init__` thay vì gán tay sau khi tạo đối tượng (`p = Point3()` rồi `p.x = 2`…)?",
             options=["Để mọi đối tượng đều có đủ thuộc tính, đúng tên, đúng kiểu ngay khi vừa tạo",
                      "Vì Python cấm gán thuộc tính cho đối tượng sau khi tạo",
                      "Vì gán trong `__init__` làm thuộc tính không bao giờ đổi được nữa",
                      "Vì đối tượng không có `__init__` sẽ không gọi được phương thức nào"], answer=0,
             explain=r'''Gán tay vẫn chạy được nhưng dễ quên thuộc tính, dễ gõ sai tên (`p2.eks`), dễ lưu sai kiểu (`'five'`). `__init__` bảo đảm mọi đối tượng được khởi tạo **nhất quán**.'''),
        dict(id="bk-oop-008", topic="oop", type="concept", level=1,
             q="Đối tượng `sv` có thuộc tính `ten`. Cách nào đọc đúng giá trị thuộc tính đó?",
             options=["`sv.ten`", "`sv[ten]`", "`sv['ten']`", "`ten(sv)`"], answer=0,
             check=r'''
class SV:
    def __init__(self):
        self.ten = "An"
sv = SV()
if sv.ten == "An":
    print("`sv.ten`")
''',
             explain=r'''Thuộc tính và phương thức của đối tượng đều truy cập bằng **dấu chấm**. `sv['ten']` là cách tra dict, đối tượng thường không hỗ trợ.'''),
        dict(id="bk-oop-009", topic="oop", type="concept", level=1,
             q="Với định nghĩa `class XeDap(Xe):`, phát biểu nào đúng?",
             options=["`Xe` là lớp cha (superclass), `XeDap` là lớp con (subclass) thừa hưởng phương thức của `Xe`",
                      "`XeDap` là lớp cha, `Xe` là lớp con",
                      "`XeDap` là một đối tượng được tạo từ lớp `Xe`",
                      "`Xe` là tham số mà `XeDap` nhận khi khởi tạo"], answer=0,
             explain=r'''Tên trong ngoặc là lớp cha. Lớp con được định nghĩa dựa trên lớp cha và thừa hưởng toàn bộ phương thức của nó.'''),
        dict(id="bk-oop-010", topic="oop", type="concept", level=1,
             q="Theo slide, một lớp con có thể làm gì với hành vi của lớp cha?",
             options=["Thêm hành vi mới, hoặc tùy biến (ghi đè) hành vi đã có",
                      "Chỉ dùng lại đúng nguyên hành vi của lớp cha, không được thay đổi",
                      "Xoá bớt các phương thức không cần của lớp cha",
                      "Chỉ thừa hưởng thuộc tính, không thừa hưởng phương thức"], answer=0,
             explain=r'''Slide: lớp con **chuyên biệt hóa** lớp cha bằng cách thêm hành vi mới (như `addInterest`) hoặc tùy biến hành vi cũ (ghi đè `printStatement`).'''),
        dict(id="bk-oop-011", topic="oop", type="concept", level=1,
             q="Kế thừa giữa nhiều lớp tạo thành **phân cấp lớp**. Gốc của mọi phân cấp lớp trong Python là lớp nào?",
             options=["`object`", "`type`", "`class`", "`self`"], answer=0,
             check=r'''
class A:
    pass
class B(A):
    pass
if issubclass(B, object) and A.__bases__ == (object,):
    print("`object`")
''',
             explain=r'''Mọi lớp đều kế thừa trực tiếp hoặc gián tiếp từ `object`. Vì thế các phương thức mặc định như `__str__`, `__eq__` luôn tồn tại.'''),
        dict(id="bk-oop-012", topic="oop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
class Sach:
    def __init__(self, ten, gia):
        self.ten = ten
        self.gia = gia

s = Sach("Toán", 45)
print(s.ten, s.gia * 2)
''',
             options=["Toán 90", "Toán 4545", "ten 90", "Lỗi AttributeError"], answer=0, verify="stdout",
             explain=r'''`__init__` gán `self.ten = "Toán"` và `self.gia = 45` (số nguyên), nên `s.gia * 2` là `90`. Chỉ ra `4545` nếu `gia` là chuỗi `"45"`.'''),
        dict(id="bk-oop-013", topic="oop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
class HopBut:
    def __init__(self):
        self.so_but = 0

    def them(self, n):
        self.so_but = self.so_but + n

a = HopBut()
b = HopBut()
a.them(3)
b.them(4)
a.them(2)
print(a.so_but, b.so_but)
''',
             options=["5 4", "9 9", "5 9", "2 4"], answer=0, verify="stdout",
             explain=r'''Mỗi đối tượng có thuộc tính `so_but` riêng. `a` nhận 3 rồi 2 → `5`; `b` nhận 4 → `4`. Ra `9 9` là do nghĩ hai đối tượng dùng chung một bộ đếm.'''),
        dict(id="bk-oop-014", topic="oop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
class Den:
    def __init__(self):
        self.bat = False

    def bam(self):
        self.bat = not self.bat

d = Den()
d.bam()
d.bam()
d.bam()
print(d.bat)
''',
             options=["True", "False", "3", "None"], answer=0, verify="stdout",
             explain=r'''Mỗi lần `bam()` đảo trạng thái: `False` → `True` → `False` → `True`. Bấm 3 lần (số lẻ) nên đèn đang bật.'''),
        dict(id="bk-oop-015", topic="oop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
class Hop:
    def __init__(self, n):
        self.n = n

h = Hop(3)
h.n = h.n * 4
k = Hop(3)
print(h.n, k.n)
''',
             options=["12 3", "12 12", "3 3", "12 4"], answer=0, verify="stdout",
             explain=r'''Gán `h.n = 12` chỉ đổi thuộc tính của đối tượng `h`. `k` là một đối tượng khác, được khởi tạo với `n = 3`.'''),
        dict(id="bk-oop-016", topic="oop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
class Xe:
    def __init__(self, ten):
        self.ten = ten

    def mo_ta(self):
        return "Xe " + self.ten

class XeDap(Xe):
    pass

x = XeDap("Thống Nhất")
print(x.mo_ta())
''',
             options=["Xe Thống Nhất", "XeDap Thống Nhất", "Lỗi AttributeError", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''`XeDap` không định nghĩa gì thêm nên dùng `__init__` và `mo_ta` của lớp cha `Xe`. Chuỗi `"Xe "` là chữ cố định trong `mo_ta`, không phải tên lớp.'''),
        dict(id="bk-oop-017", topic="oop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
class O:
    pass

a = O()
b = a
c = O()
print(a is b, a is c)
''',
             options=["True False", "True True", "False False", "False True"], answer=0, verify="stdout",
             explain=r'''`b = a` làm `b` trỏ tới **cùng** đối tượng với `a`. `c = O()` tạo một đối tượng khác, nên `a is c` là `False`.'''),
        dict(id="bk-oop-018", topic="oop", type="concept", level=2,
             q="Theo giao thức tạo đối tượng trong slide, hàm `__init__` phải trả về gì?",
             options=["`None` (không `return` giá trị nào)",
                      "Đối tượng vừa tạo, tức `self`",
                      "Tên của lớp dưới dạng chuỗi",
                      "`True` nếu khởi tạo thành công"], answer=0,
             explain=r'''Bước 3 của giao thức: gọi `__init__`, hàm khởi tạo phải trả về `None`. Chính Python (bước 4) mới trả về định danh của đối tượng mới cho nơi gọi.'''),
        dict(id="bk-oop-019", topic="oop", type="concept", level=2,
             q="`p` là đối tượng của lớp `Diem`, lớp này có phương thức `dich(self, dx, dy)`. Lời gọi `p.dich(1, 2)` tương đương với lời gọi nào?",
             options=["`Diem.dich(p, 1, 2)`", "`Diem.dich(1, 2)`", "`p.dich(p, 1, 2)`", "`dich(p)(1, 2)`"], answer=0,
             check=r'''
class Diem:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def dich(self, dx, dy):
        self.x += dx
        self.y += dy
p = Diem(0, 0)
Diem.dich(p, 1, 2)
if (p.x, p.y) == (1, 2):
    print("`Diem.dich(p, 1, 2)`")
''',
             explain=r'''Slide: `<obj>.<method>(<args>)` thực chất là `<method>(<obj>, <args>)`, đối tượng đứng trước dấu chấm được truyền vào tham số đầu `self`. Viết `p.dich(p, 1, 2)` là truyền thừa một đối số.'''),
        dict(id="bk-oop-020", topic="oop", type="concept", level=2,
             q='Lớp `Post` có `def __init__(self, text):`. Khi gọi `Post("good vibes")`, chuỗi `"good vibes"` được truyền cho tham số nào?',
             options=["Tham số `text`; tham số `self` nhận đối tượng mới do Python tự truyền",
                      "Tham số `self`, vì đó là tham số đầu tiên",
                      "Không tham số nào, vì `__init__` không nhận đối số",
                      "Cả `self` và `text` đều nhận chuỗi `\"good vibes\"`"], answer=0,
             explain=r'''Giao thức tạo đối tượng: đối tượng mới là tham số đầu (`self`), các đối số còn lại trong lời gọi được truyền cho các tham số sau.'''),
        dict(id="bk-oop-021", topic="oop", type="concept", level=2,
             q="Trong một phương thức, `self.count = 0` khác gì với `count = 0`?",
             options=["`self.count` là thuộc tính gắn với đối tượng, còn tồn tại sau khi phương thức kết thúc; `count` chỉ là biến cục bộ của lần gọi đó",
                      "Không khác gì nhau, `self.` chỉ là cách viết cho dễ đọc",
                      "`count` là thuộc tính dùng chung cho mọi đối tượng, còn `self.count` là biến cục bộ",
                      "`self.count` chỉ dùng được bên trong `__init__`"], answer=0,
             check=r'''
class A:
    def f(self):
        self.count = 0
        count2 = 0
a = A()
a.f()
if hasattr(a, "count") and not hasattr(a, "count2"):
    print("`self.count` là thuộc tính gắn với đối tượng, còn tồn tại sau khi phương thức kết thúc; `count` chỉ là biến cục bộ của lần gọi đó")
''',
             explain=r'''Gán `count = 0` tạo biến cục bộ, mất khi phương thức kết thúc (như biến cục bộ của hàm thường). Chỉ gán qua `self.` mới lưu vào đối tượng.'''),
        dict(id="bk-oop-022", topic="oop", type="concept", level=2,
             q="Gọi `ctr.incr()` thì gặp lỗi `TypeError: Counter.incr() takes 0 positional arguments but 1 was given`. Nguyên nhân thường gặp nhất là gì?",
             options=["Định nghĩa `def incr():` thiếu tham số `self`",
                      "Gọi `incr` mà quên dấu ngoặc `()`",
                      "Lớp `Counter` chưa có hàm `__init__`",
                      "Thuộc tính `count` chưa được khởi tạo"], answer=0,
             explain=r'''Python **tự động** truyền đối tượng `ctr` vào tham số đầu. Nếu định nghĩa không có tham số nào thì "1 was given" nhưng hàm nhận 0, đúng như ví dụ quên `self` trong slide.'''),
        dict(id="bk-oop-023", topic="oop", type="concept", level=2,
             q="`ctr` là đối tượng của lớp `Counter` có `def incr(self):`. Lời gọi nào **chạy được**?",
             options=["`ctr.incr()`", "`Counter.incr()`", "`ctr.incr(ctr)`", "`incr(ctr)`"], answer=0,
             check=r'''
class Counter:
    def __init__(self):
        self.count = 0
    def incr(self):
        self.count += 1
ctr = Counter()
chay = []
for ten, goi in [("`ctr.incr()`", lambda: ctr.incr()), ("`Counter.incr()`", lambda: Counter.incr()),
                 ("`ctr.incr(ctr)`", lambda: ctr.incr(ctr)), ("`incr(ctr)`", lambda: incr(ctr))]:
    try:
        goi()
        chay.append(ten)
    except (TypeError, NameError):
        pass
print(*chay)
''',
             explain=r'''`Counter.incr()` thiếu đối tượng cho `self` (TypeError); `ctr.incr(ctr)` truyền thừa (TypeError); `incr` không phải hàm toàn cục (NameError). Chỉ `ctr.incr()` đúng.'''),
        dict(id="bk-oop-024", topic="oop", type="concept", level=2,
             q="Phát biểu nào **sai** về các phương thức dunder?",
             options=["Mọi phương thức tự định nghĩa trong lớp đều phải đặt tên dunder",
                      "`__init__` là một phương thức dunder",
                      "Các phương thức dunder gắn với cơ chế riêng của Python, như khởi tạo, in, so sánh",
                      "`append` và `insert` của list là phương thức nhưng không phải dunder"], answer=0,
             explain=r'''Slide: "Phần lớn phương thức ta tự định nghĩa sẽ không phải là dunder", ví dụ `incr`, `reset`, `deposit`.'''),
        dict(id="bk-oop-025", topic="oop", type="concept", level=2,
             q="**Ghi đè** (overriding) phương thức là gì?",
             options=["Lớp con định nghĩa lại một phương thức đã có ở lớp cha; gọi trên đối tượng lớp con sẽ dùng bản của lớp con",
                      "Lớp cha định nghĩa lại phương thức của lớp con",
                      "Gán một giá trị mới cho thuộc tính của đối tượng",
                      "Định nghĩa hai phương thức cùng tên trong cùng một lớp để dùng cả hai"], answer=0,
             explain=r'''Theo quy tắc tìm từ dưới lên, Python gặp bản của lớp con trước nên bản đó được dùng. Hai định nghĩa cùng tên trong **một** lớp thì định nghĩa sau đè mất định nghĩa trước.'''),
        dict(id="bk-oop-026", topic="oop", type="concept", level=2,
             q="Trong lớp con `CreditAccount`, phương thức ghi đè viết `super().printStatement()` rồi in thêm hạn mức. Mục đích của dòng `super().printStatement()` là gì?",
             options=["Gọi lại bản `printStatement` của lớp cha để không phải chép lại code, rồi chỉ thêm phần riêng",
                      "Tạo một đối tượng mới của lớp cha",
                      "Xoá phương thức `printStatement` của lớp cha",
                      "Bắt buộc phải có, nếu không phương thức ghi đè sẽ không chạy"], answer=0,
             explain=r'''Slide so sánh hai cách ghi đè: chép lại 4 dòng in của lớp cha, hoặc gọi `super().printStatement()`. Cách sau tránh lặp code; nó không bắt buộc.'''),
        dict(id="bk-oop-027", topic="oop", type="concept", level=2,
             q="Lớp con **không** định nghĩa `__init__`. Khi tạo đối tượng của lớp con, chuyện gì xảy ra?",
             options=["`__init__` của lớp cha được dùng, theo quy tắc tìm phương thức từ dưới lên",
                      "Đối tượng được tạo nhưng không có thuộc tính nào",
                      "Python báo lỗi vì lớp nào cũng phải có `__init__` riêng",
                      "Python tự sinh `__init__` nhận mọi đối số và bỏ qua chúng"], answer=0,
             explain=r'''Ví dụ `DepositAccount(Account)` của slide: không có `__init__` riêng nên `DepositAccount('Anne', '2546154123')` chạy `__init__` của `Account`.'''),
        dict(id="bk-oop-028", topic="oop", type="concept", level=2,
             q="Cho `class B(A)` và `class C(B)`. Đối tượng `x` thuộc lớp `C`; chỉ lớp `A` định nghĩa phương thức `f`. Khi gọi `x.f()`, Python tìm `f` theo thứ tự nào?",
             options=["`C` → `B` → `A`, tìm thấy ở `A`",
                      "`A` → `B` → `C`, tìm thấy ở `A` ngay bước đầu",
                      "Chỉ tìm trong `C`, không thấy thì báo lỗi",
                      "`C` → `A`, bỏ qua `B` vì `B` không định nghĩa `f`"], answer=0,
             explain=r'''Quy tắc bottom-up: bắt đầu ở lớp của đối tượng, nếu không có thì lần lượt đi lên từng lớp cha. Nếu tới `object` vẫn không thấy thì `AttributeError`.'''),
        dict(id="bk-oop-029", topic="oop", type="concept", level=2,
             q="`x` là đối tượng của lớp con `InterestAccount` (lớp cha là `Account`). Phát biểu nào đúng?",
             options=["`isinstance(x, Account)` là `True`, còn `type(x) == Account` là `False`",
                      "Cả hai biểu thức `isinstance(x, Account)` và `type(x) == Account` đều là `True`",
                      "Cả hai đều là `False` vì `x` thuộc lớp con",
                      "`isinstance(x, Account)` là `False`, còn `type(x) == Account` là `True`"], answer=0,
             check=r'''
class Account:
    pass
class InterestAccount(Account):
    pass
x = InterestAccount()
if isinstance(x, Account) and type(x) != Account:
    print("`isinstance(x, Account)` là `True`, còn `type(x) == Account` là `False`")
''',
             explain=r'''`isinstance` chấp nhận cả lớp con; `type(x)` chỉ trả về lớp trực tiếp `InterestAccount`, không "leo" lên lớp cha.'''),
        dict(id="bk-oop-030", topic="oop", type="concept", level=2,
             q="Theo bảng trong slide, biểu thức `a + b` giữa hai đối tượng được Python dịch sang phương thức dunder nào?",
             options=["`__add__`", "`__plus__`", "`__sum__`", "`__eq__`"], answer=0,
             explain=r'''Giống `==` ứng với `__eq__`, mỗi toán tử ứng với một dunder: `+` → `__add__`, `-` → `__sub__`, `<` → `__lt__`… Slide nói chỉ cần nhớ chắc `__eq__`.'''),
        dict(id="bk-oop-031", topic="oop", type="concept", level=2,
             q="Bạn muốn biết hai biến `x` và `y` có trỏ tới **cùng một** đối tượng hay không (sửa qua `x` thì `y` thấy thay đổi). Nên dùng biểu thức nào?",
             options=["`x is y`", "`x == y`", "`type(x) == type(y)`", "`isinstance(x, y)`"], answer=0,
             explain=r'''`is` kiểm tra hai biến có trỏ cùng một đối tượng trong bộ nhớ. `==` chỉ hỏi hai đối tượng có **tương đương** về nội dung, có thể đúng với hai đối tượng khác nhau.'''),
        dict(id="bk-oop-032", topic="oop", type="concept", level=2,
             q="Lớp `Diem` chưa định nghĩa `__eq__`. Vì sao `Diem(1, 2) == Diem(1, 2)` cho `False`?",
             options=["Vì `__eq__` mặc định của `object` so sánh bằng `is`, mà hai lời gọi tạo ra hai đối tượng khác nhau",
                      "Vì Python không cho phép dùng `==` với đối tượng tự định nghĩa",
                      "Vì `==` so sánh địa chỉ của hai lớp chứ không phải của hai đối tượng",
                      "Vì hai đối tượng chưa được in ra nên chưa có giá trị để so sánh"], answer=0,
             explain=r'''Slide: với lớp tự định nghĩa, mặc định `==` giống hệt `is`. Muốn "cùng tọa độ thì bằng nhau" phải tự định nghĩa `__eq__`.'''),
        dict(id="bk-oop-033", topic="oop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
class NguoiDung:
    def __init__(self, ten):
        self.ten = ten
        self.quyen = "xem"

class QuanTri(NguoiDung):
    def __init__(self, ten):
        super().__init__(ten)
        self.quyen = "sửa"

a = QuanTri("Lan")
print(a.ten, a.quyen)
''',
             options=["Lan sửa", "Lan xem", "None sửa", "Lỗi AttributeError"], answer=0, verify="stdout",
             explain=r'''`super().__init__(ten)` chạy `__init__` của lớp cha: gán `ten = "Lan"`, `quyen = "xem"`. Sau đó lớp con gán lại `quyen = "sửa"`, nên giá trị cuối cùng là `"sửa"`.'''),
        dict(id="bk-oop-034", topic="oop", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
class NguoiDung:
    def __init__(self, ten):
        self.ten = ten

class QuanTri(NguoiDung):
    def __init__(self, ten):
        self.cap = 1

a = QuanTri("Lan")
print(a.ten)
''',
             options=["Lỗi AttributeError", "In ra: Lan", "In ra: None", "Lỗi TypeError"], answer=0,
             verify="error:AttributeError",
             explain=r'''`QuanTri` có `__init__` riêng nên `__init__` của lớp cha **không** tự chạy. Thiếu `super().__init__(ten)` thì đối tượng không có thuộc tính `ten`.'''),
        dict(id="bk-oop-035", topic="oop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
class Mau:
    def __init__(self, ten):
        self.ten = ten

    def __str__(self):
        return "màu " + self.ten

    def __repr__(self):
        return "Mau(" + self.ten + ")"

ds = [Mau("đỏ"), Mau("xanh")]
print(ds[0])
print(ds)
''',
             options=["màu đỏ\n[Mau(đỏ), Mau(xanh)]", "màu đỏ\n[màu đỏ, màu xanh]",
                      "Mau(đỏ)\n[Mau(đỏ), Mau(xanh)]", "màu đỏ\n['màu đỏ', 'màu xanh']"], answer=0, verify="stdout",
             explain=r'''`print(obj)` dùng `__str__` (cho người dùng). Khi in cả list, Python hiển thị từng phần tử bằng `__repr__` (dạng cho lập trình viên).'''),
        dict(id="bk-oop-036", topic="oop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
class Lop:
    def __init__(self, ten):
        self.ten = ten
        self.ds = []

    def them(self, hs):
        self.ds.append(hs)
        return len(self.ds)

a = Lop("K69A")
b = Lop("K69B")
a.them("An")
b.them("Bình")
print(a.them("Chi"), len(b.ds))
''',
             options=["2 1", "3 1", "2 2", "None 1"], answer=0, verify="stdout",
             explain=r'''Mỗi đối tượng tạo list `ds` riêng trong `__init__`. `a.ds` có "An", "Chi" nên `them` trả về `2`; `b.ds` chỉ có "Bình".'''),
        dict(id="bk-oop-037", topic="oop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
class TaiKhoan:
    def __init__(self, so_du):
        self.so_du = so_du

    def rut(self, tien):
        if tien > self.so_du:
            return False
        self.so_du -= tien
        return True

tk = TaiKhoan(100)
print(tk.rut(30), tk.rut(80), tk.so_du)
''',
             options=["True False 70", "True True -10", "True False 100", "True True 70"], answer=0, verify="stdout",
             explain=r'''Rút 30: còn 70, trả `True`. Rút 80 > 70: `return False` ngay, số dư giữ nguyên 70. Các đối số của `print` được tính từ trái sang phải.'''),
        dict(id="bk-oop-038", topic="oop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
class SinhVien:
    def __init__(self, ten, diem):
        self.ten = ten
        self.diem = diem

    def __str__(self):
        return f"{self.ten} ({self.diem})"

sv = SinhVien("Hà", 8.5)
print("SV: " + str(sv))
print(f"{sv}!")
''',
             options=["SV: Hà (8.5)\nHà (8.5)!", "SV: Hà (8.5)\n{sv}!", "Lỗi TypeError", "SV: sv\nHà (8.5)!"], answer=0, verify="stdout",
             explain=r'''`str(sv)` và việc chèn `{sv}` vào f-string đều gọi `__str__`. Không có `str(...)` thì `"SV: " + sv` mới gây `TypeError`.'''),
        dict(id="bk-oop-039", topic="oop", type="concept", level=3,
             q="Trong `__eq__` của `Point3` ở slide, điều kiện đầu tiên là `type(other) == Point3`. Điều kiện này giúp gì?",
             options=["So `Point3` với một giá trị khác loại (ví dụ số `0`) thì trả về `False` thay vì lỗi `AttributeError` khi đọc `other.x`",
                      "Làm cho `Point3(1, 2, 3) == Point3(1, 2, 3)` trả về `True` dù tọa độ khác nhau",
                      "Bắt buộc phải có, nếu thiếu thì Python không gọi `__eq__`",
                      "Giúp `is` cũng so sánh theo tọa độ"], answer=0,
             check=r'''
class P:
    def __init__(self, x):
        self.x = x
    def __eq__(self, other):
        return self.x == other.x
class Q(P):
    def __eq__(self, other):
        return type(other) == Q and self.x == other.x
try:
    P(1) == 0
    loi = False
except AttributeError:
    loi = True
if loi and (Q(1) == 0) is False:
    print("So `Point3` với một giá trị khác loại (ví dụ số `0`) thì trả về `False` thay vì lỗi `AttributeError` khi đọc `other.x`")
''',
             explain=r'''Nhờ `and` dừng sớm: nếu `other` không phải `Point3` thì cả biểu thức là `False` và `other.x` không bao giờ được đọc. Thiếu điều kiện này, `p == 0` gây `AttributeError`.'''),
        dict(id="bk-oop-040", topic="oop", type="concept", level=3,
             q="Theo slide, khi tính `x == y` mà lớp của `y` là **lớp con** của lớp của `x`, Python có thể làm gì?",
             options=["Ưu tiên dùng `y.__eq__(x)` trước",
                      "Luôn báo lỗi vì hai đối tượng khác lớp",
                      "Luôn trả về `False` vì hai đối tượng khác lớp",
                      "Bỏ qua mọi `__eq__` và so sánh bằng `is`"], answer=0,
             explain=r'''Slide: `<expr1> == <expr2>` được dịch thành `<expr1>.__eq__(<expr2>)`; nhưng nếu lớp của `<expr2>` là lớp con của lớp `<expr1>`, Python có thể ưu tiên `<expr2>.__eq__`, để lớp con chuyên biệt hơn quyết định.'''),
        dict(id="bk-oop-041", topic="oop", type="concept", level=3,
             q="Phát biểu nào **sai** về kế thừa?",
             options=["Lớp con định nghĩa `__init__` riêng thì `__init__` của lớp cha vẫn tự động chạy trước",
                      "Lớp con gọi được phương thức của lớp cha mà không cần định nghĩa lại",
                      "Lớp cha và lớp con cùng có phương thức `f` thì gọi `f` trên đối tượng lớp con sẽ dùng bản của lớp con",
                      "`isinstance(doi_tuong_lop_con, LopCha)` trả về `True`"], answer=0,
             explain=r'''Có `__init__` riêng thì chỉ bản của lớp con chạy (quy tắc bottom-up dừng ở lớp con). Muốn khởi tạo phần của lớp cha phải gọi tường minh `super().__init__(...)`.'''),
        dict(id="bk-oop-042", topic="oop", type="concept", level=3,
             q="Phát biểu nào **sai** về `self`?",
             options=["Khi gọi phương thức phải tự truyền đối tượng vào, ví dụ `obj.m(obj)`",
                      "Có thể đặt tên khác như `obj`, chương trình vẫn chạy; `self` chỉ là quy ước",
                      "Trong phương thức, `self.x = 1` tạo hoặc cập nhật thuộc tính `x` của chính đối tượng nhận lời gọi",
                      "Python tự truyền đối tượng đứng trước dấu chấm vào tham số đầu tiên"], answer=0,
             explain=r'''Python tự truyền đối tượng; viết `obj.m(obj)` là truyền thừa một đối số. Slide có ví dụ `def __init__(obj, x_val, ...)` chạy bình thường: tên `self` chỉ là chuẩn cộng đồng.'''),
        dict(id="bk-oop-043", topic="oop", type="concept", level=3,
             q="Lớp con `B` định nghĩa `__str__`, lớp cha `A` thì không. `a` là đối tượng của `A`. `print(a)` hiển thị gì?",
             options=["Dạng mặc định `<__main__.A object at 0x...>`, vì việc tìm `__str__` bắt đầu từ `A` rồi đi lên, không đi xuống lớp con",
                      "Kết quả của `__str__` trong `B`, vì `B` kế thừa từ `A`",
                      "Lỗi `AttributeError` vì `A` không có `__str__`",
                      "Chuỗi rỗng vì `A` không có `__str__`"], answer=0,
             explain=r'''Kế thừa chỉ đi một chiều: lớp con dùng được của lớp cha, không có chiều ngược lại. `A` không có `__str__` thì đi lên `object`, nơi có bản mặc định.'''),
        dict(id="bk-oop-044", topic="oop", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
class A:
    def ten(self):
        return "A"
    def chao(self):
        return "chào " + self.ten()

class B(A):
    def ten(self):
        return "B"

class C(B):
    def chao(self):
        return super().chao() + "!"

print(C().chao(), B().chao())
''',
             options=["chào B! chào B", "chào A! chào B", "chào C! chào B", "chào A! chào A"], answer=0, verify="stdout",
             explain=r'''`C().chao()` gọi `super().chao()`, tức `A.chao` với `self` vẫn là đối tượng `C`. Trong đó `self.ten()` tìm từ `C`: không có → `B.ten` → `"B"`. Kết quả `"chào B!"`. `B().chao()` cũng dùng `B.ten`.'''),
        dict(id="bk-oop-045", topic="oop", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
class Tien:
    def __init__(self, so):
        self.so = so

    def __eq__(self, other):
        return isinstance(other, Tien) and self.so == other.so

a = Tien(5)
b = Tien(5)
print(a == b, a is b, a == 5, a in [Tien(1), Tien(5)])
''',
             options=["True False False True", "True True False True", "True False True True", "True False False False"],
             answer=0, verify="stdout",
             explain=r'''`==` dùng `__eq__` (cùng `so` → `True`); `is` luôn so đối tượng (hai đối tượng khác nhau → `False`); `5` không phải `Tien` → `False`. Toán tử `in` của list cũng so bằng `==`, nên tìm thấy `Tien(5)`.'''),
        dict(id="bk-oop-046", topic="oop", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
class Diem:
    def __init__(self, x):
        self.x = x

    def __eq__(self, other):
        return self.x == other.x

p = Diem(1)
q = Diem(1)
r = p
r.x = 2
print(p == q, p != q, p.x)
''',
             options=["False True 2", "True False 1", "True False 2", "False True 1"], answer=0, verify="stdout",
             explain=r'''`r = p` không tạo đối tượng mới: sửa `r.x` chính là sửa `p.x` thành `2`, nên `p == q` là `False`. Khi lớp chỉ định nghĩa `__eq__`, `!=` trả về kết quả ngược lại của `__eq__`.'''),
        dict(id="bk-oop-047", topic="oop", type="bug", level=3,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
class DongVat:
    def an(self):
        return "ăn"

class Cho(DongVat):
    def sua(self):
        return "gâu"

class Meo(DongVat):
    def keu(self):
        return "meo"

m = Meo()
print(m.an(), m.sua())
''',
             options=["Lỗi AttributeError", "In ra: ăn gâu", "In ra: ăn", "Lỗi TypeError"], answer=0,
             verify="error:AttributeError",
             explain=r'''`sua` chỉ có ở `Cho`, là lớp "anh em" chứ không phải lớp cha của `Meo`. Tìm từ `Meo` → `DongVat` → `object` đều không thấy nên `AttributeError`. Lỗi xảy ra khi đang tính đối số, nên `print` không in gì, kể cả `"ăn"`.'''),
        dict(id="bk-oop-048", topic="oop", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
class A:
    pass

class B(A):
    pass

class C(B):
    pass

x = B()
print(isinstance(x, C), isinstance(x, A), type(x) == B, type(x) == A)
''',
             options=["False True True False", "True True True False", "False True True True", "False False True False"],
             answer=0, verify="stdout",
             explain=r'''`x` là instance của `B`, và vì thế cũng của lớp cha `A` (và `object`), nhưng **không** phải của lớp con `C`. `type(x)` chỉ đúng bằng lớp trực tiếp `B`.'''),
        dict(id="bk-oop-049", topic="oop", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
class TaiKhoan:
    def __init__(self):
        self.so_du = 0

    def nap(self, tien):
        self.so_du += tien

class TaiKhoanThuong(TaiKhoan):
    def nap(self, tien):
        super().nap(tien)
        if tien >= 100:
            super().nap(10)

t = TaiKhoanThuong()
t.nap(50)
t.nap(100)
print(t.so_du)
''',
             options=["160", "150", "170", "60"], answer=0, verify="stdout",
             explain=r'''Lần nạp 50: chỉ cộng 50. Lần nạp 100: cộng 100, rồi vì `tien >= 100` nên cộng thêm thưởng 10. Tổng `50 + 100 + 10 = 160`.'''),
        dict(id="bk-oop-050", topic="oop", type="bug", level=3,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
class Diem:
    def __init__(self, x):
        self.x = x

    def __str__(self):
        return self.x

print(Diem(5))
''',
             options=["Lỗi TypeError", "In ra: 5", "In ra: Diem(5)", "In ra: None"], answer=0,
             verify="error:TypeError",
             explain=r'''`__str__` phải trả về một **chuỗi**. Ở đây nó trả về số nguyên `5` nên `print` báo `TypeError: __str__ returned non-string`. Sửa: `return str(self.x)`.'''),
        dict(id="bk-oop-051", topic="oop", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
class Vi:
    def __init__(self, tien):
        self.tien = tien

    def chuyen(self, khac, so):
        if self.tien >= so:
            self.tien -= so
            khac.tien += so

a = Vi(50)
b = Vi(20)
a.chuyen(b, 30)
b.chuyen(a, 60)
a.chuyen(b, 30)
print(a.tien, b.tien)
''',
             options=["20 50", "50 20", "-10 80", "20 80"], answer=0, verify="stdout",
             explain=r'''Sau lần 1: `a` 20, `b` 50. Lần 2: `b` có 50 < 60 nên không chuyển. Lần 3: `a` có 20 < 30 nên không chuyển. Một phương thức có thể sửa cả đối tượng khác được truyền vào (`khac`).'''),
        # --- hết danh sách câu hỏi ---
    ],
    exercises=[
        dict(id="bk-oop-e01", topic="oop", level=1, mode="function",
             title="Cuốn sách đang đọc",
             recap=r'''
`__init__(self, ...)` gán **mọi** thuộc tính ban đầu qua `self.ten_thuoc_tinh = ...`, kể cả thuộc
tính không lấy từ tham số (ví dụ một bộ đếm bắt đầu từ 0).

Phương thức đọc và cập nhật trạng thái qua `self`. Mỗi đối tượng có bộ thuộc tính riêng: sửa đối
tượng này không ảnh hưởng đối tượng khác. `min(a, b)` trả về số nhỏ hơn, tiện để "không vượt quá".
''',
             example=r'''
Bộ đếm bước chân với mục tiêu mỗi ngày:

```python
class BoDemBuoc:
    def __init__(self, muc_tieu):
        self.muc_tieu = muc_tieu
        self.da_di = 0                 # thuộc tính không lấy từ tham số

    def di(self, n):
        self.da_di = self.da_di + n    # cập nhật trạng thái qua self

    def con_thieu(self):
        return self.muc_tieu - self.da_di

b = BoDemBuoc(8000)
b.di(3000)
b.di(2500)
print(b.da_di, b.con_thieu())          # 5500 2500
```

Bài dưới đây có thêm một yêu cầu: giá trị không được vượt quá một giới hạn.
''',
             statement=r'''
Viết lớp `CuonSach` mô tả một cuốn sách đang đọc dở:

- `CuonSach(ten, so_trang)` tạo cuốn sách có thuộc tính `ten`, `so_trang` và `trang_hien_tai`
  (số trang đã đọc, ban đầu là `0`).
- Phương thức `doc(n)` đọc thêm `n` trang. Số trang đã đọc **không vượt quá** `so_trang`.
- Phương thức `con_lai()` trả về số trang chưa đọc.

Ví dụ:

```python
s = CuonSach("Think Python", 120)
s.doc(30)
s.doc(25)
print(s.trang_hien_tai, s.con_lai())   # 55 65
s.doc(100)
print(s.trang_hien_tai, s.con_lai())   # 120 0
```
''',
             starter=r'''
class CuonSach:
    def __init__(self, ten, so_trang):
        """Cuốn sách tên ten, có so_trang trang, chưa đọc trang nào."""
        # Viết code của bạn ở đây
        pass

    def doc(self, n):
        """Đọc thêm n trang (n >= 0); không vượt quá tổng số trang."""
        pass

    def con_lai(self):
        """Trả về số trang chưa đọc."""
        pass
''',
             solution=r'''
class CuonSach:
    def __init__(self, ten, so_trang):
        """Cuốn sách tên ten, có so_trang trang, chưa đọc trang nào."""
        self.ten = ten
        self.so_trang = so_trang
        self.trang_hien_tai = 0

    def doc(self, n):
        """Đọc thêm n trang (n >= 0); không vượt quá tổng số trang."""
        self.trang_hien_tai = min(self.so_trang, self.trang_hien_tai + n)

    def con_lai(self):
        """Trả về số trang chưa đọc."""
        return self.so_trang - self.trang_hien_tai
''',
             hints=["Trong `__init__` cần ba lệnh gán: `self.ten`, `self.so_trang` và `self.trang_hien_tai = 0`.",
                    "Trong `doc`, cộng thêm `n` rồi giới hạn lại: `min(self.so_trang, self.trang_hien_tai + n)`.",
                    "`con_lai` phải `return`, không `print`."],
             tests=[dict(setup="s = CuonSach('Python', 120)", call="(s.ten, s.so_trang, s.trang_hien_tai)", expect="('Python', 120, 0)"),
                    dict(setup="s = CuonSach('Python', 120)\ns.doc(30)\ns.doc(25)", call="s.trang_hien_tai", expect="55"),
                    dict(setup="s = CuonSach('Python', 120)\ns.doc(50)", call="s.con_lai()", expect="70"),
                    dict(setup="s = CuonSach('Mỏng', 40)\ns.doc(30)\ns.doc(30)", call="s.trang_hien_tai", expect="40"),
                    dict(setup="s = CuonSach('Mỏng', 40)\ns.doc(100)", call="s.con_lai()", expect="0"),
                    dict(setup="s = CuonSach('Mới', 10)", call="s.con_lai()", expect="10"),
                    dict(setup="a = CuonSach('A', 10)\nb = CuonSach('B', 10)\na.doc(4)", call="(a.con_lai(), b.con_lai())", expect="(6, 10)",
                         label="Hai cuốn sách độc lập:\na = CuonSach('A', 10); b = CuonSach('B', 10); a.doc(4)\n(a.con_lai(), b.con_lai())")]),
        dict(id="bk-oop-e02", topic="oop", level=2, mode="function",
             title="Thời gian trong ngày",
             recap=r'''
`__str__` quyết định `print(obj)` và `str(obj)` hiển thị gì; nó **phải trả về một chuỗi**.
`f"{x:02d}"` in số nguyên `x` đủ hai chữ số, thêm `0` ở đầu nếu cần (`7` → `"07"`).

`__eq__(self, other)` định nghĩa khi nào hai đối tượng **tương đương** (`==`). Nên kiểm tra
`isinstance(other, TenLop)` trước khi đọc thuộc tính của `other`, để so với giá trị khác loại thì
trả về `False` thay vì lỗi.
''',
             example=r'''
Lớp ngày tháng hiển thị dạng `dd/mm`:

```python
class NgayThang:
    def __init__(self, ngay, thang):
        self.ngay = ngay
        self.thang = thang

    def __str__(self):
        return f"{self.ngay:02d}/{self.thang:02d}"

    def __eq__(self, other):
        return isinstance(other, NgayThang) and self.ngay == other.ngay and self.thang == other.thang

print(NgayThang(2, 9))                          # 02/09
print(NgayThang(2, 9) == NgayThang(2, 9))       # True
print(NgayThang(2, 9) == "02/09")               # False
```

Bài dưới đây thêm một việc: **chuẩn hoá** dữ liệu (phút ≥ 60 thì đổi sang giờ) trước khi lưu.
''',
             statement=r'''
Viết lớp `ThoiGian` biểu diễn một thời điểm trong ngày (từ `00:00` đến `23:59`):

- `ThoiGian(gio, phut)` lưu hai thuộc tính `gio` và `phut` đã **chuẩn hoá**: số phút dư được đổi
  sang giờ, và giờ vượt quá 23 thì quay vòng sang ngày mới. Ví dụ `ThoiGian(9, 75)` lưu `10` giờ
  `15` phút; `ThoiGian(25, 0)` lưu `1` giờ `0` phút.
- `them_phut(n)` cộng thêm `n` phút (`n >= 0`), vẫn giữ dạng chuẩn hoá.
- `str(t)` cho chuỗi dạng `HH:MM`, mỗi phần đủ hai chữ số.
- `t1 == t2` là `True` khi cùng giờ và cùng phút; so với giá trị không phải `ThoiGian` thì là `False`.

Ví dụ:

```python
t = ThoiGian(23, 50)
t.them_phut(20)
print(t)                                    # 00:10
print(ThoiGian(10, 30) == ThoiGian(9, 90))  # True
```
''',
             starter=r'''
class ThoiGian:
    def __init__(self, gio, phut):
        """Thời điểm gio:phut, lưu ở dạng chuẩn hoá (0 <= gio < 24, 0 <= phut < 60)."""
        # Viết code của bạn ở đây
        pass

    def them_phut(self, n):
        """Cộng thêm n phút (n >= 0)."""
        pass

    def __str__(self):
        """Trả về chuỗi dạng HH:MM."""
        pass

    def __eq__(self, other):
        """True nếu other là ThoiGian có cùng giờ và phút."""
        pass
''',
             solution=r'''
class ThoiGian:
    def __init__(self, gio, phut):
        """Thời điểm gio:phut, lưu ở dạng chuẩn hoá (0 <= gio < 24, 0 <= phut < 60)."""
        tong = (gio * 60 + phut) % (24 * 60)     # tổng số phút tính từ 00:00
        self.gio = tong // 60
        self.phut = tong % 60

    def them_phut(self, n):
        """Cộng thêm n phút (n >= 0)."""
        tong = (self.gio * 60 + self.phut + n) % (24 * 60)
        self.gio = tong // 60
        self.phut = tong % 60

    def __str__(self):
        """Trả về chuỗi dạng HH:MM."""
        return f"{self.gio:02d}:{self.phut:02d}"

    def __eq__(self, other):
        """True nếu other là ThoiGian có cùng giờ và phút."""
        return isinstance(other, ThoiGian) and self.gio == other.gio and self.phut == other.phut
''',
             hints=["Đổi mọi thứ ra **tổng số phút** tính từ 00:00, lấy `% (24 * 60)` để quay vòng, rồi tách lại bằng `// 60` và `% 60`.",
                    "`them_phut` dùng đúng cách đó với tổng `self.gio * 60 + self.phut + n`.",
                    "`__str__`: `return f\"{self.gio:02d}:{self.phut:02d}\"`. `__eq__`: kiểm tra `isinstance(other, ThoiGian)` trước."],
             tests=[dict(call="str(ThoiGian(7, 5))", expect="'07:05'"),
                    dict(call="str(ThoiGian(9, 75))", expect="'10:15'"),
                    dict(setup="t = ThoiGian(25, 0)", call="(t.gio, t.phut)", expect="(1, 0)"),
                    dict(setup="t = ThoiGian(23, 50)\nt.them_phut(20)", call="str(t)", expect="'00:10'"),
                    dict(setup="t = ThoiGian(8, 0)\nt.them_phut(150)", call="(t.gio, t.phut)", expect="(10, 30)"),
                    dict(call="ThoiGian(10, 30) == ThoiGian(9, 90)", expect="True"),
                    dict(call="ThoiGian(10, 30) == ThoiGian(10, 31)", expect="False"),
                    dict(call="ThoiGian(10, 30) == '10:30'", expect="False")]),
        dict(id="bk-oop-e03", topic="oop", level=3, mode="function",
             title="Tài liệu và sách",
             recap=r'''
`class Con(Cha):` thừa hưởng mọi phương thức của `Cha`. Lớp con có `__init__` riêng thì phải gọi
`super().__init__(...)` để khởi tạo phần thuộc tính của lớp cha.

**Ghi đè**: định nghĩa lại phương thức ở lớp con. Trong phương thức của lớp cha, lời gọi
`self.m()` vẫn tìm `m` **bắt đầu từ lớp thật của đối tượng**, nên bản ghi đè của lớp con được dùng.
`super().m()` gọi bản của lớp cha, để ghi đè mà không chép lại code.

`type(other) == type(self)` đúng khi hai đối tượng thuộc **cùng một lớp**.
''',
             example=r'''
Lớp con thêm thuộc tính và ghi đè một phương thức mà lớp cha gọi qua `self`:

```python
class DongVat:
    def __init__(self, ten):
        self.ten = ten

    def tieng_keu(self):
        return "..."

    def gioi_thieu(self):
        return self.ten + " kêu " + self.tieng_keu()   # tìm từ lớp thật của self

class Meo(DongVat):
    def __init__(self, ten, mau):
        super().__init__(ten)          # gán self.ten của lớp cha
        self.mau = mau

    def tieng_keu(self):
        return "meo"

print(DongVat("Con vật").gioi_thieu())   # Con vật kêu ...
print(Meo("Mướp", "vàng").gioi_thieu())  # Mướp kêu meo
```

Bài dưới đây dùng thêm `super().mo_ta()` trong phương thức ghi đè và tự định nghĩa `__eq__`.
''',
             statement=r'''
Viết hai lớp:

**`TaiLieu`**
- `TaiLieu(ten)` có thuộc tính `ten`.
- `loai()` trả về `"Tài liệu"`.
- `mo_ta()` trả về `loai() + ": " + ten`, ví dụ `"Tài liệu: Đề cương"`. Hãy gọi `self.loai()` chứ
  đừng viết cố định chữ `"Tài liệu"`.
- Hai tài liệu bằng nhau (`==`) khi **cùng lớp** và cùng `ten`.

**`Sach`** kế thừa `TaiLieu`
- `Sach(ten, so_trang)` có thêm thuộc tính `so_trang`; dùng `super().__init__` cho phần `ten`.
- `loai()` trả về `"Sách"`.
- `mo_ta()` trả về mô tả của lớp cha kèm số trang, ví dụ `"Sách: Think Python (300 trang)"`.
  Hãy dùng `super().mo_ta()`.

Ví dụ:

```python
print(TaiLieu("Đề cương").mo_ta())          # Tài liệu: Đề cương
print(Sach("Think Python", 300).mo_ta())    # Sách: Think Python (300 trang)
print(Sach("A", 10) == Sach("A", 99))       # True
print(TaiLieu("A") == Sach("A", 10))        # False
```
''',
             starter=r'''
class TaiLieu:
    def __init__(self, ten):
        # Viết code của bạn ở đây
        pass

    def loai(self):
        pass

    def mo_ta(self):
        pass

    def __eq__(self, other):
        pass


class Sach(TaiLieu):
    def __init__(self, ten, so_trang):
        pass

    def loai(self):
        pass

    def mo_ta(self):
        pass
''',
             solution=r'''
class TaiLieu:
    def __init__(self, ten):
        self.ten = ten

    def loai(self):
        return "Tài liệu"

    def mo_ta(self):
        return self.loai() + ": " + self.ten       # self.loai() dùng bản ghi đè nếu có

    def __eq__(self, other):
        return type(other) == type(self) and self.ten == other.ten


class Sach(TaiLieu):
    def __init__(self, ten, so_trang):
        super().__init__(ten)
        self.so_trang = so_trang

    def loai(self):
        return "Sách"

    def mo_ta(self):
        return super().mo_ta() + " (" + str(self.so_trang) + " trang)"
''',
             hints=["`TaiLieu.mo_ta` viết `return self.loai() + \": \" + self.ten`. Với đối tượng `Sach`, `self.loai()` tự dùng bản `\"Sách\"`.",
                    "`Sach.__init__` bắt đầu bằng `super().__init__(ten)` rồi mới gán `self.so_trang`.",
                    "`Sach.mo_ta` là `super().mo_ta() + \" (\" + str(self.so_trang) + \" trang)\"`; `__eq__` so `type(other) == type(self)` và `ten`."],
             tests=[dict(call="TaiLieu('Đề cương').mo_ta()", expect="'Tài liệu: Đề cương'"),
                    dict(call="Sach('Think Python', 300).mo_ta()", expect="'Sách: Think Python (300 trang)'"),
                    dict(setup="s = Sach('Think Python', 300)", call="(s.ten, s.so_trang, s.loai())", expect="('Think Python', 300, 'Sách')"),
                    dict(call="isinstance(Sach('A', 1), TaiLieu)", expect="True"),
                    dict(call="Sach('A', 10) == Sach('A', 99)", expect="True"),
                    dict(call="Sach('A', 10) == Sach('B', 10)", expect="False"),
                    dict(call="TaiLieu('A') == Sach('A', 10)", expect="False"),
                    dict(call="TaiLieu('A') == TaiLieu('A')", expect="True"),
                    dict(call="TaiLieu('A') == 'A'", expect="False")]),
        # --- hết danh sách bài tập ---
    ],
)

def _bool_line(values):
    return " ".join("True" if v else "False" for v in values)


def _flips(values):
    """Các bộ giá trị True/False khác bộ đúng: lật từng vị trí trước, rồi lật hai vị trí."""
    out = []
    for i in range(len(values)):
        v = list(values)
        v[i] = not v[i]
        out.append(_bool_line(v))
    for i in range(len(values)):
        for j in range(i + 1, len(values)):
            v = list(values)
            v[i], v[j] = not v[i], not v[j]
            out.append(_bool_line(v))
    return out


def gen_bo_dem(rng):
    """Hai đối tượng cùng lớp, chuỗi lời gọi phương thức ngẫu nhiên: mỗi đối tượng có trạng thái riêng."""
    lop = rng.choice(["BoDem", "Quy", "HopBi", "DiemSo"])
    attr = rng.choice(["gia_tri", "so", "tong"])
    sa, sb, buoc = rng.randint(0, 5), rng.randint(0, 5), rng.randint(2, 5)
    calls = [rng.choice(["a.tang()", "b.tang()"]) for _ in range(rng.randint(3, 5))]
    if rng.random() < 0.6:
        calls.insert(rng.randint(1, len(calls)), rng.choice(["a.dat_lai()", "b.dat_lai()"]))
    code = (f"class {lop}:\n    def __init__(self, bat_dau):\n        self.{attr} = bat_dau\n\n"
            f"    def tang(self):\n        self.{attr} += {buoc}\n\n"
            f"    def dat_lai(self):\n        self.{attr} = 0\n\n"
            f"a = {lop}({sa})\nb = {lop}({sb})\n" + "\n".join(calls) + f"\nprint(a.{attr}, b.{attr})")

    def mo_phong(buoc_tang, co_dat_lai, chung, bd_a, bd_b):
        va, vb = bd_a, bd_b
        for c in calls:
            ai = c[0]
            if c.endswith("tang()"):
                if chung:
                    va += buoc_tang
                    vb = va
                elif ai == "a":
                    va += buoc_tang
                else:
                    vb += buoc_tang
            elif co_dat_lai:
                if chung:
                    va = vb = 0
                elif ai == "a":
                    va = 0
                else:
                    vb = 0
        return f"{va} {vb}"

    dung = run(code)
    sai = [mo_phong(buoc, True, True, sa, sa), mo_phong(buoc, False, False, sa, sb),
           " ".join(reversed(dung.split())), mo_phong(1, True, False, sa, sb),
           mo_phong(buoc, True, False, 0, 0), mo_phong(buoc, False, True, sa, sa)]
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=1,
                explain=f"`a` và `b` là hai đối tượng khác nhau, mỗi đối tượng có thuộc tính `{attr}` riêng: "
                        f"`a.tang()` chỉ cộng {buoc} vào `a.{attr}`, `dat_lai()` chỉ đưa thuộc tính của đúng đối tượng đó về 0. "
                        f"Theo dõi từng dòng từ giá trị đầu {sa} và {sb} sẽ được `{dung}`.")


def gen_ghi_de(rng):
    """Lớp con ghi đè phương thức mà lớp cha gọi qua self, có thể kèm super()."""
    cha, con = rng.choice([("Hinh", "Vuong"), ("NhanVien", "QuanLy"), ("Ve", "VeVip"), ("Xe", "XeTai")])
    a, b, c, n = rng.randint(2, 4), rng.randint(5, 9), rng.randint(1, 9), rng.randint(2, 6)
    kieu = rng.choice(["he_so", "tinh", "ca_hai"])
    code = (f"class {cha}:\n    def he_so(self):\n        return {a}\n\n"
            f"    def tinh(self, x):\n        return x * self.he_so()\n\nclass {con}({cha}):\n")
    if kieu in ("he_so", "ca_hai"):
        code += f"    def he_so(self):\n        return {b}\n\n"
    if kieu in ("tinh", "ca_hai"):
        code += f"    def tinh(self, x):\n        return super().tinh(x) + {c}\n\n"
    code = code.rstrip("\n") + f"\n\nprint({cha}().tinh({n}), {con}().tinh({n}))"
    dung = run(code)
    gia_tri_con = [n * a, n * b, n * a + c, n * b + c]
    sai = [f"{n * a} {v}" for v in gia_tri_con] + [f"{n * b} {v}" for v in gia_tri_con] + [f"{n * a} {n * a + 2 * c}"]
    opts, ans = options(dung, sai)
    if kieu == "he_so":
        why = (f"`{con}` chỉ ghi đè `he_so`. `{con}().tinh({n})` chạy `tinh` của lớp cha, nhưng `self.he_so()` tìm từ lớp thật "
               f"`{con}` nên dùng {b}: {n} × {b} = {n * b}.")
    elif kieu == "tinh":
        why = (f"`{con}` chỉ ghi đè `tinh`: `super().tinh({n})` là {n} × {a} = {n * a} (dùng `he_so` của lớp cha), "
               f"cộng thêm {c} được {n * a + c}.")
    else:
        why = (f"`{con}.tinh` gọi `super().tinh({n})`; trong đó `self.he_so()` vẫn tìm từ `{con}` nên dùng {b}: "
               f"{n} × {b} = {n * b}, cộng thêm {c} được {n * b + c}.")
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=3,
                explain=f"`{cha}().tinh({n})` = {n} × {a} = {n * a}. " + why)


def gen_bang_nhau(rng):
    """`==`, `is` và việc có hay không định nghĩa `__eq__`."""
    lop = rng.choice(["Diem", "The", "Ma", "Phong"])
    x = rng.randint(1, 20)
    y = x if rng.random() < 0.7 else x + rng.randint(1, 3)
    co_eq = rng.random() < 0.6
    code = f"class {lop}:\n    def __init__(self, v):\n        self.v = v\n"
    if co_eq:
        code += "\n    def __eq__(self, other):\n        return self.v == other.v\n"
    bieu_thuc = rng.choice([["p == q", "p is q", "p == r"], ["p == q", "q is r", "p is r"],
                            ["q == r", "p is q", "p == r"], ["p == q", "p == r", "q is p"]])
    code += f"\np = {lop}({x})\nq = {lop}({y})\nr = p\nprint({', '.join(bieu_thuc)})"
    dung = run(code)
    gia_tri = [s == "True" for s in dung.split()]
    opts, ans = options(dung, _flips(gia_tri))
    eq_txt = ("Lớp có `__eq__` so sánh thuộc tính `v`, nên `==` đúng khi hai giá trị `v` bằng nhau."
              if co_eq else "Lớp **không** có `__eq__`, nên `==` dùng bản mặc định của `object`, giống hệt `is`.")
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2,
                explain=f"`r = p` làm `r` và `p` là cùng một đối tượng; `p` và `q` là hai đối tượng khác nhau "
                        f"(`v` lần lượt là {x} và {y}). {eq_txt} `is` luôn chỉ đúng khi là cùng một đối tượng. Kết quả: `{dung}`.")


def gen_isinstance(rng):
    """isinstance so với type trên phân cấp ba lớp."""
    l0, l1, l2 = rng.choice([("DongVat", "Cho", "ChoCon"), ("Hinh", "HinhChuNhat", "HinhVuong"),
                             ("TaiKhoan", "TaiKhoanTietKiem", "TaiKhoanVip"), ("Xe", "XeMay", "XeDien")])
    lop = [l0, l1, l2]
    k = rng.randint(0, 2)
    kiem_tra = [f"isinstance(x, {l})" for l in lop] + [f"type(x) == {l}" for l in lop]
    chon = rng.sample(kiem_tra, 3)
    code = (f"class {l0}:\n    pass\n\nclass {l1}({l0}):\n    pass\n\nclass {l2}({l1}):\n    pass\n\n"
            f"x = {lop[k]}()\nprint({', '.join(chon)})")
    dung = run(code)
    gia_tri = [s == "True" for s in dung.split()]
    opts, ans = options(dung, _flips(gia_tri))
    cha = ", ".join(f"`{l}`" for l in lop[:k + 1])
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2,
                explain=f"`x` được tạo từ `{lop[k]}`. `isinstance` đúng với chính lớp đó và mọi lớp cha của nó ({cha}), "
                        f"sai với lớp con. `type(x)` chỉ bằng đúng lớp trực tiếp `{lop[k]}`. Kết quả: `{dung}`.")


def gen_super_init(rng):
    """Lớp con có __init__ riêng: gọi super().__init__ trước, sau, hay quên gọi."""
    cha, con = rng.choice([("NguoiDung", "QuanTri"), ("SinhVien", "LopTruong"), ("SanPham", "SanPhamMoi")])
    attr = rng.choice(["cap", "diem", "muc"])
    ten = rng.choice(["An", "Bình", "Chi", "Dũng"])
    v1, v2 = rng.randint(1, 5), rng.randint(6, 12)
    kieu = rng.choice(["truoc_gan", "sau_gan", "truoc_cong", "quen"])
    lenh_con = {
        "truoc_gan": ["super().__init__(ten)", f"self.{attr} = {v2}"],
        "sau_gan": [f"self.{attr} = {v2}", "super().__init__(ten)"],
        "truoc_cong": ["super().__init__(ten)", f"self.{attr} += {v2}"],
        "quen": [f"self.{attr} = {v2}"],
    }[kieu]
    code = (f"class {cha}:\n    def __init__(self, ten):\n        self.ten = ten\n        self.{attr} = {v1}\n\n"
            f"class {con}({cha}):\n    def __init__(self, ten):\n"
            + "".join(f"        {d}\n" for d in lenh_con)
            + f"\nx = {con}(\"{ten}\")\nprint(x.ten, x.{attr})")
    dung = run(code)
    sai = [f"{ten} {v2}", f"{ten} {v1}", f"{ten} {v1 + v2}", "Lỗi AttributeError", f"None {v2}", f"{ten} {v2 - v1}"]
    opts, ans = options(dung, sai)
    why = {
        "truoc_gan": f"`super().__init__` gán `{attr} = {v1}` trước, sau đó lớp con gán lại `{v2}`.",
        "sau_gan": f"Lớp con gán `{attr} = {v2}` trước, nhưng sau đó `super().__init__` chạy và gán lại `{attr} = {v1}`.",
        "truoc_cong": f"`super().__init__` gán `{attr} = {v1}`, rồi lớp con cộng thêm {v2} được {v1 + v2}.",
        "quen": f"Lớp con có `__init__` riêng và không gọi `super().__init__`, nên thuộc tính `ten` không bao giờ được tạo: đọc `x.ten` gây `AttributeError`.",
    }[kieu]
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2,
                explain=why + " Thứ tự các lệnh trong `__init__` của lớp con quyết định giá trị cuối cùng.")


GENERATORS = [gen_bo_dem, gen_ghi_de, gen_bang_nhau, gen_isinstance, gen_super_init]
