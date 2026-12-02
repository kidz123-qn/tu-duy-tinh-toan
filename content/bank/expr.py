from genlib import run, options

BANK = dict(
    topic="expr",
    recap=r'''
**Biến và kiểu dữ liệu.** Biến là tên gắn với một giá trị. Python dùng **kiểu động**: không khai báo
kiểu, kiểu đi theo giá trị đang gán và có thể đổi. `type(x)` cho biết kiểu hiện tại.

| Kiểu | Ví dụ | Kiểu | Ví dụ |
|---|---|---|---|
| `int`, `float` | `5`, `3.14` | `list`, `tuple` | `[1, 2]`, `(1, 2)` |
| `bool` | `True`, `False` | `set`, `dict` | `{1, 2}`, `{"a": 1}` |
| `str` | `"Hello"` | `NoneType` | `None` |

**Ép kiểu.** `int("42")` → `42`; `int(3.99)` → `3` (cắt, không làm tròn); `float("2")` → `2.0`;
`str(18)` → `'18'`; `int("2.5")` gây `ValueError`. Chuỗi cộng số gây `TypeError`; chuỗi nhân số
nguyên là lặp chuỗi.

**Toán tử số học.** `/` luôn ra `float`; `//` lấy phần nguyên (làm tròn xuống); `%` lấy dư; `**` lũy thừa.

**So sánh.** Kết quả là `bool`. Số thực dùng `math.isclose`. Chuỗi so từng ký tự theo mã Unicode
(chữ số < chữ hoa < chữ thường). List và tuple so từng phần tử từ trái sang phải.

**Logic, bit, gán, thành viên.** `and`, `or`, `not`; `&`, `|`, `^`, `~`, `<<`, `>>`; `+=`, `-=`, …;
`in`, `not in`.

**Độ ưu tiên** (cao → thấp): `( )` → `**` → dấu một ngôi → `* / // %` → `+ -` → dịch bit → `&` `^` `|`
→ so sánh, `in`, `is` → `not` → `and` → `or`. Nhớ gọn: số học → bit → so sánh → logic.

```python
2 + 3 * 2 ** 2      # 14
-2 ** 2             # -4
7 // 2, 7 % 2       # (3, 1)
"10" < "9"          # True
```
''',
    examples=[
        dict(title="Tính biểu thức nhiều toán tử", md=r'''
**Đề:** `print(20 - 3 * 2 ** 2 // 5)` in ra gì?

**Cách làm:** không tính từ trái sang phải, mà tính theo độ ưu tiên.

1. `**` trước: `2 ** 2` = `4` → còn `20 - 3 * 4 // 5`
2. `*` và `//` cùng bậc, tính từ trái sang: `3 * 4` = `12`, rồi `12 // 5` = `2` → còn `20 - 2`
3. `-` sau cùng: `18`

**Đáp án:** `18`. Nếu tính từ trái sang phải sẽ ra kết quả sai hoàn toàn.
'''),
        dict(title="Kiểu của kết quả", md=r'''
**Đề:** `print(8 / 4, 8 // 4, 2 ** 3, 7 // 2.0)` in ra gì?

**Cách làm:** với mỗi phép tính, hỏi hai câu: giá trị là bao nhiêu, và kiểu là gì.

| Biểu thức | Giá trị | Kiểu | Vì sao |
|---|---|---|---|
| `8 / 4` | `2.0` | `float` | `/` luôn ra `float`, kể cả khi chia hết |
| `8 // 4` | `2` | `int` | hai toán hạng đều là `int` |
| `2 ** 3` | `8` | `int` | lũy thừa của hai số nguyên |
| `7 // 2.0` | `3.0` | `float` | có một toán hạng `float` thì kết quả `float` |

**Đáp án:** `2.0 2 8 3.0`.
'''),
        dict(title="So sánh kết hợp logic", md=r'''
**Đề:** với `a = 4`, `b = 9`, biểu thức `not a > b and a + b == 13 or b % 2 == 0` có giá trị gì?

**Cách làm:** số học trước, rồi so sánh, rồi `not`, `and`, `or`.

1. Số học: `a + b` = `13`, `b % 2` = `1`
2. So sánh: `a > b` → `False`; `13 == 13` → `True`; `1 == 0` → `False`
3. Còn lại: `not False and True or False`
4. `not` trước: `True and True or False`
5. `and` trước `or`: `True or False` → `True`

**Đáp án:** `True`.
'''),
    ],
    questions=[
        dict(id="bk-expr-001", topic="expr", type="concept", level=1,
             q="Theo slide, **biến** trong Python là gì?",
             options=["Một tên gắn với một giá trị trong bộ nhớ",
                      "Một ô nhớ có kiểu cố định, phải khai báo trước khi dùng",
                      "Một giá trị không bao giờ thay đổi được",
                      "Một đoạn lệnh có thể gọi lại nhiều lần"], answer=0,
             explain=r'''Slide định nghĩa biến là tên dùng để tham chiếu và thao tác giá trị. Python không cần khai báo kiểu trước; "đoạn lệnh gọi lại nhiều lần" là hàm.'''),
        dict(id="bk-expr-002", topic="expr", type="concept", level=1,
             q="Python là ngôn ngữ **kiểu động** (dynamic typing). Điều đó nghĩa là gì?",
             options=["Kiểu của biến đi theo giá trị đang được gán và có thể thay đổi khi gán giá trị khác",
                      "Mọi biến đều tự động có kiểu `float`",
                      "Phải khai báo kiểu của biến ở dòng đầu chương trình",
                      "Biến không có kiểu nào cả"], answer=0,
             explain=r'''Sau `x = 5` thì `x` là `int`; gán tiếp `x = "Hello"` thì `x` thành `str`. Giá trị luôn có kiểu, chỉ là không phải khai báo.'''),
        dict(id="bk-expr-003", topic="expr", type="concept", level=1,
             q="Toán tử nào là phép **chia lấy phần nguyên**?",
             options=["`//`", "`/`", "`%`", "`**`"], answer=0,
             explain=r'''`//` chia lấy phần nguyên, `/` chia thường (ra `float`), `%` chia lấy dư, `**` lũy thừa.'''),
        dict(id="bk-expr-004", topic="expr", type="concept", level=1,
             q="Theo slide, **biểu thức** (expression) là gì?",
             options=["Tổ hợp toán tử và toán hạng tạo ra một giá trị",
                      "Một câu lệnh gán giá trị cho biến",
                      "Một dòng chú thích bắt đầu bằng `#`",
                      "Tên của một kiểu dữ liệu"], answer=0,
             explain=r'''Biểu thức = toán tử + toán hạng → một giá trị, ví dụ `2 * (3 + 4)`. Lệnh gán dùng biểu thức ở vế phải nhưng bản thân nó là câu lệnh.'''),
        dict(id="bk-expr-005", topic="expr", type="concept", level=2,
             q="Phát biểu nào **sai** về toán tử `/` trong Python 3?",
             options=["Chia hai số nguyên chia hết cho nhau thì kết quả có kiểu `int`",
                      "Kết quả luôn có kiểu `float`",
                      "`7 / 2` cho `3.5`",
                      "Chia cho `0` gây `ZeroDivisionError`"], answer=0,
             check=r'''
ok = type(6 / 3) is float and 7 / 2 == 3.5
try:
    1 / 0
except ZeroDivisionError:
    if ok:
        print("Chia hai số nguyên chia hết cho nhau thì kết quả có kiểu `int`")
''',
             explain=r'''`/` luôn ra `float`: `6 / 3` là `2.0` chứ không phải `2`. Muốn kết quả `int` phải dùng `//`.'''),
        dict(id="bk-expr-006", topic="expr", type="concept", level=2,
             q="Vì sao slide khuyên dùng `math.isclose(a, b)` thay cho `a == b` khi so sánh hai số thực?",
             options=["Vì số thực được lưu gần đúng nên hai kết quả tính toán có thể lệch nhau một lượng rất nhỏ",
                      "Vì `==` không dùng được với kiểu `float`",
                      "Vì `math.isclose` chạy nhanh hơn `==`",
                      "Vì `==` sẽ tự làm tròn hai số trước khi so sánh"], answer=0,
             explain=r'''`0.1 + 0.2` thực ra là `0.30000000000000004`, nên `== 0.3` cho `False`. `==` vẫn dùng được với `float`, chỉ là kết quả dễ gây bất ngờ.'''),
        dict(id="bk-expr-007", topic="expr", type="concept", level=2,
             q="Khi so sánh hai chuỗi bằng `<`, Python so theo quy tắc nào?",
             options=["So từng ký tự từ trái sang phải theo mã Unicode",
                      "So độ dài hai chuỗi, chuỗi ngắn hơn thì nhỏ hơn",
                      "Đổi cả hai chuỗi sang số rồi so giá trị",
                      "So theo thứ tự từ điển tiếng Việt, không phân biệt hoa thường"], answer=0,
             explain=r'''Vì so theo mã Unicode nên chữ hoa nhỏ hơn chữ thường (`"Z" < "a"`) và `"10" < "9"` là `True`. Độ dài chỉ quyết định khi một chuỗi là tiền tố của chuỗi kia.'''),
        dict(id="bk-expr-008", topic="expr", type="concept", level=2,
             q="Trong các nhóm toán tử sau, nhóm nào có độ ưu tiên **thấp nhất**?",
             options=["Logic: `and`, `or`, `not`", "So sánh: `<`, `>=`, `==`",
                      "Nhân chia: `*`, `/`, `//`, `%`", "Dịch bit: `<<`, `>>`"], answer=0,
             explain=r'''Thứ tự từ cao xuống thấp: số học → bit → so sánh → logic. Vì thế `a + 1 > b and c` được hiểu là `((a + 1) > b) and c`.'''),
        dict(id="bk-expr-009", topic="expr", type="concept", level=1,
             q="Câu lệnh `a = b = c = 5` làm gì?",
             options=["Gán cùng giá trị `5` cho cả ba biến `a`, `b`, `c`",
                      "So sánh xem `a`, `b`, `c` có cùng bằng `5` không",
                      "Chỉ gán `5` cho `c`, còn `a` và `b` chưa có giá trị",
                      "Gây lỗi cú pháp vì có hai dấu `=`"], answer=0,
             check=r'''
a = b = c = 5
if (a, b, c) == (5, 5, 5):
    print("Gán cùng giá trị `5` cho cả ba biến `a`, `b`, `c`")
''',
             explain=r'''Đây là cách gán cùng một giá trị cho nhiều biến mà slide nêu. So sánh bằng phải dùng `==`.'''),
        dict(id="bk-expr-010", topic="expr", type="concept", level=3,
             q="Giá trị nào sau đây khi đưa vào `bool(...)` cho kết quả `True`?",
             options=['"0"', "0", '""', "[]"], answer=0,
             check=r'''
for ten, gia_tri in [('"0"', "0"), ("0", 0), ('""', ""), ("[]", [])]:
    if bool(gia_tri):
        print(ten)
''',
             explain=r'''Số `0`, chuỗi rỗng và list rỗng đều đổi thành `False`. Chuỗi `"0"` có một ký tự nên **không rỗng**, do đó là `True`.'''),
        dict(id="bk-expr-011", topic="expr", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(17 // 5, 17 % 5)
''',
             options=["3 2", "3.4 2", "2 3", "3 2.0"], answer=0, verify="stdout",
             explain=r'''17 = 5 × 3 + 2 nên thương nguyên là `3`, dư `2`. Cả hai toán hạng là `int` nên kết quả cũng là `int`.'''),
        dict(id="bk-expr-012", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = "7"
y = 2
print(x + str(y), int(x) + y)
''',
             options=["72 9", "9 9", "72 72", "9 72"], answer=0, verify="stdout",
             explain=r'''`x + str(y)` là nối hai chuỗi: `"72"`. `int(x) + y` là cộng hai số: `9`.'''),
        dict(id="bk-expr-013", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(10 - 2 * 3 ** 2 // 4)
''',
             options=["6", "18", "1", "5.5"], answer=0, verify="stdout",
             explain=r'''`3 ** 2` = 9; `2 * 9` = 18; `18 // 4` = 4; `10 - 4` = 6. Ra `5.5` là do nhầm `//` với `/`; ra `18` là do tính `10 - 2` trước.'''),
        dict(id="bk-expr-014", topic="expr", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = 7
b = 2
print(a / b * b == a, a // b * b == a)
''',
             options=["True False", "True True", "False False", "False True"], answer=0, verify="stdout",
             explain=r'''`7 / 2 * 2` = `3.5 * 2` = `7.0`, bằng `7`. Còn `7 // 2 * 2` = `3 * 2` = `6`, đã mất phần dư nên khác `7`.'''),
        dict(id="bk-expr-015", topic="expr", type="bug", level=3,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
s = "3.7"
n = int(s)
print(n)
''',
             options=["Lỗi ValueError", "In ra: 3", "In ra: 4", "Lỗi TypeError"], answer=0,
             verify="error:ValueError",
             explain=r'''`int()` chỉ đổi được chuỗi biểu diễn số nguyên. Muốn lấy `3` phải viết `int(float(s))`. Đây là `ValueError` (giá trị không hợp lệ), không phải `TypeError`.'''),

        # ---- Mức 1: cơ bản ----
        dict(id="bk-expr-016", topic="expr", type="concept", level=1,
             q="Hàm dựng sẵn nào cho biết **kiểu dữ liệu** của một giá trị hay một biến?",
             options=["`type()`", "`len()`", "`int()`", "`print()`"], answer=0,
             explain=r'''`type(5)` cho `<class 'int'>`. `len()` cho độ dài, `int()` ép kiểu sang số nguyên, `print()` chỉ hiển thị giá trị.'''),
        dict(id="bk-expr-017", topic="expr", type="concept", level=1,
             q="Giá trị đặc biệt `None` thuộc kiểu dữ liệu nào?",
             options=["NoneType", "bool", "str", "int"], answer=0,
             check=r'''
print(type(None).__name__)
''',
             explain=r'''`None` là giá trị duy nhất của kiểu `NoneType`. Nó không phải `False`, không phải `0`, cũng không phải chuỗi rỗng.'''),
        dict(id="bk-expr-018", topic="expr", type="concept", level=1,
             q="Phát biểu nào **đúng** về quy tắc đặt tên biến trong Python?",
             options=["Tên biến phân biệt chữ hoa và chữ thường: `myVar` khác `myvar`",
                      "Tên biến được phép bắt đầu bằng một chữ số",
                      "Tên biến được phép chứa dấu cách ở giữa",
                      "Được dùng từ khóa như `if`, `for` làm tên biến"], answer=0,
             explain=r'''Tên biến chỉ gồm chữ cái, chữ số, dấu `_`; không bắt đầu bằng chữ số; không trùng từ khóa; và có phân biệt hoa thường.'''),
        dict(id="bk-expr-019", topic="expr", type="concept", level=1,
             q="Toán tử `%` giữa hai số nguyên dùng để làm gì?",
             options=["Lấy số dư của phép chia", "Tính phần trăm của một số",
                      "Chia lấy phần nguyên", "Tính lũy thừa"], answer=0,
             explain=r'''`7 % 2` là `1`: số dư khi chia 7 cho 2. Chia lấy phần nguyên là `//`, lũy thừa là `**`. Python không có toán tử phần trăm.'''),
        dict(id="bk-expr-020", topic="expr", type="concept", level=1,
             q="Toán tử thành viên `in` dùng để làm gì?",
             options=["Kiểm tra một giá trị có nằm trong list, tuple, chuỗi… hay không",
                      "Thêm một giá trị vào cuối list",
                      "Nhận dữ liệu người dùng nhập từ bàn phím",
                      "So sánh xem hai biến có cùng kiểu dữ liệu không"], answer=0,
             explain=r'''`20 in [10, 20, 30]` là `True`; `"Hello" in "Hello World"` cũng là `True`. Kết quả của `in` luôn là `bool`.'''),
        dict(id="bk-expr-021", topic="expr", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 5
x = "Hello"
print(type(x).__name__)
''',
             options=["str", "int", "NoneType", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''Kiểu động: sau lệnh gán thứ hai, `x` gắn với chuỗi `"Hello"` nên kiểu của nó là `str`. Gán giá trị khác kiểu cho cùng một tên không gây lỗi.'''),
        dict(id="bk-expr-022", topic="expr", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
x, y, z = 1, 2.5, "Python"
print(y, z, x)
''',
             options=["2.5 Python 1", "1 2.5 Python", "Python 2.5 1", "Lỗi ValueError"], answer=0, verify="stdout",
             explain=r'''Gán nhiều giá trị: `x = 1`, `y = 2.5`, `z = "Python"` theo đúng thứ tự. Lệnh `print` in theo thứ tự `y`, `z`, `x`.'''),
        dict(id="bk-expr-023", topic="expr", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(2 ** 4, 4 ** 0.5)
''',
             options=["16 2.0", "8 2.0", "16 2", "8 2"], answer=0, verify="stdout",
             explain=r'''`2 ** 4` là 2 mũ 4 = `16` (không phải 2 × 4). `4 ** 0.5` là căn bậc hai của 4; vì số mũ là `float` nên kết quả là `2.0`.'''),
        dict(id="bk-expr-024", topic="expr", type="concept", level=1,
             q="Một biểu thức so sánh như `3 <= 3` cho ra giá trị thuộc kiểu nào?",
             options=["bool", "int", "str", "float"], answer=0,
             check=r'''
print(type(3 <= 3).__name__)
''',
             explain=r'''Mọi toán tử so sánh (`==`, `!=`, `<`, `<=`, `>`, `>=`) đều cho kết quả `True` hoặc `False`, tức kiểu `bool`.'''),
        dict(id="bk-expr-025", topic="expr", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(9 > 5, 9 == 9.0, 9 != 9)
''',
             options=["True True False", "True False False", "True True True", "False True False"],
             answer=0, verify="stdout",
             explain=r'''`9 > 5` đúng. `9 == 9.0` đúng vì so theo giá trị, dù một bên là `int`, một bên là `float`. `9 != 9` sai.'''),
        dict(id="bk-expr-026", topic="expr", type="concept", level=1,
             q="Lệnh `x += 3` tương đương với lệnh nào?",
             options=["`x = x + 3`", "`x = 3`", "`x == x + 3`", "`x = x * 3`"], answer=0,
             explain=r'''Toán tử gán kèm tính toán: `x += 3` lấy giá trị hiện tại của `x`, cộng 3 rồi gán lại cho `x`. Tương tự có `-=`, `*=`, `/=`, `//=`, `%=`, `**=`.'''),
        dict(id="bk-expr-027", topic="expr", type="concept", level=1,
             q="Biểu thức `x not in lst` cho kết quả `True` khi nào?",
             options=["Khi giá trị của `x` **không** xuất hiện trong `lst`",
                      "Khi `lst` là list rỗng, bất kể `x` là gì và ngược lại thì `False`",
                      "Khi `x` xuất hiện trong `lst` ít nhất một lần",
                      "Khi `x` và `lst` có kiểu dữ liệu khác nhau"], answer=0,
             explain=r'''`not in` là phủ định của `in`: `24 not in [10, 20, 30]` là `True`, còn `20 not in [10, 20, 30]` là `False`.'''),

        # ---- Mức 2: vận dụng ----
        dict(id="bk-expr-028", topic="expr", type="concept", level=2,
             q="**Ép kiểu** (type casting) là gì?",
             options=["Chuyển một giá trị từ kiểu này sang kiểu khác, ví dụ `int(\"5\")`",
                      "Kiểm tra xem một giá trị thuộc kiểu nào",
                      "Khai báo kiểu cho biến trước khi sử dụng",
                      "Làm tròn một số thực tới số nguyên gần nhất"], answer=0,
             explain=r'''Ép kiểu dùng `int()`, `float()`, `str()`, `bool()`. Kiểm tra kiểu là `type()`. `int(3.99)` cắt phần thập phân chứ không làm tròn.'''),
        dict(id="bk-expr-029", topic="expr", type="concept", level=2,
             q="Biến `s` đang giữ chuỗi `\"2.5\"`. Lệnh nào đổi nó thành số có giá trị 2.5 để tính toán?",
             options=["`float(s)`", "`int(s)`", "`str(s)`", "`type(s)`"], answer=0,
             check=r'''
s = "2.5"
if float(s) == 2.5:
    print("`float(s)`")
''',
             explain=r'''`float("2.5")` cho `2.5`. `int("2.5")` gây `ValueError` vì chuỗi không biểu diễn số nguyên; `str(s)` vẫn là chuỗi; `type(s)` chỉ cho biết kiểu.'''),
        dict(id="bk-expr-030", topic="expr", type="concept", level=2,
             q="`=` và `==` khác nhau như thế nào?",
             options=["`=` gán giá trị cho biến, còn `==` so sánh hai giá trị có bằng nhau không",
                      "`=` so sánh hai giá trị, còn `==` gán giá trị cho biến",
                      "Hai toán tử giống nhau, `==` chỉ là cách viết nhấn mạnh",
                      "`=` dùng cho số, còn `==` dùng cho chuỗi"], answer=0,
             explain=r'''`x = 5` là lệnh gán. `x == 5` là biểu thức so sánh, cho `True` hoặc `False`. Nhầm hai toán tử này là lỗi rất hay gặp trong điều kiện của `if`.'''),
        dict(id="bk-expr-031", topic="expr", type="concept", level=2,
             q="Khi so sánh hai list bằng `<`, Python làm thế nào?",
             options=["So từng cặp phần tử từ trái sang phải, cặp khác nhau đầu tiên quyết định kết quả",
                      "So tổng các phần tử của hai list",
                      "So số phần tử, list ngắn hơn luôn nhỏ hơn",
                      "Báo lỗi vì list không so sánh được"], answer=0,
             explain=r'''`[1, 2, 3] < [1, 2, 4]` là `True` vì cặp khác nhau đầu tiên là `3 < 4`. Độ dài chỉ quyết định khi một list là phần đầu của list kia.'''),
        dict(id="bk-expr-032", topic="expr", type="concept", level=2,
             q="Với số nguyên dương `a`, phép dịch bit `a << 1` cho kết quả gì?",
             options=["`a` nhân 2, vì các bit được dịch sang trái một vị trí",
                      "`a` chia lấy phần nguyên cho 2",
                      "`a` cộng thêm 1",
                      "`True` hoặc `False`, tuỳ `a` có nhỏ hơn 1 hay không"], answer=0,
             explain=r'''Dịch trái một vị trí là thêm một bit 0 vào cuối: `1010` (10) thành `10100` (20). Dịch phải `>>` mới là chia nguyên cho 2. Đừng nhầm `<<` với phép so sánh `<`.'''),
        dict(id="bk-expr-033", topic="expr", type="concept", level=2,
             q="Trong biểu thức `a + b > c and d`, phần nào được tính **đầu tiên**?",
             options=["`a + b`, vì số học được tính trước so sánh và logic",
                      "`c and d`, vì `and` đứng gần cuối biểu thức",
                      "`b > c`, vì so sánh được tính trước số học",
                      "Tính từ trái sang phải, lần lượt từng toán tử"], answer=0,
             explain=r'''Thứ tự ưu tiên: số học → so sánh → logic. Biểu thức được hiểu là `((a + b) > c) and d`.'''),
        dict(id="bk-expr-034", topic="expr", type="concept", level=2,
             q="Trong nhóm toán tử logic, thứ tự ưu tiên từ **cao đến thấp** là gì?",
             options=["`not` rồi `and` rồi `or`", "`and` rồi `or` rồi `not`",
                      "`or` rồi `and` rồi `not`", "Cả ba ngang nhau, tính từ trái sang phải"], answer=0,
             explain=r'''`not a or b and c` được hiểu là `(not a) or (b and c)`. Khi không chắc, hãy thêm ngoặc.'''),
        dict(id="bk-expr-035", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = 5
print(a << 2, a >> 1, ~a)
''',
             options=["20 2 -6", "10 2 -5", "20 2.5 -6", "7 4 -5"], answer=0, verify="stdout",
             explain=r'''`5 << 2` là 5 × 4 = `20`. `5 >> 1` là 5 chia nguyên cho 2 = `2`. `~a` luôn bằng `-a - 1`, tức `-6`.'''),
        dict(id="bk-expr-036", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
print("abc" < "abd", "abc" < "ab", "B" < "a")
''',
             options=["True False True", "True True True", "True False False", "False False True"],
             answer=0, verify="stdout",
             explain=r'''`"c" < "d"` nên vế một đúng. `"ab"` là phần đầu của `"abc"` nên chuỗi dài hơn là chuỗi lớn hơn: vế hai sai. Chữ hoa `B` có mã nhỏ hơn chữ thường `a`: vế ba đúng.'''),
        dict(id="bk-expr-037", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 10
x -= 4
x **= 2
x %= 7
print(x)
''',
             options=["1", "5", "36", "6"], answer=0, verify="stdout",
             explain=r'''`x` lần lượt là 10 → 6 → 36 → `36 % 7 = 1`. Ra `5` là do đọc `**=` thành `*=` (6 × 2 = 12, dư 5).'''),
        dict(id="bk-expr-038", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
lst = [10, 20, 30]
print(25 in lst, 20 in lst, "2" in "123", 2 in [1, [2]])
''',
             options=["False True True False", "False True True True", "False True False False", "True True True False"],
             answer=0, verify="stdout",
             explain=r'''`"2"` là chuỗi con của `"123"`. Còn `[1, [2]]` chỉ có hai phần tử là `1` và list `[2]`; số `2` không phải là phần tử trực tiếp nên `2 in [1, [2]]` là `False`.'''),
        dict(id="bk-expr-039", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(type(3 + 2.0).__name__, type(7 // 2).__name__, type(7 / 7).__name__)
''',
             options=["float int float", "float int int", "int int float", "float float float"],
             answer=0, verify="stdout",
             explain=r'''Cộng `int` với `float` ra `float`. `//` giữa hai `int` ra `int`. `/` luôn ra `float`, kể cả `7 / 7` là `1.0`.'''),
        dict(id="bk-expr-040", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(1 + 2 == 3 and 2 * 2 > 3, not 5 > 3 or 1 > 2)
''',
             options=["True False", "True True", "False False", "False True"], answer=0, verify="stdout",
             explain=r'''Vế một: `3 == 3` và `4 > 3` đều đúng nên `True`. Vế hai: `not True` là `False`, `1 > 2` là `False`, `False or False` là `False`.'''),
        dict(id="bk-expr-041", topic="expr", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 3
y = x
x = x + 2
print(x, y)
''',
             options=["5 3", "5 5", "3 3", "3 5"], answer=0, verify="stdout",
             explain=r'''`y = x` cho `y` gắn với giá trị `3`. Lệnh `x = x + 2` gắn `x` với giá trị mới `5`, không ảnh hưởng tới `y`.'''),

        # ---- Mức 3: nâng cao ----
        dict(id="bk-expr-042", topic="expr", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(2 ** 3 ** 2, (2 ** 3) ** 2)
''',
             options=["512 64", "64 64", "512 512", "64 512"], answer=0, verify="stdout",
             explain=r'''Lũy thừa tính từ phải sang trái: `2 ** 3 ** 2` = `2 ** 9` = `512`. Có ngoặc thì `(2 ** 3) ** 2` = `8 ** 2` = `64`.'''),
        dict(id="bk-expr-043", topic="expr", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = "5"
b = 2
print(a * b + str(b * 2), int(a * b) + b)
''',
             options=["554 57", "104 12", "554 12", "5522 57"], answer=0, verify="stdout",
             explain=r'''`a * b` là lặp chuỗi: `"55"`. Nối với `str(4)` thành `"554"`. `int("55") + 2` là `57`. Ra `12` là do tưởng `a * b` bằng 10.'''),
        dict(id="bk-expr-044", topic="expr", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(10 / 4 * 2, 10 // 4 * 2, 10 % 4 * 2)
''',
             options=["5.0 4 4", "5.0 4 2", "5 4 4", "1.25 1 2"], answer=0, verify="stdout",
             explain=r'''`/`, `//`, `%`, `*` cùng bậc nên tính từ trái sang phải: `2.5 * 2 = 5.0`; `2 * 2 = 4`; `2 * 2 = 4`. Ra `1.25 1 2` là do nhân `4 * 2` trước.'''),
        dict(id="bk-expr-045", topic="expr", type="bug", level=3,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
a = 5
b = "5"
print(a == b, a + b)
''',
             options=["Lỗi TypeError", "In ra: False 10", "In ra: True 10", "In ra: False 55"], answer=0,
             verify="error:TypeError",
             explain=r'''`a == b` không lỗi (cho `False`, vì số khác chuỗi), nhưng `a + b` cộng `int` với `str` nên ném `TypeError`. Lỗi xảy ra trước khi `print` kịp in gì.'''),
        dict(id="bk-expr-046", topic="expr", type="bug", level=3,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
2nd_diem = 8.5
print(2nd_diem)
''',
             options=["Lỗi SyntaxError", "In ra: 8.5", "Lỗi NameError", "Lỗi ValueError"], answer=0,
             verify="error:SyntaxError",
             explain=r'''Tên biến không được bắt đầu bằng chữ số. Đây là lỗi cú pháp, bị phát hiện trước khi chương trình chạy nên không dòng nào được thực thi.'''),
        dict(id="bk-expr-047", topic="expr", type="concept", level=3,
             q="Phát biểu nào **sai**?",
             options=["`-3 ** 2` cho kết quả `9`",
                      "`2 ** 3 ** 2` bằng `2 ** 9`",
                      "`10 - 4 - 3` được tính từ trái sang phải, ra `3`",
                      "`not a == b` có nghĩa là `not (a == b)`"], answer=0,
             check=r'''
if -3 ** 2 == -9 and 2 ** 3 ** 2 == 2 ** 9 and 10 - 4 - 3 == 3:
    print("`-3 ** 2` cho kết quả `9`")
''',
             explain=r'''`**` được tính trước dấu trừ một ngôi nên `-3 ** 2` là `-(3 ** 2)` = `-9`. Muốn ra `9` phải viết `(-3) ** 2`. Ba phát biểu còn lại đều đúng.'''),
        dict(id="bk-expr-048", topic="expr", type="concept", level=3,
             q="`\"10\" < \"9\"` là `True`, còn `10 < 9` là `False`. Vì sao hai kết quả khác nhau?",
             options=["Chuỗi được so từng ký tự (`'1'` đứng trước `'9'`), còn số được so theo giá trị",
                      "Chuỗi được so theo độ dài, chuỗi dài hơn thì nhỏ hơn",
                      "Python tự đổi chuỗi sang số nhưng đọc các chữ số theo thứ tự ngược lại",
                      "So sánh chuỗi bằng `<` luôn cho `True`"], answer=0,
             explain=r'''Với chuỗi, Python so ký tự đầu tiên trước: `'1'` có mã nhỏ hơn `'9'` nên kết luận ngay `"10" < "9"`. Muốn so theo giá trị số, phải ép sang `int` trước.'''),
        dict(id="bk-expr-049", topic="expr", type="concept", level=3,
             q="Kết quả của `7 // 2.0` là gì, và vì sao?",
             options=["`3.0`: vẫn lấy phần nguyên, nhưng có một toán hạng `float` nên kết quả là `float`",
                      "`3`: toán tử `//` luôn trả về `int`",
                      "`3.5`: khi có `float` thì `//` hoạt động như `/`",
                      "Lỗi `TypeError`: `//` chỉ dùng được cho hai số nguyên"], answer=0,
             explain=r'''`//` luôn lấy phần nguyên của thương, nhưng kiểu của kết quả theo quy tắc chung: chỉ cần một toán hạng là `float` thì kết quả là `float`.'''),
        dict(id="bk-expr-050", topic="expr", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = b = 3
b += 1
print(a, b, a == b - 1)
''',
             options=["3 4 True", "4 4 False", "3 4 False", "4 4 True"], answer=0, verify="stdout",
             explain=r'''`a = b = 3` gán cùng giá trị cho hai biến, nhưng sau đó `b += 1` chỉ gắn `b` với giá trị mới `4`; `a` vẫn là `3`. `a == b - 1` là `3 == 3`, tức `True`.'''),
        dict(id="bk-expr-051", topic="expr", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 2
y = 3
x, y = y, x + y
print(x, y)
''',
             options=["3 5", "3 6", "2 5", "3 3"], answer=0, verify="stdout",
             explain=r'''Khi gán nhiều giá trị, **toàn bộ vế phải được tính trước** với giá trị cũ: `(3, 2 + 3)`. Sau đó mới gán `x = 3`, `y = 5`. Ra `3 6` là do tưởng `x` đã đổi thành 3 trước khi tính `x + y`.'''),
        dict(id="bk-expr-052", topic="expr", type="concept", level=3,
             q="Cho `a = 12`. Vì sao `~a` có giá trị `-13`?",
             options=["Vì đảo mọi bit của số nguyên (biểu diễn bù 2) luôn cho kết quả `-a - 1`",
                      "Vì `~` đổi dấu của `a` rồi trừ thêm 2",
                      "Vì `~` đảo thứ tự các bit `1100` thành `0011` rồi đổi dấu",
                      "Vì `~` là phép trừ `a` cho 25"], answer=0,
             explain=r'''Toán tử NOT bit đảo tất cả các bit. Trong biểu diễn bù 2, kết quả đó luôn bằng `-a - 1`: `~12` là `-13`, `~0` là `-1`.'''),
        dict(id="bk-expr-053", topic="expr", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(0.5 + 0.25 == 0.75, 0.1 * 3 == 0.3)
''',
             options=["True False", "True True", "False False", "False True"], answer=0, verify="stdout",
             explain=r'''`0.5` và `0.25` biểu diễn được chính xác trong hệ nhị phân nên tổng đúng bằng `0.75`. `0.1` thì không, nên `0.1 * 3` là `0.30000000000000004`. Vì không đoán trước được, hãy luôn dùng `math.isclose` cho số thực.'''),
    ],
    exercises=[
        dict(id="bk-expr-e01", topic="expr", level=1, mode="function",
             title="Tổng ba chữ số",
             recap=r'''
Với số nguyên không âm `n`: `n % 10` là **chữ số hàng đơn vị**, còn `n // 10` là số thu được khi
**bỏ chữ số hàng đơn vị**. Lặp lại hai thao tác này là tách được từng chữ số.

`//` và `%` giữa hai số nguyên luôn cho kết quả là số nguyên.
''',
             example=r'''
Lấy chữ số hàng chục của một số có hai chữ số trở lên:

```python
def hang_chuc(n):
    return n // 10 % 10      # bỏ hàng đơn vị, rồi lấy chữ số cuối của phần còn lại

print(hang_chuc(472))        # 7
```

`472 // 10` là `47`, rồi `47 % 10` là `7`.
''',
             statement=r'''
Viết hàm `tong_ba_chu_so(n)` nhận số nguyên `n` có đúng ba chữ số (từ 100 đến 999) và trả về
tổng ba chữ số của nó.

Ví dụ: `tong_ba_chu_so(472)` trả về `13` vì 4 + 7 + 2 = 13.

Chỉ dùng `//` và `%`, chưa cần vòng lặp hay chuyển sang chuỗi.
''',
             starter=r'''
def tong_ba_chu_so(n):
    """Trả về tổng ba chữ số của n.

    Tham số:
        n (int): số có đúng ba chữ số, 100 <= n <= 999.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def tong_ba_chu_so(n):
    """Trả về tổng ba chữ số của n."""
    don_vi = n % 10
    chuc = n // 10 % 10
    tram = n // 100
    return tram + chuc + don_vi
''',
             hints=["Chữ số hàng đơn vị là `n % 10`.",
                    "Chữ số hàng chục: bỏ hàng đơn vị bằng `n // 10` rồi lấy `% 10`.",
                    "Với số ba chữ số, chữ số hàng trăm là `n // 100`."],
             tests=[dict(call="tong_ba_chu_so(472)", expect="13"),
                    dict(call="tong_ba_chu_so(100)", expect="1"),
                    dict(call="tong_ba_chu_so(999)", expect="27"),
                    dict(call="tong_ba_chu_so(305)", expect="8"),
                    dict(call="tong_ba_chu_so(120)", expect="3")]),
        dict(id="bk-expr-e02", topic="expr", level=2, mode="function",
             title="So sánh hai phân số",
             recap=r'''
Biểu thức so sánh (`<`, `>`, `==`…) cho ra `True` hoặc `False`, nên có thể `return` thẳng nó mà
không cần `if`.

Phép chia `/` cho kết quả `float`, vốn được lưu **gần đúng**. Khi so sánh các phân số với mẫu
dương, cách an toàn là **nhân chéo** để chỉ làm việc với số nguyên:
`a/b > c/d` tương đương `a * d > c * b` (khi `b > 0` và `d > 0`).
''',
             example=r'''
Kiểm tra hai phân số có bằng nhau không, không dùng phép chia:

```python
def bang_nhau(a, b, c, d):
    # a/b == c/d  <=>  a * d == c * b   (b, d khác 0)
    return a * d == c * b

print(bang_nhau(1, 2, 3, 6))   # True
print(bang_nhau(2, 3, 3, 4))   # False
```

Nhân chéo biến phép so sánh hai số thực thành so sánh hai số nguyên, nên không bao giờ bị sai số.
''',
             statement=r'''
Viết hàm `phan_so_lon_hon(a, b, c, d)` trả về `True` nếu phân số `a/b` **lớn hơn hẳn** phân số
`c/d`, ngược lại trả về `False`. Biết `a`, `c` là số nguyên bất kỳ và `b`, `d` là số nguyên dương.

Ví dụ: `phan_so_lon_hon(3, 4, 2, 3)` trả về `True` vì 3/4 = 0,75 lớn hơn 2/3 ≈ 0,667;
`phan_so_lon_hon(1, 2, 2, 4)` trả về `False` vì hai phân số bằng nhau.

Viết thân hàm bằng **một** lệnh `return`, chỉ dùng phép nhân và so sánh số nguyên.
''',
             starter=r'''
def phan_so_lon_hon(a, b, c, d):
    """Trả về True nếu a/b > c/d, ngược lại False.

    Tham số:
        a, c (int): tử số, có thể âm.
        b, d (int): mẫu số, luôn dương.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def phan_so_lon_hon(a, b, c, d):
    """Trả về True nếu a/b > c/d, ngược lại False."""
    # b, d dương nên nhân chéo không làm đổi chiều bất đẳng thức
    return a * d > c * b
''',
             hints=["Nhân cả hai vế của `a/b > c/d` với `b * d` (là số dương) thì chiều bất đẳng thức không đổi.",
                    "Sau khi rút gọn, bất đẳng thức trở thành `a * d > c * b`.",
                    "Bản thân biểu thức so sánh đã là `True`/`False`, chỉ cần `return` nó."],
             tests=[dict(call="phan_so_lon_hon(3, 4, 2, 3)", expect="True"),
                    dict(call="phan_so_lon_hon(2, 3, 3, 4)", expect="False"),
                    dict(call="phan_so_lon_hon(1, 2, 2, 4)", expect="False"),
                    dict(call="phan_so_lon_hon(-1, 2, -2, 3)", expect="True"),
                    dict(call="phan_so_lon_hon(0, 5, -1, 7)", expect="True"),
                    dict(call="phan_so_lon_hon(1, 3, 333333, 1000000)", expect="True"),
                    dict(call="phan_so_lon_hon(5, 1, 10, 2)", expect="False")]),
        dict(id="bk-expr-e03", topic="expr", level=3, mode="stdin",
             title="Thuê xe đưa đón",
             recap=r'''
`n // k` là **thương làm tròn xuống**. Muốn **làm tròn lên** (ví dụ số xe phải thuê để chở đủ
người) mà không dùng `if`, dùng công thức `(n + k - 1) // k` với `n`, `k` nguyên dương.

`input()` luôn trả về chuỗi, phải ép kiểu bằng `int(...)` trước khi tính. `print()` in một giá trị
`bool` thành chữ `True` hoặc `False`.
''',
             example=r'''
Một hộp chứa được 6 quả trứng. Cần bao nhiêu hộp để đựng `n` quả, và hộp cuối còn trống mấy chỗ?

```python
n = int(input())                 # ví dụ 20
hop = (n + 6 - 1) // 6           # (20 + 5) // 6 = 4 hộp
trong = hop * 6 - n              # 24 - 20 = 4 chỗ trống
print(hop)
print(trong)
```

Với `n = 18`: `(18 + 5) // 6 = 3` hộp, vừa khít nên trống `0` chỗ. Nếu chỉ viết `n // 6` thì với
`n = 20` sẽ ra 3 hộp, thiếu chỗ cho 2 quả.
''',
             statement=r'''
Lớp có `n` sinh viên đi tham quan, mỗi xe chở được tối đa `k` người. Nhà trường thuê **ít xe nhất**
đủ chở cả lớp.

**Input:** hai dòng, dòng 1 là `n`, dòng 2 là `k` (số nguyên dương).

**Output:** ba dòng:

1. Số xe cần thuê.
2. Tổng số chỗ còn trống trên các xe.
3. `True` nếu mọi xe đều chở đủ `k` người, ngược lại `False`.

Ví dụ, với input

```text
45
16
```

chương trình in ra

```text
3
3
False
```

vì cần 3 xe (48 chỗ) cho 45 người, trống 3 chỗ. Hãy làm **không dùng `if`**. Đọc dữ liệu bằng
`input()` không kèm lời nhắc và chỉ in đúng ba dòng trên.
''',
             starter=r'''
n = int(input())
k = int(input())

# Viết code của bạn ở đây
''',
             solution=r'''
n = int(input())
k = int(input())

so_xe = (n + k - 1) // k      # chia làm tròn lên
cho_trong = so_xe * k - n
print(so_xe)
print(cho_trong)
print(cho_trong == 0)         # mọi xe đều đầy khi không còn chỗ trống
''',
             hints=["`n // k` làm tròn xuống, có thể thiếu xe. Thử công thức `(n + k - 1) // k`.",
                    "Tổng số chỗ là `so_xe * k`; trừ đi `n` người là số chỗ trống.",
                    "Mọi xe đều đầy đúng khi số chỗ trống bằng 0: `print(cho_trong == 0)`."],
             tests=[dict(stdin="45\n16\n", stdout="3\n3\nFalse\n"),
                    dict(stdin="48\n16\n", stdout="3\n0\nTrue\n"),
                    dict(stdin="1\n30\n", stdout="1\n29\nFalse\n"),
                    dict(stdin="7\n1\n", stdout="7\n0\nTrue\n"),
                    dict(stdin="100\n45\n", stdout="3\n35\nFalse\n"),
                    dict(stdin="30\n30\n", stdout="1\n0\nTrue\n")]),
    ],
)


def gen_chia_nguyen_du(rng):
    """Thương nguyên và số dư với số liệu ngẫu nhiên."""
    b = rng.randint(3, 9)
    thuong = rng.randint(2, 7)
    du = rng.randint(1, b - 1)
    a = b * thuong + du
    if rng.random() < 0.5:
        code = f"print({a} // {b}, {a} % {b})"
        sai = [f"{du} {thuong}", f"{a / b} {du}", f"{thuong + 1} {du}", f"{thuong} {b - du}",
               f"{thuong} {du}.0", f"{thuong - 1} {du + b}"]
        explain = f"{a} = {b} × {thuong} + {du}, nên `//` cho thương nguyên `{thuong}` và `%` cho số dư `{du}`."
    else:
        code = f"x = {a}\nprint(x // {b} * {b}, x - x % {b})"
        sai = [f"{a} {a}", f"{thuong} {a - du}", f"{a - du} {du}", f"{a} {a - du}", f"{thuong * b} {thuong}"]
        explain = (f"`x // {b}` là `{thuong}`, nhân lại với {b} được `{thuong * b}`. `x % {b}` là `{du}` nên "
                   f"`x - x % {b}` cũng là `{a - du}`: cả hai đều là bội của {b} lớn nhất không vượt quá {a}.")
    opts, ans = options(run(code), sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=1, explain=explain)


def gen_uu_tien(rng):
    """Độ ưu tiên toán tử: đáp án nhiễu là kết quả của các cách đặt ngoặc sai."""
    a, b, c = rng.randint(2, 9), rng.randint(2, 5), rng.randint(2, 4)
    forms = [
        (f"{a} + {b} * {c} ** 2", [(a + b) * c ** 2, a + (b * c) ** 2, ((a + b) * c) ** 2, a + b * c * 2],
         f"`**` trước ({c} ** 2 = {c ** 2}), rồi `*` ({b} × {c ** 2} = {b * c ** 2}), cuối cùng mới `+`."),
        (f"{a * c + 1} - {a} * {c} + {b}", [(a * c + 1 - a) * c + b, a * c + 1 - a * (c + b), (a * c + 1 - a) * (c + b)],
         f"`*` trước ({a} × {c} = {a * c}), sau đó `-` và `+` cùng bậc nên tính từ trái sang phải."),
        (f"-{b} ** 2 + {a * 2}", [b ** 2 + a * 2, -(b ** (2 + a * 2)), b ** 2 - a * 2, -(b * 2) + a * 2],
         f"`**` ưu tiên hơn dấu trừ một ngôi nên `-{b} ** 2` là `-({b} ** 2)` = `{-(b ** 2)}`."),
        (f"{a + 10} % {b + 2} * {c}", [(a + 10) % ((b + 2) * c), (a + 10) // (b + 2) * c, (a + 10) % (b + 2) + c],
         f"`%` và `*` cùng bậc nên tính từ trái sang phải: lấy dư trước ({a + 10} % {b + 2} = {(a + 10) % (b + 2)}) rồi mới nhân {c}."),
        (f"2 ** {c} ** 2", [(2 ** c) ** 2, 2 * c * 2, 2 ** (c * 2) + 1, 2 ** c * 2],
         f"Lũy thừa tính từ **phải sang trái**: `{c} ** 2` = {c ** 2} trước, rồi `2 ** {c ** 2}`."),
    ]
    expr, wrong, explain = rng.choice(forms)
    code = f"print({expr})"
    dung = run(code)
    extra = [int(dung) + 1, int(dung) - 1, int(dung) + 2, int(dung) * 2]
    opts, ans = options(dung, wrong + extra)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2, explain=explain)


def gen_ep_kieu(rng):
    """Chuỗi nhân/cộng so với ép kiểu rồi tính; int() cắt phần thập phân."""
    d = rng.randint(2, 9)
    k = rng.randint(2, 4)
    form = rng.randrange(3)
    if form == 0:
        code = f'a = "{d}"\nb = {k}\nprint(a * b, int(a) * b)'
        rep = str(d) * k
        sai = [f"{d * k} {d * k}", f"{rep} {rep}", f"{d * k} {rep}", f"{rep} {d + k}", f"{d}{k} {d * k}"]
        explain = (f'`a` là chuỗi nên `a * b` **lặp chuỗi** {k} lần thành `"{rep}"`; '
                   f'`int(a) * b` mới là phép nhân số: {d} × {k} = {d * k}.')
        level = 1
    elif form == 1:
        code = f'x = "{d}"\ny = "{k}"\nprint(x + y, int(x) + int(y))'
        sai = [f"{d + k} {d + k}", f"{d}{k} {d}{k}", f"{d + k} {d}{k}", f"{d}{k} {d * k}", f"{k}{d} {d + k}"]
        explain = (f'Cộng hai chuỗi là **nối chuỗi**: `"{d}" + "{k}"` thành `"{d}{k}"`. Ép sang `int` '
                   f'rồi cộng mới là phép cộng số: {d} + {k} = {d + k}.')
        level = 1
    else:
        f_ = rng.choice([1.5, 2.7, 3.9, 4.6, 5.8, 6.5, 7.9, 8.6])
        n = int(f_)
        code = f'n = int({f_})\nm = int("{d}") + n\nprint(n, m)'
        sai = [f"{n + 1} {d + n + 1}", f"{f_} {round(d + f_, 1)}", f"{n} {d}{n}", f"{n}.0 {d + n}",
               f"{n + 1} {d + n}", f"{n} {d * 10 + n}"]
        explain = (f"`int({f_})` **cắt bỏ** phần thập phân (không làm tròn) nên `n` là {n}; "
                   f'`int("{d}") + n` là phép cộng số: {d} + {n} = {d + n}.')
        level = 2
    opts, ans = options(run(code), sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=level, explain=explain)


def _vi_sao_nho_hon(a, b):
    """Giải thích ngắn vì sao a < b đúng/sai khi so từng phần tử (dùng cho chuỗi và list)."""
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            return f"vị trí {i}: `{x!r}` {'<' if x < y else '>'} `{y!r}`"
    if len(a) == len(b):
        return "hai vế bằng nhau nên `<` sai"
    return "vế trái là phần đầu của vế phải" if len(a) < len(b) else "vế phải là phần đầu của vế trái"


def gen_so_sanh(rng):
    """So sánh chuỗi (theo mã Unicode) hoặc list (từng phần tử) với dữ liệu ngẫu nhiên."""
    if rng.random() < 0.6:
        words = ["apple", "Apple", "banana", "Banana", "cat", "car", "ab", "abc", "10", "9", "2", "100", "Zoo", "zoo"]
        pairs = []
        while len(pairs) < 3:
            a, b = rng.sample(words, 2)
            if (a, b) not in pairs:
                pairs.append((a, b))
        code = "print(" + ", ".join(f'"{a}" < "{b}"' for a, b in pairs) + ")"
        theo_do_dai = " ".join(str(len(a) < len(b)) for a, b in pairs)
        bo_hoa_thuong = " ".join(str(a.lower() < b.lower()) for a, b in pairs)
        meo = "Chuỗi được so từng ký tự theo mã Unicode: chữ số < chữ hoa < chữ thường."
    else:
        pairs = []
        while len(pairs) < 3:
            a = [rng.randint(1, 5) for _ in range(rng.randint(2, 3))]
            b = list(a)
            kieu = rng.randrange(3)
            if kieu == 0:
                i = rng.randrange(len(b))
                b[i] += rng.choice([-1, 1])
            elif kieu == 1:
                b = b[:-1]
            else:
                b = b + [rng.randint(0, 3)]
            pairs.append((a, b))
        code = "print(" + ", ".join(f"{a} < {b}" for a, b in pairs) + ")"
        theo_do_dai = " ".join(str(len(a) < len(b)) for a, b in pairs)
        bo_hoa_thuong = " ".join(str(sum(a) < sum(b)) for a, b in pairs)
        meo = "List được so từng phần tử từ trái sang phải; cặp khác nhau đầu tiên quyết định kết quả."
    dung = run(code)
    vals = dung.split()
    sai = []
    for i in range(3):
        v = list(vals)
        v[i] = "False" if v[i] == "True" else "True"
        sai.append(" ".join(v))
    sai += [theo_do_dai, bo_hoa_thuong, " ".join("False" if v == "True" else "True" for v in vals)]
    chi_tiet = "; ".join(_vi_sao_nho_hon(a, b) for a, b in pairs)
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2,
                explain=f"{meo} Từng cặp: {chi_tiet}.")


def gen_gan_kem(rng):
    """Chuỗi lệnh gán kèm tính toán; nhiễu là bỏ sót một bước, nhầm //= với /=, làm ngược thứ tự."""
    x0 = rng.randint(6, 20)
    ops = rng.sample(["+=", "-=", "*=", "//=", "%="], 3)
    vals = [rng.randint(2, 5) for _ in ops]

    def chay(x, buoc, nham_chia=False):
        trace = [x]
        for op, v in buoc:
            if op == "+=":
                x = x + v
            elif op == "-=":
                x = x - v
            elif op == "*=":
                x = x * v
            elif op == "//=":
                x = x / v if nham_chia else x // v
            else:
                x = x % v
            trace.append(x)
        return x, trace

    buoc = list(zip(ops, vals))
    code = "\n".join([f"x = {x0}"] + [f"x {op} {v}" for op, v in buoc] + ["print(x)"])
    dung = run(code)
    _, trace = chay(x0, buoc)
    sai = [chay(x0, buoc[:-1])[0], chay(x0, buoc[1:])[0], chay(x0, list(reversed(buoc)))[0]]
    if "//=" in ops:
        sai.insert(0, chay(x0, buoc, nham_chia=True)[0])
    sai += [int(dung) + 1, int(dung) - 1, x0]
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2,
                explain="Theo dõi `x` sau từng dòng: " + " → ".join(str(t) for t in trace)
                        + ". Mỗi lệnh `x op= v` nghĩa là `x = x op v`, thực hiện lần lượt từ trên xuống.")


def gen_bit(rng):
    """Toán tử bit với số ngẫu nhiên; giải thích bằng biểu diễn nhị phân."""
    a = rng.randint(5, 15)
    b = rng.choice([v for v in range(3, 16) if v != a])
    if rng.random() < 0.55:
        code = f"a = {a}\nb = {b}\nprint(a & b, a | b, a ^ b)"
        sai = [f"{a | b} {a & b} {a ^ b}", f"{a & b} {a | b} {a | b}", f"{a & b} {a + b} {a ^ b}",
               f"{a & b} {a | b} {abs(a - b)}", f"{a and b} {a or b} {a ^ b}"]
        explain = (f"`{a}` = `{a:04b}`, `{b}` = `{b:04b}`. AND giữ bit 1 ở cả hai: `{a & b:04b}` = {a & b}; "
                   f"OR giữ bit 1 ở ít nhất một bên: `{a | b:04b}` = {a | b}; "
                   f"XOR giữ bit khác nhau: `{a ^ b:04b}` = {a ^ b}.")
        level = 2
    else:
        k = rng.randint(1, 2)
        code = f"a = {a}\nprint(a << {k}, a >> {k}, ~a)"
        sai = [f"{a >> k} {a << k} {~a}", f"{a * k} {a // k} {~a}", f"{a << k} {a >> k} {-a}",
               f"{a << k} {a / 2 ** k} {~a}", f"{a + k} {a - k} {-a - 1}"]
        explain = (f"`{a}` = `{a:b}`. Dịch trái {k} bit là nhân {2 ** k}: {a << k}; dịch phải {k} bit là "
                   f"chia nguyên cho {2 ** k}: {a >> k}; `~a` luôn bằng `-a - 1` = {~a}.")
        level = 3
    opts, ans = options(run(code), sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=level, explain=explain)


GENERATORS = [gen_chia_nguyen_du, gen_uu_tien, gen_ep_kieu, gen_so_sanh, gen_gan_kem, gen_bit]
