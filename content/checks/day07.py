SECTIONS = [
    dict(h="Mô-đun và import", gen=[], ask=[
        dict(id="d07-t1-01", topic="func", type="concept", level=1,
             q="Vì sao có thể `import` một tệp `.py` do chính bạn viết, giống như `import math`?",
             options=["Vì mỗi tệp `.py` là một mô-đun, tên mô-đun là tên tệp bỏ đuôi `.py`",
                      "Vì Python tự nạp sẵn mọi tệp trên máy",
                      "Vì tệp đó phải có khối `if __name__ == \"__main__\":` thì mới import được",
                      "Không thể: chỉ thư viện chuẩn mới import được"],
             answer=0,
             explain=r'''Mô-đun tự viết dùng y như mô-đun có sẵn: đặt cùng thư mục rồi `import` theo tên tệp. Khối `__main__` không phải điều kiện để import; Python cũng không tự nạp tệp nào nếu bạn không `import`.'''),
        dict(id="d07-t1-02", topic="func", type="concept", level=1,
             q="Tệp của bạn tên là `tinh_diem.py`. Ở tệp khác cùng thư mục, viết lệnh import thế nào?",
             options=["`import tinh_diem`", "`import tinh_diem.py`", "`import \"tinh_diem.py\"`", "`import Tinh_Diem`"],
             answer=0,
             explain=r'''Tên mô-đun là tên tệp **bỏ** đuôi `.py`, viết không có dấu nháy và đúng chữ hoa, chữ thường. Thêm `.py` vào lệnh import là lỗi hay gặp: Python không tìm được mô-đun nào tên như vậy.'''),
        dict(id="d07-t1-03", topic="func", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
import math
print(math.sqrt(81) + math.sqrt(4))
''',
             options=["11.0", "11", "9.0 2.0", "Lỗi NameError"], answer=0, verify="stdout",
             explain=r'''`math.sqrt` luôn trả về số thực, nên tổng `9.0 + 2.0` là `11.0`. Có `import math` và gọi qua dấu chấm nên không có `NameError`.'''),
        dict(id="d07-t1-04", topic="func", type="bug", level=2,
             q="Chạy đoạn code sau thì kết thúc thế nào?",
             code=r'''
from math import sqrt
print(sqrt(36))
print(math.sqrt(36))
''',
             options=["Lỗi NameError", "6.0\n6.0", "6.0", "6\n6"], answer=0, verify="error:NameError",
             explain=r'''Dòng 2 in `6.0`, nhưng `from math import sqrt` chỉ tạo tên `sqrt`, không tạo tên `math`. Vì vậy dòng 3 gây `NameError`; muốn dùng `math.sqrt` thì phải có `import math`.'''),
        dict(id="d07-t1-05", topic="func", type="concept", level=1,
             q="Sau `import uet_info`, dấu chấm trong `uet_info.university_name` có ý nghĩa gì?",
             options=["Lấy tên `university_name` nằm bên trong mô-đun `uet_info`",
                      "Nối chuỗi `uet_info` với chuỗi `university_name`",
                      "Gọi hàm `university_name` không cần ngoặc",
                      "Tạo biến mới tên `uet_info.university_name` trong tệp hiện tại"],
             answer=0,
             explain=r'''Với `import <mô-đun>`, mọi biến và hàm của mô-đun được truy cập bằng dấu chấm, giống `math.pi`. `university_name` ở đây là một biến chứ không phải lời gọi hàm.'''),
        dict(id="d07-t1-06", topic="func", type="concept", level=2,
             q="Lợi ích nào của mô-đun được nêu trong bài?",
             options=["Dùng lại mã có sẵn (thư viện chuẩn, thư viện bên thứ ba trên PyPI) và tổ chức dự án lớn",
                      "Làm chương trình không bao giờ có lỗi",
                      "Cho phép bỏ qua việc định nghĩa hàm",
                      "Tự động kiểm thử mọi hàm trong tệp"],
             answer=0,
             explain=r'''Mô-đun giúp chia chương trình thành nhiều tệp và dùng lại mã của người khác. Nó không tự kiểm thử hay chống lỗi; những việc đó vẫn cần `assert` và ca kiểm thử.'''),
    ]),
    dict(h="Khối if __name__ == \"__main__\"", gen=[], ask=[
        dict(id="d07-t2-01", topic="func", type="concept", level=1,
             q="Tệp `hinh_hoc.py` được **import** từ một tệp khác. Lúc đó, bên trong `hinh_hoc.py`, biến `__name__` có giá trị nào?",
             options=["hinh_hoc", "__main__", "hinh_hoc.py", "None"],
             answer=0,
             check=r'''
import importlib
with open("hinh_hoc.py", "w", encoding="utf-8") as f:
    f.write("print(__name__)\n")
importlib.invalidate_caches()
import hinh_hoc
''',
             explain=r'''Khi bị import, `__name__` là tên mô-đun (tên tệp bỏ `.py`). Chỉ khi tệp được chạy trực tiếp bằng `python hinh_hoc.py` thì `__name__` mới là `"__main__"`.'''),
        dict(id="d07-t2-02", topic="func", type="output", level=1,
             q="Lưu đoạn code sau vào tệp rồi **chạy trực tiếp** tệp đó. Chương trình in ra gì?",
             code=r'''
def nhan_doi(x):
    return x * 2

if __name__ == "__main__":
    print(nhan_doi(21))
print("hết")
''',
             options=["42\nhết", "hết", "42", "hết\n42"], answer=0, verify="stdout",
             explain=r'''Chạy trực tiếp thì `__name__` là `"__main__"` nên khối `if` chạy và in `42`. Dòng `print("hết")` nằm ngoài khối nên lúc nào cũng chạy, theo đúng thứ tự từ trên xuống.'''),
        dict(id="d07-t2-03", topic="func", type="concept", level=2,
             q="Tệp `tien_te.py` **không** có khối `if __name__ == \"__main__\":`. Chạy `main.py` thì màn hình in ra gì?",
             code=r'''
# tien_te.py
def doi_usd(vnd):
    return vnd / 25000

print(doi_usd(50000))

# main.py
import tien_te
print(tien_te.doi_usd(75000))
''',
             options=["2.0\n3.0", "3.0", "2.0", "3.0\n2.0"], answer=0,
             check=r'''
import importlib
with open("tien_te.py", "w", encoding="utf-8") as f:
    f.write("def doi_usd(vnd):\n    return vnd / 25000\n\nprint(doi_usd(50000))\n")
importlib.invalidate_caches()
import tien_te
print(tien_te.doi_usd(75000))
''',
             explain=r'''`import` chạy toàn bộ tệp `tien_te.py` một lần, nên lời gọi thử `print(doi_usd(50000))` cũng chạy và in `2.0` trước. Sau đó `main.py` mới in `3.0`.'''),
        dict(id="d07-t2-04", topic="func", type="concept", level=2,
             q="Biến `__name__` trong một tệp do đâu mà có?",
             options=["Python tự gán cho mỗi tệp khi tệp được chạy hoặc được import",
                      "Người lập trình phải tự khai báo ở đầu tệp",
                      "Chỉ có trong tệp tên là `main.py`",
                      "Do lệnh `import` tạo ra, nên tệp chạy trực tiếp không có"],
             answer=0,
             explain=r'''Python luôn đặt sẵn `__name__`: là `"__main__"` khi tệp chạy trực tiếp, là tên mô-đun khi tệp bị import. Nhờ vậy câu lệnh `if __name__ == "__main__":` phân biệt được hai cách dùng tệp.'''),
        dict(id="d07-t2-05", topic="func", type="concept", level=2,
             q="Chạy `main.py` dưới đây thì màn hình in ra gì?",
             code=r'''
# do_dai.py
def m_sang_cm(m):
    return m * 100

if __name__ == "__main__":
    print(m_sang_cm(2))
print("đã nạp do_dai")

# main.py
import do_dai
print(do_dai.m_sang_cm(3))
''',
             options=["đã nạp do_dai\n300", "200\nđã nạp do_dai\n300", "300", "300\nđã nạp do_dai"], answer=0,
             check=r'''
import importlib
with open("do_dai.py", "w", encoding="utf-8") as f:
    f.write('def m_sang_cm(m):\n    return m * 100\n\nif __name__ == "__main__":\n    print(m_sang_cm(2))\nprint("đã nạp do_dai")\n')
importlib.invalidate_caches()
import do_dai
print(do_dai.m_sang_cm(3))
''',
             explain=r'''Khi bị import, `__name__` của `do_dai.py` là `"do_dai"` nên khối `if` bị bỏ qua (không in `200`). Dòng `print` nằm ngoài khối vẫn chạy lúc import, rồi `main.py` mới in `300`.'''),
        dict(id="d07-t2-06", topic="func", type="bug", level=2,
             q="Tệp `kiem_tra.py` được tệp khác import để dùng hàm `tong`, nhưng mỗi lần import thì hai dòng chạy thử cũng in ra. Sửa thế nào là đúng?",
             code=r'''
# kiem_tra.py
def tong(a, b):
    return a + b

print(tong(2, 3))
print(tong(-1, 1))
''',
             options=["Đặt hai dòng chạy thử vào trong khối `if __name__ == \"__main__\":`",
                      "Đổi tên tệp thành `main.py`",
                      "Thêm `return` vào sau hai dòng `print`",
                      "Viết `import kiem_tra` ở cuối tệp"],
             answer=0,
             explain=r'''Lệnh nằm ngoài hàm và ngoài khối `__main__` sẽ chạy cả khi tệp bị import. Đưa chúng vào khối `if __name__ == "__main__":` thì vẫn chạy thử được khi gõ `python kiem_tra.py`.'''),
    ]),
    dict(h="Đặc tả hàm viết trong docstring", gen=[], ask=[
        dict(id="d07-t3-01", topic="func", type="concept", level=1,
             q="Khi viết đặc tả cho một hàm, slide khuyên bạn hãy tưởng tượng mình là ai?",
             options=["Người **dùng** hàm", "Người cài đặt thân hàm", "Máy tính đang chạy hàm", "Người chấm điểm bài"],
             answer=0,
             explain=r'''Đặc tả mô tả cách dùng: hàm làm gì, cần truyền gì, trả về gì. Người dùng hàm cần đúng những điều đó, còn chi tiết cài đặt thì họ không cần biết.'''),
        dict(id="d07-t3-02", topic="func", type="concept", level=1,
             q="Bạn đã viết docstring cho hàm `tien_lai`. Trong chế độ tương tác, lệnh nào hiển thị docstring đó?",
             options=["`help(tien_lai)`", "`print(tien_lai)`", "`tien_lai()`", "`import tien_lai`"],
             answer=0,
             explain=r'''`help()` hiển thị docstring của cả hàm dựng sẵn lẫn hàm tự viết. `tien_lai()` là gọi hàm (và thiếu đối số), còn `print(tien_lai)` chỉ in thông tin về đối tượng hàm.'''),
        dict(id="d07-t3-03", topic="func", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def tang(x):
    """Trả về x cộng thêm 1."""
    return x + 1

print(tang(9))
''',
             options=["10", "Trả về x cộng thêm 1.\n10", "Trả về x cộng thêm 1.", "None"], answer=0, verify="stdout",
             explain=r'''Docstring là tài liệu, không phải lệnh in: gọi hàm không làm nó hiện ra. Hàm vẫn chạy tiếp tới `return x + 1` nên in `10`.'''),
        dict(id="d07-t3-04", topic="func", type="concept", level=2,
             q="**Tiền điều kiện** (precondition) trong đặc tả là gì?",
             options=["Điều người gọi phải bảo đảm về đối số trước khi gọi hàm, ví dụ `von >= 0`",
                      "Điều hàm bảo đảm về giá trị trả về",
                      "Câu lệnh `if` đầu tiên trong thân hàm",
                      "Giá trị mặc định của tham số"],
             answer=0,
             explain=r'''Tiền điều kiện là phần việc của người gọi: hàm chỉ hứa chạy đúng khi điều kiện đó được thoả. Điều hàm hứa về kết quả nằm ở phần "Trả về" của đặc tả.'''),
        dict(id="d07-t3-05", topic="func", type="concept", level=1,
             q="Theo đặc tả dưới đây, lời gọi nào **vi phạm** tiền điều kiện?",
             code=r'''
def can_bac_hai(x):
    """
    Trả về căn bậc hai của x.
    Tham số:
        x (float): số cần lấy căn, phải >= 0.
    Trả về:
        float: căn bậc hai của x.
    """
''',
             options=["`can_bac_hai(-4)`", "`can_bac_hai(0)`", "`can_bac_hai(2.25)`", "`can_bac_hai(100)`"],
             answer=0,
             explain=r'''Tiền điều kiện là `x >= 0`, nên chỉ `-4` vi phạm. `0` vẫn hợp lệ vì điều kiện có dấu `=`; chọn `0` là đọc nhầm thành `x > 0`.'''),
        dict(id="d07-t3-06", topic="func", type="concept", level=2,
             q="Câu nào phù hợp nhất để làm docstring cho hàm `dien_tich_tron(r)`?",
             options=["Trả về diện tích hình tròn bán kính `r` (float, `r` >= 0).",
                      "Nhân `r` với `r` rồi nhân tiếp với 3.14159.",
                      "Hàm này rất quan trọng, đừng xoá.",
                      "Dùng biến tạm `s` để lưu kết quả rồi return."],
             answer=0,
             explain=r'''Đặc tả nói hàm làm gì, nhận gì (kèm tiền điều kiện), trả về gì. Hai câu kể lại từng bước tính hay biến tạm là mô tả cài đặt, người dùng hàm không cần.'''),
    ]),
    dict(h="Kiểm thử với assert", gen=[], ask=[
        dict(id="d07-t4-01", topic="func", type="concept", level=1,
             q="Trong `assert dieu_kien, \"thông báo\"`, phần thông báo hiện ra khi nào?",
             options=["Chỉ khi điều kiện sai, đi kèm `AssertionError`",
                      "Mỗi lần lệnh `assert` được chạy",
                      "Chỉ khi điều kiện đúng",
                      "Không bao giờ, nó chỉ là chú thích cho người đọc"],
             answer=0,
             explain=r'''Điều kiện đúng thì `assert` im lặng, chương trình chạy tiếp. Chỉ khi sai mới phát sinh `AssertionError` kèm thông báo, giúp biết ngay ca nào hỏng.'''),
        dict(id="d07-t4-02", topic="func", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def dien_tich(a, b):
    return a * b

assert dien_tich(3, 4) == 12
assert dien_tich(0, 9) == 0
print("OK")
''',
             options=["OK", "True\nTrue\nOK", "Lỗi AssertionError", "(không in gì)"], answer=0, verify="stdout",
             explain=r'''Cả hai điều kiện đều đúng nên hai lệnh `assert` không in gì và không dừng chương trình. Chỉ dòng `print("OK")` tạo ra output.'''),
        dict(id="d07-t4-03", topic="func", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
def trung_binh(a, b):
    return a + b / 2

assert trung_binh(4, 6) == 5, "sai công thức"
print("Qua")
''',
             options=["Lỗi AssertionError", "Qua", "sai công thức\nQua", "7.0\nQua"], answer=0, verify="error:AssertionError",
             explain=r'''Phép `/` làm trước `+`, nên hàm trả về `4 + 3.0 = 7.0`, khác 5. `assert` thất bại, dừng chương trình với thông báo `sai công thức`, và `Qua` không được in; sửa thành `(a + b) / 2`.'''),
        dict(id="d07-t4-04", topic="func", type="bug", level=1,
             q="Dòng kiểm thử `assert binh_phuong(3) = 9` sai ở đâu?",
             options=["Phải dùng `==` để so sánh; viết `=` là lỗi cú pháp",
                      "Thiếu thông báo lỗi sau dấu phẩy",
                      "Phải đặt cả biểu thức trong ngoặc: `assert(binh_phuong(3)) = 9`",
                      "`assert` chỉ được viết bên trong hàm `test_...`"],
             answer=0,
             explain=r'''`=` là phép gán, không dùng được trong điều kiện; Python báo lỗi cú pháp ngay khi đọc tệp. Thông báo sau dấu phẩy là tuỳ chọn, và `assert` viết ở đâu cũng được.'''),
        dict(id="d07-t4-05", topic="func", type="concept", level=2,
             q="Vì sao slide gom các `assert` vào hàm `test_...` rồi gọi các hàm đó trong khối `if __name__ == \"__main__\":`?",
             options=["Để nhóm các ca thử cho gọn, và để chúng không tự chạy khi tệp bị import",
                      "Vì `assert` chỉ chạy được bên trong một hàm",
                      "Để `assert` sai không còn gây lỗi",
                      "Vì Python tự gọi mọi hàm có tên bắt đầu bằng `test_`"],
             answer=0,
             explain=r'''Hàm `test_...` chỉ là cách tổ chức; phải gọi nó thì các `assert` mới chạy. Đặt lời gọi trong khối `__main__` giúp tệp import được mà không chạy kiểm thử.'''),
        dict(id="d07-t4-06", topic="func", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def so_chan(n):
    return n % 2 == 0

def test_so_chan():
    assert so_chan(4)
    assert not so_chan(7)
    print("test_so_chan: qua")

test_so_chan()
''',
             options=["test_so_chan: qua", "Lỗi AssertionError", "(không in gì)", "True\nTrue\ntest_so_chan: qua"], answer=0, verify="stdout",
             explain=r'''`so_chan(4)` là `True`; `so_chan(7)` là `False` nên `not so_chan(7)` là `True`. Hai `assert` đều qua; chọn `AssertionError` là quên chữ `not`.'''),
    ]),
    dict(h="Phát triển hướng kiểm thử (TDD)", gen=[], ask=[
        dict(id="d07-t5-01", topic="func", type="concept", level=1,
             q="Điểm cốt lõi của phát triển hướng kiểm thử (TDD) là gì?",
             options=["Viết ca kiểm thử dựa trên đặc tả **trước khi** cài đặt thân hàm",
                      "Cài đặt xong hàm rồi mới nghĩ tới kiểm thử",
                      "Chỉ kiểm thử bằng cách chạy tay và nhìn kết quả",
                      "Không cần đặc tả vì đã có kiểm thử"],
             answer=0,
             explain=r'''TDD đặt kiểm thử lên trước: đặc tả → kiểm thử → cài đặt → chạy kiểm thử → sửa. Đặc tả vẫn là bước đầu tiên, vì kiểm thử được viết dựa trên nó.'''),
        dict(id="d07-t5-02", topic="func", type="concept", level=2,
             q="Vì sao trong TDD có thể viết kiểm thử khi thân hàm còn chưa có?",
             options=["Vì đặc tả đã cho biết hàm phải trả về gì với mỗi đầu vào",
                      "Vì Python tự sinh thân hàm từ các lệnh `assert`",
                      "Vì kiểm thử không cần gọi tới hàm",
                      "Vì `assert` không bao giờ thất bại khi hàm chưa viết xong"],
             answer=0,
             explain=r'''Một ca kiểm thử chỉ cần đầu vào và kết quả mong đợi, cả hai đều lấy từ đặc tả. Lúc thân hàm chưa đúng thì kiểm thử thất bại, và đó là điều bình thường trong TDD.'''),
        dict(id="d07-t5-03", topic="func", type="concept", level=2,
             q="Bộ kiểm thử gồm `assert tong_den(0) == 0`, `assert tong_den(1) == 1`, `assert tong_den(4) == 10` (chạy theo thứ tự đó). Với bản cài đặt dưới đây, lệnh nào thất bại **đầu tiên**?",
             code=r'''
def tong_den(n):
    """Trả về 1 + 2 + ... + n, với n >= 0."""
    tong = 0
    for i in range(n):
        tong += i
    return tong
''',
             options=["`tong_den(1) == 1`", "`tong_den(0) == 0`", "`tong_den(4) == 10`", "Không lệnh nào thất bại"],
             answer=0,
             check=r'''
def tong_den(n):
    tong = 0
    for i in range(n):
        tong += i
    return tong

for n, mong in ((0, 0), (1, 1), (4, 10)):
    if tong_den(n) != mong:
        print("`tong_den(%d) == %d`" % (n, mong))
        break
''',
             explain=r'''`range(n)` dừng ở `n - 1`, nên `tong_den(1)` chỉ cộng số 0 và trả về 0. Ca `n = 0` vẫn qua nên chưa lộ lỗi; đây là lý do cần nhiều ca thử nhỏ.'''),
        dict(id="d07-t5-04", topic="func", type="output", level=2,
             q="Sau khi sửa `range(n)` thành `range(n + 1)`, chạy lại kiểm thử. Đoạn code sau in ra gì?",
             code=r'''
def tong_den(n):
    tong = 0
    for i in range(n + 1):
        tong += i
    return tong

assert tong_den(1) == 1
assert tong_den(4) == 10
print("Qua hết", tong_den(10))
''',
             options=["Qua hết 55", "Qua hết 45", "Lỗi AssertionError", "Qua hết 66"], answer=0, verify="stdout",
             explain=r'''Bây giờ vòng lặp cộng từ 0 tới `n`, nên hai `assert` đều qua và `tong_den(10)` là 55. `45` là kết quả của bản cũ dùng `range(n)`.'''),
        dict(id="d07-t5-05", topic="func", type="concept", level=1,
             q="Trong TDD, chạy kiểm thử xong mà vẫn còn ca thất bại thì làm gì tiếp?",
             options=["Chỉnh sửa cài đặt rồi chạy lại kiểm thử, lặp lại cho tới khi qua hết",
                      "Xoá các ca thất bại khỏi bộ kiểm thử",
                      "Viết lại đặc tả cho khớp với kết quả sai",
                      "Dừng lại, vì kiểm thử chỉ chạy một lần"],
             answer=0,
             explain=r'''Bước cuối của TDD là "chỉnh sửa cho đến khi qua hết các ca". Xoá ca thử hay sửa đặc tả theo kết quả sai chỉ che giấu lỗi chứ không sửa được hàm.'''),
        dict(id="d07-t5-06", topic="func", type="concept", level=2,
             q="Đặc tả: `chan_le(n)` trả về `\"chẵn\"` nếu `n` chia hết cho 2, ngược lại trả về `\"lẻ\"`. Ở bước tạo kiểm thử, nên viết gì?",
             options=['`assert chan_le(4) == "chẵn"` và `assert chan_le(7) == "lẻ"`',
                      '`assert chan_le(4)` và `assert chan_le(7)`',
                      '`print(chan_le(4))` rồi nhìn kết quả bằng mắt',
                      '`assert chan_le == "chẵn"`'],
             answer=0,
             explain=r'''Ca kiểm thử phải so kết quả thực tế với kết quả mong đợi lấy từ đặc tả. `assert chan_le(4)` chỉ kiểm tra kết quả "khác rỗng", còn thiếu `()` thì hàm không hề được gọi.'''),
    ]),
    dict(h="Chọn ca kiểm thử: hộp đen, hộp kính, quy tắc 1–2–0", gen=[], ask=[
        dict(id="d07-t6-01", topic="func", type="concept", level=1,
             q="Bạn đọc thân hàm, thấy ba nhánh `if`/`elif`/`else`, rồi chọn ca thử sao cho nhánh nào cũng chạy ít nhất một lần. Đây là kiểu kiểm thử nào?",
             options=["Hộp kính (glass box)", "Hộp đen (black box)", "Ca ngoại lai", "Truy vết bằng `print`"],
             answer=0,
             explain=r'''Hộp kính dùng cả đặc tả lẫn mã nguồn để chọn ca thử, mục tiêu là mọi nhánh đều được chạy. Hộp đen chỉ dựa vào đặc tả, không nhìn vào thân hàm.'''),
        dict(id="d07-t6-02", topic="func", type="concept", level=1,
             q="Trong quy tắc 1–2–0, chữ số **2** nghĩa là gì?",
             options=["Hai ca biên: một ca đúng tại ngưỡng, một ca ngay ngoài ngưỡng",
                      "Chạy mỗi ca kiểm thử hai lần cho chắc",
                      "Hai ca cơ bản phổ biến nhất",
                      "Hai ca với dữ liệu không hợp lệ"],
             answer=0,
             explain=r'''1 là ca cơ bản, 2 là hai ca biên, 0 là tạm bỏ qua ca ngoại lai. Hai ca biên nằm sát hai phía ngưỡng nên bắt được lỗi nhầm `<` với `<=`.'''),
        dict(id="d07-t6-03", topic="func", type="concept", level=2,
             q="Hàm `xep_loai(diem)` (điểm nguyên 0–10) trả về `\"Đạt\"` khi `diem >= 5`, ngược lại `\"Trượt\"`. Theo quy tắc 1–2–0, hai ca biên nên là gì?",
             options=["`diem = 5` và `diem = 4`", "`diem = 0` và `diem = 10`", "`diem = 5` và `diem = 5`", "`diem = 7` và `diem = 8`"],
             answer=0,
             explain=r'''Ngưỡng là 5: một ca đúng tại ngưỡng (5, phải là "Đạt") và một ca ngay ngoài ngưỡng (4, phải là "Trượt"). `0` và `10` là hai đầu miền giá trị, cách xa ngưỡng nên không bắt được lỗi `>` thay cho `>=`.'''),
        dict(id="d07-t6-04", topic="func", type="concept", level=1,
             q="Hàm `gia_ve(tuoi)` nhận tuổi từ 0 trở lên; dưới 6 tuổi được miễn phí. Ca nào là ca **ngoại lai** mà quy tắc 1–2–0 tạm bỏ qua?",
             options=["`tuoi = -3`", "`tuoi = 6`", "`tuoi = 5`", "`tuoi = 30`"],
             answer=0,
             explain=r'''Tuổi âm là dữ liệu không hợp lệ, thuộc nhóm "0 ca ngoại lai". `5` và `6` là hai ca biên quanh ngưỡng 6, còn `30` là một ca cơ bản.'''),
        dict(id="d07-t6-05", topic="func", type="bug", level=2,
             q="Hàm sau cài đặt sai so với đặc tả. Ca thử nào phát hiện được lỗi?",
             code=r'''
def du_tuoi_lai_xe(tuoi):
    """Trả về True nếu tuoi >= 18, ngược lại False."""
    return tuoi > 18
''',
             options=["`du_tuoi_lai_xe(18)`", "`du_tuoi_lai_xe(25)`", "`du_tuoi_lai_xe(10)`", "`du_tuoi_lai_xe(40)`"],
             answer=0,
             check=r'''
def du_tuoi_lai_xe(tuoi):
    return tuoi > 18

lo = []
for t in (18, 25, 10, 40):
    if du_tuoi_lai_xe(t) != (t >= 18):
        lo.append(t)
if lo == [18]:
    print("`du_tuoi_lai_xe(18)`")
''',
             explain=r'''Chỉ tại đúng ngưỡng 18 thì `>` và `>=` mới cho kết quả khác nhau: hàm trả về `False` trong khi đặc tả cần `True`. Ba ca còn lại nằm xa ngưỡng nên đều cho kết quả đúng.'''),
        dict(id="d07-t6-06", topic="func", type="concept", level=1,
             q="Ca cơ bản (happy path) trong quy tắc 1–2–0 là gì?",
             options=["Tình huống phổ biến nhất, dùng để xác minh logic cốt lõi",
                      "Ca có dữ liệu không hợp lệ",
                      "Ca nằm đúng tại ngưỡng",
                      "Ca chạy nhanh nhất"],
             answer=0,
             explain=r'''Ca cơ bản kiểm tra hàm làm đúng việc chính trong tình huống thường gặp. Ca tại ngưỡng thuộc nhóm "2 ca biên", ca không hợp lệ thuộc nhóm "0".'''),
    ]),
]
