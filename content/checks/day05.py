SECTIONS = [
    dict(h="Lặp theo phần tử không sửa được list", gen=[], ask=[
        dict(id="d05-t1-01", topic="loop", type="concept", level=1,
             q="Trong vòng lặp `for n in nums:`, lệnh `n = n * 2` ở thân vòng lặp làm gì?",
             options=["Chỉ cho biến vòng lặp `n` trỏ sang giá trị mới; `nums` không đổi",
                      "Nhân đôi phần tử tương ứng trong `nums`",
                      "Gây lỗi vì không được gán vào biến vòng lặp",
                      "Nhân đôi riêng phần tử cuối cùng của `nums`"],
             answer=0,
             explain=r'''Mỗi vòng, Python gán phần tử kế tiếp cho `n`. Gán lại `n` chỉ đổi biến vòng lặp, không có lệnh nào gán vào một vị trí của `nums`. Python cũng không cấm gán vào biến vòng lặp.'''),
        dict(id="d05-t1-02", topic="loop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
diem = [5, 8, 6]
for d in diem:
    d = 10
print(diem)
''',
             options=["[5, 8, 6]", "[10, 10, 10]", "[5, 8, 10]", "10"], answer=0, verify="stdout",
             explain=r'''`d = 10` chỉ gán lại biến vòng lặp ở mỗi lượt, list `diem` giữ nguyên. Chọn `[10, 10, 10]` là nghĩ rằng `d` "là" phần tử của list.'''),
        dict(id="d05-t1-03", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
nums = [3, 4, 5]
for n in nums:
    n = n + 1
print(n, nums)
''',
             options=["6 [3, 4, 5]", "5 [3, 4, 5]", "6 [4, 5, 6]", "Lỗi NameError"], answer=0, verify="stdout",
             explain=r'''Sau vòng lặp, biến `n` vẫn tồn tại và giữ giá trị gán cuối cùng: `5 + 1 = 6`. List không đổi vì không có lệnh gán vào `nums[i]`.'''),
        dict(id="d05-t1-04", topic="loop", type="concept", level=1,
             q="Muốn vòng lặp **thay đổi** được các phần tử của list `nums`, thân vòng lặp cần có lệnh dạng nào?",
             options=["Gán vào một vị trí của list: `nums[i] = ...`",
                      "Gán vào biến vòng lặp: `n = ...`",
                      "In ra: `print(n)`",
                      "Gọi `len(nums)`"],
             answer=0,
             explain=r'''Chỉ lệnh gán vào một vị trí (`nums[i] = ...`) mới đổi nội dung list, và muốn vậy thì phải biết chỉ số `i`. Gán `n = ...` chỉ đổi biến vòng lặp.'''),
        dict(id="d05-t1-05", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
ten = ["an", "binh"]
for t in ten:
    t = t.upper()
print(ten)
''',
             options=["['an', 'binh']", "['AN', 'BINH']", "['an', 'BINH']", "AN BINH"], answer=0, verify="stdout",
             explain=r'''`t.upper()` tạo chuỗi mới và lệnh gán chỉ đưa chuỗi đó vào biến `t`. Không có gì được gán vào `ten[i]`, nên list vẫn là chữ thường.'''),
        dict(id="d05-t1-06", topic="loop", type="output", level=3,
             q="Đoạn code sau in ra gì? (Chú ý: lần này không có lệnh gán biến vòng lặp.)",
             code=r'''
tab = [[1], [2]]
for hang in tab:
    hang.append(0)
print(tab)
''',
             options=["[[1, 0], [2, 0]]", "[[1], [2]]", "[[1], [2], 0]", "[[1], [2], [0]]"], answer=0, verify="stdout",
             explain=r'''Biến vòng lặp `hang` trỏ tới **chính** danh sách con trong `tab`. `append` sửa đối tượng đó, nên `tab` thấy thay đổi. Khác với `hang = ...`, vốn chỉ cho biến trỏ sang đối tượng khác.'''),
    ]),
    dict(h="Lặp theo chỉ số với range(len(lst))", gen=["loop.gen_sua_tai_cho"], ask=[
        dict(id="d05-t2-01", topic="loop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [2, 5, 1]
for i in range(len(a)):
    a[i] = a[i] - 1
print(a)
''',
             options=["[1, 4, 0]", "[2, 5, 1]", "[-1, 0, 1]", "[1, 4, 1]"], answer=0, verify="stdout",
             explain=r'''`i` chạy 0, 1, 2 và mỗi lượt gán giá trị mới vào `a[i]`, nên chính list thay đổi. `[-1, 0, 1]` là kết quả nếu nhầm trừ 1 vào chỉ số thay vì phần tử.'''),
        dict(id="d05-t2-02", topic="loop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(list(range(len([7, 8, 9, 10]))))
''',
             options=["[0, 1, 2, 3]", "[1, 2, 3, 4]", "[7, 8, 9, 10]", "[0, 1, 2, 3, 4]"], answer=0, verify="stdout",
             explain=r'''List có 4 phần tử nên `range(4)` sinh các chỉ số 0, 1, 2, 3. `range(len(lst))` cho **chỉ số**, không cho phần tử, và không gồm `len(lst)`.'''),
        dict(id="d05-t2-03", topic="loop", type="concept", level=1,
             q="Theo slide, khi chỉ cần **tính tổng** các phần tử của một list, nên lặp theo cách nào?",
             options=["Lặp theo phần tử `for x in lst`, vì chỉ cần đọc giá trị",
                      "Lặp theo chỉ số, vì cách này luôn tốt hơn",
                      "Bắt buộc dùng vòng lặp `while`",
                      "Lặp theo chỉ số, vì lặp theo phần tử không đọc được giá trị"],
             answer=0,
             explain=r'''Quy tắc của slide: ưu tiên lặp theo phần tử vì mã đơn giản hơn; chỉ dùng chỉ số khi cần sửa tại chỗ hoặc cần biết vị trí. Tính tổng chỉ cần đọc.'''),
        dict(id="d05-t2-04", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [1, 2, 3, 4, 5]
for i in range(len(a)):
    if i % 2 == 0:
        a[i] = 0
print(a)
''',
             options=["[0, 2, 0, 4, 0]", "[1, 0, 3, 0, 5]", "[0, 0, 0, 0, 0]", "[1, 2, 3, 4, 5]"], answer=0, verify="stdout",
             explain=r'''Điều kiện xét **chỉ số** `i` chẵn (0, 2, 4), không xét giá trị. `[1, 0, 3, 0, 5]` là kết quả nếu nhầm thành xét phần tử chẵn.'''),
        dict(id="d05-t2-05", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [3, 1, 4, 1]
for i in range(len(a) - 1):
    a[i] = a[i] + a[i + 1]
print(a)
''',
             options=["[4, 5, 5, 1]", "Lỗi IndexError", "[4, 5, 5, 4]", "[3, 4, 8, 9]"], answer=0, verify="stdout",
             explain=r'''`range(len(a) - 1)` dừng ở `i = 2`, nên `a[i + 1]` không bao giờ vượt chỉ số 3 và không có `IndexError`. Mỗi phần tử (trừ phần tử cuối) được cộng thêm phần tử đứng sau nó.'''),
        dict(id="d05-t2-06", topic="loop", type="bug", level=2,
             q="Hàm `tang` muốn tăng **mọi** phần tử của list thêm 1. Lỗi nằm ở đâu?",
             code=r'''
def tang(nums):
    for i in range(1, len(nums)):
        nums[i] += 1
''',
             options=["`range(1, len(nums))` bỏ qua phần tử đầu tiên (chỉ số 0)",
                      "Thiếu `return nums` nên list không đổi",
                      "`nums[i] += 1` không sửa được list",
                      "Phải viết `range(len(nums) + 1)`"],
             answer=0,
             explain=r'''Chỉ số của list bắt đầu từ 0, nên phải dùng `range(len(nums))`. Hàm sửa tại chỗ không cần `return`; còn `range(len(nums) + 1)` sẽ gây `IndexError`.'''),
    ]),
    dict(h="enumerate: lấy cả chỉ số lẫn phần tử", gen=[], ask=[
        dict(id="d05-t3-01", topic="loop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
for i, ch in enumerate("hi"):
    print(i, ch)
''',
             options=["0 h\n1 i", "1 h\n2 i", "h 0\ni 1", "(0, 'h')\n(1, 'i')"], answer=0, verify="stdout",
             explain=r'''`enumerate` mặc định đếm từ 0 và cho bộ `(chỉ số, phần tử)`, chỉ số đứng trước. Bộ đó được tách ra hai biến `i`, `ch`, nên `print` in hai giá trị chứ không in cả tuple.'''),
        dict(id="d05-t3-02", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = ["x", "y", "z"]
for i, v in enumerate(a, start=10):
    print(i, end=" ")
''',
             options=["10 11 12", "0 1 2", "10 11 12 13", "x y z"], answer=0, verify="stdout",
             explain=r'''`start=10` chỉ đổi số bắt đầu đếm; list vẫn có 3 phần tử nên in ba số 10, 11, 12.'''),
        dict(id="d05-t3-03", topic="loop", type="concept", level=1,
             q="`enumerate(lst)` lần lượt sinh ra cái gì?",
             options=["Các bộ `(chỉ số, phần tử)`, chỉ số bắt đầu từ 0",
                      "Các bộ `(phần tử, chỉ số)`",
                      "Chỉ các chỉ số 0, 1, 2, …",
                      "Một list mới đã được sắp xếp"],
             answer=0,
             explain=r'''Mỗi phần tử sinh ra là một bộ hai giá trị, chỉ số đứng **trước** phần tử. Muốn đếm từ số khác 0 thì truyền `start`.'''),
        dict(id="d05-t3-04", topic="loop", type="bug", level=3,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
a = [4, 7, 9]
for i, x in enumerate(a, start=1):
    a[i] = x * 2
print(a)
''',
             options=["Lỗi IndexError", "[8, 14, 18]", "[4, 8, 14]", "In ra [4, 8, 16]"], answer=0, verify="error:IndexError",
             explain=r'''Với `start=1`, `i` lệch 1 so với chỉ số thật. Ở lượt cuối `i = 3`, mà `a` chỉ có chỉ số 0–2, nên `a[3] = ...` gây `IndexError`. Muốn dùng `a[i]` thì phải để `start` mặc định là 0.'''),
        dict(id="d05-t3-05", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "banana"
vt = []
for i, ch in enumerate(s):
    if ch == "a":
        vt.append(i)
print(vt)
''',
             options=["[1, 3, 5]", "[2, 4, 6]", "[0, 2, 4]", "3"], answer=0, verify="stdout",
             explain=r'''Chữ `a` nằm ở các chỉ số 1, 3, 5 (đếm từ 0). `[2, 4, 6]` là kết quả nếu đếm vị trí từ 1; `3` là số lần xuất hiện chứ không phải vị trí.'''),
        dict(id="d05-t3-06", topic="loop", type="concept", level=2,
             q="So với `for i in range(len(a))`, dùng `enumerate(a)` có lợi gì?",
             options=["Có cả chỉ số lẫn phần tử mà không phải viết `a[i]`, và dùng được với mọi iterable",
                      "Lặp được trực tiếp trên số nguyên, ví dụ `enumerate(5)`",
                      "Tự sửa tại chỗ các phần tử của list",
                      "Tự bỏ qua phần tử đầu tiên"],
             answer=0,
             explain=r'''`enumerate` cho sẵn cặp (chỉ số, phần tử) và chạy được trên list, chuỗi và các iterable khác. Nó không sửa list, và `enumerate(5)` gây `TypeError` vì số nguyên không lặp được.'''),
    ]),
    dict(h="Danh sách lồng nhau và vòng lặp lồng nhau", gen=["loop.gen_dem_lap_long"], ask=[
        dict(id="d05-t4-01", topic="loop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
m = [[2, 4], [6], [8, 10, 12]]
print(len(m), len(m[2]), m[1][0])
''',
             options=["3 3 6", "6 3 6", "3 3 4", "3 2 6"], answer=0, verify="stdout",
             explain=r'''`len(m)` đếm số danh sách con (3), không đếm tổng số phần tử (6). `m[2]` có 3 phần tử, và `m[1][0]` là phần tử đầu của hàng 1: `6`.'''),
        dict(id="d05-t4-02", topic="loop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
m = [["a", "b"], ["c", "d"]]
print(m[1][0] + m[0][1])
''',
             options=["cb", "bc", "ad", "ca"], answer=0, verify="stdout",
             explain=r'''Chỉ số viết theo thứ tự hàng trước, cột sau: `m[1][0]` là `c`, `m[0][1]` là `b`. Ghép hai chuỗi được `cb`.'''),
        dict(id="d05-t4-03", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
for x in ["a", "b"]:
    for y in [1, 2, 3]:
        print(x + str(y), end=" ")
''',
             options=["a1 a2 a3 b1 b2 b3", "a1 b1 a2 b2 a3 b3", "a1 b2", "a1 a2 a3"], answer=0, verify="stdout",
             explain=r'''Với mỗi giá trị của `x`, vòng trong chạy **trọn vẹn** qua 1, 2, 3 rồi mới tới giá trị tiếp theo của `x`. `a1 b1 a2 ...` là nghĩ rằng hai vòng chạy song song.'''),
        dict(id="d05-t4-04", topic="loop", type="concept", level=1,
             q="Phát biểu nào đúng về vòng lặp lồng nhau `for a in X:` / `for b in Y:`?",
             options=["Với mỗi giá trị của `a`, vòng trong chạy trọn vẹn qua toàn bộ `Y`",
                      "Hai vòng chạy song song: `a` và `b` cùng tiến một bước",
                      "Vòng trong chỉ chạy một lần, ở lượt đầu của vòng ngoài",
                      "Vòng ngoài chạy hết trước, sau đó vòng trong mới chạy"],
             answer=0,
             explain=r'''Thân vòng ngoài chứa cả vòng trong, nên mỗi lượt của vòng ngoài là một lượt chạy đầy đủ của vòng trong. Vì vậy số lần thân vòng trong chạy là tích của hai độ dài.'''),
        dict(id="d05-t4-05", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
h = [[1, 2], [3, 4, 5]]
h[1][2] = 9
h[0] = [0]
print(h)
''',
             options=["[[0], [3, 4, 9]]", "[[0, 2], [3, 4, 9]]", "[[1, 2], [3, 9, 5]]", "[[0], [3, 9, 5]]"], answer=0, verify="stdout",
             explain=r'''`h[1][2] = 9` sửa phần tử cột 2 của hàng 1. `h[0] = [0]` thay **cả** hàng 0 bằng list mới `[0]`, chứ không chỉ sửa phần tử đầu của hàng đó.'''),
        dict(id="d05-t4-06", topic="loop", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
dem = 0
for i in range(3):
    for j in range(i, 3):
        dem += 1
print(dem)
''',
             options=["6", "9", "3", "4"], answer=0, verify="stdout",
             explain=r'''Vòng trong chạy `3 - i` lần: 3 lần khi `i = 0`, 2 lần khi `i = 1`, 1 lần khi `i = 2`, tổng là 6. `9` là kết quả nếu vòng trong luôn chạy 3 lần.'''),
    ]),
    dict(h="Slicing chỉ sao chép cấp trên cùng", gen=["list.gen_alias"], ask=[
        dict(id="d05-t5-01", topic="loop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [1, 2, 3]
b = a[:]
b.append(4)
print(a)
''',
             options=["[1, 2, 3]", "[1, 2, 3, 4]", "[4]", "None"], answer=0, verify="stdout",
             explain=r'''`a[:]` tạo một list **mới**. `append` thêm vào `b`, còn `a` vẫn là list cũ với 3 phần tử.'''),
        dict(id="d05-t5-02", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [[1, 2], [3]]
b = a[:]
b[1] = [7]
print(a)
''',
             options=["[[1, 2], [3]]", "[[1, 2], [7]]", "[[7], [3]]", "[[1, 2], [3, 7]]"], answer=0, verify="stdout",
             explain=r'''`b[1] = [7]` là thao tác trên **cấp trên cùng** của `b`: cho vị trí 1 của `b` trỏ sang list khác. List ngoài của `a` là đối tượng riêng nên không đổi.'''),
        dict(id="d05-t5-03", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [[1, 2], [3]]
b = a[:]
b[1].append(7)
print(a)
''',
             options=["[[1, 2], [3, 7]]", "[[1, 2], [3]]", "[[1, 2], [3], [7]]", "[[1, 2, 7], [3]]"], answer=0, verify="stdout",
             explain=r'''`b[1]` và `a[1]` là **cùng một** danh sách con, vì slicing chỉ sao chép cấp trên cùng. `append` đi vào bên trong danh sách con đó nên `a` cũng thấy.'''),
        dict(id="d05-t5-04", topic="loop", type="concept", level=1,
             q="Cho `x = b[:2]`, trong đó mọi phần tử của `b` là list. Thao tác nào trên `x` làm `b` **thay đổi theo**?",
             options=["`x[0][0] = 5` (sửa bên trong một danh sách con)",
                      "`x.append([5])`",
                      "`x[0] = [5]`",
                      "`x.pop()`"],
             answer=0,
             explain=r'''Ba thao tác còn lại chỉ sửa cấp trên cùng của `x`, là list mới. Chỉ thao tác đi **vào trong** một danh sách con dùng chung mới làm cả hai list cùng thấy thay đổi.'''),
        dict(id="d05-t5-05", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
b = [[0, 0], [0, 0]]
x = b[:1]
x[0][1] = 5
x.append([9, 9])
print(b, len(x))
''',
             options=["[[0, 5], [0, 0]] 2", "[[0, 0], [0, 0]] 2", "[[0, 5], [0, 0], [9, 9]] 2", "[[0, 5], [0, 0]] 3"], answer=0, verify="stdout",
             explain=r'''`x[0]` là chính `b[0]`, nên sửa `x[0][1]` làm `b[0]` đổi. `x.append` chỉ làm `x` dài thêm (từ 1 lên 2 phần tử), `b` vẫn có 2 hàng.'''),
        dict(id="d05-t5-06", topic="loop", type="concept", level=2,
             q="Vì sao nói `x = b[:]` chỉ sao chép **cấp trên cùng**?",
             options=["List ngoài là đối tượng mới, nhưng các phần tử bên trong (kể cả danh sách con) vẫn là chính các đối tượng cũ",
                      "Vì nó chỉ sao chép một nửa số phần tử",
                      "Vì `x` và `b` là cùng một đối tượng list",
                      "Vì mọi danh sách con cũng được sao chép thành list mới"],
             answer=0,
             explain=r'''Slicing tạo list ngoài mới (nên `x is b` là `False`), nhưng chỉ chép các **tham chiếu** tới phần tử. Danh sách con vì vậy được hai list dùng chung.'''),
    ]),
    dict(h="Dữ liệu bảng: dạng hàng, dạng cột", gen=["loop.gen_bang_2d"], ask=[
        dict(id="d05-t6-01", topic="loop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
tab = [[1, 2, 3], [4, 5, 6]]
print(len(tab), len(tab[0]))
''',
             options=["2 3", "3 2", "6 3", "2 6"], answer=0, verify="stdout",
             explain=r'''Ở dạng hàng, `len(tab)` là số hàng (2) và `len(tab[0])` là số phần tử của một hàng, tức số cột (3).'''),
        dict(id="d05-t6-02", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
tab = [[1, 2], [3, 4], [5, 6]]
tong = 0
for r in range(len(tab)):
    tong += tab[r][1]
print(tong)
''',
             options=["12", "9", "21", "7"], answer=0, verify="stdout",
             explain=r'''Giữ cột 1 cố định và đi qua mọi hàng `r`: `2 + 4 + 6 = 12`. `9` là tổng cột 0, `21` là tổng cả bảng.'''),
        dict(id="d05-t6-03", topic="loop", type="concept", level=1,
             q="Bảng được lưu ở **dạng cột** nghĩa là gì?",
             options=["Mỗi danh sách con chứa toàn bộ một cột của bảng",
                      "Mỗi danh sách con chứa một hàng của bảng",
                      "Bảng chỉ có đúng một cột",
                      "Các số trong mỗi cột đã được sắp xếp tăng dần"],
             answer=0,
             explain=r'''Dạng hàng: mỗi danh sách con là một hàng. Dạng cột: mỗi danh sách con là một cột. Chuyển từ dạng này sang dạng kia gọi là chuyển vị (transpose).'''),
        dict(id="d05-t6-04", topic="loop", type="output", level=2,
             q="Đoạn code muốn tính tổng **từng hàng**. Nó in ra gì?",
             code=r'''
tab = [[1, 2], [3, 4]]
kq = []
tong = 0
for hang in tab:
    for x in hang:
        tong += x
    kq.append(tong)
print(kq)
''',
             options=["[3, 10]", "[3, 7]", "[10, 10]", "[1, 2, 3, 4]"], answer=0, verify="stdout",
             explain=r'''`tong = 0` nằm ngoài vòng ngoài nên không được đặt lại cho hàng thứ hai: hàng 2 cộng tiếp từ 3 thành 10. Muốn ra `[3, 7]` phải chuyển `tong = 0` vào trong vòng ngoài.'''),
        dict(id="d05-t6-05", topic="loop", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
tab = [[1, 2], [3, 4], [5, 6]]
t = []
for c in range(2):
    cot = []
    for hang in tab:
        cot.append(hang[c])
    t.append(cot)
print(t)
''',
             options=["[[1, 3, 5], [2, 4, 6]]", "[[1, 2], [3, 4], [5, 6]]", "[[1, 2, 3], [4, 5, 6]]", "[[1, 3], [2, 4], [5, 6]]"], answer=0, verify="stdout",
             explain=r'''Vòng ngoài theo cột `c`, vòng trong gom phần tử cột `c` của mọi hàng: đây là chuyển vị. Bảng 3 hàng × 2 cột thành 2 hàng × 3 cột.'''),
        dict(id="d05-t6-06", topic="loop", type="concept", level=2,
             q="Với bảng dạng hàng `tab`, muốn lấy các phần tử của **cột** `c` thì làm thế nào?",
             options=["Đi qua mọi hàng `r` và lấy `tab[r][c]`",
                      "Viết `tab[c]`",
                      "Viết `tab[:c]`",
                      "Viết `tab[c][0]`"],
             answer=0,
             explain=r'''Ở dạng hàng, `tab[c]` là **hàng** `c`, không phải cột. Một cột nằm rải ở vị trí `c` của từng hàng, nên phải duyệt qua mọi hàng.'''),
    ]),
]
