SECTIONS = [
    dict(h="Tuple là gì?", gen=[], ask=[
        dict(id="d09-t1-01", topic="list", type="concept", level=1,
             q="Tuple là gì?",
             options=["Tập hợp có thứ tự và bất biến: tạo xong thì không đổi được phần tử",
                      "Tập hợp không có thứ tự, không truy cập được bằng chỉ số",
                      "Một list đã được sắp xếp tăng dần",
                      "Tập hợp chỉ chứa được các phần tử cùng kiểu"],
             answer=0,
             explain=r'''Tuple viết trong `( )`, có thứ tự nên dùng được chỉ số và slicing, và có thể trộn kiểu như `("An", 20, "CS")`. Khác biệt chính so với list là tuple bất biến (immutable).'''),
        dict(id="d09-t1-02", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
info = ("Lan", 19, "CNTT")
print(info[1] + 1, info[0][0])
''',
             options=["20 L", "20 Lan", "Lỗi TypeError", "Lỗi IndexError"], answer=0, verify="stdout",
             explain=r'''Đọc phần tử tuple không làm thay đổi tuple, nên `info[1] + 1` tính bình thường ra 20. `info[0]` là chuỗi `"Lan"`, và chỉ số `[0]` tiếp theo lấy ký tự đầu của chuỗi đó.'''),
        dict(id="d09-t1-03", topic="list", type="bug", level=1,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
toa_do = (21.03, 105.83)
print(toa_do[2])
''',
             options=["Lỗi IndexError", "In ra: 105.83", "Lỗi TypeError", "In ra: None"], answer=0, verify="error:IndexError",
             explain=r'''Tuple có 2 phần tử chỉ có chỉ số 0 và 1, nên `toa_do[2]` gây `IndexError` giống hệt list. Đọc theo chỉ số thì tuple hoàn toàn được phép, nên không phải `TypeError`.'''),
        dict(id="d09-t1-04", topic="list", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
diem = (8, 7, 9)
tong = 0
for d in diem:
    tong += d
print(tong, max(diem))
''',
             options=["24 9", "Lỗi TypeError", "24 8", "(8, 7, 9) 9"], answer=0, verify="stdout",
             explain=r'''Tuple đọc được giống list: duyệt bằng `for`, dùng `max`, `len`, `in`. Bất biến chỉ có nghĩa là không sửa được phần tử, không cản việc đọc.'''),
        dict(id="d09-t1-05", topic="list", type="concept", level=2,
             q="Phát biểu nào **sai** về tuple?",
             options=["Có thể gán `t[0] = 1` để đổi phần tử đầu",
                      "Dùng được chỉ số và slicing như list",
                      "Có thể chứa các phần tử khác kiểu nhau",
                      "`tuple(ds)` đổi list `ds` thành một tuple"],
             answer=0,
             explain=r'''Tuple bất biến nên `t[0] = 1` gây `TypeError`. Ba phát biểu còn lại đều đúng: đọc tuple giống list, tuple trộn kiểu được, và `tuple([1, 2, 3])` cho `(1, 2, 3)`.'''),
        dict(id="d09-t1-06", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = (3) * 2
b = (3,) * 2
print(a, b)
''',
             options=["6 (3, 3)", "(3, 3) (3, 3)", "6 (6,)", "(6,) (3, 3)"], answer=0, verify="stdout",
             explain=r'''Không có dấu phẩy thì `(3)` chỉ là số 3, nên `a` là 6. `(3,)` là tuple một phần tử, và nhân tuple với 2 là lặp nó thành `(3, 3)`.'''),
    ]),
    dict(h="Gán nhiều biến (unpacking) và hoán đổi", gen=["list.gen_tuple_mo_goi"], ask=[
        dict(id="d09-t2-01", topic="list", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
sv = ("Minh", 20, "AI")
ten, tuoi, nganh = sv
print(nganh, tuoi)
''',
             options=["AI 20", "Minh 20", "20 AI", "AI Minh"], answer=0, verify="stdout",
             explain=r'''Các biến nhận phần tử theo đúng thứ tự: `ten = "Minh"`, `tuoi = 20`, `nganh = "AI"`. Dòng `print` in `nganh` trước rồi tới `tuoi`.'''),
        dict(id="d09-t2-02", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a, b, c = 1, 2, 3
a, b, c = c, a, b
print(a, b, c)
''',
             options=["3 1 2", "3 3 3", "3 2 1", "2 3 1"], answer=0, verify="stdout",
             explain=r'''Vế phải được tính xong thành tuple `(3, 1, 2)` **trước**, rồi mới gán lần lượt cho `a`, `b`, `c`. Chọn `3 3 3` là tưởng Python gán từng biến một và dùng giá trị vừa gán.'''),
        dict(id="d09-t2-03", topic="list", type="concept", level=1,
             q="Vì sao `a, b = b, a` hoán đổi được hai biến mà không cần biến tạm?",
             options=["Vế phải `b, a` được tính thành một tuple trước, rồi mới gán lần lượt vào `a` và `b`",
                      "Python gán `a = b` trước, rồi gán `b = a`",
                      "Vì `a` và `b` trở thành alias của nhau",
                      "Vì Python tự sắp xếp lại hai giá trị"],
             answer=0,
             explain=r'''Cả hai giá trị cũ được "gói" vào tuple trước khi có lệnh gán nào chạy, nên không giá trị nào bị mất. Nếu gán `a = b` rồi `b = a` như hai lệnh riêng thì cả hai cùng thành giá trị cũ của `b`.'''),
        dict(id="d09-t2-04", topic="list", type="bug", level=1,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
a, b, c = (4, 5)
print(a, b, c)
''',
             options=["Lỗi ValueError", "In ra: 4 5 None", "In ra: 4 5 0", "Lỗi IndexError"], answer=0, verify="error:ValueError",
             explain=r'''Số biến phải bằng số phần tử. Có 3 biến mà tuple chỉ có 2 phần tử nên Python ném `ValueError`, chứ không tự điền `None` cho biến còn thiếu.'''),
        dict(id="d09-t2-05", topic="list", type="output", level=2,
             q="Bạn muốn hoán đổi `x` và `y` bằng hai lệnh gán riêng. Đoạn code sau in ra gì?",
             code=r'''
x, y = 5, 8
x = y
y = x
print(x, y)
''',
             options=["8 8", "8 5", "5 8", "5 5"], answer=0, verify="stdout",
             explain=r'''Sau `x = y`, giá trị 5 cũ của `x` đã mất, nên `y = x` chỉ gán lại 8. Muốn hoán đổi phải viết một lệnh `x, y = y, x`.'''),
        dict(id="d09-t2-06", topic="list", type="concept", level=1,
             q="Cho `p = (3, 4)`. Lệnh nào gán `x = 3` và `y = 4`?",
             options=["`x, y = p`", "`x, y, z = p`", "`(x, y) == p`", "`x = y = p`"],
             answer=0,
             explain=r'''Mở tuple cần đúng 2 biến cho 2 phần tử. `x, y, z = p` gây `ValueError`, `==` chỉ so sánh chứ không gán, còn `x = y = p` cho cả hai biến cùng là tuple `(3, 4)`.'''),
    ]),
    dict(h="Hàm trả về nhiều giá trị", gen=[], ask=[
        dict(id="d09-t3-01", topic="list", type="concept", level=1,
             q="Lệnh `return a, b` trong một hàm trả về gì?",
             options=["**Một** tuple gồm hai phần tử `(a, b)`",
                      "Hai giá trị riêng biệt, phải gọi hàm hai lần để lấy",
                      "Chỉ `a`; phần `b` bị bỏ qua",
                      "Một list `[a, b]`"],
             answer=0,
             explain=r'''Dấu phẩy tạo tuple, nên `return a, b` giống `return (a, b)`. Người gọi có thể giữ nguyên tuple hoặc mở ra bằng `x, y = f()`.'''),
        dict(id="d09-t3-02", topic="list", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def doi_phut(tong_phut):
    return tong_phut // 60, tong_phut % 60

gio, phut = doi_phut(135)
print(gio, phut)
''',
             options=["2 15", "(2, 15)", "2.25 15", "15 2"], answer=0, verify="stdout",
             explain=r'''Hàm trả về tuple `(2, 15)` và lệnh gán mở nó ra hai biến, nên `print` in hai số chứ không in cả tuple. `//` là chia lấy phần nguyên nên ra 2, không phải 2.25.'''),
        dict(id="d09-t3-03", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def min_max(ds):
    return min(ds), max(ds)

kq = min_max([4, 9, 2])
print(kq, kq[1])
''',
             options=["(2, 9) 9", "[2, 9] 9", "(2, 9) 2", "2 9 9"], answer=0, verify="stdout",
             explain=r'''Gán cho **một** biến thì `kq` giữ nguyên cả tuple `(2, 9)`. `kq[1]` là phần tử thứ hai, tức giá trị lớn nhất 9.'''),
        dict(id="d09-t3-04", topic="list", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
def toa_do():
    return 1, 2, 3

x, y = toa_do()
''',
             options=["Lỗi ValueError", "`x` nhận 1, `y` nhận 2, số 3 bị bỏ qua", "`x` nhận 1, `y` nhận `(2, 3)`", "Lỗi TypeError"],
             answer=0, verify="error:ValueError",
             explain=r'''Hàm trả về một tuple 3 phần tử, nhưng vế trái chỉ có 2 biến nên Python ném `ValueError`. Phải viết `x, y, z = toa_do()` hoặc giữ cả tuple trong một biến.'''),
        dict(id="d09-t3-05", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def xep_hang(diem):
    if diem >= 8:
        return "Giỏi", True
    return "Chưa giỏi", False

ten, dat = xep_hang(7.5)
print(ten, dat)
''',
             options=["Chưa giỏi False", "Giỏi True", "('Chưa giỏi', False)", "Chưa giỏi"], answer=0, verify="stdout",
             explain=r'''`7.5 >= 8` sai nên hàm tới `return` thứ hai, trả về tuple `("Chưa giỏi", False)`. Tuple được mở vào `ten` và `dat` nên in hai giá trị cách nhau dấu cách.'''),
        dict(id="d09-t3-06", topic="list", type="concept", level=2,
             q="Hàm `f()` kết thúc bằng `return tong, tb`. Bên ngoài viết `kq = f()`. Muốn lấy giá trị `tb`, viết gì?",
             options=["`kq[1]`", "`kq.tb`", "`kq[2]`", "`tb`, vì hàm đã tạo biến `tb`"],
             answer=0,
             explain=r'''`kq` là tuple `(tong, tb)`, nên `tb` nằm ở chỉ số 1. Biến `tb` trong hàm là biến cục bộ, ra ngoài hàm thì không còn tên đó.'''),
    ]),
    dict(h="enumerate và vòng for trên các tuple", gen=[], ask=[
        dict(id="d09-t4-01", topic="list", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
for cap in enumerate(["x", "y"]):
    print(cap)
''',
             options=["(0, 'x')\n(1, 'y')", "0 x\n1 y", "(1, 'x')\n(2, 'y')", "('x', 0)\n('y', 1)"], answer=0, verify="stdout",
             explain=r'''`enumerate` sinh ra các tuple `(chỉ số, phần tử)`. Ở đây chỉ có một biến `cap` nên nó giữ nguyên cả tuple; phải viết `for i, ch in ...` thì tuple mới được mở thành hai giá trị.'''),
        dict(id="d09-t4-02", topic="list", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
diem = [("An", 7), ("Bình", 9), ("Chi", 8)]
for ten, d in diem:
    if d > 7:
        print(ten)
''',
             options=["Bình\nChi", "An\nBình\nChi", "Bình", "9\n8"], answer=0, verify="stdout",
             explain=r'''Mỗi lượt lặp mở một tuple thành `ten` và `d`. Chỉ Bình (9) và Chi (8) có điểm lớn hơn 7; An có đúng 7 nên không thoả `d > 7`.'''),
        dict(id="d09-t4-03", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
hang = [("bút", 3, 5000), ("vở", 2, 12000)]
tong = 0
for ten, sl, gia in hang:
    tong += sl * gia
print(tong)
''',
             options=["39000", "17000", "5", "Lỗi ValueError"], answer=0, verify="stdout",
             explain=r'''Mỗi tuple có 3 phần tử nên mở được thành 3 biến. Tổng tiền là `3 * 5000 + 2 * 12000 = 39000`; `17000` là chỉ cộng đơn giá mà quên nhân số lượng.'''),
        dict(id="d09-t4-04", topic="list", type="concept", level=2,
             q="Trong vòng `for ten, diem in bang_diem:`, mỗi phần tử của `bang_diem` phải có dạng gì thì code mới chạy?",
             options=["Một tuple (hoặc dãy) có đúng 2 phần tử",
                      "Một số nguyên",
                      "Một tuple có số phần tử tuỳ ý",
                      "Một chuỗi gồm đúng 2 từ"],
             answer=0,
             explain=r'''Mỗi lượt, Python mở phần tử hiện tại vào hai biến, nên phần tử phải có đúng 2 phần tử con, ví dụ `("An", 9.0)`. Khác số lượng thì gây `ValueError`.'''),
        dict(id="d09-t4-05", topic="list", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
ds = [("An", 9.0, "K68"), ("Bình", 8.5, "K69")]
for ten, diem in ds:
    print(ten)
''',
             options=["Lỗi ValueError", "In ra: An, rồi Bình", "In ra: An", "Lỗi TypeError"], answer=0, verify="error:ValueError",
             explain=r'''Mỗi tuple có 3 phần tử nhưng vòng `for` chỉ mở ra 2 biến, nên ngay lượt đầu đã gây `ValueError`. Sửa thành `for ten, diem, lop in ds:`.'''),
        dict(id="d09-t4-06", topic="list", type="concept", level=2,
             q="Vòng `for ten, diem in bang_diem:` tương đương với cách viết nào?",
             options=["`for cap in bang_diem:` rồi trong thân viết `ten, diem = cap`",
                      "`for ten in bang_diem:` lồng bên trong `for diem in bang_diem:`",
                      "`ten, diem = bang_diem` rồi mới chạy vòng `for`",
                      "`for cap in bang_diem:` rồi viết `ten = cap` và `diem = cap`"],
             answer=0,
             explain=r'''Mỗi lượt lấy một tuple rồi mở nó ra hai biến, đúng như lệnh unpacking thường. Hai vòng lồng nhau sẽ duyệt mọi cặp phần tử, hoàn toàn khác nghĩa.'''),
    ]),
    dict(h="Tuple hay list?", gen=[], ask=[
        dict(id="d09-t5-01", topic="list", type="concept", level=1,
             q="Dữ liệu nào nên lưu bằng **tuple** hơn là list?",
             options=["Ngày sinh (ngày, tháng, năm) của một sinh viên",
                      "Danh sách sinh viên đăng ký môn, thêm bớt liên tục",
                      "Hàng đợi khách hàng ở quầy",
                      "Các điểm kiểm tra, thêm mới sau mỗi bài"],
             answer=0,
             explain=r'''Ngày sinh là một "gói" cố định đúng 3 phần tử và không nên bị sửa nhầm, giống toạ độ hay màu RGB. Ba dữ liệu còn lại cần thêm bớt nên hợp với list.'''),
        dict(id="d09-t5-02", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
ds = [4, 5]
t = tuple(ds)
ds.append(6)
print(t, list(t) + [6])
''',
             options=["(4, 5) [4, 5, 6]", "(4, 5, 6) [4, 5, 6]", "(4, 5) (4, 5, 6)", "[4, 5] [4, 5, 6]"],
             answer=0, verify="stdout",
             explain=r'''`tuple(ds)` tạo một tuple mới từ các phần tử lúc đó, không gắn với `ds`, nên thêm vào `ds` không làm `t` đổi. `list(t)` đổi ngược lại thành list để nối được với `[6]`.'''),
        dict(id="d09-t5-03", topic="list", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
mau = (255, 0, 0)
mau = (mau[0], 128, mau[2])
print(mau)
''',
             options=["(255, 128, 0)", "Lỗi TypeError", "(255, 0, 0)", "[255, 128, 0]"], answer=0, verify="stdout",
             explain=r'''Đây không phải gán vào phần tử của tuple, mà là tạo một tuple **mới** rồi cho tên `mau` trỏ tới nó, nên không có lỗi. Muốn "sửa" tuple thì làm đúng như vậy.'''),
        dict(id="d09-t5-04", topic="list", type="concept", level=1,
             q="Theo bảng so sánh, **kích thước** của tuple và list khác nhau thế nào?",
             options=["Tuple cố định; list thay đổi được",
                      "Tuple thay đổi được; list cố định",
                      "Cả hai đều cố định sau khi tạo",
                      "Tuple chỉ chứa được tối đa 2 phần tử"],
             answer=0,
             explain=r'''List thêm bớt được bằng `append`, `remove`...; tuple không có các phương thức đó nên số phần tử cố định. Tuple dài bao nhiêu cũng được, ví dụ `(255, 200, 0)` có 3 phần tử.'''),
        dict(id="d09-t5-05", topic="list", type="concept", level=2,
             q="Ngoài việc không bị sửa nhầm, bài học nêu thêm điều gì tuple làm được mà list **không** làm được?",
             options=["Làm key của dictionary",
                      "Chứa các phần tử trùng nhau",
                      "Truy cập phần tử bằng chỉ số âm",
                      "Dùng được trong vòng lặp `for`"],
             answer=0,
             explain=r'''Tuple bất biến nên dùng được làm key của dictionary (sẽ học ở Ngày 10). Ba khả năng còn lại thì cả tuple lẫn list đều có.'''),
        dict(id="d09-t5-06", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
diem = [(1, 2), (3, 4)]
diem.append((5, 6))
diem[0] = (0, 0)
print(diem)
''',
             options=["[(0, 0), (3, 4), (5, 6)]", "Lỗi TypeError", "[(1, 2), (3, 4), (5, 6)]", "[(0, 0), (3, 4)]"],
             answer=0, verify="stdout",
             explain=r'''`diem` là list nên thêm phần tử hay thay cả một phần tử đều được, kể cả khi phần tử là tuple. Chỉ việc sửa bên trong một tuple, như `diem[0][0] = 9`, mới gây lỗi.'''),
    ]),
    dict(h="List comprehension", gen=["list.gen_comprehension"], ask=[
        dict(id="d09-t6-01", topic="list", type="concept", level=2,
             q="Cách đọc đúng của `[x * 10 for x in ds if x > 2]` là gì?",
             options=["Duyệt từng `x` trong `ds`, giữ lại `x` thoả `x > 2`, rồi tính `x * 10` cho mỗi `x` được giữ",
                      "Tính `x * 10` cho mọi `x`, rồi giữ lại các kết quả lớn hơn 2",
                      "Kiểm tra `x > 2` một lần duy nhất trước khi duyệt `ds`",
                      "Tính `x * 10` một lần, rồi lặp lại giá trị đó cho mọi phần tử"],
             answer=0,
             explain=r'''Đọc `for` trước, `if` sau, cuối cùng mới tới biểu thức đứng đầu. Điều kiện xét trên `x` gốc chứ không xét trên kết quả `x * 10`; với `ds = [1, 3]` kết quả là `[30]`, không phải `[10, 30]`.'''),
        dict(id="d09-t6-02", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
tu = ["uet", "vnu", "hn", "python"]
print([len(t) for t in tu if "n" in t])
''',
             options=["[3, 2, 6]", "[3, 3, 2, 6]", "['vnu', 'hn', 'python']", "3"], answer=0, verify="stdout",
             explain=r'''Điều kiện loại `"uet"` (không có chữ `n`), ba từ còn lại được biến đổi bằng `len(t)`. Kết quả luôn là một list, không phải số lượng phần tử được giữ.'''),
        dict(id="d09-t6-03", topic="list", type="concept", level=2,
             q="`kq = [x for x in ds if x > 0]` tương đương với đoạn nào?",
             options=["`kq = []`; `for x in ds:`; `if x > 0:`; `kq.append(x)`",
                      "`for x in ds:`; `if x <= 0:`; `ds.remove(x)`; rồi `kq = ds`",
                      "`kq = []`; `if x > 0:`; `for x in ds:`; `kq.append(x)`",
                      "`kq = ds`, rồi xoá khỏi `kq` các số không dương"],
             answer=0,
             explain=r'''Comprehension là cách viết gọn của mẫu tích luỹ: tạo list rỗng, duyệt, lọc, `append`. Nó tạo list **mới**, còn hai cách xoá khỏi `ds` hay `kq = ds` đều làm hỏng list gốc.'''),
        dict(id="d09-t6-04", topic="list", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
gia = [12, 30, 7]
giam = [g // 2 for g in gia]
print(gia, giam)
''',
             options=["[12, 30, 7] [6, 15, 3]", "[6, 15, 3] [6, 15, 3]", "[12, 30, 7] [6.0, 15.0, 3.5]", "[12, 30, 7] [6, 15, 3.5]"],
             answer=0, verify="stdout",
             explain=r'''Comprehension tạo list mới `giam`, list `gia` không đổi. Phép `//` chia lấy phần nguyên nên `7 // 2` là 3, không phải 3.5.'''),
        dict(id="d09-t6-05", topic="list", type="bug", level=2,
             q="Bạn muốn cộng thêm 1 cho mọi điểm, nhưng chạy xong `diem` vẫn là `[4, 7, 9]`. Vì sao?",
             code=r'''
diem = [4, 7, 9]
[d + 1 for d in diem]
print(diem)
''',
             options=["Comprehension tạo list **mới** nhưng kết quả không được gán cho biến nào; `diem` không bị sửa",
                      "Phải thêm phần `if` thì comprehension mới chạy",
                      "Comprehension chỉ dùng được với `range`",
                      "Phải viết `d += 1` thay cho `d + 1`"],
             answer=0,
             check=r'''
diem = [4, 7, 9]
[d + 1 for d in diem]
if diem == [4, 7, 9]:
    print("Comprehension tạo list **mới** nhưng kết quả không được gán cho biến nào; `diem` không bị sửa")
''',
             explain=r'''Comprehension không sửa list gốc, nó chỉ tạo list mới, và ở đây list mới bị bỏ đi. Sửa bằng `diem = [d + 1 for d in diem]`.'''),
        dict(id="d09-t6-06", topic="list", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
sv = [("An", 8), ("Bình", 4), ("Chi", 6)]
kq = [ten[0] + str(d) for ten, d in sv if d >= 5]
print(kq)
''',
             options=["['A8', 'C6']", "['An8', 'Chi6']", "['A8', 'B4', 'C6']", "[('An', 8), ('Chi', 6)]"],
             answer=0, verify="stdout",
             explain=r'''Mỗi tuple được mở thành `ten`, `d` ngay trong `for`; Bình bị loại vì `4 < 5`. Biểu thức `ten[0] + str(d)` lấy chữ cái đầu của tên ghép với điểm, nên ra `'A8'` chứ không phải `'An8'`.'''),
    ]),
]
