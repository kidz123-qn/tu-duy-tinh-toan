SECTIONS = [
    dict(h="Vì sao cần tệp, và đường dẫn tới tệp", gen=[], ask=[
        dict(id="d25-t1-01", topic="file", type="concept", level=1,
             q="Chương trình cho người dùng nhập tên rồi lưu vào list `ds`, **không ghi ra tệp**. Tắt chương trình rồi chạy lại, `ds` thế nào?",
             options=["Các tên đã nhập mất hết; `ds` được tạo lại từ đầu",
                      "Vẫn còn đủ các tên đã nhập ở lần chạy trước",
                      "Python tự lưu `ds` vào một tệp tạm rồi nạp lại",
                      "Chỉ còn tên được nhập cuối cùng"],
             answer=0,
             explain=r'''Dữ liệu trong biến chỉ tồn tại khi chương trình đang chạy. Muốn giữ lại cho lần chạy sau phải ghi ra tệp, vì tệp là nơi lưu trữ bền vững, không phụ thuộc chương trình còn chạy hay đã dừng.'''),
        dict(id="d25-t1-02", topic="file", type="concept", level=1,
             q="Đường dẫn nào dưới đây là đường dẫn **tương đối**?",
             options=["`data/names.txt`", "`D:/code/data/names.txt`", "`C:/Users/An/names.txt`", "`E:/names.txt`"],
             answer=0,
             explain=r'''Đường dẫn tuyệt đối bắt đầu từ thư mục gốc (ổ `C:`, `D:`...). `data/names.txt` không có phần gốc nên được tính từ thư mục làm việc hiện tại.'''),
        dict(id="d25-t1-03", topic="file", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
p = "C:\new\table.txt"
q = r"C:\new\table.txt"
print(len(p), len(q))
''',
             options=["14 16", "16 16", "14 14", "16 14"], answer=0, verify="stdout",
             explain=r'''Trong chuỗi thường, `\n` và `\t` là ký tự đặc biệt (xuống dòng, tab), mỗi cái chỉ tính **một** ký tự, nên `p` ngắn hơn 2. Raw string coi `\` là ký tự bình thường; vì vậy đường dẫn Windows nên viết bằng raw string hoặc dùng `/`.'''),
        dict(id="d25-t1-04", topic="file", type="concept", level=2,
             q="Thư mục làm việc hiện tại của chương trình là `D:/bai_tap`. Đường dẫn tương đối `data/diem.txt` trỏ tới tệp nào?",
             options=["`D:/bai_tap/data/diem.txt`", "`D:/data/diem.txt`", "`D:/bai_tap/diem.txt`", "`C:/data/diem.txt`"],
             answer=0,
             explain=r'''Đường dẫn tương đối được tính tiếp từ thư mục làm việc hiện tại: `D:/bai_tap` rồi `data/diem.txt`. Nó không bắt đầu từ gốc ổ đĩa, và phần `data/` cũng không bị bỏ đi.'''),
        dict(id="d25-t1-05", topic="file", type="concept", level=1,
             q="Ngoài việc lưu dữ liệu bền vững, slide nêu File I/O còn dùng cho việc nào?",
             options=["Xử lý tệp lớn mà không cần nạp hết vào bộ nhớ, đọc cấu hình, ghi log",
                      "Làm cho các phép tính trong chương trình chạy nhanh hơn",
                      "Thay thế hoàn toàn cho biến trong chương trình",
                      "Tự động phát hiện bug trong code"],
             answer=0,
             explain=r'''Slide liệt kê: xử lý tệp lớn theo từng phần, đọc cấu hình, ghi log, xuất kết quả. Tệp không thay cho biến: chương trình vẫn đọc dữ liệu từ tệp vào biến để xử lý.'''),
        dict(id="d25-t1-06", topic="file", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
duong_dan = "D:\new_data"
print(duong_dan)
''',
             options=["D:\new_data", "D:\\new_data", "D:\nnew_data", "Lỗi SyntaxError"], answer=0, verify="stdout",
             explain=r'''Trong chuỗi thường, `\n` là ký tự xuống dòng, nên chữ `n` của `new_data` bị "ăn" mất: in `D:` rồi xuống dòng in `ew_data`. Muốn giữ nguyên dấu `\` thì viết `r"D:\new_data"` hoặc `"D:/new_data"`.'''),
    ]),
    dict(h="open, mode và close", gen=[], ask=[
        dict(id="d25-t2-01", topic="file", type="concept", level=1,
             q="Gọi `open(\"bao_cao.txt\")` mà **không ghi mode** thì tệp được mở ở mode nào?",
             options=["`r` (đọc)", "`w` (ghi)", "`a` (ghi thêm)", "Không mở được, Python báo lỗi vì thiếu mode"],
             answer=0,
             explain=r'''Mode mặc định là `r`. Vì vậy nếu `bao_cao.txt` chưa tồn tại thì lệnh này ném `FileNotFoundError` chứ không tạo tệp mới.'''),
        dict(id="d25-t2-02", topic="file", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
f = open("ds.txt", "w")
f.write("An\nBinh\n")
f.close()
f = open("ds.txt", "w")
f.close()
f = open("ds.txt")
print(repr(f.read()))
f.close()
''',
             options=["''", "'An\\nBinh\\n'", "'Binh\\n'", "Lỗi FileNotFoundError"], answer=0, verify="stdout",
             explain=r'''Chỉ cần **mở** bằng mode `w` là nội dung cũ bị xoá ngay, dù sau đó không ghi gì. Vì vậy lần đọc cuối nhận chuỗi rỗng `''`. Chọn `'An\nBinh\n'` là nghĩ `w` chỉ xoá khi có lệnh `write`.'''),
        dict(id="d25-t2-03", topic="file", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
f = open("so.txt", "a")
print(f.name, f.mode, f.closed)
f.close()
print(f.closed)
''',
             options=["so.txt a False\nTrue", "so.txt a True\nFalse", "so.txt w False\nTrue", "so.txt a False\nFalse"],
             answer=0, verify="stdout",
             explain=r'''`f.name` là tên tệp, `f.mode` là mode đã mở (`a`). Đang mở thì `f.closed` là `False`; sau `f.close()` thì thành `True`.'''),
        dict(id="d25-t2-04", topic="file", type="concept", level=2,
             q="Phát biểu nào **sai** về các mode mở tệp?",
             options=["Mode `a` ném `FileNotFoundError` nếu tệp chưa tồn tại",
                      "Mode `w` tạo tệp mới nếu tệp chưa có",
                      "Mode `w` xoá nội dung cũ nếu tệp đã tồn tại",
                      "Mode `r` ném `FileNotFoundError` nếu sai đường dẫn"],
             answer=0,
             explain=r'''Cả `w` lẫn `a` đều tự tạo tệp mới khi tệp chưa có; chỉ `r` mới đòi tệp phải tồn tại. `w` và `a` chỉ khác nhau khi tệp **đã có**: `w` xoá sạch, `a` ghi thêm vào cuối.'''),
        dict(id="d25-t2-05", topic="file", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
f = open("nhap.txt", "w")
f.write("xin chao")
g = open("nhap.txt")
print(repr(g.read()))
g.close()
f.close()
''',
             options=["''", "'xin chao'", "Lỗi FileNotFoundError", "Lỗi PermissionError"], answer=0, verify="stdout",
             explain=r'''Lúc đọc, `f` chưa được đóng nên dữ liệu vừa ghi vẫn nằm trong buffer, chưa ra đĩa; tệp trên đĩa còn rỗng. Đây chính là một lý do slide nêu: phải đóng tệp thì dữ liệu ghi mới chắc chắn được lưu.'''),
        dict(id="d25-t2-06", topic="file", type="concept", level=1,
             q="Mỗi lần chạy, chương trình ghi kết quả vào `ket_qua.txt` và cần **bỏ hết** kết quả của lần chạy trước. Nên mở tệp bằng mode nào?",
             options=["`w`", "`a`", "`r`", "Mode nào cũng được, nhưng phải xoá tệp bằng tay trước"],
             answer=0,
             explain=r'''Mode `w` tạo tệp nếu chưa có và xoá nội dung cũ nếu đã có, đúng yêu cầu. Mode `a` sẽ giữ kết quả cũ và nối thêm vào cuối; mode `r` chỉ để đọc.'''),
    ]),
    dict(h="Ghi và đọc nội dung", gen=[], ask=[
        dict(id="d25-t3-01", topic="file", type="concept", level=1,
             q="Phát biểu nào đúng về `f.write(s)`?",
             options=["Chỉ nhận chuỗi, và không tự thêm ký tự xuống dòng sau `s`",
                      "Tự thêm ký tự xuống dòng sau mỗi lần ghi, giống `print`",
                      "Nhận được cả số nguyên và tự đổi sang chuỗi",
                      "Ghi `s` vào đầu tệp, đẩy nội dung cũ xuống dưới"],
             answer=0,
             explain=r'''Muốn mỗi lần ghi là một dòng thì phải tự thêm `"\n"`; muốn ghi số thì phải đổi bằng `str()` trước, nếu không sẽ gặp `TypeError`. Chỉ `print` mới tự xuống dòng.'''),
        dict(id="d25-t3-02", topic="file", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
f = open("a.txt", "w")
f.write("xin\nchao\n")
f.close()
f = open("a.txt")
dong = f.readline()
f.close()
print(dong == "xin", len(dong))
''',
             options=["False 4", "True 3", "True 4", "False 3"], answer=0, verify="stdout",
             explain=r'''`readline()` trả về dòng đầu **còn nguyên** `\n` ở cuối: `"xin\n"` dài 4 ký tự và khác `"xin"`. Muốn so sánh đúng phải viết `dong.rstrip() == "xin"`.'''),
        dict(id="d25-t3-03", topic="file", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
f = open("b.txt", "w")
f.write("abc")
f.close()
f = open("b.txt")
x = f.read()
y = f.read()
f.close()
print(len(x), len(y))
''',
             options=["3 0", "3 3", "0 3", "Lỗi EOFError"], answer=0, verify="stdout",
             explain=r'''Con trỏ đọc chỉ tiến về phía trước: `read()` thứ nhất lấy hết 3 ký tự và đưa con trỏ tới cuối tệp, nên `read()` thứ hai nhận chuỗi rỗng. Đọc khi đã ở cuối tệp không gây lỗi.'''),
        dict(id="d25-t3-04", topic="file", type="concept", level=1,
             q="Lệnh `f.readlines()` trả về gì?",
             options=["Một list, mỗi phần tử là một dòng còn lại của tệp (vẫn có `\\n` ở cuối)",
                      "Một chuỗi chứa toàn bộ tệp",
                      "Một list các dòng đã được bỏ `\\n`",
                      "Số dòng của tệp"],
             answer=0,
             explain=r'''`readlines()` cho **list các chuỗi**, mỗi chuỗi giữ nguyên `\n`. Một chuỗi chứa cả tệp là kết quả của `read()`; muốn đếm số dòng thì lấy `len` của list đó.'''),
        dict(id="d25-t3-05", topic="file", type="bug", level=2,
             q="Đoạn code muốn kiểm tra tên `Binh` có trong tệp hay không. Nó in ra gì?",
             code=r'''
f = open("ds.txt", "w")
f.write("An\nBinh\n")
f.close()
f = open("ds.txt")
co = "Binh" in f.readlines()
f.close()
print(co)
''',
             options=["False", "True", "Lỗi TypeError", "['An\\n', 'Binh\\n']"], answer=0, verify="stdout",
             explain=r'''List đọc được là `['An\n', 'Binh\n']`; phần tử là `'Binh\n'` chứ không phải `'Binh'`, nên `in` cho `False`. Sửa: bỏ `\n` của từng dòng bằng `rstrip()` rồi mới so sánh.'''),
        dict(id="d25-t3-06", topic="file", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
f = open("so.txt", "w")
for i in range(3):
    f.write(str(i * 5))
f.close()
f = open("so.txt")
print(f.read())
f.close()
''',
             options=["0510", "0\n5\n10", "0 5 10", "10"], answer=0, verify="stdout",
             explain=r'''`write` không tự xuống dòng hay thêm dấu cách, nên ba chuỗi `0`, `5`, `10` nối liền thành `0510`. Chọn `10` là nghĩ mỗi lần `write` ghi đè lần trước; trong cùng một lần mở, các lần ghi nối tiếp nhau.'''),
    ]),
    dict(h="with: tự động đóng tệp", gen=["file.gen_mode_w_a", "file.gen_read_k"], ask=[
        dict(id="d25-t4-01", topic="file", type="concept", level=1,
             q="Trong `with open(\"a.txt\") as f:`, biến `f` là gì?",
             options=["File object mà `open` trả về", "Tên tệp, tức chuỗi `\"a.txt\"`",
                      "Toàn bộ nội dung của tệp, dạng chuỗi", "Mode đã dùng để mở tệp"],
             answer=0,
             explain=r'''Biến đứng sau `as` chính là file object, giống như `f = open("a.txt")`. Muốn lấy nội dung thì vẫn phải gọi `f.read()`, `f.readline()`... hoặc duyệt `for line in f`.'''),
        dict(id="d25-t4-02", topic="file", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
with open("a.txt", "w") as f:
    f.write("xin chao")
f.write("!")
''',
             options=["Lỗi ValueError", "Tệp chứa `xin chao!`", "Tệp chỉ chứa `!`", "Lỗi FileNotFoundError"],
             answer=0, verify="error:ValueError",
             explain=r'''Ra khỏi khối `with` là tệp đã đóng. Lệnh `f.write("!")` ở ngoài khối thao tác trên tệp đã đóng nên Python ném `ValueError` (I/O operation on closed file). Muốn ghi thêm thì đặt lệnh đó **trong** khối `with`.'''),
        dict(id="d25-t4-03", topic="file", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
try:
    with open("b.txt", "w") as f:
        f.write("A")
        x = 1 / 0
except ZeroDivisionError:
    print("lỗi", f.closed)
with open("b.txt") as g:
    print(g.read())
''',
             options=["lỗi True\nA", "lỗi False\nA", "lỗi True", "lỗi False"], answer=0, verify="stdout",
             explain=r'''Lỗi chia cho 0 xảy ra giữa khối `with`, nhưng `with` vẫn đóng tệp trước khi lỗi lan ra `except`, nên `f.closed` là `True`. Đóng tệp cũng đẩy dữ liệu trong buffer ra đĩa, nên chữ `A` đã ghi vẫn còn.'''),
        dict(id="d25-t4-04", topic="file", type="concept", level=1,
             q="Phát biểu nào **sai** về `with open(...) as f:`?",
             options=["Phải gọi `f.close()` ở cuối khối `with` thì tệp mới được đóng",
                      "Tệp tự đóng khi ra khỏi khối, kể cả khi có lỗi giữa chừng",
                      "`with` ở đây đóng vai trò context manager",
                      "Đây là cách viết được khuyến nghị khi làm việc với tệp"],
             answer=0,
             explain=r'''Ra khỏi khối `with` là tệp tự đóng, không cần gọi `close()`. Đó là lý do `with` an toàn hơn cặp `open`/`close`, nhất là khi có lỗi xảy ra giữa chừng làm lệnh `close()` bị bỏ qua.'''),
        dict(id="d25-t4-05", topic="file", type="output", level=2,
             q="Đoạn code sau in ra gì? (Chú ý các dòng trống.)",
             code=r'''
with open("nk.txt", "w") as f:
    f.write("T2\nT3\n")
with open("nk.txt") as f:
    for line in f:
        print(line)
''',
             options=["T2\n\nT3", "T2\nT3", "T2 T3", "T2T3"], answer=0, verify="stdout",
             explain=r'''Mỗi `line` còn `\n` ở cuối, và `print` lại thêm một `\n` nữa, nên sau mỗi dòng có một dòng trống. Muốn in liền `T2`, `T3` thì viết `print(line.rstrip())`.'''),
        dict(id="d25-t4-06", topic="file", type="concept", level=1,
             q="Đoạn code nào dưới đây làm **cùng việc** với đoạn sau, kể cả việc đóng tệp?",
             code=r'''
with open("a.txt", "w") as f:
    f.write("hi")
''',
             options=['`f = open("a.txt", "w")`, `f.write("hi")`, `f.close()`',
                      '`f = open("a.txt", "w")`, `f.write("hi")` (không cần `close`)',
                      '`f = open("a.txt")`, `f.write("hi")`, `f.close()`',
                      '`f = open("a.txt", "a")`, `f.write("hi")`, `f.close()`'],
             answer=0,
             explain=r'''`with` = mở + dùng + tự `close()` khi ra khỏi khối. Bỏ `close()` là mất phần đóng tệp; bỏ mode thì mặc định là `r`, không ghi được; mode `a` lại giữ nội dung cũ thay vì xoá như `w`.'''),
    ]),
    dict(h="Mô-đun os và os.path", gen=[], ask=[
        dict(id="d25-t5-01", topic="file", type="concept", level=1,
             q="Muốn đổi tên tệp `bao_cao.txt` thành `bao_cao_cu.txt`, dùng lệnh nào?",
             options=['`os.rename("bao_cao.txt", "bao_cao_cu.txt")`', '`os.remove("bao_cao.txt")`',
                      '`os.mkdir("bao_cao_cu.txt")`', '`os.chdir("bao_cao_cu.txt")`'],
             answer=0,
             explain=r'''`os.rename(cũ, mới)` đổi tên tệp. `os.remove` xoá tệp, `os.mkdir` tạo thư mục mới, còn `os.chdir` đổi thư mục làm việc.'''),
        dict(id="d25-t5-02", topic="file", type="output", level=2,
             q="Đoạn code sau in ra gì? (Thư mục làm việc ban đầu rỗng.)",
             code=r'''
import os
os.mkdir("data")
with open(os.path.join("data", "a.txt"), "w") as f:
    f.write("1")
print(os.listdir("data"), os.path.exists("a.txt"))
''',
             options=["['a.txt'] False", "['a.txt'] True", "['data', 'a.txt'] False", "[] True"],
             answer=0, verify="stdout",
             explain=r'''`os.path.join("data", "a.txt")` là đường dẫn tới tệp **bên trong** thư mục `data`, nên `os.listdir("data")` thấy `a.txt`. Còn `os.path.exists("a.txt")` tìm ở thư mục làm việc hiện tại, nơi không có tệp đó.'''),
        dict(id="d25-t5-03", topic="file", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
import os
with open("tam.txt", "w") as f:
    f.write("x")
os.remove("tam.txt")
print(os.path.exists("tam.txt"))
''',
             options=["False", "True", "Lỗi FileNotFoundError", "x"], answer=0, verify="stdout",
             explain=r'''Mode `w` tạo tệp `tam.txt`, rồi `os.remove` xoá nó, nên `os.path.exists` trả về `False`. `exists` chỉ trả về `True`/`False`, không ném lỗi khi đường dẫn không tồn tại.'''),
        dict(id="d25-t5-04", topic="file", type="bug", level=2,
             q="Thư mục làm việc **không có** tệp `cu.txt`. Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
import os
if os.path.exists("cu.txt"):
    print("có tệp")
os.remove("cu.txt")
print("đã xoá")
''',
             options=["Lỗi FileNotFoundError", "In ra đã xoá", "In ra có tệp rồi đã xoá",
                      "Không có gì xảy ra vì tệp không tồn tại"],
             answer=0, verify="error:FileNotFoundError",
             explain=r'''`os.path.exists` trả về `False` nên `có tệp` không được in, nhưng `os.remove` nằm **ngoài** khối `if` nên vẫn chạy và ném `FileNotFoundError`. Muốn an toàn phải thụt `os.remove` vào trong khối `if`.'''),
        dict(id="d25-t5-05", topic="file", type="concept", level=2,
             q="Vì sao slide dặn cẩn thận khi dùng `os.chdir` trong chương trình đang dùng đường dẫn **tương đối**?",
             options=["Sau khi đổi thư mục làm việc, mọi đường dẫn tương đối được tính từ thư mục mới",
                      "`os.chdir` xoá thư mục làm việc cũ",
                      "`os.chdir` làm mọi đường dẫn tuyệt đối không dùng được nữa",
                      "`os.chdir` tự đóng mọi tệp đang mở"],
             answer=0,
             explain=r'''Đường dẫn tương đối luôn được tính từ thư mục làm việc hiện tại. Đổi thư mục bằng `os.chdir` thì cùng chuỗi `data/a.txt` sẽ trỏ tới chỗ khác; đường dẫn tuyệt đối thì không bị ảnh hưởng.'''),
        dict(id="d25-t5-06", topic="file", type="concept", level=2,
             q="Phát biểu nào **sai** về mô-đun `os`?",
             options=["`os.rmdir` xoá được cả thư mục đang còn tệp bên trong",
                      "`os.mkdir(tên)` tạo một thư mục mới",
                      "`os.listdir(path)` trả về list tên các mục trong thư mục",
                      "`os.getcwd()` cho biết thư mục làm việc hiện tại"],
             answer=0,
             explain=r'''`os.rmdir` chỉ xoá được thư mục rỗng: phải xoá hết nội dung bên trong trước, nếu không Python báo lỗi. Ba phát biểu còn lại đúng theo bảng các hàm của `os`.'''),
    ]),
    dict(h="CSV, JSON và tệp nhị phân", gen=["file.gen_csv_cot"], ask=[
        dict(id="d25-t6-01", topic="file", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
line = "Chi,CNTT\n"
row = line.split(",")
print(row)
''',
             options=["['Chi', 'CNTT\\n']", "['Chi', 'CNTT']", "['Chi,CNTT\\n']", "['Chi', ',', 'CNTT\\n']"],
             answer=0, verify="stdout",
             explain=r'''`split(",")` chỉ tách theo dấu phẩy, không bỏ `\n` ở cuối, nên cột cuối là `'CNTT\n'`. Vì thế slide viết `line.rstrip().split(",")`: bỏ `\n` trước rồi mới tách.'''),
        dict(id="d25-t6-02", topic="file", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
import json
with open("d.json", "w") as f:
    json.dump({"diem": (8, 9)}, f)
with open("d.json") as f:
    d = json.load(f)
print(d["diem"])
''',
             options=["[8, 9]", "(8, 9)", "'(8, 9)'", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''JSON không có kiểu tuple, chỉ có mảng, nên `json.dump` ghi `(8, 9)` thành `[8, 9]` và `json.load` đọc lại thành **list**. Dữ liệu đi qua JSON không phải lúc nào cũng giữ nguyên kiểu Python.'''),
        dict(id="d25-t6-03", topic="file", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
import json
user = {"ten": "An", "tuoi": 19}
s = json.dumps(user)
print(type(s).__name__, s)
''',
             options=['str {"ten": "An", "tuoi": 19}', "dict {'ten': 'An', 'tuoi': 19}",
                      'dict {"ten": "An", "tuoi": 19}', "str {'ten': 'An', 'tuoi': 19}"],
             answer=0, verify="stdout",
             explain=r'''`json.dumps` biến đối tượng Python thành **chuỗi** JSON, trong đó tên và chuỗi nằm trong dấu nháy kép. Dạng `{'ten': 'An', ...}` với nháy đơn là cách Python in một dict, không phải JSON.'''),
        dict(id="d25-t6-04", topic="file", type="concept", level=1,
             q="Trong khối `with open(\"d.json\", \"w\") as f:`, lệnh nào **ghi** dict `d` ra tệp JSON?",
             options=["`json.dump(d, f)`", "`json.load(f)`", "`json.dumps(d)`", "`f.write(d)`"],
             answer=0,
             explain=r'''`dump` đi theo chiều Python → JSON và ghi vào file object `f`. `json.dumps(d)` chỉ trả về chuỗi, không ghi gì vào tệp; `json.load` là chiều ngược lại; `f.write(d)` gây `TypeError` vì `write` chỉ nhận chuỗi.'''),
        dict(id="d25-t6-05", topic="file", type="concept", level=1,
             q="Theo slide, ảnh (một loại tệp nhị phân) được mở và hiển thị bằng cách nào?",
             options=["Dùng thư viện PIL: `Image.open(path)` để mở, `im.show()` để hiển thị",
                      "Dùng `open(path).read()` rồi `print` nội dung",
                      "Dùng `json.load` để đọc ảnh thành dict",
                      "Dùng `os.listdir(path)` để hiện ảnh"],
             answer=0,
             explain=r'''Ảnh không phải văn bản nên không đọc rồi in như tệp `.txt`. Slide dùng thư viện PIL: `Image.open(path)` trả về đối tượng ảnh, `im.show()` hiển thị nó.'''),
        dict(id="d25-t6-06", topic="file", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
with open("diem.csv", "w") as f:
    f.write("An,7\nBinh,10\nChi,9\n")
with open("diem.csv") as f:
    ds = [line.rstrip().split(",") for line in f]
print(max(ds[0][1], ds[1][1], ds[2][1]))
''',
             options=["9", "10", "7", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''Mọi cột đọc từ CSV đều là **chuỗi**, nên `max` so sánh theo thứ tự ký tự: `"9"` lớn hơn `"10"` vì ký tự `9` đứng sau `1`. Muốn so sánh như số phải đổi bằng `int(...)` trước.'''),
    ]),
]
