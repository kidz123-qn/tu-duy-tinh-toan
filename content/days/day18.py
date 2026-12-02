DAY = dict(
    day=18,
    theory=[
        dict(h="Lớp, đối tượng và thuộc tính", md=r'''
Cho tới giờ bạn dùng các kiểu có sẵn như `int`, `str`, `list`. **Lớp** (class) cho phép tự tạo một
kiểu dữ liệu mới, gom các giá trị liên quan vào một chỗ: một điểm trong không gian có `x`, `y`, `z`
đi cùng nhau thay vì ba biến rời.

> Lớp giống cái khuôn bánh, đối tượng là từng cái bánh làm ra từ khuôn đó. Một khuôn làm được nhiều
> bánh, mỗi bánh có nhân riêng.

- Kiểu của một đối tượng chính là một **lớp**; một **đối tượng** (object) là một **instance** (thể
  hiện) của lớp đó. Bạn đã gặp rồi: `type([1, 2])` cho `<class 'list'>`, tức `[1, 2]` là một
  instance của lớp `list`.
- **Tên lớp dùng như một hàm khởi tạo** (constructor): gọi tên lớp kèm cặp ngoặc để tạo đối tượng.
- Lớp định nghĩa các **phương thức** (method): những hàm "đi kèm" đối tượng (mục 4).

Lớp đơn giản nhất chỉ có tên. **Thuộc tính** (attribute) là biến gắn với một đối tượng, viết sau
dấu chấm; ta có thể gán thuộc tính cho đối tượng sau khi tạo:

```python
class Point3:
    pass

p = Point3()      # gọi tên lớp để tạo đối tượng
p.x = 2
p.y = 3
p.z = 5
print(type(p))    # <class '__main__.Point3'>
```

`Point3()` tạo ra một đối tượng rỗng; mỗi lệnh `p.x = 2` gắn thêm một thuộc tính lên **đúng đối
tượng đó**. Đọc một thuộc tính chưa từng được gán thì gặp `AttributeError`.

Gán thuộc tính thủ công như vậy có ba bất tiện: dễ **quên** một thuộc tính, dễ **gõ sai tên**
(`p2.eks = 2` không báo lỗi, nó lặng lẽ tạo thêm thuộc tính `eks`), và dễ lưu **sai kiểu**
(`p2.z = 'five'`). Vì vậy ta cần hàm khởi tạo.
'''),
        dict(h="Hàm khởi tạo __init__ và self", md=r'''
`__init__` là phương thức đặc biệt mà Python **tự gọi ngay khi đối tượng được tạo**, để gắn sẵn đủ
thuộc tính cho nó. Bạn không gọi `__init__` trực tiếp; bạn chỉ gọi tên lớp.

```python
class Point3:
    def __init__(self, x_val, y_val, z_val):
        self.x = x_val
        self.y = y_val
        self.z = z_val

point1 = Point3(2, 3, 5)
print(point1.x, point1.z)    # 2 5
```

`__init__` có bốn tham số nhưng lời gọi `Point3(2, 3, 5)` chỉ đưa ba đối số. Tham số đầu tiên,
`self`, do Python tự điền: nó là **chính đối tượng đang được tạo**. Ba đối số còn lại vào `x_val`,
`y_val`, `z_val`. Đưa thiếu hoặc thừa đối số thì gặp `TypeError` như với hàm thường.

Trong lệnh `self.x = x_val`, hai vế là hai thứ khác nhau:

- `self.x` là **thuộc tính** của đối tượng, còn mãi sau khi `__init__` kết thúc.
- `x_val` là **tham số**, một biến cục bộ, biến mất khi `__init__` kết thúc.

> ⚠️ Viết `x = x_val` (thiếu `self.`) thì chỉ tạo một biến cục bộ. Đối tượng không có thuộc tính `x`,
> và `point1.x` sẽ báo `AttributeError`.

Tên `__init__` có **hai dấu gạch dưới ở mỗi bên**, gọi là *dunder* (double underscore). Python không
bắt buộc tham số đầu phải tên `self`, nhưng đó là quy ước chung của cộng đồng.

Thường người ta đặt tham số trùng tên thuộc tính, và thuộc tính không nhất thiết lấy từ tham số:

```python
class Post:
    def __init__(self, text):
        self.text = text     # lấy từ tham số
        self.n_likes = 0     # giá trị khởi đầu cố định

post1 = Post('good vibes')
```

Nhờ `__init__`, mọi đối tượng `Post` đều có đủ `text` và `n_likes` ngay từ lúc sinh ra, không thể
quên hay gõ sai tên như cách gán thủ công.
'''),
        dict(h="Python làm gì khi gặp lời gọi Post('good vibes')", md=r'''
Với lời gọi `<TênLớp>(<đối số>)`, Python thực hiện bốn bước. Lấy `post1 = Post('good vibes')` làm ví dụ:

1. **Tạo** một đối tượng mới trong vùng nhớ heap (nơi Python cất các đối tượng). Lúc này đối tượng
   `Post` còn rỗng.
2. **Gán một định danh** (identifier) cho đối tượng: một mã riêng để phân biệt nó với mọi đối tượng khác.
3. **Gọi `__init__`**: đối tượng mới là tham số đầu (`self`), các đối số còn lại truyền cho những
   tham số sau, ở đây `text` nhận `'good vibes'`. Hai lệnh gán trong `__init__` gắn `text` và
   `n_likes` lên đối tượng. Hàm khởi tạo phải trả về `None`, tức là không được `return` một giá trị.
4. **Trả về định danh** của đối tượng mới. Phép gán lưu định danh đó vào biến `post1`.

Bước 4 cho thấy một điều quan trọng: biến không chứa bản thân đối tượng mà chứa **định danh trỏ tới
đối tượng**. Từ đó suy ra hai trường hợp:

- Mỗi lần gọi tên lớp là một lần chạy đủ bốn bước, nên tạo ra **một đối tượng riêng** với bộ thuộc
  tính riêng.
- Phép gán `q = p` chỉ chép định danh, không tạo đối tượng mới: `q` là tên thứ hai của cùng một đối tượng.

```python
p = Post('xin chào')
q = p                # không gọi Post(...) nên không có đối tượng mới
q.n_likes = 5
print(p.n_likes)     # 5: p và q là một

r = Post('xin chào') # đối tượng thứ hai
print(r.n_likes)     # 0: không liên quan tới p
```

| Thành phần | Cú pháp | Ghi chú |
|---|---|---|
| Định nghĩa lớp | `class <ClassName>: ...` | Tên lớp thường viết hoa chữ đầu |
| Hàm khởi tạo | `def __init__(self, ...): ...` | Tên bắt buộc là `__init__`, tham số đầu là `self` |
'''),
        dict(h="Phương thức và lời gọi obj.method()", md=r'''
Thuộc tính là dữ liệu của đối tượng; **phương thức** (method) là việc đối tượng làm được. Về cú
pháp, phương thức là **hàm định nghĩa bên trong lớp**. Về khái niệm, nó là một "thông điệp" gửi tới
đối tượng: đối tượng có thể cập nhật trạng thái, hoặc trả lại một giá trị.

```python
class Counter:
    def __init__(self):
        self.count = 0

    def currCount(self):
        return self.count

    def incr(self):
        self.count = self.count + 1

    def reset(self):
        self.count = 0

ctr = Counter()
ctr.incr()
ctr.incr()
print(ctr.currCount())   # 2
```

Ở đây `incr` và `reset` **cập nhật trạng thái** (đổi `count`, không trả về gì), còn `currCount`
**trả lại một giá trị**. Python xử lý lời gọi `ctr.incr()` như sau:

1. `ctr` thuộc lớp `Counter`, nên Python tìm hàm `incr` trong lớp đó.
2. Nó gọi hàm với `self` là `ctr`. Trong ngoặc không có gì, vì đối tượng đã đứng trước dấu chấm.
3. `self.count = self.count + 1` đọc `count` của `ctr` (đang là 0) rồi gán lại thành 1.

Nói gọn: lời gọi `<obj>.<method>(<args>)` tương đương `<Lớp>.<method>(<obj>, <args>)`. Đối tượng
đứng trước dấu chấm được truyền vào làm `self`; đó là lý do tham số đầu tiên phải là `self`.

> ⚠️ Quên khai báo `self` (ví dụ `def __init__():`) thì khi tạo đối tượng sẽ gặp
> `TypeError: Counter.__init__() takes 0 positional arguments but 1 was given`, vì Python vẫn tự
> động truyền đối tượng vào.

Bên trong phương thức, muốn dùng thuộc tính phải viết qua `self`: `self.count`. Viết
`return count` thì Python đi tìm một biến thường tên `count`, không thấy và báo `NameError`.

Phương thức dunder chỉ dành cho nhiệm vụ đặc biệt. Phần lớn phương thức ta tự viết có tên thường,
giống `lst.append(item)` hay `lst.index(item)` của list.
'''),
        dict(h="Biểu diễn đối tượng: __repr__ và __str__", md=r'''
Mặc định, in một đối tượng tự định nghĩa chỉ cho ra dạng `<__main__.Point3 object at 0x10377e990>`:
tên lớp kèm địa chỉ bộ nhớ, không cho biết bên trong có gì. Muốn hiển thị có ý nghĩa, ta định nghĩa
hai phương thức dunder. Bạn không gọi chúng trực tiếp; Python tự gọi khi cần đổi đối tượng thành
chuỗi, và cả hai đều phải **trả về một chuỗi**:

```python
class Point3:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __repr__(self):
        return 'Point3(' + str(self.x) + ', ' + str(self.y) + ', ' + str(self.z) + ')'

    def __str__(self):
        return '(' + str(self.x) + ', ' + str(self.y) + ', ' + str(self.z) + ')'

p = Point3(2, 3, 5)
print(p)          # (2, 3, 5)           print() và str() dùng __str__
print(repr(p))    # Point3(2, 3, 5)     repr() và chế độ tương tác dùng __repr__
print([p])        # [Point3(2, 3, 5)]   phần tử trong list hiển thị bằng __repr__
```

| Tình huống | Python gọi | Dành cho |
|---|---|---|
| `print(p)`, `str(p)` | `__str__` | **Người dùng cuối**: gọn, dễ đọc |
| `repr(p)`, gõ `p` ở chế độ tương tác, đối tượng nằm trong list | `__repr__` | **Lập trình viên**: dùng khi tương tác và gỡ lỗi |

Hai lỗi hay gặp khi viết hai phương thức này:

- Dùng `print` thay cho `return`. Khi đó phương thức trả về `None` chứ không phải chuỗi, và
  `print(p)` báo `TypeError`.
- Nối chuỗi với số mà quên `str()`: `'(' + self.x` báo `TypeError` vì `self.x` là số.

Nếu lớp chỉ định nghĩa `__repr__`, lệnh `print` cũng dùng nó, vì bản `__str__` mặc định gọi lại
`__repr__`.
'''),
    ],
    pitfalls=[
        r'''Quên `self` trong danh sách tham số của phương thức: `TypeError: ... takes 0 positional arguments but 1 was given`, vì Python luôn tự truyền đối tượng vào làm đối số đầu tiên.''',
        r'''Quên tiền tố `self.` khi gán trong `__init__`: `count = 0` chỉ tạo biến cục bộ, đối tượng không có thuộc tính `count` và lần dùng sau sẽ gây `AttributeError`.''',
        r'''Viết sai tên hàm khởi tạo (`_init_`, `init`, `__int__`): Python không coi đó là hàm khởi tạo, nên `Point3(2, 3, 5)` báo `TypeError` vì lớp "không nhận đối số".''',
        r'''`__str__` và `__repr__` phải `return` một chuỗi, không phải `print`. Nối chuỗi với số phải dùng `str()`, nếu không sẽ gặp `TypeError`.''',
        r'''Gọi phương thức mà quên cặp ngoặc: `ctr.currCount` là bản thân phương thức, `ctr.currCount()` mới là giá trị trả về.''',
        r'''`b = a` không sao chép đối tượng: hai tên cùng trỏ một đối tượng, sửa qua `b` thì `a` cũng thấy. Muốn đối tượng mới phải gọi lại tên lớp.''',
        r'''`__init__` không được `return` một giá trị khác `None`. Giá trị của biểu thức `Point3(2, 3, 5)` luôn là đối tượng mới, không phải thứ `__init__` trả về.''',
    ],
    quiz=[
        dict(id="d18-q01", topic="oop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
class Point3:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

p = Point3(2, 3, 5)
p.y = 10
print(p.x + p.y + p.z)
''',
             options=["17", "10", "15", "Lỗi AttributeError"], answer=0, verify="stdout",
             explain=r'''`__init__` tạo ba thuộc tính 2, 3, 5. Thuộc tính của đối tượng có thể gán lại như biến: `p.y = 10`. Tổng là 2 + 10 + 5 = 17.'''),
        dict(id="d18-q02", topic="oop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
class Counter:
    def __init__(self):
        self.count = 0

    def incr(self):
        self.count = self.count + 1

    def reset(self):
        self.count = 0

c = Counter()
c.incr()
c.incr()
c.reset()
c.incr()
print(c.count)
''',
             options=["1", "3", "0", "2"], answer=0, verify="stdout",
             explain=r'''`count` lần lượt là 0 → 1 → 2 → 0 (sau `reset`) → 1. Phương thức làm thay đổi trạng thái lưu trong chính đối tượng `c`.'''),
        dict(id="d18-q03", topic="oop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
class Counter:
    def __init__(self):
        self.count = 0

    def incr(self):
        self.count = self.count + 1

a = Counter()
b = Counter()
a.incr()
a.incr()
b.incr()
print(a.count, b.count)
''',
             options=["2 1", "3 3", "2 2", "1 1"], answer=0, verify="stdout",
             explain=r'''Mỗi lần gọi `Counter()` tạo một đối tượng riêng với thuộc tính `count` riêng. `a` được tăng hai lần, `b` một lần; chúng không ảnh hưởng nhau.'''),
        dict(id="d18-q04", topic="oop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
class Counter:
    def __init__(self):
        self.count = 0

    def incr(self):
        self.count = self.count + 1

a = Counter()
c = a
c.incr()
print(a.count, a is c)
''',
             options=["1 True", "0 False", "0 True", "1 False"], answer=0, verify="stdout",
             explain=r'''`c = a` không tạo đối tượng mới: `c` và `a` là hai tên của cùng một đối tượng (`a is c` là `True`). Vì vậy `c.incr()` cũng làm `a.count` thành 1.'''),
        dict(id="d18-q05", topic="oop", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
class Counter:
    def __init__():
        self.count = 0

ctr = Counter()
''',
             options=["Lỗi TypeError", "Lỗi NameError", "Lỗi AttributeError",
                      "Chạy bình thường, ctr.count bằng 0"], answer=0,
             verify="error:TypeError",
             explain=r'''Khi tạo đối tượng, Python tự động truyền đối tượng mới làm đối số đầu tiên cho `__init__`, nhưng `__init__` khai báo 0 tham số: `TypeError: Counter.__init__() takes 0 positional arguments but 1 was given`. Lỗi xảy ra ngay ở lời gọi, chưa kịp chạy tới dòng `self.count = 0`.'''),
        dict(id="d18-q06", topic="oop", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
class Post:
    def __init__(self, text):
        text = text
        n_likes = 0

p = Post("good vibes")
print(p.n_likes)
''',
             options=["Lỗi AttributeError", "In ra 0", "In ra None", "Lỗi NameError"], answer=0,
             verify="error:AttributeError",
             explain=r'''Thiếu `self.` nên `text` và `n_likes` chỉ là biến cục bộ của `__init__`, biến mất khi hàm kết thúc. Đối tượng `p` không có thuộc tính `n_likes`, truy cập sẽ gây `AttributeError`. Phải viết `self.n_likes = 0`.'''),
        dict(id="d18-q07", topic="oop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
class Counter:
    def __init__(self):
        self.count = 0

    def incr(self):
        self.count = self.count + 1

c = Counter()
c.incr()
Counter.incr(c)
print(c.count)
''',
             options=["2", "1", "0", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''`c.incr()` tương đương `Counter.incr(c)`: đối tượng đứng trước dấu chấm được truyền vào làm `self`. Hai lời gọi đều tăng `count` của cùng đối tượng `c`, nên kết quả là 2.'''),
        dict(id="d18-q08", topic="oop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
class Point3:
    def __init__(self, x, y, z):
        self.x, self.y, self.z = x, y, z

    def __repr__(self):
        return "Point3(" + str(self.x) + ", " + str(self.y) + ", " + str(self.z) + ")"

    def __str__(self):
        return "(" + str(self.x) + ", " + str(self.y) + ", " + str(self.z) + ")"

p = Point3(2, 3, 5)
print(p)
print(repr(p))
''',
             options=["(2, 3, 5)\nPoint3(2, 3, 5)", "Point3(2, 3, 5)\n(2, 3, 5)",
                      "(2, 3, 5)\n(2, 3, 5)", "Point3(2, 3, 5)\nPoint3(2, 3, 5)"],
             answer=0, verify="stdout",
             explain=r'''`print(p)` dùng `__str__` (dành cho người dùng) nên in `(2, 3, 5)`. `repr(p)` dùng `__repr__` (dành cho lập trình viên) nên cho `Point3(2, 3, 5)`.'''),
        dict(id="d18-q09", topic="oop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
class Mon:
    def __init__(self, ten):
        self.ten = ten

    def __repr__(self):
        return "Mon(" + self.ten + ")"

    def __str__(self):
        return self.ten

ds = [Mon("Toan"), Mon("Ly")]
print(ds[0], ds)
''',
             options=["Toan [Mon(Toan), Mon(Ly)]", "Toan [Toan, Ly]",
                      "Mon(Toan) [Mon(Toan), Mon(Ly)]", "Mon(Toan) [Toan, Ly]"],
             answer=0, verify="stdout",
             explain=r'''In trực tiếp một đối tượng thì `print` dùng `__str__`: `Toan`. Nhưng khi in một **list**, từng phần tử bên trong được hiển thị bằng `__repr__`: `[Mon(Toan), Mon(Ly)]`.'''),
        dict(id="d18-q10", topic="oop", type="concept",
             q="Lớp `Point3` chỉ có `__init__`, chưa định nghĩa `__repr__` hay `__str__`. Lệnh `print(Point3(2, 3, 5))` hiển thị gì?",
             options=["Một chuỗi dạng <__main__.Point3 object at 0x...>",
                      "Giá trị các thuộc tính: (2, 3, 5)",
                      "None",
                      "Lỗi TypeError vì lớp chưa định nghĩa __str__"], answer=0,
             explain=r'''Khi lớp không tự định nghĩa cách biểu diễn, Python dùng bản mặc định: tên lớp kèm địa chỉ bộ nhớ của đối tượng. Không có lỗi nào xảy ra, nhưng thông tin này ít hữu ích nên ta mới viết `__repr__` và `__str__`.'''),
        dict(id="d18-q11", topic="oop", type="concept",
             q="Khi gặp lời gọi `Post('good vibes')`, Python thực hiện các bước theo thứ tự nào?",
             options=["Tạo đối tượng mới → gán định danh → gọi __init__ với đối tượng là self → trả về định danh",
                      "Gọi __init__ → tạo đối tượng mới → gán định danh → trả về None",
                      "Tạo đối tượng mới → trả về định danh → gọi __init__ với đối tượng là self",
                      "Gọi __init__ → __init__ tạo đối tượng và trả về đối tượng đó"], answer=0,
             explain=r'''Đối tượng phải tồn tại trước thì mới truyền được vào `__init__` làm `self`. `__init__` chỉ điền thuộc tính và trả về `None`; chính Python mới là bên trả về định danh của đối tượng mới.'''),
        dict(id="d18-q12", topic="oop", type="concept",
             q="Phát biểu nào đúng về `self`?",
             options=["Là tham số đầu tiên của phương thức, trỏ tới đối tượng nhận lời gọi; tên self là quy ước, không bắt buộc",
                      "Là từ khóa của Python, không thể dùng tên khác",
                      "Là biến toàn cục dùng chung cho mọi đối tượng của lớp",
                      "Là tên khác của chính lớp đang được định nghĩa"], answer=0,
             explain=r'''Slide nêu rõ: Python không bắt buộc tên `self` (ví dụ đầu tiên dùng `obj`), nhưng đó là chuẩn cộng đồng. `self` luôn trỏ tới đối tượng nhận thông điệp, tức đối tượng đứng trước dấu chấm trong `obj.method()`.'''),
        dict(id="d18-q13", topic="oop", type="concept",
             q="`__repr__` và `__str__` lần lượt dành cho đối tượng người đọc nào?",
             options=["__repr__ cho lập trình viên, __str__ cho người dùng cuối",
                      "__repr__ cho người dùng cuối, __str__ cho lập trình viên",
                      "Cả hai đều chỉ dùng khi gỡ lỗi",
                      "__repr__ để in ra màn hình, __str__ để ghi ra tệp"], answer=0,
             explain=r'''`__repr__` dùng trong chế độ tương tác và khi debug nên hướng tới lập trình viên. `__str__` được `print()` và `str()` dùng, hướng tới người dùng cuối.'''),
        dict(id="d18-q14", topic="oop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
class Post:
    def __init__(self, text):
        self.text = text
        self.n_likes = 0

    def like(self):
        self.n_likes += 1
        return self.n_likes

p = Post("good vibes")
p.like()
x = p.like()
print(x, p.n_likes, p.text)
''',
             options=["2 2 good vibes", "1 2 good vibes", "2 1 good vibes", "None 2 good vibes"],
             answer=0, verify="stdout",
             explain=r'''Phương thức `like` vừa cập nhật trạng thái vừa trả về giá trị. Lần gọi đầu làm `n_likes` thành 1 (giá trị trả về bị bỏ qua), lần hai thành 2 và `x` nhận 2.'''),
        dict(id="d18-q15", topic="oop", type="concept",
             q="Tên nào là tên đúng của hàm khởi tạo trong một lớp Python?",
             options=["__init__", "_init_", "init", "__start__"], answer=0,
             explain=r'''Tên bắt buộc là `__init__` với **hai** dấu gạch dưới ở mỗi bên (dunder). Viết `_init_` hay `init` thì Python coi đó là phương thức thường và không tự gọi khi tạo đối tượng.'''),
    ],
    exercises=[
        dict(id="d18-e01", topic="oop", level=1, mode="function",
             title="Lớp hình chữ nhật",
             recap=r'''
Một **lớp** (class) định nghĩa một kiểu đối tượng mới. Hàm khởi tạo `__init__(self, ...)` chạy mỗi
khi tạo đối tượng và gán các **thuộc tính** qua `self.ten = gia_tri`.

**Phương thức** là hàm viết trong lớp, tham số đầu luôn là `self` (chính đối tượng nhận lời gọi).
Gọi bằng `doi_tuong.phuong_thuc(...)`; Python tự truyền đối tượng vào `self`.
''',
             example=r'''
Lớp hình tròn có một thuộc tính và hai phương thức:

```python
import math

class HinhTron:
    def __init__(self, ban_kinh):
        self.ban_kinh = ban_kinh              # lưu dữ liệu vào đối tượng

    def dien_tich(self):
        return math.pi * self.ban_kinh ** 2   # đọc lại dữ liệu qua self

    def la_lon(self):
        return self.ban_kinh > 10             # phương thức trả về True/False

h = HinhTron(2)
print(h.ban_kinh, h.la_lon())                 # 2 False
```

Bài dưới đây cùng khuôn: `__init__` lưu hai thuộc tính, mỗi phương thức tính một giá trị từ chúng.
''',
             statement=r'''
Định nghĩa lớp `HinhChuNhat` biểu diễn một hình chữ nhật:

- `HinhChuNhat(rong, cao)` tạo hình có hai thuộc tính `rong` và `cao`.
- Phương thức `dien_tich()` trả về diện tích.
- Phương thức `chu_vi()` trả về chu vi.
- Phương thức `la_hinh_vuong()` trả về `True` nếu hai cạnh bằng nhau, ngược lại `False`.

Ví dụ:

```python
h = HinhChuNhat(3, 4)
h.dien_tich()        # 12
h.chu_vi()           # 14
h.la_hinh_vuong()    # False
```
''',
             starter=r'''
class HinhChuNhat:
    """Hình chữ nhật có chiều rộng `rong` và chiều cao `cao`."""

    def __init__(self, rong, cao):
        # Lưu hai thuộc tính rong và cao vào đối tượng
        pass

    def dien_tich(self):
        """Trả về diện tích hình chữ nhật."""
        pass

    def chu_vi(self):
        """Trả về chu vi hình chữ nhật."""
        pass

    def la_hinh_vuong(self):
        """Trả về True nếu là hình vuông, ngược lại False."""
        pass
''',
             solution=r'''
class HinhChuNhat:
    """Hình chữ nhật có chiều rộng `rong` và chiều cao `cao`."""

    def __init__(self, rong, cao):
        self.rong = rong
        self.cao = cao

    def dien_tich(self):
        """Trả về diện tích hình chữ nhật."""
        return self.rong * self.cao

    def chu_vi(self):
        """Trả về chu vi hình chữ nhật."""
        return 2 * (self.rong + self.cao)

    def la_hinh_vuong(self):
        """Trả về True nếu là hình vuông, ngược lại False."""
        return self.rong == self.cao
''',
             hints=["Trong `__init__`, lưu tham số vào đối tượng: `self.rong = rong` và `self.cao = cao`.",
                    "Trong các phương thức khác, đọc lại thuộc tính qua `self`, ví dụ `self.rong * self.cao`.",
                    "Nhớ `return` kết quả. `la_hinh_vuong` có thể trả thẳng biểu thức so sánh `self.rong == self.cao`."],
             tests=[dict(setup="h = HinhChuNhat(3, 4)", call="h.dien_tich()", expect="12"),
                    dict(setup="h = HinhChuNhat(3, 4)", call="h.chu_vi()", expect="14"),
                    dict(setup="h = HinhChuNhat(3, 4)", call="h.la_hinh_vuong()", expect="False"),
                    dict(setup="h = HinhChuNhat(5, 5)", call="h.la_hinh_vuong()", expect="True"),
                    dict(setup="h = HinhChuNhat(3, 4)", call="(h.rong, h.cao)", expect="(3, 4)"),
                    dict(setup="h = HinhChuNhat(2.5, 4)", call="h.dien_tich()", expect="10.0"),
                    dict(setup="h = HinhChuNhat(3, 4)\nh.rong = 10", call="h.dien_tich()", expect="40")]),
        dict(id="d18-e02", topic="oop", level=2, mode="function",
             title="Giỏ hàng",
             recap=r'''
Đối tượng **giữ trạng thái** giữa các lời gọi phương thức: phương thức này sửa thuộc tính, phương
thức khác đọc lại. Thuộc tính là list phải được tạo trong `__init__` (`self.ds = []`) để mỗi đối
tượng có list riêng.

`__str__(self)` trả về chuỗi dành cho người dùng; `print(obj)` và `str(obj)` dùng chuỗi đó.
''',
             example=r'''
Một cuốn sổ ghi chú: thêm ghi chú, đếm, và in tóm tắt:

```python
class SoTay:
    def __init__(self):
        self.ghi_chu = []                     # mỗi sổ có list riêng

    def them(self, noi_dung):
        self.ghi_chu.append(noi_dung)         # thay đổi trạng thái, không trả về gì

    def so_ghi_chu(self):
        return len(self.ghi_chu)              # đọc trạng thái

    def __str__(self):
        return "Sổ tay: " + str(self.so_ghi_chu()) + " ghi chú"

s = SoTay()
s.them("Ôn Bài 10")
print(s)                                      # Sổ tay: 1 ghi chú
```

Chú ý `__str__` gọi lại phương thức khác của chính đối tượng bằng `self.so_ghi_chu()`.
''',
             statement=r'''
Định nghĩa lớp `GioHang` mô phỏng giỏ hàng của một hiệu sách:

- `GioHang()` tạo một giỏ hàng rỗng.
- `them(ten, don_gia, so_luong)` thêm một mặt hàng vào giỏ (không trả về gì).
- `so_mon()` trả về tổng **số lượng** của mọi mặt hàng trong giỏ.
- `tong_tien()` trả về tổng tiền, tức tổng của `don_gia * so_luong`.
- `__str__` trả về chuỗi dạng `Giỏ hàng: <số món> món, tổng <tổng tiền> đồng`.

Ví dụ:

```python
g = GioHang()
g.them("Bút", 5000, 3)
g.them("Vở", 12000, 2)
g.so_mon()       # 5
g.tong_tien()    # 39000
print(g)         # Giỏ hàng: 5 món, tổng 39000 đồng
```

Mỗi giỏ hàng phải có dữ liệu riêng: thêm hàng vào giỏ này không làm thay đổi giỏ khác.
''',
             starter=r'''
class GioHang:
    """Giỏ hàng gồm nhiều mặt hàng, mỗi mặt hàng có tên, đơn giá và số lượng."""

    def __init__(self):
        # Tạo thuộc tính lưu các mặt hàng (ban đầu rỗng)
        pass

    def them(self, ten, don_gia, so_luong):
        """Thêm một mặt hàng vào giỏ."""
        pass

    def so_mon(self):
        """Trả về tổng số lượng của mọi mặt hàng."""
        pass

    def tong_tien(self):
        """Trả về tổng tiền của giỏ hàng."""
        pass

    def __str__(self):
        pass
''',
             solution=r'''
class GioHang:
    """Giỏ hàng gồm nhiều mặt hàng, mỗi mặt hàng có tên, đơn giá và số lượng."""

    def __init__(self):
        self.cac_mon = []               # mỗi phần tử là tuple (ten, don_gia, so_luong)

    def them(self, ten, don_gia, so_luong):
        """Thêm một mặt hàng vào giỏ."""
        self.cac_mon.append((ten, don_gia, so_luong))

    def so_mon(self):
        """Trả về tổng số lượng của mọi mặt hàng."""
        tong = 0
        for ten, don_gia, so_luong in self.cac_mon:
            tong += so_luong
        return tong

    def tong_tien(self):
        """Trả về tổng tiền của giỏ hàng."""
        tong = 0
        for ten, don_gia, so_luong in self.cac_mon:
            tong += don_gia * so_luong
        return tong

    def __str__(self):
        return ("Giỏ hàng: " + str(self.so_mon()) + " món, tổng "
                + str(self.tong_tien()) + " đồng")
''',
             hints=["Trong `__init__`, tạo một list rỗng thuộc về đối tượng: `self.cac_mon = []`. Phương thức `them` chỉ cần `append` một tuple `(ten, don_gia, so_luong)`.",
                    "`so_mon` và `tong_tien` là mẫu tích luỹ: duyệt `self.cac_mon` và cộng dồn.",
                    "`__str__` phải `return` chuỗi. Có thể gọi lại phương thức khác của chính đối tượng: `str(self.so_mon())`, `str(self.tong_tien())`."],
             tests=[dict(setup="g = GioHang()", call="g.tong_tien()", expect="0"),
                    dict(setup="g = GioHang()", call="g.so_mon()", expect="0"),
                    dict(setup="g = GioHang()\ng.them('Bút', 5000, 3)\ng.them('Vở', 12000, 2)",
                         call="g.tong_tien()", expect="39000"),
                    dict(setup="g = GioHang()\ng.them('Bút', 5000, 3)\ng.them('Vở', 12000, 2)",
                         call="g.so_mon()", expect="5"),
                    dict(setup="g = GioHang()\ng.them('Bút', 5000, 3)\ng.them('Vở', 12000, 2)",
                         call="str(g)", expect="'Giỏ hàng: 5 món, tổng 39000 đồng'"),
                    dict(setup="g = GioHang()", call="str(g)", expect="'Giỏ hàng: 0 món, tổng 0 đồng'"),
                    dict(setup="g1 = GioHang()\ng2 = GioHang()\ng1.them('Bút', 5000, 1)",
                         call="(g1.tong_tien(), g2.tong_tien())", expect="(5000, 0)"),
                    dict(setup="g = GioHang()", call="g.them('Bút', 5000, 1)", expect="None")]),
        dict(id="d18-e03", topic="oop", level=3, mode="function",
             title="Điểm trên mặt phẳng",
             recap=r'''
`__repr__` trả về chuỗi cho **lập trình viên** (hiện khi gõ tên đối tượng trong chế độ tương tác,
khi in một list chứa đối tượng); `__str__` trả về chuỗi cho **người dùng** (`print`, `str`). Cả hai
phải `return` một chuỗi, nên số phải đổi bằng `str(...)` trước khi nối.

Phương thức có thể nhận một đối tượng khác cùng lớp làm tham số và đọc thuộc tính của nó:
`other.x`.
''',
             example=r'''
Lớp thời gian có hai kiểu hiển thị và một phương thức làm việc với đối tượng khác:

```python
class ThoiGian:
    def __init__(self, gio, phut):
        self.gio = gio
        self.phut = phut

    def __repr__(self):
        return "ThoiGian(" + str(self.gio) + ", " + str(self.phut) + ")"

    def __str__(self):
        return str(self.gio) + "h" + str(self.phut)

    def chenh_lech(self, other):
        """Số phút chênh lệch giữa hai thời điểm."""
        return abs((self.gio * 60 + self.phut) - (other.gio * 60 + other.phut))

a = ThoiGian(8, 30)
print(a, repr(a), a.chenh_lech(ThoiGian(9, 0)))   # 8h30 ThoiGian(8, 30) 30
```
''',
             statement=r'''
Định nghĩa lớp `Diem` biểu diễn một điểm trên mặt phẳng tọa độ:

- `Diem(x, y)` tạo điểm có thuộc tính `x`, `y`.
- `__repr__` trả về chuỗi dạng `Diem(1, 2)`; `__str__` trả về chuỗi dạng `(1, 2)`.
- `khoang_cach(other)` trả về khoảng cách từ điểm này tới điểm `other`, tính theo công thức
  căn bậc hai của `(x1 - x2)² + (y1 - y2)²`.
- `tinh_tien(dx, dy)` dời điểm **tại chỗ**: cộng `dx` vào `x` và `dy` vào `y`, không trả về gì.

Ngoài lớp, viết thêm hàm `diem_gan_nhat(ds, goc)` nhận một list `ds` (không rỗng) các đối tượng
`Diem` và một điểm `goc`, trả về **chính đối tượng** trong `ds` gần `goc` nhất. Nếu có nhiều điểm
cùng gần nhất, trả về điểm đứng trước trong `ds`.

Ví dụ:

```python
p = Diem(0, 0)
p.khoang_cach(Diem(3, 4))    # 5.0
print(p)                     # (0, 0)
print([p, Diem(1, 2)])       # [Diem(0, 0), Diem(1, 2)]
diem_gan_nhat([Diem(5, 5), Diem(1, 1)], Diem(0, 0))    # Diem(1, 1)
```
''',
             starter=r'''
class Diem:
    """Một điểm trên mặt phẳng với hai thuộc tính x và y."""

    def __init__(self, x, y):
        pass

    def __repr__(self):
        pass

    def __str__(self):
        pass

    def khoang_cach(self, other):
        """Trả về khoảng cách từ điểm này tới điểm other."""
        pass

    def tinh_tien(self, dx, dy):
        """Dời điểm tại chỗ: x tăng dx, y tăng dy."""
        pass


def diem_gan_nhat(ds, goc):
    """Trả về đối tượng Diem trong ds (không rỗng) gần điểm goc nhất."""
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
class Diem:
    """Một điểm trên mặt phẳng với hai thuộc tính x và y."""

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return "Diem(" + str(self.x) + ", " + str(self.y) + ")"

    def __str__(self):
        return "(" + str(self.x) + ", " + str(self.y) + ")"

    def khoang_cach(self, other):
        """Trả về khoảng cách từ điểm này tới điểm other."""
        dx = self.x - other.x
        dy = self.y - other.y
        return (dx ** 2 + dy ** 2) ** 0.5

    def tinh_tien(self, dx, dy):
        """Dời điểm tại chỗ: x tăng dx, y tăng dy."""
        self.x += dx
        self.y += dy


def diem_gan_nhat(ds, goc):
    """Trả về đối tượng Diem trong ds (không rỗng) gần điểm goc nhất."""
    gan_nhat = ds[0]
    for d in ds:
        # Chỉ thay khi gần HƠN HẲN, nên điểm đứng trước được giữ khi bằng nhau
        if d.khoang_cach(goc) < gan_nhat.khoang_cach(goc):
            gan_nhat = d
    return gan_nhat
''',
             hints=["`__repr__` và `__str__` đều `return` chuỗi; ghép bằng `+` và nhớ `str(self.x)`.",
                    "Trong `khoang_cach`, `other` cũng là một `Diem` nên đọc được `other.x`, `other.y`. Căn bậc hai viết là `** 0.5`.",
                    "`diem_gan_nhat` là mẫu tìm nhỏ nhất: giữ một biến `gan_nhat = ds[0]`, duyệt `ds`, thay khi `d.khoang_cach(goc) < gan_nhat.khoang_cach(goc)`."],
             tests=[dict(call="repr(Diem(1, 2))", expect="'Diem(1, 2)'"),
                    dict(call="str(Diem(1, 2))", expect="'(1, 2)'"),
                    dict(call="str([Diem(0, 0), Diem(-1, 2)])", expect="'[Diem(0, 0), Diem(-1, 2)]'"),
                    dict(call="Diem(0, 0).khoang_cach(Diem(3, 4))", expect="5.0"),
                    dict(call="Diem(1, 1).khoang_cach(Diem(1, 1))", expect="0.0"),
                    dict(setup="p = Diem(1, 2)\np.tinh_tien(2, -5)", call="(p.x, p.y)", expect="(3, -3)"),
                    dict(setup="ds = [Diem(5, 5), Diem(1, 1), Diem(-1, -1)]",
                         call="repr(diem_gan_nhat(ds, Diem(0, 0)))", expect="'Diem(1, 1)'"),
                    dict(setup="ds = [Diem(3, 4), Diem(10, 10)]",
                         call="diem_gan_nhat(ds, Diem(9, 9)) is ds[1]", expect="True",
                         label="diem_gan_nhat trả về chính đối tượng trong ds (không tạo điểm mới)")]),
    ],
)
