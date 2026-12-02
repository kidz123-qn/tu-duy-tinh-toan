"""Ngân hàng câu trắc nghiệm dự trữ: 4 câu cho mỗi chủ đề, kiểu đề thi cuối kỳ trên giấy.

Chỉ dùng cho đề thi thử cuối kỳ và mục luyện theo chủ đề; không xuất hiện trong bài hằng ngày.
"""

RESERVE = [
    # ------------------------------------------------------------------ expr
    dict(id="rv-expr-01", topic="expr", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
a = 17
b = 5
print(a // b * b + a % b, a / b)
''',
         options=["17 3.4", "17 3", "15 3.4", "20 3.4"], answer=0, verify="stdout",
         explain=r'''`a // b` là 3 và `a % b` là 2, nên `3 * 5 + 2 = 17`: luôn có `a == (a // b) * b + a % b`. Còn `/` là chia thường nên `17 / 5` là `3.4`, không phải `3`.'''),
    dict(id="rv-expr-02", topic="expr", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
x = 7
y = 2
print(x % y ** 2 + x // y * 2)
''',
         options=["9", "7", "4", "10"], answer=0, verify="stdout",
         explain=r'''`**` tính trước: `y ** 2 = 4`. Sau đó `%`, `//`, `*` cùng bậc, tính từ trái sang phải: `7 % 4 = 3` và `7 // 2 * 2 = 3 * 2 = 6`. Cuối cùng `3 + 6 = 9`. Kết quả 7 là do tính `(x % y) ** 2` trước.'''),
    dict(id="rv-expr-03", topic="expr", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
s = "3"
n = 4
print(s + str(n), int(s) + n, s * n)
''',
         options=["34 7 3333", "7 7 12", "34 7 12", "34 34 3333"], answer=0, verify="stdout",
         explain=r'''`s + str(n)` là nối chuỗi: `'34'`. `int(s) + n` là cộng số: `7`. `s * n` là lặp chuỗi `'3'` bốn lần: `'3333'`, không phải phép nhân `3 * 4`.'''),
    dict(id="rv-expr-04", topic="expr", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
a, b, c = 4, 9, 4
print(a == c or b < a and not a < b, a != c or not b > a)
''',
         options=["True False", "False False", "True True", "False True"], answer=0, verify="stdout",
         explain=r'''Thứ tự ưu tiên: so sánh, rồi `not`, rồi `and`, cuối cùng `or`. Biểu thức đầu là `True or (False and False)` nên `True`; nếu tính `or` trước `and` sẽ ra nhầm `False`. Biểu thức sau là `False or (not True)` nên `False`.'''),

    # -------------------------------------------------------------------- io
    dict(id="rv-io-01", topic="io", type="output",
         q="Người dùng nhập `12 7` rồi nhấn Enter. Đoạn code sau in ra gì?",
         code=r'''
a, b = input().split()
print(a + b, int(a) + int(b))
''',
         stdin="12 7\n",
         options=["127 19", "19 19", "12 7 19", "127 127"], answer=0, verify="stdout",
         explain=r'''`input()` luôn trả về chuỗi và `split()` cho hai chuỗi `'12'`, `'7'`. Vì vậy `a + b` là nối chuỗi `'127'`; phải ép kiểu bằng `int()` thì mới cộng số ra `19`.'''),
    dict(id="rv-io-02", topic="io", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
print("A", "B", sep="-", end="!")
print("C")
print("D", end="")
print("E")
''',
         options=["A-B!C\nDE", "A-B!\nC\nDE", "A-B!C\nD\nE", "A B!C\nDE"], answer=0, verify="stdout",
         explain=r'''`sep` là chuỗi chèn giữa các giá trị, `end` là chuỗi in ở cuối thay cho ký tự xuống dòng. Lệnh đầu kết thúc bằng `!` mà không xuống dòng nên `C` nằm ngay sau; tương tự `E` nằm ngay sau `D`.'''),
    dict(id="rv-io-03", topic="io", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
ten = "UET"
diem = 8.127
print(f"{ten}: {diem:.2f} | {diem:.0f} | {len(ten) * 2}")
''',
         options=["UET: 8.13 | 8 | 6", "UET: 8.12 | 8 | 6", "UET: 8.13 | 8.0 | 6", "UET: 8.13 | 8 | UETUET"],
         answer=0, verify="stdout",
         explain=r'''`:.2f` làm tròn tới 2 chữ số thập phân (`8.13`, không cắt thành `8.12`), `:.0f` làm tròn tới 0 chữ số thập phân nên in `8` không có dấu chấm. Trong `{}` có thể đặt biểu thức: `len(ten) * 2` là `3 * 2 = 6`.'''),
    dict(id="rv-io-04", topic="io", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
s = "  Tu duy tinh toan  "
t = s.strip().split()
print(len(t), t[1][::-1], "-".join(t[2:]))
''',
         options=["4 yud tinh-toan", "6 yud tinh-toan", "4 duy tinh-toan", "4 yud toan"],
         answer=0, verify="stdout",
         explain=r'''`strip()` bỏ khoảng trắng hai đầu, `split()` tách thành 4 từ. `t[1]` là `'duy'`, slicing `[::-1]` đảo thành `'yud'`. `t[2:]` là `['tinh', 'toan']`, ghép bằng `'-'` thành `'tinh-toan'`.'''),

    # ------------------------------------------------------------------ cond
    dict(id="rv-cond-01", topic="cond", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
x = 15
if x > 5:
    print("A")
if x > 10:
    print("B")
elif x > 12:
    print("C")
else:
    print("D")
''',
         options=["A\nB", "A", "A\nB\nC", "A\nC"], answer=0, verify="stdout",
         explain=r'''Có hai câu lệnh `if` độc lập. `if` thứ nhất in `A`. Trong chuỗi `if–elif–else` thứ hai chỉ **một** nhánh được chọn: `x > 10` đúng nên in `B` và bỏ qua `elif x > 12` dù điều kiện đó cũng đúng.'''),
    dict(id="rv-cond-02", topic="cond", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
diem = 70
vang = 4
if diem >= 50:
    if vang < 3:
        kq = "Qua môn"
    else:
        kq = "Cấm thi"
else:
    kq = "Học lại"
print(kq)
''',
         options=["Cấm thi", "Qua môn", "Học lại", "Lỗi NameError"], answer=0, verify="stdout",
         explain=r'''`diem >= 50` đúng nên đi vào `if` ngoài. Bên trong, `vang < 3` sai nên chạy `else` gần nhất (cùng mức thụt lề với `if vang < 3`), gán `"Cấm thi"`. Nhánh `else` ngoài cùng không chạy.'''),
    dict(id="rv-cond-03", topic="cond", type="bug",
         q="Chạy đoạn code sau thì điều gì xảy ra?",
         code=r'''
n = 7
if n % 2 == 0:
    loai = "chẵn"
print(loai)
''',
         options=["Lỗi NameError", "In ra: chẵn", "In ra: None", "(không in gì)"], answer=0,
         verify="error:NameError",
         explain=r'''Biến chỉ được tạo khi lệnh gán thật sự được thực thi. Vì `7 % 2 == 0` sai, dòng `loai = "chẵn"` bị bỏ qua, nên `print(loai)` dùng một tên chưa tồn tại và Python ném `NameError`.'''),
    dict(id="rv-cond-04", topic="cond", type="concept",
         q="Cần **ít nhất** bao nhiêu ca kiểm thử để mọi lệnh `return` trong hàm sau đều được chạy ít nhất một lần?",
         code=r'''
def phi_ship(kg, noi_thanh):
    if noi_thanh:
        if kg <= 2:
            return 15000
        return 25000
    elif kg <= 2:
        return 30000
    else:
        return 45000
''',
         options=["4", "2", "3", "8"], answer=0,
         explain=r'''Hàm có 4 đường đi, mỗi đường kết thúc ở một lệnh `return` khác nhau, và mỗi lần gọi chỉ đi qua đúng một đường. Vì vậy cần 4 ca, ví dụ `(1, True)`, `(5, True)`, `(1, False)`, `(5, False)`: với `if` lồng nhau phải thử mọi kết hợp của các điều kiện.'''),

    # ------------------------------------------------------------------ loop
    dict(id="rv-loop-01", topic="loop", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
tong = 0
for i in range(10, 0, -3):
    tong += i
print(tong, i)
''',
         options=["22 1", "21 4", "22 0", "22 -2"], answer=0, verify="stdout",
         explain=r'''`range(10, 0, -3)` sinh 10, 7, 4, 1: giá trị 1 vẫn được lấy vì chưa chạm biên dừng 0, còn 0 thì không bao giờ thuộc dãy. Tổng là 22, và sau vòng lặp biến `i` giữ giá trị cuối cùng là 1.'''),
    dict(id="rv-loop-02", topic="loop", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
def co_so_am(nums):
    for x in nums:
        if x < 0:
            return True
        else:
            return False

print(co_so_am([3, -1, 4]), co_so_am([-2, 5]))
''',
         options=["False True", "True True", "False False", "None True"], answer=0, verify="stdout",
         explain=r'''`return` kết thúc hàm ngay lập tức. Vì cả hai nhánh `if/else` đều `return`, hàm chỉ xét **phần tử đầu tiên** rồi thoát: `3` cho `False`, `-2` cho `True`. Muốn đúng thì `return False` phải nằm sau vòng lặp.'''),
    dict(id="rv-loop-03", topic="loop", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
a = [1, 2, 3]
for x in a:
    x = x * 10
for i in range(len(a)):
    a[i] = a[i] + i
print(a)
''',
         options=["[1, 3, 5]", "[10, 21, 32]", "[10, 20, 30]", "[1, 2, 3]"], answer=0, verify="stdout",
         explain=r'''Vòng lặp theo phần tử chỉ gán lại biến vòng lặp `x`, list `a` không đổi. Vòng lặp theo chỉ số gán vào `a[i]` nên mới sửa list tại chỗ: `[1 + 0, 2 + 1, 3 + 2]`.'''),
    dict(id="rv-loop-04", topic="loop", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
b = [[1, 2], [3, 4], [5, 6]]
x = b[1:]
x[0][0] = 99
x.append([7])
print(len(b), b[1], len(x))
''',
         options=["3 [99, 4] 3", "3 [3, 4] 3", "4 [99, 4] 3", "4 [3, 4] 4"], answer=0, verify="stdout",
         explain=r'''Slicing tạo list ngoài mới nhưng chỉ sao chép **cấp trên cùng**: `x[0]` và `b[1]` vẫn là cùng một list con, nên sửa `x[0][0]` làm `b[1]` đổi theo. Còn `x.append` chỉ thêm vào list ngoài mới, `b` vẫn có 3 phần tử.'''),

    # ------------------------------------------------------------------ func
    dict(id="rv-func-01", topic="func", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
def cong(a, b):
    print(a + b)

kq = cong(2, 3)
print(kq)
''',
         options=["5\nNone", "5\n5", "5", "None"], answer=0, verify="stdout",
         explain=r'''Hàm `cong` chỉ `print` chứ không `return`, nên lời gọi in ra `5` và trả về giá trị đặc biệt `None`. Biến `kq` nhận `None`, và lệnh `print(kq)` in `None`.'''),
    dict(id="rv-func-02", topic="func", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
dem = 10

def tang():
    dem = 0
    dem = dem + 1
    return dem

print(tang(), tang(), dem)
''',
         options=["1 1 10", "1 2 10", "11 12 12", "1 1 1"], answer=0, verify="stdout",
         explain=r'''Gán tên `dem` trong hàm tạo ra một biến **cục bộ** mới, không liên quan tới biến toàn cục. Mỗi lần gọi tạo một khung gọi hàm mới nên biến cục bộ lại bắt đầu từ 0 và hàm luôn trả về 1; `dem` toàn cục vẫn là 10.'''),
    dict(id="rv-func-03", topic="func", type="bug",
         q="Chạy đoạn code sau thì điều gì xảy ra?",
         code=r'''
tong = 0

def them(x):
    tong = tong + x
    return tong

print(them(5))
''',
         options=["Lỗi UnboundLocalError", "In ra: 5", "In ra: 0", "Lỗi TypeError"], answer=0,
         verify="error:UnboundLocalError",
         explain=r'''Vì trong hàm có lệnh gán cho `tong`, Python coi `tong` là biến cục bộ; vế phải `tong + x` đọc biến cục bộ này khi nó chưa có giá trị nên ném `UnboundLocalError`. Muốn sửa biến toàn cục phải khai báo `global tong` trong hàm.'''),
    dict(id="rv-func-04", topic="func", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
def f(x, y):
    return x - y
    print("xong")

def g(a):
    return f(y=a, x=10) * 2

print(g(4), f(1, 2))
''',
         options=["12 -1", "-12 -1", "xong\n12 -1", "12 1"], answer=0, verify="stdout",
         explain=r'''Lệnh nằm sau `return` không bao giờ chạy nên không in `xong`. Khi truyền đối số theo tên, thứ tự viết không quan trọng: `f(y=4, x=10)` là `10 - 4 = 6`, nhân 2 thành 12. Còn `f(1, 2)` truyền theo vị trí: `1 - 2 = -1`.'''),

    # ------------------------------------------------------------------ list
    dict(id="rv-list-01", topic="list", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
a = [1, 2, 3]
b = a
c = a[:]
b.append(4)
c.append(5)
print(a, len(c))
''',
         options=["[1, 2, 3, 4] 4", "[1, 2, 3] 4", "[1, 2, 3, 4, 5] 5", "[1, 2, 3, 4] 5"],
         answer=0, verify="stdout",
         explain=r'''`b = a` không tạo list mới: `a` và `b` là hai tên của **cùng một** list, nên `b.append(4)` làm `a` đổi theo. `c = a[:]` là bản sao được tạo trước khi thêm 4, nên `c` là `[1, 2, 3, 5]` và có 4 phần tử.'''),
    dict(id="rv-list-02", topic="list", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
nums = [3, 1, 2]
kq = nums.sort()
print(kq, nums)
''',
         options=["None [1, 2, 3]", "[1, 2, 3] [1, 2, 3]", "[1, 2, 3] [3, 1, 2]", "None [3, 1, 2]"],
         answer=0, verify="stdout",
         explain=r'''`sort()` sắp xếp **tại chỗ** và trả về `None`, nên `kq` là `None` còn `nums` đã được sắp xếp. Muốn nhận một list mới đã sắp xếp mà giữ nguyên list gốc thì dùng `sorted(nums)`.'''),
    dict(id="rv-list-03", topic="list", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
x = [5, 8, 2]
x.insert(1, 7)
x.extend([8, 1])
x.remove(8)
y = x.pop()
print(x, y)
''',
         options=["[5, 7, 2, 8] 1", "[5, 7, 2] 1", "[5, 7, 8, 2] 1", "[5, 7, 2, 8, 1] 1"],
         answer=0, verify="stdout",
         explain=r'''Sau `insert` và `extend`: `[5, 7, 8, 2, 8, 1]`. `remove(8)` chỉ xoá số 8 **đầu tiên** tìm thấy, còn `[5, 7, 2, 8, 1]`. `pop()` xoá phần tử cuối và trả về nó, nên `y` là 1 và `x` còn `[5, 7, 2, 8]`.'''),
    dict(id="rv-list-04", topic="list", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
t = (4, 7, 1, 9)
a, b = t[-1], t[1:3]
print(a, b, t[::-1][0], len(t[:-1]))
''',
         options=["9 (7, 1) 9 3", "9 [7, 1] 9 3", "9 (7, 1, 9) 9 3", "1 (7, 1) 4 3"],
         answer=0, verify="stdout",
         explain=r'''`t[-1]` là phần tử cuối (9). Slicing một tuple cho ra **tuple**, và `t[1:3]` lấy chỉ số 1 và 2, không gồm 3: `(7, 1)`. `t[::-1]` là tuple đảo ngược nên phần tử đầu của nó là 9; `t[:-1]` bỏ phần tử cuối nên còn 3 phần tử.'''),

    # ------------------------------------------------------------------ dict
    dict(id="rv-dict-01", topic="dict", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
d = {}
for ch in "banana":
    d[ch] = d.get(ch, 0) + 1
print(d["a"], d.get("x", -1), len(d))
''',
         options=["3 -1 3", "3 None 3", "3 -1 6", "2 -1 3"], answer=0, verify="stdout",
         explain=r'''Đây là mẫu đếm tần suất bằng dict: `get(ch, 0)` trả về 0 khi key chưa có. Chữ `a` xuất hiện 3 lần. Key `'x'` không tồn tại nên `get("x", -1)` trả về giá trị mặc định `-1`. Dict có 3 key (`b`, `a`, `n`), không phải 6.'''),
    dict(id="rv-dict-02", topic="dict", type="bug",
         q="Chạy đoạn code sau thì điều gì xảy ra?",
         code=r'''
d = {"x": 1, "y": 2}
it = iter(d)
print(next(it), next(it))
next(it)
''',
         options=["In ra x y, rồi lỗi StopIteration", "In ra 1 2, rồi lỗi StopIteration",
                  "In ra x y, rồi dừng bình thường", "In ra x y, rồi lỗi KeyError"],
         answer=0, verify="error:StopIteration",
         explain=r'''Dict là iterable: `iter(d)` tạo iterator trả về lần lượt các **key** (không phải value) theo thứ tự chèn. Sau khi lấy hết hai key, lời gọi `next(it)` thứ ba không còn gì để trả nên ném `StopIteration`.'''),
    dict(id="rv-dict-03", topic="dict", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
d = {"b": 2, "a": 1}
d["c"] = 3
d["b"] = 20
tong = 0
for k in d:
    tong += d[k]
print(list(d), tong)
''',
         options=["['b', 'a', 'c'] 24", "['a', 'b', 'c'] 24", "['a', 'c', 'b'] 24", "['b', 'a', 'c'] 6"],
         answer=0, verify="stdout",
         explain=r'''Dict giữ **thứ tự chèn** của key, không tự sắp xếp. Gán `d["b"] = 20` chỉ cập nhật value của key đã có, vị trí của `'b'` không đổi. Lặp `for k in d` đi qua các key nên tổng là `20 + 1 + 3 = 24`.'''),
    dict(id="rv-dict-04", topic="dict", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
a = [3, 1, 3, 2, 1]
s = set(a)
s.add(2)
s.add(5)
print(len(a), len(s), sorted(s))
''',
         options=["5 4 [1, 2, 3, 5]", "5 5 [1, 2, 2, 3, 5]", "5 7 [1, 1, 2, 2, 3, 3, 5]", "3 4 [1, 2, 3, 5]"],
         answer=0, verify="stdout",
         explain=r'''`set(a)` loại phần tử trùng, còn `{1, 2, 3}`; list `a` không bị thay đổi nên vẫn dài 5. Thêm 2 (đã có) bị bỏ qua, thêm 5 thì set có 4 phần tử.'''),

    # -------------------------------------------------------------------- ct
    dict(id="rv-ct-01", topic="ct", type="concept",
         q="Khi viết chương trình quản lý thư viện, bạn chia công việc thành các phần nhỏ: thêm sách, cho mượn, nhận trả, tìm sách, rồi giải quyết từng phần. Đây là kỹ năng nào của tư duy tính toán?",
         options=["Phân rã (Decomposition)", "Nhận dạng mẫu (Pattern Recognition)",
                  "Trừu tượng hóa (Abstraction)", "Thiết kế thuật toán (Algorithm Design)"],
         answer=0,
         explain=r'''Phân rã là chia một vấn đề lớn thành các phần nhỏ, dễ quản lý. Nhận dạng mẫu là tìm điểm lặp lại; trừu tượng hóa là bỏ chi tiết không cần; thiết kế thuật toán là đề ra các bước giải cụ thể cho từng phần.'''),
    dict(id="rv-ct-02", topic="ct", type="concept",
         q="Khi dùng `math.sqrt(x)`, bạn chỉ cần biết hàm nhận một số và trả về căn bậc hai của nó, không cần biết bên trong tính như thế nào. Điều này minh họa rõ nhất kỹ năng nào?",
         options=["Trừu tượng hóa (Abstraction)", "Phân rã (Decomposition)",
                  "Nhận dạng mẫu (Pattern Recognition)", "Thiết kế thuật toán (Algorithm Design)"],
         answer=0,
         explain=r'''Trừu tượng hóa là tập trung vào chi tiết quan trọng (đầu vào, đầu ra) và bỏ qua phần không cần (cách cài đặt). Slide minh họa bằng hàm cộng hai số: người dùng hàm chỉ quan tâm đến kết quả.'''),
    dict(id="rv-ct-03", topic="ct", type="concept",
         q="Một trợ lý AI trả lời bằng đoạn code gọi `nums.find_max()`, một phương thức không hề tồn tại ở list của Python, kèm lời giải thích nghe rất thuyết phục. Theo slide, hiện tượng này được gọi là gì?",
         options=["Ảo giác (hallucination)", "Thiên kiến dữ liệu (bias)",
                  "Quên trường hợp biên", "Rủi ro bảo mật"],
         answer=0,
         explain=r'''Ảo giác là khi AI bịa ra hàm, thư viện hay khái niệm không có thật. Thiên kiến dữ liệu là học theo mẫu lỗi hoặc thói quen cũ. Bài học của slide: không tin AI 100%, luôn chạy thử và kiểm chứng kết quả.'''),
    dict(id="rv-ct-04", topic="ct", type="concept",
         q="Cách làm nào sau đây được slide xếp vào kiểu dùng AI **chủ động** (nên làm)?",
         options=["Tự phân tích đề và tự lập trình; khi gặp lỗi thì hỏi AI để hiểu rồi tự sửa",
                  "Dán đề bài vào ChatGPT, sao chép kết quả rồi nộp",
                  "Nhờ AI viết toàn bộ bài, chỉ đổi tên biến trước khi nộp",
                  "Hỏi AI ngay mỗi khi chương trình báo lỗi, chưa cần đọc thông báo lỗi"],
         answer=0,
         explain=r'''Kiểu chủ động: phân tích đề bài, viết prompt để nhận hướng dẫn, tự tay lập trình, khi có lỗi thì hỏi AI để hiểu và tự sửa. Ba phương án còn lại là kiểu thụ động; "hỏi ngay AI khi cần debug" còn là một dấu hiệu phụ thuộc AI.'''),

    # ------------------------------------------------------------------ algo
    dict(id="rv-algo-01", topic="algo", type="output",
         q="Hàm tìm kiếm nhị phân dưới đây trả về thêm số lần lặp. Đoạn code in ra gì?",
         code=r'''
def binary_search(arr, value):
    left, right = 0, len(arr) - 1
    so_buoc = 0
    while left <= right:
        so_buoc += 1
        mid = (left + right) // 2
        if arr[mid] == value:
            return mid, so_buoc
        elif arr[mid] < value:
            left = mid + 1
        else:
            right = mid - 1
    return -1, so_buoc

print(binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72], 23))
''',
         options=["(5, 3)", "(5, 2)", "(5, 6)", "(6, 3)"], answer=0, verify="stdout",
         explain=r'''Bước 1: `mid = 4` (16 < 23) nên `left = 5`. Bước 2: `mid = (5 + 8) // 2 = 6` (38 > 23) nên `right = 5`. Bước 3: `mid = 5`, đúng 23. Kết quả là chỉ số 5 sau 3 lần lặp; tìm tuyến tính sẽ cần 6 lần so sánh.'''),
    dict(id="rv-algo-02", topic="algo", type="output",
         q="Đoạn code sau thực hiện **một lượt** của Bubble Sort. Nó in ra gì?",
         code=r'''
arr = [5, 1, 4, 2, 8, 3]
n = len(arr)
for j in range(0, n - 1):
    if arr[j] > arr[j + 1]:
        arr[j], arr[j + 1] = arr[j + 1], arr[j]
print(arr)
''',
         options=["[1, 4, 2, 5, 3, 8]", "[1, 2, 3, 4, 5, 8]", "[1, 5, 4, 2, 8, 3]", "[1, 4, 2, 5, 8, 3]"],
         answer=0, verify="stdout",
         explain=r'''Một lượt so sánh lần lượt các cặp kề nhau và hoán đổi nếu sai thứ tự: số 5 bị đẩy qua 1, 4, 2 rồi dừng trước 8; sau đó 8 đổi chỗ với 3. Kết thúc lượt, phần tử lớn nhất (8) đã "nổi" về cuối, nhưng mảng chưa sắp xếp xong.'''),
    dict(id="rv-algo-03", topic="algo", type="output",
         q="Đoạn code sau chạy **hai vòng đầu** của Selection Sort. Nó in ra gì?",
         code=r'''
arr = [29, 10, 14, 37, 13]
for i in range(2):
    min_idx = i
    for j in range(i + 1, len(arr)):
        if arr[j] < arr[min_idx]:
            min_idx = j
    arr[i], arr[min_idx] = arr[min_idx], arr[i]
print(arr)
''',
         options=["[10, 13, 14, 37, 29]", "[10, 13, 14, 29, 37]", "[10, 14, 13, 29, 37]", "[10, 29, 14, 37, 13]"],
         answer=0, verify="stdout",
         explain=r'''Vòng `i = 0`: phần tử nhỏ nhất là 10, đổi chỗ với 29 thành `[10, 29, 14, 37, 13]`. Vòng `i = 1`: nhỏ nhất trong phần còn lại là 13, đổi chỗ với 29 thành `[10, 13, 14, 37, 29]`. Mỗi vòng chỉ có một lần hoán đổi, khác với Bubble Sort.'''),
    dict(id="rv-algo-04", topic="algo", type="concept",
         q="Theo bảng so sánh trong slide, phát biểu nào sau đây **đúng**?",
         options=["Merge Sort có độ phức tạp O(n log n) ở cả trường hợp tốt nhất, trung bình và tệ nhất",
                  "Quick Sort có độ phức tạp O(n log n) ở mọi trường hợp, kể cả tệ nhất",
                  "Selection Sort đạt O(n) khi mảng đã được sắp xếp sẵn",
                  "Tìm kiếm nhị phân đạt O(log n) trên cả mảng chưa sắp xếp"],
         answer=0,
         explain=r'''Merge Sort luôn là O(n log n) nhưng cần bộ nhớ phụ để trộn. Quick Sort tệ nhất là O(n²) khi chọn pivot kém. Selection Sort luôn quét hết phần chưa sắp xếp nên luôn O(n²) (Bubble và Insertion mới có trường hợp tốt nhất O(n)). Tìm kiếm nhị phân bắt buộc mảng đã sắp xếp.'''),

    # ------------------------------------------------------------------- oop
    dict(id="rv-oop-01", topic="oop", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
class Counter:
    def __init__(self, start):
        self.count = start

    def incr(self):
        self.count = self.count + 1

a = Counter(5)
b = a
c = Counter(6)
b.incr()
print(a.count, c.count, a is b, a == c)
''',
         options=["6 6 True False", "6 6 True True", "5 6 True False", "6 6 False False"],
         answer=0, verify="stdout",
         explain=r'''`b = a` làm hai tên cùng trỏ một đối tượng, nên `b.incr()` cũng làm `a.count` thành 6 và `a is b` là `True`. Lớp `Counter` không định nghĩa `__eq__`, nên `==` dùng bản mặc định của `object`, giống hệt `is`: `a` và `c` là hai đối tượng khác nhau nên `False` dù cùng `count`.'''),
    dict(id="rv-oop-02", topic="oop", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
class DongVat:
    def __init__(self, ten):
        self.ten = ten

    def keu(self):
        return "..."

    def gioi_thieu(self):
        return self.ten + " kêu " + self.keu()

class Meo(DongVat):
    def keu(self):
        return "meo"

m = Meo("Mun")
print(m.gioi_thieu())
''',
         options=["Mun kêu meo", "Mun kêu ...", "Lỗi AttributeError", "Lỗi TypeError"],
         answer=0, verify="stdout",
         explain=r'''`Meo` không có `__init__` và `gioi_thieu` nên theo quy tắc bottom-up Python dùng bản của `DongVat`. Bên trong `gioi_thieu`, `self` vẫn là đối tượng `Meo`, nên `self.keu()` lại được tìm từ lớp `Meo` trước và gặp bản đã ghi đè, trả về `"meo"`.'''),
    dict(id="rv-oop-03", topic="oop", type="bug",
         q="Chạy đoạn code sau thì điều gì xảy ra?",
         code=r'''
class Diem:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def tong():
        return self.x + self.y

p = Diem(2, 3)
print(p.tong())
''',
         options=["Lỗi TypeError", "In ra: 5", "Lỗi NameError", "Lỗi AttributeError"], answer=0,
         verify="error:TypeError",
         explain=r'''Lời gọi `p.tong()` tương đương `Diem.tong(p)`: Python tự truyền đối tượng làm đối số đầu tiên. Phương thức `tong` lại khai báo 0 tham số (quên `self`), nên lỗi là `TypeError: Diem.tong() takes 0 positional arguments but 1 was given`, xảy ra trước khi thân hàm kịp chạy.'''),
    dict(id="rv-oop-04", topic="oop", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
class TaiKhoan:
    def __init__(self, so_du):
        self.so_du = so_du

    def __eq__(self, other):
        return self.so_du == other.so_du

class TietKiem(TaiKhoan):
    pass

a = TaiKhoan(100)
b = TietKiem(100)
print(a == b, a is b, isinstance(b, TaiKhoan), type(b) == TaiKhoan)
''',
         options=["True False True False", "True False True True", "False False True False", "True False False False"],
         answer=0, verify="stdout",
         explain=r'''`==` gọi `__eq__` đã định nghĩa, so sánh số dư nên `True`; `is` hỏi "có phải cùng một đối tượng" nên `False`. `isinstance` tính cả lớp con nên `True`, còn `type(b)` trả về lớp trực tiếp là `TietKiem`, không "leo" lên lớp cha, nên so với `TaiKhoan` là `False`.'''),

    # ------------------------------------------------------------------- rec
    dict(id="rv-rec-01", topic="rec", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
def dem(n):
    if n == 0:
        print("X")
    else:
        print(n)
        dem(n - 1)
        print(n)

dem(2)
''',
         options=["2\n1\nX\n1\n2", "2\n1\nX", "2\n1\nX\n2\n1", "2\n2\n1\n1\nX"], answer=0, verify="stdout",
         explain=r'''Mỗi khung gọi hàm in `n`, chờ lời gọi đệ quy xong, rồi mới in `n` lần nữa. Thứ tự: `dem(2)` in 2, `dem(1)` in 1, `dem(0)` in X; sau đó các khung kết thúc theo thứ tự ngược lại: khung `n = 1` in 1 rồi khung `n = 2` in 2.'''),
    dict(id="rv-rec-02", topic="rec", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
so_lan = 0

def fibo(n):
    global so_lan
    so_lan += 1
    if n == 0 or n == 1:
        return n
    return fibo(n - 1) + fibo(n - 2)

print(fibo(4), so_lan)
''',
         options=["3 9", "3 5", "3 4", "5 9"], answer=0, verify="stdout",
         explain=r'''Dãy là 0, 1, 1, 2, 3 nên `fibo(4)` là 3. Số lời gọi: `fibo(1)` và `fibo(0)` mỗi cái 1 lần gọi; `fibo(2)` cần 1 + 1 + 1 = 3; `fibo(3)` cần 1 + 3 + 1 = 5; `fibo(4)` cần 1 + 5 + 3 = 9. Nhiều lời gọi bị lặp lại, đó là lý do bản đệ quy này chậm với n lớn.'''),
    dict(id="rv-rec-03", topic="rec", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
def dem(lst):
    tong = 0
    for item in lst:
        if isinstance(item, list):
            tong += dem(item)
        else:
            tong += 1
    return tong

print(dem([1, [2, 3], [], [4, [5, [6]]]]))
''',
         options=["6", "4", "11", "5"], answer=0, verify="stdout",
         explain=r'''Hàm đếm các phần tử **không phải list** ở mọi mức lồng nhau: gặp list con thì gọi đệ quy, gặp giá trị thường thì cộng 1. Có 6 số (1 đến 6); list rỗng đóng góp 0. Kết quả 4 là `len` của list ngoài cùng.'''),
    dict(id="rv-rec-04", topic="rec", type="bug",
         q="Gọi `dem_nguoc(5)` thì điều gì xảy ra?",
         code=r'''
def dem_nguoc(n):
    if n == 0:
        return
    print(n)
    dem_nguoc(n - 2)

dem_nguoc(5)
''',
         options=["In 5, 3, 1 rồi in tiếp các số âm cho tới khi gặp lỗi RecursionError",
                  "In 5, 3, 1 rồi dừng bình thường",
                  "In 5, 3, 1, 0 rồi dừng bình thường",
                  "Lỗi RecursionError ngay lập tức, không in gì"],
         answer=0, verify="error:RecursionError",
         explain=r'''Có base case `n == 0`, nhưng `n` đi 5, 3, 1, -1, -3... và **nhảy qua** 0 nên không bao giờ chạm base case. Hàm tự gọi mãi cho tới khi vượt giới hạn số khung gọi hàm (khoảng 1000) và Python ném `RecursionError`. Có base case thôi chưa đủ: mỗi bước phải tiến tới base case.'''),

    # ----------------------------------------------------------------- while
    dict(id="rv-while-01", topic="while", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
a = 20
b = 8
while b != 0:
    a, b = b, a % b
print(a)
''',
         options=["4", "8", "0", "2"], answer=0, verify="stdout",
         explain=r'''Truy vết cặp `(a, b)`: `(20, 8)` → `(8, 4)` → `(4, 0)`. Khi `b` bằng 0 thì điều kiện lặp sai, vòng lặp dừng và `a` là 4, chính là ước chung lớn nhất của 20 và 8. Vế phải của phép gán được tính xong trước khi gán, nên `a % b` dùng giá trị cũ của `a`.'''),
    dict(id="rv-while-02", topic="while", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
n = 100
so_lan = 0
while n > 1:
    n = n // 3
    so_lan += 1
print(n, so_lan)
''',
         options=["1 4", "0 5", "1 5", "3 3"], answer=0, verify="stdout",
         explain=r'''`n` lần lượt là 100 → 33 → 11 → 3 → 1. Sau lần lặp thứ 4, `n` bằng 1 nên điều kiện `n > 1` sai và vòng lặp dừng; không có lần lặp thứ 5 để `n` thành 0.'''),
    dict(id="rv-while-03", topic="while", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
dem = 0
for i in range(3):
    j = 0
    while True:
        j += 1
        if j > i:
            break
        dem += 1
print(dem, i, j)
''',
         options=["3 2 3", "0 0 1", "3 3 3", "6 2 3"], answer=0, verify="stdout",
         explain=r'''`break` chỉ dừng vòng lặp **trong cùng** (vòng `while`), vòng `for` vẫn chạy đủ 3 lần. Với `i = 0, 1, 2`, thân `while` tăng `dem` lần lượt 0, 1, 2 lần nên `dem = 3`. Kết thúc, `i` là 2 và `j` là 3 (giá trị làm `j > i` đúng).'''),
    dict(id="rv-while-04", topic="while", type="bug",
         q="Đoạn code sau chạy như thế nào?",
         code=r'''
x = 10
while x != 0:
    x = x - 3
print(x)
''',
         options=["Lặp vô hạn, không in gì", "In ra 1", "In ra -2", "In ra 0"], answer=0,
         explain=r'''`x` lần lượt là 10, 7, 4, 1, -2, -5... và không bao giờ đúng bằng 0, nên điều kiện `x != 0` luôn đúng: vòng lặp vô hạn (phải nhấn Ctrl + C để dừng). Theo "4 câu hỏi" thiết kế vòng lặp, ở đây vòng lặp có "tiến bộ" nhưng không tiến tới điều kiện dừng; nên viết `while x > 0`.'''),

    # ------------------------------------------------------------------- exc
    dict(id="rv-exc-01", topic="exc", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
def chia(a, b):
    try:
        print("A")
        kq = a // b
        print("B")
        return kq
    except ZeroDivisionError:
        print("C")
        return -1
    finally:
        print("D")

print(chia(7, 0))
''',
         options=["A\nC\nD\n-1", "A\nC\n-1\nD", "A\nB\nC\nD\n-1", "A\nC\n-1"], answer=0, verify="stdout",
         explain=r'''In `A`, rồi `7 // 0` ném `ZeroDivisionError` nên phần còn lại của `try` (in `B`) bị bỏ qua và nhánh `except` in `C`. Khối `finally` **luôn chạy**, kể cả khi `except` có `return`: `D` được in trước khi hàm thật sự trả `-1` về cho `print`.'''),
    dict(id="rv-exc-02", topic="exc", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
def doi(s):
    try:
        return int(s)
    except TypeError:
        return -1

def tong(ds):
    t = 0
    for s in ds:
        try:
            t += doi(s)
        except ValueError:
            t += 100
    return t

print(tong(["5", "x", None]))
''',
         options=["104", "3", "Lỗi ValueError", "204"], answer=0, verify="stdout",
         explain=r'''`int("5")` là 5. `int("x")` ném `ValueError`; `doi` chỉ bắt `TypeError` nên ngoại lệ **lan truyền** lên hàm gọi nó là `tong`, ở đó `except ValueError` bắt được và cộng 100. `int(None)` ném `TypeError`, được bắt ngay trong `doi` và trả về -1. Tổng: `5 + 100 - 1 = 104`.'''),
    dict(id="rv-exc-03", topic="exc", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
def kiem_tra(tuoi):
    if tuoi < 0:
        raise ValueError("tuổi âm")
    return "hợp lệ"

try:
    print(kiem_tra(20))
    print(kiem_tra(-1))
    print("xong")
except ValueError as e:
    print("Lỗi:", e)
''',
         options=["hợp lệ\nLỗi: tuổi âm", "hợp lệ\nLỗi: tuổi âm\nxong", "Lỗi: tuổi âm", "hợp lệ\nxong"],
         answer=0, verify="stdout",
         explain=r'''Lời gọi đầu in `hợp lệ`. Lời gọi thứ hai chủ động ném `ValueError` bằng `raise`; khi có lỗi trong `try`, phần còn lại của `try` bị bỏ qua nên `xong` không được in. Nhánh `except ... as e` nhận đối tượng ngoại lệ, và in `e` cho ra thông báo `tuổi âm`.'''),
    dict(id="rv-exc-04", topic="exc", type="bug",
         q="Chạy đoạn code sau thì điều gì xảy ra?",
         code=r'''
def trung_binh(ds):
    assert len(ds) > 0, "danh sách rỗng"
    return sum(ds) / len(ds)

try:
    print(trung_binh([]))
except ZeroDivisionError:
    print("chia cho 0")
''',
         options=["Lỗi AssertionError", "In ra: chia cho 0", "In ra: 0", "Lỗi ZeroDivisionError"], answer=0,
         verify="error:AssertionError",
         explain=r'''Điều kiện của `assert` sai nên Python ném `AssertionError` ngay, trước khi tới phép chia. `AssertionError` cũng là một ngoại lệ, nhưng ở đây chỉ có `except ZeroDivisionError` và không có `except` mặc định, nên ngoại lệ không được xử lý và chương trình dừng với lỗi.'''),

    # ------------------------------------------------------------------ file
    dict(id="rv-file-01", topic="file", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
with open("log.txt", "w") as f:
    f.write("mot\n")
with open("log.txt", "a") as f:
    f.write("hai\n")
with open("log.txt", "w") as f:
    f.write("ba\n")
with open("log.txt", "a") as f:
    f.write("bon")
with open("log.txt") as f:
    print(f.read())
''',
         options=["ba\nbon", "mot\nhai\nba\nbon", "bon", "babon"], answer=0, verify="stdout",
         explain=r'''Mode `a` ghi thêm vào cuối tệp, còn mode `w` **ghi đè**: lần mở `w` thứ hai xoá sạch `mot` và `hai`. Sau đó tệp có `ba\n` rồi được ghi thêm `bon`, nên nội dung cuối cùng là hai dòng `ba` và `bon`.'''),
    dict(id="rv-file-02", topic="file", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
with open("a.txt", "w") as f:
    f.write("x")
    f.write("y\n")
    f.write("z")
with open("a.txt") as f:
    lines = f.readlines()
print(len(lines), lines[0].strip(), lines[-1])
''',
         options=["2 xy z", "3 x z", "1 xyz xyz", "2 x z"], answer=0, verify="stdout",
         explain=r'''`write()` **không tự thêm** ký tự xuống dòng, nên ba lần ghi tạo ra nội dung `xy\nz`: chỉ có 2 dòng. `readlines()` trả về list các dòng `['xy\n', 'z']`; `strip()` bỏ ký tự xuống dòng ở dòng đầu.'''),
    dict(id="rv-file-03", topic="file", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
with open("d.txt", "w") as f:
    f.write("Hello\nUET\nVNU\n")
with open("d.txt") as f:
    a = f.read(3)
    b = f.readline()
    c = f.readlines()
print(a, b.strip(), len(c))
''',
         options=["Hel lo 2", "Hel Hello 3", "Hel UET 1", "Hello UET 1"], answer=0, verify="stdout",
         explain=r'''Các lệnh đọc nối tiếp nhau từ vị trí hiện tại trong tệp. `read(3)` đọc 3 ký tự `Hel`; `readline()` đọc **phần còn lại** của dòng đó là `lo\n`; `readlines()` đọc các dòng còn lại là `UET` và `VNU`, tức 2 dòng.'''),
    dict(id="rv-file-04", topic="file", type="output",
         q="Giả sử tệp `moi.txt` **chưa tồn tại**. Đoạn code sau in ra gì?",
         code=r'''
import os
try:
    f = open("moi.txt", "r")
    print("mở được")
except FileNotFoundError:
    f = open("moi.txt", "w")
    print("tạo mới")
print(f.mode, os.path.exists("moi.txt"))
f.close()
''',
         options=["tạo mới\nw True", "mở được\nr True", "tạo mới\nw False", "tạo mới\nr True"],
         answer=0, verify="stdout",
         explain=r'''Mở mode `r` một tệp không tồn tại sẽ ném `FileNotFoundError`, nên nhánh `except` chạy. Mode `w` thì **tạo tệp mới** nếu chưa có, vì vậy `os.path.exists` trả về `True`. Thuộc tính `f.mode` cho biết mode đang mở là `w`.'''),

    # ------------------------------------------------------------------- lib
    dict(id="rv-lib-01", topic="lib", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
import math
print(math.ceil(-2.5), math.floor(-2.5), math.trunc(-2.5), math.pow(2, 3))
''',
         options=["-2 -3 -2 8.0", "-3 -2 -2 8.0", "-2 -3 -3 8.0", "-2 -3 -2 8"], answer=0, verify="stdout",
         explain=r'''Với số âm: `ceil` làm tròn **lên** (về phía số lớn hơn) nên ra -2, `floor` làm tròn **xuống** ra -3, `trunc` chỉ cắt phần thập phân nên ra -2. `math.pow` luôn trả về `float`: `8.0`, khác với `2 ** 3` cho `8`.'''),
    dict(id="rv-lib-02", topic="lib", type="output",
         q="Đoạn code sau in ra gì?",
         code=r'''
from datetime import datetime, timedelta
d = datetime(2026, 2, 27, 9, 30)
e = d + timedelta(days=3)
print(e.strftime("%d/%m/%Y %H:%M"), (e - d).days)
''',
         options=["02/03/2026 09:30 3", "30/02/2026 09:30 3", "01/03/2026 09:30 3", "03/02/2026 09:30 3"],
         answer=0, verify="stdout",
         explain=r'''`timedelta` biểu diễn một khoảng thời gian và cộng được với `datetime`; phép cộng tự xử lý việc sang tháng. Năm 2026 không nhuận nên tháng 2 có 28 ngày: 27/02 cộng 3 ngày là 02/03. Trong `strftime`, `%d` là ngày, `%m` là tháng, `%H:%M` là giờ và phút.'''),
    dict(id="rv-lib-03", topic="lib", type="concept",
         q="DataFrame `df` của pandas có 10 hàng với nhãn chỉ số mặc định 0, 1, ..., 9. Phát biểu nào **đúng** về `df.loc[2:5]` và `df.iloc[2:5]`?",
         options=["df.loc[2:5] có 4 hàng (nhãn 2 đến 5), df.iloc[2:5] có 3 hàng (vị trí 2 đến 4)",
                  "Hai biểu thức đều trả về 3 hàng (từ 2 đến 4)",
                  "Hai biểu thức đều trả về 4 hàng (từ 2 đến 5)",
                  "df.loc[2:5] có 3 hàng (2 đến 4), df.iloc[2:5] có 4 hàng (2 đến 5)"],
         answer=0,
         explain=r'''`.loc` chọn theo **nhãn** và slice của nó **bao gồm cả biên phải**. `.iloc` chọn theo **vị trí** số nguyên và tuân theo quy ước quen thuộc của Python: slice không gồm biên phải.'''),
    dict(id="rv-lib-04", topic="lib", type="concept",
         q="Bạn có điểm thi của 500 sinh viên và muốn xem **phân phối** điểm: khoảng điểm nào có nhiều sinh viên nhất, điểm trải rộng ra sao. Theo slide, nên dùng hàm nào của `matplotlib.pyplot`?",
         options=["plt.hist (histogram)", "plt.pie (biểu đồ tròn)", "plt.plot (biểu đồ đường)", "plt.bar (biểu đồ cột)"],
         answer=0,
         explain=r'''Histogram hiển thị phân phối của một biến liên tục: tần suất theo từng khoảng giá trị (`bins`). Biểu đồ đường dành cho biến thiên theo một trục liên tục như thời gian, biểu đồ cột để so sánh các nhóm rời rạc, biểu đồ tròn để thể hiện tỉ trọng phần trong tổng.'''),
]
