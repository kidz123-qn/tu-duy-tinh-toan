DAY = dict(
    day=1,
    theory=[
        dict(h="Biến, kiểu dữ liệu và kiểu động", md=r'''
**Biến** (variable) là một cái **tên gắn với một giá trị** trong bộ nhớ, để lát nữa gọi lại giá trị
đó bằng tên. Lệnh gán `tên = biểu thức` chạy theo hai bước: Python **tính vế phải trước**, rồi gắn
tên ở vế trái vào kết quả. Vì vậy dấu `=` không có nghĩa "bằng nhau" như trong toán, mà là "từ giờ
tên này chỉ giá trị này".

```python
x = 5
x = x + 1        # tính vế phải trước: 5 + 1 = 6, rồi x chỉ sang 6
print(x)         # 6
```

Mỗi giá trị thuộc một **kiểu dữ liệu** (data type). Kiểu cho biết giá trị đó là loại gì và làm được
những phép toán nào: số thì cộng trừ nhân chia, chuỗi thì nối và cắt.

| Kiểu | Ví dụ |
|---|---|
| `int`, `float` | `5`, `3.14` |
| `bool` | `True`, `False` |
| `str` | `'Hello'`, `"It's a good day"` |
| `list`, `tuple` | `[1, 2, 3]`, `(1, 2, 3)` |
| `set`, `dict` | `{'Math', 'English'}`, `{'name': 'Alice', 'age': 25}` |
| `NoneType` | `None` |

Python dùng **kiểu động** (dynamic typing): bạn không khai báo kiểu cho biến. Kiểu thuộc về **giá
trị**, còn biến chỉ là cái tên, nên cùng một tên có thể lần lượt chỉ các giá trị khác kiểu. Hàm
`type()` cho biết kiểu của giá trị mà biến đang chỉ tới.

```python
x = 5            # x đang là int
x = "Hello"      # giờ x là str
a = b = c = 0    # gán cùng một giá trị
m, n = 1, 2.5    # gán nhiều giá trị một lúc
print(type(n))   # <class 'float'>
```

Tên biến chỉ gồm chữ cái, chữ số và dấu `_`; không bắt đầu bằng chữ số; phân biệt hoa thường
(`myVar` khác `myvar`); không trùng **từ khóa** (những từ Python dành riêng như `if`, `for`).
'''),
        dict(h="Ép kiểu (type casting)", md=r'''
Cùng một ký hiệu nhưng kiểu khác nhau thì phép toán khác nhau: `5 + 2` là cộng số ra `7`, còn
`"5" + "2"` là nối chuỗi ra `'52'`. Vì vậy trước khi tính toán phải bảo đảm giá trị **đúng kiểu**.
**Ép kiểu** (type casting) là tạo ra một giá trị kiểu khác từ giá trị đang có, bằng các hàm `int()`,
`float()`, `str()`, `bool()`.

```python
int("42")       # 42
int(3.99)       # 3    -> cắt phần thập phân, KHÔNG làm tròn
float("2")      # 2.0
str(18)         # '18'
int("2.5")      # ValueError: chuỗi không phải số nguyên
```

Hai điều cần nhớ về `int()`:

- Với số thực, `int()` **cắt bỏ** phần thập phân chứ không làm tròn: `int(3.99)` là `3`,
  `int(-3.99)` là `-3`.
- Với chuỗi, chuỗi phải viết đúng dạng một số nguyên. `"2.5"` có dấu chấm nên `int("2.5")` lỗi; muốn
  lấy phần nguyên phải đi hai bước: `int(float("2.5"))` cho `2`.

Python **không tự đổi kiểu** giữa chuỗi và số, vì nó không đoán được bạn muốn cộng hay muốn nối:

```python
"Tuổi: " + 18        # TypeError
"Tuổi: " + str(18)   # 'Tuổi: 18'
"ab" * 3             # 'ababab'  (chuỗi nhân số nguyên = lặp chuỗi)
```

> ⚠️ `"5" * 2` là `'55'`, không phải `10`. Đây là lỗi kinh điển khi quên ép kiểu dữ liệu nhập vào.
'''),
        dict(h="Toán tử số học", md=r'''
Cộng `+`, trừ `-`, nhân `*` giống trong toán. Bốn toán tử dưới đây mới là chỗ cần chú ý:

| Toán tử | Ý nghĩa | Ví dụ |
|---|---|---|
| `/` | Chia thường, **luôn ra `float`** | `7 / 2` → `3.5`, `6 / 2` → `3.0` |
| `//` | Chia lấy phần nguyên (làm tròn **xuống**) | `7 // 2` → `3`, `-7 // 2` → `-4` |
| `%` | Chia lấy dư | `7 % 2` → `1`, `-7 % 2` → `1` |
| `**` | Lũy thừa | `2 ** 3` → `8` |

`//` và `%` đi thành một cặp, đúng như phép chia có dư đã học ở tiểu học: 7 chia 2 **được 3, dư 1**,
nên `7 // 2` là `3` và `7 % 2` là `1`. Hai kết quả luôn thỏa `a == (a // b) * b + a % b`.

Cặp này xuất hiện trong rất nhiều bài, vì thương và số dư trả lời được nhiều câu hỏi quen thuộc:

```python
n = 3725
print(n % 2 == 0)      # False -> kiểm tra chẵn lẻ
print(n % 10)          # 5     -> chữ số hàng đơn vị
print(n // 10)         # 372   -> bỏ chữ số hàng đơn vị
print(n // 60, n % 60) # 62 5  -> 3725 giây = 62 phút 5 giây
```

- `n` chia hết cho `k` nghĩa là số dư bằng 0: `n % k == 0`. Số chẵn là số có `n % 2 == 0`.
- Chia cho 10 thì số dư là chữ số cuối, còn thương là phần đứng trước chữ số cuối.
- Khi đổi đơn vị, thương là số đơn vị lớn (phút), số dư là phần lẻ còn lại (giây).

Về kiểu của kết quả: `/` luôn cho `float`, kể cả khi chia hết. `//` và `%` cho `int` khi cả hai
**toán hạng** (hai giá trị đứng hai bên toán tử) là `int`; chỉ cần một bên là `float` thì kết quả là
`float`, ví dụ `7 // 2.0` cho `3.0`.

> ⚠️ Với số âm, `//` làm tròn **xuống** (về phía số nhỏ hơn) chứ không cắt bỏ phần thập phân:
> `-7 / 2` là `-3.5`, làm tròn xuống thành `-4`. Số dư khi đó là `-7 - (-4) * 2 = 1`.
'''),
        dict(h="So sánh và logic", md=r'''
Toán tử so sánh (`==`, `!=`, `<`, `<=`, `>`, `>=`) đặt một câu hỏi đúng sai và luôn cho kết quả kiểu
`bool`: `True` hoặc `False`. Nhớ rằng `=` là gán, `==` mới là so sánh bằng.

So sánh hai số nguyên thì quen rồi. Ba trường hợp sau dễ sai hơn:

- **Số thực**: máy tính lưu số thực ở dạng gần đúng, nên `0.1 + 0.2` thực ra là
  `0.30000000000000004` và `0.1 + 0.2 == 0.3` là `False`. Đừng so số thực bằng `==`; dùng
  `math.isclose(a, b)` (cần `import math`).
- **Chuỗi**: so **từng cặp ký tự từ trái sang phải** theo mã Unicode và dừng ngay ở cặp khác nhau
  đầu tiên. Thứ tự mã: chữ số < chữ hoa < chữ thường. Nếu một chuỗi hết trước khi gặp cặp khác nhau
  thì chuỗi ngắn hơn (nó là tiền tố của chuỗi kia) nhỏ hơn.
- **List/tuple**: cùng cách đó, so từng cặp phần tử từ trái sang phải.

```python
"apple" < "banana"       # True
"Apple" < "apple"        # True  (chữ hoa nhỏ hơn chữ thường)
"abc" < "abcd"           # True
"10" < "9"               # True  (so ký tự '1' với '9')
[1, 2, 3] < [1, 2, 4]    # True
(1, 2) < (1, 2, 0)       # True  (dãy ngắn hơn và là tiền tố)
```

Xem kỹ dòng `"10" < "9"`: đây là hai chuỗi, nên Python so ký tự đầu `'1'` với `'9'`, thấy `'1'` nhỏ
hơn và kết luận luôn, không hề xét giá trị số 10 và 9. Muốn so theo giá trị số thì ép kiểu trước:
`int("10") < int("9")` là `False`.

**Toán tử logic** ghép nhiều câu hỏi đúng sai lại với nhau:

| Biểu thức | Là `True` khi |
|---|---|
| `a and b` | **Cả hai** bên đều đúng |
| `a or b` | **Ít nhất một** bên đúng |
| `not a` | `a` sai (`not` đảo ngược giá trị) |

```python
score, absence = 7, 1
print(score >= 5 and absence < 3)   # True
```

Ở đây `7 >= 5` đúng và `1 < 3` cũng đúng, nên `and` cho `True`.
'''),
        dict(h="Toán tử bit, gán và thành viên", md=r'''
Máy tính lưu số nguyên dưới dạng **nhị phân**: một dãy các **bit**, mỗi bit là 0 hoặc 1. Ví dụ 12
viết là `1100` (8 + 4 + 0 + 0) và 10 viết là `1010` (8 + 0 + 2 + 0). **Toán tử bit** (bitwise) làm
việc trên từng bit: xếp hai số thẳng cột rồi xét từng cột một.

| Toán tử | Quy tắc cho mỗi cột |
|---|---|
| `&` (AND) | Ra 1 khi **cả hai** bit là 1 |
| `\|` (OR) | Ra 1 khi **ít nhất một** bit là 1 |
| `^` (XOR) | Ra 1 khi hai bit **khác nhau** |
| `~` (NOT) | Đảo mọi bit; kết quả luôn bằng `-a - 1` |
| `<<`, `>>` | Dịch cả dãy bit sang trái, sang phải |

```python
a = 12          # 1100
b = 10          # 1010
print(a & b)    # 1000 -> 8
print(a | b)    # 1110 -> 14
print(a ^ b)    # 0110 -> 6
print(~a)       # -13   (~a luôn bằng -a - 1)
print(a >> 2)   # 0011 -> 3   (chia nguyên cho 4)
print(a << 1)   # 11000 -> 24 (nhân 2)
```

Với `a & b`, đi từng cột từ trái sang: cột (1, 1) ra 1, cột (1, 0) ra 0, cột (0, 1) ra 0, cột (0, 0)
ra 0, được `1000` tức là 8. Dịch trái một vị trí là thêm một số 0 vào cuối nên giá trị **gấp đôi**;
dịch phải một vị trí là bỏ bit cuối nên giá trị bị **chia nguyên cho 2**.

**Gán kèm tính toán** là cách viết gọn: `x += 3` nghĩa là `x = x + 3`, tức lấy giá trị hiện tại của
`x`, cộng 3, rồi gán lại cho `x`. Tương tự có `-=`, `*=`, `/=`, `//=`, `%=`, `**=`.

**Thành viên**: `in` và `not in` hỏi một giá trị có nằm trong list, tuple, chuỗi... hay không, và
cho kết quả `bool`. Với chuỗi, `in` tìm **chuỗi con** liền nhau và có phân biệt hoa thường.

```python
20 in [10, 20, 30]         # True
"Hello" in "Hello World"   # True  (chuỗi con)
"hello" in "Hello World"   # False (phân biệt hoa thường)
```
'''),
        dict(h="Độ ưu tiên toán tử", md=r'''
Một biểu thức có nhiều toán tử thì phải có quy ước phép nào làm trước, giống "nhân chia trước, cộng
trừ sau" trong toán. Quy ước đó gọi là **độ ưu tiên** (precedence): toán tử có độ ưu tiên cao hơn
được tính trước. Khi biểu thức không có ngoặc, Python tính theo thứ tự từ trên xuống:

| Ưu tiên | Nhóm | Toán tử |
|---|---|---|
| 1 (cao nhất) | Ngoặc | `( )` |
| 2 | Lũy thừa | `**` |
| 3 | Dấu một ngôi | `-a`, `+a`, `~a` |
| 4 | Nhân, chia | `*`, `/`, `//`, `%` |
| 5 | Cộng, trừ | `+`, `-` |
| 6 | Dịch bit | `<<`, `>>` |
| 7 | Bit | `&` rồi `^` rồi `\|` |
| 8 | So sánh, thành viên | `<`, `<=`, `>`, `>=`, `==`, `!=`, `in`, `is` |
| 9 (thấp nhất) | Logic | `not` rồi `and` rồi `or` |

```python
2 + 3 * 2 ** 2        # 2 + 3 * 4 = 14
-2 ** 2               # -(2 ** 2) = -4
2 ** 3 ** 2           # 2 ** 9 = 512 (lũy thừa tính từ phải sang trái)
not 3 > 5 or 1 == 2   # (not False) or False = True
```

Cách tính dòng đầu, mỗi bước làm phép có độ ưu tiên cao nhất còn lại:

1. `**` trước: `2 ** 2` là 4, biểu thức còn `2 + 3 * 4`.
2. Rồi tới `*`: `3 * 4` là 12, còn `2 + 12`.
3. Cuối cùng là `+`: được 14.

Dòng cuối: so sánh làm trước logic, nên `3 > 5` thành `False` và `1 == 2` thành `False`. Sau đó
`not` trước `or`: `(not False) or False` là `True`.

Các toán tử **cùng mức** được tính từ trái sang phải: `20 - 5 - 3` là `(20 - 5) - 3 = 12`. Riêng
`**` tính từ phải sang trái.

> ⚠️ `**` được tính trước dấu trừ đứng đầu số, nên `-2 ** 2` là `-4`. Muốn bình phương số âm phải
> viết `(-2) ** 2`.

Cách nhớ: **số học → bit → so sánh → logic**. Không chắc thì thêm ngoặc: phần trong ngoặc luôn được
tính trước, và biểu thức cũng dễ đọc hơn.
'''),
    ],
    pitfalls=[
        r'''`/` luôn trả về `float`: `6 / 2` là `3.0` chứ không phải `3`. Cần số nguyên thì dùng `//`.''',
        r'''`-2 ** 2` là `-4` vì `**` được tính trước dấu trừ. Muốn bình phương số âm phải viết `(-2) ** 2`.''',
        r'''`int(3.99)` là `3` (cắt bỏ, không làm tròn), còn `int("2.5")` gây `ValueError`.''',
        r'''`"Tuổi: " + 18` gây `TypeError`; phải `str(18)`. Ngược lại `"ab" * 3` hợp lệ và cho `'ababab'`.''',
        r'''So sánh chuỗi là so theo ký tự: `"10" < "9"` là `True`. Muốn so theo giá trị số thì ép sang `int` trước.''',
        r'''Đừng so sánh số thực bằng `==`: `0.1 + 0.2 == 0.3` là `False`. Dùng `math.isclose`.''',
        r'''Với số âm, `//` làm tròn xuống: `-7 // 2` là `-4` (không phải `-3`) và `-7 % 2` là `1`.''',
    ],
    quiz=[
        dict(id="d01-q01", topic="expr", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
print(7 / 2, 7 // 2, 7 % 2)
''',
             options=["3.5 3 1", "3.5 3.5 1", "3 3 1", "3.5 3 0.5"], answer=0, verify="stdout",
             explain=r'''`/` chia thường ra `3.5`, `//` lấy phần nguyên ra `3`, `%` lấy số dư ra `1`.'''),
        dict(id="d01-q02", topic="expr", type="concept",
             q="Giá trị của biểu thức `10 / 5` thuộc kiểu dữ liệu nào?",
             options=["float", "int", "bool", "str"], answer=0,
             check=r'''
print(type(10 / 5).__name__)
''',
             explain=r'''Toán tử `/` luôn trả về `float`, kể cả khi chia hết: `10 / 5` là `2.0`. Muốn `int` phải dùng `//`.'''),
        dict(id="d01-q03", topic="expr", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
print(2 + 3 * 2 ** 2)
''',
             options=["14", "20", "38", "100"], answer=0, verify="stdout",
             explain=r'''Thứ tự: `**` trước (`2 ** 2 = 4`), rồi `*` (`3 * 4 = 12`), cuối cùng `+` (`2 + 12 = 14`). Kết quả 20 là do cộng trước.'''),
        dict(id="d01-q04", topic="expr", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
print(-2 ** 2, (-2) ** 2)
''',
             options=["-4 4", "4 4", "-4 -4", "4 -4"], answer=0, verify="stdout",
             explain=r'''`**` ưu tiên hơn dấu trừ một ngôi nên `-2 ** 2` là `-(2 ** 2) = -4`. Có ngoặc thì mới là `(-2) * (-2) = 4`.'''),
        dict(id="d01-q05", topic="expr", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
a = "12"
b = 3
print(a * b)
''',
             options=["121212", "36", "15", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''`a` là chuỗi nên `a * b` là lặp chuỗi 3 lần: `'121212'`. Muốn ra 36 phải viết `int(a) * b`.'''),
        dict(id="d01-q06", topic="expr", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
tuoi = 18
print("Tuổi: " + tuoi)
''',
             options=["Lỗi TypeError", "In ra: Tuổi: 18", "In ra: Tuổi:18", "Lỗi ValueError"], answer=0,
             verify="error:TypeError",
             explain=r'''Toán tử `+` không nối được `str` với `int` nên Python ném `TypeError`. Sửa: `"Tuổi: " + str(tuoi)` hoặc `print("Tuổi:", tuoi)`.'''),
        dict(id="d01-q07", topic="expr", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
print(int(3.99), int("42") + 1, float("2"))
''',
             options=["3 43 2.0", "4 43 2.0", "3 421 2.0", "3 43 2"], answer=0, verify="stdout",
             explain=r'''`int(3.99)` cắt phần thập phân còn `3` (không làm tròn lên 4). `int("42") + 1` là phép cộng số: `43`. `float("2")` là `2.0`.'''),
        dict(id="d01-q08", topic="expr", type="concept",
             q="Tên nào sau đây là tên biến **hợp lệ** trong Python?",
             options=["_tong2", "2nd_diem", "diem-tb", "for"], answer=0,
             explain=r'''Tên biến chỉ gồm chữ cái, chữ số, dấu `_` và không bắt đầu bằng chữ số. `2nd_diem` bắt đầu bằng số, `diem-tb` chứa dấu trừ, `for` là từ khóa.'''),
        dict(id="d01-q09", topic="expr", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
print(3 in [1, 2, 3], "Hell" in "hello", 4 not in (1, 2))
''',
             options=["True False True", "True True True", "True False False", "False False True"],
             answer=0, verify="stdout",
             explain=r'''`3` có trong list. `"Hell"` không phải chuỗi con của `"hello"` vì phân biệt hoa thường. `4` không có trong tuple nên `not in` cho `True`.'''),
        dict(id="d01-q10", topic="expr", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
a = 5
b = 0
print(a > 3 and b != 0, a > 3 or b != 0, not a > 3)
''',
             options=["False True False", "True True False", "False True True", "False False False"],
             answer=0, verify="stdout",
             explain=r'''`a > 3` là `True`, `b != 0` là `False`. `and` cần cả hai đúng nên `False`; `or` cần một đúng nên `True`; `not a > 3` là `not True` tức `False`.'''),
        dict(id="d01-q11", topic="expr", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 5
x += 3
x *= 2
x //= 3
print(x)
''',
             options=["5", "5.333333333333333", "6", "16"], answer=0, verify="stdout",
             explain=r'''`x` lần lượt là 5 → 8 → 16 → `16 // 3 = 5`. Phương án `5.33...` là do nhầm `//=` với `/=`.'''),
        dict(id="d01-q12", topic="expr", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
print("apple" < "banana", "Zebra" < "apple", "10" < "9")
''',
             options=["True True True", "True False False", "True False True", "True True False"],
             answer=0, verify="stdout",
             explain=r'''Chuỗi được so theo mã Unicode từng ký tự. Chữ hoa `Z` nhỏ hơn chữ thường `a`. Với `"10"` và `"9"`, ký tự `'1'` nhỏ hơn `'9'` nên `"10" < "9"` là `True`.'''),
        dict(id="d01-q13", topic="expr", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
print([1, 2, 3] < [1, 2, 4], (1, 2) < (1, 2, 0), [1, 2, 3] < [1, 2])
''',
             options=["True True False", "True False False", "True True True", "False True False"],
             answer=0, verify="stdout",
             explain=r'''List và tuple được so từng phần tử từ trái sang phải. `3 < 4` nên `True`. `(1, 2)` là tiền tố của `(1, 2, 0)` nên nhỏ hơn. `[1, 2, 3]` dài hơn tiền tố `[1, 2]` nên không nhỏ hơn.'''),
        dict(id="d01-q14", topic="expr", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 0.1 + 0.2
print(x == 0.3)
''',
             options=["False", "True", "0.3", "Lỗi ValueError"], answer=0, verify="stdout",
             explain=r'''Số thực được lưu gần đúng: `0.1 + 0.2` là `0.30000000000000004`. Vì vậy slide khuyên dùng `math.isclose(a, b)` thay cho `==`.'''),
        dict(id="d01-q15", topic="expr", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
a = 12   # 1100
b = 10   # 1010
print(a & b, a | b, a ^ b)
''',
             options=["8 14 6", "8 14 22", "10 22 6", "8 6 14"], answer=0, verify="stdout",
             explain=r'''Tính trên từng bit: `1100 & 1010 = 1000` (8), `1100 | 1010 = 1110` (14), `1100 ^ 1010 = 0110` (6).'''),
        dict(id="d01-q16", topic="expr", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
print(-7 // 2, -7 % 2)
''',
             options=["-4 1", "-3 -1", "-3 1", "-4 -1"], answer=0, verify="stdout",
             explain=r'''`//` làm tròn xuống (về phía âm vô cùng): `-3.5` thành `-4`. Số dư thỏa `a == (a // b) * b + a % b`, tức `-7 == -8 + 1`, nên dư `1`.'''),
    ],
    exercises=[
        dict(id="d01-e01", topic="expr", level=1, mode="function",
             title="Đổi giây thành giờ, phút, giây",
             recap=r'''
`a // b` cho **thương nguyên**, `a % b` cho **số dư**, và luôn có `a == (a // b) * b + a % b`.
Cặp này dùng để đổi đơn vị: lấy `//` để biết được bao nhiêu đơn vị lớn, lấy `%` để biết còn thừa
bao nhiêu đơn vị nhỏ.

Hàm trả về nhiều giá trị bằng cách viết `return x, y, z`; kết quả là một bộ (tuple).
''',
             example=r'''
Đổi số phút thành giờ và phút:

```python
def doi_phut(tong_phut):
    gio = tong_phut // 60      # được bao nhiêu giờ trọn vẹn
    phut = tong_phut % 60      # còn thừa bao nhiêu phút
    return gio, phut

print(doi_phut(135))           # (2, 15)
```

Bài dưới đây làm đúng việc này nhưng có thêm một tầng: giây → phút → giờ.
''',
             statement=r'''
Viết hàm `doi_thoi_gian(tong_giay)` nhận tổng số giây (số nguyên không âm) và trả về bộ ba
`(gio, phut, giay)` tương ứng, trong đó `phut` và `giay` nằm trong khoảng 0 đến 59.

Ví dụ: `doi_thoi_gian(3725)` trả về `(1, 2, 5)` vì 3725 giây = 1 giờ 2 phút 5 giây.

Chỉ dùng `//` và `%`, chưa cần `if` hay vòng lặp.
''',
             starter=r'''
def doi_thoi_gian(tong_giay):
    """Đổi tổng số giây thành giờ, phút, giây.

    Tham số:
        tong_giay (int): số giây, >= 0.
    Trả về:
        tuple: (gio, phut, giay) với 0 <= phut < 60 và 0 <= giay < 60.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def doi_thoi_gian(tong_giay):
    """Đổi tổng số giây thành giờ, phút, giây."""
    gio = tong_giay // 3600
    con_lai = tong_giay % 3600      # số giây còn lại sau khi bỏ phần giờ
    phut = con_lai // 60
    giay = con_lai % 60
    return gio, phut, giay
''',
             hints=["Một giờ có 3600 giây: số giờ là `tong_giay // 3600`.",
                    "Phần giây còn lại sau khi bỏ giờ là `tong_giay % 3600`; làm tương tự với 60 để ra phút và giây.",
                    "Trả về ba giá trị cùng lúc: `return gio, phut, giay`."],
             tests=[dict(call="doi_thoi_gian(3725)", expect="(1, 2, 5)"),
                    dict(call="doi_thoi_gian(0)", expect="(0, 0, 0)"),
                    dict(call="doi_thoi_gian(59)", expect="(0, 0, 59)"),
                    dict(call="doi_thoi_gian(60)", expect="(0, 1, 0)"),
                    dict(call="doi_thoi_gian(3600)", expect="(1, 0, 0)"),
                    dict(call="doi_thoi_gian(86399)", expect="(23, 59, 59)")]),
        dict(id="d01-e02", topic="expr", level=2, mode="function",
             title="Năm nhuận bằng một biểu thức logic",
             recap=r'''
Biểu thức so sánh (`==`, `!=`, `<`…) cho ra `True` hoặc `False`, nên có thể `return` thẳng nó.
"`n` chia hết cho `k`" viết là `n % k == 0`.

`and` đúng khi **cả hai** vế đúng, `or` đúng khi **ít nhất một** vế đúng. `and` được tính trước
`or`; khi ghép cả hai, hãy thêm ngoặc cho rõ ý.
''',
             example=r'''
Kiểm tra một số có chia hết cho 2 hoặc cho 3, nhưng không chia hết cho 6:

```python
def chia_het_2_hoac_3_khong_6(n):
    return (n % 2 == 0 or n % 3 == 0) and n % 6 != 0

print(chia_het_2_hoac_3_khong_6(9))     # True
print(chia_het_2_hoac_3_khong_6(12))    # False
```

Không cần `if`: bản thân biểu thức đã là `True`/`False`. Ngoặc quyết định vế nào được ghép trước.
''',
             statement=r'''
Một năm là **năm nhuận** nếu chia hết cho 4 nhưng không chia hết cho 100, hoặc chia hết cho 400.

Viết hàm `la_nam_nhuan(nam)` trả về `True` nếu `nam` là năm nhuận, ngược lại trả về `False`.

Ví dụ: `la_nam_nhuan(2024)` là `True`, `la_nam_nhuan(1900)` là `False`, `la_nam_nhuan(2000)` là `True`.

Thử thách: viết thân hàm chỉ bằng **một** lệnh `return` với `%`, `==`, `!=`, `and`, `or`.
''',
             starter=r'''
def la_nam_nhuan(nam):
    """Trả về True nếu nam là năm nhuận, ngược lại False.

    Tham số:
        nam (int): năm dương lịch, > 0.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def la_nam_nhuan(nam):
    """Trả về True nếu nam là năm nhuận, ngược lại False."""
    return (nam % 4 == 0 and nam % 100 != 0) or nam % 400 == 0
''',
             hints=["\"Chia hết cho 4\" viết là `nam % 4 == 0`.",
                    "Ghép hai vế bằng `or`: vế một là \"chia hết cho 4 `and` không chia hết cho 100\", vế hai là \"chia hết cho 400\".",
                    "Biểu thức so sánh đã cho ra `True`/`False`, nên có thể `return` thẳng biểu thức, không cần `if`."],
             tests=[dict(call="la_nam_nhuan(2024)", expect="True"),
                    dict(call="la_nam_nhuan(2023)", expect="False"),
                    dict(call="la_nam_nhuan(1900)", expect="False"),
                    dict(call="la_nam_nhuan(2000)", expect="True"),
                    dict(call="la_nam_nhuan(2100)", expect="False"),
                    dict(call="la_nam_nhuan(4)", expect="True")]),
        dict(id="d01-e03", topic="expr", level=3, mode="stdin",
             title="Máy ATM trả tiền",
             recap=r'''
`input()` luôn trả về **chuỗi**; muốn tính toán phải ép kiểu: `n = int(input())`.

Khi chia một số thành nhiều "gói" từ lớn đến nhỏ: dùng `//` để biết lấy được mấy gói, rồi dùng `%`
để cập nhật phần còn lại trước khi xét gói nhỏ hơn.

`print(a, b)` in các giá trị cách nhau **một dấu cách**.
''',
             example=r'''
Đổi số ngày thành tuần và ngày lẻ:

```python
n = int(input())          # ví dụ nhập 17
tuan = n // 7             # 2
n = n % 7                 # còn lại 3 ngày
print("tuan:", tuan)      # tuan: 2
print("ngay:", n)         # ngay: 3
```

Điểm mấu chốt là dòng `n = n % 7`: sau khi lấy phần lớn, **cập nhật lại** số còn phải chia.
''',
             statement=r'''
Một máy ATM có các mệnh giá 500000, 200000, 100000, 50000 và 10000 đồng. Máy luôn trả bằng
**ít tờ nhất**, tức là ưu tiên mệnh giá lớn trước.

**Input:** một dòng chứa số nguyên dương `n` là số tiền cần rút (`n` chia hết cho 10000).

**Output:** 5 dòng, mỗi dòng có dạng `<mệnh giá>: <số tờ>`, theo thứ tự mệnh giá giảm dần.

Ví dụ, với input

```text
1880000
```

chương trình in ra

```text
500000: 3
200000: 1
100000: 1
50000: 1
10000: 3
```

Lưu ý: đọc dữ liệu bằng `input()` **không kèm lời nhắc**, và chỉ in đúng 5 dòng trên.
''',
             starter=r'''
n = int(input())

# Viết code của bạn ở đây: dùng // để lấy số tờ, % để lấy số tiền còn lại
''',
             solution=r'''
n = int(input())

to_500 = n // 500000
n = n % 500000          # số tiền còn lại sau khi trả tờ 500000
to_200 = n // 200000
n = n % 200000
to_100 = n // 100000
n = n % 100000
to_50 = n // 50000
n = n % 50000
to_10 = n // 10000

print("500000:", to_500)
print("200000:", to_200)
print("100000:", to_100)
print("50000:", to_50)
print("10000:", to_10)
''',
             hints=["Số tờ 500000 là `n // 500000`. Sau đó số tiền còn phải trả là `n % 500000`.",
                    "Lặp lại đúng cặp thao tác đó cho 200000, 100000, 50000, 10000, mỗi lần cập nhật lại `n`.",
                    "`print(\"500000:\", to_500)` tự chèn một dấu cách giữa hai giá trị, đúng định dạng đề yêu cầu."],
             tests=[dict(stdin="1880000\n", stdout="500000: 3\n200000: 1\n100000: 1\n50000: 1\n10000: 3\n"),
                    dict(stdin="10000\n", stdout="500000: 0\n200000: 0\n100000: 0\n50000: 0\n10000: 1\n"),
                    dict(stdin="500000\n", stdout="500000: 1\n200000: 0\n100000: 0\n50000: 0\n10000: 0\n"),
                    dict(stdin="490000\n", stdout="500000: 0\n200000: 2\n100000: 0\n50000: 1\n10000: 4\n"),
                    dict(stdin="2360000\n", stdout="500000: 4\n200000: 1\n100000: 1\n50000: 1\n10000: 1\n"),
                    dict(stdin="300000\n", stdout="500000: 0\n200000: 1\n100000: 1\n50000: 0\n10000: 0\n")]),
    ],
)
