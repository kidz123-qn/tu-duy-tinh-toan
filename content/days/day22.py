DAY = dict(
    day=22,
    theory=[
        dict(h="Vì sao cần while", md=r'''
Vòng `for` đi qua một dãy có sẵn, nên số lượt lặp đã định trước. Nhiều việc lại không biết trước
phải lặp bao nhiêu lần, ví dụ hỏi lại cho tới khi người dùng nhập đúng.

Xét trò chơi đoán số. Với `if`, người chơi chỉ được đoán **một** lượt. Với `for i in range(5)`,
người chơi được đoán tối đa 5 lượt và phải thêm biến cờ để bỏ qua các lượt thừa sau khi đoán đúng.
Muốn cho đoán **không giới hạn đến khi đúng** thì cần vòng lặp `while` (nghĩa là "chừng nào còn"):

```python
while <điều_kiện_lặp>:
    <các_câu_lệnh>
```

- **Điều kiện lặp** (loop condition, còn gọi là guard): một biểu thức Boolean được kiểm tra trước
  mỗi lượt. Còn `True` thì lặp tiếp, thành `False` thì dừng.
- **Thân vòng lặp** (loop body): các câu lệnh thụt lề bên dưới, được chạy lại ở mỗi lượt.

> `while` giống một lệnh `if` được hỏi đi hỏi lại: chạy xong khối lệnh thì quay lên kiểm tra điều
> kiện lần nữa.

```python
con_choi = True
while con_choi:
    doan = int(input('Tôi đang nghĩ số nào? '))
    if doan != so_bi_mat:
        print('Chưa đúng.')
    else:
        print('Chính xác!')
        con_choi = False
```

Giả sử `so_bi_mat` là 7 và người chơi nhập 3 rồi nhập 7:

1. `con_choi` là `True` nên vào thân. Nhập 3, khác 7: in `Chưa đúng.`, `con_choi` vẫn là `True`.
2. Quay lên kiểm tra: vẫn `True`, vào thân lần nữa. Nhập 7: in `Chính xác!` và gán `con_choi = False`.
3. Quay lên kiểm tra: `False`, vòng lặp kết thúc.

Người chơi đoán 2 lần nên thân chạy 2 lượt: số lượt do dữ liệu lúc chạy quyết định.

Dùng `for` khi biết trước dãy cần duyệt; dùng `while` khi **không biết trước số lần lặp**.
'''),
        dict(h="Luồng thực thi và vòng lặp vô hạn", md=r'''
Python chạy một vòng `while` theo ba bước, lặp đi lặp lại:

1. Kiểm tra điều kiện lặp.
2. Nếu `True`: chạy hết thân vòng lặp rồi **quay lại bước 1**.
3. Nếu `False`: thoát, chạy tiếp lệnh không thụt lề ngay sau vòng lặp.

Điều kiện được kiểm tra **trước** mỗi lượt, nên nếu sai ngay từ đầu thì thân chạy 0 lần. Nó cũng
chỉ được kiểm tra ở đầu lượt: nếu giữa thân điều kiện thành sai, Python vẫn chạy nốt các lệnh còn
lại của lượt đó rồi mới quay lên kiểm tra.

```python
a = 18
b = 30
while a != b:
    if a > b:
        a = a - b
    else:
        b = b - a
print(a)        # 6
```

Truy vết từng lượt:

| Lượt | `a`, `b` đầu lượt | `a != b` | Việc xảy ra |
|---|---|---|---|
| 1 | 18, 30 | `True` | `a` nhỏ hơn nên `b = 30 - 18 = 12` |
| 2 | 18, 12 | `True` | `a` lớn hơn nên `a = 18 - 12 = 6` |
| 3 | 6, 12 | `True` | `a` nhỏ hơn nên `b = 12 - 6 = 6` |
| 4 | 6, 6 | `False` | thoát vòng lặp, in `6` |

Thân chạy 3 lượt, còn điều kiện được kiểm tra 4 lần: lần cuối là lần cho kết quả `False`.

**Vòng lặp vô hạn** (infinite loop) là vòng lặp không bao giờ dừng vì điều kiện lặp không bao giờ
thành `False`: viết `while True:` mà không có lối ra, hoặc quên cập nhật biến trong điều kiện (như
`while i < 3:` mà thân thiếu `i += 1`). Nhấn **Ctrl + C** để hủy; Python báo `KeyboardInterrupt`.

> ⚠️ Mục tiêu khi thiết kế: mỗi lượt lặp phải đưa điều kiện lặp tiến dần về `False`. Có cập nhật
> biến vẫn chưa đủ, giá trị của nó phải thật sự đi tới chỗ làm điều kiện sai.
'''),
        dict(h="Bốn câu hỏi thiết kế vòng lặp", md=r'''
Với `for`, Python lo giúp việc bắt đầu, đi tiếp và dừng. Với `while`, cả ba việc đó là của bạn, nên
mỗi lần viết vòng lặp hãy tự hỏi bốn câu:

- **Q1. Bắt đầu đúng chưa?** Khởi tạo các biến đúng giá trị trước vòng lặp.
- **Q2. Có giữ đúng quan hệ giữa các biến không?** Mỗi lượt có thể phải cập nhật biến để chúng
  luôn nhất quán. "Quan hệ" luôn đúng ở đầu mỗi lượt này còn gọi là **loop invariant**.
- **Q3. Có tiến bộ không?** Mỗi lượt phải hướng tới việc làm điều kiện lặp thành `False`.
- **Q4. Dừng đúng chưa?** Khi vòng lặp dừng, mục tiêu phải đã đạt.

Áp dụng cho dãy Syracuse (Collatz): bắt đầu từ một số nguyên dương `x`; nếu `x` chẵn thì chia đôi,
nếu lẻ thì thành `3x + 1`; dừng khi `x` là 1. Hàm cần trả về list mọi giá trị đã đi qua.

```python
def syr(start):
    x = start
    lst = []                  # Q1: bắt đầu đúng
    while x != 1:
        lst.append(x)         # Q2: mọi giá trị đã đi qua đều nằm trong lst
        if x % 2 == 0:
            x = x // 2        # Q3: x thay đổi theo quy tắc chẵn/lẻ
        else:
            x = 3 * x + 1
    lst.append(x)             # Q4: khi dừng x == 1, thêm nốt số 1 vào cuối
    return lst
```

`syr(6)` trả về `[6, 3, 10, 5, 16, 8, 4, 2, 1]`. Đối chiếu với bốn câu hỏi:

- **Q1**: `x` bắt đầu từ `start`; `lst` bắt đầu rỗng vì chưa đi qua số nào.
- **Q2**: quan hệ cần giữ là "`lst` chứa mọi giá trị đã đi qua, chỉ trừ giá trị `x` hiện tại". Vì
  vậy phải `append(x)` **trước** khi đổi `x`; đổi trước thì mất một số.
- **Q3**: mỗi lượt `x` được thay bằng số kế tiếp của dãy. Nếu quên đổi `x` thì `x != 1` mãi đúng.
- **Q4**: vòng lặp dừng lúc `x` là 1, nhưng số 1 này chưa kịp vào `lst`, vì lượt cuối thêm số 2 rồi
  mới đổi `x` thành 1. Lệnh `lst.append(x)` **sau** vòng lặp thêm nốt nó.
'''),
        dict(h="Biến cờ và biến tích luỹ trong while", md=r'''
Có khi phải tới **giữa thân** vòng lặp mới biết đã nên dừng hay chưa, ví dụ tung xúc xắc xong mới
biết kết quả. Khi đó dùng một **biến cờ** (flag): một biến
Boolean ghi nhớ "đã xong chưa". Khởi tạo nó là `False`, trong thân hễ phát hiện điều kiện dừng thì
đổi thành `True`, còn dòng `while` chỉ việc nhìn cờ. `while not co` có thể đọc là "lặp **cho tới
khi** `co` đúng".

```python
def snake_eyes():
    """Tung hai xúc xắc cho tới khi cả hai cùng ra 1."""
    snake_eyes = False
    num_tries = 0                      # biến tích luỹ
    while not snake_eyes:
        r1 = roll()
        r2 = roll()
        num_tries = num_tries + 1
        if r1 == 1 and r2 == 1:
            snake_eyes = True
    print('Mất ' + str(num_tries) + ' lần tung.')
```

Ở đây `roll()` tung một xúc xắc và trả về số từ 1 đến 6. Khi cả hai cùng ra 1, cờ thành `True`;
tới lần kiểm tra kế tiếp `not snake_eyes` là `False` nên vòng lặp dừng. `num_tries` là **biến tích
luỹ** như ở vòng `for`: khởi tạo trước vòng lặp, cập nhật mỗi lượt, dùng sau vòng lặp.

> ⚠️ Cờ phải được khởi tạo sao cho điều kiện lặp đúng ở lượt đầu. Với `while not co` mà khởi tạo
> `co = True` thì thân không chạy lần nào.

**Không cần biến cờ** khi điều kiện dừng kiểm tra được trực tiếp trên biến đang tích luỹ:

```python
def double_investment(initial, rate_pct):
    amount = initial
    period = 0
    while amount < 2*initial:          # dừng khi số tiền đã gấp đôi
        amount = (1 + rate_pct/100) * amount
        period = period + 1
```

Vòng lặp đếm số kỳ để một khoản đầu tư tăng gấp đôi. Thử với `initial = 100` và `rate_pct = 25`,
tức lãi 25% mỗi kỳ: `amount` lần lượt là 100, 125, 156.25, 195.3125, 244.140625. Tới đó
`amount < 200` sai nên vòng lặp dừng, và `period` đang là 4. Mọi thông tin cần để quyết định dừng đã
nằm trong `amount`, nên viết thẳng vào dòng `while` là đủ. Vòng lặp này duy trì hai biến tích luỹ là
`amount` và `period`.
'''),
        dict(h="Lệnh break", md=r'''
`break` là cách thứ hai để dừng vòng lặp từ giữa thân. Gặp `break`, Python **dừng ngay lập tức**
vòng lặp đang chứa nó: bỏ qua phần còn lại của thân, không kiểm tra lại điều kiện, và nhảy tới lệnh
đầu tiên sau vòng lặp. Hai đoạn sau có hành vi như nhau:

```python
# dùng biến cờ
still_going = True
while still_going:
    x = input('? ')
    if x == 'quit':
        still_going = False
    else:
        print(x)
```

```python
# dùng break
while True:
    x = input('? ')
    if x == 'quit':
        break
    print(x)
```

Giả sử người dùng nhập `a` rồi nhập `quit`:

1. Lượt 1: `x` là `'a'`, không phải `'quit'`, nên in `a`.
2. Lượt 2: `x` là `'quit'`. Bản dùng cờ gán `still_going = False` và dừng ở lần kiểm tra điều kiện
   kế tiếp. Bản dùng `break` thoát ngay tại chỗ, nên `print(x)` không cần nằm trong `else`.

`while True:` có điều kiện luôn đúng, nên `break` là **lối ra duy nhất** của nó.

Hai lưu ý của slide:

- `break` dễ bị lạm dụng, chỉ dùng khi nó giúp mã **rõ ràng hơn**.
- Với vòng lặp lồng nhau, `break` chỉ dừng **vòng lặp trong cùng** (innermost) đang chứa nó; vòng
  ngoài vẫn chạy tiếp.

```python
for i in range(2):
    for j in range(5):
        if j == 2:
            break              # chỉ thoát vòng for j
        print(i, j)
```

```text
0 0
0 1
1 0
1 1
```

Khi `j` là 2, `break` kết thúc vòng `for j`. Vòng `for i` không bị ảnh hưởng: nó sang lượt `i = 1`,
và vòng `for j` chạy lại từ đầu.
'''),
        dict(h="for, while và đệ quy: ai mạnh hơn?", md=r'''
"Mạnh hơn" ở đây nghĩa là **tổng quát hơn**: A mạnh hơn B nếu việc gì B làm được thì A cũng làm
được. Nó không có nghĩa là chạy nhanh hơn.

Mọi vòng `for` đều viết lại được bằng `while`. Với một list, chỉ cần tự quản lý chỉ số:

```python
diem = [7, 9, 4]
for d in diem:
    print(d)
```

```python
diem = [7, 9, 4]
i = 0                      # tự khởi tạo
while i < len(diem):       # tự kiểm tra còn phần tử không
    print(diem[i])
    i += 1                 # tự đi tiếp
```

Tổng quát hơn, với một iterable bất kỳ,

```python
for x in iterable:
    <body>
```

tương đương với

```python
iterator = iter(iterable)
while True:
    try:
        x = next(iterator)
    except StopIteration:
        break
    <body>
```

Cách đọc: lấy iterator của dãy rồi lặp mãi; mỗi lượt **thử** lấy phần tử kế tiếp bằng `next`; khi
đã hết phần tử, `next` báo `StopIteration` và nhánh `except` chạy `break` để thoát. `try … except`
là cú pháp bắt lỗi của buổi học sau; ở đây chỉ cần hiểu nó là "thử làm, nếu gặp lỗi này thì làm
việc kia".

Vì mọi tính toán làm được với `for` đều làm được với `while`, nên `while` **mạnh hơn (tổng quát
hơn)** `for`. Dù vậy `for` vẫn rất hữu ích vì ngắn gọn và dễ đọc.

So với đệ quy: cả đệ quy lẫn lặp đều là mẫu lập trình để lặp lại một công việc.

| So sánh | Kết luận | Lý do |
|---|---|---|
| `while` với `for` | `while` mạnh hơn | Mọi vòng `for` viết lại được bằng `while`, chiều ngược lại thì không |
| Đệ quy với `for` | Đệ quy mạnh hơn | `for` dựa vào một dãy hữu hạn, còn đệ quy biểu diễn được lặp không bị chặn trước số lần |
| Đệ quy với `while` | **Tương đương** về sức mạnh | Việc gì làm được bằng cách này cũng làm được bằng cách kia |
'''),
    ],
    pitfalls=[
        r'''Quên cập nhật biến xuất hiện trong điều kiện lặp (ví dụ thiếu `i += 1`) thì điều kiện mãi đúng: vòng lặp vô hạn. Đây chính là câu hỏi Q3.''',
        r'''Điều kiện lặp được kiểm tra **trước** khi vào thân: nếu sai ngay từ đầu, thân vòng lặp chạy 0 lần.''',
        r'''`break` chỉ thoát vòng lặp trong cùng đang chứa nó. Trong hai vòng lặp lồng nhau, vòng ngoài vẫn tiếp tục.''',
        r'''Khi vòng lặp dừng vì điều kiện sai, giá trị cuối cùng thường chưa được xử lý. Trong `syr`, phải có `lst.append(x)` **sau** vòng lặp thì dãy mới kết thúc bằng 1.''',
        r'''Đếm số lượt lặp dễ lệch một đơn vị. Hãy thử bằng ca nhỏ nhất: đầu vào khiến vòng lặp chạy 0 lần và 1 lần.''',
        r'''`while not co:` nghĩa là lặp cho tới khi `co` thành `True`. Nếu khởi tạo `co = True` thì vòng lặp không chạy lần nào.''',
        r'''So sánh số thực bằng `!=` trong điều kiện lặp rất dễ thành vòng lặp vô hạn; dùng `<` hoặc `>=` như `while amount < 2*initial`.''',
    ],
    quiz=[
        dict(id="d22-q01", topic="while", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
a = 18
b = 30
while a != b:
    if a > b:
        a = a - b
    else:
        b = b - a
print(a)
''',
             options=["6", "18", "12", "0"], answer=0, verify="stdout",
             explain=r'''Cặp `(a, b)` lần lượt là (18, 30) → (18, 12) → (6, 12) → (6, 6) rồi dừng. Đây là thuật toán tìm ước chung lớn nhất bằng phép trừ, giống câu hỏi `a = 8, b = 12` (in ra 4) trong slide.'''),
        dict(id="d22-q02", topic="while", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
n = 100
dem = 0
while n > 1:
    n = n // 2
    dem += 1
print(dem)
''',
             options=["6", "7", "5", "50"], answer=0, verify="stdout",
             explain=r'''`n` lần lượt là 100 → 50 → 25 → 12 → 6 → 3 → 1. Có 6 lần chia đôi; khi `n` bằng 1 thì điều kiện `n > 1` sai nên dừng.'''),
        dict(id="d22-q03", topic="while", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 10
while x < 5:
    print(x)
    x += 1
print("xong")
''',
             options=["xong", "10\nxong", "10", "(không in gì)"], answer=0, verify="stdout",
             explain=r'''Điều kiện `x < 5` được kiểm tra trước khi vào thân và sai ngay từ đầu, nên thân vòng lặp chạy 0 lần. Chương trình đi thẳng tới lệnh `print("xong")`.'''),
        dict(id="d22-q04", topic="while", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
i = 0
while i < 5:
    print(i)
''',
             options=["In số 0 mãi mãi cho tới khi bị dừng (vòng lặp vô hạn)",
                      "In các số từ 0 đến 4 rồi dừng",
                      "Không in gì",
                      "Lỗi NameError"],
             answer=0,
             explain=r'''Thân vòng lặp không thay đổi `i` nên `i < 5` luôn đúng: không có "tiến bộ" (câu hỏi Q3). Sửa bằng cách thêm `i += 1` vào cuối thân.'''),
        dict(id="d22-q05", topic="while", type="concept",
             q="Chương trình đang kẹt trong vòng lặp vô hạn ở cửa sổ dòng lệnh. Theo slide, nhấn tổ hợp phím nào để hủy, và Python báo gì?",
             options=["Ctrl + C, báo `KeyboardInterrupt`", "Ctrl + S, báo `StopIteration`",
                      "Ctrl + V, báo `RecursionError`", "Phím Esc, báo `SystemExit`"],
             answer=0,
             explain=r'''Slide: "Nhấn Ctrl + C để hủy chạy chương trình", và ví dụ `infinite_loop()` kết thúc bằng `KeyboardInterrupt`.'''),
        dict(id="d22-q06", topic="while", type="concept",
             q="Trong \"4 câu hỏi\" thiết kế vòng lặp, câu nào kiểm tra rằng mỗi lượt lặp đều hướng tới việc làm điều kiện lặp trở thành `False`?",
             options=["Q3. Có tiến bộ không?", "Q1. Bắt đầu đúng chưa?",
                      "Q2. Có giữ đúng quan hệ giữa các biến không?", "Q4. Dừng đúng chưa?"],
             answer=0,
             explain=r'''Q1 lo việc khởi tạo, Q2 lo quan hệ giữa các biến (loop invariant), Q3 lo việc vòng lặp tiến dần tới điểm dừng, Q4 kiểm tra rằng khi dừng thì mục tiêu đã đạt.'''),
        dict(id="d22-q07", topic="while", type="concept",
             q="Thuật ngữ **loop invariant** trong slide chỉ điều gì?",
             options=["Quan hệ giữa các biến mà mỗi lượt lặp phải giữ đúng",
                      "Điều kiện lặp đặt sau từ khóa `while`",
                      "Biến cờ dùng để dừng vòng lặp",
                      "Số lượt lặp tối đa của vòng lặp"],
             answer=0,
             explain=r'''Slide ghi chú: "Quan hệ" giữa các biến trong câu hỏi Q2 còn gọi là loop invariant. Ví dụ trong `syr`: mọi giá trị `x` đã đi qua đều nằm trong `lst`.'''),
        dict(id="d22-q08", topic="while", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def syr(start):
    x = start
    lst = []
    while x != 1:
        lst.append(x)
        if x % 2 == 0:
            x = x // 2
        else:
            x = 3 * x + 1
    lst.append(x)
    return lst

print(syr(6))
''',
             options=["[6, 3, 10, 5, 16, 8, 4, 2, 1]", "[6, 3, 10, 5, 16, 8, 4, 2]",
                      "[3, 10, 5, 16, 8, 4, 2, 1]", "[6, 3, 1]"],
             answer=0, verify="stdout",
             explain=r'''Trong vòng lặp, `x` được thêm vào `lst` **trước** khi cập nhật nên dãy bắt đầu bằng 6. Vòng lặp dừng khi `x == 1` mà chưa thêm số 1; lệnh `lst.append(x)` sau vòng lặp thêm nốt số 1.'''),
        dict(id="d22-q09", topic="while", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
for i in range(3):
    for j in range(3):
        if j == 1:
            break
        print(i, j)
''',
             options=["0 0\n1 0\n2 0", "0 0", "0 0\n0 2\n1 0\n1 2\n2 0\n2 2",
                      "0 0\n0 1\n1 0\n1 1\n2 0\n2 1"],
             answer=0, verify="stdout",
             explain=r'''`break` chỉ dừng vòng lặp trong cùng (vòng `j`). Vòng ngoài vẫn chạy đủ `i` = 0, 1, 2; mỗi lần vòng trong chỉ kịp in với `j = 0`. Phương án chỉ có `0 0` là do nghĩ `break` dừng cả hai vòng.'''),
        dict(id="d22-q10", topic="while", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
tong = 0
n = 1
while True:
    tong += n
    if tong > 10:
        break
    n += 1
print(n, tong)
''',
             options=["5 15", "4 10", "6 15", "5 10"], answer=0, verify="stdout",
             explain=r'''`tong` lần lượt là 1, 3, 6, 10, 15. Khi cộng `n = 5` thì `tong = 15 > 10` nên `break` chạy **trước** lệnh `n += 1`, vì vậy `n` vẫn là 5.'''),
        dict(id="d22-q11", topic="while", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
ds = [3, 8, 5, 12, 7]
i = 0
tim_thay = False
while not tim_thay and i < len(ds):
    if ds[i] > 6:
        tim_thay = True
    else:
        i += 1
print(i, tim_thay)
''',
             options=["1 True", "2 True", "3 True", "5 False"], answer=0, verify="stdout",
             explain=r'''Vòng lặp chạy "cho tới khi tìm thấy" hoặc hết list. `ds[0] = 3` không lớn hơn 6 nên `i` tăng lên 1; `ds[1] = 8 > 6` nên cờ bật và `i` giữ nguyên là 1.'''),
        dict(id="d22-q12", topic="while", type="fill",
             q="Điền vào chỗ trống để đoạn `while` dưới đây tương đương với `for x in iterable:`.",
             code=r'''
iterator = iter(iterable)
while True:
    try:
        x = next(iterator)
    except ____:
        break
    # thân vòng lặp
''',
             options=["StopIteration", "IndexError", "KeyboardInterrupt", "ValueError"], answer=0,
             check=r'''
it = iter([])
try:
    next(it)
except Exception as e:
    print(type(e).__name__)
''',
             explain=r'''Khi iterator hết phần tử, `next()` ném `StopIteration`. Bắt ngoại lệ này rồi `break` chính là cách vòng `for` biết lúc nào dừng.'''),
        dict(id="d22-q13", topic="while", type="concept",
             q="Theo slide, phát biểu nào đúng khi so sánh \"sức mạnh\" của `for`, `while` và đệ quy?",
             options=["Mọi vòng `for` đều viết lại được bằng `while`, nên `while` tổng quát hơn `for`",
                      "`for` mạnh hơn `while` vì ngắn gọn hơn",
                      "Đệ quy yếu hơn vòng lặp `for`",
                      "`while` làm được những việc mà đệ quy không làm được"],
             answer=0,
             explain=r'''Slide: mọi tính toán làm được với `for` đều làm được với `while`, nên `while` mạnh hơn (tổng quát hơn). Đệ quy mạnh hơn `for` và tương đương về sức mạnh với `while`.'''),
        dict(id="d22-q14", topic="while", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
so_tien = 100
ky = 0
while so_tien < 200:
    so_tien = so_tien * 1.5
    ky += 1
print(ky, so_tien)
''',
             options=["2 225.0", "1 150.0", "2 200.0", "3 337.5"], answer=0, verify="stdout",
             explain=r'''Sau kỳ 1 có 150.0 (vẫn nhỏ hơn 200 nên lặp tiếp), sau kỳ 2 có 225.0 thì điều kiện sai và dừng. Vòng lặp không dừng "đúng 200" mà dừng ở giá trị đầu tiên không còn nhỏ hơn 200.'''),
        dict(id="d22-q15", topic="while", type="concept",
             q="Trong ví dụ tung xúc xắc của slide, dòng `while not snake_eyes:` nên được đọc là gì?",
             options=["Lặp cho tới khi `snake_eyes` trở thành `True`",
                      "Lặp cho tới khi `snake_eyes` trở thành `False`",
                      "Lặp đúng một lần rồi dừng",
                      "Lặp khi hai xúc xắc cùng ra 1"],
             answer=0,
             explain=r'''Slide gợi ý đọc `while not` như "cho tới khi". Cờ `snake_eyes` khởi tạo là `False` và chỉ bật thành `True` khi cả hai xúc xắc ra 1, lúc đó vòng lặp dừng.'''),
    ],
    exercises=[
        dict(id="d22-e01", topic="while", level=1, mode="function",
             title="Bao nhiêu kỳ thì tiền gấp đôi?",
             recap=r'''
`while <điều_kiện>:` lặp **chừng nào điều kiện còn đúng**; dùng khi không biết trước số lượt lặp.
Mỗi lượt: kiểm tra điều kiện → đúng thì chạy thân rồi quay lại kiểm tra, sai thì thoát.

Thiết kế theo 4 câu hỏi: khởi tạo đúng chưa, các biến có được cập nhật nhất quán không, mỗi lượt
có tiến về điều kiện dừng không, khi dừng thì mục tiêu đã đạt chưa.
''',
             example=r'''
Dân số tăng 10% mỗi năm; sau bao nhiêu năm thì vượt mục tiêu?

```python
def so_nam(dan_so, muc_tieu):
    nam = 0                          # Q1: khởi tạo biến đếm
    while dan_so < muc_tieu:         # Q4: dừng khi đã đạt mục tiêu
        dan_so = dan_so * 1.1        # Q3: mỗi lượt tiến gần mục tiêu
        nam = nam + 1                # Q2: năm và dân số cập nhật cùng nhau
    return nam

print(so_nam(100, 130))              # 3
```

Hai biến tích luỹ (`dan_so`, `nam`) được cập nhật trong cùng một lượt lặp, không cần biến cờ.
''',
             statement=r'''
Bạn gửi `von` đồng với lãi suất `lai_suat` phần trăm mỗi kỳ. Cuối mỗi kỳ, số tiền được nhân với
`(1 + lai_suat/100)`.

Viết hàm `so_ky_gap_doi(von, lai_suat)` trả về **số kỳ ít nhất** để số tiền đạt từ `2 * von` trở lên.

Ví dụ: `so_ky_gap_doi(100, 50)` trả về `2` vì 100 → 150 → 225.

Đây là biến thể của `double_investment` trong slide: thay vì in bảng, hàm trả về số kỳ.
''',
             starter=r'''
def so_ky_gap_doi(von, lai_suat):
    """Trả về số kỳ ít nhất để số tiền đạt ít nhất gấp đôi vốn ban đầu.

    Tham số:
        von (float): số tiền ban đầu, > 0.
        lai_suat (float): lãi suất mỗi kỳ tính theo phần trăm, > 0.
    Trả về:
        int: số kỳ.
    """
    # Viết code của bạn ở đây (dùng while)
    pass
''',
             solution=r'''
def so_ky_gap_doi(von, lai_suat):
    """Trả về số kỳ ít nhất để số tiền đạt ít nhất gấp đôi vốn ban đầu."""
    so_tien = von           # Q1: bắt đầu đúng
    ky = 0
    while so_tien < 2 * von:
        so_tien = (1 + lai_suat / 100) * so_tien   # Q3: số tiền tăng dần
        ky = ky + 1                                 # Q2: ky luôn là số kỳ đã qua
    return ky               # Q4: dừng khi số tiền đã >= 2 * von
''',
             hints=["Cần hai biến tích luỹ: số tiền hiện có (khởi tạo bằng `von`) và số kỳ đã qua (khởi tạo bằng 0).",
                    "Điều kiện lặp: còn lặp khi `so_tien < 2 * von`.",
                    "Mỗi lượt lặp: nhân số tiền với `(1 + lai_suat / 100)` và tăng số kỳ lên 1; sau vòng lặp `return` số kỳ."],
             tests=[dict(call="so_ky_gap_doi(100, 50)", expect="2"),
                    dict(call="so_ky_gap_doi(100, 100)", expect="1"),
                    dict(call="so_ky_gap_doi(1000, 10)", expect="8"),
                    dict(call="so_ky_gap_doi(500, 7)", expect="11"),
                    dict(call="so_ky_gap_doi(100, 5)", expect="15"),
                    dict(call="so_ky_gap_doi(2.5, 200)", expect="1")]),
        dict(id="d22-e02", topic="while", level=2, mode="function",
             title="Số bước của dãy Collatz",
             recap=r'''
Thân vòng `while` có thể chứa `if/else` để mỗi lượt biến đổi giá trị theo một quy tắc khác nhau.
Điều kiện lặp kiểu `while x != dich:` nghĩa là "lặp cho tới khi `x` bằng đích".

Biến đếm khởi tạo bằng `0` **trước** vòng lặp và tăng `1` ở mỗi lượt; sau vòng lặp nó chính là số
lượt đã chạy.
''',
             example=r'''
Đếm số bước đưa `n` về 0, mỗi bước bỏ chữ số cuối nếu nó là 0, ngược lại trừ đi 1:

```python
def so_buoc_ve_0(n):
    buoc = 0
    while n != 0:
        if n % 10 == 0:
            n = n // 10       # tận cùng là 0: bỏ chữ số cuối
        else:
            n = n - 1         # ngược lại: trừ 1
        buoc += 1
    return buoc

print(so_buoc_ve_0(21))       # 4   (21 → 20 → 2 → 1 → 0)
```

Nếu `n` ban đầu đã bằng đích thì thân vòng lặp không chạy lần nào và hàm trả về `0`.
''',
             statement=r'''
Dãy Syracuse (Collatz) bắt đầu từ số nguyên dương `n`: nếu số hiện tại chẵn thì chia đôi, nếu lẻ thì
nhân 3 rồi cộng 1; lặp lại cho tới khi được 1.

Viết hàm `so_buoc_collatz(n)` trả về **số bước biến đổi** cần để đi từ `n` về 1.

Ví dụ: `so_buoc_collatz(6)` trả về `8` vì 6 → 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1 gồm 8 bước.
`so_buoc_collatz(1)` trả về `0`.

Không tạo list chứa cả dãy; chỉ cần một biến đếm.
''',
             starter=r'''
def so_buoc_collatz(n):
    """Trả về số bước để dãy Collatz bắt đầu từ n về tới 1.

    Tham số:
        n (int): số nguyên dương.
    Trả về:
        int: số bước (0 nếu n == 1).
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def so_buoc_collatz(n):
    """Trả về số bước để dãy Collatz bắt đầu từ n về tới 1."""
    x = n
    buoc = 0
    while x != 1:
        if x % 2 == 0:
            x = x // 2
        else:
            x = 3 * x + 1
        buoc += 1
    return buoc
''',
             hints=["Khung vòng lặp giống hàm `syr` trong slide: `while x != 1:` với hai nhánh chẵn/lẻ.",
                    "Thay vì `lst.append(x)`, mỗi lượt lặp tăng một biến đếm lên 1.",
                    "Dùng `//` khi chia đôi để `x` luôn là số nguyên. Thử lại với `n = 1`: vòng lặp phải chạy 0 lần."],
             tests=[dict(call="so_buoc_collatz(6)", expect="8"),
                    dict(call="so_buoc_collatz(1)", expect="0"),
                    dict(call="so_buoc_collatz(2)", expect="1"),
                    dict(call="so_buoc_collatz(16)", expect="4"),
                    dict(call="so_buoc_collatz(7)", expect="16"),
                    dict(call="so_buoc_collatz(27)", expect="111")]),
        dict(id="d22-e03", topic="while", level=3, mode="stdin",
             title="Đọc số cho tới khi gặp 0",
             recap=r'''
Khi không biết trước có bao nhiêu dòng dữ liệu, dùng **giá trị lính canh**: một giá trị đặc biệt
báo hiệu kết thúc. Khuôn mẫu thường dùng là `while True:` kèm `break` ngay khi đọc được lính canh.

`break` dừng ngay vòng lặp đang chứa nó. Lính canh không phải dữ liệu, nên phải kiểm tra nó
**trước** khi cộng dồn hay đếm.
''',
             example=r'''
Đọc các từ, mỗi từ một dòng, cho tới khi gặp `het`; in số từ và từ dài nhất:

```python
so_tu = 0
dai_nhat = ""
while True:
    tu = input()
    if tu == "het":           # lính canh: thoát trước khi xử lý
        break
    so_tu += 1
    if len(tu) > len(dai_nhat):
        dai_nhat = tu
print(so_tu)
print(dai_nhat)
```

Với input `hoc`, `python`, `het` chương trình in `2` rồi `python`.
''',
             statement=r'''
Viết chương trình đọc lần lượt các số nguyên, **mỗi số trên một dòng**, cho tới khi gặp số `0`.
Số `0` là dấu hiệu kết thúc, không được tính; mọi dòng sau số `0` (nếu có) bị bỏ qua.

**Output:**

- Nếu có ít nhất một số trước số `0`: in 3 dòng lần lượt là **số lượng** các số đã đọc, **tổng**
  của chúng và **số lớn nhất**.
- Nếu dòng đầu tiên đã là `0`: chỉ in một dòng `0`.

Ví dụ, với input

```text
5
1
9
0
```

chương trình in ra

```text
3
15
9
```

Lưu ý: không biết trước có bao nhiêu số nên phải dùng `while`. Đọc bằng `input()` không kèm lời
nhắc. Các số có thể âm.
''',
             starter=r'''
# Viết code của bạn ở đây: lặp tới khi đọc được số 0
''',
             solution=r'''
dem = 0
tong = 0
lon_nhat = None             # chưa có số nào

while True:
    x = int(input())
    if x == 0:              # gặp lính canh: dừng ngay
        break
    dem += 1
    tong += x
    if lon_nhat is None or x > lon_nhat:
        lon_nhat = x

if dem == 0:
    print(0)
else:
    print(dem)
    print(tong)
    print(lon_nhat)
''',
             hints=["Khung quen thuộc của slide: `while True:` đọc một số, nếu là 0 thì `break`, ngược lại thì xử lý.",
                    "Cần ba biến tích luỹ: số lượng, tổng, số lớn nhất. Đừng khởi tạo số lớn nhất bằng 0 vì các số có thể đều âm.",
                    "Khởi tạo `lon_nhat = None` rồi cập nhật khi `lon_nhat is None or x > lon_nhat`. Sau vòng lặp, kiểm tra số lượng bằng 0 để in riêng trường hợp không có số nào."],
             tests=[dict(stdin="5\n1\n9\n0\n", stdout="3\n15\n9\n"),
                    dict(stdin="0\n", stdout="0\n"),
                    dict(stdin="-3\n-7\n0\n", stdout="2\n-10\n-3\n"),
                    dict(stdin="4\n0\n8\n", stdout="1\n4\n4\n"),
                    dict(stdin="10\n20\n30\n40\n0\n", stdout="4\n100\n40\n"),
                    dict(stdin="7\n-7\n0\n", stdout="2\n0\n7\n")]),
    ],
)
