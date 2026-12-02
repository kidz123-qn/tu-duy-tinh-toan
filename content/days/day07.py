DAY = dict(
    day=7,
    theory=[
        dict(h="Mô-đun và import", md=r'''
Hôm qua mọi hàm bạn viết đều nằm trong cùng một tệp. Khi chương trình lớn dần, hoặc khi muốn dùng
hàm do người khác viết sẵn, cần một cách chia code ra nhiều tệp. **Mô-đun** (module) là một tệp
`.py` chứa biến và hàm để tổ chức và dùng lại. **Tên mô-đun = tên tệp** (bỏ đuôi `.py`).

Lệnh `import` nạp một mô-đun vào chương trình. Có hai cách viết:

```python
import math                 # nạp cả mô-đun, truy cập bằng dấu chấm
print(math.pi)              # 3.141592653589793
print(math.sqrt(49))        # 7.0

from math import sqrt, pi   # nạp thẳng từng tên, dùng không cần tiền tố
print(sqrt(49))             # 7.0
```

| Cách viết | Tên dùng được sau đó | Cách gọi |
|---|---|---|
| `import math` | Chỉ tên `math` | `math.sqrt(49)`: dấu chấm nghĩa là "lấy `sqrt` ở **bên trong** mô-đun `math`" |
| `from math import sqrt` | Chỉ tên `sqrt` | `sqrt(49)`, không có tiền tố |

> ⚠️ Hai cách không thay cho nhau được. Sau `import math` mà gọi `sqrt(49)` thì `NameError` vì chưa
> có tên `sqrt`. Sau `from math import sqrt` mà gọi `math.sqrt(49)` cũng `NameError` vì chưa có tên `math`.

Mô-đun tự viết dùng y như vậy, vì `math` suy cho cùng cũng là code ai đó đã viết sẵn. Giả sử tệp
`uet_info.py` có:

```python
"""Thông tin UET-VNU."""
university_name = "UET - VNU"

def get_address():
    """Trả về địa chỉ của trường."""
    return "144 Xuân Thủy"
```

thì ở tệp `main.py` cùng thư mục:

```python
import uet_info

print(uet_info.university_name)   # UET - VNU
print(uet_info.get_address())     # 144 Xuân Thủy
```

Gặp `import uet_info`, Python tìm tệp `uet_info.py`, chạy nó, rồi cho bạn dùng mọi biến và hàm của
tệp đó qua tên `uet_info`.

Lợi ích: dùng lại mã có sẵn (thư viện chuẩn, thư viện bên thứ ba trên PyPI) và tổ chức dự án lớn.
'''),
        dict(h="Khối if __name__ == \"__main__\"", md=r'''
`import` không chỉ "lấy các hàm". Khi một tệp được import, Python **chạy toàn bộ tệp đó** từ trên
xuống một lần: lệnh `def` tạo ra hàm, và mọi lệnh nằm ngoài hàm (kể cả `print` hay lời gọi test)
cũng chạy theo. Vì vậy nếu cuối mô-đun có vài dòng chạy thử, tệp nào import nó cũng bị in ra những
dòng đó.

Lối thoát nằm ở biến đặc biệt `__name__` mà Python **tự tạo** cho mỗi tệp. Tệp đang được chạy trực
tiếp thì `__name__` là chuỗi `"__main__"`; tệp được import thì `__name__` là tên mô-đun.

| Cách dùng tệp | Giá trị của `__name__` | Khối `if` có chạy? |
|---|---|---|
| `python hinh_hoc.py` | `"__main__"` | Có |
| `import hinh_hoc` | `"hinh_hoc"` | Không |

Muốn phần chạy thử chỉ chạy khi tệp được chạy trực tiếp, đặt nó trong một lệnh `if` kiểm tra điều đó:

```python
# hinh_hoc.py
def dien_tich_hcn(dai, rong):
    return dai * rong

if __name__ == "__main__":
    print(dien_tich_hcn(3, 4))    # chỉ chạy khi gõ: python hinh_hoc.py
```

- Gõ `python hinh_hoc.py`: `__name__` là `"__main__"`, điều kiện đúng, chương trình in `12`.
- Tệp khác viết `import hinh_hoc`: Python vẫn chạy cả tệp và hàm `dien_tich_hcn` vẫn được tạo,
  nhưng `__name__` là `"hinh_hoc"` nên khối `if` bị bỏ qua, không in gì.

Đây chỉ là một lệnh `if` bình thường so sánh hai chuỗi, không phải cú pháp riêng. Slide Bài 7 luôn
đặt lời gọi hàm và lời gọi test trong khối này.
'''),
        dict(h="Đặc tả hàm viết trong docstring", md=r'''
Người gọi hàm cần biết hàm **làm gì** và **dùng thế nào**, không cần biết bên trong viết ra sao:
bạn dùng `round()` mà chưa từng đọc code của nó. Bản mô tả đó gọi là **đặc tả** (specification).
Nó mô tả **cách dùng** hàm, không mô tả cách cài đặt. Khi viết đặc tả, hãy tưởng tượng mình là
người dùng hàm.

Đặc tả thường viết thành **docstring**: chuỗi ba nháy kép đặt ngay dòng đầu của thân hàm. Python
lưu chuỗi này cùng với hàm, và `help(tên_hàm)` sẽ hiển thị nó.

Một đặc tả đầy đủ gồm:

1. Mục đích: hàm làm gì.
2. Tham số và kiểu, kèm **tiền điều kiện** (precondition).
3. Giá trị trả về và kiểu.
4. Tác dụng phụ (việc hàm làm ngoài chuyện trả về giá trị, như in ra màn hình) hoặc ngoại lệ, nếu có.
5. Ví dụ hoặc ca kiểm thử.

```python
def tien_lai(von, lai_suat):
    """
    Trả về số tiền lãi sau một năm.
    Tham số:
        von (float): số tiền gửi, phải >= 0.
        lai_suat (float): lãi suất năm tính theo %, phải >= 0.
    Trả về:
        float: tiền lãi. Ví dụ tien_lai(1000, 5) trả về 50.0.
    """
    return von * lai_suat / 100
```

**Tiền điều kiện** là điều **người gọi** phải bảo đảm trước khi gọi, ở đây là `von >= 0` và
`lai_suat >= 0`. Có thể coi đặc tả như một lời cam kết hai chiều: người gọi đưa đối số đúng tiền
điều kiện thì hàm trả về đúng như mô tả. Gọi `tien_lai(-1000, 5)` là vi phạm tiền điều kiện; khi đó
kết quả ra sao cũng không tính là lỗi của hàm.

Để ý cụm "tính theo %" trong docstring: nhờ nó người gọi biết phải truyền `5` chứ không phải `0.05`.
Một đặc tả tốt trả lời trước những câu hỏi kiểu đó.
'''),
        dict(h="Kiểm thử với assert", md=r'''
Ở ngày 3, kiểm thử là chạy chương trình rồi **tự nhìn** xem kết quả có đúng mong đợi không. Lệnh
`assert` để máy làm việc so sánh đó. Nó khẳng định một điều kiện phải đúng:

```text
assert <điều_kiện>, "Thông báo lỗi (tuỳ chọn)"
```

- Điều kiện **đúng**: không có gì xảy ra, không in gì, chương trình chạy tiếp.
- Điều kiện **sai**: phát sinh `AssertionError` (kèm thông báo) và chương trình dừng tại đó.

```python
def tien_lai(von, lai_suat):
    return von * lai_suat / 100

assert tien_lai(1000, 5) == 50.0
assert tien_lai(0, 5) == 0, "vốn bằng 0 thì lãi bằng 0"
print("Qua hết kiểm thử")
```

Mỗi dòng `assert` là một ca kiểm thử: bên trái `==` là **kết quả thực tế** (gọi hàm thật), bên phải
là **kết quả mong đợi** mà bạn tính tay từ đặc tả. Ở đoạn trên cả hai điều kiện đều đúng, nên hai
dòng `assert` lặng lẽ đi qua và màn hình chỉ có `Qua hết kiểm thử`. Với `assert`, im lặng nghĩa là đạt.

Giả sử ai đó viết nhầm công thức thành `von * lai_suat`. Khi đó `tien_lai(1000, 5)` là `5000`, điều
kiện `5000 == 50.0` sai, chương trình dừng ngay ở dòng `assert` đầu tiên với `AssertionError` và
các dòng phía sau không chạy.

> ⚠️ Trong `assert` phải dùng `==` để so sánh. Viết `assert f(3) = 9` là lỗi cú pháp.

Thường mỗi nhóm ca thử được gom vào một hàm `test_...` rồi gọi trong khối
`if __name__ == "__main__":`, để khi mô-đun được import thì test không tự chạy. Khi một kiểm thử
thất bại: đừng hoảng và đừng sửa bừa. Đọc kỹ thông báo lỗi, xác định **ca nào** thất bại và **vì sao**.
'''),
        dict(h="Phát triển hướng kiểm thử (TDD)", md=r'''
Thông thường ta viết hàm xong rồi mới nghĩ cách thử. **Phát triển hướng kiểm thử**, viết tắt TDD
(Test-Driven Development), làm ngược lại: viết ca kiểm thử **trước khi** viết thân hàm. Làm được
vậy vì ca kiểm thử chỉ cần biết hàm **phải trả về gì**, và điều đó đã có trong đặc tả; nó không cần
biết hàm được viết ra sao.

Quy trình trong slide gồm 5 bước:

1. Viết đặc tả.
2. Tạo kiểm thử.
3. Cài đặt hàm.
4. Chạy kiểm thử.
5. Chỉnh sửa cho đến khi qua hết các ca.

Ví dụ của slide với `fib(n)`, trong đó `fib(0) = 0`, `fib(1) = 1`, `fib(n) = fib(n-1) + fib(n-2)`.
Từ đặc tả này tính tay được `fib(2) = 1`, `fib(3) = 2`, `fib(4) = 3`, và đó chính là các ca kiểm thử:

```python
# test_fib.py
from fibonacci import fib

def test_first_two():
    assert fib(0) == 0
    assert fib(1) == 1

def test_small_numbers():
    assert fib(2) == 1
    assert fib(3) == 2
    assert fib(4) == 3

if __name__ == "__main__":
    test_first_two()
    test_small_numbers()
```

Bản đầu tiên của `fib` trong tệp `fibonacci.py` chỉ có `return 0`, vừa đủ để chương trình chạy
được. Chạy `python test_fib.py` lúc này:

1. `fib(0) == 0` đúng, đi tiếp.
2. `fib(1) == 1` sai vì hàm đang trả về 0, nên `AssertionError` xuất hiện ngay trong `test_first_two`.

Trong TDD, test thất bại ở bước này là chuyện **bình thường**: nó chỉ ra việc kế tiếp phải làm. Sửa
`fib` rồi chạy lại, cứ thế cho tới khi mọi `assert` đều qua. Nhờ vậy câu hỏi "hàm xong chưa?" luôn
có câu trả lời rõ ràng. Trang này chấm bài lập trình của bạn theo đúng cách đó.
'''),
        dict(h="Chọn ca kiểm thử: hộp đen, hộp kính, quy tắc 1–2–0", md=r'''
Viết `assert` thì dễ; phần khó là chọn **thử với dữ liệu nào**. Ngày 3 đã giới thiệu hai kiểu kiểm
thử và quy tắc 1–2–0. Giờ ta dùng chúng để viết các dòng `assert`.

| Kiểu kiểm thử | Bạn biết gì | Chọn ca thử dựa vào |
|---|---|---|
| Hộp đen (black box) | Chỉ biết đặc tả | Đặc tả |
| Hộp kính (glass box) | Biết cả mã nguồn | Đặc tả và mã nguồn: mọi nhánh `if`/`elif`/`else` đều phải được chạy |

TDD viết test khi chưa có thân hàm nên đó là kiểm thử hộp đen.

**Quy tắc 1–2–0** giúp chọn nhanh mà vẫn bắt được lỗi ở ngưỡng:

- **1 ca cơ bản** (happy path): tình huống phổ biến nhất, xác minh logic cốt lõi.
- **2 ca biên**: một ca đúng tại ngưỡng, một ca ngay ngoài ngưỡng.
- **0 ca ngoại lai**: tạm bỏ qua dữ liệu hiếm hoặc không hợp lệ, bổ sung sau nếu cần.

Ví dụ hàm tính phí vận chuyển theo số kg nguyên: tới 3 kg phí 20000 đồng, mỗi kg vượt thêm 5000
đồng. Ngưỡng là 3 kg, nên ca cơ bản là 2 kg, hai ca biên là 3 kg (tại ngưỡng) và 4 kg (ngay ngoài
ngưỡng):

```python
def phi_van_chuyen(kg):
    if kg <= 3:
        return 20000
    return 20000 + (kg - 3) * 5000

assert phi_van_chuyen(2) == 20000     # 1 ca cơ bản
assert phi_van_chuyen(3) == 20000     # biên: đúng tại ngưỡng
assert phi_van_chuyen(4) == 25000     # biên: ngay ngoài ngưỡng
```

Giả sử điều kiện bị viết nhầm thành `kg <= 4`. Ca 2 kg và 3 kg vẫn qua, chỉ ca 4 kg làm lộ lỗi (hàm
trả về 20000 thay vì 25000). Lỗi ở rẽ nhánh thường nằm sát ngưỡng, nên ca thử cũng phải nằm sát ngưỡng.

> ⚠️ Nhầm `>=` với `>` (hoặc `<=` với `<`) chỉ cho kết quả khác ở **đúng một giá trị**: giá trị tại
> ngưỡng. Không thử đúng giá trị đó thì không bao giờ thấy lỗi.
'''),
    ],
    pitfalls=[
        r'''Viết `import math` rồi gọi `sqrt(25)` sẽ gây `NameError`. Phải gọi `math.sqrt(25)`, hoặc nạp bằng `from math import sqrt`.''',
        r'''Tên mô-đun không có đuôi `.py`: viết `import uet_info`, không viết `import uet_info.py`.''',
        r'''Lệnh nằm ngoài hàm và ngoài khối `if __name__ == "__main__":` sẽ chạy cả khi tệp được import.''',
        r'''Docstring mô tả **cách dùng** (làm gì, nhận gì, trả về gì), không kể lại từng dòng cài đặt, và phải là câu lệnh đầu tiên của thân hàm.''',
        r'''`assert` sai thì chương trình dừng ngay với `AssertionError`; các `assert` phía sau không được chạy nên chưa biết đúng hay sai.''',
        r'''Trong `assert` phải dùng `==` để so sánh: `assert fib(2) == 1`. Viết `=` là lỗi cú pháp.''',
        r'''Chỉ thử các ca "đẹp" là chưa đủ: lỗi hay nằm ở ngưỡng (`<` nhầm với `<=`) và ở dữ liệu rỗng. Luôn có ca tại ngưỡng và ngay ngoài ngưỡng.''',
    ],
    quiz=[
        dict(id="d07-q01", topic="func", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
import math
print(math.sqrt(25), math.pi > 3)
''',
             options=["5.0 True", "5 True", "5.0 3.14", "Lỗi NameError"], answer=0, verify="stdout",
             explain=r'''`math.sqrt` luôn trả về `float` nên in `5.0`, không phải `5`. `math.pi > 3` là một phép so sánh, cho `True`.'''),
        dict(id="d07-q02", topic="func", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
import math
print(sqrt(16))
''',
             options=["Lỗi NameError", "In ra: 4.0", "In ra: 4", "Lỗi ImportError"], answer=0,
             verify="error:NameError",
             explain=r'''`import math` chỉ tạo ra tên `math`. Tên `sqrt` chưa được định nghĩa nên Python ném `NameError`. Sửa: `math.sqrt(16)` hoặc `from math import sqrt`.'''),
        dict(id="d07-q03", topic="func", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
from math import sqrt, floor
print(floor(sqrt(20)))
''',
             options=["4", "4.0", "5", "4.47"], answer=0, verify="stdout",
             explain=r'''`from math import sqrt, floor` cho phép gọi thẳng hai hàm. `sqrt(20)` khoảng `4.47`, `floor` làm tròn xuống và trả về số nguyên `4`.'''),
        dict(id="d07-q04", topic="func", type="concept",
             q="Tệp `uet_info.py` định nghĩa hàm `get_address()`. Trong tệp `main.py` cùng thư mục, cách dùng nào **đúng**?",
             options=["`import uet_info` rồi gọi `uet_info.get_address()`",
                      "`import uet_info.py` rồi gọi `get_address()`",
                      "`import get_address` rồi gọi `get_address()`",
                      "`import uet_info` rồi gọi `get_address()`"], answer=0,
             explain=r'''Tên mô-đun là tên tệp bỏ đuôi `.py`, và sau `import uet_info` phải truy cập bằng dấu chấm: `uet_info.get_address()`. Muốn gọi thẳng `get_address()` thì phải viết `from uet_info import get_address`.'''),
        dict(id="d07-q05", topic="func", type="output",
             q="Lưu đoạn code sau vào tệp `loi_chao.py` rồi chạy `python loi_chao.py`. Chương trình in ra gì?",
             code=r'''
def chao():
    return "Xin chào"

print(__name__)
if __name__ == "__main__":
    print(chao())
''',
             options=["__main__\nXin chào", "__main__", "loi_chao\nXin chào", "Xin chào"],
             answer=0, verify="stdout",
             explain=r'''Khi tệp được chạy trực tiếp, `__name__` có giá trị `"__main__"`, nên dòng `print(__name__)` in `__main__` và khối `if` cũng được chạy.'''),
        dict(id="d07-q06", topic="func", type="concept",
             q="Vẫn tệp `loi_chao.py` ở câu trước. Một tệp khác chỉ có đúng một dòng `import loi_chao`. Chạy tệp đó thì màn hình in ra gì?",
             code=r'''
# loi_chao.py
def chao():
    return "Xin chào"

print(__name__)
if __name__ == "__main__":
    print(chao())
''',
             options=["loi_chao", "__main__\nXin chào", "loi_chao\nXin chào", "(không in gì)"], answer=0,
             check=r'''
import importlib
with open("loi_chao.py", "w", encoding="utf-8") as f:
    f.write('def chao():\n    return "Xin chào"\n\nprint(__name__)\nif __name__ == "__main__":\n    print(chao())\n')
importlib.invalidate_caches()
import loi_chao
''',
             explain=r'''Import chạy toàn bộ tệp một lần, nên `print(__name__)` vẫn chạy và in tên mô-đun `loi_chao`. Lúc này `__name__` khác `"__main__"` nên khối `if` bị bỏ qua.'''),
        dict(id="d07-q07", topic="func", type="concept",
             q="Thành phần nào sau đây **không** thuộc đặc tả (specification) của một hàm?",
             options=["Tên các biến cục bộ dùng bên trong thân hàm",
                      "Mục đích của hàm",
                      "Tham số, kiểu của tham số và tiền điều kiện",
                      "Giá trị trả về và kiểu của nó"], answer=0,
             explain=r'''Đặc tả mô tả cách dùng, không mô tả cách cài đặt. Biến cục bộ là chi tiết cài đặt, người gọi hàm không cần biết. Ba phương án còn lại đều nằm trong danh sách của slide.'''),
        dict(id="d07-q08", topic="func", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 10
assert x > 0, "x phải dương"
print("Tiếp tục")
''',
             options=["Tiếp tục", "x phải dương", "x phải dương\nTiếp tục", "Lỗi AssertionError"],
             answer=0, verify="stdout",
             explain=r'''Điều kiện `x > 0` đúng nên `assert` không làm gì cả, kể cả không in thông báo. Chương trình chạy tiếp và in `Tiếp tục`.'''),
        dict(id="d07-q09", topic="func", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
x = -1
assert x > 0, "x phải dương"
print("Tiếp tục")
''',
             options=["Lỗi AssertionError", "In ra: Tiếp tục", "In ra: x phải dương, rồi Tiếp tục", "Lỗi ValueError"],
             answer=0, verify="error:AssertionError",
             explain=r'''Điều kiện sai nên `assert` phát sinh `AssertionError` kèm thông báo `x phải dương`. Chương trình dừng ngay, dòng `print` phía sau không chạy.'''),
        dict(id="d07-q10", topic="func", type="output",
             q="Chạy đoạn code sau. Những chữ cái nào được in ra **trước khi** chương trình dừng vì `AssertionError`?",
             code=r'''
def gap_doi(n):
    return n + n

print("A")
assert gap_doi(3) == 6
print("B")
assert gap_doi("ab") == "abab"
print("C")
assert gap_doi(0) == 1
print("D")
''',
             options=["A B C", "A B", "A", "A B C D"], answer=0,
             check=r'''
def gap_doi(n):
    return n + n

out = []
try:
    out.append("A")
    assert gap_doi(3) == 6
    out.append("B")
    assert gap_doi("ab") == "abab"
    out.append("C")
    assert gap_doi(0) == 1
    out.append("D")
except AssertionError:
    pass
print(" ".join(out))
''',
             explain=r'''Hai `assert` đầu đều đúng (`3 + 3 == 6`, `"ab" + "ab" == "abab"`) nên A, B, C được in. `gap_doi(0)` là `0`, khác `1`, nên `assert` thứ ba thất bại và D không được in.'''),
        dict(id="d07-q11", topic="func", type="concept",
             q="Thứ tự đúng của các bước phát triển hướng kiểm thử (TDD) trong slide là gì?",
             options=["Viết đặc tả → tạo kiểm thử → cài đặt hàm → chạy kiểm thử → chỉnh sửa đến khi qua hết",
                      "Cài đặt hàm → viết đặc tả → tạo kiểm thử → chạy kiểm thử → chỉnh sửa",
                      "Tạo kiểm thử → cài đặt hàm → viết đặc tả → chạy kiểm thử → chỉnh sửa",
                      "Viết đặc tả → cài đặt hàm → chạy thử bằng tay → tạo kiểm thử nếu còn thời gian"],
             answer=0,
             explain=r'''Điểm cốt lõi của TDD: có đặc tả thì viết ca kiểm thử **trước**, sau đó mới cài đặt, rồi chạy test và chỉnh sửa cho tới khi mọi ca đều qua.'''),
        dict(id="d07-q12", topic="func", type="concept",
             q="Bản đầu tiên của `fib` trong slide như dưới đây. Chạy `test_fib.py` thì lệnh `assert` nào thất bại **đầu tiên**?",
             code=r'''
# fibonacci.py
def fib(n):
    return 0

# test_fib.py (rút gọn)
def test_first_two():
    assert fib(0) == 0
    assert fib(1) == 1

def test_small_numbers():
    assert fib(2) == 1
    assert fib(3) == 2

test_first_two()
test_small_numbers()
''',
             options=["`assert fib(1) == 1`", "`assert fib(0) == 0`", "`assert fib(2) == 1`", "`assert fib(3) == 2`"],
             answer=0,
             explain=r'''`fib(0)` trả về `0` nên `assert` đầu tiên vẫn qua. `fib(1)` cũng trả về `0`, khác `1`, nên chương trình dừng ở `assert fib(1) == 1`; các `assert` sau đó chưa kịp chạy.'''),
        dict(id="d07-q13", topic="func", type="concept",
             q="Hàm `phi_van_chuyen(kg)` (với `kg` là số nguyên dương): đơn tới 3 kg phí 20000 đồng, mỗi kg vượt quá 3 kg tính thêm 5000 đồng. Theo quy tắc 1–2–0, bộ ca thử nào hợp lý nhất?",
             options=["kg = 2, kg = 3, kg = 4", "kg = 1, kg = 2, kg = 2", "kg = 10, kg = 20, kg = 30", "kg = -5, kg = 0, kg = 1000000"],
             answer=0,
             explain=r'''Cần 1 ca cơ bản (2 kg) và 2 ca biên: đúng tại ngưỡng (3 kg) và ngay ngoài ngưỡng (4 kg). Các bộ còn lại hoặc chỉ nằm một phía của ngưỡng, hoặc toàn dữ liệu ngoại lai mà quy tắc tạm bỏ qua.'''),
        dict(id="d07-q14", topic="func", type="concept",
             q="Hàm `xep_loai(diem)` do bạn khác viết. Bạn chỉ được đọc docstring, không được xem thân hàm, rồi viết ca kiểm thử cho nó. Đây là kiểu kiểm thử nào?",
             options=["Hộp đen (black box)", "Hộp kính (glass box)", "Truy vết (trace)", "Theo dõi (watch)"], answer=0,
             explain=r'''Hộp đen: không biết nội dung hàm, tạo ca thử chỉ dựa vào đặc tả. Hộp kính thì biết cả mã nguồn. Truy vết và theo dõi là kỹ thuật gỡ lỗi bằng `print`, không phải kiểu kiểm thử.'''),
        dict(id="d07-q15", topic="func", type="concept",
             q="Theo kiểm thử hộp kính, cần **ít nhất** bao nhiêu ca thử để mọi nhánh của hàm sau đều được chạy?",
             code=r'''
def phan_loai(n):
    if n < 0:
        return "âm"
    elif n == 0:
        return "không"
    elif n % 2 == 0:
        return "dương chẵn"
    else:
        return "dương lẻ"
''',
             options=["4", "3", "2", "1"], answer=0,
             explain=r'''Chuỗi `if`–`elif`–`elif`–`else` có 4 nhánh và mỗi lần gọi chỉ đi qua đúng một nhánh, nên cần 4 ca, ví dụ `-5`, `0`, `8`, `7`.'''),
        dict(id="d07-q16", topic="func", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
import math
from math import pi

r = 2
print(round(pi * r ** 2, 2), round(math.pi, 3))
''',
             options=["12.57 3.142", "12.56 3.141", "39.48 3.142", "Lỗi NameError"], answer=0, verify="stdout",
             explain=r'''Cả hai cách import dùng được cùng lúc: `pi` và `math.pi` là một giá trị. `pi * r ** 2` tính lũy thừa trước: `3.14159... * 4 = 12.566...`, làm tròn thành `12.57`; `round(math.pi, 3)` là `3.142`.'''),
    ],
    exercises=[
        dict(id="d07-e01", topic="func", level=1, mode="function",
             title="Hoàn thiện fib(n) cho qua hết kiểm thử",
             recap=r'''
**Phát triển hướng kiểm thử (TDD)**: viết đặc tả → tạo kiểm thử → cài đặt hàm → chạy kiểm thử →
chỉnh sửa cho tới khi qua hết. Có đặc tả là viết được ca kiểm thử trước, thân hàm có thể để trống.

`assert <điều_kiện>`: điều kiện đúng thì chương trình chạy tiếp, sai thì phát sinh `AssertionError`.
Khi kiểm thử thất bại: đừng sửa bừa, hãy đọc kỹ ca nào thất bại và vì sao.
''',
             example=r'''
Một dãy số khác, cũng viết test trước rồi mới cài đặt: `a(0) = 1`, `a(n) = 2 * a(n-1) + 1`.

```python
def day_so(n):
    """Trả về số hạng thứ n của dãy a(0) = 1, a(n) = 2 * a(n-1) + 1."""
    a = 1                    # số hạng thứ 0
    for i in range(n):       # lặp n lần, mỗi lần tiến một số hạng
        a = 2 * a + 1
    return a

assert day_so(0) == 1
assert day_so(1) == 3
assert day_so(3) == 15
```

Dãy này chỉ cần nhớ **một** số hạng liền trước. Dãy Fibonacci cần nhớ **hai** số hạng liền trước
và cập nhật cả hai ở mỗi vòng lặp.
''',
             statement=r'''
Đây chính là "Nhiệm vụ" ở cuối slide Bài 7. Đặc tả và bản đầu tiên của `fib(n)` đã có sẵn (luôn
trả về `0`). Hãy cài đặt lại thân hàm để vượt qua mọi ca kiểm thử của `test_fib.py`:

```python
assert fib(0) == 0
assert fib(1) == 1
assert fib(2) == 1
assert fib(3) == 2
assert fib(4) == 3
assert fib(10) == 55
```

Dãy Fibonacci: `fib(0) = 0`, `fib(1) = 1`, `fib(n) = fib(n-1) + fib(n-2)`.

Yêu cầu: dùng **vòng lặp** (chưa dùng đệ quy), không sửa tên hàm và tham số.
''',
             starter=r'''
def fib(n):
    """
    Trả về số Fibonacci thứ n.
    Tham số:
        n (int): vị trí trong dãy Fibonacci, n >= 0.
    Trả về:
        int: số Fibonacci thứ n (fib(0) = 0, fib(1) = 1).
    """
    return 0
''',
             solution=r'''
def fib(n):
    """
    Trả về số Fibonacci thứ n.
    Tham số:
        n (int): vị trí trong dãy Fibonacci, n >= 0.
    Trả về:
        int: số Fibonacci thứ n (fib(0) = 0, fib(1) = 1).
    """
    truoc = 0      # fib(0)
    sau = 1        # fib(1)
    for i in range(n):
        tam = truoc + sau      # số kế tiếp trong dãy
        truoc = sau
        sau = tam
    return truoc               # sau n bước, truoc chính là fib(n)
''',
             hints=[r'''Giữ hai biến là hai số liên tiếp của dãy, ban đầu là `0` và `1`.''',
                    r'''Mỗi vòng lặp "trượt" cặp số đi một bước: số mới bằng tổng hai số cũ. Cần một biến tạm để không làm mất giá trị cũ.''',
                    r'''Lặp đúng `n` lần bằng `range(n)`, sau đó biến đứng trước chính là `fib(n)`. Thử bằng tay với `n = 0` và `n = 1` để chắc ca biên đúng.'''],
             tests=[dict(call="fib(0)", expect="0"),
                    dict(call="fib(1)", expect="1"),
                    dict(call="fib(2)", expect="1"),
                    dict(call="fib(3)", expect="2"),
                    dict(call="fib(4)", expect="3"),
                    dict(call="fib(10)", expect="55"),
                    dict(call="fib(30)", expect="832040")]),
        dict(id="d07-e02", topic="func", level=2, mode="function",
             title="Sửa lỗi: mọi số đều dương?",
             recap=r'''
Đặc tả mô tả hàm **phải làm gì**; kiểm thử so kết quả thực tế với kết quả mong đợi để phát hiện
chỗ cài đặt làm khác đặc tả. Khi một ca trượt, hãy truy vết: chạy tay từng dòng với đúng dữ liệu
của ca đó.

Một lỗi kinh điển là đặt `return` sai mức thụt lề trong vòng lặp: hàm kết thúc ngay ở **lần lặp đầu
tiên** nên các phần tử phía sau không bao giờ được xét.
''',
             example=r'''
Hàm kiểm tra "có **ít nhất một** số âm". Bản lỗi và bản đúng chỉ khác mức thụt lề của một dòng:

```python
def co_so_am_loi(ds):
    for x in ds:
        if x < 0:
            return True
        return False        # LỖI: nằm trong vòng lặp, chạy ngay ở phần tử đầu

def co_so_am(ds):
    for x in ds:
        if x < 0:
            return True     # gặp một số âm là đủ để kết luận
    return False            # chỉ kết luận "không có" sau khi xem hết

print(co_so_am_loi([3, -1]), co_so_am([3, -1]))    # False True
```

Truy vết bản lỗi với `[3, -1]`: `x = 3` không âm nên đi tới `return False` và hàm kết thúc, chưa
hề xét `-1`.
''',
             statement=r'''
Hàm `tat_ca_duong(ds)` dưới đây có đặc tả rõ ràng nhưng **cài đặt sai**. Hãy đọc đặc tả, bấm
*Chấm bài* để xem ca nào trượt, tìm nguyên nhân rồi sửa thân hàm.

Đặc tả: trả về `True` nếu **mọi** số trong list `ds` đều dương (lớn hơn 0), ngược lại trả về
`False`. List rỗng trả về `True`.

Ví dụ: `tat_ca_duong([1, 2, 3])` là `True`, `tat_ca_duong([1, -2, 3])` là `False`.

Gợi ý cách làm việc: với ca bị trượt, hãy tự chạy tay từng dòng xem hàm `return` ở lần lặp nào.
''',
             starter=r'''
def tat_ca_duong(ds):
    """Trả về True nếu mọi số trong ds đều dương (> 0), ngược lại False.

    Tham số:
        ds (list): danh sách số (int hoặc float), có thể rỗng.
    Trả về:
        bool: True nếu không có phần tử nào <= 0. List rỗng trả về True.
    """
    for x in ds:
        if x > 0:
            return True
        else:
            return False
''',
             solution=r'''
def tat_ca_duong(ds):
    """Trả về True nếu mọi số trong ds đều dương (> 0), ngược lại False.

    Tham số:
        ds (list): danh sách số (int hoặc float), có thể rỗng.
    Trả về:
        bool: True nếu không có phần tử nào <= 0. List rỗng trả về True.
    """
    for x in ds:
        if x <= 0:
            return False       # gặp một số không dương là đủ để kết luận
    return True                # chỉ kết luận True sau khi đã xem hết list
''',
             hints=[r'''Bản gốc `return` ngay ở phần tử đầu tiên, nên các phần tử phía sau không bao giờ được xét.''',
                    r'''Chỉ một số không dương là đủ kết luận `False`; nhưng muốn kết luận `True` thì phải xem **hết** list.''',
                    r'''Đặt `return True` **sau** vòng lặp (cùng mức thụt lề với `for`). Khi đó list rỗng cũng tự động trả về `True`.'''],
             tests=[dict(call="tat_ca_duong([1, 2, 3])", expect="True"),
                    dict(call="tat_ca_duong([1, -2, 3])", expect="False"),
                    dict(call="tat_ca_duong([])", expect="True"),
                    dict(call="tat_ca_duong([-1, 2])", expect="False"),
                    dict(call="tat_ca_duong([3, 0])", expect="False"),
                    dict(call="tat_ca_duong([5])", expect="True"),
                    dict(call="tat_ca_duong([2.5, 4, -0.1])", expect="False")]),
        dict(id="d07-e03", topic="func", level=3, mode="stdin",
             title="Bán vé tham quan",
             recap=r'''
Chuỗi `if – elif – else` kiểm tra các điều kiện theo thứ tự và chỉ chạy **một** nhánh; viết các
ngưỡng tăng dần thì mỗi nhánh không cần lặp lại điều kiện của nhánh trước. Đặt chuỗi này trong một
hàm có `return` để dùng lại cho từng phần tử.

Phần chương trình chính: đọc dữ liệu, gọi hàm cho từng giá trị, cộng dồn bằng mẫu tích luỹ, rồi in.
Khi thiết kế ca thử, nhớ thử ngay **tại ngưỡng** của mỗi nhánh.
''',
             example=r'''
Tính tổng phí gửi xe của nhiều lượt gửi, phí tính theo số giờ:

```python
def phi_gui_xe(gio):
    """Trả về phí gửi xe (đồng) theo số giờ gửi."""
    if gio <= 2:
        return 5000
    elif gio <= 8:
        return 10000
    else:
        return 20000


ds_gio = input().split()          # ví dụ nhập: 1 5 12
tong = 0
for chu in ds_gio:
    tong += phi_gui_xe(int(chu))  # ép kiểu từng phần tử rồi gọi hàm
print(tong)                       # 35000
```

Bài dưới đây có bốn mức giá và cần thêm hai phép thống kê từ cùng một vòng lặp.
''',
             statement=r'''
Một khu tham quan bán vé theo tuổi:

| Tuổi | Giá vé (đồng) |
|---|---|
| Dưới 6 | 0 (miễn phí) |
| Từ 6 đến 17 | 30000 |
| Từ 18 đến 59 | 60000 |
| Từ 60 trở lên | 40000 |

**Input:** dòng 1 là số khách `n` (`n` ≥ 1). Dòng 2 gồm `n` số nguyên không âm là tuổi của từng
khách, cách nhau một dấu cách.

**Output:** 3 dòng:

1. Tổng tiền vé của cả đoàn.
2. Số khách được miễn phí.
3. Giá vé trung bình mỗi khách, làm tròn 1 chữ số thập phân.

Ví dụ, với input

```text
5
4 10 25 70 17
```

chương trình in ra

```text
160000
1
32000.0
```

Yêu cầu: viết hàm `gia_ve(tuoi)` trả về giá vé của một khách rồi dùng hàm đó trong chương trình
chính. Đọc dữ liệu bằng `input()` **không kèm lời nhắc**.
''',
             starter=r'''
def gia_ve(tuoi):
    """Trả về giá vé (đồng) theo tuổi của khách.

    Tham số:
        tuoi (int): tuổi của khách, >= 0.
    """
    # Viết code của bạn ở đây
    pass


n = int(input())
ds_tuoi = input().split()    # danh sách chuỗi, nhớ ép từng phần tử sang int

# Viết phần còn lại ở đây
''',
             solution=r'''
def gia_ve(tuoi):
    """Trả về giá vé (đồng) theo tuổi của khách.

    Tham số:
        tuoi (int): tuổi của khách, >= 0.
    """
    if tuoi < 6:
        return 0
    elif tuoi < 18:
        return 30000
    elif tuoi < 60:
        return 60000
    else:
        return 40000


n = int(input())
ds_tuoi = input().split()    # danh sách chuỗi, nhớ ép từng phần tử sang int

tong = 0
mien_phi = 0
for chu in ds_tuoi:
    gia = gia_ve(int(chu))
    tong += gia
    if gia == 0:
        mien_phi += 1

print(tong)
print(mien_phi)
print(f"{tong / n:.1f}")
''',
             hints=[r'''Phân rã: (1) hàm `gia_ve` chỉ lo một khách; (2) chương trình chính duyệt danh sách tuổi và tích luỹ.''',
                    r'''Trong `gia_ve`, dùng chuỗi `if`–`elif`–`else` với các ngưỡng 6, 18, 60. Kiểm tra kỹ các ca biên: 5, 6, 17, 18, 59, 60.''',
                    r'''Cần hai biến tích luỹ: tổng tiền và số khách miễn phí. Dòng cuối in bằng `f"{tong / n:.1f}"`.'''],
             tests=[dict(stdin="5\n4 10 25 70 17\n", stdout="160000\n1\n32000.0\n"),
                    dict(stdin="1\n5\n", stdout="0\n1\n0.0\n"),
                    dict(stdin="3\n6 18 60\n", stdout="130000\n0\n43333.3\n"),
                    dict(stdin="4\n5 17 59 61\n", stdout="130000\n1\n32500.0\n"),
                    dict(stdin="2\n30 40\n", stdout="120000\n0\n60000.0\n"),
                    dict(stdin="6\n1 2 3 4 5 0\n", stdout="0\n6\n0.0\n")]),
    ],
)
