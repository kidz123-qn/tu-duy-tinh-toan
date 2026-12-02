SECTIONS = [
    dict(h="Hàm dựng sẵn và tài liệu hàm", gen=[], ask=[
        dict(id="d06-t1-01", topic="func", type="concept", level=1,
             q="Nhóm nào gồm **toàn** hàm dựng sẵn, gọi được ngay mà không cần `def` hay `import`?",
             options=["`len`, `abs`, `round`, `type`",
                      "`inches_to_cm`, `kiem_tra`, `cong`",
                      "`def`, `return`, `global`",
                      "`append`, `split`, `upper`"],
             answer=0,
             explain=r'''Bốn hàm `len`, `abs`, `round`, `type` có sẵn trong Python. `inches_to_cm`... là hàm tự định nghĩa, `def`/`return` là từ khoá, còn `append`/`split` là phương thức gọi qua dấu chấm của list, chuỗi.'''),
        dict(id="d06-t1-02", topic="func", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(abs(3 - 10), max(-2, -8), min(4, 9, 1))
''',
             options=["7 -2 1", "-7 -2 1", "7 -8 1", "7 -2 4"], answer=0, verify="stdout",
             explain=r'''`abs(-7)` là `7`; trong hai số âm, `-2` lớn hơn `-8`; `min` xét mọi đối số nên ra `1`. Chọn `-8` là nhầm "lớn hơn" với "có trị tuyệt đối lớn hơn".'''),
        dict(id="d06-t1-03", topic="func", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(round(7.456, 1), round(7.5 + 0.4), round(9.99, 1))
''',
             options=["7.5 8 10.0", "7.4 7 9.9", "7.5 8.0 10.0", "7.5 8 10"], answer=0, verify="stdout",
             explain=r'''`round` làm tròn tới số gần nhất chứ không cắt bỏ, nên `7.456` thành `7.5` và `9.99` thành `10.0`. Bỏ tham số thứ hai thì kết quả là số nguyên `8`, không phải `8.0`.'''),
        dict(id="d06-t1-04", topic="func", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(int("12") + 3, str(12) + "3", float(7))
''',
             options=["15 123 7.0", "123 15 7.0", "15 15 7", "15 123 7"], answer=0, verify="stdout",
             explain=r'''`int("12")` cho số 12 nên cộng ra 15; `str(12) + "3"` là nối chuỗi thành `123`. `float(7)` đổi sang số thực nên in `7.0`.'''),
        dict(id="d06-t1-05", topic="func", type="concept", level=1,
             q="Trong chế độ tương tác, lệnh `help(__builtins__)` dùng để làm gì?",
             options=["Liệt kê mọi hàm dựng sẵn của Python kèm tài liệu",
                      "Cài thêm các hàm dựng sẵn mới",
                      "Xoá các hàm dựng sẵn khỏi bộ nhớ",
                      "Hiển thị mã nguồn chương trình bạn đang viết"],
             answer=0,
             explain=r'''`help(ten_ham)` cho tài liệu của một hàm, còn `help(__builtins__)` liệt kê toàn bộ hàm dựng sẵn. `help` chỉ đọc tài liệu, không thêm hay xoá hàm nào.'''),
        dict(id="d06-t1-06", topic="func", type="concept", level=2,
             q="Tài liệu của một hàm thường cho biết những gì?",
             options=["Tên hàm và tham số, mô tả hành vi và giá trị trả về, ví dụ sử dụng",
                      "Toàn bộ mã nguồn của thân hàm",
                      "Danh sách các chương trình đang gọi hàm đó",
                      "Thời gian chạy của hàm trên máy của bạn"],
             answer=0,
             explain=r'''Tài liệu hàm viết cho người **dùng** hàm: cần truyền gì, nhận lại gì. Người dùng không cần đọc mã nguồn bên trong để gọi đúng hàm.'''),
    ]),
    dict(h="Định nghĩa hàm và gọi hàm", gen=[], ask=[
        dict(id="d06-t2-01", topic="func", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def ve(n):
    print("*" * n)

ve(3)
ve(1)
''',
             options=["***\n*", "***", "*\n***", "****"], answer=0, verify="stdout",
             explain=r'''Mỗi lời gọi thực thi lại thân hàm với đối số mới: lần đầu `n = 3`, lần sau `n = 1`. Hàm định nghĩa một lần nhưng gọi được bao nhiêu lần cũng được.'''),
        dict(id="d06-t2-02", topic="func", type="concept", level=1,
             q="Tệp chỉ có định nghĩa `def tinh_diem(gk, ck): ...` mà chạy xong không thấy gì xảy ra. Nguyên nhân hay gặp nhất là gì?",
             options=["Chưa có lời gọi `tinh_diem(...)` nào; định nghĩa hàm không thực thi thân hàm",
                      "Python bỏ qua mọi hàm có tham số",
                      "Hàm phải đặt ở cuối tệp mới chạy",
                      "Thiếu lệnh `import tinh_diem`"],
             answer=0,
             explain=r'''`def` chỉ tạo hàm; thân hàm chỉ chạy khi có lời gọi như `tinh_diem(7, 8)`. Hàm trong cùng tệp thì không cần `import`.'''),
        dict(id="d06-t2-03", topic="func", type="concept", level=1,
             q="Hàm `def doi_tien(usd):` được gọi bằng `doi_tien(so_tien)` với `so_tien = 20`. Phát biểu nào đúng?",
             options=["Tham số `usd` nhận giá trị 20 của đối số `so_tien`; hai tên không cần giống nhau",
                      "Lỗi, vì đối số phải có đúng tên `usd`",
                      "`so_tien` là tham số, còn `usd` là đối số",
                      "`usd` và `so_tien` trở thành cùng một biến toàn cục"],
             answer=0,
             explain=r'''Tham số là tên viết trong dòng `def`; đối số là giá trị truyền vào lúc gọi, viết bằng biến hay biểu thức nào cũng được. Python chỉ chuyển **giá trị** 20 vào `usd`.'''),
        dict(id="d06-t2-04", topic="func", type="bug", level=1,
             q="Bạn muốn in `UET` nhưng màn hình lại hiện dạng `<function lay_ten at 0x...>`. Vì sao?",
             code=r'''
def lay_ten():
    return "UET"

print(lay_ten)
''',
             options=["Thiếu cặp ngoặc: `lay_ten` là bản thân hàm, `lay_ten()` mới là lời gọi hàm",
                      "Hàm thiếu lệnh `print` bên trong",
                      "Trong hàm phải dùng `print` thay cho `return`",
                      "Hàm phải có ít nhất một tham số"],
             answer=0,
             explain=r'''Không có `()` thì hàm không chạy, `print` chỉ in ra thông tin về đối tượng hàm. Sửa thành `print(lay_ten())` để in giá trị trả về `UET`.'''),
        dict(id="d06-t2-05", topic="func", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
def chu_vi(r):
    return 2 * 3.14 * r

print(chu_vi(2, 3))
''',
             options=["Lỗi TypeError", "In ra: 12.56", "In ra: 12.56 18.84", "Lỗi NameError"], answer=0, verify="error:TypeError",
             explain=r'''Hàm có một tham số nhưng lời gọi truyền hai đối số, nên Python ném `TypeError`. Python không tự bỏ đối số thừa, cũng không gọi hàm lần lượt cho từng đối số.'''),
        dict(id="d06-t2-06", topic="func", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def tinh(x):
    return x * 10

a = 4
print(tinh(a + 1))
''',
             options=["50", "41", "40", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''Đối số `a + 1` được tính ra `5` trước, rồi giá trị đó mới truyền vào tham số `x`. Chọn `41` là nhầm thành `tinh(a) + 1`.'''),
    ]),
    dict(h="return: đầu ra của hàm", gen=["func.gen_print_return", "func.gen_return_som"], ask=[
        dict(id="d06-t3-01", topic="func", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def nhan_ba(x):
    return x * 3

print(nhan_ba(2) + nhan_ba(4))
''',
             options=["18", "6 12", "None", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''Mỗi lời gọi trả về một số (`6` và `12`), nên dùng được ngay trong phép cộng: `18`. Hàm không in gì, chỉ `print` bên ngoài in kết quả.'''),
        dict(id="d06-t3-02", topic="func", type="bug", level=2,
             q="Chạy đoạn code sau thì kết thúc thế nào?",
             code=r'''
def binh_phuong(x):
    print(x * x)

print(binh_phuong(3) + 1)
''',
             options=["Lỗi TypeError", "10", "9\n10", "None"], answer=0, verify="error:TypeError",
             explain=r'''Hàm in `9` rồi trả về `None` vì không có `return`. Phép `None + 1` không hợp lệ nên chương trình dừng với `TypeError`; muốn ra `10` thì phải `return x * x`.'''),
        dict(id="d06-t3-03", topic="func", type="concept", level=1,
             q="Bộ chấm gọi `kq = tinh_tong(3, 4)` rồi so `kq` với `7`. Cách viết nào **qua** được bộ chấm?",
             options=["`def tinh_tong(a, b): return a + b`",
                      "`def tinh_tong(a, b): print(a + b)`",
                      "`def tinh_tong(a, b): a + b`",
                      "`def tinh_tong(a, b): s = a + b`"],
             answer=0,
             explain=r'''Chỉ `return` đưa giá trị về nơi gọi. Ba cách còn lại đều làm hàm trả về `None`; cách dùng `print` hiện `7` trên màn hình nhưng `kq` vẫn là `None`.'''),
        dict(id="d06-t3-04", topic="func", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def tim(n):
    for i in range(1, n):
        if i * i > n:
            return i
    return -1

print(tim(10), tim(2))
''',
             options=["4 -1", "9 -1", "4 None", "3 -1"], answer=0, verify="stdout",
             explain=r'''Với `n = 10`, lần đầu `i * i > 10` là ở `i = 4`, và `return` dừng hàm ngay nên vòng lặp không chạy tới 9. Với `n = 2`, không `i` nào thoả nên hàm tới `return -1` sau vòng lặp.'''),
        dict(id="d06-t3-05", topic="func", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def dau(n):
    if n > 0:
        return "dương"

print(dau(5), dau(-2))
''',
             options=["dương None", "dương", "dương dương", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''Với `-2`, điều kiện sai nên hàm chạy hết thân mà không gặp `return` nào, và trả về `None`. Python không báo lỗi, cũng không bỏ qua giá trị đó khi in.'''),
        dict(id="d06-t3-06", topic="func", type="concept", level=2,
             q="Phát biểu nào **sai** về `return`?",
             options=["Một hàm chỉ được có đúng một câu lệnh `return`",
                      "Hàm có thể có nhiều `return`, nhưng mỗi lần gọi chỉ một `return` được thực thi",
                      "Hàm không có `return` trả về `None`",
                      "Lệnh nằm sau `return` trong cùng khối không bao giờ chạy"],
             answer=0,
             explain=r'''Hàm được phép có nhiều `return`, thường nằm ở các nhánh `if` khác nhau. Gặp `return` nào trước thì hàm dừng ở đó, nên mỗi lần gọi chỉ một `return` chạy.'''),
    ]),
    dict(h="Đối số theo vị trí và theo tên", gen=["func.gen_keyword_args"], ask=[
        dict(id="d06-t4-01", topic="func", type="bug", level=1,
             q="Cần chia đều 200000 đồng cho 4 người. Đoạn code sau sai ở đâu?",
             code=r'''
def chia_deu(tong, so_nguoi):
    return tong / so_nguoi

print(chia_deu(4, 200000))
''',
             options=["Đối số vị trí ghép theo thứ tự nên `tong` nhận 4 và `so_nguoi` nhận 200000; phải gọi `chia_deu(200000, 4)` hoặc gọi theo tên",
                      "Phải dùng `//` thay cho `/`",
                      "Không sai: Python tự ghép đối số theo ý nghĩa của tên tham số",
                      "Hàm thiếu lệnh `print` bên trong"],
             answer=0,
             explain=r'''Đối số vị trí chỉ được ghép theo **thứ tự**, Python không đoán ý nghĩa. Viết `chia_deu(so_nguoi=4, tong=200000)` cũng đúng vì khi gọi theo tên thì thứ tự không quan trọng.'''),
        dict(id="d06-t4-02", topic="func", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def gioi_thieu(ten, tuoi, lop="K69"):
    return ten + " " + str(tuoi) + " " + lop

print(gioi_thieu("Lan", lop="K70", tuoi=19))
''',
             options=["Lan 19 K70", "Lan K70 19", "Lan 19 K69", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''`"Lan"` ghép theo vị trí vào `ten`; hai đối số theo tên ghép đúng vào `tuoi` và `lop` dù viết theo thứ tự nào. `lop` đã được truyền nên không dùng giá trị mặc định `K69`.'''),
        dict(id="d06-t4-03", topic="func", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def tinh_tien(so_luong, don_gia=5000):
    return so_luong * don_gia

print(tinh_tien(3), tinh_tien(3, 2000))
''',
             options=["15000 6000", "15000 15000", "Lỗi TypeError", "6000 6000"], answer=0, verify="stdout",
             explain=r'''Lần gọi đầu bỏ qua `don_gia` nên nó lấy giá trị mặc định 5000. Lần gọi sau truyền 2000 thì giá trị này thay cho giá trị mặc định.'''),
        dict(id="d06-t4-04", topic="func", type="concept", level=1,
             q="Gọi hàm bằng đối số theo tên, ví dụ `f(x=1, y=2)`, có lợi gì?",
             options=["Đối số được ghép theo tên tham số nên thứ tự viết không còn quan trọng",
                      "Hàm chạy nhanh hơn",
                      "Không cần khai báo tham số trong dòng `def`",
                      "Truyền được nhiều đối số hơn số tham số"],
             answer=0,
             explain=r'''Tên tham số vẫn phải có trong `def`, và số đối số vẫn phải khớp. Gọi theo tên chỉ giúp ghép đúng chỗ mà không phụ thuộc thứ tự, đồng thời dễ đọc hơn.'''),
        dict(id="d06-t4-05", topic="func", type="concept", level=2,
             q="Tài liệu ghi `round(number, ndigits=None)`. Lời gọi nào **gây lỗi**?",
             options=["`round()`", "`round(2.7)`", "`round(2.75, 1)`", "`round(ndigits=1, number=2.75)`"],
             answer=0,
             explain=r'''`number` không có giá trị mặc định nên bắt buộc phải truyền; thiếu nó là `TypeError`. `ndigits` có mặc định nên được bỏ qua, và gọi theo tên thì đổi thứ tự vẫn hợp lệ.'''),
        dict(id="d06-t4-06", topic="func", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def phi_ship(kg, noi_thanh=True):
    if noi_thanh:
        return 15 + kg
    return 30 + kg * 2

print(phi_ship(2), phi_ship(noi_thanh=False, kg=3))
''',
             options=["17 36", "17 18", "34 36", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''Lời gọi đầu không truyền `noi_thanh` nên nó lấy mặc định `True`: `15 + 2 = 17`. Lời gọi sau ghép theo tên: `kg = 3`, `noi_thanh = False`, nên ra `30 + 6 = 36`.'''),
    ]),
    dict(h="Ngăn xếp lời gọi (call stack)", gen=["func.gen_call_order"], ask=[
        dict(id="d06-t5-01", topic="func", type="concept", level=1,
             q="Mỗi lần một hàm được gọi, Python làm gì trên ngăn xếp lời gọi?",
             options=["Tạo một khung (frame) mới chứa tham số và biến cục bộ của lần gọi đó",
                      "Xoá mọi khung đang có rồi mới tạo khung mới",
                      "Dùng chung một khung duy nhất cho mọi lời gọi",
                      "Sao chép toàn bộ chương trình sang một vùng nhớ mới"],
             answer=0,
             explain=r'''Mỗi lời gọi có khung riêng, đặt lên trên cùng ngăn xếp. Các khung đang chờ bên dưới vẫn được giữ, nhờ đó hàm gọi vẫn còn nguyên biến của nó khi được quay về.'''),
        dict(id="d06-t5-02", topic="func", type="concept", level=2,
             q="Hàm `f` gán biến cục bộ `dem = 0` rồi tăng nó lên. Gọi `f()` hai lần liên tiếp. Phát biểu nào đúng?",
             options=["Mỗi lần gọi có khung mới, nên lần gọi thứ hai bắt đầu lại với `dem = 0`",
                      "Lần gọi thứ hai dùng tiếp giá trị `dem` của lần gọi thứ nhất",
                      "Lần gọi thứ hai gây lỗi vì `dem` đã tồn tại",
                      "Sau lần gọi đầu, `dem` trở thành biến toàn cục"],
             answer=0,
             explain=r'''Khung của lần gọi trước đã bị xoá khi hàm kết thúc, kéo theo biến cục bộ của nó. Lần gọi sau được tạo khung mới hoàn toàn nên không nhớ gì từ lần trước.'''),
        dict(id="d06-t5-03", topic="func", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def b():
    print("B")

def a():
    b()
    print("A")
    b()

a()
print("Hết")
''',
             options=["B\nA\nB\nHết", "A\nB\nB\nHết", "B\nA\nHết", "B\nB\nA\nHết"], answer=0, verify="stdout",
             explain=r'''Trong `a`, mỗi lời gọi `b()` chạy xong rồi quay lại đúng dòng tiếp theo của `a`. Thứ tự là B, A, B; sau khi `a` kết thúc mới tới `print("Hết")`.'''),
        dict(id="d06-t5-04", topic="func", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def g(x):
    print("g", x)
    return x + 1

def f(x):
    y = g(x * 2)
    print("f", y)

f(3)
''',
             options=["g 6\nf 7", "f 7\ng 6", "g 3\nf 4", "g 6\nf 6"], answer=0, verify="stdout",
             explain=r'''`f(3)` phải gọi `g(6)` để có giá trị cho `y`, nên `g` in trước. `g` trả về `7` cho `y`, rồi `f` mới chạy tiếp dòng `print`.'''),
        dict(id="d06-t5-05", topic="func", type="concept", level=2,
             q="`main` gọi `doc_du_lieu`, rồi `doc_du_lieu` gọi `tach_so`. Ngay sau khi `tach_so` chạy xong và trả kết quả, trên ngăn xếp còn khung của những hàm nào?",
             options=["`main` và `doc_du_lieu`", "Chỉ `main`", "`main`, `doc_du_lieu` và `tach_so`", "Không còn khung nào"],
             answer=0,
             explain=r'''Chỉ khung của hàm vừa kết thúc (`tach_so`) bị xoá. `doc_du_lieu` nhận kết quả rồi chạy tiếp, còn `main` vẫn đang chờ bên dưới.'''),
        dict(id="d06-t5-06", topic="func", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def f(n):
    n = n + 1
    return n

def g(n):
    k = f(n * 10)
    return n + k

print(g(2))
''',
             options=["23", "42", "22", "21"], answer=0, verify="stdout",
             explain=r'''`f` và `g` có khung riêng, nên `n` trong `f` (21) không phải `n` trong `g` (vẫn là 2). Vì vậy `g` trả về `2 + 21 = 23`; chọn `42` là nghĩ `f` đã đổi `n` của `g`.'''),
    ]),
    dict(h="Biến cục bộ, biến toàn cục và global", gen=["func.gen_global_local"], ask=[
        dict(id="d06-t6-01", topic="func", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
thue = 10

def gia_sau_thue(gia):
    return gia + gia * thue // 100

print(gia_sau_thue(200))
''',
             options=["220", "200", "Lỗi NameError", "Lỗi UnboundLocalError"], answer=0, verify="stdout",
             explain=r'''Hàm được phép **đọc** biến toàn cục `thue`. Không có lệnh gán `thue` trong hàm nên không phát sinh `UnboundLocalError`.'''),
        dict(id="d06-t6-02", topic="func", type="bug", level=1,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
def tinh():
    ket_qua = 5 * 4
    return ket_qua

tinh()
print(ket_qua)
''',
             options=["Lỗi NameError", "In ra: 20", "In ra: None", "Lỗi UnboundLocalError"], answer=0, verify="error:NameError",
             explain=r'''`ket_qua` là biến cục bộ, bị xoá cùng khung khi hàm kết thúc, nên bên ngoài không có tên này. Muốn dùng kết quả thì viết `x = tinh()` rồi `print(x)`.'''),
        dict(id="d06-t6-03", topic="func", type="concept", level=1,
             q="Tham số của một hàm thuộc loại biến nào?",
             options=["Biến cục bộ của hàm đó",
                      "Biến toàn cục",
                      "Hằng số, không được gán lại trong hàm",
                      "Biến dùng chung với nơi gọi: gán lại tham số thì biến ở nơi gọi đổi theo"],
             answer=0,
             explain=r'''Tham số được tạo trong khung của lần gọi, giống mọi biến cục bộ khác. Gán lại tham số chỉ đổi tên cục bộ đó, biến của nơi gọi giữ nguyên; muốn đưa kết quả ra thì `return`.'''),
        dict(id="d06-t6-04", topic="func", type="concept", level=3,
             q="Vì sao lời gọi `cong_diem()` gây `UnboundLocalError` ngay ở dòng `print`?",
             code=r'''
diem = 5

def cong_diem():
    print(diem)
    diem = diem + 1
''',
             options=["Có lệnh gán `diem = ...` trong hàm nên `diem` là biến cục bộ trong **cả** hàm; dòng `print` đọc nó khi chưa có giá trị",
                      "Hàm không được phép đọc biến toàn cục",
                      "Dòng `print` phải đặt sau lệnh gán",
                      "Hàm thiếu `return`"],
             answer=0,
             explain=r'''Python quyết định một tên là cục bộ dựa vào việc có lệnh gán ở **bất kỳ đâu** trong hàm. Chuyển `print` xuống dưới cũng không hết lỗi; phải thêm `global diem` hoặc truyền qua tham số.'''),
        dict(id="d06-t6-05", topic="func", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
he_so = 1

def dat_he_so(k):
    global he_so
    he_so = k

dat_he_so(3)
print(he_so * 5)
''',
             options=["15", "5", "Lỗi NameError", "Lỗi UnboundLocalError"], answer=0, verify="stdout",
             explain=r'''Nhờ `global he_so`, lệnh gán trong hàm đổi chính biến toàn cục thành 3, nên dòng cuối in `15`. Thiếu dòng `global` thì `he_so = k` chỉ tạo biến cục bộ và kết quả sẽ là `5`.'''),
        dict(id="d06-t6-06", topic="func", type="concept", level=1,
             q="Muốn hàm `tang()` **gán lại** được biến toàn cục `diem`, cần viết gì trong hàm?",
             options=["Dòng `global diem` ở đầu thân hàm, trước lệnh gán",
                      "Đặt tên tham số của hàm là `diem`",
                      "Thêm `return diem` ở cuối hàm",
                      "Gán lại `diem = 0` ở đầu hàm"],
             answer=0,
             explain=r'''Không có `global`, mọi lệnh gán `diem = ...` trong hàm chỉ tạo biến cục bộ. Đặt tham số tên `diem` cũng chỉ là thêm một biến cục bộ trùng tên.'''),
    ]),
]
