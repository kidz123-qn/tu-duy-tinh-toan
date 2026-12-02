SECTIONS = [
    dict(h="Đệ quy với hai base case: Fibonacci", gen=[], ask=[
        dict(id="d21-t1-01", topic="rec", type="concept", level=1,
             q="Vì sao `fibo_rec` cần **hai** base case?",
             options=["Recursive case lùi về cả `n-1` lẫn `n-2`; nếu chỉ dừng ở 0 thì `fibo_rec(1)` sẽ gọi `fibo_rec(-1)`",
                      "Vì Python yêu cầu mỗi hàm đệ quy phải có hai lệnh `return`",
                      "Để hàm chạy nhanh gấp đôi",
                      "Vì hai số đầu tiên của dãy bằng nhau"],
             answer=0,
             explain=r'''Bước lùi `n-2` có thể nhảy qua 0: từ `n = 1` sẽ sang -1 rồi đi mãi về số âm. Có thêm base case `n == 1` thì mọi nhánh đều chạm điểm dừng. Hai số đầu của dãy là 0 và 1, không bằng nhau.'''),
        dict(id="d21-t1-02", topic="rec", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def F(n):
    if n == 0 or n == 1:
        return n
    return F(n - 1) + F(n - 2)

print(F(2), F(3), F(4))
''',
             options=["1 2 3", "2 3 5", "1 1 2", "2 3 4"], answer=0, verify="stdout",
             explain=r'''Dãy bắt đầu từ `F(0) = 0`, `F(1) = 1`, nên `F(2) = 1`, `F(3) = 2`, `F(4) = 3`. Chọn `2 3 5` là đếm lệch một vị trí, như thể dãy bắt đầu bằng 1, 1.'''),
        dict(id="d21-t1-03", topic="rec", type="output", level=2,
             q="Hàm có cùng công thức với Fibonacci nhưng base case khác. Đoạn code sau in ra gì?",
             code=r'''
def L(n):
    if n == 0:
        return 2
    if n == 1:
        return 1
    return L(n - 1) + L(n - 2)

print(L(4))
''',
             options=["7", "3", "4", "11"], answer=0, verify="stdout",
             explain=r'''Từ hai base case `L(0) = 2`, `L(1) = 1`: `L(2) = 3`, `L(3) = 4`, `L(4) = 7`. Chọn 3 là tính theo Fibonacci thông thường, quên rằng giá trị ở base case quyết định cả dãy.'''),
        dict(id="d21-t1-04", topic="rec", type="bug", level=2,
             q="Hàm `fibo` chỉ có base case `n == 1`. Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
def fibo(n):
    if n == 1:
        return 1
    return fibo(n - 1) + fibo(n - 2)

print(fibo(2))
''',
             options=["Lỗi RecursionError", "In ra 1", "In ra 2", "In ra 0"], answer=0,
             verify="error:RecursionError",
             explain=r'''`fibo(2)` gọi `fibo(1)` (dừng được) và `fibo(0)`. `fibo(0)` không khớp base case nên gọi tiếp `fibo(-1)`, `fibo(-2)`, … không bao giờ dừng. Thiếu base case `n == 0` cũng hỏng như thiếu `n == 1`.'''),
        dict(id="d21-t1-05", topic="rec", type="concept", level=2,
             q="Phát biểu nào **sai** về hàm `fibo_rec` của slide?",
             options=["Mỗi lời gọi với `n >= 2` chỉ gọi đệ quy đúng một lần",
                      "Hàm gần như chép lại định nghĩa toán học của dãy Fibonacci",
                      "Ở base case, hàm trả về chính `n`",
                      "`fibo_rec(0)` trả về 0"],
             answer=0,
             explain=r'''Với `n >= 2`, recursive case gọi **hai** lần: `fibo_rec(n-1)` và `fibo_rec(n-2)`, rồi cộng hai kết quả. Các phát biểu còn lại đều đúng: `if n == 0 or n == 1: return n`.'''),
        dict(id="d21-t1-06", topic="rec", type="concept", level=2,
             q="Định nghĩa đệ quy nào sau đây cần **hai** base case?",
             options=["`T(n) = T(n-1) + T(n-2)`",
                      "`S(n) = S(n-1) + n`",
                      "`P(n) = 2 * P(n-1)`",
                      "`G(n) = G(n-1) * n`"],
             answer=0,
             explain=r'''`T(n)` lùi về hai bài toán nhỏ hơn, `n-1` và `n-2`, nên cần điểm dừng ở cả hai giá trị nhỏ nhất. Ba định nghĩa còn lại chỉ lùi về `n-1`, một base case là đủ.'''),
    ]),
    dict(h="Vì sao fibo_rec chậm, và bản lặp fibo_iter", gen=["rec.gen_dem_loi_goi"], ask=[
        dict(id="d21-t2-01", topic="rec", type="concept", level=1,
             q="Nguyên nhân chính khiến `fibo_rec(n)` chạy chậm khi `n` lớn là gì?",
             options=["Cùng một giá trị bị tính lại nhiều lần, nên cây lời gọi phình to rất nhanh",
                      "Phép cộng các số lớn rất chậm",
                      "Hàm có tới hai base case phải kiểm tra",
                      "Python phải đổi `n` sang số thực ở mỗi lời gọi"],
             answer=0,
             explain=r'''`fibo_rec(5)` gọi `fibo_rec(4)` và `fibo_rec(3)`, trong khi `fibo_rec(4)` lại gọi `fibo_rec(3)` lần nữa… Số lời gọi tăng gần như theo cấp số nhân, còn việc kiểm tra base case chỉ tốn rất ít.'''),
        dict(id="d21-t2-02", topic="rec", type="concept", level=2,
             q="Biết `fibo_rec(5)` cần 15 lời gọi và `fibo_rec(6)` cần 25 lời gọi. `fibo_rec(7)` cần bao nhiêu lời gọi?",
             options=["41", "40", "35", "50"], answer=0,
             check=r'''
dem = 0

def fibo_rec(n):
    global dem
    dem += 1
    if n == 0 or n == 1:
        return n
    return fibo_rec(n-1) + fibo_rec(n-2)

fibo_rec(7)
print(dem)
''',
             explain=r'''Số lời gọi của `n` bằng số lời gọi của `n-1` cộng số lời gọi của `n-2` cộng 1 (chính nó): `25 + 15 + 1 = 41`. Chọn 40 là quên đếm chính lời gọi `fibo_rec(7)`.'''),
        dict(id="d21-t2-03", topic="rec", type="output", level=3,
             q="Mỗi lời gọi in giá trị `n` của nó. Đoạn code sau in ra gì?",
             code=r'''
def F(n):
    print(n, end=" ")
    if n <= 1:
        return n
    return F(n - 1) + F(n - 2)

F(3)
''',
             options=["3 2 1 0 1", "3 2 1 0", "3 2 1 1 0", "0 1 1 2 3"], answer=0, verify="stdout",
             explain=r'''`F(3)` gọi `F(2)` trước, `F(2)` gọi `F(1)` rồi `F(0)`; xong nhánh đó mới tới `F(1)` của `F(3)`. Số 1 xuất hiện hai lần vì `F(1)` bị tính lại. Chọn `3 2 1 0` là nghĩ mỗi giá trị chỉ được tính một lần.'''),
        dict(id="d21-t2-04", topic="rec", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = 0
b = 1
for i in range(2, 5):
    t = a
    a = b
    b = a + t
    print(b, end=" ")
''',
             options=["1 2 3", "1 2 3 5", "2 3 5", "1 1 2"], answer=0, verify="stdout",
             explain=r'''Vòng lặp chạy với `i` = 2, 3, 4 và cuối mỗi vòng `b = F(i)`: in 1, 2, 3. Chọn `1 2 3 5` là nghĩ `range(2, 5)` gồm cả 5.'''),
        dict(id="d21-t2-05", topic="rec", type="bug", level=2,
             q="Đoạn code muốn tính `F(5) = 5` nhưng bỏ mất biến `t`. Nó in ra gì?",
             code=r'''
a = 0
b = 1
for i in range(2, 6):
    a = b
    b = a + a
print(b)
''',
             options=["16", "5", "8", "Lỗi NameError"], answer=0, verify="stdout",
             explain=r'''Sau `a = b`, giá trị cũ của `a` đã mất nên `b = a + a` chỉ nhân đôi `b`: 2, 4, 8, 16. Phải lưu `t = a` trước khi gán `a = b` thì mới cộng được hai số Fibonacci liền trước.'''),
        dict(id="d21-t2-06", topic="rec", type="concept", level=1,
             q="So sánh `fibo_rec` và `fibo_iter`, phát biểu nào đúng?",
             options=["`fibo_rec` dễ viết vì sát định nghĩa nhưng chậm; `fibo_iter` phải nghĩ kỹ hơn về `a`, `b`, `t` nhưng hiệu quả hơn nhiều",
                      "`fibo_iter` cho kết quả khác `fibo_rec` khi `n` lớn",
                      "`fibo_rec` nhanh hơn vì không có vòng lặp",
                      "`fibo_iter` cũng tính lại một giá trị nhiều lần như `fibo_rec`"],
             answer=0,
             explain=r'''Hai hàm cho cùng kết quả. Bản lặp không tính lại gì, mỗi vòng chỉ tiến một bước, đổi lại phải nghĩ về giới hạn lặp và ý nghĩa của các biến. Không có vòng lặp không có nghĩa là nhanh hơn.'''),
    ]),
    dict(h="Dữ liệu lồng nhau: vòng for lồng là không đủ", gen=[], ask=[
        dict(id="d21-t3-01", topic="rec", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
ds = ['a', ['b', 'c'], 'd']
print(len(ds))
''',
             options=["3", "4", "5", "2"], answer=0, verify="stdout",
             explain=r'''Ở cấp ngoài cùng, list con `['b', 'c']` chỉ là **một** phần tử, nên `ds` có 3 phần tử. Chọn 4 là đếm cả các chuỗi bên trong list con.'''),
        dict(id="d21-t3-02", topic="rec", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
for x in [5, [6, 7], "8"]:
    print(isinstance(x, list), end=" ")
''',
             options=["False True False", "False True True", "True True True", "False False False"], answer=0, verify="stdout",
             explain=r'''`isinstance(x, list)` chỉ đúng khi `x` là một list. Số 5 và chuỗi `"8"` đều không phải list; chuỗi cũng duyệt được bằng `for` nhưng vẫn không phải list.'''),
        dict(id="d21-t3-03", topic="rec", type="output", level=2,
             q="Hàm xử lý được **một** mức lồng. Đoạn code sau in ra gì?",
             code=r'''
def in_v2(ds):
    for item in ds:
        if isinstance(item, list):
            for sub in item:
                print(sub)
        else:
            print(item)

in_v2(['A', ['B', ['C', 'D']], 'E'])
''',
             options=["A\nB\n['C', 'D']\nE", "A\nB\nC\nD\nE", "A\n['B', ['C', 'D']]\nE", "A\nB\nE"],
             answer=0, verify="stdout",
             explain=r'''Vòng `for` bên trong duyệt list con `['B', ['C', 'D']]`, nhưng `['C', 'D']` sâu thêm một mức nên bị in nguyên dạng list. Muốn in được C, D phải thêm một vòng `for` nữa.'''),
        dict(id="d21-t3-04", topic="rec", type="concept", level=1,
             q="Vì sao không thể viết sẵn chương trình in mục lục có độ sâu **bất kỳ** chỉ bằng các vòng `for` lồng nhau?",
             options=["Mỗi vòng `for` lồng thêm chỉ xử lý thêm một mức, mà ta không biết trước dữ liệu lồng sâu bao nhiêu",
                      "Vì vòng `for` không duyệt được list chứa chuỗi",
                      "Vì `isinstance` chỉ dùng được trong hàm đệ quy",
                      "Vì các vòng `for` lồng nhau luôn gây `IndexError`"],
             answer=0,
             explain=r'''Số vòng lặp lồng nhau phải viết sẵn trong code, còn độ sâu của dữ liệu thì chỉ biết khi chạy. Vòng `for` vẫn duyệt được list chứa chuỗi và `isinstance` dùng được ở bất kỳ đâu.'''),
        dict(id="d21-t3-05", topic="rec", type="concept", level=2,
             q="Hàm `print_outline_v2` (một vòng `for` ngoài, một vòng `for` trong) in đúng mọi mục của list nào?",
             options=["`['A', ['B', 'C'], 'D']`",
                      "`['A', ['B', ['C']]]`",
                      "`[['A', ['B']]]`",
                      "`['A', [['B']]]`"],
             answer=0,
             explain=r'''`print_outline_v2` chỉ xử lý được list con nằm trực tiếp trong list ngoài. Ba list còn lại đều có một list con nằm sâu hai mức, phần đó sẽ bị in nguyên dạng list.'''),
        dict(id="d21-t3-06", topic="rec", type="output", level=2,
             q="Đoạn code muốn đếm mọi chuỗi trong mục lục. Nó in ra gì?",
             code=r'''
muc = ['Mở đầu', ['1.1', '1.2', ['a', 'b']], 'Kết']
dem = 0
for item in muc:
    if isinstance(item, list):
        dem += len(item)
    else:
        dem += 1
print(dem)
''',
             options=["5", "6", "3", "4"], answer=0, verify="stdout",
             explain=r'''`len(item)` của list con là 3, vì `['a', 'b']` chỉ được tính là một phần tử. Tổng là `1 + 3 + 1 = 5`, chưa bằng 6 chuỗi thật sự: đây là giới hạn của cách chỉ xử lý một mức lồng.'''),
    ]),
    dict(h="In mục lục bằng đệ quy", gen=["rec.gen_long_nhau"], ask=[
        dict(id="d21-t4-01", topic="rec", type="output", level=1,
             q="Lời gọi đầu tiên bắt đầu ở mức 1. Đoạn code sau in ra gì?",
             code=r'''
def in_ml(ds, level):
    for item in ds:
        if isinstance(item, list):
            in_ml(item, level + 1)
        else:
            print('.' * level + item)

in_ml(['X', ['Y', 'Z']], 1)
''',
             options=[".X\n..Y\n..Z", "X\n.Y\n.Z", ".X\n.Y\n.Z", ".X\n..Y\n...Z"], answer=0, verify="stdout",
             explain=r'''Lời gọi đầu có `level = 1` nên `X` có một dấu chấm. List con được xử lý bằng lời gọi với `level + 1 = 2`, nên cả `Y` lẫn `Z` cùng có hai dấu chấm vì chúng ở cùng một list con.'''),
        dict(id="d21-t4-02", topic="rec", type="concept", level=1,
             q="Trong `print_outline_rec`, khi `isinstance(item, list)` cho `True` thì hàm làm gì?",
             options=["Gọi lại chính hàm trên `item` với `level+1` (recursive case)",
                      "In `item` với mức thụt lề hiện tại (base case)",
                      "Dừng hàm ngay lập tức",
                      "Bỏ qua `item` và xét phần tử tiếp theo"],
             answer=0,
             explain=r'''`item` là một mục lục con nên được giao cho chính hàm xử lý, ở mức sâu hơn một bậc. In ra là việc của base case, khi `item` là chuỗi.'''),
        dict(id="d21-t4-03", topic="rec", type="concept", level=2,
             q="Gọi `print_outline_rec(outline, 0)` với `outline = ['A', [], ['B', ['C']]]`. Hàm được gọi tổng cộng bao nhiêu lần (kể cả lần đầu)?",
             options=["4", "3", "2", "5"], answer=0,
             check=r'''
dem = 0

def print_outline_rec(outline, level):
    global dem
    dem += 1
    for item in outline:
        if isinstance(item, list):
            print_outline_rec(item, level+1)

print_outline_rec(['A', [], ['B', ['C']]], 0)
print(dem)
''',
             explain=r'''Có 3 list con: `[]`, `['B', ['C']]` và `['C']`; mỗi list con, kể cả list rỗng, gây một lời gọi. Cộng lời gọi ban đầu là 4. Chọn 3 là quên lời gọi ban đầu hoặc bỏ qua list rỗng.'''),
        dict(id="d21-t4-04", topic="rec", type="bug", level=2,
             q="Hàm muốn thụt lề theo mức nhưng có lỗi. Đoạn code in ra gì?",
             code=r'''
def in_ml(ds, level):
    for item in ds:
        if isinstance(item, list):
            in_ml(item, level)
        else:
            print('-' * level + item)

in_ml(['A', ['B', ['C']]], 0)
''',
             options=["A\nB\nC", "A\n-B\n--C", "A\n['B', ['C']]", "Lỗi RecursionError"], answer=0, verify="stdout",
             explain=r'''Lời gọi đệ quy truyền nguyên `level` thay vì `level + 1`, nên mọi mục đều ở mức 0. Hàm vẫn dừng vì mỗi lời gọi xử lý một list con nhỏ hơn, nên không có `RecursionError`.'''),
        dict(id="d21-t4-05", topic="rec", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def do_sau(ds):
    m = 0
    for x in ds:
        if isinstance(x, list):
            m = max(m, do_sau(x))
    return m + 1

print(do_sau(['a', ['b', ['c']], ['d']]))
''',
             options=["3", "2", "4", "1"], answer=0, verify="stdout",
             explain=r'''Mỗi tầng lấy độ sâu lớn nhất của các list con rồi cộng 1: `['c']` là 1, `['b', ['c']]` là 2, `['d']` là 1, list ngoài là `max(2, 1) + 1 = 3`. Chọn 4 là đếm số lời gọi chứ không phải độ sâu.'''),
        dict(id="d21-t4-06", topic="rec", type="concept", level=2,
             q="Phát biểu nào **sai** về `print_outline_rec`?",
             options=["Muốn xử lý mục lục sâu hơn thì phải thêm một vòng `for` vào hàm",
                      "Cùng một đoạn mã xử lý được mục lục lồng sâu bao nhiêu cũng được",
                      "Phần tử là chuỗi không gây thêm lời gọi đệ quy nào",
                      "Mỗi list con, ở bất kỳ độ sâu nào, gây thêm đúng một lời gọi"],
             answer=0,
             explain=r'''Đây chính là điểm mạnh của bản đệ quy: list con sâu hơn được xử lý bằng một lời gọi nữa, không phải viết thêm vòng lặp. Thêm vòng `for` là cách của `print_outline_v2`.'''),
    ]),
    dict(h="Mẫu lập trình đệ quy và chia để trị", gen=[], ask=[
        dict(id="d21-t5-01", topic="rec", type="concept", level=1,
             q="Trong mẫu lập trình đệ quy, bước **kết hợp** (recombine) của bài toán giai thừa `n!` là gì?",
             options=["Nhân kết quả `(n-1)!` với `n`",
                      "Cộng hai kết quả `F(n-1)` và `F(n-2)`",
                      "Trả về 1 khi `n == 0`",
                      "Chuyển bài toán `n` thành bài toán `n-1`"],
             answer=0,
             explain=r'''Sau khi gọi đệ quy để có `(n-1)!`, ta kết hợp bằng cách nhân với `n`. Trả về 1 khi `n == 0` là base case, còn chuyển `n` thành `n-1` là bước phân rã.'''),
        dict(id="d21-t5-02", topic="rec", type="concept", level=1,
             q="Bài toán Fibonacci `F(n)` được **phân rã** thành gì, và **kết hợp** thế nào?",
             options=["Hai bài toán `n-1` và `n-2`; cộng hai kết quả",
                      "Một bài toán `n-1`; nhân kết quả với `n`",
                      "Hai bài toán `n-1` và `n-2`; nhân hai kết quả",
                      "Một bài toán `n // 2`; cộng thêm 1"],
             answer=0,
             explain=r'''Theo bảng của slide, Fibonacci cần cả `F(n-1)` lẫn `F(n-2)` rồi cộng lại. "Một bài toán `n-1`, nhân với `n`" là của giai thừa.'''),
        dict(id="d21-t5-03", topic="rec", type="output", level=2,
             q="Hàm chia list làm hai nửa. Đoạn code sau in ra gì?",
             code=r'''
def f(ds):
    if len(ds) == 1:
        return ds[0]
    giua = len(ds) // 2
    return f(ds[:giua]) - f(ds[giua:])

print(f([8, 3, 2, 1]))
''',
             options=["4", "2", "6", "14"], answer=0, verify="stdout",
             explain=r'''Nửa trái `[8, 3]` cho `8 - 3 = 5`, nửa phải `[2, 1]` cho `2 - 1 = 1`, kết hợp lại được `5 - 1 = 4`. Chọn 2 là trừ lần lượt từ trái sang `8 - 3 - 2 - 1`, bỏ qua cách chia đôi.'''),
        dict(id="d21-t5-04", topic="rec", type="bug", level=3,
             q="Hàm chia để trị sau có base case là list rỗng. Chạy đoạn code thì điều gì xảy ra?",
             code=r'''
def tong(ds):
    if len(ds) == 0:
        return 0
    giua = len(ds) // 2
    return tong(ds[:giua]) + tong(ds[giua:])

print(tong([5, 6]))
''',
             options=["Lỗi RecursionError", "In ra 11", "In ra 0", "Lỗi IndexError"], answer=0,
             verify="error:RecursionError",
             explain=r'''Với list một phần tử, `giua = 0` nên `ds[giua:]` vẫn là chính list đó: lời gọi không tiến về base case. Cần thêm base case cho list một phần tử thì mỗi bước mới thật sự nhỏ đi.'''),
        dict(id="d21-t5-05", topic="rec", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def gap_doi(ds):
    if ds == []:
        return []
    return [ds[0] * 2] + gap_doi(ds[1:])

print(gap_doi([1, 2, 3]))
''',
             options=["[2, 4, 6]", "[6, 4, 2]", "[1, 2, 3, 1, 2, 3]", "[2]"], answer=0, verify="stdout",
             explain=r'''Phân rã thành phần tử đầu và phần còn lại; kết hợp bằng cách ghép `[ds[0] * 2]` vào **trước** kết quả của phần còn lại, nên thứ tự được giữ. Base case của bài toán tạo list trả về `[]`.'''),
        dict(id="d21-t5-06", topic="rec", type="bug", level=2,
             q="Hàm `f` muốn tính tổng các phần tử của `ds`. Nó thiếu bước nào của mẫu đệ quy?",
             code=r'''
def f(ds):
    if ds == []:
        return 0
    f(ds[1:])
    return ds[0]
''',
             options=["Bước kết hợp: kết quả của `f(ds[1:])` bị bỏ đi",
                      "Base case",
                      "Bước phân rã dữ liệu",
                      "Không thiếu bước nào, hàm đúng"],
             answer=0,
             explain=r'''Hàm có base case và có phân rã `ds[1:]`, nhưng không dùng kết quả của lời gọi đệ quy nên chỉ trả về phần tử đầu. Sửa: `return ds[0] + f(ds[1:])`.'''),
    ]),
]
