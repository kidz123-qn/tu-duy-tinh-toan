SECTIONS = [
    dict(h="Biến, kiểu dữ liệu và kiểu động", gen=[], ask=[
        dict(id="d01-t1-01", topic="expr", type="concept", level=1,
             q="Phát biểu nào **sai** về biến trong Python?",
             options=["Phải khai báo kiểu cho biến trước lần gán đầu tiên",
                      "Một biến có thể đang chứa `int` rồi sau đó chứa `str`",
                      "`myVar` và `myvar` là hai biến khác nhau",
                      "`m, n = 1, 2.5` gán 1 cho `m` và 2.5 cho `n`"],
             answer=0,
             explain=r'''Python dùng kiểu động: không khai báo kiểu, kiểu của biến đi theo giá trị đang được gán và đổi được khi gán lại. Ba phát biểu còn lại đều đúng.'''),
        dict(id="d01-t1-02", topic="expr", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [1, 2]
b = (1, 2)
c = {"x": 1}
print(type(a), type(b), type(c))
''',
             options=["<class 'list'> <class 'tuple'> <class 'dict'>",
                      "<class 'list'> <class 'list'> <class 'set'>",
                      "<class 'tuple'> <class 'list'> <class 'dict'>",
                      "<class 'list'> <class 'tuple'> <class 'set'>"],
             answer=0, verify="stdout",
             explain=r'''Ngoặc vuông tạo `list`, ngoặc tròn tạo `tuple`. Ngoặc nhọn chứa các cặp `khóa: giá trị` là `dict`; chọn `set` là quên rằng set chỉ chứa các giá trị đơn, không có dấu `:`.'''),
        dict(id="d01-t1-03", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a, b = 3, 5
a = b
b = a
print(a, b)
''',
             options=["5 5", "5 3", "3 5", "3 3"], answer=0, verify="stdout",
             explain=r'''Sau `a = b`, `a` là 5; dòng tiếp theo gán giá trị **hiện tại** của `a` (5) cho `b`. Chọn `5 3` là nghĩ hai lệnh này hoán đổi được hai biến, nhưng giá trị 3 đã mất từ dòng thứ hai.'''),
        dict(id="d01-t1-04", topic="expr", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
diem = 8
Diem = 5
print(diem + Diem)
''',
             options=["13", "10", "16", "Lỗi NameError"], answer=0, verify="stdout",
             explain=r'''Tên biến phân biệt hoa thường nên `diem` và `Diem` là hai biến khác nhau: `8 + 5 = 13`. Chọn 10 là nghĩ dòng thứ hai ghi đè lên `diem`.'''),
        dict(id="d01-t1-05", topic="expr", type="concept", level=2,
             q="Tên nào sau đây **không** dùng được làm tên biến?",
             options=["`else`", "`Else`", "`else_`", "`_else`"], answer=0,
             explain=r'''`else` là từ khóa nên không đặt làm tên biến. Vì Python phân biệt hoa thường, `Else` là tên khác và hợp lệ; `else_`, `_else` chỉ gồm chữ cái và dấu `_` nên cũng hợp lệ.'''),
        dict(id="d01-t1-06", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(type(True), type("5"), type(None))
''',
             options=["<class 'bool'> <class 'str'> <class 'NoneType'>",
                      "<class 'bool'> <class 'int'> <class 'NoneType'>",
                      "<class 'str'> <class 'str'> <class 'NoneType'>",
                      "<class 'bool'> <class 'str'> <class 'None'>"],
             answer=0, verify="stdout",
             explain=r'''`True` là `bool`; `"5"` nằm trong dấu nháy nên là `str` dù trông như số; `None` thuộc kiểu `NoneType`. Chọn `int` cho `"5"` là quên rằng dấu nháy tạo ra chuỗi.'''),
    ]),
    dict(h="Ép kiểu (type casting)", gen=["expr.gen_ep_kieu"], ask=[
        dict(id="d01-t2-01", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(int(-2.7), int(5.5))
''',
             options=["-2 5", "-3 6", "-3 5", "-2 6"], answer=0, verify="stdout",
             explain=r'''`int()` **cắt bỏ** phần thập phân, không làm tròn: `-2.7` thành `-2`, `5.5` thành `5`. Chọn `-3 6` là nhầm với làm tròn.'''),
        dict(id="d01-t2-02", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
n = 25
s = str(n) + "0"
print(int(s) + 1)
''',
             options=["251", "26", "2501", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''`str(n) + "0"` là nối chuỗi: `"250"`. Ép lại sang `int` rồi cộng 1 được 251. Chọn 26 là tưởng `+ "0"` cộng thêm số 0.'''),
        dict(id="d01-t2-03", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
gia = "7.9"
print(int(float(gia)))
''',
             options=["7", "8", "Lỗi ValueError", "7.9"], answer=0, verify="stdout",
             explain=r'''`float("7.9")` đổi chuỗi thành số thực 7.9, sau đó `int(7.9)` cắt phần thập phân còn 7. Chỉ `int("7.9")` mới gây `ValueError`; ở đây `int` nhận số thực chứ không nhận chuỗi.'''),
        dict(id="d01-t2-04", topic="expr", type="concept", level=1,
             q="Biểu thức nào sau đây gây lỗi `TypeError`?",
             options=['`"Điểm: " + 9`', '`"Điểm: " + str(9)`', '`"9" * 2`', '`int("9") + 1`'], answer=0,
             explain=r'''Python không tự đổi kiểu giữa chuỗi và số nên `+` không nối được `str` với `int`. `"9" * 2` hợp lệ (lặp chuỗi thành `'99'`), hai biểu thức còn lại đã ép kiểu đúng.'''),
        dict(id="d01-t2-05", topic="expr", type="concept", level=2,
             q="Phát biểu nào **sai** về ép kiểu?",
             options=["`int(4.8)` làm tròn thành `5`",
                      '`float("3")` cho `3.0`',
                      "`str(12)` cho chuỗi `'12'`",
                      '`int("12")` cho số nguyên `12`'],
             answer=0,
             explain=r'''`int()` cắt bỏ phần thập phân nên `int(4.8)` là `4`, không phải `5`. Ba phát biểu còn lại đều đúng.'''),
        dict(id="d01-t2-06", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = float("4")
b = int(a)
print(a, b, str(b) * 2)
''',
             options=["4.0 4 44", "4 4 8", "4.0 4 8", "4.0 4.0 44"], answer=0, verify="stdout",
             explain=r'''`float("4")` là `4.0`, `int(4.0)` là `4`. `str(b)` là chuỗi `"4"`, nhân 2 thành lặp chuỗi `"44"`. Chọn 8 là quên rằng `str(b)` đã là chuỗi.'''),
    ]),
    dict(h="Toán tử số học", gen=["expr.gen_chia_nguyen_du"], ask=[
        dict(id="d01-t3-01", topic="expr", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(9 / 3, 9 // 2, 2 ** 4)
''',
             options=["3.0 4 16", "3 4 16", "3.0 4.5 16", "3.0 4 8"], answer=0, verify="stdout",
             explain=r'''`/` luôn ra `float` kể cả khi chia hết (`3.0`); `//` lấy phần nguyên (`4`); `**` là lũy thừa (`2 ** 4 = 16`). Chọn 8 là nhầm `**` với phép nhân.'''),
        dict(id="d01-t3-02", topic="expr", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
n = 4096
print(n % 10, n // 10)
''',
             options=["6 409", "409 6", "6 409.6", "6 4"], answer=0, verify="stdout",
             explain=r'''`n % 10` là chữ số hàng đơn vị (6), `n // 10` bỏ chữ số đó đi (409). `409.6` là kết quả của `/`, không phải `//`.'''),
        dict(id="d01-t3-03", topic="expr", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(-9 // 4, int(-9 / 4))
''',
             options=["-3 -2", "-2 -2", "-3 -3", "-2 -3"], answer=0, verify="stdout",
             explain=r'''`-9 / 4` là `-2.25`. `//` làm tròn **xuống** nên ra `-3`, còn `int()` cắt bỏ phần thập phân nên ra `-2`. Với số âm hai cách này cho kết quả khác nhau.'''),
        dict(id="d01-t3-04", topic="expr", type="concept", level=1,
             q="Biểu thức nào cho kết quả kiểu `int`?",
             options=["`8 // 2`", "`8 / 2`", "`8 // 2.0`", "`8.0 % 3`"], answer=0,
             explain=r'''`/` luôn trả về `float` (`4.0`). Khi một toán hạng là `float` thì kết quả cũng là `float`, nên `8 // 2.0` là `4.0` và `8.0 % 3` là `2.0`.'''),
        dict(id="d01-t3-05", topic="expr", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
phut = 200
print(phut // 60, "giờ", phut % 60, "phút")
''',
             options=["3 giờ 20 phút", "20 giờ 3 phút", "3.3333333333333335 giờ 20 phút", "3 giờ 33 phút"],
             answer=0, verify="stdout",
             explain=r'''200 = 3 × 60 + 20, nên `//` cho 3 giờ và `%` cho 20 phút còn thừa. Chọn `3 giờ 33 phút` là đọc nhầm phần thập phân `.33` của `200 / 60` thành số phút.'''),
        dict(id="d01-t3-06", topic="expr", type="concept", level=2,
             q="Muốn kiểm tra số nguyên `n` là số **lẻ**, dùng biểu thức nào?",
             options=["`n % 2 == 1`", "`n / 2 == 1`", "`n // 2 == 1`", "`n % 2 == 0`"], answer=0,
             explain=r'''Số lẻ chia 2 dư 1, nên dùng `%`. `n / 2 == 1` chỉ đúng khi `n = 2`, `n // 2 == 1` chỉ đúng khi `n` là 2 hoặc 3; còn `n % 2 == 0` là điều kiện số chẵn.'''),
    ]),
    dict(h="So sánh và logic", gen=["expr.gen_so_sanh"], ask=[
        dict(id="d01-t4-01", topic="expr", type="concept", level=1,
             q="Biểu thức nào sau đây có giá trị `True`?",
             options=['`"Banana" < "apple"`', '`"apple" < "Apple"`', '`"abc" < "ab"`', '`"9" < "10"`'], answer=0,
             explain=r'''Chuỗi được so từng ký tự theo mã Unicode và chữ hoa nhỏ hơn chữ thường, nên `"B" < "a"`. `"ab"` là tiền tố nên nhỏ hơn `"abc"`; `"9" < "10"` sai vì ký tự `'9'` lớn hơn `'1'`.'''),
        dict(id="d01-t4-02", topic="expr", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = 10
b = a == 10
print(b, type(b))
''',
             options=["True <class 'bool'>", "10 <class 'int'>", "True <class 'int'>", "False <class 'bool'>"],
             answer=0, verify="stdout",
             explain=r'''Dòng 2 gán **kết quả của phép so sánh** `a == 10` cho `b`, mà phép so sánh luôn cho `bool`. Chọn `10 <class 'int'>` là đọc `==` thành phép gán.'''),
        dict(id="d01-t4-03", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
print([2, 10] < [3, 1], (5, 1) > (5,), [1, 2] == [2, 1])
''',
             options=["True True False", "False True False", "True False False", "True True True"],
             answer=0, verify="stdout",
             explain=r'''List và tuple so từng phần tử từ trái sang phải: `2 < 3` quyết định ngay. `(5,)` là tiền tố của `(5, 1)` nên nhỏ hơn. `[1, 2]` và `[2, 1]` khác thứ tự nên không bằng nhau. Chọn `False` ở vế đầu là so theo tổng các phần tử.'''),
        dict(id="d01-t4-04", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
tuoi = 17
co_ve = True
print(tuoi >= 18 and co_ve, not co_ve or tuoi < 18)
''',
             options=["False True", "True True", "False False", "True False"], answer=0, verify="stdout",
             explain=r'''`tuoi >= 18` sai nên `and` cho `False`. Vế sau là `(not True) or True` = `False or True` = `True`. Chọn `False False` là hiểu `not` phủ định cả biểu thức phía sau.'''),
        dict(id="d01-t4-05", topic="expr", type="concept", level=1,
             q="Muốn kiểm tra `t = 0.1 + 0.7` có bằng `0.8` hay không, cách viết nào đáng tin cậy?",
             options=["`math.isclose(t, 0.8)`", "`t == 0.8`", "`t = 0.8`", "`int(t) == int(0.8)`"], answer=0,
             explain=r'''Số thực được lưu gần đúng (`0.1 + 0.7` là `0.7999999999999999`) nên `t == 0.8` cho `False`. `t = 0.8` là phép gán, còn `int(...)` cắt hết phần thập phân nên số nào trong khoảng 0 đến 1 cũng "bằng" nhau.'''),
        dict(id="d01-t4-06", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
import math
a = 1.1 + 2.2
print(a == 3.3, math.isclose(a, 3.3))
''',
             options=["False True", "True True", "False False", "True False"], answer=0, verify="stdout",
             explain=r'''`1.1 + 2.2` được lưu là `3.3000000000000003`, nên `==` cho `False`. `math.isclose` chấp nhận sai số rất nhỏ nên cho `True`.'''),
    ]),
    dict(h="Toán tử bit, gán và thành viên", gen=["expr.gen_bit", "expr.gen_gan_kem"], ask=[
        dict(id="d01-t5-01", topic="expr", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(5 & 3, 5 | 3)
''',
             options=["1 7", "7 1", "3 5", "1 6"], answer=0, verify="stdout",
             explain=r'''`5` là `101`, `3` là `011`. AND giữ bit 1 ở cả hai: `001` = 1; OR giữ bit 1 ở ít nhất một bên: `111` = 7. Chọn `3 5` là nhầm `&`, `|` với `and`, `or`.'''),
        dict(id="d01-t5-02", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(~6, 6 >> 1, 6 << 2)
''',
             options=["-7 3 24", "-6 3 24", "-7 12 3", "-7 3 12"], answer=0, verify="stdout",
             explain=r'''`~a` luôn bằng `-a - 1` nên `~6` là `-7`. Dịch phải 1 bit là chia nguyên cho 2 (3); dịch trái 2 bit là nhân 4 (24). Chọn `-6` là nhầm `~` với dấu trừ.'''),
        dict(id="d01-t5-03", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "ab"
s *= 2
n = 17
n //= 5
n += 1
print(s, n)
''',
             options=["abab 4", "abab 4.4", "ab2 4", "abab 3"], answer=0, verify="stdout",
             explain=r'''`s *= 2` là `s = s * 2`, với chuỗi thì lặp chuỗi thành `abab`. `n` lần lượt là 17 → `17 // 5 = 3` → 4. Chọn `4.4` là nhầm `//=` với `/=`.'''),
        dict(id="d01-t5-04", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "Tu duy tinh toan"
print("tinh" in s, "Toan" in s, "duy t" not in s)
''',
             options=["True False False", "True True False", "True False True", "True True True"],
             answer=0, verify="stdout",
             explain=r'''`in` với chuỗi kiểm tra chuỗi con và phân biệt hoa thường: `"Toan"` không có vì trong `s` là `toan`. `"duy t"` có trong `s` nên `not in` cho `False`.'''),
        dict(id="d01-t5-05", topic="expr", type="concept", level=1,
             q="Phát biểu nào **sai** về toán tử gán kèm tính toán?",
             options=["`x **= 2` nghĩa là `x = x * 2`", "`x -= 1` nghĩa là `x = x - 1`",
                      "`x //= 2` nghĩa là `x = x // 2`", "`x %= 3` nghĩa là `x = x % 3`"], answer=0,
             explain=r'''`x op= v` luôn nghĩa là `x = x op v` với **đúng** toán tử `op`, nên `x **= 2` là `x = x ** 2` (bình phương), không phải nhân đôi.'''),
        dict(id="d01-t5-06", topic="expr", type="concept", level=2,
             q="Cho `ds = [10, 20, 30]`. Biểu thức nào có giá trị `True`?",
             options=["`20 in ds`", "`[10, 20] in ds`", '`"10" in ds`', "`2 in ds`"], answer=0,
             explain=r'''Với list, `in` kiểm tra có **phần tử** nào bằng giá trị đó không. `[10, 20]` không phải một phần tử của `ds`, chuỗi `"10"` khác số `10`, và `2` không phải phần tử (khác với tìm chuỗi con trong chuỗi).'''),
    ]),
    dict(h="Độ ưu tiên toán tử", gen=["expr.gen_uu_tien"], ask=[
        dict(id="d01-t6-01", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(10 - 4 / 2 * 3)
''',
             options=["4.0", "9.0", "4", "9.333333333333334"], answer=0, verify="stdout",
             explain=r'''`/` và `*` cùng bậc, tính từ trái sang phải trước phép trừ: `4 / 2 = 2.0`, `2.0 * 3 = 6.0`, `10 - 6.0 = 4.0`. Kết quả là `float` vì có `/`; chọn `9.0` là trừ trước.'''),
        dict(id="d01-t6-02", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(2 ** 1 ** 3, 10 - 3 - 2)
''',
             options=["2 5", "8 5", "2 9", "8 9"], answer=0, verify="stdout",
             explain=r'''Lũy thừa tính từ **phải sang trái**: `2 ** (1 ** 3)` = `2 ** 1` = 2. Phép trừ thì tính từ trái sang phải: `(10 - 3) - 2` = 5. Chọn 8 là tính `2 ** 1` trước như các phép toán khác.'''),
        dict(id="d01-t6-03", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(2 + 6 >> 1)
''',
             options=["4", "5", "16", "3"], answer=0, verify="stdout",
             explain=r'''Toán tử số học được tính trước dịch bit: `(2 + 6) >> 1` = `8 >> 1` = 4. Chọn 5 là tính `6 >> 1` trước rồi mới cộng 2.'''),
        dict(id="d01-t6-04", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = 3
print(a < 5 or a > 4 and a == 0, (a < 5 or a > 4) and a == 0)
''',
             options=["True False", "False False", "True True", "False True"], answer=0, verify="stdout",
             explain=r'''`and` được tính trước `or`: vế đầu là `True or (False and False)` = `True`. Vế sau có ngoặc nên `or` tính trước: `True and False` = `False`. Chọn `False False` là tính từ trái sang phải như nhau cho cả hai.'''),
        dict(id="d01-t6-05", topic="expr", type="concept", level=1,
             q="Thứ tự ưu tiên của các nhóm toán tử, từ **cao xuống thấp**, là gì?",
             options=["Số học → bit → so sánh → logic", "So sánh → số học → logic → bit",
                      "Logic → so sánh → bit → số học", "Số học → so sánh → bit → logic"],
             answer=0,
             explain=r'''Cách nhớ của slide: **số học → bit → so sánh → logic**. Nhờ vậy `x + 1 > 5 and y > 0` được hiểu là `((x + 1) > 5) and (y > 0)`; đặt so sánh trước bit là sai.'''),
        dict(id="d01-t6-06", topic="expr", type="concept", level=2,
             q="Python hiểu biểu thức `x > 0 and x % 2 == 0` theo cách đặt ngoặc nào?",
             options=["`(x > 0) and ((x % 2) == 0)`",
                      "`x > (0 and x) % 2 == 0`",
                      "`((x > 0) and x) % 2 == 0`",
                      "`x > (0 and (x % 2 == 0))`"],
             answer=0,
             explain=r'''`%` (số học) tính trước, rồi đến các phép so sánh `>` và `==`, cuối cùng mới tới `and`. Các cách đặt ngoặc khác đều cho `and` chạy trước so sánh, trái với thứ tự ưu tiên.'''),
    ]),
]
