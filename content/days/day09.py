DAY = dict(
    day=9,
    theory=[
        dict(h="Tuple là gì?", md=r'''
List ở ngày 8 là một dãy sửa được: thêm, xoá, gán lại phần tử. Nhưng có những dữ liệu **không nên
bị sửa**: toạ độ một điểm, một màu RGB, một bản ghi gồm tên, tuổi, ngành. **Tuple** dành cho loại
dữ liệu đó. Nó là một dãy **có thứ tự** giống list, nhưng **bất biến** (immutable): tạo xong thì
không đổi được nữa. Tuple viết trong `( )` và có thể trộn kiểu.

```python
hanoi = (21.0278, 105.8342)     # (vĩ độ, kinh độ)
rgb = (255, 200, 0)
info = ("An", 20, "CS")
mot = (5,)                      # tuple MỘT phần tử: bắt buộc có dấu phẩy
so = (5)                        # không có dấu phẩy: đây chỉ là số nguyên 5
tu_list = tuple([1, 2, 3])      # đổi list thành tuple: (1, 2, 3)
```

Thứ tạo nên tuple là **dấu phẩy**, không phải cặp ngoặc. Ngoặc tròn còn dùng để nhóm phép tính như
`(2 + 3) * 4`, nên Python hiểu `(5)` là số 5 đặt trong ngoặc. Muốn có tuple một phần tử phải viết
`(5,)`.

Đọc tuple giống hệt list: chỉ số, slicing, `len`, `in`, vòng `for`.

```python
t = (3, 4, 5)
print(t[0], t[-1])       # 3 5
print(t[1:3])            # (4, 5)   cắt tuple thì được tuple
print(len(t), 4 in t)    # 3 True
```

Khác biệt nằm ở mọi thao tác **sửa**:

> ⚠️ Không gán được phần tử: `t[0] = 10` gây `TypeError`. Tuple cũng không có `append`, `remove`, `sort`.

"Bất biến" nói về bản thân tuple, không nói về tên biến. Lệnh `t = (9, 9)` vẫn hợp lệ: nó không
sửa tuple cũ mà cho tên `t` trỏ sang một tuple khác.
'''),
        dict(h="Gán nhiều biến (unpacking) và hoán đổi", md=r'''
Tuple gói nhiều giá trị lại thành một. **Unpacking** (mở gói) làm việc ngược lại: lấy từng phần tử
ra và gán vào từng biến chỉ bằng một lệnh. Python ghép **theo vị trí**: biến thứ nhất nhận phần tử
thứ nhất, biến thứ hai nhận phần tử thứ hai.

```python
point = (3, 4)
x, y = point                    # x = 3, y = 4
ten, tuoi, nganh = ("An", 20, "CS")

a, b = 1, 2
a, b = b, a                     # hoán đổi: a = 2, b = 1
```

Dòng `x, y = point` thay cho hai dòng `x = point[0]` và `y = point[1]`, và tên biến cho biết ngay
mỗi số là gì.

Lệnh hoán đổi `a, b = b, a` chạy theo hai bước:

1. Python tính **toàn bộ vế phải trước**: với `a = 1`, `b = 2` thì `b, a` tạo ra tuple `(2, 1)`.
2. Sau đó mới mở tuple này vào vế trái: `a` nhận 2, `b` nhận 1.

Hai giá trị cũ đã được cất trong tuple ở bước 1 nên không cần biến tạm. Viết thành hai lệnh riêng
`a = b` rồi `b = a` thì sai: sau lệnh đầu, giá trị cũ của `a` đã mất, nên cả hai biến cùng bằng 2.

> ⚠️ Số biến phải khớp số phần tử: `x, y = (1, 2, 3)` gây `ValueError`.
'''),
        dict(h="Hàm trả về nhiều giá trị", md=r'''
Một hàm chỉ trả về được **một** giá trị. Khi cần đưa ra hai kết quả cùng lúc (tổng và trung bình,
thương và số dư), ta gói chúng vào một tuple. Lệnh `return a, b` làm đúng việc đó: dấu phẩy tạo ra
tuple `(a, b)` và hàm trả về **một** tuple ấy.

```python
def stats(xs):
    total = sum(xs)
    avg = total / len(xs)
    return total, avg           # giống return (total, avg)

kq = stats([10, 20, 30])        # kq = (60, 20.0)
s, a = stats([10, 20, 30])      # s = 60, a = 20.0
print(kq[1], a)                 # 20.0 20.0
```

Nơi gọi có hai cách nhận:

| Cách nhận | Kết quả | Lấy trung bình bằng |
|---|---|---|
| `kq = stats(...)` | `kq` là cả tuple `(60, 20.0)` | `kq[1]` |
| `s, a = stats(...)` | Tuple được mở ra ngay: `s = 60`, `a = 20.0` | `a` |

Cách thứ hai dùng nhiều hơn vì mỗi kết quả có tên riêng. Nó chính là unpacking ở mục trước, nên số
biến bên trái phải bằng số giá trị hàm trả về, nếu không sẽ gặp `ValueError`.

Thứ tự cũng quan trọng: hàm trả về `total, avg` thì biến đầu nhận tổng, biến sau nhận trung bình.
Viết `a, s = stats(...)` không gây lỗi nhưng hai tên bị gán ngược.
'''),
        dict(h="enumerate và vòng for trên các tuple", md=r'''
Ở ngày 5 bạn đã viết vòng lặp có hai biến với `enumerate`. Giờ có thể hiểu vì sao viết được như
vậy: `enumerate(ds)` sinh ra các **tuple** `(chỉ số, phần tử)`, và ở mỗi lượt lặp vòng `for` mở
tuple đó vào hai biến.

```python
names = ["An", "Bình", "Chi"]
for index, name in enumerate(names):
    print(index, name)          # 0 An, rồi 1 Bình, rồi 2 Chi

print(list(enumerate(names, start=1)))
# [(1, 'An'), (2, 'Bình'), (3, 'Chi')]
```

Ở lượt đầu, vòng lặp nhận tuple `(0, 'An')` và làm đúng việc của lệnh `index, name = (0, 'An')`.
Nếu chỉ viết một biến, `for cap in enumerate(names)`, thì `cap` là cả tuple.

Cách mở này không riêng gì `enumerate`, nó dùng được với mọi list chứa tuple:

```python
bang_diem = [("An", 9.0), ("Bình", 8.5)]
for ten, diem in bang_diem:
    print(ten, diem)
```

| Lượt | Phần tử lấy ra | `ten` | `diem` |
|---|---|---|---|
| 1 | `("An", 9.0)` | `"An"` | `9.0` |
| 2 | `("Bình", 8.5)` | `"Bình"` | `8.5` |

Vòng lặp trên tương đương với lấy cả tuple bằng `for sv in bang_diem` rồi dùng `sv[0]`, `sv[1]`,
nhưng dễ đọc hơn vì mỗi giá trị có tên.

> ⚠️ Số biến sau `for` phải bằng số phần tử của **mỗi** tuple. List gồm các tuple ba phần tử mà chỉ
> viết hai biến thì gặp `ValueError` ngay lượt đầu.
'''),
        dict(h="Tuple hay list?", md=r'''
Cả hai đều là dãy có thứ tự và đọc theo chỉ số như nhau. Chọn loại nào là tuỳ câu trả lời cho một
câu hỏi: dữ liệu này **có cần thay đổi không**?

| | Tuple | List |
|---|---|---|
| Cú pháp | `( )` | `[ ]` |
| Thay đổi | Immutable (không đổi) | Mutable (có thể đổi) |
| Kích thước | Cố định | Thay đổi |
| Ứng dụng | Dữ liệu cố định: toạ độ, màu RGB, một bản ghi | Dữ liệu linh hoạt: danh sách điểm, hàng đợi |
| Ví dụ | `(1, 2, 3)` | `[1, 2, 3]` |

Dùng tuple khi dữ liệu là một "gói" có số phần tử cố định, mỗi vị trí mang một ý nghĩa riêng và
không muốn bị sửa nhầm: toạ độ GPS luôn gồm đúng hai số, vị trí 0 là vĩ độ, vị trí 1 là kinh độ.
Dùng list khi dữ liệu là nhiều thứ **cùng loại** và số lượng còn thay đổi, như danh sách điểm sẽ
được thêm bớt.

Hai loại hay đi cùng nhau: `[("An", 9.0), ("Bình", 8.5)]` là một list chứa các tuple. Danh sách thì
thêm bớt sinh viên được, còn mỗi bản ghi thì cố định.

Tuple còn làm được **key của dictionary** (học ở ngày 10), list thì không.

Muốn "sửa" tuple thì phải **tạo tuple mới** rồi gán lại cho tên cũ:

```python
t = (1, 2, 3)
t = t + (6,)                 # tuple mới (1, 2, 3, 6); tuple cũ không bị sửa
print(t)                     # (1, 2, 3, 6)
print(sorted((3, 1, 2)))     # [1, 2, 3]   sorted nhận tuple nhưng trả về LIST
```
'''),
        dict(h="List comprehension", md=r'''
Với mẫu tích luỹ, ta hay tạo một list mới từ một dãy có sẵn: tạo list rỗng, lặp, kiểm tra điều
kiện, `append`. Việc này phổ biến đến mức Python có cách viết gọn trong một dòng, gọi là
**list comprehension**:

```text
[biểu_thức for biến in dãy if điều_kiện]
```

Ba phần của nó ứng với ba dòng của cách viết dài:

```python
# Cách dài
squares = []
for x in range(10):
    if x % 2 == 0:
        squares.append(x ** 2)

# Cách gọn (ví dụ trong slide Bài 3)
squares = [x ** 2 for x in range(10) if x % 2 == 0]    # [0, 4, 16, 36, 64]
```

| Phần | Trong ví dụ | Vai trò |
|---|---|---|
| `for biến in dãy` | `for x in range(10)` | Lấy lần lượt từng phần tử |
| `if điều_kiện` | `if x % 2 == 0` | **Lọc**: chỉ giữ phần tử thoả điều kiện (tuỳ chọn) |
| `biểu_thức` | `x ** 2` | Giá trị được đưa vào list mới |

Cách đọc không theo thứ tự viết: `for` trước, `if` sau, cuối cùng mới tới biểu thức đứng đầu. Ví dụ
trên đọc là "lấy từng `x` từ 0 đến 9, giữ lại `x` chẵn, đưa `x ** 2` vào list".

Bỏ phần `if` thì mọi phần tử đều được giữ. Biểu thức có thể là chính biến đó nếu chỉ muốn lọc:

```python
diem = [4.5, 8.0, 6.5, 3.0]
dat = [d for d in diem if d >= 5]              # [8.0, 6.5]      chỉ lọc
hoa = [t.upper() for t in ["an", "chi"]]       # ['AN', 'CHI']   chỉ biến đổi
gioi = [ten for ten, d in [("An", 9), ("Bình", 4)] if d >= 8]    # ['An']   mở tuple như vòng for
```

> ⚠️ List comprehension luôn **tạo list mới**, list gốc không đổi. Viết riêng một dòng
> `[x * 2 for x in ds]` mà không gán kết quả cho biến nào thì list mới bị bỏ đi.
'''),
    ],
    pitfalls=[
        r'''`(5)` là số nguyên 5; tuple một phần tử phải viết `(5,)` với dấu phẩy.''',
        r'''Tuple bất biến: `t[0] = 10` gây `TypeError`. Muốn giá trị khác thì tạo tuple mới.''',
        r'''Mở tuple phải đủ số biến: `x, y = (1, 2, 3)` gây `ValueError`.''',
        r'''`return a, b` trả về **một** tuple gồm hai phần tử. Nếu viết `kq = f()` thì `kq` là tuple, phải `kq[0]`, `kq[1]` hoặc mở bằng `a, b = f()`.''',
        r'''Tuple bất biến nhưng nếu nó chứa một list thì list bên trong vẫn sửa được: `t = (1, [2, 3])` rồi `t[1].append(4)` là hợp lệ.''',
        r'''Trong list comprehension, điều kiện lọc đứng **sau** `for`: `[x for x in ds if x > 0]`. Viết `[x if x > 0 for x in ds]` là lỗi cú pháp.''',
        r'''`sorted(t)` với `t` là tuple trả về **list**, không phải tuple. Còn `t.sort()` không tồn tại.''',
    ],
    quiz=[
        dict(id="d09-q01", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
t = (3, 4, 5)
print(t[0], t[1:3], len(t), 4 in t)
''',
             options=["3 (4, 5) 3 True", "3 [4, 5] 3 True", "4 (5,) 3 True", "3 (4, 5) 2 True"],
             answer=0, verify="stdout",
             explain=r'''Tuple dùng chỉ số, slicing, `len`, `in` giống list. Cắt một tuple thì kết quả vẫn là tuple `(4, 5)`, không phải list.'''),
        dict(id="d09-q02", topic="list", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
t = (3, 4, 5)
t[0] = 10
print(t)
''',
             options=["Lỗi TypeError", "In ra: (10, 4, 5)", "In ra: [10, 4, 5]", "Lỗi IndexError"],
             answer=0, verify="error:TypeError",
             explain=r'''Tuple là bất biến nên không hỗ trợ gán phần tử; Python ném `TypeError`. Chỉ số `0` hợp lệ nên không phải `IndexError`.'''),
        dict(id="d09-q03", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
a = (5)
b = (5,)
print(type(a).__name__, type(b).__name__, len(b))
''',
             options=["int tuple 1", "tuple tuple 1", "int tuple 2", "tuple int 1"], answer=0, verify="stdout",
             explain=r'''Cặp ngoặc không tạo ra tuple, dấu phẩy mới tạo. `(5)` chỉ là số 5 đặt trong ngoặc, còn `(5,)` là tuple có một phần tử.'''),
        dict(id="d09-q04", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
point = (3, 4)
x, y = point
x, y = y, x
print(x, y, point)
''',
             options=["4 3 (3, 4)", "3 4 (3, 4)", "4 3 (4, 3)", "4 4 (3, 4)"], answer=0, verify="stdout",
             explain=r'''Mở tuple cho `x = 3`, `y = 4`; lệnh `x, y = y, x` hoán đổi hai biến. Tuple `point` không liên quan tới việc hoán đổi nên vẫn là `(3, 4)`.'''),
        dict(id="d09-q05", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def stats(xs):
    total = sum(xs)
    avg = total / len(xs)
    return total, avg

kq = stats([10, 20, 30])
s, a = kq
print(type(kq).__name__, s, a)
''',
             options=["tuple 60 20.0", "list 60 20.0", "tuple 60 20", "int 60 20.0"], answer=0, verify="stdout",
             explain=r'''`return total, avg` trả về một tuple `(60, 20.0)`. Mở ra được `s = 60` và `a = 20.0` (phép `/` luôn cho `float`).'''),
        dict(id="d09-q06", topic="list", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
x, y = (1, 2, 3)
print(x, y)
''',
             options=["Lỗi ValueError", "In ra: 1 2", "In ra: 1 (2, 3)", "Lỗi TypeError"], answer=0,
             verify="error:ValueError",
             explain=r'''Vế phải có 3 phần tử nhưng vế trái chỉ có 2 biến. Python không tự bỏ bớt hay gom phần thừa mà ném `ValueError: too many values to unpack`.'''),
        dict(id="d09-q07", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
names = ["An", "Bình", "Chi"]
pairs = list(enumerate(names, start=1))
print(pairs[0], len(pairs))
''',
             options=["(1, 'An') 3", "(0, 'An') 3", "[1, 'An'] 3", "(1, 'An') 2"], answer=0, verify="stdout",
             explain=r'''`enumerate` sinh ra các tuple `(chỉ số, phần tử)`. Có `start=1` nên chỉ số bắt đầu từ 1. Ba tên cho ba cặp.'''),
        dict(id="d09-q08", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
squares = [x ** 2 for x in range(6) if x % 2 == 0]
print(squares)
''',
             options=["[0, 4, 16]", "[0, 4, 16, 36]", "[1, 9, 25]", "[0, 2, 4]"], answer=0, verify="stdout",
             explain=r'''`range(6)` là 0 đến 5. Lọc số chẵn còn 0, 2, 4, rồi bình phương thành `[0, 4, 16]`. Số 6 không thuộc `range(6)` nên không có 36.'''),
        dict(id="d09-q09", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
diem = [4.5, 8.0, 6.5, 3.0, 9.0]
dat = [d for d in diem if d >= 5]
print(len(dat), dat[0], len(diem))
''',
             options=["3 8.0 5", "3 8.0 3", "2 8.0 5", "3 4.5 5"], answer=0, verify="stdout",
             explain=r'''Có 3 điểm từ 5 trở lên: `8.0`, `6.5`, `9.0`, giữ đúng thứ tự cũ. Comprehension tạo list mới nên `diem` vẫn đủ 5 phần tử.'''),
        dict(id="d09-q10", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
ten = ["an", "binh", "chi"]
print([t.upper() for t in ten if len(t) > 2])
''',
             options=["['BINH', 'CHI']", "['AN', 'BINH', 'CHI']", "['binh', 'chi']", "['BINH']"],
             answer=0, verify="stdout",
             explain=r'''Điều kiện `len(t) > 2` loại `"an"` (dài 2). Hai chuỗi còn lại được biến đổi bằng `t.upper()`.'''),
        dict(id="d09-q11", topic="list", type="concept",
             q="Đây là câu hỏi trong slide Bài 8: vì sao nên dùng tuple cho toạ độ `(21.0278, 105.8342)` thay vì list?",
             options=["Vì toạ độ là một gói cố định gồm đúng hai giá trị, không nên bị sửa hay thêm bớt",
                      "Vì tuple chứa được số thực còn list thì không",
                      "Vì tuple truy cập bằng key nên tra cứu nhanh hơn list",
                      "Vì list không cho phép truy cập phần tử bằng chỉ số"], answer=0,
             explain=r'''Theo slide, tuple hợp với dữ liệu cố định kích thước và không muốn bị sửa. Cả tuple và list đều chứa được mọi kiểu và đều truy cập bằng chỉ số; truy cập bằng key là của dictionary.'''),
        dict(id="d09-q12", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
t = (1, [2, 3])
t[1].append(4)
print(t, len(t))
''',
             options=["(1, [2, 3, 4]) 2", "Lỗi TypeError", "(1, [2, 3]) 2", "(1, [2, 3, 4]) 3"], answer=0, verify="stdout",
             explain=r'''Tuple chỉ cấm gán lại phần tử của chính nó (như `t[1] = ...`). Ở đây `t[1]` vẫn là cùng một list, và list thì sửa được, nên list bên trong có thêm `4`. Tuple vẫn có 2 phần tử.'''),
        dict(id="d09-q13", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
t = (3, 1, 2)
s = sorted(t)
print(s, t, t + (4,))
''',
             options=["[1, 2, 3] (3, 1, 2) (3, 1, 2, 4)",
                      "(1, 2, 3) (3, 1, 2) (3, 1, 2, 4)",
                      "[1, 2, 3] (1, 2, 3) (1, 2, 3, 4)",
                      "[1, 2, 3] (3, 1, 2) (3, 1, 2, (4,))"], answer=0, verify="stdout",
             explain=r'''`sorted` luôn trả về một **list** mới và không đổi `t`. Phép `+` nối hai tuple thành tuple mới `(3, 1, 2, 4)`.'''),
        dict(id="d09-q14", topic="list", type="fill",
             q="Cần list `kq` gồm **bình phương của các số lẻ** trong list `ds`. Biểu thức nào đúng?",
             options=["`[x ** 2 for x in ds if x % 2 == 1]`",
                      "`[x ** 2 if x % 2 == 1 for x in ds]`",
                      "`[for x in ds if x % 2 == 1: x ** 2]`",
                      "`[x for x in ds if x ** 2 % 2 == 1]`"], answer=0,
             check=r'''
ds = [1, 2, 3, 4, 5]
assert [x ** 2 for x in ds if x % 2 == 1] == [1, 9, 25]
assert [x for x in ds if x ** 2 % 2 == 1] == [1, 3, 5]
print("`[x ** 2 for x in ds if x % 2 == 1]`")
''',
             explain=r'''Khuôn mẫu là `[biểu_thức for biến in dãy if điều_kiện]`. Phương án hai và ba sai cú pháp. Phương án cuối lọc đúng số lẻ nhưng lại giữ nguyên `x` chứ không bình phương.'''),
        dict(id="d09-q15", topic="list", type="concept",
             q="Phát biểu nào **đúng** khi so sánh tuple với list?",
             options=["Cả hai đều có thứ tự và truy cập bằng chỉ số, nhưng chỉ list thay đổi được sau khi tạo",
                      "Tuple không có thứ tự nên không dùng được chỉ số",
                      "List không được chứa phần tử trùng nhau, còn tuple thì được",
                      "Tuple đổi kích thước được bằng `append`, còn list thì không"], answer=0,
             explain=r'''Bảng so sánh của slide: tuple và list cùng có thứ tự, cùng cho phép trùng lặp, cùng truy cập bằng chỉ số. Khác biệt chính là tuple bất biến, kích thước cố định.'''),
        dict(id="d09-q16", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
ds = [("An", 9.0), ("Bình", 8.5), ("Chi", 8.8)]
tong = 0
for ten, diem in ds:
    tong += diem
print(ten, round(tong / len(ds), 2))
''',
             options=["Chi 8.77", "An 8.77", "Chi 26.3", "Chi 8.76"], answer=0, verify="stdout",
             explain=r'''Mỗi vòng lặp mở một tuple ra `ten`, `diem`. Sau vòng lặp, `ten` giữ giá trị của lần lặp cuối là `"Chi"`. Tổng `26.3` chia 3 được `8.766...`, làm tròn 2 chữ số là `8.77`.'''),
    ],
    exercises=[
        dict(id="d09-e01", topic="list", level=1, mode="function",
             title="Thống kê nhanh: nhỏ nhất, lớn nhất, trung bình",
             recap=r'''
Hàm trả về nhiều giá trị bằng cách viết `return a, b, c`: Python gói chúng thành **một tuple**
`(a, b, c)`. Bên gọi có thể mở gói (unpacking): `x, y, z = ham(...)`, số biến phải bằng số phần tử.

`min`, `max`, `sum`, `len` dùng trực tiếp trên list số. Phép `/` luôn cho `float`.
''',
             example=r'''
Trả về tổng và số phần tử dương của một list:

```python
def tong_va_so_duong(ds):
    so_duong = len([x for x in ds if x > 0])
    return sum(ds), so_duong          # một tuple gồm hai phần tử

t, d = tong_va_so_duong([3, -1, 4])   # unpacking
print(t, d)                           # 6 2
print(tong_va_so_duong([]))           # (0, 0)
```

Bài dưới đây trả về ba giá trị theo đúng cách này.
''',
             statement=r'''
Viết hàm `thong_ke(ds)` nhận một list số **không rỗng** và trả về một tuple gồm ba giá trị theo
đúng thứ tự: `(nhỏ nhất, lớn nhất, trung bình cộng)`.

Ví dụ:

```python
print(thong_ke([10, 20, 30]))      # (10, 30, 20.0)
nho, lon, tb = thong_ke([7.5, 9.0, 6.0, 8.5])
print(nho, lon, tb)                # 6.0 9.0 7.75
```
''',
             starter=r'''
def thong_ke(ds):
    """Trả về (nhỏ nhất, lớn nhất, trung bình cộng) của ds.

    Tham số:
        ds (list): danh sách số, không rỗng.
    Trả về:
        tuple: ba phần tử (min, max, trung bình).
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def thong_ke(ds):
    """Trả về (nhỏ nhất, lớn nhất, trung bình cộng) của ds."""
    trung_binh = sum(ds) / len(ds)
    return min(ds), max(ds), trung_binh     # ba giá trị được gói thành một tuple
''',
             hints=[r'''Các hàm dựng sẵn `min`, `max`, `sum`, `len` làm việc trực tiếp trên list.''',
                    r'''Trả về nhiều giá trị bằng cách viết chúng cách nhau dấu phẩy sau `return`; Python tự gói thành tuple.''',
                    r'''`return min(ds), max(ds), sum(ds) / len(ds)`: chú ý đúng thứ tự mà đề yêu cầu.'''],
             tests=[dict(call="thong_ke([10, 20, 30])", expect="(10, 30, 20.0)"),
                    dict(call="thong_ke([5])", expect="(5, 5, 5.0)"),
                    dict(call="thong_ke([7.5, 9.0, 6.0, 8.5])", expect="(6.0, 9.0, 7.75)"),
                    dict(call="thong_ke([-3, 0, 3])", expect="(-3, 3, 0.0)"),
                    dict(call="thong_ke([2, 2, 2, 2])", expect="(2, 2, 2.0)"),
                    dict(call="type(thong_ke([1, 2])).__name__", expect="'tuple'")]),
        dict(id="d09-e02", topic="list", level=2, mode="function",
             title="Lọc sinh viên đạt bằng list comprehension",
             recap=r'''
List comprehension tạo list mới trong một dòng theo khuôn
`[biểu_thức for biến in dãy if điều_kiện]`. Phần `if` không bắt buộc; nó giữ lại những phần tử
thoả điều kiện.

Khi mỗi phần tử là tuple, có thể mở gói ngay trong `for`: `for a, b in ds_tuple`.
''',
             example=r'''
Lấy tên các sản phẩm giá dưới 50 từ list các tuple `(tên, giá)`:

```python
hang = [("Bút", 5), ("Sách", 80), ("Vở", 12)]
re = [ten for ten, gia in hang if gia < 50]
print(re)          # ['Bút', 'Vở']
```

Tương đương với vòng lặp: tạo `re = []`, duyệt `for ten, gia in hang:`, nếu `gia < 50` thì `re.append(ten)`.
''',
             statement=r'''
Bảng điểm của lớp được lưu thành list các tuple `(tên, điểm)`.

Viết hàm `loc_dat(bang_diem, nguong)` trả về **list tên** của những sinh viên có điểm lớn hơn hoặc
bằng `nguong`, giữ nguyên thứ tự trong bảng điểm.

Ví dụ:

```python
bang = [("An", 9.0), ("Bình", 4.5), ("Chi", 6.0)]
print(loc_dat(bang, 5))    # ['An', 'Chi']
```

Thử thách: viết thân hàm bằng **một** list comprehension, mở mỗi tuple ra hai biến ngay trong `for`.
''',
             starter=r'''
def loc_dat(bang_diem, nguong):
    """Trả về list tên các sinh viên có điểm >= nguong.

    Tham số:
        bang_diem (list): list các tuple (ten, diem), có thể rỗng.
        nguong (float): điểm tối thiểu để đạt.
    Trả về:
        list: các tên, theo đúng thứ tự xuất hiện trong bang_diem.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def loc_dat(bang_diem, nguong):
    """Trả về list tên các sinh viên có điểm >= nguong."""
    return [ten for ten, diem in bang_diem if diem >= nguong]
''',
             hints=[r'''Viết bằng vòng lặp trước cũng được: tạo `kq = []`, duyệt `for ten, diem in bang_diem:` và `append` tên khi điểm đạt.''',
                    r'''Chuyển sang comprehension theo khuôn `[biểu_thức for biến in dãy if điều_kiện]`: biểu thức là `ten`, điều kiện là `diem >= nguong`.''',
                    r'''Chú ý ca biên: điểm đúng bằng ngưỡng vẫn tính là đạt, nên dùng `>=` chứ không phải `>`.'''],
             tests=[dict(call='loc_dat([("An", 9.0), ("Bình", 4.5), ("Chi", 6.0)], 5)', expect="['An', 'Chi']"),
                    dict(call="loc_dat([], 5)", expect="[]"),
                    dict(call='loc_dat([("An", 3.0), ("Bình", 4.5)], 5)', expect="[]"),
                    dict(call='loc_dat([("An", 5.0)], 5)', expect="['An']"),
                    dict(call='loc_dat([("A", 1), ("B", 2), ("C", 3)], 2)', expect="['B', 'C']"),
                    dict(call='loc_dat([("Chi", 8), ("An", 8), ("Bình", 7.9)], 8)', expect="['Chi', 'An']")]),
        dict(id="d09-e03", topic="list", level=3, mode="stdin",
             title="Điểm gần gốc toạ độ nhất",
             recap=r'''
Tuple thích hợp cho dữ liệu cố định như toạ độ `(x, y)`: bất biến, có thứ tự, mở gói được bằng
`x, y = diem`. `print(diem)` in ra dạng `(1, 1)`.

Mẫu **giữ kỷ lục**: khởi tạo kỷ lục bằng phần tử đầu tiên, duyệt các phần tử, gặp phần tử tốt hơn
**hẳn** (`<` hoặc `>`) thì cập nhật. Dùng dấu so sánh nghiêm ngặt để giữ phần tử xuất hiện trước khi bằng nhau.
''',
             example=r'''
Đọc `n` điểm, in điểm có hoành độ `x` lớn nhất:

```python
n = int(input())
ds = []
for i in range(n):
    x, y = input().split()
    ds.append((int(x), int(y)))

ky_luc = ds[0]
for diem in ds:
    if diem[0] > ky_luc[0]:   # tốt hơn hẳn mới thay
        ky_luc = diem
print(ky_luc)
```

Bài dưới đây đổi tiêu chí "tốt hơn" thành "gần gốc toạ độ hơn".
''',
             statement=r'''
Cho `n` điểm trên mặt phẳng, mỗi điểm có toạ độ nguyên `(x, y)`.

**Input:** dòng 1 là `n` (`n` ≥ 1). Mỗi dòng trong `n` dòng tiếp theo gồm hai số nguyên `x` và `y`
cách nhau một dấu cách.

**Output:** 3 dòng:

1. Điểm gần gốc toạ độ `O(0, 0)` nhất, in dưới dạng tuple, ví dụ `(1, 1)`. Nếu có nhiều điểm gần
   nhất như nhau, lấy điểm xuất hiện trước trong input.
2. Khoảng cách từ điểm đó tới gốc toạ độ, làm tròn 2 chữ số thập phân.
3. Số điểm nằm trong góc phần tư thứ nhất (tức `x > 0` và `y > 0`).

Ví dụ, với input

```text
3
3 4
1 1
-2 0
```

chương trình in ra

```text
(1, 1)
1.41
2
```

Gợi ý tổ chức dữ liệu: lưu mỗi điểm thành một tuple `(x, y)` trong một list. Lệnh `print` với một
tuple sẽ in ra đúng dạng `(1, 1)`. Đọc dữ liệu bằng `input()` **không kèm lời nhắc**.
''',
             starter=r'''
n = int(input())
ds = []                     # danh sách các điểm, mỗi điểm là một tuple (x, y)
for i in range(n):
    x, y = input().split()
    ds.append((int(x), int(y)))

# Viết phần còn lại ở đây
''',
             solution=r'''
n = int(input())
ds = []                     # danh sách các điểm, mỗi điểm là một tuple (x, y)
for i in range(n):
    x, y = input().split()
    ds.append((int(x), int(y)))

gan_nhat = ds[0]
for diem in ds:
    x, y = diem
    gx, gy = gan_nhat
    # So sánh bình phương khoảng cách để khỏi phải lấy căn; dùng < để giữ điểm xuất hiện trước
    if x * x + y * y < gx * gx + gy * gy:
        gan_nhat = diem

gx, gy = gan_nhat
print(gan_nhat)
print(f"{(gx * gx + gy * gy) ** 0.5:.2f}")
print(len([1 for x, y in ds if x > 0 and y > 0]))
''',
             hints=[r'''Khoảng cách tới gốc là `(x * x + y * y) ** 0.5`. Để so sánh điểm nào gần hơn, chỉ cần so `x * x + y * y`.''',
                    r'''Tìm điểm gần nhất bằng mẫu "giữ kỷ lục": khởi tạo `gan_nhat = ds[0]`, duyệt các điểm, gặp điểm gần hơn hẳn (`<`) thì cập nhật.''',
                    r'''Đếm điểm ở góc phần tư thứ nhất: duyệt `for x, y in ds` và đếm khi `x > 0 and y > 0`, hoặc lấy `len` của một list comprehension có điều kiện.'''],
             tests=[dict(stdin="3\n3 4\n1 1\n-2 0\n", stdout="(1, 1)\n1.41\n2\n"),
                    dict(stdin="1\n0 0\n", stdout="(0, 0)\n0.00\n0\n"),
                    dict(stdin="2\n3 4\n-4 3\n", stdout="(3, 4)\n5.00\n1\n"),
                    dict(stdin="4\n-1 -1\n5 5\n-6 2\n2 -3\n", stdout="(-1, -1)\n1.41\n1\n"),
                    dict(stdin="2\n10 0\n0 7\n", stdout="(0, 7)\n7.00\n0\n"),
                    dict(stdin="3\n6 8\n5 12\n8 6\n", stdout="(6, 8)\n10.00\n3\n")]),
    ],
)
