SECTIONS = [
    dict(h="Tạo list, chỉ số và slicing", gen=["list.gen_cat_lat"], ask=[
        dict(id="d08-t1-01", topic="list", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
ds = [4, 8, 15, 16, 23, 42]
print(ds[-1] - ds[0], ds[-3])
''',
             options=["38 16", "38 15", "34 16", "Lỗi IndexError"], answer=0, verify="stdout",
             explain=r'''`ds[-1]` là phần tử cuối 42, `ds[0]` là 4. `ds[-3]` đếm ba vị trí từ cuối lên, tức chỉ số `6 - 3 = 3`, là 16; chọn 15 là đếm nhầm từ đầu.'''),
        dict(id="d08-t1-02", topic="list", type="concept", level=1,
             q="Lát cắt `ds[a:b]` lấy những phần tử nào của `ds`?",
             options=["Các phần tử có chỉ số từ `a` đến `b - 1` (không gồm `b`)",
                      "Các phần tử có chỉ số từ `a` đến `b`",
                      "Các phần tử có chỉ số từ `a + 1` đến `b`",
                      "`b` phần tử, bắt đầu từ chỉ số `a`"],
             answer=0,
             explain=r'''Giống `range`, biên phải của slicing không được tính: `ds[1:4]` lấy chỉ số 1, 2, 3. Số phần tử lấy được là `b - a` chứ không phải `b`.'''),
        dict(id="d08-t1-03", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
ds = [0, 10, 20, 30, 40, 50, 60]
print(ds[1::3], ds[::-2])
''',
             options=["[10, 40] [60, 40, 20, 0]", "[10, 20] [60, 40, 20, 0]", "[10, 40] [0, 20, 40, 60]", "[10, 40] [50, 60]"],
             answer=0, verify="stdout",
             explain=r'''`ds[1::3]` bắt đầu ở chỉ số 1 và nhảy 3 bước: chỉ số 1, 4. Bước `-2` đi ngược từ cuối, cách một phần tử: chỉ số 6, 4, 2, 0. Chọn `[10, 20]` là đọc nhầm `1::3` thành `1:3`.'''),
        dict(id="d08-t1-04", topic="list", type="bug", level=1,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
ds = [3, 6, 9]
print(ds[len(ds)])
''',
             options=["Lỗi IndexError", "In ra: 9", "In ra: 3", "In ra: []"], answer=0, verify="error:IndexError",
             explain=r'''`len(ds)` là 3, nhưng list 3 phần tử chỉ có chỉ số 0 đến 2, nên `ds[3]` gây `IndexError`. Phần tử cuối là `ds[len(ds) - 1]` hay `ds[-1]`; chỉ slicing mới không báo lỗi khi vượt phạm vi.'''),
        dict(id="d08-t1-05", topic="list", type="concept", level=1,
             q="Cho `ds = [7, 8, 9]`. Lệnh nào làm `ds` thành `[7, 0, 9]`?",
             options=["`ds[1] = 0`", "`ds[2] = 0`", "`ds[-1] = 0`", "`ds = 0`"],
             answer=0,
             explain=r'''List thay đổi được (mutable) nên gán theo chỉ số là hợp lệ; phần tử thứ hai có chỉ số 1 vì đếm từ 0. `ds = 0` không sửa list mà cho tên `ds` trỏ sang số 0.'''),
        dict(id="d08-t1-06", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [5, 6, 7, 8]
b = a[1:3]
b[0] = 99
print(a, b)
''',
             options=["[5, 6, 7, 8] [99, 7]", "[5, 99, 7, 8] [99, 7]", "[99, 6, 7, 8] [99, 7]", "[5, 6, 7, 8] [99, 7, 8]"],
             answer=0, verify="stdout",
             explain=r'''`a[1:3]` tạo một list **mới** `[6, 7]`, nên gán `b[0] = 99` chỉ sửa `b`. Chọn `[5, 99, 7, 8]` là nghĩ lát cắt vẫn dính với list gốc.'''),
    ]),
    dict(h="Phép toán và hàm dựng sẵn với list", gen=[], ask=[
        dict(id="d08-t2-01", topic="list", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [2, 4]
b = a + [6]
print(a, b, len(b))
''',
             options=["[2, 4] [2, 4, 6] 3", "[2, 4, 6] [2, 4, 6] 3", "[2, 4] [2, 4, [6]] 3", "[2, 4] [2, 4, 6] 2"],
             answer=0, verify="stdout",
             explain=r'''Phép `+` nối hai list thành một list **mới**, `a` giữ nguyên. Các phần tử của `[6]` được nối vào chứ không phải cả list `[6]`.'''),
        dict(id="d08-t2-02", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = []
print(len(a), len([[]]), len([a, a]))
''',
             options=["0 1 2", "0 0 0", "0 0 2", "0 1 0"], answer=0, verify="stdout",
             explain=r'''`len` đếm số phần tử ở cấp ngoài cùng. `[[]]` có **một** phần tử là list rỗng, còn `[a, a]` có hai phần tử, dù mỗi phần tử đều rỗng.'''),
        dict(id="d08-t2-03", topic="list", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
ds = [3, 7, 11]
print(7 in ds, "7" in ds, 5 not in ds)
''',
             options=["True False True", "True True True", "True False False", "False False True"],
             answer=0, verify="stdout",
             explain=r'''`in` so từng phần tử bằng `==`; chuỗi `"7"` khác số `7` nên kết quả là `False`. `5 not in ds` là `True` vì list không có số 5.'''),
        dict(id="d08-t2-04", topic="list", type="concept", level=1,
             q="Phát biểu nào đúng về phép `+` giữa hai list?",
             options=["Tạo list mới gồm các phần tử của list thứ nhất rồi tới list thứ hai; hai list ban đầu không đổi",
                      "Cộng từng cặp phần tử ở cùng vị trí",
                      "Nối list thứ hai vào cuối list thứ nhất và sửa list thứ nhất",
                      "Chỉ dùng được khi hai list cùng độ dài"],
             answer=0,
             explain=r'''`[1, 2] + [10, 20]` cho `[1, 2, 10, 20]`, không phải `[11, 22]`. Muốn sửa chính list thứ nhất thì dùng phương thức `extend`.'''),
        dict(id="d08-t2-05", topic="list", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
a = [1, 2]
a = a + 3
print(a)
''',
             options=["Lỗi TypeError", "In ra: [1, 2, 3]", "In ra: [4, 5]", "In ra: 6"], answer=0, verify="error:TypeError",
             explain=r'''Phép `+` chỉ nối list với list. Cộng list với số nguyên gây `TypeError`; muốn thêm phần tử phải viết `a + [3]`.'''),
        dict(id="d08-t2-06", topic="list", type="concept", level=1,
             q="Biểu thức nào tính đúng **điểm trung bình** của list `diem` (không rỗng)?",
             options=["`sum(diem) / len(diem)`", "`sum(diem) / max(diem)`", "`diem / len(diem)`", "`sum(diem) // len(diem)`"],
             answer=0,
             explain=r'''Trung bình cộng là tổng chia số phần tử. `diem / len(diem)` gây `TypeError` vì không chia được list cho số, còn `//` làm mất phần thập phân.'''),
    ]),
    dict(h="Phương thức thêm, xoá, tìm, sắp xếp", gen=["list.gen_chuoi_thao_tac"], ask=[
        dict(id="d08-t3-01", topic="list", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
ds = ["An", "Chi"]
ds.insert(1, "Bình")
ds.insert(0, "Dũng")
print(ds)
''',
             options=["['Dũng', 'An', 'Bình', 'Chi']", "['An', 'Dũng', 'Chi', 'Bình']",
                      "['Dũng', 'An', 'Chi', 'Bình']", "['An', 'Bình', 'Chi', 'Dũng']"],
             answer=0, verify="stdout",
             explain=r'''`insert(i, x)` chèn `x` vào **trước** vị trí `i`: "Bình" chen giữa "An" và "Chi", sau đó "Dũng" lên đầu. Chọn `['An', 'Dũng', ...]` là hiểu nhầm thành chèn sau vị trí `i`.'''),
        dict(id="d08-t3-02", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
ds = [5, 6, 7, 8]
x = ds.pop(-2)
print(x, len(ds))
''',
             options=["7 3", "6 3", "[7, 8] 2", "None 3"], answer=0, verify="stdout",
             explain=r'''`pop(-2)` xoá **một** phần tử tại chỉ số `-2` (áp chót) và trả về nó, nên `x` là 7 và list còn 3 phần tử. `pop` không xoá hai phần tử cuối, và nó trả về giá trị chứ không phải `None`.'''),
        dict(id="d08-t3-03", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [3, 1, 2]
b = [3, 1, 2]
a.reverse()
b.sort(reverse=True)
print(a, b)
''',
             options=["[2, 1, 3] [3, 2, 1]", "[3, 2, 1] [3, 2, 1]", "[2, 1, 3] [2, 1, 3]", "[1, 2, 3] [3, 2, 1]"],
             answer=0, verify="stdout",
             explain=r'''`reverse()` chỉ đảo thứ tự hiện có, không sắp xếp: `[3, 1, 2]` thành `[2, 1, 3]`. Muốn giảm dần phải dùng `sort(reverse=True)`.'''),
        dict(id="d08-t3-04", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
ds = [2, 7, 2, 9, 2]
print(ds.index(2), ds.count(2), ds.index(9))
''',
             options=["0 3 3", "4 3 3", "1 3 4", "[0, 2, 4] 3 3"], answer=0, verify="stdout",
             explain=r'''`index` trả về chỉ số (từ 0) của lần xuất hiện **đầu tiên**, nên `index(2)` là 0 và `index(9)` là 3. `count(2)` đếm được 3 lần.'''),
        dict(id="d08-t3-05", topic="list", type="concept", level=1,
             q="`ds.remove(x)` làm gì khi giá trị `x` xuất hiện nhiều lần trong `ds`?",
             options=["Chỉ xoá lần xuất hiện đầu tiên",
                      "Xoá mọi lần xuất hiện",
                      "Xoá lần xuất hiện cuối cùng",
                      "Gây `ValueError` vì `x` không duy nhất"],
             answer=0,
             explain=r'''`remove` xoá theo giá trị, mỗi lần gọi đúng một phần tử: lần xuất hiện đầu tiên. `ValueError` chỉ xảy ra khi `x` hoàn toàn không có trong list.'''),
        dict(id="d08-t3-06", topic="list", type="concept", level=2,
             q="Muốn lấy vị trí của số 9 trong `ds` mà **không gây lỗi** khi 9 không có trong list, nên viết thế nào?",
             options=["Kiểm tra `if 9 in ds:` rồi mới gọi `ds.index(9)`",
                      "Gọi thẳng `ds.index(9)`; không có thì nó trả về `-1`",
                      "Dùng `ds.count(9)`, vì nó trả về vị trí",
                      "Dùng `ds.pop(9)`"],
             answer=0,
             explain=r'''`index` gây `ValueError` khi không tìm thấy, chứ không trả về `-1`. `count` trả về số lần xuất hiện, còn `pop(9)` xoá phần tử ở **chỉ số** 9.'''),
    ]),
    dict(h="Sửa tại chỗ hay tạo list mới?", gen=["list.gen_sort_sorted"], ask=[
        dict(id="d08-t4-01", topic="list", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [5, 2, 8]
b = a.append(1)
print(a, b)
''',
             options=["[5, 2, 8, 1] None", "[5, 2, 8] [5, 2, 8, 1]", "[5, 2, 8, 1] [5, 2, 8, 1]", "[5, 2, 8] None"],
             answer=0, verify="stdout",
             explain=r'''`append` sửa trực tiếp `a` và trả về `None`, nên `b` là `None`. Nó không tạo list mới để gán cho `b`.'''),
        dict(id="d08-t4-02", topic="list", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [4, 9, 1]
b = a[::-1]
print(a, b)
''',
             options=["[4, 9, 1] [1, 9, 4]", "[1, 9, 4] [1, 9, 4]", "[4, 9, 1] [9, 4, 1]", "[4, 9, 1] None"],
             answer=0, verify="stdout",
             explain=r'''Slicing `a[::-1]` tạo list **mới** đảo ngược, `a` giữ nguyên. Đảo ngược không phải sắp xếp, nên kết quả là `[1, 9, 4]` chứ không phải `[9, 4, 1]`.'''),
        dict(id="d08-t4-03", topic="list", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
diem = [7, 9, 6]
diem = diem.sort()
print(diem[0])
''',
             options=["Lỗi TypeError", "In ra: 6", "In ra: 7", "In ra: None"], answer=0, verify="error:TypeError",
             explain=r'''`diem.sort()` trả về `None`, và lệnh gán làm `diem` thành `None`; `None[0]` gây `TypeError`. Viết `diem.sort()` đứng riêng, hoặc `diem = sorted(diem)`.'''),
        dict(id="d08-t4-04", topic="list", type="concept", level=1,
             q="Vì sao `print(a.sort())` in ra `None`?",
             options=["Vì `sort()` sửa trực tiếp `a` và trả về `None`; muốn xem kết quả thì gọi `a.sort()` rồi `print(a)`",
                      "Vì `a` là list rỗng",
                      "Vì `print` không in được list",
                      "Vì `sort()` chỉ chạy được bên trong `sorted`"],
             answer=0,
             explain=r'''Các phương thức sửa tại chỗ (`append`, `sort`, `reverse`...) đều trả về `None`. `a` vẫn được sắp xếp, chỉ là giá trị trả về không phải list.'''),
        dict(id="d08-t4-05", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [3, 1, 2]
b = sorted(a)
print(a == b, b == [1, 2, 3])
''',
             options=["False True", "True True", "False False", "True False"], answer=0, verify="stdout",
             explain=r'''`sorted(a)` trả về list mới đã sắp xếp và để nguyên `a` là `[3, 1, 2]`, nên `a == b` là `False`. Chọn `True True` là nghĩ `sorted` cũng sắp xếp luôn `a`.'''),
        dict(id="d08-t4-06", topic="list", type="concept", level=2,
             q="Đề bài yêu cầu in các điểm theo thứ tự tăng dần, **sau đó** in vị trí ban đầu của điểm cao nhất. Nên viết thế nào?",
             options=["`tang = sorted(diem)` rồi in `tang`; `diem` vẫn giữ thứ tự cũ để tìm vị trí",
                      "`diem.sort()` rồi in `diem`",
                      "`tang = diem.sort()` rồi in `tang`",
                      "`tang = diem` rồi `tang.sort()` và in `tang`"],
             answer=0,
             explain=r'''Cần cả bản đã sắp xếp lẫn thứ tự gốc, nên phải tạo list mới bằng `sorted`. `tang = diem` chỉ là alias, nên `tang.sort()` cũng làm `diem` mất thứ tự ban đầu.'''),
    ]),
    dict(h="Tính khả biến và alias", gen=["list.gen_alias"], ask=[
        dict(id="d08-t5-01", topic="list", type="concept", level=1,
             q="Slide Bài 8 lưu ý điều gì khi thao tác trên list?",
             options=["Thao tác trên list có thể ảnh hưởng trực tiếp tới dữ liệu gốc; cần giữ dữ liệu gốc thì sao chép trước rồi mới sửa",
                      "Mọi thao tác trên list đều tạo ra list mới",
                      "Python tự sao lưu list gốc trước mỗi lần sửa",
                      "Chỉ có lệnh `print` mới làm thay đổi list"],
             answer=0,
             explain=r'''Vì list khả biến và phép gán chỉ tạo thêm tên, sửa qua một tên có thể làm "mất" dữ liệu gốc ở chỗ khác. Sao chép bằng `a[:]`, `list(a)` hoặc `a.copy()` trước khi sửa.'''),
        dict(id="d08-t5-02", topic="list", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
gio_hang = ["sữa", "bánh", "trứng"]
ban_sao = gio_hang
ban_sao.pop()
print(gio_hang)
''',
             options=["['sữa', 'bánh']", "['sữa', 'bánh', 'trứng']", "['bánh', 'trứng']", "trứng"],
             answer=0, verify="stdout",
             explain=r'''Tên `ban_sao` không phải bản sao: `ban_sao = gio_hang` chỉ tạo alias. `pop()` xoá phần tử cuối của chính list đó, nên `gio_hang` cũng mất `"trứng"`.'''),
        dict(id="d08-t5-03", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [1, 2]
b = list(a)
c = a.copy()
b.append(3)
c[0] = 9
print(a, b, c)
''',
             options=["[1, 2] [1, 2, 3] [9, 2]", "[9, 2, 3] [9, 2, 3] [9, 2, 3]", "[1, 2, 3] [1, 2, 3] [9, 2]", "[9, 2] [1, 2, 3] [9, 2]"],
             answer=0, verify="stdout",
             explain=r'''`list(a)` và `a.copy()` đều tạo list mới độc lập, nên sửa `b` hay `c` không đụng tới `a`. Chỉ phép gán `b = a` mới tạo alias.'''),
        dict(id="d08-t5-04", topic="list", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [1, 2]
b = a
b.append(3)
b = [9]
print(a, b)
''',
             options=["[1, 2, 3] [9]", "[9] [9]", "[1, 2] [9]", "[1, 2, 3, 9] [1, 2, 3, 9]"],
             answer=0, verify="stdout",
             explain=r'''`b.append(3)` sửa list mà cả hai tên cùng trỏ tới, nên `a` có thêm 3. Còn `b = [9]` chỉ cho tên `b` trỏ sang list khác, không đụng tới list của `a`.'''),
        dict(id="d08-t5-05", topic="list", type="concept", level=1,
             q="Sau `b = a` (với `a` là list), người ta gọi `b` là gì?",
             options=["Một alias: tên khác của cùng một list", "Một bản sao (copy) của `a`", "Một list con của `a`", "Một tham số của `a`"],
             answer=0,
             explain=r'''Phép gán không sao chép đối tượng: `a` và `b` cùng trỏ một list. Muốn có bản sao phải tạo list mới, ví dụ `b = a[:]`.'''),
        dict(id="d08-t5-06", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
goc = [3, 4]
sao = goc[:]
goc[0] = 30
sao.append(5)
print(goc, sao)
''',
             options=["[30, 4] [3, 4, 5]", "[30, 4, 5] [30, 4, 5]", "[30, 4] [30, 4, 5]", "[3, 4] [3, 4, 5]"],
             answer=0, verify="stdout",
             explain=r'''Bản sao và list gốc độc lập theo **cả hai** chiều: sửa `goc` không làm `sao` đổi, và ngược lại. Chọn `[30, 4, 5] [30, 4, 5]` là coi `goc[:]` như alias.'''),
    ]),
    dict(h="List làm đối số của hàm", gen=[], ask=[
        dict(id="d08-t6-01", topic="list", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def xoa_dau(ds):
    ds.pop(0)

a = [4, 5, 6]
xoa_dau(a)
print(a)
''',
             options=["[5, 6]", "[4, 5, 6]", "None", "[4, 5]"], answer=0, verify="stdout",
             explain=r'''Tham số `ds` là alias của `a`, nên `pop(0)` xoá phần tử đầu của chính list `a`. Hàm không cần `return` thì bên ngoài vẫn thấy thay đổi.'''),
        dict(id="d08-t6-02", topic="list", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def f(ds):
    ds.append(1)
    ds = [9]
    ds.append(2)

a = [0]
f(a)
print(a)
''',
             options=["[0, 1]", "[9, 2]", "[0, 1, 2]", "[0]"], answer=0, verify="stdout",
             explain=r'''Lệnh `append(1)` đầu tiên sửa chính list `a`. Sau `ds = [9]`, tên cục bộ `ds` trỏ sang list mới, nên `append(2)` chỉ sửa list mới đó, bên ngoài không thấy.'''),
        dict(id="d08-t6-03", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def nhan_doi(ds):
    for i in range(len(ds)):
        ds[i] = ds[i] * 2

a = [1, 5]
kq = nhan_doi(a)
print(a, kq)
''',
             options=["[2, 10] None", "[1, 5] [2, 10]", "[2, 10] [2, 10]", "[1, 5] None"], answer=0, verify="stdout",
             explain=r'''Hàm gán vào `ds[i]` nên sửa tại chỗ list `a`. Hàm không có `return` nên `kq` là `None`.'''),
        dict(id="d08-t6-04", topic="list", type="concept", level=2,
             q="Vì sao đặc tả của một hàm nhận list nên ghi rõ hàm **sửa list tại chỗ** hay **trả về list mới**?",
             options=["Vì nếu hàm sửa tại chỗ thì list của người gọi cũng đổi; người gọi cần biết để sao chép trước khi cần giữ dữ liệu gốc",
                      "Vì hàm sửa tại chỗ luôn chạy chậm hơn",
                      "Vì Python bắt buộc hàm nhận list phải `return` một list",
                      "Vì hàm trả về list mới thì không được nhận list làm tham số"],
             answer=0,
             explain=r'''Tham số là alias của list bên ngoài, nên hai cách cài đặt cho hậu quả khác nhau với người gọi. Đặc tả nói rõ thì người dùng hàm không bị bất ngờ.'''),
        dict(id="d08-t6-05", topic="list", type="bug", level=2,
             q="Hàm sau trả về đúng điểm cao nhất nhưng **vi phạm đặc tả**. Vì sao?",
             code=r'''
def diem_cao_nhat(ds):
    """Trả về điểm cao nhất; không làm thay đổi ds."""
    ds.sort()
    return ds[-1]
''',
             options=["`ds.sort()` sắp xếp lại chính list của người gọi, nên list bên ngoài bị đổi thứ tự",
                      "`ds[-1]` là phần tử nhỏ nhất",
                      "Thiếu dòng `global ds`",
                      "Phải viết `return ds.sort()`"],
             answer=0,
             check=r'''
def diem_cao_nhat(ds):
    ds.sort()
    return ds[-1]

a = [7, 9, 8]
if diem_cao_nhat(a) == 9 and a != [7, 9, 8]:
    print("`ds.sort()` sắp xếp lại chính list của người gọi, nên list bên ngoài bị đổi thứ tự")
''',
             explain=r'''`ds` là alias của list bên ngoài nên `sort()` đổi luôn thứ tự list đó. Sửa bằng `return max(ds)` hoặc `return sorted(ds)[-1]`, hai cách này không đụng tới list gốc.'''),
        dict(id="d08-t6-06", topic="list", type="concept", level=2,
             q="Muốn hàm xử lý list mà **không** làm thay đổi list gốc, cách nào đúng?",
             options=["Tạo bản sao `ban_sao = ds[:]` trong hàm rồi chỉ sửa `ban_sao`",
                      "Đặt tên tham số khác với tên biến bên ngoài",
                      "Khai báo `global ds` trong hàm",
                      "Gọi hàm hai lần để list trở về như cũ"],
             answer=0,
             explain=r'''Tên tham số là gì thì nó vẫn trỏ tới cùng list bên ngoài, nên đổi tên không giúp gì. Chỉ khi làm việc trên một list mới (bản sao) thì list gốc mới an toàn.'''),
    ]),
]
