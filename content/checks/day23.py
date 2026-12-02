SECTIONS = [
    dict(h="Lỗi cú pháp và ngoại lệ", gen=[], ask=[
        dict(id="d23-t1-01", topic="exc", type="concept", level=1,
             q="**Ngoại lệ** (exception) khác **lỗi cú pháp** (syntax error) ở điểm nào?",
             options=["Ngoại lệ được phát hiện khi chương trình đang chạy; lỗi cú pháp bị parser phát hiện trước khi chạy",
                      "Ngoại lệ được phát hiện trước khi chạy; lỗi cú pháp chỉ lộ ra khi đang chạy",
                      "Ngoại lệ chỉ xảy ra bên trong hàm, lỗi cú pháp chỉ xảy ra ngoài hàm",
                      "Hai loại lỗi giống nhau, chỉ khác tên gọi"],
             answer=0,
             explain=r'''Lỗi cú pháp vi phạm ngữ pháp của Python nên bị phát hiện trước khi bất kỳ dòng nào chạy. Ngoại lệ chỉ xuất hiện khi luồng thực thi gặp một thao tác không làm được, ví dụ chia cho 0.'''),
        dict(id="d23-t1-02", topic="exc", type="output", level=2,
             q="Chạy đoạn code sau thì kết quả là gì?",
             code=r'''
print("Bắt đầu")
x = 5
if x > 3
    print("Lớn")
''',
             options=["Lỗi SyntaxError, không dòng nào được in (kể cả `Bắt đầu`)",
                      "In `Bắt đầu` rồi dừng với lỗi SyntaxError",
                      "Bắt đầu\nLớn",
                      "Bắt đầu"],
             answer=0, verify="error:SyntaxError",
             explain=r'''Thiếu dấu `:` sau `if x > 3` là lỗi cú pháp, bị parser phát hiện trước khi chạy nên cả lệnh `print("Bắt đầu")` ở dòng đầu cũng không được thực thi. Chọn "in `Bắt đầu` rồi dừng" là nhầm với ngoại lệ.'''),
        dict(id="d23-t1-03", topic="exc", type="concept", level=1,
             q="Một hàm đúng cú pháp chạy hết thân mà không gặp lệnh `return` nào. Hàm kết thúc thế nào?",
             options=["Kết thúc bình thường và trả về `None`",
                      "Kết thúc bất thường với một ngoại lệ",
                      "Bị báo lỗi cú pháp",
                      "Kết thúc bình thường và trả về 0"],
             answer=0,
             explain=r'''Đây là cách kết thúc bình thường: không có `return` thì Python tự trả về `None`. Kết thúc bất thường chỉ xảy ra khi có ngoại lệ được ném ra.'''),
        dict(id="d23-t1-04", topic="exc", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def chao(ten):
    print("Chào", ten)

kq = chao("Lan")
print(kq)
''',
             options=["Chào Lan\nNone", "Chào Lan\nChào Lan", "Chào Lan", "None"], answer=0, verify="stdout",
             explain=r'''Gọi `chao("Lan")` in một dòng rồi kết thúc bình thường mà không có `return`, nên `kq` là `None`. Chọn `Chào Lan` hai lần là nhầm `print` với `return`.'''),
        dict(id="d23-t1-05", topic="exc", type="output", level=2,
             q="Chạy đoạn code sau thì kết quả là gì?",
             code=r'''
def f(x):
    print("trước")
    y = 10 // x
    print("sau")
    return y

print(f(0))
''',
             options=["In `trước` rồi dừng với lỗi ZeroDivisionError",
                      "trước\nsau\n0",
                      "trước\nNone",
                      "Lỗi ZeroDivisionError, không in gì"],
             answer=0, verify="error:ZeroDivisionError",
             explain=r'''Lệnh `print("trước")` chạy bình thường, rồi `10 // 0` ném ngoại lệ làm gián đoạn luồng thực thi: hàm dừng trước khi chạy hết, không in `sau` và không trả về gì. Khác với lỗi cú pháp, các lệnh trước chỗ lỗi vẫn chạy.'''),
        dict(id="d23-t1-06", topic="exc", type="concept", level=2,
             q="Gọi `lay([1, 2], 5)` với hàm dưới đây. Hàm kết thúc theo cách nào?",
             code=r'''
def lay(ds, i):
    return ds[i]
''',
             options=["Bất thường: ngoại lệ `IndexError` được ném ra, hàm không trả về giá trị nào",
                      "Bình thường, trả về `None`",
                      "Bình thường, trả về phần tử cuối là 2",
                      "Bị báo lỗi cú pháp, hàm không chạy"],
             answer=0,
             explain=r'''Hàm đúng cú pháp nên chạy được, nhưng `ds[5]` vượt phạm vi nên ngoại lệ được ném ra trước khi `return` kịp trả về. Hàm không "tự" trả về `None` khi có lỗi.'''),
    ]),
    dict(h="Các ngoại lệ thường gặp", gen=["exc.gen_loai_ngoai_le"], ask=[
        dict(id="d23-t2-01", topic="exc", type="output", level=1,
             q="Chạy đoạn code sau thì kết quả là gì?",
             code=r'''
diem = {"toán": 8, "văn": 7}
print(diem["anh"])
''',
             options=["Lỗi KeyError", "Lỗi IndexError", "None", "Lỗi NameError"], answer=0, verify="error:KeyError",
             explain=r'''Truy cập một key không có trong dict gây `KeyError`. `IndexError` dành cho chỉ số vượt phạm vi của list; dict không tự trả về `None` khi thiếu key.'''),
        dict(id="d23-t2-02", topic="exc", type="output", level=2,
             q="Chạy đoạn code sau thì kết quả là gì?",
             code=r'''
a = int("12")
b = int("4.0")
print(a + b)
''',
             options=["Lỗi ValueError", "16", "16.0", "Lỗi TypeError"], answer=0, verify="error:ValueError",
             explain=r'''`int()` nhận chuỗi (đúng kiểu) nhưng `"4.0"` không phải số nguyên hợp lệ nên gây `ValueError`. Đây không phải `TypeError` vì kiểu dữ liệu vẫn đúng.'''),
        dict(id="d23-t2-03", topic="exc", type="concept", level=1,
             q="`NameError` xảy ra khi nào?",
             options=["Khi dùng một tên (biến, hàm) chưa được định nghĩa",
                      "Khi chỉ số vượt phạm vi của list",
                      "Khi key không có trong dict",
                      "Khi cộng một chuỗi với một số"],
             answer=0,
             explain=r'''Ví dụ `print(x)` khi chưa từng gán `x`, hoặc gõ sai tên hàm. Ba trường hợp còn lại lần lượt gây `IndexError`, `KeyError` và `TypeError`.'''),
        dict(id="d23-t2-04", topic="exc", type="output", level=1,
             q="Chạy đoạn code sau thì kết quả là gì?",
             code=r'''
so_luong = 3
thong_bao = "Có " + so_luong + " bạn"
print(thong_bao)
''',
             options=["Lỗi TypeError", "Có 3 bạn", "Lỗi ValueError", "Lỗi NameError"], answer=0, verify="error:TypeError",
             explain=r'''Cộng `str` với `int` là thao tác trên hai kiểu không tương thích nên gây `TypeError`; Python không tự đổi số sang chuỗi. Muốn in `Có 3 bạn` phải viết `str(so_luong)`.'''),
        dict(id="d23-t2-05", topic="exc", type="output", level=2,
             q="Chạy đoạn code sau thì kết quả là gì?",
             code=r'''
ds = [10, 20, 30]
print(ds[-1])
print(ds[3])
''',
             options=["In `30` rồi dừng với lỗi IndexError",
                      "30\nNone",
                      "Lỗi IndexError, không in gì",
                      "30\n30"],
             answer=0, verify="error:IndexError",
             explain=r'''`ds[-1]` hợp lệ (phần tử cuối) nên 30 được in. List có 3 phần tử, chỉ số lớn nhất là 2, nên `ds[3]` gây `IndexError` ở dòng thứ ba.'''),
        dict(id="d23-t2-06", topic="exc", type="concept", level=3,
             q="Lệnh nào sau đây **không** gây ngoại lệ?",
             options=["`int(' 42 ')`", "`int('4 2')`", "`[1, 2, 3][3]`", "`5 % 0`"],
             answer=0,
             check=r'''
try:
    int(' 42 ')
    print("`int(' 42 ')`")
except Exception:
    print("lỗi")
''',
             explain=r'''`int()` bỏ qua khoảng trắng ở hai đầu nên `int(' 42 ')` bằng 42. Khoảng trắng ở **giữa** thì không: `int('4 2')` gây `ValueError`; hai lệnh còn lại gây `IndexError` và `ZeroDivisionError`.'''),
    ]),
    dict(h="Chặn lỗi bằng if và try/except", gen=[], ask=[
        dict(id="d23-t3-01", topic="exc", type="output", level=1,
             q="Người dùng nhập `2.5`. Đoạn code sau in ra gì?",
             code=r'''
try:
    n = int(input())
    print("Bình phương:", n * n)
except:
    print("Không hợp lệ")
print("Hết")
''',
             stdin="2.5\n",
             options=["Không hợp lệ\nHết", "Bình phương: 6.25\nHết", "Không hợp lệ", "Bình phương: 6.25\nKhông hợp lệ\nHết"],
             answer=0, verify="stdout",
             explain=r'''`int("2.5")` ném ngoại lệ nên lệnh in bình phương bị bỏ qua và khối `except` chạy. Sau đó chương trình không dừng mà chạy tiếp lệnh `print("Hết")`.'''),
        dict(id="d23-t3-02", topic="exc", type="concept", level=1,
             q="Khi một lệnh trong khối `try` ném ngoại lệ, các lệnh **còn lại** trong `try` thì sao?",
             options=["Bị bỏ qua; Python nhảy sang khối `except`",
                      "Vẫn chạy hết, sau đó mới tới khối `except`",
                      "Chạy lại từ đầu khối `try`",
                      "Được chạy sau khi khối `except` xong"],
             answer=0,
             explain=r'''Ngoại lệ làm gián đoạn luồng thực thi ngay tại lệnh gây lỗi. Phần còn lại của `try` không bao giờ được quay lại chạy, kể cả sau khi `except` xử lý xong.'''),
        dict(id="d23-t3-03", topic="exc", type="concept", level=1,
             q="Vì sao slide nói dùng `if` để kiểm tra trước **không phải lúc nào cũng đủ**?",
             options=["Có những điều rất khó kiểm tra trước, ví dụ một chuỗi có phải số nguyên không, vì Python không có sẵn hàm `is_int()`",
                      "Vì `if` không so sánh được với số 0",
                      "Vì `if` luôn chạy chậm hơn `try`",
                      "Vì trong nhánh `if` không được viết `return None`"],
             answer=0,
             explain=r'''Với phép chia, kiểm tra `if b == 0` là đủ. Nhưng muốn biết chuỗi đổi được sang `int` không thì cách tổng quát hơn là cứ thử đổi, có lỗi thì xử lý trong `except`.'''),
        dict(id="d23-t3-04", topic="exc", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
try:
    x = int("08")
    print("A", x)
except:
    print("B")
print("C")
''',
             options=["A 8\nC", "B\nC", "A 08\nC", "A 8\nB\nC"], answer=0, verify="stdout",
             explain=r'''`int("08")` hợp lệ và bằng 8, nên khối `try` chạy hết và khối `except` bị bỏ qua. Khi không có lỗi, `except` không chạy.'''),
        dict(id="d23-t3-05", topic="exc", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def chia(a, b):
    if b == 0:
        print("Không chia được")
        return None
    return a / b

print(chia(6, 0))
print(chia(6, 4))
''',
             options=["Không chia được\nNone\n1.5", "Không chia được\n1.5", "None\n1.5", "Không chia được\nNone\n1"],
             answer=0, verify="stdout",
             explain=r'''Với `b = 0`, nhánh `if` in thông báo rồi trả về `None`, và `print` bên ngoài in ra `None`. Lời gọi thứ hai chia bình thường: `6 / 4 = 1.5` (phép `/` luôn cho số thực).'''),
        dict(id="d23-t3-06", topic="exc", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 1
try:
    x = 2
    y = x / 0
    x = 3
except:
    x = x * 10
print(x)
''',
             options=["20", "30", "10", "2"], answer=0, verify="stdout",
             explain=r'''Lệnh `x = 2` chạy xong trước chỗ lỗi nên vẫn giữ nguyên; `x = 3` bị bỏ qua. Khối `except` nhân 10 được 20. Chọn 30 là nghĩ phần còn lại của `try` vẫn chạy.'''),
    ]),
    dict(h="Bắt theo loại và ngoại lệ lan truyền", gen=["exc.gen_ham_nhieu_except", "exc.gen_try_trong_ngoai_vong_lap"], ask=[
        dict(id="d23-t4-01", topic="exc", type="concept", level=1,
             q="Khối `try` có nhiều nhánh `except`. Khi có ngoại lệ, Python chạy nhánh nào?",
             options=["Nhánh đầu tiên khớp với loại ngoại lệ, và chỉ nhánh đó",
                      "Mọi nhánh khớp, lần lượt theo thứ tự",
                      "Luôn chạy nhánh cuối cùng",
                      "Luôn chạy nhánh `except:` trần nếu có"],
             answer=0,
             explain=r'''Python xét các nhánh từ trên xuống và chạy nhánh **đầu tiên** khớp, rồi bỏ qua các nhánh còn lại. Nhánh `except:` trần chỉ chạy khi không nhánh nào phía trên khớp.'''),
        dict(id="d23-t4-02", topic="exc", type="concept", level=1,
             q="Ngoại lệ **lan truyền** (propagate) nghĩa là gì?",
             options=["Không được bắt ở khung hiện tại thì bị đẩy lên khung kế tiếp trên call stack để tìm nơi bắt",
                      "Ngoại lệ tự biến mất sau khi Python in thông báo",
                      "Python chạy lại hàm bị lỗi từ đầu",
                      "Ngoại lệ được đổi thành giá trị trả về `None`"],
             answer=0,
             explain=r'''Ngoại lệ đi ngược lên các khung đang chờ (nơi đã gọi hàm) cho tới khi gặp một `except` khớp. Không nơi nào bắt thì chương trình kết thúc với lỗi.'''),
        dict(id="d23-t4-03", topic="exc", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def doc(ds, i):
    try:
        return int(ds[i])
    except ValueError:
        return -1
    except IndexError:
        return 0

print(doc(["5", "a"], 1), doc(["5", "a"], 4), doc(["5", "a"], 0))
''',
             options=["-1 0 5", "0 -1 5", "-1 -1 5", "0 0 5"], answer=0, verify="stdout",
             explain=r'''`ds[1]` là `"a"`, đổi sang `int` gây `ValueError` nên trả về -1. `ds[4]` vượt phạm vi gây `IndexError` nên trả về 0. `ds[0]` là `"5"`, hợp lệ nên trả về 5.'''),
        dict(id="d23-t4-04", topic="exc", type="bug", level=2,
             q="Chạy đoạn code sau thì kết quả là gì?",
             code=r'''
def lay(d, k):
    return d[k]

try:
    print(lay({"a": 1}, "b"))
except IndexError:
    print("Không có")
print("Hết")
''',
             options=["Lỗi KeyError, không in gì", "Không có\nHết", "None\nHết", "Hết"], answer=0,
             verify="error:KeyError",
             explain=r'''`d["b"]` gây `KeyError`, lan truyền từ `lay` ra khối `try`. Nhánh `except IndexError` không khớp loại nên ngoại lệ tiếp tục lan truyền và chương trình dừng, `print("Hết")` cũng không chạy.'''),
        dict(id="d23-t4-05", topic="exc", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def a():
    print("a1")
    b()
    print("a2")

def b():
    print("b1")
    x = 1 / 0
    print("b2")

try:
    a()
except ZeroDivisionError:
    print("bắt")
''',
             options=["a1\nb1\nbắt", "a1\nb1\nbắt\na2", "a1\nb1\nb2\na2", "bắt"], answer=0, verify="stdout",
             explain=r'''Ngoại lệ sinh ra trong `b` không được bắt ở đó nên lan lên khung của `a`, rồi lên khối `try` bên ngoài. Cả `b2` lẫn `a2` đều bị bỏ qua; `except` xử lý xong thì không quay lại `a`.'''),
        dict(id="d23-t4-06", topic="exc", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
try:
    ds = [1, 2]
    print(ds["0"])
except ValueError:
    print("V")
except IndexError:
    print("I")
except:
    print("khác")
''',
             options=["khác", "I", "V", "I\nkhác"], answer=0, verify="stdout",
             explain=r'''Chỉ số của list phải là số nguyên, dùng chuỗi `"0"` làm chỉ số gây `TypeError` chứ không phải `IndexError`. Không nhánh nào phía trên khớp nên nhánh mặc định `except:` chạy.'''),
    ]),
    dict(h="finally: phần dọn dẹp luôn chạy", gen=["exc.gen_thu_tu_try", "exc.gen_finally_return"], ask=[
        dict(id="d23-t5-01", topic="exc", type="concept", level=2,
             q="Phát biểu nào **sai** về khối `finally`?",
             options=["`finally` bắt được các ngoại lệ chưa có nhánh `except` nào khớp",
                      "`finally` chạy cả khi khối `try` không có lỗi",
                      "Khi ngoại lệ không được bắt, `finally` chạy xong rồi ngoại lệ mới lan truyền tiếp",
                      "`finally` thường dùng để đóng tệp, ngắt kết nối mạng"],
             answer=0,
             explain=r'''`finally` không bắt ngoại lệ, nó chỉ dọn dẹp. Ngoại lệ không khớp nhánh nào vẫn lan truyền tiếp sau khi `finally` chạy xong.'''),
        dict(id="d23-t5-02", topic="exc", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
try:
    print("mở")
except:
    print("lỗi")
finally:
    print("đóng")
''',
             options=["mở\nđóng", "mở", "mở\nlỗi\nđóng", "đóng\nmở"], answer=0, verify="stdout",
             explain=r'''Khối `try` không có lỗi nên `except` bị bỏ qua, nhưng `finally` vẫn chạy. Chọn `mở` là nghĩ `finally` chỉ chạy khi có lỗi.'''),
        dict(id="d23-t5-03", topic="exc", type="output", level=2,
             q="Chạy đoạn code sau thì kết quả là gì?",
             code=r'''
try:
    x = [1, 2, 3][3]
finally:
    print("dọn dẹp")
print("tiếp")
''',
             options=["In `dọn dẹp` rồi dừng với lỗi IndexError",
                      "dọn dẹp\ntiếp",
                      "Lỗi IndexError, không in gì",
                      "tiếp"],
             answer=0, verify="error:IndexError",
             explain=r'''Không có `except` nên `IndexError` không được bắt; `finally` vẫn chạy trước, sau đó ngoại lệ lan truyền và chương trình dừng nên `tiếp` không được in. `finally` không biến lỗi thành "đã xử lý".'''),
        dict(id="d23-t5-04", topic="exc", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def f():
    try:
        return "từ try"
    finally:
        print("finally chạy")

print(f())
''',
             options=["finally chạy\ntừ try", "từ try", "từ try\nfinally chạy", "finally chạy"], answer=0, verify="stdout",
             explain=r'''`return` trong `try` không bỏ qua được `finally`: khối `finally` chạy trước khi hàm thật sự trả về. Sau đó `print` bên ngoài mới nhận được giá trị và in `từ try`.'''),
        dict(id="d23-t5-05", topic="exc", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
for s in ["4", "0", "a"]:
    try:
        print(8 // int(s))
    except ZeroDivisionError:
        print("chia 0")
    except ValueError:
        print("không phải số")
    finally:
        print("-")
''',
             options=["2\n-\nchia 0\n-\nkhông phải số\n-",
                      "2\nchia 0\nkhông phải số\n-",
                      "2\n-\nchia 0\nkhông phải số",
                      "2\nchia 0\n-\nkhông phải số\n-"],
             answer=0, verify="stdout",
             explain=r'''`finally` nằm trong vòng lặp nên chạy ở **mọi** lượt, dù lượt đó có lỗi hay không. Chọn phương án thiếu dấu `-` ở lượt đầu là nghĩ `finally` chỉ chạy khi có lỗi.'''),
        dict(id="d23-t5-06", topic="exc", type="concept", level=1,
             q="Một lệnh trong `try` gây lỗi và có nhánh `except` khớp. Thứ tự thực thi đúng là gì?",
             options=["Phần đầu `try` (tới lệnh lỗi) → `except` → `finally` → lệnh sau khối",
                      "Toàn bộ `try` → `finally` → `except` → lệnh sau khối",
                      "`finally` → `try` → `except` → lệnh sau khối",
                      "Phần đầu `try` → `except` → lệnh sau khối (bỏ qua `finally`)"],
             answer=0,
             explain=r'''Lỗi làm phần còn lại của `try` bị bỏ qua, nhánh `except` khớp chạy, rồi tới `finally`; vì lỗi đã được xử lý nên chương trình chạy tiếp sau khối. `finally` không bao giờ bị bỏ qua.'''),
    ]),
    dict(h="raise: chủ động ném ngoại lệ", gen=[], ask=[
        dict(id="d23-t6-01", topic="exc", type="concept", level=1,
             q="Sau khi lệnh `raise` chạy trong một hàm, phần còn lại của hàm thì sao?",
             options=["Không chạy nữa; ngoại lệ được ném ra nơi đã gọi hàm",
                      "Vẫn chạy tiếp như bình thường",
                      "Chạy tiếp nhưng hàm trả về `None`",
                      "Hàm chạy lại từ đầu"],
             answer=0,
             explain=r'''`raise` kết thúc hàm ngay lập tức theo kiểu bất thường, giống một ngoại lệ do Python tự ném. Ngoại lệ lan lên nơi gọi hàm, nơi đó có thể bắt bằng `except`.'''),
        dict(id="d23-t6-02", topic="exc", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def can_bac_hai(x):
    if x < 0:
        raise ValueError("x âm")
    return x ** 0.5

try:
    print(can_bac_hai(9))
    print(can_bac_hai(-4))
except ValueError as e:
    print("Lỗi:", e)
''',
             options=["3.0\nLỗi: x âm", "Lỗi: x âm", "3.0", "3.0\nLỗi: ValueError"], answer=0, verify="stdout",
             explain=r'''Lời gọi đầu hợp lệ và in `3.0`. Lời gọi thứ hai gặp `raise`, ngoại lệ được bắt và `e` in ra đúng thông báo đã truyền cho `raise`, không phải tên loại lỗi.'''),
        dict(id="d23-t6-03", topic="exc", type="output", level=2,
             q="Chạy đoạn code sau thì kết quả là gì?",
             code=r'''
def dat_ve(so_ghe):
    if so_ghe > 4:
        raise ValueError("Tối đa 4 ghế")
    print("Đã đặt", so_ghe)

dat_ve(2)
dat_ve(6)
print("Cảm ơn")
''',
             options=["In `Đã đặt 2` rồi dừng với lỗi ValueError",
                      "Đã đặt 2\nTối đa 4 ghế\nCảm ơn",
                      "Đã đặt 2\nĐã đặt 6\nCảm ơn",
                      "Đã đặt 2\nCảm ơn"],
             answer=0, verify="error:ValueError",
             explain=r'''`dat_ve(6)` ném `ValueError`, nhưng không có `try/except` nào bắt nên chương trình dừng và `Cảm ơn` không được in. `raise` không tự in thông báo rồi chạy tiếp.'''),
        dict(id="d23-t6-04", topic="exc", type="concept", level=1,
             q="Trong `except ValueError as e:`, biến `e` chứa gì?",
             options=["Đối tượng ngoại lệ; in `e` ra sẽ được thông báo đã truyền cho `raise`",
                      "Một tên mới cho loại `ValueError`",
                      "Giá trị trả về của hàm vừa gọi",
                      "Số dòng xảy ra lỗi"],
             answer=0,
             explain=r'''`as e` gán chính ngoại lệ vừa bắt được vào biến `e`. Ví dụ với `raise ValueError("x âm")`, lệnh `print(e)` in ra `x âm`.'''),
        dict(id="d23-t6-05", topic="exc", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def rut_tien(so_du, so_tien):
    if so_tien > so_du:
        raise ValueError("Không đủ tiền")
    return so_du - so_tien

try:
    con_lai = rut_tien(100, 30)
    con_lai = rut_tien(con_lai, 80)
    print("Còn", con_lai)
except ValueError as e:
    print(e, con_lai)
''',
             options=["Không đủ tiền 70", "Còn -10", "Không đủ tiền 100", "Không đủ tiền -10"], answer=0, verify="stdout",
             explain=r'''Lần rút đầu thành công nên `con_lai = 70`. Lần thứ hai `raise` chạy trước khi có giá trị trả về, nên lệnh gán thứ hai không xảy ra và `con_lai` vẫn là 70.'''),
        dict(id="d23-t6-06", topic="exc", type="bug", level=3,
             q="Hàm muốn báo lỗi khi tuổi âm nhưng viết `return` thay cho `raise`. Đoạn code in ra gì?",
             code=r'''
def kiem_tra(tuoi):
    if tuoi < 0:
        return ValueError("Tuổi âm")
    return tuoi

try:
    print(kiem_tra(-3))
except ValueError:
    print("Bắt được lỗi")
''',
             options=["Tuổi âm", "Bắt được lỗi", "-3", "Lỗi ValueError"], answer=0, verify="stdout",
             explain=r'''`return ValueError(...)` chỉ trả về một đối tượng ngoại lệ như một giá trị bình thường, không ném ra, nên `except` không chạy và `print` in thông báo của nó. Phải dùng `raise` thì ngoại lệ mới thật sự được ném.'''),
    ]),
]
