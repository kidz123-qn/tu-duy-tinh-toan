SECTIONS = [
    dict(h="input() luôn trả về chuỗi", gen=[], ask=[
        dict(id="d02-t1-01", topic="io", type="output", level=1,
             q="Người dùng nhập `3`. Đoạn code sau in ra gì?",
             code=r'''
a = input()
b = a + a
print(b, int(b) + 1)
''',
             stdin="3\n",
             options=["33 34", "6 7", "33 331", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''`a` là chuỗi `"3"` nên `a + a` là nối chuỗi: `"33"`. Ép `"33"` sang `int` rồi cộng 1 được 34. Chọn `6 7` là quên rằng `input()` trả về chuỗi.'''),
        dict(id="d02-t1-02", topic="io", type="output", level=2,
             q="Người dùng nhập `2.5`. Đoạn code sau in ra gì?",
             code=r'''
x = float(input())
print(x * 2, int(x * 2))
''',
             stdin="2.5\n",
             options=["5.0 5", "5 5", "2.52.5 5", "Lỗi ValueError"], answer=0, verify="stdout",
             explain=r'''`float(input())` cho số thực 2.5, nhân 2 được `5.0` (vẫn là `float`); `int(5.0)` là 5. Không có `ValueError` vì `float` đọc được chuỗi `"2.5"`.'''),
        dict(id="d02-t1-03", topic="io", type="concept", level=1,
             q="Người dùng sẽ gõ chiều cao, có thể có phần thập phân (ví dụ `1.72`). Cách đọc nào đúng để tính toán được?",
             options=["`h = float(input())`", "`h = int(input())`", "`h = input()`", "`h = str(input())`"], answer=0,
             explain=r'''`int("1.72")` gây `ValueError` vì chuỗi không phải số nguyên. `input()` và `str(input())` đều chỉ cho chuỗi, chưa tính toán được.'''),
        dict(id="d02-t1-04", topic="io", type="concept", level=2,
             q="Trong bài chấm tự động, vì sao nên viết `input()` thay cho `input(\"Nhập n: \")`?",
             options=["Lời nhắc `Nhập n: ` bị in ra màn hình và tính là output thừa, làm kết quả lệch so với đáp án",
                      "Vì `input` có đối số thì luôn trả về số nguyên",
                      "Vì `input(\"...\")` gây lỗi `TypeError`",
                      "Vì có lời nhắc thì `input()` đọc thiếu ký tự đầu tiên"],
             answer=0,
             explain=r'''Lời nhắc chạy được và vẫn trả về chuỗi người dùng gõ, nhưng nó được **in ra** như một phần output. Máy chấm so output từng ký tự nên dòng nhắc thừa làm bài bị chấm sai.'''),
        dict(id="d02-t1-05", topic="io", type="output", level=2,
             q="Người dùng nhập `12`. Đoạn code sau in ra gì?",
             code=r'''
n = input("n = ")
print(int(n) // 5)
''',
             stdin="12\n",
             options=["n = 2", "2", "n = \n2", "2.4"], answer=0, verify="stdout",
             explain=r'''Lời nhắc `n = ` được in ra mà không xuống dòng, sau đó `print` in tiếp `12 // 5 = 2` trên cùng dòng. Chọn `2` là quên rằng lời nhắc cũng là output.'''),
        dict(id="d02-t1-06", topic="io", type="bug", level=2,
             q="Người dùng nhập `7`. Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
tuoi = int(input())
print("Năm sau bạn " + tuoi + 1 + " tuổi")
''',
             stdin="7\n",
             options=["Lỗi TypeError", "In ra: Năm sau bạn 8 tuổi", "In ra: Năm sau bạn 71 tuổi", "Lỗi ValueError"],
             answer=0, verify="error:TypeError",
             explain=r'''Ép kiểu ở dòng 1 là đúng, nhưng `"Năm sau bạn " + tuoi` lại nối chuỗi với số nên gây `TypeError`. Sửa: `print("Năm sau bạn", tuoi + 1, "tuổi")`.'''),
    ]),
    dict(h="Đọc nhiều giá trị trên một dòng", gen=["io.gen_nhap_ep_kieu"], ask=[
        dict(id="d02-t2-01", topic="io", type="output", level=1,
             q="Người dùng nhập `8 2`. Đoạn code sau in ra gì?",
             code=r'''
x, y = input().split()
print(int(x) // int(y), x + y)
''',
             stdin="8 2\n",
             options=["4 82", "4 10", "4.0 82", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''`split()` cho hai **chuỗi** `"8"`, `"2"`. Ép sang `int` rồi chia nguyên được 4; còn `x + y` vẫn là nối chuỗi `"82"`.'''),
        dict(id="d02-t2-02", topic="io", type="bug", level=2,
             q="Người dùng nhập `Lan 19`. Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
ten, tuoi = input().split()
print(ten, "sang năm", tuoi + 1, "tuổi")
''',
             stdin="Lan 19\n",
             options=["Lỗi TypeError", "In ra: Lan sang năm 20 tuổi", "In ra: Lan sang năm 191 tuổi", "Lỗi ValueError"],
             answer=0, verify="error:TypeError",
             explain=r'''Mọi phần tách ra từ `split()` đều là chuỗi, nên `tuoi` là `"19"` và `"19" + 1` gây `TypeError`. Phải viết `int(tuoi) + 1`.'''),
        dict(id="d02-t2-03", topic="io", type="output", level=2,
             q="Người dùng nhập `  12   7 ` (có nhiều dấu cách thừa). Đoạn code sau in ra gì?",
             code=r'''
a, b = input().split()
print(int(a) - int(b))
''',
             stdin="  12   7 \n",
             options=["5", "Lỗi ValueError", "-5", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''`split()` không đối số tách theo **mọi** khoảng trắng và bỏ khoảng trắng thừa, nên vẫn được đúng hai phần `"12"`, `"7"`. Chọn `ValueError` là tưởng các dấu cách thừa tạo thêm phần tử rỗng.'''),
        dict(id="d02-t2-04", topic="io", type="output", level=2,
             q="Người dùng nhập `10:45`. Đoạn code sau in ra gì?",
             code=r'''
gio, phut = input().split(":")
print(int(gio) * 60 + int(phut))
''',
             stdin="10:45\n",
             options=["645", "1045", "Lỗi ValueError", "55"], answer=0, verify="stdout",
             explain=r'''`split(":")` tách theo dấu hai chấm thành `"10"` và `"45"`; đổi ra phút: `10 * 60 + 45 = 645`. Nếu dùng `split()` không đối số thì chỉ có một phần và gặp `ValueError`.'''),
        dict(id="d02-t2-05", topic="io", type="concept", level=1,
             q="Người dùng gõ `3 5` rồi nhấn Enter. `input().split()` trả về gì?",
             options=["`['3', '5']`", "`[3, 5]`", "`'35'`", "`8`"], answer=0,
             explain=r'''`split()` cắt chuỗi thành **list các chuỗi con**; nó không tự đổi sang số. Muốn có `[3, 5]` phải ép từng phần tử bằng `int`.'''),
        dict(id="d02-t2-06", topic="io", type="concept", level=1,
             q="Một dòng có nhiều số nguyên cách nhau bởi dấu cách, nhưng **không biết trước** có bao nhiêu số. Đọc thế nào để có ngay list số nguyên?",
             options=["`ds = [int(v) for v in input().split()]`",
                      "`a, b, c = input().split()`",
                      "`ds = int(input().split())`",
                      "`ds = int(input())`"],
             answer=0,
             explain=r'''Mẹo của slide ép **từng** phần tử sau khi tách. `int()` không nhận cả một list (`TypeError`), còn `int("3 4 5")` gây `ValueError`; gán ba biến thì chỉ đúng khi có đúng ba số.'''),
    ]),
    dict(h="print(): nhiều đối số, sep và end", gen=["io.gen_print_sep_end"], ask=[
        dict(id="d02-t3-01", topic="io", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
print("Điểm:", 9, 8.5)
''',
             options=["Điểm: 9 8.5", "Điểm:98.5", "Điểm: 9, 8.5", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''`print` nhận nhiều đối số thuộc kiểu bất kỳ và tự chèn **một dấu cách** giữa chúng. Không có lỗi vì `print` tự đổi số thành chữ.'''),
        dict(id="d02-t3-02", topic="io", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(2026, 11, 20, sep="/")
''',
             options=["2026/11/20", "2026 11 20", "2026/11/20/", "/2026/11/20"], answer=0, verify="stdout",
             explain=r'''`sep` thay cho dấu cách **giữa** các đối số, không thêm vào đầu hay cuối. Ba đối số nên có đúng hai dấu `/`.'''),
        dict(id="d02-t3-03", topic="io", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
print("a", end="-")
print("b", end="-")
print("c")
''',
             options=["a-b-c", "a-\nb-\nc", "a b c", "a-b-c-"], answer=0, verify="stdout",
             explain=r'''`end="-"` in dấu gạch **thay cho** ký tự xuống dòng, nên `b` và `c` in tiếp trên cùng dòng. Lệnh cuối dùng `end` mặc định nên chỉ xuống dòng, không thêm dấu gạch.'''),
        dict(id="d02-t3-04", topic="io", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
print("X")
print()
print("Y", "Z", sep="")
''',
             options=["X\n\nYZ", "X\nYZ", "X\n\nY Z", "X\n()\nYZ"], answer=0, verify="stdout",
             explain=r'''`print()` không đối số in một dòng trống. `sep=""` bỏ dấu cách giữa `Y` và `Z`.'''),
        dict(id="d02-t3-05", topic="io", type="concept", level=2,
             q="Lệnh nào in ra đúng `1+2=3` (không có dấu cách)?",
             options=['`print(1, "+", 2, "=", 3, sep="")`',
                      '`print(1, "+", 2, "=", 3)`',
                      '`print("1" + 2 + "=" + 3)`',
                      '`print(1, 2, 3, sep="+=")`'],
             answer=0,
             explain=r'''Bỏ dấu cách mặc định bằng `sep=""`. Lệnh thứ hai in `1 + 2 = 3` (có dấu cách), lệnh thứ ba gây `TypeError` vì nối chuỗi với số, lệnh cuối in `1+=2+=3`.'''),
        dict(id="d02-t3-06", topic="io", type="concept", level=1,
             q="`print(\"Xin chào\", end=\"\")` khác `print(\"Xin chào\")` ở điểm nào?",
             options=["Không xuống dòng sau khi in, nên lệnh `print` tiếp theo in tiếp trên cùng dòng",
                      "Không in gì cả",
                      "In thêm một dòng trống",
                      "Bỏ dấu cách giữa `Xin` và `chào`"],
             answer=0,
             explain=r'''Mặc định `end` là ký tự xuống dòng; `end=""` thay nó bằng chuỗi rỗng. Dấu cách giữa `Xin` và `chào` nằm sẵn trong chuỗi nên không bị ảnh hưởng.'''),
    ]),
    dict(h="Định dạng với .format() và f-string", gen=["io.gen_dinh_dang"], ask=[
        dict(id="d02-t4-01", topic="io", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
gia = 12000
sl = 3
print(f"{sl} cái x {gia} = {sl * gia} đồng")
''',
             options=["3 cái x 12000 = 36000 đồng", "{sl} cái x {gia} = {sl * gia} đồng",
                      "3 cái x 12000 = 3 * 12000 đồng", "sl cái x gia = sl * gia đồng"],
             answer=0, verify="stdout",
             explain=r'''Trong f-string, mỗi cặp `{}` được **tính** rồi chèn vào, nên `{sl * gia}` thành 36000. Chuỗi chỉ được in nguyên văn khi thiếu tiền tố `f`.'''),
        dict(id="d02-t4-02", topic="io", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(f"{2.5:.2f}", f"{7:.1f}")
''',
             options=["2.50 7.0", "2.5 7", "2.50 7", "2.5 7.0"], answer=0, verify="stdout",
             explain=r'''`.2f` luôn in đúng 2 chữ số thập phân, kể cả số 0 ở cuối; `.1f` biến số nguyên 7 thành `7.0`. Chọn `2.5 7` là nghĩ định dạng bỏ các số 0 thừa.'''),
        dict(id="d02-t4-03", topic="io", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 1.996
print(f"{x:.2f}", round(x, 2))
''',
             options=["2.00 2.0", "1.99 1.99", "2.00 2.00", "2.0 2.0"], answer=0, verify="stdout",
             explain=r'''Cả hai đều **làm tròn** nên được 2. Nhưng `round` trả về số `2.0` và không giữ số 0 ở cuối, còn `:.2f` in đủ `2.00`. Chọn `1.99` là nhầm làm tròn với cắt bỏ.'''),
        dict(id="d02-t4-04", topic="io", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
ten, tb = "Mai", 7.26
print("{}: {}".format(ten, tb), f"{ten}: {tb:.1f}")
''',
             options=["Mai: 7.26 Mai: 7.3", "Mai: 7.26 Mai: 7.2", "{}: {} Mai: 7.3", "7.26: Mai Mai: 7.3"],
             answer=0, verify="stdout",
             explain=r'''`.format()` chèn `ten`, `tb` vào các dấu `{}` theo đúng thứ tự. `:.1f` làm tròn 7.26 thành `7.3`; chọn `7.2` là nhầm với cắt bỏ.'''),
        dict(id="d02-t4-05", topic="io", type="concept", level=1,
             q="Trong `f\"{n:3d}\"`, số `3` có nghĩa là gì?",
             options=["Ô in rộng 3 ký tự, số được căn phải", "In 3 chữ số thập phân",
                      "Nhân `n` với 3 trước khi in", "Chỉ in 3 chữ số đầu của `n`"],
             answer=0,
             explain=r'''Số đứng ngay sau `:` là **độ rộng** ô in; số nguyên mặc định căn phải nên `f"{7:3d}"` là `"  7"`. Số chữ số thập phân thì viết dạng `.2f`.'''),
        dict(id="d02-t4-06", topic="io", type="concept", level=1,
             q="Phát biểu nào **đúng** về `.format()` và f-string?",
             options=["Cả hai đều chèn giá trị vào chuỗi mẫu; f-string viết thẳng biến hay biểu thức trong `{}`",
                      "`.format()` chỉ nhận đối số là chuỗi, không nhận số",
                      "f-string không chứa được biểu thức như `{a * 2}`",
                      "`.format()` chèn các giá trị theo thứ tự ngược với các dấu `{}`"],
             answer=0,
             explain=r'''`.format()` nhận giá trị kiểu bất kỳ và chèn theo đúng thứ tự các dấu `{}`. f-string cho phép cả biểu thức trong `{}`, ví dụ `f"{diem * 2}"`.'''),
    ]),
    dict(h="Chuỗi: chỉ số, cắt lát, bất biến", gen=["io.gen_cat_lat"], ask=[
        dict(id="d02-t5-01", topic="io", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "Hanoi"
print(s[1], s[-2], len(s))
''',
             options=["a o 5", "H o 5", "a i 5", "a o 4"], answer=0, verify="stdout",
             explain=r'''Chỉ số bắt đầu từ 0 nên `s[1]` là ký tự thứ hai `a`. `s[-1]` là `i` nên `s[-2]` là `o`. Chọn `H` là đếm chỉ số từ 1.'''),
        dict(id="d02-t5-02", topic="io", type="concept", level=1,
             q="Cho `s = \"Vietnam\"`. Biểu thức nào cho ra `'nam'`?",
             options=["`s[4:7]`", "`s[4:6]`", "`s[5:7]`", "`s[3:6]`"], answer=0,
             explain=r'''`n` ở chỉ số 4, `m` ở chỉ số 6. Cắt lát lấy đến **trước** biên phải nên phải viết `s[4:7]`; `s[4:6]` chỉ được `'na'`.'''),
        dict(id="d02-t5-03", topic="io", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
s = "abc"
print(s[1:10])
print(s[10])
''',
             options=["In ra `bc` rồi gặp Lỗi IndexError",
                      "Lỗi IndexError ngay ở dòng 2, không in gì",
                      "In ra `bc` rồi in một dòng trống",
                      "In ra `bc` rồi in `c`"],
             answer=0, verify="error:IndexError",
             explain=r'''Cắt lát vượt biên không lỗi: `s[1:10]` lấy được tới đâu thì lấy, ra `bc`. Truy cập một chỉ số không tồn tại như `s[10]` thì gây `IndexError`.'''),
        dict(id="d02-t5-04", topic="io", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "computer"
print(s[-3:], s[::3])
''',
             options=["ter cpe", "uter cpe", "ter our", "ret cpe"], answer=0, verify="stdout",
             explain=r'''`s[-3:]` lấy 3 ký tự cuối theo đúng thứ tự: `ter`. `s[::3]` lấy các chỉ số 0, 3, 6: `c`, `p`, `e`. Chọn `our` là bắt đầu đếm từ chỉ số 1.'''),
        dict(id="d02-t5-05", topic="io", type="concept", level=2,
             q="Muốn đổi `s = \"bat\"` thành `\"cat\"`, lệnh nào đúng?",
             options=['`s = "c" + s[1:]`', '`s[0] = "c"`', '`s = s[1:] + "c"`', '`s = "c" + s[0:]`'], answer=0,
             explain=r'''Chuỗi bất biến nên `s[0] = "c"` gây `TypeError`; phải tạo chuỗi mới rồi gán lại cho `s`. `s[1:] + "c"` cho `atc`, còn `s[0:]` là cả chuỗi nên ra `cbat`.'''),
        dict(id="d02-t5-06", topic="io", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "mango"
s = "t" + s[1:]
print(s, s[-1:])
''',
             options=["tango o", "tmango o", "tango tango", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''`s[1:]` là `ango`, ghép thêm `t` được chuỗi **mới** `tango` rồi gán lại cho `s`, nên không lỗi. `s[-1:]` là chuỗi gồm ký tự cuối `o`.'''),
    ]),
    dict(h="Phương thức chuỗi hay dùng", gen=["io.gen_phuong_thuc"], ask=[
        dict(id="d02-t6-01", topic="io", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
ten = "  an  "
ten.strip()
print("[" + ten + "]", len(ten.strip()))
''',
             options=["[  an  ] 2", "[an] 2", "[  an  ] 6", "[an] 6"], answer=0, verify="stdout",
             explain=r'''`strip()` trả về chuỗi **mới**; dòng 2 không gán lại nên `ten` vẫn còn dấu cách. Chỉ `ten.strip()` ở dòng 3 mới là chuỗi `"an"` dài 2.'''),
        dict(id="d02-t6-02", topic="io", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
print("/".join("2026 11 20".split()))
''',
             options=["2026/11/20", "2026 11 20", "/2026/11/20/", "2/0/2/6/ /1/1/ /2/0"], answer=0, verify="stdout",
             explain=r'''`split()` cho list `['2026', '11', '20']`, rồi `"/".join(...)` ghép lại và chèn `/` **giữa** các phần tử. Nếu quên `split()` thì `join` ghép từng ký tự của chuỗi.'''),
        dict(id="d02-t6-03", topic="io", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "mississippi"
print(s.find("ss"), s.count("ss"), s.find("z"))
''',
             options=["2 2 -1", "3 2 -1", "2 4 -1", "5 2 -1"], answer=0, verify="stdout",
             explain=r'''`"ss"` xuất hiện lần đầu ở chỉ số 2 (đếm từ 0) và có 2 lần. Không tìm thấy thì `find` trả về `-1`. Chọn `4` là đếm số chữ `s` thay vì chuỗi `"ss"`.'''),
        dict(id="d02-t6-04", topic="io", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "  Ha Noi \n"
print(len(s), len(s.strip()))
''',
             options=["10 6", "11 6", "10 10", "11 7"], answer=0, verify="stdout",
             explain=r'''`\n` chỉ là **một** ký tự: 2 dấu cách + `Ha Noi` (6) + 1 dấu cách + `\n` = 10. `strip()` bỏ cả dấu cách lẫn `\n` ở hai đầu, còn `Ha Noi` dài 6.'''),
        dict(id="d02-t6-05", topic="io", type="concept", level=1,
             q="Phát biểu nào đúng về `s.replace(\"a\", \"o\")`?",
             options=["Trả về chuỗi mới, thay **mọi** chữ `a` bằng `o`; `s` giữ nguyên",
                      "Sửa trực tiếp `s`, thay mọi chữ `a` bằng `o`",
                      "Trả về chuỗi mới nhưng chỉ thay chữ `a` đầu tiên",
                      "Gây lỗi vì chuỗi là bất biến"],
             answer=0,
             explain=r'''Các phương thức chuỗi trả về giá trị mới và không sửa chuỗi gốc, vì chuỗi bất biến; muốn giữ kết quả phải gán `s = s.replace(...)`. `replace` thay tất cả các chỗ xuất hiện.'''),
        dict(id="d02-t6-06", topic="io", type="concept", level=2,
             q="Biểu thức nào có giá trị `True`?",
             options=['`"2026".isdigit()`', '`"20.5".isdigit()`', '`"-7".isdigit()`', '`"ab1".isalpha()`'], answer=0,
             explain=r'''`isdigit()` chỉ đúng khi **mọi** ký tự là chữ số, nên dấu `.` và dấu `-` làm kết quả thành `False`. Tương tự `"ab1"` có chữ số nên `isalpha()` là `False`.'''),
    ]),
]
