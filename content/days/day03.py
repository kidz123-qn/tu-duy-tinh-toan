DAY = dict(
    day=3,
    theory=[
        dict(h="Câu lệnh if, else, elif", md=r'''
Cho tới giờ chương trình của bạn chạy các lệnh lần lượt từ trên xuống, lần nào cũng y như nhau.
**Rẽ nhánh** (branching) cho chương trình khả năng *chọn*: tuỳ dữ liệu mà làm việc này hay việc
kia, giống câu "nếu trời mưa thì mang ô".

Một lệnh `if` có hai phần:

- **Điều kiện**: một biểu thức có giá trị `True` hoặc `False` (gọi là **biểu thức Boolean**), ví dụ
  `score >= 50`. Sau điều kiện phải có dấu `:`.
- **Khối lệnh** (block): các dòng **thụt lề** ngay bên dưới. Python nhìn mức thụt lề để biết dòng
  nào thuộc khối.

```python
score = 42
if score >= 50:
    print("Đạt")      # trong khối: chỉ chạy khi điều kiện là True
print("Hết")          # không thụt lề nên nằm ngoài khối: luôn chạy
```

`42 >= 50` là `False` nên Python bỏ qua cả khối và chỉ in `Hết`.

Khi có nhiều hơn hai khả năng, nối thêm `elif` (viết tắt của "else if": nếu không thì xét tiếp điều
kiện này) và `else` (mọi trường hợp còn lại):

```python
score = 82

if score >= 90:
    print("Xuất sắc")
elif score >= 70:
    print("Giỏi")        # nhánh này chạy
elif score >= 50:
    print("Đạt")
else:
    print("Trượt")
```

Python hỏi từng điều kiện **theo thứ tự từ trên xuống**:

1. `82 >= 90`? Sai, nên xét tiếp nhánh dưới.
2. `82 >= 70`? Đúng: in `Giỏi` rồi **thoát khỏi cả chuỗi**.
3. Hai nhánh còn lại không được xét nữa, dù `82 >= 50` cũng đúng.

Vậy một chuỗi `if – elif – else` chạy **nhiều nhất một nhánh**: nhánh có điều kiện đúng đầu tiên.

- `if` đứng đầu và chỉ có một; `elif` có thể có nhiều; `else` là tuỳ chọn và đứng cuối.
- `else` **không có điều kiện**; nó chạy khi mọi điều kiện phía trên đều sai.

> Tới được nhánh `elif score >= 70` nghĩa là `score >= 90` đã sai. Vì vậy nhánh này tự động mang
> nghĩa "từ 70 đến dưới 90", không cần viết `70 <= score < 90`.

Điều kiện có thể là biến Boolean (`if is_rainy:`), phép so sánh, hoặc ghép bằng `and`, `or`, `not`.
'''),
        dict(h="Nhiều if khác gì chuỗi if–elif?", md=r'''
Hai đoạn dưới đây chỉ khác nhau một chữ `elif`, nhưng Python hiểu rất khác:

- Mỗi chữ `if` **mở ra một lệnh mới**, không liên quan gì tới lệnh `if` phía trên. Có bao nhiêu lệnh
  `if` thì bấy nhiêu điều kiện được kiểm tra, điều kiện nào đúng thì khối đó chạy.
- `elif` thì **thuộc về** lệnh `if` phía trên nó: chỉ được xét khi các điều kiện trước đều sai.

```python
x = 0
if x == 0:
    print("x is 0!")
if x == 0:
    print("still 0!")      # vẫn chạy vì đây là một lệnh if mới
```

Đoạn trên in hai dòng. Đoạn dưới chỉ in một dòng:

```python
x = 0
if x == 0:
    print("x is 0!")
elif x == 0:
    print("still 0!")      # không chạy: nhánh trên đã được chọn
```

| Tình huống | Nên dùng |
|---|---|
| Các khả năng **loại trừ nhau**, chỉ một cái xảy ra (xếp loại điểm; số âm, bằng 0 hay dương) | Chuỗi `if – elif – else` |
| Các việc **độc lập**, có thể cùng xảy ra (chia hết cho 2 thì in một dòng, chia hết cho 3 thì in thêm dòng nữa) | Nhiều lệnh `if` riêng |

Vì chuỗi `if – elif` chỉ chạy nhánh đúng đầu tiên nên **thứ tự điều kiện rất quan trọng**:

```python
score = 95
if score >= 50:
    print("Đạt")           # 95 >= 50 đúng nên dừng ở đây
elif score >= 90:
    print("Xuất sắc")      # không bao giờ tới được
```

Điểm nào từ 90 trở lên thì cũng từ 50 trở lên, nên điều kiện rộng đứng trước đã "nuốt" hết phần của
điều kiện hẹp. Cách xếp đúng: điều kiện **hẹp trước, rộng sau** (với ngưỡng kiểu "từ … trở lên" thì
ngưỡng cao đứng trước).
'''),
        dict(h="Rẽ nhánh lồng nhau", md=r'''
Bên trong một khối lệnh có thể đặt tiếp một lệnh `if` khác; ta gọi là rẽ nhánh **lồng nhau**
(nested). Nó hợp với quyết định có hai tầng: biết trời có mưa không rồi mới hỏi tiếp trời có lạnh
không. Mỗi tầng lồng thụt thêm một mức lề.

```python
if raining:
    if freezing:
        print("Áo khoác chống nước")
    else:
        print("Mang ô")
else:
    if freezing:
        print("Áo ấm")
    else:
        print("Áo len mỏng")
```

Cách đọc là đi từ ngoài vào trong. Thử với `raining = True`, `freezing = False`:

1. `if raining` đúng, nên vào khối thụt một mức bên dưới nó. Toàn bộ phần `else` ngoài cùng bị bỏ qua.
2. Trong khối đó, `if freezing` sai, nên chạy `else` cùng mức với nó: in `Mang ô`.

Mỗi `else` thuộc về lệnh `if` **thẳng cột với nó** (cùng mức thụt lề) gần nhất ở phía trên.

> ⚠️ Thụt lệch một mức là `else` đổi chủ. Python không báo lỗi, chương trình vẫn chạy nhưng làm việc
> khác với ý bạn.

Một lệnh `if` nằm trong lệnh `if` khác nghĩa là "cả hai điều kiện cùng đúng", nên đoạn trên tương
đương với chuỗi phẳng dùng `and`:

```python
if raining and freezing:
    print("Áo khoác chống nước")
elif raining and not freezing:
    print("Mang ô")
elif not raining and freezing:
    print("Áo ấm")
else:
    print("Áo len mỏng")
```

Bản lồng nhau đi theo đúng cách ta suy nghĩ; bản phẳng cho thấy ngay đủ bốn trường hợp. Hai bản cho
cùng kết quả, hãy chọn bản bạn thấy dễ đọc hơn.
'''),
        dict(h="Cấu trúc chương trình và luồng chương trình", md=r'''
Có hai cách nhìn một chương trình. Trước khi có `if` hai cách này trùng nhau, từ giờ thì không:

- **Cấu trúc chương trình** (program structure): những gì được viết trong tệp. Nó cố định và chứa
  **mọi** nhánh.
- **Luồng chương trình** (program flow): thứ tự các lệnh **thực sự chạy** trong một lần chạy cụ thể.
  Nó phụ thuộc dữ liệu và mỗi lần chỉ đi qua **một** nhánh.

> Cấu trúc giống tấm bản đồ có mọi con đường. Luồng là con đường bạn thực sự đi trong một chuyến.

| | Cấu trúc chương trình | Luồng chương trình |
|---|---|---|
| Là gì | Cách mã được trình bày trong tệp | Thứ tự lệnh thực sự chạy |
| Phạm vi | Mọi khả năng qua nhiều lần chạy | Điều xảy ra trong **một** lần chạy |

```python
a = 5              # (1)
if a == 0:         # (2)
    b = a + 1      # (3)
print(b)           # (4)
```

Cấu trúc có bốn lệnh. Luồng của lần chạy này là (1) → (2) → (4): điều kiện sai nên lệnh (3) có mặt
trong tệp nhưng được thực thi **0 lần**.

Hệ quả quan trọng: biến chỉ được tạo khi lệnh gán tương ứng **thật sự chạy**. Lệnh (3) không chạy
nên `b` chưa hề tồn tại, và lệnh (4) báo `NameError: name 'b' is not defined`. Nếu `a` là 0 thì
chương trình lại chạy bình thường, nên loại lỗi này dễ lọt khi bạn chỉ thử một bộ dữ liệu.

Cách phòng: gán giá trị ban đầu cho biến **trước** lệnh `if`, hoặc bảo đảm nhánh nào cũng gán cho
nó (thêm `else`).
'''),
        dict(h="Truy vết (trace) và theo dõi (watch) bằng print", md=r'''
Khi chương trình cho kết quả sai, bạn không nhìn thấy nó đã đi nhánh nào và các biến đang mang giá
trị gì. Cách đơn giản nhất là chèn thêm `print` để chương trình tự "kể" lại luồng chạy của nó. Có
hai kiểu, trả lời hai câu hỏi khác nhau:

| | Truy vết (trace) | Theo dõi (watch) |
|---|---|---|
| Trả lời câu hỏi | Chương trình **đã đi qua đâu**? | Biến đang **mang giá trị gì**? |
| Đặt `print` ở | **Đầu mỗi khối** có thể bị bỏ qua | **Ngay sau lệnh gán** |
| In ra | Một câu cố định như `"trong if"` | Tên biến kèm giá trị của nó |

```python
print("trước if")                 # TRACE
if x_score > y_score:
    print("trong if")             # TRACE
    winner = "x"
    print("winner =", winner)     # WATCH
else:
    print("trong else")           # TRACE
    winner = "y"
    print("winner =", winner)     # WATCH
print("sau if")                   # TRACE
```

Giả sử màn hình hiện:

```text
trước if
trong else
winner = y
sau if
```

Đọc các dòng này ta biết chương trình đã vào nhánh `else`, tức là `x_score > y_score` sai. Nếu bạn
nghĩ x phải thắng thì chỗ cần xem lại là hai điểm số hoặc điều kiện, không phải lệnh gán `winner`.

Gỡ lỗi xong nhớ **xoá các lệnh `print` này**, vì bài chấm tự động so từng ký tự chương trình in ra.
`print` hợp để kiểm tra nhanh đoạn mã nhỏ; với hệ thống lớn thì ưu tiên debugger và logging.
'''),
        dict(h="Kiểm thử: quy tắc 1–2–0 và phủ mọi nhánh", md=r'''
**Kiểm thử** (testing) là chạy chương trình với dữ liệu cụ thể rồi so **kết quả thực tế** với
**kết quả mong đợi** mà bạn tự tính tay từ đề bài. Mỗi bộ gồm dữ liệu vào và kết quả mong đợi là một
**ca kiểm thử** (test case). Không thể thử mọi giá trị, nên phải chọn ít ca mà dễ làm lộ lỗi nhất.
Quy tắc **1–2–0** giúp chọn nhanh:

- **1 ca cơ sở** (base): kịch bản phổ biến nhất, để biết chương trình chạy đúng trong tình huống
  bình thường.
- **2 ca biên** (boundary): một ca ngay **tại** ngưỡng và một ca ngay **ngoài** ngưỡng. Lỗi hay nằm
  ở đây nhất, ví dụ nhầm `<=` với `<` thì chỉ sai đúng tại ngưỡng.
- **0 ca ngoại lai** (outliers): tạm bỏ qua dữ liệu hiếm hoặc không hợp lệ, như số giờ âm.

```python
def weekly_pay(hours, rate):
    if hours <= 40:
        return hours * rate
    overtime = hours - 40
    return 40 * rate + overtime * rate * 1.5

# 1 cơ sở:  weekly_pay(30, 50) == 1500
# 2 biên:   weekly_pay(40, 50) == 2000   và   weekly_pay(41, 50) == 2075
```

Ngưỡng ở đây là 40 giờ. Ca 40 thử trường hợp vừa chạm ngưỡng, chưa có giờ làm thêm. Ca 41 thử giờ
đầu tiên vượt ngưỡng, được trả gấp rưỡi: 2000 + 1 × 50 × 1.5 = 2075. Nếu chỉ thử ca 30 thì hai dòng
tính làm thêm chưa hề chạy, có sai cũng không ai biết.

Đó là lý do cần **phủ mọi nhánh**: mỗi nhánh là một đoạn code riêng, nhánh nào chưa chạy thử thì
chưa biết đúng hay sai.

- Chuỗi `if – elif – else` có 4 nhánh cần ít nhất 4 ca, mỗi ca rơi vào một nhánh.
- `if` lồng theo hai điều kiện cần cả 4 tổ hợp `(True, True)`, `(True, False)`, `(False, True)`,
  `(False, False)`.

Có hai kiểu kiểm thử, khác nhau ở chỗ bạn dựa vào đâu để chọn ca:

- **Hộp đen** (black box): chỉ dựa vào **đặc tả** (bản mô tả hàm phải làm gì), không xem nội dung hàm.
- **Hộp kính** (glass box): dựa vào cả đặc tả lẫn mã nguồn, ví dụ đọc code thấy ba nhánh nên viết ba ca.

> ⚠️ Qua hết các ca thử chỉ cho biết chương trình đúng **với những ca đó**, không chứng minh được nó
> đúng với mọi dữ liệu.
'''),
    ],
    pitfalls=[
        r'''Trong chuỗi `if – elif`, chỉ nhánh đúng **đầu tiên** chạy. Đặt điều kiện rộng (`score >= 50`) lên trước sẽ "nuốt" các nhánh hẹp hơn phía sau.''',
        r'''Nhiều `if` liên tiếp không phải là `elif`: mọi `if` có điều kiện đúng đều chạy, nên có thể in ra nhiều dòng.''',
        r'''Biến gán trong một nhánh chỉ tồn tại nếu nhánh đó chạy. Dùng biến ở sau `if` mà nhánh không chạy sẽ gặp `NameError`.''',
        r'''Nhầm `>` với `>=` ở ngưỡng là lỗi phổ biến nhất của rẽ nhánh. Luôn thử đúng giá trị tại ngưỡng (ca biên).''',
        r'''`=` là gán, `==` là so sánh: `if x = 5:` là lỗi cú pháp.''',
        r'''Lệnh thụt lề sai mức sẽ thuộc về khối khác. Lệnh không thụt lề đứng sau `if` luôn chạy, bất kể điều kiện.''',
    ],
    quiz=[
        dict(id="d03-q01", topic="cond", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
score = 70
if score >= 90:
    print("Excellent!")
elif score >= 70:
    print("Good job!")
elif score >= 50:
    print("Pass.")
else:
    print("Fail.")
''',
             options=["Good job!", "Pass.", "Good job!\nPass.", "Excellent!"], answer=0, verify="stdout",
             explain=r'''`70 >= 90` sai, `70 >= 70` đúng nên in `Good job!` rồi bỏ qua phần còn lại. Dù `70 >= 50` cũng đúng, nhánh đó không được xét nữa.'''),
        dict(id="d03-q02", topic="cond", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 0
if x == 0:
    print("A")
if x == 0:
    print("B")
elif x == 0:
    print("C")
else:
    print("D")
''',
             options=["A\nB", "A", "A\nB\nC", "A\nB\nD"], answer=0, verify="stdout",
             explain=r'''Có hai lệnh `if` độc lập. Lệnh thứ nhất in `A`. Lệnh thứ hai là một chuỗi `if – elif – else` riêng: nhánh `if` đúng nên in `B` và bỏ qua `elif`, `else`.'''),
        dict(id="d03-q03", topic="cond", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
diem = 95
if diem >= 50:
    xep_loai = "Đạt"
elif diem >= 70:
    xep_loai = "Giỏi"
elif diem >= 90:
    xep_loai = "Xuất sắc"
else:
    xep_loai = "Trượt"
print(xep_loai)
''',
             options=["Đạt", "Xuất sắc", "Giỏi", "Trượt"], answer=0, verify="stdout",
             explain=r'''Điều kiện được xét từ trên xuống và `95 >= 50` đã đúng ngay từ đầu, nên các nhánh sau không bao giờ được xét. Phải sắp ngưỡng từ cao xuống thấp.'''),
        dict(id="d03-q04", topic="cond", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
a = 5
if a == 0:
    b = a + 1
print(b)
''',
             options=["Lỗi NameError", "In ra: 6", "In ra: 0", "In ra: None"], answer=0,
             verify="error:NameError",
             explain=r'''Điều kiện sai nên lệnh gán `b = a + 1` không chạy, biến `b` chưa từng được tạo. Biến chỉ tồn tại khi lệnh gán thật sự được thực thi.'''),
        dict(id="d03-q05", topic="cond", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
raining = False
freezing = True
if raining:
    if freezing:
        print("Áo khoác chống nước")
    else:
        print("Mang ô")
else:
    if freezing:
        print("Áo ấm")
    else:
        print("Áo len mỏng")
''',
             options=["Áo ấm", "Mang ô", "Áo len mỏng", "Áo khoác chống nước"], answer=0, verify="stdout",
             explain=r'''`raining` sai nên đi vào `else` ngoài cùng. Trong đó `freezing` đúng nên in `Áo ấm`.'''),
        dict(id="d03-q06", topic="cond", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 7
if x % 2 == 0:
    print("chẵn")
    print("chia hết cho 2")
print("xong")
''',
             options=["xong", "chẵn\nchia hết cho 2\nxong", "chia hết cho 2\nxong", "(không in gì)"],
             answer=0, verify="stdout",
             explain=r'''7 là số lẻ nên cả khối thụt lề (hai lệnh `print`) bị bỏ qua. `print("xong")` không thụt lề nên nằm ngoài `if` và luôn chạy.'''),
        dict(id="d03-q07", topic="cond", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
x_score = 3
y_score = 3
print("before if")
if x_score > y_score:
    print("inside if")
    winner = "x"
else:
    print("inside else")
    winner = "y"
print("after if", winner)
''',
             options=["before if\ninside else\nafter if y", "before if\ninside if\nafter if x",
                      "before if\nafter if y", "before if\ninside if\ninside else\nafter if y"],
             answer=0, verify="stdout",
             explain=r'''`3 > 3` là `False` nên chương trình đi vào `else`. Các dòng truy vết cho thấy đúng đường đi đó. Mỗi lần chạy chỉ đi một nhánh, không bao giờ cả hai.'''),
        dict(id="d03-q08", topic="cond", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
temp = 12
is_rainy = True
is_windy = False
if temp < 10 and is_rainy:
    print("A")
if is_windy or not is_rainy:
    print("B")
if temp >= 10 and not is_windy:
    print("C")
''',
             options=["C", "A\nC", "B\nC", "(không in gì)"], answer=0, verify="stdout",
             explain=r'''`12 < 10` sai nên không in `A`. `is_windy` sai và `not is_rainy` sai nên không in `B`. `12 >= 10` đúng và `not is_windy` đúng nên in `C`.'''),
        dict(id="d03-q09", topic="cond", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def weekly_pay(hours, rate):
    if hours <= 40:
        return hours * rate
    overtime = hours - 40
    return 40 * rate + overtime * rate * 1.5

print(weekly_pay(40, 50), weekly_pay(42, 50))
''',
             options=["2000 2150.0", "2000 2150", "3000.0 3150.0", "2000 2100"], answer=0, verify="stdout",
             explain=r'''Tại ngưỡng 40 giờ, nhánh `hours <= 40` chạy: `40 * 50 = 2000` (số nguyên). Với 42 giờ: `2000 + 2 * 50 * 1.5 = 2150.0`, là `float` vì có nhân với `1.5`.'''),
        dict(id="d03-q10", topic="cond", type="concept",
             q="Cần **ít nhất** bao nhiêu ca kiểm thử để mọi nhánh của đoạn code sau đều được chạy?",
             code=r'''
if co_ve:
    if tuoi < 6:
        print("Miễn phí")
    elif tuoi < 18:
        print("Vé trẻ em")
    else:
        print("Vé người lớn")
else:
    print("Không được vào")
''',
             options=["4", "3", "6", "2"], answer=0,
             explain=r'''Có 4 nhánh in ra kết quả: ba nhánh theo tuổi khi `co_ve` đúng và một nhánh khi `co_ve` sai. Mỗi lần chạy chỉ đi một nhánh nên cần 4 ca. Không cần 6 ca vì khi `co_ve` sai thì tuổi không ảnh hưởng.'''),
        dict(id="d03-q11", topic="cond", type="concept",
             q="Phí gửi xe: gửi **không quá 2 giờ** thì 5000 đồng, quá 2 giờ thì 10000 đồng (số giờ là số nguyên). Theo quy tắc 1–2–0, hai ca **biên** nên chọn là gì?",
             options=["gio = 2 và gio = 3", "gio = 1 và gio = 10", "gio = -1 và gio = 1000", "gio = 0 và gio = 1"],
             answer=0,
             explain=r'''Hai ca biên là ngay **tại** ngưỡng (2 giờ) và ngay **ngoài** ngưỡng (3 giờ), nơi dễ nhầm `<` với `<=`. Giá trị âm hay cực lớn là ca ngoại lai, tạm bỏ qua.'''),
        dict(id="d03-q12", topic="cond", type="concept",
             q="Bạn viết các ca kiểm thử cho một hàm **chỉ dựa vào đặc tả**, không xem mã nguồn của hàm. Đây là kiểu kiểm thử nào?",
             options=["Hộp đen (black box)", "Hộp kính (glass box)", "Truy vết (trace)", "Theo dõi (watch)"],
             answer=0,
             explain=r'''Hộp đen: không biết nội dung hàm, tạo ca thử chỉ từ đặc tả. Hộp kính: biết nội dung hàm và dùng cả mã nguồn để chọn ca thử. Trace và watch là kỹ thuật gỡ lỗi bằng `print`.'''),
        dict(id="d03-q13", topic="cond", type="concept",
             q="Trong đoạn code sau, lệnh `print` nào đóng vai trò **theo dõi (watch)**?",
             code=r'''
print("truoc if")                 # (1)
if x_score > y_score:
    print("trong if")             # (2)
    winner = "x"
    print("winner =", winner)     # (3)
print("sau if")                   # (4)
''',
             options=["(3)", "(1)", "(2)", "(4)"], answer=0,
             explain=r'''Watch là in **giá trị của biến** ngay sau lệnh gán, ở đây là dòng (3). Các dòng (1), (2), (4) chỉ đánh dấu vị trí để biết luồng chạy qua đâu, đó là trace.'''),
        dict(id="d03-q14", topic="cond", type="concept",
             q="Chạy chương trình sau **một lần**. Lệnh `print(\"odd\")` được thực thi bao nhiêu lần?",
             code=r'''
x = 10
if x % 2 == 0:
    print("even")
else:
    print("odd")
''',
             options=["0 lần", "1 lần", "2 lần", "Tuỳ từng lần chạy"], answer=0,
             explain=r'''`print("odd")` có trong **cấu trúc** chương trình, nhưng **luồng** của lần chạy này đi vào nhánh `if` (10 chẵn) nên lệnh đó được thực thi 0 lần.'''),
        dict(id="d03-q15", topic="cond", type="bug",
             q="Đoạn code sau cần in `Đạt` khi điểm **từ 5 trở lên**. Lỗi nằm ở đâu?",
             code=r'''
diem = 5
if diem > 5:
    print("Đạt")
else:
    print("Trượt")
''',
             options=["Điều kiện phải là diem >= 5, vì ca biên diem = 5 đang bị xếp Trượt",
                      "Thiếu dấu hai chấm sau else",
                      "Phải dùng elif thay cho else",
                      "Hai lệnh print phải thụt lề 8 dấu cách"],
             answer=0,
             check=r'''
diem = 5
if diem > 5:
    kq = "Đạt"
else:
    kq = "Trượt"
if kq == "Trượt" and diem >= 5:
    print("Điều kiện phải là diem >= 5, vì ca biên diem = 5 đang bị xếp Trượt")
''',
             explain=r'''Cú pháp hoàn toàn đúng; lỗi là lỗi logic ở ngưỡng: `5 > 5` sai nên điểm 5 bị in `Trượt`. Đây là lý do quy tắc 1–2–0 yêu cầu thử đúng giá trị tại ngưỡng.'''),
    ],
    exercises=[
        dict(id="d03-e01", topic="cond", level=1, mode="function",
             title="Xếp loại học lực",
             recap=r'''
Chuỗi `if – elif – else` kiểm tra điều kiện **theo thứ tự từ trên xuống** và chỉ chạy **một** nhánh:
gặp điều kiện đúng đầu tiên thì bỏ qua phần còn lại. Vì thế khi xét các ngưỡng, hãy xét từ ngưỡng
**cao xuống thấp**: tới `elif diem >= 70` thì chắc chắn `diem < 90` rồi.

`return` kết thúc hàm ngay, nên mỗi nhánh có thể `return` thẳng kết quả.
''',
             example=r'''
Phân loại nhiệt độ: từ 30 độ trở lên là "Nóng", từ 20 đến dưới 30 là "Mát", dưới 20 là "Lạnh":

```python
def thoi_tiet(t):
    if t >= 30:
        return "Nóng"
    elif t >= 20:          # tới đây đã biết t < 30
        return "Mát"
    else:
        return "Lạnh"

print(thoi_tiet(30), thoi_tiet(25), thoi_tiet(19))   # Nóng Mát Lạnh
```

Nếu đảo thứ tự, đặt `t >= 20` lên trước, thì 35 độ cũng thành "Mát".
''',
             statement=r'''
Viết hàm `xep_loai(diem)` trả về xếp loại học lực theo thang điểm 100 của slide Bài 4:

| Điểm | Xếp loại |
|---|---|
| 90 – 100 | `"Xuất sắc"` |
| 70 – 89 | `"Giỏi"` |
| 50 – 69 | `"Đạt"` |
| Dưới 50 | `"Trượt"` |

Ví dụ: `xep_loai(82)` trả về `"Giỏi"`, `xep_loai(90)` trả về `"Xuất sắc"`.
''',
             starter=r'''
def xep_loai(diem):
    """Trả về xếp loại học lực ứng với điểm.

    Tham số:
        diem (int): điểm số, 0 <= diem <= 100.
    Trả về:
        str: "Xuất sắc", "Giỏi", "Đạt" hoặc "Trượt".
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def xep_loai(diem):
    """Trả về xếp loại học lực ứng với điểm."""
    if diem >= 90:
        return "Xuất sắc"
    elif diem >= 70:
        return "Giỏi"
    elif diem >= 50:
        return "Đạt"
    else:
        return "Trượt"
''',
             hints=["Dùng một chuỗi `if – elif – elif – else`, xét ngưỡng từ cao xuống thấp.",
                    "Đến nhánh `elif diem >= 70` thì chắc chắn `diem < 90` rồi, không cần viết `diem < 90 and ...`.",
                    "Hàm phải `return` chuỗi kết quả, không phải `print`."],
             tests=[dict(call="xep_loai(82)", expect="'Giỏi'"),
                    dict(call="xep_loai(90)", expect="'Xuất sắc'"),
                    dict(call="xep_loai(89)", expect="'Giỏi'"),
                    dict(call="xep_loai(70)", expect="'Giỏi'"),
                    dict(call="xep_loai(69)", expect="'Đạt'"),
                    dict(call="xep_loai(50)", expect="'Đạt'"),
                    dict(call="xep_loai(49)", expect="'Trượt'"),
                    dict(call="xep_loai(0)", expect="'Trượt'"),
                    dict(call="xep_loai(100)", expect="'Xuất sắc'")]),
        dict(id="d03-e02", topic="cond", level=2, mode="function",
             title="Cước taxi theo bậc",
             recap=r'''
Tính tiền theo bậc: mỗi nhánh `if/elif` ứng với một khoảng giá trị; trong nhánh, cộng tiền **đầy
đủ** của các bậc thấp hơn rồi cộng phần thuộc bậc hiện tại.

Quy tắc kiểm thử **1–2–0**: 1 ca thông thường, 2 ca ở biên (đúng ngưỡng và ngay sau ngưỡng), tạm bỏ
qua ca bất thường. Mỗi ngưỡng trong đề là một chỗ cần thử.
''',
             example=r'''
Giá vé gửi xe: 2 giờ đầu 5000 đồng, mỗi giờ sau đó 3000 đồng (số giờ nguyên, ít nhất 1):

```python
def phi_gui_xe(gio):
    if gio <= 2:
        return 5000
    else:
        return 5000 + (gio - 2) * 3000     # bậc 1 trọn vẹn + phần vượt quá 2 giờ

print(phi_gui_xe(2), phi_gui_xe(3), phi_gui_xe(5))   # 5000 8000 14000
```

Ca biên cần thử: `gio = 2` (đúng ngưỡng) và `gio = 3` (ngay sau ngưỡng).
''',
             statement=r'''
Một hãng taxi tính cước theo quãng đường `km` (số nguyên, `km` ≥ 1) như sau:

- 1 km đầu tiên: 12000 đồng.
- Từ km thứ 2 đến km thứ 30: mỗi km 10000 đồng.
- Từ km thứ 31 trở đi: mỗi km 8000 đồng.

Viết hàm `cuoc_taxi(km)` trả về tổng số tiền phải trả (số nguyên).

Ví dụ: `cuoc_taxi(5)` trả về `52000` vì 12000 + 4 × 10000.

Trước khi code, hãy tự viết ra các ca thử theo quy tắc 1–2–0: ngưỡng của bài này nằm ở đâu?
''',
             starter=r'''
def cuoc_taxi(km):
    """Trả về cước taxi (đồng) cho quãng đường km.

    Tham số:
        km (int): quãng đường, km >= 1.
    Trả về:
        int: số tiền phải trả.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def cuoc_taxi(km):
    """Trả về cước taxi (đồng) cho quãng đường km."""
    if km <= 1:
        return 12000
    elif km <= 30:
        return 12000 + (km - 1) * 10000
    else:
        # 1 km đầu + 29 km giá 10000 + phần vượt quá 30 km giá 8000
        return 12000 + 29 * 10000 + (km - 30) * 8000
''',
             hints=["Có ba trường hợp: `km <= 1`, `km <= 30`, và còn lại. Viết thành `if – elif – else`.",
                    "Ở bậc hai, số km tính giá 10000 là `km - 1` (đã trừ km đầu tiên).",
                    "Ở bậc ba, 30 km đầu luôn tốn `12000 + 29 * 10000`; phần còn lại là `(km - 30) * 8000`."],
             tests=[dict(call="cuoc_taxi(5)", expect="52000"),
                    dict(call="cuoc_taxi(1)", expect="12000"),
                    dict(call="cuoc_taxi(2)", expect="22000"),
                    dict(call="cuoc_taxi(30)", expect="302000"),
                    dict(call="cuoc_taxi(31)", expect="310000"),
                    dict(call="cuoc_taxi(40)", expect="382000")]),
        dict(id="d03-e03", topic="cond", level=3, mode="stdin",
             title="Phân loại tam giác",
             recap=r'''
Khi các trường hợp có **thứ tự ưu tiên**, đặt trường hợp ưu tiên cao nhất ở `if` đầu tiên, các
trường hợp sau ở `elif`. Một nhánh `elif` chỉ được xét khi mọi điều kiện phía trên đều sai.

Ghép điều kiện bằng `and` (cả hai đúng) và `or` (ít nhất một đúng). Đọc nhiều số trên một dòng:
`a, b, c = [int(x) for x in input().split()]`.
''',
             example=r'''
Phân loại một năm: không hợp lệ (≤ 0), năm nhuận, hoặc năm thường:

```python
nam = int(input())
if nam <= 0:                                            # ưu tiên cao nhất: dữ liệu sai
    print("Không hợp lệ")
elif (nam % 4 == 0 and nam % 100 != 0) or nam % 400 == 0:
    print("Năm nhuận")
else:
    print("Năm thường")
```

Kiểm tra "không hợp lệ" trước để các nhánh sau khỏi phải lo dữ liệu sai.
''',
             statement=r'''
Cho độ dài ba đoạn thẳng. Hãy cho biết chúng tạo thành tam giác loại nào.

**Input:** một dòng gồm ba số nguyên dương `a b c` cách nhau bởi dấu cách.

**Output:** đúng một dòng, là một trong các chuỗi sau (xét theo thứ tự ưu tiên từ trên xuống):

| Điều kiện | In ra |
|---|---|
| Không thoả bất đẳng thức tam giác (tổng hai cạnh bất kỳ phải **lớn hơn** cạnh còn lại) | `Không phải tam giác` |
| Ba cạnh bằng nhau | `Tam giác đều` |
| Có đúng hai cạnh bằng nhau | `Tam giác cân` |
| Thoả định lý Pythagoras (bình phương một cạnh bằng tổng bình phương hai cạnh kia) | `Tam giác vuông` |
| Còn lại | `Tam giác thường` |

Ví dụ: input `3 4 5` in ra `Tam giác vuông`; input `1 2 3` in ra `Không phải tam giác`.
''',
             starter=r'''
a, b, c = [int(x) for x in input().split()]

# Viết code của bạn ở đây
''',
             solution=r'''
a, b, c = [int(x) for x in input().split()]

if a + b <= c or a + c <= b or b + c <= a:
    print("Không phải tam giác")
elif a == b and b == c:
    print("Tam giác đều")
elif a == b or b == c or a == c:
    print("Tam giác cân")
elif a * a + b * b == c * c or a * a + c * c == b * b or b * b + c * c == a * a:
    print("Tam giác vuông")
else:
    print("Tam giác thường")
''',
             hints=["Xét điều kiện \"không phải tam giác\" trước tiên: chỉ cần một trong ba tổng `a + b`, `a + c`, `b + c` không lớn hơn cạnh còn lại.",
                    "Dùng một chuỗi `if – elif`: nhờ thứ tự, đến nhánh \"cân\" thì chắc chắn tam giác không đều.",
                    "Cạnh huyền có thể là bất kỳ cạnh nào, nên điều kiện vuông gồm ba vế nối bằng `or`."],
             tests=[dict(stdin="3 4 5\n", stdout="Tam giác vuông\n"),
                    dict(stdin="5 5 5\n", stdout="Tam giác đều\n"),
                    dict(stdin="5 5 8\n", stdout="Tam giác cân\n"),
                    dict(stdin="1 2 3\n", stdout="Không phải tam giác\n"),
                    dict(stdin="4 5 6\n", stdout="Tam giác thường\n"),
                    dict(stdin="13 5 12\n", stdout="Tam giác vuông\n"),
                    dict(stdin="2 2 5\n", stdout="Không phải tam giác\n"),
                    dict(stdin="7 3 7\n", stdout="Tam giác cân\n")]),
    ],
)
