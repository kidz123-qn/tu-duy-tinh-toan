SECTIONS = [
    dict(h="Câu lệnh if, else, elif", gen=["cond.gen_nguong"], ask=[
        dict(id="d03-t1-01", topic="cond", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
t = 25
if t > 30:
    print("Nóng")
elif t > 20:
    print("Ấm")
else:
    print("Lạnh")
''',
             options=["Ấm", "Nóng", "Lạnh", "Ấm\nLạnh"], answer=0, verify="stdout",
             explain=r'''`25 > 30` sai nên xét tiếp `elif`: `25 > 20` đúng, in `Ấm` rồi bỏ qua `else`. `else` chỉ chạy khi mọi điều kiện phía trên đều sai.'''),
        dict(id="d03-t1-02", topic="cond", type="concept", level=1,
             q="Với `diem = 75`, chuỗi `if diem >= 90:` … `elif diem >= 70:` … `elif diem >= 50:` … `else:` … kiểm tra **bao nhiêu** điều kiện?",
             options=["2, vì dừng ngay khi `diem >= 70` đúng", "3, vì luôn kiểm tra mọi điều kiện",
                      "1, vì chỉ kiểm tra điều kiện của `if`", "4, tính cả `else`"],
             answer=0,
             explain=r'''Điều kiện được xét từ trên xuống; gặp điều kiện đúng đầu tiên thì chạy nhánh đó và **bỏ qua toàn bộ phần sau**, kể cả `diem >= 50`. `else` không có điều kiện nên không tính.'''),
        dict(id="d03-t1-03", topic="cond", type="concept", level=2,
             q="Trong chuỗi bắt đầu bằng `if diem >= 90:`, khi chương trình được xét tới nhánh `elif diem >= 70:` thì ta biết chắc điều gì?",
             options=["`diem < 90`, vì nếu không thì nhánh `if` đã được chọn",
                      "`diem >= 90`",
                      "`diem >= 70`",
                      "Chưa biết gì về `diem`"],
             answer=0,
             explain=r'''Một nhánh `elif` chỉ được xét khi mọi điều kiện phía trên đều sai. Vì vậy ở nhánh này không cần viết lại `diem < 90 and ...`; còn `diem >= 70` thì chưa chắc, đó chính là điều đang được kiểm tra.'''),
        dict(id="d03-t1-04", topic="cond", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 10
if x % 2 == 0 and x % 3 == 0:
    print("A")
elif x % 2 == 0 or x % 3 == 0:
    print("B")
else:
    print("C")
''',
             options=["B", "A", "A\nB", "C"], answer=0, verify="stdout",
             explain=r'''10 chia hết cho 2 nhưng không chia hết cho 3, nên vế `and` sai và vế `or` đúng: in `B`. Chọn `A` là đọc nhầm `and` thành `or`.'''),
        dict(id="d03-t1-05", topic="cond", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
da_nop = True
tre_han = True
if da_nop and not tre_han:
    print("Đủ điểm")
elif da_nop:
    print("Trừ điểm")
else:
    print("0 điểm")
''',
             options=["Trừ điểm", "Đủ điểm", "0 điểm", "Đủ điểm\nTrừ điểm"], answer=0, verify="stdout",
             explain=r'''`not tre_han` là `False` nên điều kiện đầu sai. Điều kiện `elif` là biến Boolean `da_nop`, đang là `True`, nên in `Trừ điểm`.'''),
        dict(id="d03-t1-06", topic="cond", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
diem = 7
if diem >= 5:
    print("Đạt")
else diem < 5:
    print("Trượt")
''',
             options=["Lỗi SyntaxError", "In ra: Đạt", "In ra: Đạt rồi Trượt", "Lỗi NameError"], answer=0,
             verify="error:SyntaxError",
             explain=r'''`else` không kèm điều kiện; nó tự chạy khi mọi điều kiện phía trên sai. Python báo lỗi cú pháp trước khi chạy dòng nào. Sửa: `else:` hoặc `elif diem < 5:`.'''),
    ]),
    dict(h="Nhiều if khác gì chuỗi if–elif?", gen=["cond.gen_nhieu_if"], ask=[
        dict(id="d03-t2-01", topic="cond", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
n = 12
if n > 5:
    print("lớn hơn 5")
if n > 10:
    print("lớn hơn 10")
''',
             options=["lớn hơn 5\nlớn hơn 10", "lớn hơn 5", "lớn hơn 10", "(không in gì)"], answer=0, verify="stdout",
             explain=r'''Hai lệnh `if` đứng riêng là **độc lập**: lệnh nào có điều kiện đúng thì chạy. 12 lớn hơn cả 5 lẫn 10 nên in hai dòng.'''),
        dict(id="d03-t2-02", topic="cond", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
n = 12
if n > 5:
    print("lớn hơn 5")
elif n > 10:
    print("lớn hơn 10")
''',
             options=["lớn hơn 5", "lớn hơn 5\nlớn hơn 10", "lớn hơn 10", "(không in gì)"], answer=0, verify="stdout",
             explain=r'''Chuỗi `if – elif` chỉ chọn **một** nhánh: nhánh `if` đúng nên `elif` không được xét nữa, dù `12 > 10` cũng đúng.'''),
        dict(id="d03-t2-03", topic="cond", type="concept", level=1,
             q="Yêu cầu: số chia hết cho 2 thì in `chẵn`, **đồng thời** nếu chia hết cho 3 thì in thêm `bội 3` (số 6 in cả hai dòng). Nên viết thế nào?",
             options=["Hai lệnh `if` riêng: `if x % 2 == 0:` và `if x % 3 == 0:`",
                      "Một chuỗi `if x % 2 == 0:` … `elif x % 3 == 0:` …",
                      "Một lệnh `if x % 2 == 0:` kèm `else:` in `bội 3`",
                      "Một chuỗi `if – elif – else` ba nhánh"],
             answer=0,
             explain=r'''Hai trường hợp **không loại trừ nhau** (một số có thể vừa chẵn vừa là bội 3), nên cần hai `if` độc lập. Dùng `elif` thì số 6 chỉ in `chẵn`.'''),
        dict(id="d03-t2-04", topic="cond", type="output", level=2,
             q="Cửa hàng muốn: đơn từ 500 giảm 30, đơn từ 200 giảm 10, còn lại không giảm. Đoạn code sau in ra gì?",
             code=r'''
tong = 600
if tong >= 200:
    giam = 10
elif tong >= 500:
    giam = 30
else:
    giam = 0
print(giam)
''',
             options=["10", "30", "40", "0"], answer=0, verify="stdout",
             explain=r'''`600 >= 200` đúng ngay ở nhánh đầu nên `giam = 10` và nhánh `>= 500` không bao giờ được xét. Phải đặt ngưỡng 500 lên trước thì mới ra 30.'''),
        dict(id="d03-t2-05", topic="cond", type="concept", level=3,
             q="Với chuỗi nào dưới đây, đổi chỗ hai nhánh `if` và `elif` cho nhau **không** làm đổi kết quả với mọi số nguyên `x`?",
             options=["`if x < 0:` … `elif x > 0:` …",
                      "`if x > 5:` … `elif x > 2:` …",
                      "`if x >= 70:` … `elif x >= 50:` …",
                      "`if x % 4 == 0:` … `elif x % 2 == 0:` …"],
             answer=0,
             explain=r'''Thứ tự chỉ quan trọng khi hai điều kiện **cùng đúng** được với một giá trị. `x < 0` và `x > 0` không bao giờ cùng đúng; còn ở ba chuỗi kia, chẳng hạn `x = 8` thỏa cả hai điều kiện nên đổi chỗ sẽ đổi nhánh được chọn.'''),
        dict(id="d03-t2-06", topic="cond", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 20
kq = ""
if x > 10:
    kq += "A"
elif x > 15:
    kq += "B"
if x > 15:
    kq += "C"
print(kq)
''',
             options=["AC", "ABC", "A", "AB"], answer=0, verify="stdout",
             explain=r'''Có hai câu lệnh riêng. Chuỗi thứ nhất chọn nhánh `if` (thêm `A`) và bỏ qua `elif`. Câu lệnh `if` thứ hai được xét độc lập: `20 > 15` đúng nên thêm `C`.'''),
    ]),
    dict(h="Rẽ nhánh lồng nhau", gen=["cond.gen_long_nhau"], ask=[
        dict(id="d03-t3-01", topic="cond", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 7
if x >= 0:
    if x % 2 == 0:
        print("chẵn")
    else:
        print("lẻ")
else:
    print("âm")
''',
             options=["lẻ", "chẵn", "âm", "lẻ\nâm"], answer=0, verify="stdout",
             explain=r'''`7 >= 0` đúng nên vào khối ngoài; bên trong `7 % 2 == 0` sai nên chạy `else` bên trong, in `lẻ`. `else` ngoài cùng thuộc về `if x >= 0` nên bị bỏ qua.'''),
        dict(id="d03-t3-02", topic="cond", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
a, b = 4, 4
if a > b:
    print("a lớn hơn")
else:
    if a == b:
        print("bằng nhau")
    else:
        print("b lớn hơn")
print("xong")
''',
             options=["bằng nhau\nxong", "b lớn hơn\nxong", "a lớn hơn\nxong", "bằng nhau"], answer=0, verify="stdout",
             explain=r'''`4 > 4` sai nên vào `else` ngoài; trong đó `a == b` đúng nên in `bằng nhau`. `print("xong")` không thụt lề nên luôn chạy.'''),
        dict(id="d03-t3-03", topic="cond", type="concept", level=1,
             q="Khi đọc code có `if` lồng nhau, làm sao biết một `else` thuộc về `if` nào?",
             options=["`else` thuộc về `if` có **cùng mức thụt lề** với nó",
                      "`else` luôn thuộc về `if` gần nhất phía trên, bất kể thụt lề",
                      "`else` luôn thuộc về `if` đầu tiên của chương trình",
                      "`else` thuộc về `if` nào có điều kiện sai"],
             answer=0,
             explain=r'''Python dùng thụt lề để ghép khối: `else` đi cặp với `if` đứng thẳng hàng với nó. `if` gần nhất phía trên có thể nằm sâu hơn một mức và không phải là cặp của `else` đó.'''),
        dict(id="d03-t3-04", topic="cond", type="concept", level=2,
             q="Đoạn `if co_the:` lồng bên trong là `if du_tien:` → `print(\"Mua\")`, **không có `else` nào**. Đoạn này tương đương với lệnh nào?",
             options=["`if co_the and du_tien:` → `print(\"Mua\")`",
                      "`if co_the or du_tien:` → `print(\"Mua\")`",
                      "`if co_the:` … `elif du_tien:` → `print(\"Mua\")`",
                      "`if not co_the and du_tien:` → `print(\"Mua\")`"],
             answer=0,
             explain=r'''Muốn tới được lệnh `print` phải qua **cả hai** điều kiện, nên tương đương với `and`. Dạng `elif du_tien` lại chỉ chạy khi `co_the` sai, ngược hẳn với ý ban đầu.'''),
        dict(id="d03-t3-05", topic="cond", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
diem = 6
vang = 4
if diem >= 5:
    if vang > 3:
        print("Cấm thi")
    else:
        print("Đạt")
else:
    print("Trượt")
''',
             options=["Cấm thi", "Đạt", "Trượt", "Cấm thi\nĐạt"], answer=0, verify="stdout",
             explain=r'''`diem >= 5` đúng nên vào khối ngoài; bên trong `vang > 3` cũng đúng nên in `Cấm thi`. Chọn `Đạt` là chỉ nhìn điều kiện điểm mà bỏ qua `if` lồng bên trong.'''),
        dict(id="d03-t3-06", topic="cond", type="bug", level=2,
             q="Yêu cầu: số dương in `Dương`, số âm in `Âm`, số 0 không in gì. Đoạn code sau lại không in gì khi `x = -3`. Sửa thế nào?",
             code=r'''
x = -3
if x != 0:
    if x > 0:
        print("Dương")
else:
    print("Âm")
''',
             options=["Thụt `else:` và `print(\"Âm\")` vào thêm một mức, cho thẳng hàng với `if x > 0:`",
                      "Đổi `else:` thành `elif x < 0:` và giữ nguyên mức thụt lề",
                      "Đổi `x != 0` thành `x == 0`",
                      "Đổi `x > 0` thành `x >= 0`"],
             answer=0,
             explain=r'''`else` đang thẳng hàng với `if x != 0` nên chỉ chạy khi `x == 0`. Phải đưa nó vào trong để đi cặp với `if x > 0`. Đổi thành `elif x < 0` ở mức ngoài thì vẫn không chạy, vì với `x = -3` nhánh `if x != 0` đã được chọn.'''),
    ]),
    dict(h="Cấu trúc chương trình và luồng chương trình", gen=["cond.gen_bien_trong_nhanh"], ask=[
        dict(id="d03-t4-01", topic="cond", type="concept", level=1,
             q="Chạy cùng một chương trình hai lần với dữ liệu khác nhau. Điều gì **có thể** khác nhau giữa hai lần chạy?",
             options=["Luồng chương trình: những lệnh nào thực sự được chạy",
                      "Cấu trúc chương trình: cách mã được trình bày trong tệp",
                      "Số dòng của tệp mã nguồn",
                      "Thứ tự các dòng trong tệp"],
             answer=0,
             explain=r'''Cấu trúc là phần mã đã viết, cố định qua mọi lần chạy. Luồng phụ thuộc dữ liệu: mỗi lần chạy có thể đi qua một nhánh khác.'''),
        dict(id="d03-t4-02", topic="cond", type="concept", level=2,
             q="Chạy đoạn code sau **một lần**. Có bao nhiêu lệnh `print` được thực thi?",
             code=r'''
n = 3
if n > 0:
    print("dương")
    if n > 5:
        print("lớn")
else:
    print("không dương")
print("hết")
''',
             options=["2", "3", "4", "1"], answer=0,
             explain=r'''Cấu trúc có 4 lệnh `print`, nhưng luồng của lần chạy này chỉ đi qua `print("dương")` và `print("hết")`: `n > 5` sai và nhánh `else` bị bỏ qua.'''),
        dict(id="d03-t4-03", topic="cond", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
ket_qua = "Chưa có"
diem = 4
if diem >= 5:
    ket_qua = "Đạt"
print(ket_qua)
''',
             options=["Chưa có", "Đạt", "Lỗi NameError", "None"], answer=0, verify="stdout",
             explain=r'''Lệnh gán trong `if` không chạy vì `4 >= 5` sai, nhưng `ket_qua` đã được tạo từ dòng đầu nên không có `NameError`. Biến giữ nguyên giá trị ban đầu.'''),
        dict(id="d03-t4-04", topic="cond", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
a = 6
if a % 2 == 0:
    loai = "chẵn"
if a > 10:
    co = "lớn"
print(loai)
print(co)
''',
             options=["In ra `chẵn` rồi gặp Lỗi NameError",
                      "Lỗi NameError ngay, không in gì",
                      "In ra `chẵn` rồi một dòng trống",
                      "In ra `chẵn` rồi `None`"],
             answer=0, verify="error:NameError",
             explain=r'''Luồng có đi qua `loai = "chẵn"` nên dòng `print(loai)` chạy bình thường. `6 > 10` sai nên `co` chưa từng được tạo, và tới `print(co)` thì gặp `NameError`.'''),
        dict(id="d03-t4-05", topic="cond", type="concept", level=1,
             q="Biến `kq` chỉ được gán trong các nhánh `if` và `elif` (không có `else`). Cách nào bảo đảm `kq` luôn tồn tại sau chuỗi đó?",
             options=["Gán giá trị ban đầu cho `kq` trước chuỗi `if`, hoặc thêm nhánh `else` cũng gán `kq`",
                      "Đổi `elif` thành `if`",
                      "Đặt `print(kq)` vào trong nhánh `if` đầu tiên",
                      "Viết tên biến bằng chữ in hoa: `KQ`"],
             answer=0,
             explain=r'''Biến chỉ được tạo khi lệnh gán **thật sự chạy**. Có `else` thì mọi luồng đều đi qua một lệnh gán; gán trước chuỗi `if` thì biến có sẵn từ đầu.'''),
        dict(id="d03-t4-06", topic="cond", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 3
if x > 5:
    print("A")
    x = x + 10
print("B", x)
''',
             options=["B 3", "A\nB 13", "B 13", "A\nB 3"], answer=0, verify="stdout",
             explain=r'''`3 > 5` sai nên cả khối thụt lề bị bỏ qua, kể cả lệnh `x = x + 10`: nó có trong cấu trúc nhưng được thực thi 0 lần. `x` vẫn là 3.'''),
    ]),
    dict(h="Truy vết (trace) và theo dõi (watch) bằng print", gen=[], ask=[
        dict(id="d03-t5-01", topic="cond", type="concept", level=1,
             q="Bạn nghi biến `tong` bị tính sai ở dòng `tong = a * 2 + b`. Cách kiểm tra nào phù hợp nhất?",
             options=["Theo dõi (watch): thêm `print(\"tong =\", tong)` ngay sau dòng đó",
                      "Truy vết (trace): thêm `print(\"bắt đầu\")` ở dòng đầu chương trình",
                      "Kiểm thử hộp đen cho cả chương trình",
                      "Đặt `print(\"tong =\", tong)` ngay **trước** dòng đó"],
             answer=0,
             explain=r'''Watch là in giá trị biến **ngay sau lệnh gán** để thấy biến đang mang giá trị gì. In trước dòng gán thì `tong` chưa có giá trị mới (hoặc chưa tồn tại).'''),
        dict(id="d03-t5-02", topic="cond", type="concept", level=1,
             q="Chương trình in sai và bạn không biết nó đã đi vào nhánh nào của chuỗi `if – elif – else`. Nên làm gì?",
             options=["Đặt `print` truy vết ở đầu mỗi nhánh để xem nhánh nào được chạy",
                      "Đặt một `print(\"xong\")` ở cuối chương trình",
                      "Đổi mọi `elif` thành `if`",
                      "Thêm một nhánh `else` mới ở cuối"],
             answer=0,
             explain=r'''Truy vết là đặt `print` ở **đầu mỗi khối** có thể bị bỏ qua; dòng nào hiện ra cho biết luồng đã đi qua khối đó. Một `print` ở cuối luôn chạy nên không cho biết gì về nhánh.'''),
        dict(id="d03-t5-03", topic="cond", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = 4
if a % 2 == 1:
    print("nhánh lẻ")
    a = a * 3 + 1
else:
    print("nhánh chẵn")
    a = a // 2
print("a =", a)
''',
             options=["nhánh chẵn\na = 2", "nhánh lẻ\na = 13", "nhánh chẵn\na = 2.0", "nhánh lẻ\nnhánh chẵn\na = 2"],
             answer=0, verify="stdout",
             explain=r'''4 chẵn nên chỉ nhánh `else` chạy: dòng truy vết in `nhánh chẵn`, rồi `a = 4 // 2 = 2` (số nguyên vì dùng `//`). Mỗi lần chạy chỉ đi một trong hai nhánh.'''),
        dict(id="d03-t5-04", topic="cond", type="concept", level=3,
             q="Chạy đoạn code sau, màn hình hiện `trong else` rồi `m = 7`. Suy ra được gì?",
             code=r'''
if p > q:
    print("trong if")
    m = p
else:
    print("trong else")
    m = q
print("m =", m)
''',
             options=["`q` bằng 7 và `p <= 7`", "`p` bằng 7 và `p > q`", "`q` bằng 7 và `p < 7`", "`p` và `q` đều bằng 7"],
             answer=0,
             explain=r'''Dòng truy vết `trong else` cho biết `p > q` sai, tức `p <= q`; dòng watch cho biết `m`, tức `q`, là 7. `p` có thể bằng 7 nên không khẳng định được `p < 7`.'''),
        dict(id="d03-t5-05", topic="cond", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
gia = 200
giam = 0
if gia > 150:
    giam = gia // 10
    print("giam =", giam)
tra = gia - giam
print("tra =", tra)
''',
             options=["giam = 20\ntra = 180", "tra = 180", "giam = 20\ntra = 200", "giam = 20.0\ntra = 180.0"],
             answer=0, verify="stdout",
             explain=r'''`200 > 150` đúng nên khối `if` chạy và dòng watch in `giam = 20`. Sau đó `tra = 200 - 20 = 180`. Chọn `tra = 180` một dòng là quên rằng `print` trong `if` cũng chạy.'''),
        dict(id="d03-t5-06", topic="cond", type="concept", level=2,
             q="Trong đoạn code sau, những lệnh `print` nào là **truy vết (trace)**?",
             code=r'''
tien = 120
print("bắt đầu")              # (1)
if tien >= 100:
    print("vào nhánh if")     # (2)
    tien = tien - 100
    print("tien =", tien)     # (3)
''',
             options=["(1) và (2)", "Chỉ (3)", "(2) và (3)", "(1), (2) và (3)"], answer=0,
             explain=r'''(1) và (2) chỉ đánh dấu vị trí để biết luồng chạy qua đâu: đó là trace. (3) in giá trị của biến ngay sau lệnh gán nên là watch.'''),
    ]),
    dict(h="Kiểm thử: quy tắc 1–2–0 và phủ mọi nhánh", gen=["cond.gen_ham_bac"], ask=[
        dict(id="d03-t6-01", topic="cond", type="concept", level=2,
             q="Đặc tả: doanh số (triệu đồng, số nguyên) **từ 50 trở lên** thì được thưởng. Theo quy tắc 1–2–0, bộ ca thử nào hợp lý nhất?",
             options=["30 (cơ sở); 50 và 49 (biên)", "50 và 50", "-1 và 1000000", "10, 20 và 30"], answer=0,
             explain=r'''1 ca cơ sở cho kịch bản thường gặp, 2 ca biên ngay **tại** ngưỡng (50) và ngay **ngoài** ngưỡng (49), nơi dễ nhầm `>` với `>=`. Giá trị âm hay cực lớn là ca ngoại lai, tạm bỏ qua.'''),
        dict(id="d03-t6-02", topic="cond", type="concept", level=1,
             q="Một hàm chạy với mọi ca thử mà **không báo lỗi**. Điều đó cho biết gì?",
             options=["Chưa chắc hàm đúng; phải so kết quả thực tế với kết quả mong đợi",
                      "Hàm chắc chắn đúng",
                      "Không cần thử thêm ca biên nữa",
                      "Hàm đã được kiểm thử hộp kính"],
             answer=0,
             explain=r'''Kiểm thử là quan sát kết quả thực tế và **so với kết quả mong đợi**. Hàm có thể chạy êm mà vẫn trả về sai, ví dụ nhầm `>` với `>=` ở ngưỡng.'''),
        dict(id="d03-t6-03", topic="cond", type="concept", level=3,
             q="Cần **ít nhất** bao nhiêu ca thử để mọi lệnh `print` dưới đây đều được chạy ít nhất một lần?",
             code=r'''
if a > 0:
    print("A")
else:
    print("B")
if b > 0:
    print("C")
else:
    print("D")
''',
             options=["2", "4", "1", "3"], answer=0,
             explain=r'''Hai `if` độc lập nên một ca chạy được một nhánh của **mỗi** `if`: ca `(a, b) = (1, 1)` in A, C và ca `(-1, -1)` in B, D. Cần 4 tổ hợp chỉ khi hai điều kiện lồng nhau và mỗi tổ hợp dẫn tới một nhánh riêng.'''),
        dict(id="d03-t6-04", topic="cond", type="concept", level=2,
             q="Đặc tả: vé 50000 đồng, người **từ 60 tuổi trở lên** chỉ trả 30000 đồng. Code lại viết `if tuoi > 60:`. Ca thử nào phát hiện được lỗi này?",
             options=["`tuoi = 60`", "`tuoi = 30`", "`tuoi = 75`", "`tuoi = 61`"], answer=0,
             explain=r'''Chỉ đúng tại ngưỡng, `60 > 60` sai nên người 60 tuổi bị tính 50000 thay vì 30000. Các ca 30, 61, 75 cho cùng kết quả với code đúng nên không lộ lỗi; vì vậy ca biên phải có giá trị **tại** ngưỡng.'''),
        dict(id="d03-t6-05", topic="cond", type="output", level=2,
             q="Đặc tả: đơn **từ 300000 đồng** được miễn phí giao hàng (phí 0), dưới mức đó phí 30000. Chạy ba ca thử dưới đây, kết quả in ra là gì?",
             code=r'''
def phi_ship(tong):
    if tong > 300000:
        return 0
    return 30000

print(phi_ship(100000) == 30000, phi_ship(300000) == 0, phi_ship(300001) == 0)
''',
             options=["True False True", "True True True", "False False True", "True True False"], answer=0,
             verify="stdout",
             explain=r'''Mỗi phép `==` so kết quả thực tế với kết quả mong đợi. Ca cơ sở và ca ngay ngoài ngưỡng đều đúng; chỉ ca **tại** ngưỡng 300000 sai vì code dùng `>` thay cho `>=`.'''),
        dict(id="d03-t6-06", topic="cond", type="concept", level=2,
             q="Bạn chỉ có đặc tả của hàm `phi_ship(tong)`, không xem được mã nguồn. Thông tin nào dùng được để chọn ca thử?",
             options=["Các ngưỡng nêu trong đặc tả, như mốc 300000 đồng",
                      "Số dòng lệnh trong thân hàm",
                      "Tên các biến bên trong hàm",
                      "Các nhánh `if` được viết trong hàm"],
             answer=0,
             explain=r'''Đây là kiểm thử hộp đen: chỉ dựa vào đặc tả. Ba thông tin còn lại nằm trong mã nguồn, chỉ dùng được khi kiểm thử hộp kính.'''),
    ]),
]
