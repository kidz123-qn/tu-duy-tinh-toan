DAY = dict(
    day=24,
    theory=[
        dict(h="Assertion: bắt lỗi của lập trình viên càng sớm càng tốt", md=r'''
Một **assertion** (lời khẳng định) là một dòng code nói rằng: "tới chỗ này, điều kiện sau chắc chắn
phải đúng; nếu nó sai thì chương trình đang có bug, hãy dừng lại ngay".

```python
assert <điều_kiện>, "Thông báo lỗi (tuỳ chọn)"
```

Điều kiện đúng thì chương trình chạy tiếp như không có gì; điều kiện sai thì Python ném
`AssertionError` kèm thông báo. Chuỗi thông báo sau dấu phẩy chỉ được dùng tới khi điều kiện sai.

Assertion là công cụ để phát hiện **lỗi của lập trình viên** trong quá trình phát triển. Xét hàm sau:

```python
def greet(name):
    print("Hello," + name)

for n in ["Roy", 6]:
    greet(n)          # lần thứ hai: TypeError vì "Hello," + 6
```

Hàm `greet` chỉ làm đúng khi `name` là chuỗi. Một điều kiện mà **nơi gọi phải bảo đảm** trước khi gọi
hàm như vậy được gọi là **tiền điều kiện** (precondition). Lời gọi `greet(6)` vi phạm tiền điều
kiện: người sai là người gọi hàm, không phải hàm.

Thông báo `TypeError` chỉ nói về phép cộng, không nói rõ ý định của người viết hàm. Lỗi lại nổ ra ở
sâu trong thân hàm, nên chương trình càng lớn thì càng khó lần ngược về lời gọi sai. Dùng `assert`
để kiểm tra tiền điều kiện ngay đầu hàm:

```python
def greet(name):
    assert isinstance(name, str), \
        "name must be a string but " + str(name) + " is not"
    print("Hello," + name)
```

Dấu `\` ở cuối dòng chỉ để ngắt một lệnh dài thành hai dòng. Giờ lời gọi `greet(6)` dừng ngay với
`AssertionError: name must be a string but 6 is not`. Lỗi lộ ra **sớm**, ngay ở cửa vào của hàm, và
thông báo nói thẳng điều gì bị vi phạm.
'''),
        dict(h="Assertion cũng là ngoại lệ", md=r'''
Lệnh `assert` thực chất là cách viết gọn của một lệnh `if` kèm `raise`:

```python
if not điều_kiện:
    raise AssertionError(thông_báo)
```

Từ đó suy ra:

- `AssertionError` là **một loại ngoại lệ**; `assert` là cách viết gọn để ném nó. Vì vậy nó cũng
  lan truyền theo call stack và bắt được bằng `except AssertionError`.
- Có thể **tắt** mọi assertion khi chạy bằng `python -O script.py` (chữ O hoa, viết tắt của
  optimize; slide ghi nhầm thành `Python -0`). Khi đó Python bỏ qua mọi dòng `assert`, coi như chúng
  không có trong tệp.
- Dùng assertion để **phát hiện sai**, không phải để "bảo đảm đúng". Vì có thể bị tắt, đừng giao cho
  `assert` việc mà chương trình bắt buộc phải kiểm tra, như dữ liệu người dùng nhập.

| | `assert` | `raise` |
|---|---|---|
| Dùng cho | Lỗi của lập trình viên: vi phạm tiền điều kiện, giả định sai | Đầu vào không hợp lệ hoặc lỗi logic cần báo có chủ đích |
| Ném ra | Luôn là `AssertionError` | Loại do bạn chọn: `ValueError`, `TypeError`... |
| Có thể bị tắt | Có, bằng `python -O` | Không |

Cách chọn: nếu điều kiện sai có nghĩa là **code có bug** (ai đó gọi hàm sai cách) thì dùng `assert`.
Nếu điều kiện có thể sai ngay cả khi code hoàn toàn đúng (người dùng gõ chữ thay cho số) thì dùng
`raise`.

Assertion cũng là nền của kiểm thử: `assert fib(10) == 55` (Bài 7).
'''),
        dict(h="Bug, debugging và cách tư duy", md=r'''
- **Bug**: sai sót khiến chương trình có hành vi bất ngờ; thường do logic sai, triển khai sai, giả định sai.
- **Debugging** (gỡ lỗi): quá trình **xác định, cô lập và sửa** bug. "Cô lập" là thu hẹp dần vùng
  nghi ngờ cho tới khi chỉ còn vài dòng.

Đừng hỏi "Vì sao code của tôi không làm điều tôi muốn?". Hãy hỏi: **"Code của tôi đang làm gì?"**
Câu hỏi đầu chỉ dẫn tới việc nhìn code rồi đoán. Câu hỏi sau thì trả lời được bằng quan sát: máy
tính luôn làm đúng những gì code viết, nên bug nằm ở chỗ điều code **thực sự làm** khác với điều
bạn **tưởng** nó làm.

Quy trình gỡ lỗi (Bài 4):

1. **Tái hiện lỗi**: tìm đầu vào nhỏ nhất làm lộ lỗi. List 3 phần tử thì tính tay được, list 1000
   phần tử thì không.
2. **Đặt giả thuyết** về chỗ sai, càng cụ thể càng tốt.
3. **Thử nhanh** để kiểm chứng giả thuyết (in giá trị, chạy từng bước). Giả thuyết sai thì quay lại
   bước 2 với thông tin vừa có.
4. **Sửa**.
5. **Thêm test** để lỗi đó không quay lại.

Ví dụ: `lon_nhat([3, 9, 5])` trả về 5 thay vì 9. Giả thuyết: hàm luôn lấy phần tử cuối. Thử nhanh:
gọi `lon_nhat([9, 3])`; nếu ra 3 thì giả thuyết đúng, và chỗ cần xem là lệnh gán trong vòng lặp.

Có hai cách quan sát chương trình: bước qua từng dòng (vẽ sơ đồ thực thi hoặc dùng Python Tutor),
và in thông tin quan trọng bằng `print`/`logging` (giá trị biến trung gian, đầu vào và đầu ra của hàm).
'''),
        dict(h="Truy vết, theo dõi và repr()", md=r'''
Hai kiểu `print` gỡ lỗi đã gặp ở bài rẽ nhánh:

- **Truy vết (trace)**: `print` đặt ở **đầu một khối** để biết khối đó có chạy hay không.
- **Theo dõi (watch)**: `print` đặt **sau lệnh gán** để xem biến đang mang giá trị gì.

Khi theo dõi, `print` thường giấu mất chi tiết quan trọng: số và chuỗi chứa chữ số hiện ra giống hệt
nhau, khoảng trắng thừa thì không nhìn thấy. Mẹo của slide: in bằng `repr()` để thấy giá trị ở "dạng
lập trình viên". `repr()` trả về biểu diễn chuỗi chuẩn của một giá trị, tức là cách bạn gõ giá trị
đó trong code: có dấu nháy, thấy rõ khoảng trắng và ký tự đặc biệt.

| `x` | `print(x)` hiện | `print(repr(x))` hiện |
|---|---|---|
| `12` | `12` | `12` |
| `"12"` | `12` | `'12'` |
| `"An "` | `An` (dấu cách cuối vô hình) | `'An '` |

```python
def last_name_first(full_name):
    print('DEBUG: full_name = ' + repr(full_name))        # WATCH
    space_index = full_name.index(' ')
    print('DEBUG: space_index = ' + repr(space_index))    # WATCH
    first = full_name[:space_index]
    last = full_name[space_index + 1:]
    print('DEBUG: first = ' + repr(first) + ', last = ' + repr(last))
    return last + ", " + first

last_name_first("Toni  Morrison")      # lỡ gõ hai dấu cách
```

```text
DEBUG: full_name = 'Toni  Morrison'
DEBUG: space_index = 4
DEBUG: first = 'Toni', last = ' Morrison'
```

Đọc từng dòng: dòng 1 cho thấy đầu vào có **hai** dấu cách. Dòng 2: `index(' ')` tìm ra dấu cách đầu
tiên, ở vị trí 4. Dòng 3: `first` đúng, còn `last` lấy từ vị trí 5 nên dính luôn dấu cách thứ hai.

Nhờ `repr` ta thấy ngay `last` bị thừa một dấu cách ở đầu: đó là **bằng chứng** để khoanh vùng dòng sai.
Với `print(last)` thông thường, dấu cách đó gần như vô hình.
'''),
        dict(h="print hay logging?", md=r'''
`print` gỡ lỗi có một nhược điểm: gỡ xong phải đi xoá từng dòng, sót dòng nào là output "bẩn" dòng
đó. Mô-đun `logging` của thư viện chuẩn dùng để ghi thông tin gỡ lỗi mà **bật/tắt được từ một chỗ**.

Mỗi thông báo log mang một **mức** (level) chỉ độ nghiêm trọng, tăng dần: `DEBUG`, `INFO`,
`WARNING`, `ERROR`, `CRITICAL`. Khi cấu hình, bạn chọn một mức làm ngưỡng; chỉ những thông báo **từ
mức đó trở lên** mới được ghi ra.

| Tiêu chí | `print` | `logging` |
|---|---|---|
| Dùng nhanh | Rất nhanh, đơn giản | Cần cấu hình ban đầu |
| Quy mô lớn | Dễ làm "bẩn" output | Linh hoạt, có mức log |
| Kiểm soát | Khó bật/tắt có chọn lọc | Điều chỉnh theo level (`DEBUG`, `INFO`, `ERROR`...) |

```python
import logging

logging.basicConfig(level=logging.DEBUG, format="%(levelname)s: %(message)s")

def last_name_first(full_name):
    logging.debug('full_name = %r', full_name)     # %r dùng repr()
    space_index = full_name.index(' ')
    logging.debug('space_index = %r', space_index)
    ...
```

- `basicConfig(level=logging.DEBUG, ...)` đặt ngưỡng là `DEBUG`, tức là ghi mọi thứ. `format` quy
  định hình dạng mỗi dòng: tên mức, dấu hai chấm, rồi nội dung.
- `logging.debug(...)` ghi một thông báo ở mức `DEBUG`. Gọi `last_name_first("Toni  Morrison")` thì
  dòng đầu tiên được ghi là `DEBUG: full_name = 'Toni  Morrison'`.
- Gỡ lỗi xong, chỉ cần đổi ngưỡng thành `logging.WARNING`: mọi thông báo `debug` và `info` im lặng,
  còn `warning` và `error` vẫn hiện. Không phải xoá dòng nào.

`logging` ghi nhận sự kiện có cấu trúc, bật/tắt được theo mức, định dạng phong phú (timestamp,
level, tên module) và phù hợp quy mô production. Tóm lại: đoạn mã nhỏ, kiểm tra nhanh thì `print`;
**dự án lớn nên ưu tiên `logging`** (cùng debugger).
'''),
        dict(h="Ba kiểu bug kinh điển để luyện mắt", md=r'''
Ba bài sửa lỗi hôm nay xoay quanh những bug bạn đã gặp ở các bài trước. Cả ba đều **không gây ngoại
lệ**: chương trình chạy êm nhưng cho kết quả sai, nên phải tự soi mới thấy.

**1. Lệch một đơn vị** (off-by-one): `range(a, b)` không gồm `b`.

```python
for i in range(1, n):      # thiếu n; đúng phải là range(1, n+1)
```

Dấu hiệu: kết quả thiếu hoặc thừa đúng một phần tử ở đầu hay ở cuối.

**2. Khởi tạo sai biến tích luỹ**: tìm lớn nhất mà khởi tạo bằng 0 sẽ sai khi mọi số đều âm; tính
tích mà khởi tạo bằng 0 thì kết quả luôn là 0.

```python
lon_nhat = 0               # sai với [-5, -2, -9]; nên lấy phần tử đầu tiên
```

Với `[-5, -2, -9]` không số nào lớn hơn 0, nên `lon_nhat` giữ nguyên 0, một số không hề có trong
list. Giá trị khởi tạo phải không làm lệch phép tính: 0 cho tổng, 1 cho tích, phần tử đầu tiên cho
lớn nhất và nhỏ nhất.

**3. `return` đặt sai mức thụt lề**: `return` nằm trong thân vòng lặp làm hàm kết thúc ngay ở lượt
lặp đầu tiên.

```python
for x in ds:
    if x < 0:
        return True
    else:
        return False       # trả lời ngay sau phần tử đầu tiên
```

Đoạn này muốn biết list có số âm nào không. Với `[3, -1]`: `x` là 3, không âm, nên rơi vào `else` và
hàm trả về `False` ngay, chưa hề xét tới -1. Chỉ được kết luận "không có" sau khi đã xem **hết**
list, nên `return False` phải đặt **sau** vòng lặp, thẳng cột với `for`.

| Bug | Đầu vào nhỏ làm lộ lỗi |
|---|---|
| Lệch một đơn vị | `n` là 1, hoặc list chỉ có một phần tử |
| Khởi tạo sai | List toàn số âm (tìm lớn nhất), list bất kỳ (tính tích) |
| `return` sai mức | List mà phần tử đầu cho câu trả lời khác với cả list |

Cách tìm: chọn một đầu vào nhỏ làm lộ lỗi, thêm `print` truy vết và theo dõi, so giá trị thực tế
với giá trị bạn tính tay.
'''),
    ],
    pitfalls=[
        r'''Đừng dùng `assert` để xử lý dữ liệu người dùng nhập: assertion có thể bị tắt bằng `python -O`. Dữ liệu đầu vào sai thì dùng `if` kèm `raise`.''',
        r'''`assert(x > 0, "x phải dương")` có ngoặc sẽ thành kiểm tra một tuple khác rỗng nên **luôn đúng**. Viết đúng: `assert x > 0, "x phải dương"`.''',
        r'''Sửa bừa khi chưa hiểu code đang làm gì thường tạo thêm bug. Tái hiện lỗi và có bằng chứng trước, sửa sau.''',
        r'''`print(x)` không cho thấy khoảng trắng thừa hay phân biệt `5` với `'5'`. Khi gỡ lỗi hãy in `repr(x)`.''',
        r'''Quên xoá các lệnh `print` gỡ lỗi sẽ làm "bẩn" output; với bài chấm tự động so khớp output thì chắc chắn bị tính sai.''',
        r'''Tắt assertion bằng `python -O` với chữ O hoa, không phải số 0 như slide ghi.''',
        r'''Sửa xong một bug chưa chắc đã hết: chạy lại **toàn bộ** ca thử, vì hàm có thể còn bug thứ hai bị bug đầu che mất.''',
    ],
    quiz=[
        dict(id="d24-q01", topic="exc", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 10
assert x > 0, "x phải dương"
print("tiếp tục")
''',
             options=["tiếp tục", "x phải dương", "x phải dương\ntiếp tục", "(không in gì)"],
             answer=0, verify="stdout",
             explain=r'''Điều kiện `x > 0` đúng nên `assert` không làm gì và chương trình chạy tiếp. Thông báo sau dấu phẩy chỉ được dùng khi điều kiện sai.'''),
        dict(id="d24-q02", topic="exc", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
def can_bac_hai(x):
    assert x >= 0, "x phải không âm"
    return x ** 0.5

print(can_bac_hai(-4))
''',
             options=["Lỗi AssertionError: x phải không âm", "In ra 2.0", "Lỗi ValueError", "In ra None"],
             answer=0, verify="error:AssertionError",
             explain=r'''Lời gọi vi phạm tiền điều kiện `x >= 0`. Điều kiện của `assert` sai nên Python ném `AssertionError` kèm thông báo, hàm dừng trước khi tới lệnh `return`.'''),
        dict(id="d24-q03", topic="exc", type="concept",
             q="Lệnh nào chạy `script.py` nhưng **bỏ qua** mọi câu lệnh `assert`?",
             options=["`python -O script.py`", "`python -a script.py`",
                      "`python --no-assert script.py`", "`python -q script.py`"],
             answer=0,
             explain=r'''Tùy chọn `-O` (chữ O hoa, optimize) tắt các assertion. Slide ghi `Python -0` là lỗi đánh máy. Vì assertion có thể bị tắt nên không dùng nó để kiểm tra dữ liệu người dùng.'''),
        dict(id="d24-q04", topic="exc", type="concept",
             q="`AssertionError` là gì?",
             options=["Một loại ngoại lệ, được ném khi điều kiện của `assert` sai",
                      "Một lỗi cú pháp, được phát hiện trước khi chương trình chạy",
                      "Một cảnh báo, chương trình vẫn chạy tiếp sau khi in ra",
                      "Một hàm dựng sẵn dùng để in thông báo lỗi"],
             answer=0,
             explain=r'''Slide: "AssertionError là một loại ngoại lệ". Nó làm gián đoạn luồng thực thi, lan truyền theo call stack và có thể bắt bằng `except AssertionError`.'''),
        dict(id="d24-q05", topic="exc", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
try:
    assert 2 + 2 == 5, "sai phép cộng"
    print("A")
except AssertionError as e:
    print("B:", e)
''',
             options=["B: sai phép cộng", "A", "A\nB: sai phép cộng", "B: AssertionError"],
             answer=0, verify="stdout",
             explain=r'''`2 + 2 == 5` sai nên `assert` ném `AssertionError` với thông báo `"sai phép cộng"`; `print("A")` bị bỏ qua. Vì assertion cũng là ngoại lệ nên nhánh `except` bắt được, và `e` chứa thông báo.'''),
        dict(id="d24-q06", topic="exc", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
ten = " An "
print(len(ten), repr(ten))
''',
             options=["4 ' An '", "4 An", "2 'An'", "2 An"], answer=0, verify="stdout",
             explain=r'''Chuỗi có 4 ký tự vì tính cả hai dấu cách. `repr()` in ra kèm dấu nháy nên thấy rõ khoảng trắng ở hai đầu; đó là lý do slide khuyên dùng `repr()` khi gỡ lỗi.'''),
        dict(id="d24-q07", topic="exc", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "a\nb"
print(repr(s))
print(len(s))
''',
             options=["'a\\nb'\n3", "a\nb\n3", "'a\\nb'\n4", "a\\nb\n4"], answer=0, verify="stdout",
             explain=r'''`repr()` hiển thị ký tự xuống dòng dưới dạng `\n` và thêm dấu nháy, nên dòng đầu là `'a\nb'`. Trong chuỗi, `\n` chỉ là **một** ký tự, vì vậy `len(s)` là 3.'''),
        dict(id="d24-q08", topic="exc", type="concept",
             q="Đặt `print('inside if')` ở **đầu khối lệnh** của một nhánh `if` nhằm mục đích gì?",
             options=["Truy vết (trace): biết khối đó có được thực thi hay không",
                      "Theo dõi (watch): xem giá trị của một biến sau lệnh gán",
                      "Kiểm thử hộp đen: tạo ca thử chỉ dựa vào đặc tả",
                      "Tắt các assertion trong khối đó"],
             answer=0,
             explain=r'''TRACE đặt ở đầu khối có thể bị bỏ qua để truy vết **luồng** chương trình. WATCH đặt sau lệnh gán để theo dõi **dữ liệu**. Nên dùng cả hai.'''),
        dict(id="d24-q09", topic="exc", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
x_score = 3
y_score = 7
print('before if')
if x_score > y_score:
    print('inside if')
    winner = "x"
else:
    print('inside else')
    winner = "y"
    print('winner =', winner)
print('after if')
''',
             options=["before if\ninside else\nwinner = y\nafter if",
                      "before if\ninside if\nafter if",
                      "before if\ninside else\nafter if",
                      "before if\ninside if\ninside else\nwinner = y\nafter if"],
             answer=0, verify="stdout",
             explain=r'''`3 > 7` sai nên chỉ nhánh `else` chạy. Hai dòng TRACE (`inside else`) và WATCH (`winner = y`) cho biết chính xác khối nào chạy và biến mang giá trị gì.'''),
        dict(id="d24-q10", topic="exc", type="concept",
             q="Theo slide, khi gỡ lỗi bạn nên tự hỏi câu nào?",
             options=["Code của tôi đang làm gì?",
                      "Vì sao code của tôi không làm điều tôi muốn?",
                      "Làm sao để ẩn thông báo lỗi này đi?",
                      "Nên viết lại toàn bộ chương trình từ đầu chưa?"],
             answer=0,
             explain=r'''Slide: đừng hỏi "Vì sao code của tôi không làm điều tôi muốn?", hãy hỏi "Code của tôi đang làm gì?". Câu hỏi thứ hai buộc bạn quan sát hành vi thật của chương trình và thu thập bằng chứng.'''),
        dict(id="d24-q11", topic="exc", type="concept",
             q="So với `print`, ưu điểm của `logging` khi gỡ lỗi một dự án lớn là gì?",
             options=["Bật/tắt được theo mức log (DEBUG, INFO, ERROR...) và định dạng linh hoạt",
                      "Không cần cấu hình gì, gõ nhanh hơn `print`",
                      "Tự động tìm và sửa bug trong mã nguồn",
                      "Làm chương trình không bao giờ ném ngoại lệ"],
             answer=0,
             explain=r'''Bảng so sánh trong slide: `print` nhanh và đơn giản nhưng dễ làm bẩn output và khó bật/tắt có chọn lọc; `logging` cần cấu hình ban đầu nhưng linh hoạt, có mức log, phù hợp dự án lớn.'''),
        dict(id="d24-q12", topic="exc", type="concept",
             q="Thứ tự nào đúng với quy trình gỡ lỗi trong slide Bài 4?",
             options=["Tái hiện lỗi → giả thuyết → thử nhanh → sửa → thêm test",
                      "Sửa → tái hiện lỗi → giả thuyết → thêm test → thử nhanh",
                      "Thêm test → sửa → giả thuyết → tái hiện lỗi → thử nhanh",
                      "Giả thuyết → sửa → tái hiện lỗi → thử nhanh → thêm test"],
             answer=0,
             explain=r'''Phải tái hiện được lỗi rồi mới đặt giả thuyết, kiểm chứng nhanh, sau đó mới sửa. Bước cuối là thêm test để bug đó không quay lại.'''),
        dict(id="d24-q13", topic="exc", type="bug",
             q="Hàm `lon_nhat` có bug. Đoạn code sau in ra gì?",
             code=r'''
def lon_nhat(ds):
    """Trả về phần tử lớn nhất của ds (ds không rỗng)."""
    kq = 0
    for x in ds:
        if x > kq:
            kq = x
    return kq

print(lon_nhat([-5, -2, -9]))
''',
             options=["0", "-2", "-9", "-5"], answer=0, verify="stdout",
             explain=r'''Biến tích luỹ khởi tạo sai: không số âm nào lớn hơn 0 nên `kq` giữ nguyên là 0, một giá trị còn không nằm trong list. Sửa: khởi tạo `kq = ds[0]`.'''),
        dict(id="d24-q14", topic="exc", type="bug",
             q="Hàm `co_so_am` định trả về `True` nếu list có ít nhất một số âm. Đoạn code sau in ra gì?",
             code=r'''
def co_so_am(ds):
    for x in ds:
        if x < 0:
            return True
        else:
            return False

print(co_so_am([3, -1, 4]))
''',
             options=["False", "True", "None", "Lỗi IndexError"], answer=0, verify="stdout",
             explain=r'''`return False` nằm trong thân vòng lặp nên hàm kết thúc ngay sau phần tử đầu tiên (3 không âm). Sửa: bỏ nhánh `else` và đặt `return False` **sau** vòng lặp, ngang hàng với `for`.'''),
        dict(id="d24-q15", topic="exc", type="concept",
             q="Assertion phù hợp nhất cho việc nào sau đây?",
             options=["Kiểm tra tiền điều kiện của hàm để phát hiện sớm lỗi của lập trình viên",
                      "Xử lý dữ liệu sai do người dùng nhập khi chương trình đã phát hành",
                      "Thay thế hoàn toàn cho `try/except`",
                      "Bảo đảm chương trình chắc chắn đúng trong mọi trường hợp"],
             answer=0,
             explain=r'''Slide: mục đích của assertion là phát hiện lỗi của lập trình viên và debug logic trong quá trình phát triển; nó dùng để phát hiện sai, không phải để "bảo đảm đúng", và có thể bị tắt khi chạy.'''),
        dict(id="d24-q16", topic="exc", type="output",
             q="(Mở rộng) Lệnh `assert` dưới đây bị viết thừa cặp ngoặc. Đoạn code in ra gì?",
             code=r'''
x = -1
assert(x > 0, "x phải dương")
print("qua")
''',
             options=["qua", "Lỗi AssertionError: x phải dương", "(không in gì)", "Lỗi TypeError"],
             answer=0, verify="stdout",
             explain=r'''Có ngoặc thì Python hiểu là `assert` trên **một tuple** `(x > 0, "x phải dương")`. Tuple khác rỗng luôn được coi là đúng nên assertion không bao giờ báo lỗi (Python chỉ in một cảnh báo). Viết đúng: `assert x > 0, "x phải dương"`.'''),
    ],
    exercises=[
        dict(id="d24-e01", topic="exc", level=1, mode="function",
             title="Sửa lỗi: đếm số chẵn trong đoạn",
             recap=r'''
**Bug** là sai sót khiến chương trình chạy không như mong đợi; **debugging** là quá trình xác định,
cô lập và sửa bug. Slide khuyên đổi câu hỏi: đừng hỏi "vì sao code không làm điều tôi muốn?" mà hỏi
"**code của tôi đang làm gì?**".

Cách quan sát nhanh nhất là `print` để **truy vết** (trace: khối nào được chạy) và **theo dõi**
(watch: biến đang mang giá trị gì). Quy trình: tái hiện lỗi → đặt giả thuyết → thử nhanh → sửa →
thêm ca kiểm thử.

Lỗi hay gặp với vòng lặp: **lệch một đơn vị** (off-by-one), vì `range(a, b)` **không gồm** `b`.
''',
             example=r'''
Hàm sau phải tính tổng các số từ 1 đến `n` nhưng `tong_den(3)` trả về `3` thay vì `6`:

```python
def tong_den(n):
    tong = 0
    for i in range(n):
        print("DEBUG i =", i)      # theo dõi: in ra 0, 1, 2
        tong += i
    return tong
```

Dòng `DEBUG` cho thấy vòng lặp duyệt 0, 1, 2 chứ không phải 1, 2, 3. Sửa thành `range(1, n + 1)`,
xoá dòng `print` gỡ lỗi, rồi thử lại: `tong_den(3)` trả về `6`.

Bài dưới đây có một bug cùng kiểu; hãy dùng `print` để quan sát trước khi sửa.
''',
             statement=r'''
Hàm `dem_chan(a, b)` trong khung code có **đặc tả đúng nhưng cài đặt sai một chỗ**. Hãy tìm và sửa
đúng chỗ đó; đừng viết lại cả hàm.

Theo đặc tả, `dem_chan(1, 10)` phải trả về `5` (các số 2, 4, 6, 8, 10).

Cách làm gợi ý: bấm *Chạy thử* với một lời gọi nhỏ như `print(dem_chan(2, 2))`, thêm một lệnh
`print(x)` trong vòng lặp để **truy vết** xem vòng lặp đã duyệt những số nào, rồi so với đặc tả.
Nhớ xoá các lệnh `print` gỡ lỗi trước khi chấm.
''',
             starter=r'''
def dem_chan(a, b):
    """Trả về số lượng số chẵn trong đoạn từ a đến b, tính cả a và b.

    Tiền điều kiện: a, b là số nguyên và a <= b.
    Ví dụ: dem_chan(1, 10) trả về 5 (gồm 2, 4, 6, 8, 10).
    """
    dem = 0
    for x in range(a, b):
        if x % 2 == 0:
            dem += 1
    return dem
''',
             solution=r'''
def dem_chan(a, b):
    """Trả về số lượng số chẵn trong đoạn từ a đến b, tính cả a và b."""
    dem = 0
    for x in range(a, b + 1):       # sửa: range không gồm biên phải nên phải dùng b + 1
        if x % 2 == 0:
            dem += 1
    return dem
''',
             hints=["Thử ca nhỏ nhất: `dem_chan(2, 2)` phải là 1. Vòng lặp đã chạy mấy lần?",
                    "Đây là lỗi lệch một đơn vị: `range(a, b)` dừng ở `b - 1`.",
                    "Sửa thành `range(a, b + 1)` để duyệt cả `b`."],
             tests=[dict(call="dem_chan(1, 10)", expect="5"),
                    dict(call="dem_chan(2, 2)", expect="1"),
                    dict(call="dem_chan(3, 3)", expect="0"),
                    dict(call="dem_chan(0, 4)", expect="3"),
                    dict(call="dem_chan(5, 6)", expect="1"),
                    dict(call="dem_chan(-4, 4)", expect="5"),
                    dict(call="dem_chan(1, 9)", expect="4")]),
        dict(id="d24-e02", topic="exc", level=2, mode="function",
             title="Sửa lỗi: ngày nóng nhất",
             recap=r'''
Hai bug kinh điển của **mẫu tích luỹ** khi tìm giá trị lớn nhất:

1. **Khởi tạo sai biến tích luỹ**: đặt `lon_nhat = 0` sẽ sai khi mọi giá trị đều âm. Nên khởi tạo
   bằng phần tử đầu tiên, hoặc bằng `None` rồi xử lý riêng lần gặp đầu tiên.
2. **`return` đặt sai mức thụt lề**: `return` nằm **trong** thân vòng lặp làm hàm kết thúc ngay
   sau lượt đầu tiên. `return` kết quả tích luỹ phải nằm **sau** vòng lặp.

Khi gỡ lỗi, hãy thử các ca biên mà đặc tả cho phép (giá trị âm, một phần tử, giá trị bằng nhau):
đó là chỗ bug hay lộ ra.
''',
             example=r'''
Hàm sau phải trả về số nhỏ nhất trong list, nhưng có cả hai bug kể trên:

```python
def nho_nhat(ds):
    be_nhat = 0                     # bug 1: list toàn số dương thì 0 không bao giờ bị thay
    for x in ds:
        if x < be_nhat:
            be_nhat = x
        return be_nhat              # bug 2: thoát ngay sau phần tử đầu tiên
```

Bản đã sửa:

```python
def nho_nhat(ds):
    be_nhat = ds[0]                 # khởi tạo bằng phần tử đầu tiên
    for x in ds:
        if x < be_nhat:
            be_nhat = x
    return be_nhat                  # return sau vòng lặp

print(nho_nhat([5, 3, 8]))          # 3
```

Bài dưới đây dùng dict thay cho list, nhưng hai bug giống hệt.
''',
             statement=r'''
Hàm `ngay_nong_nhat(nhiet_do)` nhận một dict ánh xạ tên ngày sang nhiệt độ và phải trả về tên ngày
có nhiệt độ cao nhất. Bản cài đặt trong khung code có **hai bug** thuộc hai kiểu kinh điển.
Hãy tìm và sửa cả hai.

Ví dụ: `ngay_nong_nhat({"T2": 20, "T3": 25, "T4": 22})` phải trả về `"T3"`.

Gợi ý cách làm: sửa xong bug thứ nhất thì chấm lại, đọc kỹ các ca còn trượt để tìm bug thứ hai.
Chú ý đặc tả cho phép nhiệt độ âm (ví dụ Sa Pa mùa đông).
''',
             starter=r'''
def ngay_nong_nhat(nhiet_do):
    """Trả về tên ngày có nhiệt độ cao nhất.

    Tham số:
        nhiet_do (dict): tên ngày -> nhiệt độ (có thể âm), không rỗng.
    Trả về:
        str: tên ngày nóng nhất; nếu nhiều ngày cùng cao nhất thì lấy ngày xuất hiện trước.
    """
    cao_nhat = 0
    ten = ""
    for ngay in nhiet_do:
        if nhiet_do[ngay] > cao_nhat:
            cao_nhat = nhiet_do[ngay]
            ten = ngay
        return ten
''',
             solution=r'''
def ngay_nong_nhat(nhiet_do):
    """Trả về tên ngày có nhiệt độ cao nhất."""
    cao_nhat = None                 # sửa 1: không khởi tạo bằng 0 vì nhiệt độ có thể âm
    ten = None
    for ngay in nhiet_do:
        if cao_nhat is None or nhiet_do[ngay] > cao_nhat:
            cao_nhat = nhiet_do[ngay]
            ten = ngay
    return ten                      # sửa 2: return nằm ngoài vòng lặp
''',
             hints=["Bug thứ nhất: nhìn mức thụt lề của `return ten`. Hàm kết thúc sau mấy lượt lặp?",
                    "Bug thứ hai: thử `{\"T2\": -3, \"T3\": -1}`. Có nhiệt độ nào lớn hơn giá trị khởi tạo `cao_nhat = 0` không?",
                    "Khởi tạo `cao_nhat = None` và cập nhật khi `cao_nhat is None or nhiet_do[ngay] > cao_nhat`. Giữ dấu `>` (không phải `>=`) để ngày xuất hiện trước thắng khi bằng nhau."],
             tests=[dict(call='ngay_nong_nhat({"T2": 20, "T3": 25, "T4": 22})', expect="'T3'"),
                    dict(call='ngay_nong_nhat({"T2": -3, "T3": -1, "T4": -7})', expect="'T3'"),
                    dict(call='ngay_nong_nhat({"CN": 5})', expect="'CN'"),
                    dict(call='ngay_nong_nhat({"T2": 30, "T3": 30, "T4": 10})', expect="'T2'"),
                    dict(call='ngay_nong_nhat({"T2": 0, "T3": -2})', expect="'T2'"),
                    dict(call='ngay_nong_nhat({"T5": 18, "T6": 19, "T7": 35})', expect="'T7'")]),
        dict(id="d24-e03", topic="exc", level=3, mode="function",
             title="Sửa lỗi và thêm assert: điểm trung bình",
             recap=r'''
`assert <điều_kiện>, "thông báo"`: điều kiện đúng thì chương trình chạy tiếp; sai thì ném
`AssertionError` kèm thông báo. Assertion dùng để **phát hiện sớm lỗi của lập trình viên**, điển
hình là gọi hàm vi phạm **tiền điều kiện** (precondition) ghi trong đặc tả.

So với để lỗi tự xảy ra ở sâu bên trong hàm, `assert` đặt ở đầu hàm cho thông báo rõ ràng hơn và
chỉ đúng nguyên nhân. Mẹo từ slide: đưa `repr(giá_trị)` vào thông báo để thấy rõ giá trị sai.

Nhớ hai phép chia: `/` cho số thực, `//` cho phần nguyên.
''',
             example=r'''
Thêm assert cho hàm chào hỏi như slide, và sửa một bug chia:

```python
def chia_deu(tong, so_nguoi):
    """Chia đều tổng tiền cho số người. Tiền điều kiện: so_nguoi là int > 0."""
    assert isinstance(so_nguoi, int), "so_nguoi phải là int, nhưng nhận " + repr(so_nguoi)
    assert so_nguoi > 0, "so_nguoi phải > 0, nhưng nhận " + repr(so_nguoi)
    return tong / so_nguoi          # trước khi sửa là tong // so_nguoi: mất phần lẻ

print(chia_deu(100, 8))             # 12.5
chia_deu(100, 0)                    # AssertionError: so_nguoi phải > 0, nhưng nhận 0
```

Thứ tự assert quan trọng: kiểm tra **kiểu** trước rồi mới so sánh **giá trị**, nếu không lệnh so
sánh có thể tự gây `TypeError`.
''',
             statement=r'''
Hàm `diem_trung_binh(diem)` phải trả về điểm trung bình (số thực) của một list điểm. Có hai việc:

**1. Sửa bug.** Bản cài đặt hiện tại có hai chỗ sai nên `diem_trung_binh([8, 9, 10])` trả về `6`
thay vì `9.0`.

**2. Thêm `assert` kiểm tra tiền điều kiện**, để lời gọi sai bị phát hiện ngay bằng `AssertionError`
kèm thông báo dễ hiểu:

- `diem` phải là một `list` (dùng `isinstance`);
- `diem` không được rỗng;
- mọi điểm phải nằm trong đoạn từ 0 đến 10.

Ví dụ: `diem_trung_binh([5, 6])` trả về `5.5`; các lời gọi `diem_trung_binh([])`,
`diem_trung_binh([8, 11])` và `diem_trung_binh("89")` đều phải ném `AssertionError`.
''',
             starter=r'''
def diem_trung_binh(diem):
    """Trả về điểm trung bình (float) của danh sách điểm.

    Tiền điều kiện (cần kiểm tra bằng assert):
        - diem là một list;
        - diem không rỗng;
        - mọi điểm nằm trong đoạn từ 0 đến 10.
    """
    tong = 0
    for i in range(1, len(diem)):
        tong += diem[i]
    return tong // len(diem)
''',
             solution=r'''
def diem_trung_binh(diem):
    """Trả về điểm trung bình (float) của danh sách điểm."""
    assert isinstance(diem, list), "diem phải là list, nhưng nhận " + repr(diem)
    assert len(diem) > 0, "diem không được rỗng"
    tong = 0
    for x in diem:                  # sửa 1: duyệt mọi phần tử, kể cả phần tử đầu tiên
        assert 0 <= x <= 10, "điểm phải nằm trong đoạn 0..10, nhưng gặp " + repr(x)
        tong += x
    return tong / len(diem)         # sửa 2: chia thường, không phải chia lấy nguyên
''',
             hints=["Bug 1: `range(1, len(diem))` bắt đầu từ chỉ số 1 nên bỏ sót `diem[0]`. Bug 2: `//` là chia lấy phần nguyên.",
                    "Đặt hai assert đầu hàm theo đúng thứ tự: kiểm tra `isinstance(diem, list)` trước, rồi mới `len(diem) > 0`.",
                    "Kiểm tra từng điểm trong vòng lặp: `assert 0 <= x <= 10, \"...\"`. Thông báo nên in kèm `repr(x)` để dễ gỡ lỗi."],
             tests=[dict(call="diem_trung_binh([8, 9, 10])", expect="9.0"),
                    dict(call="diem_trung_binh([7])", expect="7.0"),
                    dict(call="diem_trung_binh([5, 6])", expect="5.5"),
                    dict(call="diem_trung_binh([0, 10, 2.5])", expect="12.5 / 3"),
                    dict(call="diem_trung_binh([])", raises="AssertionError"),
                    dict(call="diem_trung_binh([8, 11])", raises="AssertionError"),
                    dict(call="diem_trung_binh([-1, 5])", raises="AssertionError"),
                    dict(call='diem_trung_binh("89")', raises="AssertionError")]),
    ],
)
