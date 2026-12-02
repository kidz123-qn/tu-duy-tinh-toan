SECTIONS = [
    dict(h="Assertion: bắt lỗi của lập trình viên càng sớm càng tốt", gen=[], ask=[
        dict(id="d24-t1-01", topic="exc", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
diem = 7
assert 0 <= diem <= 10, "điểm ngoài khoảng"
print("hợp lệ:", diem)
''',
             options=["hợp lệ: 7", "điểm ngoài khoảng\nhợp lệ: 7", "Lỗi AssertionError", "(không in gì)"],
             answer=0, verify="stdout",
             explain=r'''`7` nằm trong đoạn 0..10 nên điều kiện đúng, `assert` không làm gì và chương trình chạy tiếp. Thông báo sau dấu phẩy chỉ xuất hiện khi điều kiện **sai**, không bao giờ được in ra khi kiểm tra qua.'''),
        dict(id="d24-t1-02", topic="exc", type="output", level=1,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
def chia(a, b):
    assert b != 0, "b phải khác 0"
    return a / b

kq = chia(6, 0)
print(kq)
''',
             options=["Lỗi AssertionError: b phải khác 0", "Lỗi ZeroDivisionError", "In ra b phải khác 0", "In ra None"],
             answer=0, verify="error:AssertionError",
             explain=r'''`assert` kiểm tra `b != 0` ngay đầu hàm; điều kiện sai nên `AssertionError` được ném **trước khi** tới phép chia, vì vậy không có `ZeroDivisionError`. Lỗi không được bắt nên chương trình dừng, lệnh `print` không chạy.'''),
        dict(id="d24-t1-03", topic="exc", type="concept", level=1,
             q="**Tiền điều kiện** (precondition) của một hàm là gì?",
             options=["Điều kiện mà đối số phải thoả khi gọi hàm thì hàm mới chạy đúng",
                      "Giá trị mà hàm trả về sau khi chạy xong",
                      "Lệnh `import` phải có trước khi định nghĩa hàm",
                      "Điều kiện để vòng lặp trong hàm dừng lại"],
             answer=0,
             explain=r'''Ví dụ hàm `greet(name)` có tiền điều kiện `name` phải là chuỗi. Gọi hàm vi phạm tiền điều kiện là lỗi của người gọi, và một `assert` ở đầu hàm giúp phát hiện lỗi đó ngay lập tức.'''),
        dict(id="d24-t1-04", topic="exc", type="concept", level=1,
             q="Trong lệnh `assert isinstance(ten, str), \"ten phải là chuỗi\"`, chuỗi đứng sau dấu phẩy được dùng khi nào?",
             options=["Chỉ khi điều kiện sai: nó thành thông báo đi kèm `AssertionError`",
                      "Luôn được in ra trước khi kiểm tra điều kiện",
                      "Khi điều kiện đúng, để báo rằng kiểm tra đã qua",
                      "Không bao giờ, nó chỉ là chú thích cho người đọc code"],
             answer=0,
             explain=r'''Điều kiện đúng thì `assert` im lặng, không in gì cả. Chỉ khi điều kiện sai, Python mới ném `AssertionError` với nội dung là chuỗi đó, giúp người gỡ lỗi biết ngay giả định nào bị vi phạm.'''),
        dict(id="d24-t1-05", topic="exc", type="concept", level=2,
             q="Hàm `trung_binh(ds)` có tiền điều kiện: `ds` **không rỗng**. Lệnh nào đặt ở đầu hàm kiểm tra đúng tiền điều kiện này?",
             options=['`assert len(ds) > 0, "ds không được rỗng"`',
                      '`assert len(ds) == 0, "ds không được rỗng"`',
                      '`assert "ds không được rỗng", len(ds) > 0`',
                      '`assert(len(ds) > 0, "ds không được rỗng")`'],
             answer=0,
             explain=r'''Sau `assert` phải viết điều kiện **mong muốn là đúng**, rồi mới tới thông báo. `len(ds) == 0` là viết nhầm điều kiện lỗi; đặt chuỗi lên trước thì thứ được kiểm tra là một chuỗi khác rỗng (luôn đúng); thêm ngoặc thì thành kiểm tra một tuple, cũng luôn đúng.'''),
        dict(id="d24-t1-06", topic="exc", type="output", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
def greet(name):
    assert isinstance(name, str), "name phải là chuỗi"
    return "Hello, " + name

ds = ["An", "Binh", 7]
kq = [greet(n) for n in ds]
print(kq)
''',
             options=["Lỗi AssertionError", "['Hello, An', 'Hello, Binh']", "Lỗi TypeError",
                      "['Hello, An', 'Hello, Binh', 'Hello, 7']"],
             answer=0, verify="error:AssertionError",
             explain=r'''Hai lời gọi đầu qua được `assert`, nhưng tới `7` thì điều kiện sai nên `AssertionError` được ném ngay đầu hàm, trước phép `+` (vì vậy không phải `TypeError`). Lỗi xảy ra khi list chưa tạo xong nên `print` không chạy.'''),
    ]),
    dict(h="Assertion cũng là ngoại lệ", gen=["exc.gen_assert_vong_lap"], ask=[
        dict(id="d24-t2-01", topic="exc", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def kiem_tra(tuoi):
    assert tuoi >= 0, "tuổi âm"
    return tuoi

try:
    kiem_tra(-3)
    print("ổn")
except AssertionError as e:
    print("bắt được:", e)
''',
             options=["bắt được: tuổi âm", "ổn", "ổn\nbắt được: tuổi âm", "bắt được: AssertionError"],
             answer=0, verify="stdout",
             explain=r'''`AssertionError` ném trong hàm lan ra chỗ gọi đang nằm trong `try`, nên `print("ổn")` bị bỏ qua và nhánh `except AssertionError` chạy. Biến `e` chứa thông báo `tuổi âm`, không phải tên loại lỗi.'''),
        dict(id="d24-t2-02", topic="exc", type="concept", level=1,
             q="Chạy chương trình bằng lệnh `python -O bai.py`. Các lệnh `assert` trong `bai.py` sẽ thế nào?",
             options=["Bị bỏ qua hoàn toàn, kể cả khi điều kiện sai",
                      "Vẫn được kiểm tra, nhưng chỉ in cảnh báo thay vì ném lỗi",
                      "Tự chuyển thành `raise ValueError`",
                      "Gây lỗi cú pháp vì `-O` không cho dùng `assert`"],
             answer=0,
             explain=r'''`-O` (chữ O hoa, optimize) tắt mọi assertion: Python không tính điều kiện nữa. Vì vậy không được dựa vào `assert` cho những kiểm tra bắt buộc phải có, như kiểm tra dữ liệu người dùng nhập.'''),
        dict(id="d24-t2-03", topic="exc", type="concept", level=2,
             q="Về assertion và `raise`, phát biểu nào **sai**?",
             options=["Chương trình chạy qua mọi `assert` mà không lỗi thì chắc chắn không còn bug",
                      "`AssertionError` lan truyền theo call stack như các ngoại lệ khác",
                      "`raise` không bị tắt khi chạy bằng `python -O`",
                      "`assert` luôn ném `AssertionError`, còn `raise` ném loại ngoại lệ do bạn chọn"],
             answer=0,
             explain=r'''Assertion dùng để **phát hiện sai**, không để bảo đảm đúng: nó chỉ kiểm tra những điều kiện bạn đã viết ra, bug ở chỗ khác vẫn có thể còn. Ba phát biểu còn lại đúng theo bảng so sánh `assert` và `raise`.'''),
        dict(id="d24-t2-04", topic="exc", type="concept", level=2,
             q="Một chương trình đã phát hành đọc tuổi từ chuỗi `s` do người dùng gõ vào; nếu `s` không phải số thì phải báo lỗi. Cách nào phù hợp?",
             options=["Dùng `if` kiểm tra rồi `raise ValueError(...)`",
                      "Dùng `assert s.isdigit(), \"tuổi phải là số\"`",
                      "Không kiểm tra gì, để chương trình tự dừng ở chỗ khác",
                      "Dùng `assert` rồi chạy chương trình bằng `python -O`"],
             answer=0,
             explain=r'''Dữ liệu người dùng nhập sai không phải lỗi của lập trình viên mà là tình huống cần báo có chủ đích, nên dùng `raise`. `assert` có thể bị tắt bằng `python -O`, khi đó dữ liệu sai lọt qua mà không ai hay.'''),
        dict(id="d24-t2-05", topic="exc", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def a(x):
    assert x > 0, "x phải dương"
    print("a xong")

for x in [2, -1, 3]:
    try:
        a(x)
    except AssertionError as e:
        print("lỗi:", e)
''',
             options=["a xong\nlỗi: x phải dương\na xong", "a xong\nlỗi: x phải dương",
                      "a xong\nlỗi: AssertionError\na xong", "Lỗi AssertionError"],
             answer=0, verify="stdout",
             explain=r'''Với `-1`, `assert` trong hàm ném `AssertionError` nên `print("a xong")` của lượt đó bị bỏ qua; lỗi lan ra và được `except` bắt. Vì `try` nằm **trong** vòng lặp, lượt với `3` vẫn chạy bình thường.'''),
        dict(id="d24-t2-06", topic="exc", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
try:
    assert len("abc") == 2, "sai độ dài"
except ValueError:
    print("V")
except AssertionError:
    print("A")
''',
             options=["A", "V", "V\nA", "Lỗi AssertionError"], answer=0, verify="stdout",
             explain=r'''`len("abc")` là 3 nên điều kiện sai và `assert` ném `AssertionError`, không phải `ValueError`. Python xét lần lượt các nhánh: `except ValueError` không khớp, `except AssertionError` khớp nên in `A`; chỉ một nhánh được chạy.'''),
    ]),
    dict(h="Bug, debugging và cách tư duy", gen=[], ask=[
        dict(id="d24-t3-01", topic="exc", type="concept", level=1,
             q="Theo quy trình gỡ lỗi, ngay sau bước **đặt giả thuyết** về chỗ sai thì nên làm gì?",
             options=["Thử nhanh để kiểm chứng giả thuyết, ví dụ in giá trị hoặc chạy từng bước",
                      "Sửa code ngay theo giả thuyết đó",
                      "Thêm test để lỗi không quay lại",
                      "Viết lại toàn bộ hàm cho chắc"],
             answer=0,
             explain=r'''Quy trình: tái hiện lỗi → giả thuyết → thử nhanh → sửa → thêm test. Sửa ngay khi giả thuyết chưa được kiểm chứng là "sửa bừa", rất dễ tạo thêm bug mới.'''),
        dict(id="d24-t3-02", topic="exc", type="concept", level=2,
             q="Hàm `tong_chan(ds)` cho kết quả sai với một list 1000 phần tử. Theo bước **tái hiện lỗi**, nên làm gì trước tiên?",
             options=["Thu nhỏ đầu vào tới list ngắn nhất (vài phần tử) mà vẫn cho kết quả sai",
                      "Chạy lại nhiều lần với đúng list 1000 phần tử đó",
                      "Thêm phần tử cho list dài hơn để lỗi lộ rõ hơn",
                      "Bỏ qua ca này vì các ca khác vẫn đúng"],
             answer=0,
             explain=r'''Với đầu vào nhỏ nhất làm lộ lỗi, bạn tính tay được kết quả đúng và theo dõi được từng bước. Chạy lại list 1000 phần tử chỉ thấy lại cùng một kết quả sai, không giúp khoanh vùng chỗ sai.'''),
        dict(id="d24-t3-03", topic="exc", type="concept", level=1,
             q="Theo slide, **bug** là gì?",
             options=["Sai sót khiến chương trình có hành vi bất ngờ, thường do logic, triển khai hoặc giả định sai",
                      "Mọi ngoại lệ được ném ra bằng lệnh `raise`",
                      "Lệnh `print` được thêm vào để gỡ lỗi",
                      "Cảnh báo của Python khi chương trình chạy chậm"],
             answer=0,
             explain=r'''Bug là sai sót của chương trình; debugging là quá trình xác định, cô lập và sửa nó. Một lệnh `raise` có chủ đích (ví dụ báo dữ liệu nhập sai) là hành vi được thiết kế, không phải bug.'''),
        dict(id="d24-t3-04", topic="exc", type="output", level=2,
             q="Hàm `dem_nguyen_am` được viết để đếm nguyên âm **không phân biệt hoa thường**. Hãy xem code thực sự đang làm gì: đoạn code in ra gì?",
             code=r'''
def dem_nguyen_am(s):
    dem = 0
    for ch in s:
        if ch in "aeiou":
            dem += 1
    return dem

print(dem_nguyen_am("UET Hanoi"))
''',
             options=["3", "5", "9", "0"], answer=0, verify="stdout",
             explain=r'''Code chỉ so với chữ thường nên `U`, `E` không được đếm, chỉ còn `a`, `o`, `i`: 3. Chọn 5 là trả lời theo điều ta *muốn* code làm, đúng cái bẫy slide nhắc: hãy hỏi "code của tôi đang làm gì?".'''),
        dict(id="d24-t3-05", topic="exc", type="concept", level=2,
             q="Giả thuyết của bạn: \"vòng lặp trong hàm `tong(ds)` bỏ sót phần tử đầu tiên\". Cách **thử nhanh** nào kiểm chứng được giả thuyết này?",
             options=["Gọi hàm với list nhỏ như `[1, 2, 3]` và in phần tử được cộng ở mỗi lượt lặp",
                      "Đổi tên các biến cho dễ đọc rồi chạy lại",
                      "Chạy hàm với một list thật dài",
                      "Xoá vòng lặp và viết lại bằng `while`"],
             answer=0,
             explain=r'''Thử nhanh là thu thập **bằng chứng**: với list nhỏ, các dòng in ra cho thấy ngay phần tử `1` có được cộng hay không. Các cách còn lại không cho thêm thông tin nào về giả thuyết.'''),
        dict(id="d24-t3-06", topic="exc", type="concept", level=1,
             q="Khi dùng `print` để quan sát chương trình, slide khuyên in những thông tin nào?",
             options=["Giá trị biến trung gian, đầu vào và đầu ra của hàm",
                      "Chỉ một dòng \"xong\" ở cuối chương trình",
                      "Toàn bộ mã nguồn của hàm",
                      "Thời gian chạy của từng dòng lệnh"],
             answer=0,
             explain=r'''Biến trung gian, đầu vào và đầu ra cho thấy dữ liệu thay đổi thế nào qua từng bước, nhờ đó so được với giá trị tính tay. Một dòng "xong" ở cuối chỉ cho biết chương trình chạy hết, không cho biết sai ở đâu.'''),
    ]),
    dict(h="Truy vết, theo dõi và repr()", gen=[], ask=[
        dict(id="d24-t4-01", topic="exc", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = 5
b = "5"
print(a, b)
print(repr(a), repr(b))
''',
             options=["5 5\n5 '5'", "5 '5'\n5 '5'", "5 5\n'5' '5'", "5 5\n5 5"], answer=0, verify="stdout",
             explain=r'''`print` in số `5` và chuỗi `"5"` giống hệt nhau. `repr` của số vẫn là `5`, còn `repr` của chuỗi có dấu nháy, nên chỉ dòng thứ hai mới phân biệt được hai kiểu.'''),
        dict(id="d24-t4-02", topic="exc", type="concept", level=1,
             q="Phát biểu nào đúng về **truy vết** (trace) và **theo dõi** (watch)?",
             options=["Trace (print ở đầu khối) cho biết khối nào được chạy; watch (print sau lệnh gán) cho biết biến mang giá trị gì",
                      "Watch đặt ở đầu khối, trace đặt sau lệnh gán",
                      "Trace và watch chỉ làm được bằng `logging`, không làm được bằng `print`",
                      "Trace tự động dừng chương trình khi gặp bug"],
             answer=0,
             explain=r'''Trace theo dõi **luồng** (nhánh nào, khối nào có chạy), watch theo dõi **dữ liệu**. Cả hai làm được bằng `print` thường; phương án thứ hai là đảo vị trí của hai kỹ thuật.'''),
        dict(id="d24-t4-03", topic="exc", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def tach(s):
    i = s.index(",")
    ho = s[:i]
    ten = s[i + 1:]
    print("DEBUG:", repr(ho), repr(ten))

tach("Nguyen, An")
''',
             options=["DEBUG: 'Nguyen' ' An'", "DEBUG: 'Nguyen' 'An'", "DEBUG: Nguyen  An", "DEBUG: 'Nguyen,' ' An'"],
             answer=0, verify="stdout",
             explain=r'''`s[i + 1:]` lấy từ ngay sau dấu phẩy nên giữ cả dấu cách đứng sau nó: `' An'`; còn `s[:i]` không gồm dấu phẩy ở vị trí `i`. Nhờ `repr` có dấu nháy mới thấy được dấu cách thừa này.'''),
        dict(id="d24-t4-04", topic="exc", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
ma = "UET "
print(ma == "UET", repr(ma))
''',
             options=["False 'UET '", "True 'UET'", "False UET", "True 'UET '"], answer=0, verify="stdout",
             explain=r'''Chuỗi có thêm một dấu cách ở cuối nên khác `"UET"`. `print(ma)` làm dấu cách đó gần như vô hình, còn `repr` đặt chuỗi trong dấu nháy nên thấy ngay.'''),
        dict(id="d24-t4-05", topic="exc", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def xep_loai(d):
    if d >= 5:
        print("TRACE: dat")
        return "Đạt"
    print("TRACE: truot")
    return "Trượt"

print(xep_loai(7), xep_loai(3))
''',
             options=["TRACE: dat\nTRACE: truot\nĐạt Trượt", "Đạt Trượt",
                      "TRACE: dat\nĐạt\nTRACE: truot\nTrượt",
                      "TRACE: dat\nTRACE: truot\nTRACE: truot\nĐạt Trượt"],
             answer=0, verify="stdout",
             explain=r'''`print` ngoài cùng phải tính xong **cả hai** lời gọi rồi mới in, nên hai dòng TRACE xuất hiện trước dòng kết quả. Với 7, `return` trong nhánh `if` kết thúc hàm luôn, nên `TRACE: truot` chỉ in một lần (cho lời gọi với 3).'''),
        dict(id="d24-t4-06", topic="exc", type="concept", level=1,
             q="`repr(x)` trả về gì?",
             options=["Một chuỗi: biểu diễn chuẩn \"dạng lập trình viên\" của `x`",
                      "`None`, vì `repr` chỉ in giá trị ra màn hình",
                      "Chính giá trị `x`, giữ nguyên kiểu",
                      "Tên kiểu dữ liệu của `x`, ví dụ `str`"],
             answer=0,
             explain=r'''`repr` **trả về** một chuỗi (chuỗi thì có dấu nháy, thấy rõ khoảng trắng và `\n`), nên mới nối được như `'DEBUG: x = ' + repr(x)`. Muốn hiện ra màn hình vẫn phải gọi `print`.'''),
    ]),
    dict(h="print hay logging?", gen=[], ask=[
        dict(id="d24-t5-01", topic="exc", type="concept", level=1,
             q="Theo bảng so sánh của slide, đâu là **ưu điểm** của `print` khi gỡ lỗi?",
             options=["Rất nhanh, đơn giản, không cần cấu hình",
                      "Bật/tắt được có chọn lọc theo mức",
                      "Tự ghi kèm thời gian và tên module",
                      "Hợp nhất với chương trình quy mô lớn"],
             answer=0,
             explain=r'''`print` thắng ở sự nhanh gọn. Bật/tắt theo mức, định dạng phong phú và phù hợp quy mô lớn là ưu điểm của `logging`; ngược lại `print` dễ làm "bẩn" output.'''),
        dict(id="d24-t5-02", topic="exc", type="concept", level=1,
             q="Bạn cần kiểm tra nhanh một đoạn mã 10 dòng; còn nhóm bạn đang làm một dự án lớn nhiều module. Theo kết luận của slide, nên dùng gì cho từng việc?",
             options=["Đoạn nhỏ dùng `print`; dự án lớn ưu tiên `logging` (cùng debugger)",
                      "Cả hai đều dùng `print` cho thống nhất",
                      "Đoạn nhỏ dùng `logging`; dự án lớn dùng `print`",
                      "Cả hai đều dùng `assert` thay cho việc in thông tin"],
             answer=0,
             explain=r'''Slide tóm tắt: đoạn mã nhỏ, kiểm tra nhanh thì `print`; dự án lớn nên ưu tiên `logging` vì bật/tắt được theo mức và không làm bẩn output. `assert` dùng để phát hiện sai, không phải để in thông tin quan sát.'''),
        dict(id="d24-t5-03", topic="exc", type="concept", level=2,
             q="Chạy đoạn code sau thì những dòng nào được ghi ra?",
             code=r'''
import logging
logging.basicConfig(level=logging.WARNING, format="%(levelname)s: %(message)s")
logging.debug("a")
logging.info("b")
logging.warning("c")
logging.error("d")
''',
             options=["`WARNING: c` và `ERROR: d`",
                      "Cả bốn dòng, từ `DEBUG: a` đến `ERROR: d`",
                      "Chỉ `WARNING: c`",
                      "Chỉ `DEBUG: a` và `INFO: b`"],
             answer=0,
             check=r'''
import io
import logging
buf = io.StringIO()
logging.basicConfig(level=logging.WARNING, stream=buf, format="%(levelname)s: %(message)s", force=True)
logging.debug("a")
logging.info("b")
logging.warning("c")
logging.error("d")
if buf.getvalue().splitlines() == ["WARNING: c", "ERROR: d"]:
    print("`WARNING: c` và `ERROR: d`")
''',
             explain=r'''Đặt `level=logging.WARNING` nghĩa là chỉ ghi thông báo từ mức WARNING trở lên. Các mức từ thấp đến cao là DEBUG, INFO, WARNING, ERROR, nên `debug` và `info` bị tắt mà không cần xoá dòng nào.'''),
        dict(id="d24-t5-04", topic="exc", type="concept", level=1,
             q="Sau `logging.basicConfig(format=\"%(levelname)s: %(message)s\")`, lệnh `logging.error(\"hết hạn\")` ghi ra dòng nào?",
             options=["ERROR: hết hạn", "hết hạn", "levelname: hết hạn", "error: hết hạn"], answer=0,
             check=r'''
import io
import logging
buf = io.StringIO()
logging.basicConfig(stream=buf, format="%(levelname)s: %(message)s", force=True)
logging.error("hết hạn")
print(buf.getvalue().strip())
''',
             explain=r'''Trong chuỗi `format`, `%(levelname)s` được thay bằng tên mức của thông báo (`ERROR`, viết hoa) và `%(message)s` bằng nội dung. Đây là phần "định dạng phong phú" mà `print` không tự có.'''),
        dict(id="d24-t5-05", topic="exc", type="output", level=1,
             q="Bài chấm tự động chờ output đúng một dòng `5`. Đoạn code sau (quên xoá lệnh gỡ lỗi) in ra gì?",
             code=r'''
def tong(ds):
    t = 0
    for x in ds:
        t += x
        print("DEBUG t =", t)
    return t

print(tong([2, 3]))
''',
             options=["DEBUG t = 2\nDEBUG t = 5\n5", "5", "DEBUG t = 5\n5", "5\nDEBUG t = 2\nDEBUG t = 5"],
             answer=0, verify="stdout",
             explain=r'''Mỗi lượt lặp in một dòng DEBUG trước khi hàm trả về, nên output có 3 dòng và không khớp với `5`: bài bị tính sai. Đây là nhược điểm "dễ làm bẩn output" của `print`.'''),
        dict(id="d24-t5-06", topic="exc", type="concept", level=2,
             q="Chương trình có nhiều lệnh `logging.debug(...)` và vài lệnh `logging.error(...)`. Muốn **tắt** các thông báo DEBUG nhưng vẫn giữ ERROR, cách gọn nhất là gì?",
             options=["Đổi `level` trong `logging.basicConfig` lên mức cao hơn DEBUG, ví dụ `logging.INFO`",
                      "Xoá từng lệnh `logging.debug` trong code",
                      "Đổi mọi `logging.debug` thành `print`",
                      "Chạy chương trình bằng `python -O`"],
             answer=0,
             explain=r'''Ưu điểm của `logging` là bật/tắt theo mức chỉ bằng một chỗ cấu hình, không phải sửa từng dòng. `python -O` chỉ tắt các `assert`, không ảnh hưởng tới logging.'''),
    ]),
    dict(h="Ba kiểu bug kinh điển để luyện mắt", gen=[], ask=[
        dict(id="d24-t6-01", topic="exc", type="output", level=1,
             q="Đoạn code muốn tính `5! = 1 × 2 × 3 × 4 × 5`. Nó in ra gì?",
             code=r'''
tich = 1
for i in range(1, 5):
    tich *= i
print(tich)
''',
             options=["24", "120", "10", "0"], answer=0, verify="stdout",
             explain=r'''Lệch một đơn vị: `range(1, 5)` chỉ sinh 1, 2, 3, 4 nên tích là 24. Muốn được 120 phải viết `range(1, 6)`, tức `range(1, n + 1)` với `n = 5`.'''),
        dict(id="d24-t6-02", topic="exc", type="output", level=1,
             q="Hàm `tich` có bug. Đoạn code sau in ra gì?",
             code=r'''
def tich(ds):
    kq = 0
    for x in ds:
        kq *= x
    return kq

print(tich([2, 3, 4]))
''',
             options=["0", "24", "9", "1"], answer=0, verify="stdout",
             explain=r'''Biến tích luỹ khởi tạo sai: `0` nhân với số nào cũng bằng 0, nên kết quả luôn là 0. Tích phải khởi tạo bằng 1 thì mới ra 24.'''),
        dict(id="d24-t6-03", topic="exc", type="output", level=2,
             q="Hàm muốn trả về tổng các số dương trong list. Đoạn code sau in ra gì?",
             code=r'''
def tong_duong(ds):
    tong = 0
    for x in ds:
        if x > 0:
            tong += x
        return tong

print(tong_duong([4, -1, 6]))
''',
             options=["4", "10", "9", "0"], answer=0, verify="stdout",
             explain=r'''`return tong` nằm trong thân vòng lặp nên hàm kết thúc ngay sau lượt đầu, khi `tong` mới là 4. Lùi `return` ra ngang hàng với `for` thì mới được 10.'''),
        dict(id="d24-t6-04", topic="exc", type="bug", level=3,
             q="Hàm sau có bug `return` đặt sai mức thụt lề. Lời gọi nào **làm lộ** bug (trả về sai so với đặc tả)?",
             code=r'''
def tat_ca_chan(ds):
    """Trả về True nếu mọi phần tử của ds đều chẵn (ds không rỗng)."""
    for x in ds:
        if x % 2 != 0:
            return False
        else:
            return True
''',
             options=["`tat_ca_chan([2, 3])`", "`tat_ca_chan([3, 2])`", "`tat_ca_chan([2, 4])`", "`tat_ca_chan([1])`"],
             answer=0,
             check=r'''
def tat_ca_chan(ds):
    for x in ds:
        if x % 2 != 0:
            return False
        else:
            return True

for ds in [[2, 3], [3, 2], [2, 4], [1]]:
    dung = all(x % 2 == 0 for x in ds)
    if tat_ca_chan(ds) != dung:
        print("`tat_ca_chan(" + str(ds) + ")`")
''',
             explain=r'''Hàm chỉ xét phần tử đầu tiên rồi trả lời luôn. `[2, 3]` bắt đầu bằng số chẵn nên hàm trả về `True`, trong khi đúng phải là `False`. Ba lời gọi còn lại tình cờ cho kết quả đúng nên không làm lộ bug: phải chọn ca thử khéo.'''),
        dict(id="d24-t6-05", topic="exc", type="concept", level=1,
             q="Hàm tìm số **nhỏ nhất** trong list lại khởi tạo `nho_nhat = 0`. Hàm sẽ trả về **sai** với đầu vào nào?",
             options=["`[4, 7, 2]` (toàn số dương)", "`[-4, 7, 2]` (có số âm)",
                      "`[-1, -8]` (toàn số âm)", "`[0, 3, 5]` (có số 0)"],
             answer=0,
             explain=r'''Với list toàn số dương, không số nào nhỏ hơn 0 nên `nho_nhat` giữ nguyên 0, một giá trị không có trong list. Có số âm hoặc số 0 thì kết quả tình cờ đúng; sửa bằng cách khởi tạo `nho_nhat = ds[0]`.'''),
        dict(id="d24-t6-06", topic="exc", type="bug", level=2,
             q="Hàm `tong` có bug lệch một đơn vị. Đoạn code sau in ra gì?",
             code=r'''
def tong(ds):
    t = 0
    for i in range(len(ds) - 1):
        t += ds[i]
    return t

print(tong([5, 1, 4]))
''',
             options=["6", "10", "5", "Lỗi IndexError"], answer=0, verify="stdout",
             explain=r'''`range(len(ds) - 1)` chỉ sinh 0, 1 nên bỏ sót phần tử cuối (4): 5 + 1 = 6. Trừ 1 ở đây là thừa, vì `range(len(ds))` vốn đã dừng trước `len(ds)`.'''),
    ]),
]
