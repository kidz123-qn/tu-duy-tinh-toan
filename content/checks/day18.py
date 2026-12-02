SECTIONS = [
    dict(h="Lớp, đối tượng và thuộc tính", gen=[], ask=[
        dict(id="d18-t1-01", topic="oop", type="concept", level=1,
             q="Trong lệnh `s = Sach()`, `Sach` và `s` lần lượt là gì?",
             options=["`Sach` là một lớp (kiểu); `s` là một đối tượng (instance) của lớp đó",
                      "`Sach` là một đối tượng; `s` là lớp của nó",
                      "`Sach` là một hàm thường; `s` luôn là `None`",
                      "`Sach` là một biến; `s` là bản sao của biến đó"],
             answer=0,
             explain=r'''Tên lớp dùng như một hàm khởi tạo (constructor): gọi `Sach()` tạo ra một đối tượng mới, và `s` là một instance của lớp `Sach`. Kiểu của `s` chính là lớp `Sach`.'''),
        dict(id="d18-t1-02", topic="oop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
class Hop:
    pass

h = Hop()
h.dai = 4
h.rong = 3
print(h.dai * h.rong)
''',
             options=["12", "Lỗi AttributeError", "7", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''Lớp rỗng vẫn tạo được đối tượng, và ta gán thuộc tính cho đối tượng sau khi tạo bằng `h.dai = 4`. Thuộc tính không cần khai báo trước nên không có `AttributeError`.'''),
        dict(id="d18-t1-03", topic="oop", type="output", level=2,
             q="Bạn định gán lại thuộc tính `x` nhưng gõ nhầm tên. Đoạn code in ra gì?",
             code=r'''
class Diem:
    pass

d = Diem()
d.x = 2
d.eks = 5
print(d.x)
''',
             options=["2", "5", "Lỗi AttributeError", "7"], answer=0, verify="stdout",
             explain=r'''`d.eks = 5` không báo lỗi mà lặng lẽ tạo thêm một thuộc tính mới tên `eks`; `d.x` vẫn là 2. Đây là một bất tiện của việc gán thuộc tính thủ công mà slide nêu ra.'''),
        dict(id="d18-t1-04", topic="oop", type="bug", level=1,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
class Vec3:
    pass

v = Vec3()
v.x = 1
v.y = 2
print(v.x + v.y + v.z)
''',
             options=["Lỗi AttributeError", "In ra 3", "Lỗi NameError", "In ra None"], answer=0, verify="error:AttributeError",
             explain=r'''Đối tượng chỉ có những thuộc tính đã được gán; quên gán `v.z` thì truy cập nó gây `AttributeError`. Hàm khởi tạo `__init__` giúp tránh việc quên thuộc tính như thế.'''),
        dict(id="d18-t1-05", topic="oop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
class Sach:
    pass

s = Sach()
print(type(s))
''',
             options=["<class '__main__.Sach'>", "<class 'object'>", "Sach", "<class 'type'>"], answer=0, verify="stdout",
             explain=r'''Kiểu của một đối tượng chính là lớp đã tạo ra nó, nên `type(s)` là lớp `Sach` (định nghĩa trong chương trình chính `__main__`). `<class 'type'>` là kiểu của chính lớp `Sach`, không phải của `s`.'''),
        dict(id="d18-t1-06", topic="oop", type="concept", level=2,
             q="Slide nêu ba bất tiện của việc tạo đối tượng rỗng rồi gán thuộc tính thủ công. Điều nào **không** nằm trong ba bất tiện đó?",
             options=["Chương trình chạy chậm hơn hẳn",
                      "Dễ quên gán một thuộc tính",
                      "Dễ gõ sai tên thuộc tính",
                      "Dễ lưu sai kiểu dữ liệu, như gán chuỗi `'five'` cho một tọa độ"],
             answer=0,
             explain=r'''Ba bất tiện là dễ quên, dễ gõ sai tên và dễ lưu sai kiểu; tốc độ không phải vấn đề. Vì vậy ta dùng hàm khởi tạo `__init__` để mọi đối tượng được khởi tạo nhất quán.'''),
    ]),
    dict(h="Hàm khởi tạo __init__ và self", gen=[], ask=[
        dict(id="d18-t2-01", topic="oop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
class SinhVien:
    def __init__(self, ten, diem):
        self.ten = ten
        self.diem = diem

sv = SinhVien("Lan", 8)
print(sv.ten, sv.diem + 1)
''',
             options=["Lan 9", "Lan 8", "ten 9", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''Lời gọi truyền `"Lan"` cho `ten` và `8` cho `diem`, rồi `__init__` lưu chúng thành thuộc tính của đối tượng. `sv.diem + 1` là 9 nhưng không làm thay đổi `sv.diem`.'''),
        dict(id="d18-t2-02", topic="oop", type="bug", level=1,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
class Den:
    def __init__(self, mau):
        self.mau = mau
        self.sang = False

d = Den()
''',
             options=["Lỗi TypeError", "Chạy bình thường, `d.mau` là `None`", "Lỗi AttributeError", "Lỗi NameError"],
             answer=0, verify="error:TypeError",
             explain=r'''Python tự truyền đối tượng mới vào `self`, nhưng tham số `mau` không nhận được đối số nào: `TypeError: ... missing 1 required positional argument: 'mau'`. Phải gọi kèm đối số, ví dụ `Den("đỏ")`.'''),
        dict(id="d18-t2-03", topic="oop", type="concept", level=1,
             q="Mọi thuộc tính tạo trong `__init__` có bắt buộc phải lấy giá trị từ một tham số không?",
             options=["Không; có thể gán giá trị khởi đầu cố định, như `self.so_lan = 0`",
                      "Có; mỗi thuộc tính phải ứng với một tham số cùng tên",
                      "Có; nếu không Python báo `TypeError`",
                      "Không, nhưng thuộc tính có giá trị cố định sẽ dùng chung cho mọi đối tượng"],
             answer=0,
             explain=r'''Như `self.n_likes = 0` trong lớp `Post`, thuộc tính có thể nhận một giá trị cố định. Nó vẫn là thuộc tính riêng của từng đối tượng, vì được gán qua `self` mỗi lần `__init__` chạy.'''),
        dict(id="d18-t2-04", topic="oop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
class TaiKhoan:
    def __init__(self, chu, so_du):
        self.chu = chu
        self.so_du = so_du * 2

so_du = 10
t = TaiKhoan("Minh", 50)
print(t.so_du, so_du)
''',
             options=["100 10", "50 10", "100 100", "10 10"], answer=0, verify="stdout",
             explain=r'''Trong `__init__`, `so_du` là tham số (nhận 50), còn `self.so_du` là thuộc tính của đối tượng, được gán 100. Biến `so_du = 10` bên ngoài là một biến khác hẳn nên không đổi.'''),
        dict(id="d18-t2-05", topic="oop", type="output", level=2,
             q="Tham số đầu tiên được đặt tên `obj` thay vì `self`. Đoạn code in ra gì?",
             code=r'''
class Diem:
    def __init__(obj, x, y):
        obj.x = x
        obj.y = y

d = Diem(3, 4)
print(d.x * d.y)
''',
             options=["12", "Lỗi NameError", "Lỗi TypeError", "7"], answer=0, verify="stdout",
             explain=r'''Python không bắt buộc tên `self`: tham số đầu tiên, dù tên gì, luôn nhận chính đối tượng đang được tạo. Dùng `self` chỉ là quy ước chung của cộng đồng.'''),
        dict(id="d18-t2-06", topic="oop", type="concept", level=1,
             q="Trong `__init__`, lệnh `self.x = x_val` làm gì?",
             options=["Tạo thuộc tính `x` trên chính đối tượng đang được tạo và gán giá trị `x_val`",
                      "Tạo biến cục bộ `x`, mất đi khi `__init__` kết thúc",
                      "Tạo biến toàn cục `x` dùng chung cho cả chương trình",
                      "Kiểm tra `x` có bằng `x_val` hay không"],
             answer=0,
             explain=r'''`self` là đối tượng đang được tạo, nên `self.x = ...` gắn thuộc tính vào đối tượng đó và thuộc tính còn tồn tại sau khi `__init__` kết thúc. Viết thiếu `self.` thì mới là biến cục bộ.'''),
    ]),
    dict(h="Python làm gì khi gặp lời gọi Post('good vibes')", gen=[], ask=[
        dict(id="d18-t3-01", topic="oop", type="concept", level=2,
             q="Khi gặp lời gọi `Post('hi')`, Python thực hiện bốn bước. Việc nào **không** thuộc bốn bước đó?",
             options=["Gọi `__str__` để in đối tượng ra màn hình",
                      "Tạo một đối tượng mới trong vùng nhớ heap",
                      "Gọi `__init__` với đối tượng mới là `self`",
                      "Trả về định danh của đối tượng mới"],
             answer=0,
             explain=r'''Bốn bước là: tạo đối tượng, gán định danh, gọi `__init__`, trả về định danh. Tạo đối tượng không in gì cả; `__str__` chỉ được dùng khi ta `print` hoặc gọi `str()`.'''),
        dict(id="d18-t3-02", topic="oop", type="concept", level=1,
             q="Lớp `Diem` có `def __init__(self, x, y)`. Ở bước gọi `__init__` của lời gọi `Diem(3, 4)`, các giá trị được truyền vào tham số nào?",
             options=["Đối tượng mới vào `self`, 3 vào `x`, 4 vào `y`",
                      "3 vào `self`, 4 vào `x`, còn `y` thiếu nên báo lỗi",
                      "Lớp `Diem` vào `self`, 3 vào `x`, 4 vào `y`",
                      "Chỉ 3 và 4 được truyền, `self` phải tự tạo trong thân hàm"],
             answer=0,
             explain=r'''Python tự đưa đối tượng vừa tạo vào tham số đầu (`self`), các đối số trong ngoặc lần lượt vào các tham số sau. `self` là đối tượng mới, không phải lớp `Diem`.'''),
        dict(id="d18-t3-03", topic="oop", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
class Hop:
    def __init__(self, n):
        self.n = n
        return n * 2

h = Hop(5)
print(h.n)
''',
             options=["Lỗi TypeError", "In ra 10", "In ra 5", "In ra None"], answer=0, verify="error:TypeError",
             explain=r'''Hàm khởi tạo phải trả về `None`; trả về một số nên Python báo `TypeError: __init__() should return None, not 'int'`. Giá trị của `Hop(5)` luôn là đối tượng mới, không phải thứ `__init__` trả về.'''),
        dict(id="d18-t3-04", topic="oop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
class A:
    def __init__(self):
        print("tạo")

x = A()
y = x
z = A()
''',
             options=["tạo\ntạo", "tạo", "tạo\ntạo\ntạo", "(không in gì)"], answer=0, verify="stdout",
             explain=r'''`__init__` chạy mỗi lần gọi tên lớp, tức hai lần (cho `x` và `z`). `y = x` chỉ thêm một tên trỏ tới đối tượng cũ, không tạo đối tượng mới nên không gọi `__init__`.'''),
        dict(id="d18-t3-05", topic="oop", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
class The:
    def __init__(self, ma):
        self.ma = ma

t = The(1)
ds = []
for i in range(3):
    ds.append(t)
ds[0].ma = 9
print(ds[2].ma)
''',
             options=["9", "1", "Lỗi IndexError", "3"], answer=0, verify="stdout",
             explain=r'''Chỉ có **một** lần gọi `The(1)`, nên cả ba phần tử của `ds` là cùng một đối tượng; sửa qua `ds[0]` thì `ds[2]` cũng thấy. Muốn ba đối tượng riêng thì phải gọi `ds.append(The(1))` bên trong vòng lặp.'''),
        dict(id="d18-t3-06", topic="oop", type="concept", level=1,
             q="`p` là một đối tượng `Point3`. Lệnh `q = p` làm gì?",
             options=["Cho `q` trỏ tới cùng đối tượng với `p`; không tạo đối tượng mới",
                      "Tạo một bản sao mới của `p` và gọi `__init__` cho nó",
                      "Gọi lại `__init__` của `p` thêm một lần",
                      "Báo lỗi, phải viết `q = Point3(p)`"],
             answer=0,
             explain=r'''Chỉ lời gọi tên lớp mới tạo đối tượng mới. Sau `q = p`, `q` là tên thứ hai của cùng một đối tượng, nên sửa `q.x` thì `p.x` cũng đổi.'''),
    ]),
    dict(h="Phương thức và lời gọi obj.method()", gen=["oop.gen_bo_dem"], ask=[
        dict(id="d18-t4-01", topic="oop", type="output", level=1,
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
print(d.bat)
''',
             options=["False", "True", "None", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''Mỗi lần `bam()` đảo trạng thái lưu trong `d.bat`: `False` → `True` → `False`. Phương thức cập nhật trạng thái của chính đối tượng `d` thông qua `self`.'''),
        dict(id="d18-t4-02", topic="oop", type="bug", level=1,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
class Den:
    def __init__(self):
        self.bat = False

    def bam():
        print("bấm")

d = Den()
d.bam()
''',
             options=["Lỗi TypeError", "In ra bấm", "Lỗi NameError", "Lỗi AttributeError"], answer=0, verify="error:TypeError",
             explain=r'''`d.bam()` tương đương `Den.bam(d)`: Python vẫn truyền `d` vào, nhưng `bam` khai báo 0 tham số nên báo `TypeError: Den.bam() takes 0 positional arguments but 1 was given`. Phải viết `def bam(self):`.'''),
        dict(id="d18-t4-03", topic="oop", type="concept", level=1,
             q="Theo slide, một lời gọi phương thức (một \"thông điệp\" gửi tới đối tượng) có thể làm gì?",
             options=["Cập nhật trạng thái của đối tượng, hoặc trả lại một giá trị",
                      "Chỉ in ra màn hình, không được trả về giá trị",
                      "Chỉ đọc thuộc tính, không được sửa thuộc tính",
                      "Chỉ tạo ra một đối tượng mới của lớp"],
             answer=0,
             explain=r'''`incr()` của `Counter` cập nhật trạng thái, còn `currCount()` trả lại giá trị `count`. Một phương thức cũng có thể làm cả hai việc.'''),
        dict(id="d18-t4-04", topic="oop", type="output", level=2,
             q="Đoạn code sau in ra gì? (Chú ý cặp ngoặc.)",
             code=r'''
class Kho:
    def __init__(self):
        self.hang = 3

    def so_luong(self):
        return self.hang

k = Kho()
print(k.so_luong == 3, k.so_luong() == 3)
''',
             options=["False True", "True True", "False False", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''`k.so_luong` (không có ngoặc) là bản thân phương thức, không phải số 3, nên so sánh cho `False`. Có ngoặc `k.so_luong()` mới gọi phương thức và nhận giá trị trả về là 3.'''),
        dict(id="d18-t4-05", topic="oop", type="concept", level=1,
             q="Vì sao phương thức nào cũng cần một tham số đầu tiên (thường đặt tên `self`)?",
             options=["Vì `obj.m(...)` được thực hiện như `Lop.m(obj, ...)`: đối tượng trước dấu chấm được truyền vào làm đối số đầu",
                      "Vì `self` là từ khóa bắt buộc của Python",
                      "Để phương thức luôn trả về chính đối tượng",
                      "Để phân biệt phương thức với biến toàn cục cùng tên"],
             answer=0,
             explain=r'''Python luôn tự truyền đối tượng đứng trước dấu chấm vào phương thức, nên phải có một tham số để nhận nó. Tên `self` chỉ là quy ước.'''),
        dict(id="d18-t4-06", topic="oop", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
class HinhVuong:
    def __init__(self, canh):
        self.canh = canh

    def chu_vi(self):
        return 4 * canh

h = HinhVuong(5)
print(h.chu_vi())
''',
             options=["Lỗi NameError", "In ra 20", "Lỗi AttributeError", "Lỗi TypeError"], answer=0, verify="error:NameError",
             explain=r'''Trong `chu_vi`, `canh` là một tên chưa từng được định nghĩa (tham số `canh` chỉ thuộc về `__init__`), nên gặp `NameError`. Thuộc tính của đối tượng phải đọc qua `self.canh`.'''),
    ]),
    dict(h="Biểu diễn đối tượng: __repr__ và __str__", gen=[], ask=[
        dict(id="d18-t5-01", topic="oop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
class Mon:
    def __init__(self, ten):
        self.ten = ten

    def __str__(self):
        return "Môn " + self.ten

m = Mon("Toán")
print(m)
''',
             options=["Môn Toán", "Toán", "Mon(Toán)", "None"], answer=0, verify="stdout",
             explain=r'''`print(m)` dùng `__str__`, và phương thức này trả về chuỗi `"Môn " + self.ten`. Không có `__str__` thì mới hiện dạng mặc định `<__main__.Mon object at 0x...>`.'''),
        dict(id="d18-t5-02", topic="oop", type="output", level=2,
             q="Lớp chỉ định nghĩa `__repr__`. Đoạn code in ra gì?",
             code=r'''
class Mon:
    def __init__(self, ten):
        self.ten = ten

    def __repr__(self):
        return "Mon('" + self.ten + "')"

m = Mon("Lý")
print(m, str(m))
''',
             options=["Mon('Lý') Mon('Lý')", "Lý Lý", "Mon('Lý') Lý", "Lỗi AttributeError"], answer=0, verify="stdout",
             explain=r'''Lớp không có `__str__` nên dùng bản mặc định, mà bản mặc định gọi lại `__repr__`. Vì thế cả `print(m)` lẫn `str(m)` đều cho `Mon('Lý')`.'''),
        dict(id="d18-t5-03", topic="oop", type="bug", level=3,
             q="`__str__` dùng `print` thay vì `return`. Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
class Ve:
    def __init__(self, so):
        self.so = so

    def __str__(self):
        print("Vé số " + str(self.so))

v = Ve(5)
print(v)
''',
             options=["In ra `Vé số 5` rồi báo Lỗi TypeError", "Chỉ in ra `Vé số 5`",
                      "In ra `Vé số 5` rồi in `None`", "Chỉ in ra `None`"],
             answer=0, verify="error:TypeError",
             explain=r'''`print(v)` gọi `__str__`: lệnh `print` bên trong in `Vé số 5`, nhưng hàm không `return` nên trả về `None`, và Python báo `TypeError: __str__ returned non-string`. `__str__` phải **trả về** một chuỗi.'''),
        dict(id="d18-t5-04", topic="oop", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
class Ve:
    def __init__(self, so):
        self.so = so

    def __repr__(self):
        return "Ve(" + self.so + ")"

print(repr(Ve(12)))
''',
             options=["Lỗi TypeError", "In ra Ve(12)", "In ra Ve('12')", "Lỗi AttributeError"], answer=0, verify="error:TypeError",
             explain=r'''`self.so` là số nguyên 12, không nối trực tiếp với chuỗi bằng `+` được: `TypeError: can only concatenate str (not "int") to str`. Phải viết `str(self.so)`.'''),
        dict(id="d18-t5-05", topic="oop", type="concept", level=1,
             q="Lớp có **cả** `__str__` lẫn `__repr__`. Cách hiển thị nào dùng `__repr__`?",
             options=["`repr(p)`, hoặc khi `p` là phần tử của một list được in ra",
                      "`print(p)`",
                      "`str(p)`",
                      "`print(p)` và `str(p)`"],
             answer=0,
             explain=r'''`print()` và `str()` dùng `__str__` (cho người dùng cuối); `repr()`, chế độ tương tác và các phần tử bên trong một list dùng `__repr__` (cho lập trình viên).'''),
        dict(id="d18-t5-06", topic="oop", type="concept", level=2,
             q="Lớp chỉ định nghĩa `__repr__`, không có `__str__`. Vì sao `print(obj)` vẫn hiển thị chuỗi của `__repr__`?",
             options=["Vì bản `__str__` mặc định gọi lại `__repr__`",
                      "Vì `print` luôn dùng `__repr__`",
                      "Vì Python tự đổi tên `__repr__` thành `__str__`",
                      "Vì `__repr__` ghi đè lên hàm `print`"],
             answer=0,
             explain=r'''Theo slide, lớp chỉ có `__repr__` thì `print` cũng dùng nó, vì `__str__` mặc định chuyển sang `__repr__`. Khi lớp có `__str__` riêng thì `print` dùng `__str__`, nên "`print` luôn dùng `__repr__`" là sai.'''),
    ]),
]
