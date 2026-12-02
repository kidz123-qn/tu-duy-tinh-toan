DAY = dict(
    day=4,
    theory=[
        dict(h="Vòng lặp for và các thuật ngữ", md=r'''
Giả sử cần in từng điểm trong một danh sách. Có ba điểm thì viết ba lệnh `print` được, nhưng có 300
điểm, hoặc chưa biết trước có bao nhiêu, thì không. **Vòng lặp** (loop) giải quyết việc này: bạn
viết hành động **một lần**, Python tự lặp lại nó cho từng phần tử của dữ liệu.

```python
diem = [8, 6, 9]
for d in diem:
    print(d)
```

Đọc là "với mỗi `d` trong `diem`, hãy in `d`". Một vòng `for` có ba thành phần:

| Thuật ngữ | Trong ví dụ | Ý nghĩa |
|---|---|---|
| Biến vòng lặp | `d` | Lần lượt được gán từng phần tử của dãy |
| Dãy để lặp | `diem` | List, chuỗi, `range`... |
| Thân vòng lặp | `print(d)` | Các lệnh thụt lề sau dấu hai chấm |

Python thực thi như sau:

| Lượt | Còn phần tử? | `d` được gán | Thân in ra |
|---|---|---|---|
| 1 | còn | `8` | `8` |
| 2 | còn | `6` | `6` |
| 3 | còn | `9` | `9` |
| | hết | | (thoát vòng lặp) |

Mỗi lượt gồm hai việc: **gán** phần tử kế tiếp cho biến vòng lặp, rồi **chạy toàn bộ thân**. Bạn
không phải tự gán `d`, chính câu `for` làm việc đó. Với dãy có `n` phần tử, thân chạy `n` lần, còn
phép kiểm tra "còn phần tử?" diễn ra `n + 1` lần (lần cuối trả lời "hết" để thoát).

Giống `if`, thân vòng lặp được xác định bằng **thụt lề**. Lệnh không thụt lề đứng sau vòng lặp chỉ
chạy **một lần**, khi vòng lặp đã kết thúc.

**Chuỗi cũng là dãy**: `for ch in "UET":` lần lượt gán `ch` là `'U'`, `'E'`, `'T'`.
'''),
        dict(h="Mẫu tích luỹ (accumulator pattern)", md=r'''
Mỗi lượt lặp chỉ nhìn thấy **một** phần tử. Vậy làm sao tính được tổng của cả list? Cần một biến
nằm ngoài vòng lặp để "nhớ" kết quả tính dồn qua các lượt. Biến đó gọi là **biến tích luỹ**
(accumulator), và khuôn mẫu luôn gồm ba bước:

1. **Khởi tạo ở ngoài** vòng lặp: cho biến một giá trị ban đầu.
2. **Cập nhật ở trong** vòng lặp: gộp phần tử hiện tại vào biến.
3. **Dùng kết quả ở sau** vòng lặp.

```python
nums = [4, 7, 1]

tong = 0                  # tổng: bắt đầu từ 0
for x in nums:
    tong = tong + x

tich = 1                  # tích: bắt đầu từ 1 (không phải 0)
for x in nums:
    tich = tich * x

dem = 0                   # đếm phần tử thoả điều kiện
for x in nums:
    if x > 3:
        dem += 1

lon_nhat = nums[0]        # lớn nhất: bắt đầu từ phần tử đầu tiên
for x in nums:
    if x > lon_nhat:
        lon_nhat = x

print(tong, tich, dem, lon_nhat)   # 12 28 2 7
```

Truy vết phần tính tổng. Lệnh `tong = tong + x` nghĩa là "lấy `tong` cũ cộng `x`, rồi gán kết quả
lại cho `tong`":

| Lượt | `x` | `tong` trước | `tong` sau |
|---|---|---|---|
| 1 | 4 | 0 | 4 |
| 2 | 7 | 4 | 11 |
| 3 | 1 | 11 | 12 |

Giá trị khởi tạo phải là giá trị **không làm sai kết quả**:

| Việc cần tính | Khởi tạo | Vì sao |
|---|---|---|
| Tổng, đếm | `0` | Cộng thêm 0 không đổi gì |
| Tích | `1` | Nhân với 1 không đổi gì; bắt đầu từ 0 thì tích luôn bằng 0 |
| Lớn nhất, nhỏ nhất | Phần tử đầu tiên | Chọn sẵn 0 sẽ sai khi mọi phần tử đều âm (với lớn nhất) hoặc đều dương (với nhỏ nhất) |

> ⚠️ Đặt lệnh khởi tạo **trong** thân vòng lặp là lỗi hay gặp: lượt nào biến cũng bị đặt lại từ
> đầu, nên cuối cùng chỉ còn kết quả của phần tử cuối.

Biến tích luỹ cũng có thể là chuỗi (bắt đầu từ `""`) hoặc list (bắt đầu từ `[]`):

```python
kq = ""
for ch in "a b c":
    if ch != " ":
        kq = kq + ch      # ghép dần các ký tự cần giữ
print(kq)                 # abc
```
'''),
        dict(h="Từ giả mã đến code: làm dần từng bước", md=r'''
Gặp một bài dài, viết code một mạch từ dòng đầu đến dòng cuối rất dễ rối. Slide Bài 5 đi theo ba
bước, và đây cũng là cách nên làm trong phòng thi:

1. Viết **giả mã** (pseudocode): các bước giải bằng lời thường, mỗi dòng một việc, đặt trong chú
   thích `#`. Giả mã chưa phải code nên không cần đúng cú pháp; nó là dàn ý của bài.
2. Viết ngay code cho phần đã chắc. Phần chưa rõ thì đặt một giá trị tạm và đánh dấu `TODO` (việc
   còn phải làm), để chương trình vẫn chạy thử được.
3. Quay lại hoàn thiện từng `TODO`.

Ví dụ với hàm tính trung bình. (Hàm là một đoạn code có tên, `return` đưa kết quả về cho nơi gọi;
ngày 6 sẽ học kỹ.) Sau bước 1 và 2, hàm đang dở dang như sau:

```python
def avg(lst):
    # 1. Gán num bằng tổng các phần tử của lst
    num = 0          # TODO: tính tổng thật
    # 2. Gán den bằng số lượng phần tử của lst
    den = len(lst)
    # 3. Trả về num / den
    return num / den
```

Bước 2 và 3 đã chắc nên viết luôn. Bước 1 cần vòng lặp nên tạm để `0`. Hàm đã chạy được (trả về
`0.0`), chỉ là chưa đúng. Giờ thay `TODO` bằng mẫu tích luỹ:

```python
def avg(lst):
    """Trả về trung bình của các phần tử trong lst.
    Điều kiện: lst là danh sách số, không rỗng."""
    # 1. Gán num bằng tổng các phần tử của lst
    num = 0
    for x in lst:
        num = num + x
    # 2. Gán den bằng số lượng phần tử của lst
    den = len(lst)
    # 3. Trả về num / den
    return num / den

print(avg([8, 6, 10]))    # 8.0
```

Làm dần như vậy thì mỗi lúc chỉ phải nghĩ một việc nhỏ, và khi sai bạn biết lỗi nằm ở bước vừa
viết. Rút gọn số dòng không phải là mục tiêu. Ưu tiên cách viết dễ đọc, dễ kiểm tra từng bước.
'''),
        dict(h="range: dãy số để lặp đếm", md=r'''
Vòng `for` cần một dãy để lặp. Khi việc cần làm là "lặp 10 lần" hay "đi qua các số từ 1 đến n" thì
chưa có sẵn dãy nào; `range` tạo ra **dãy số nguyên** đó cho bạn.

`range(start, stop, step)` bắt đầu từ `start`, mỗi lần cộng thêm `step`, và dừng **trước khi chạm**
`stop`. Biên phải `stop` **không** nằm trong dãy. Bỏ `start` thì bắt đầu từ 0, bỏ `step` thì bước là 1.

| Cách gọi | Dãy sinh ra | Ghi chú |
|---|---|---|
| `range(4)` | 0, 1, 2, 3 | Một tham số: từ 0, có đúng 4 số |
| `range(2, 6)` | 2, 3, 4, 5 | Hai tham số: từ 2 đến trước 6 |
| `range(1, 10, 3)` | 1, 4, 7 | Số kế tiếp là 10, chạm biên nên dừng |
| `range(5, 0, -1)` | 5, 4, 3, 2, 1 | Bước âm thì đếm lùi, dừng trước 0 |
| `range(5, 2)` | (rỗng) | Đếm tiến từ 5 thì đã vượt 2 ngay từ đầu |

Vì biên phải không được tính nên `range(n)` có đúng `n` số, tiện cho việc "lặp `n` lần". Cũng vì
thế, muốn các số từ 1 đến `n` thì phải viết `range(1, n + 1)`.

```python
for i in range(3):
    print("Lượt", i)      # Lượt 0, Lượt 1, Lượt 2 (mỗi cái một dòng)
```

Vì là dãy, `range` hỗ trợ lặp, `len()`, chỉ mục, và chuyển sang list:

```python
r = range(3)
print(r)             # range(0, 3)
print(list(r))       # [0, 1, 2]
print(len(r), r[1])  # 3 1
```

In thẳng `r` chỉ thấy `range(0, 3)`, đó là cách Python mô tả dãy này. Muốn nhìn thấy từng số thì đổi
sang list bằng `list(r)`.

> ⚠️ Số nguyên **không phải là dãy**. `for i in n:` với `n = 5` gây `TypeError`; phải viết
> `for i in range(n):`.
'''),
        dict(h="return bên trong vòng lặp", md=r'''
Ở hàm `avg` phía trên, `return` đưa kết quả về cho nơi gọi. Nó còn làm một việc nữa: **kết thúc hàm
ngay lập tức**, kể cả khi vòng lặp chưa chạy hết. Điều này hữu ích (tìm thấy rồi thì không cần lặp
tiếp) nhưng cũng là bẫy, vì mức thụt lề của `return` quyết định hàm đúng hay sai.

```python
def co_nguyen_am(s):
    for v in "aeiou":
        if v in s:
            return True     # tìm thấy thì dừng luôn
    return False            # sau vòng lặp: đã thử cả 5 nguyên âm mà không thấy
```

Gọi `co_nguyen_am("hello")`:

1. Lượt 1: `v` là `'a'`. `'a' in "hello"` sai nên bỏ qua `return True` và sang lượt sau.
2. Lượt 2: `v` là `'e'`. `'e' in "hello"` đúng nên `return True`. Hàm kết thúc tại đây, ba nguyên
   âm còn lại không được xét.

Dòng `return False` thẳng cột với `for`, tức là nằm **sau** vòng lặp: chỉ khi cả 5 lượt đều không
tìm thấy thì Python mới chạy tới nó. Vì vậy dòng `if v in s:` chạy **từ 1 đến 5 lần** tuỳ chuỗi `s`.

```python
def co_nguyen_am_sai(s):
    for v in "aeiou":
        if v in s:
            return True
        return False        # SAI: nằm trong thân vòng lặp
```

Bản sai chỉ khác một mức thụt lề: `return False` giờ nằm **trong** thân vòng lặp. Ngay lượt 1,
`'a' in "hello"` sai, Python đi tiếp xuống `return False` và hàm kết thúc. Chỉ nguyên âm `a` được
kiểm tra, dòng `if` chạy **đúng 1 lần**, và `co_nguyen_am_sai("hello")` trả về `False` dù chuỗi có
`e` và `o`.

> Với câu hỏi dạng "có phần tử nào thoả không?": gặp **một** phần tử thoả là trả lời "có" được ngay
> (`return True` trong vòng lặp), nhưng phải xem **hết** mới trả lời "không" được (`return False`
> sau vòng lặp).
'''),
    ],
    pitfalls=[
        r'''`range(1, n)` dừng ở `n - 1`. Muốn lặp từ 1 đến `n` phải viết `range(1, n + 1)`.''',
        r'''Khởi tạo biến tích luỹ **ngoài** vòng lặp. Đặt `tong = 0` trong thân vòng lặp thì mỗi vòng lại bị xoá về 0.''',
        r'''Tính tích thì khởi tạo bằng `1`, không phải `0` (nhân với 0 luôn ra 0).''',
        r'''Tìm lớn nhất thì khởi tạo bằng phần tử đầu tiên, không phải `0`: với list toàn số âm, khởi tạo `0` cho kết quả sai.''',
        r'''`for i in n:` với `n` là số nguyên gây `TypeError`. Số nguyên không phải dãy; dùng `range(n)`.''',
        r'''`return` đặt trong thân vòng lặp làm hàm dừng ngay ở vòng đầu. Lệnh "không tìm thấy" phải nằm **sau** vòng lặp.''',
        r'''`range(5, 2)` là dãy rỗng (không tự đếm lùi). Muốn đếm lùi phải có bước âm: `range(5, 2, -1)`.''',
    ],
    quiz=[
        dict(id="d04-q01", topic="loop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
total = 0
for i in range(2, 7):
    total += i
print(total)
''',
             options=["20", "27", "18", "14"], answer=0, verify="stdout",
             explain=r'''`range(2, 7)` sinh 2, 3, 4, 5, 6 (không gồm 7), tổng là 20. Chọn 27 là do tính cả 7; chọn 18 là do bỏ sót số 2.'''),
        dict(id="d04-q02", topic="loop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
print(list(range(4)), list(range(2, 5)), list(range(10, 0, -3)))
''',
             options=["[0, 1, 2, 3] [2, 3, 4] [10, 7, 4, 1]",
                      "[0, 1, 2, 3, 4] [2, 3, 4, 5] [10, 7, 4, 1]",
                      "[1, 2, 3, 4] [2, 3, 4] [10, 7, 4, 1]",
                      "[0, 1, 2, 3] [2, 3, 4] [10, 7, 4, 1, -2]"],
             answer=0, verify="stdout",
             explain=r'''`range` bắt đầu từ 0 nếu chỉ có một tham số và không bao giờ gồm biên phải. Với bước `-3`: 10, 7, 4, 1; số tiếp theo là `-2` đã vượt qua biên `0` nên dừng.'''),
        dict(id="d04-q03", topic="loop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
r = range(3, 12, 4)
print(len(r), r[0], r[-1])
''',
             options=["3 3 11", "3 3 12", "2 3 7", "9 3 11"], answer=0, verify="stdout",
             explain=r'''`range(3, 12, 4)` là dãy 3, 7, 11: có 3 phần tử, đầu là 3, cuối là 11. `range` là dãy nên dùng được `len()` và chỉ mục, kể cả chỉ số âm.'''),
        dict(id="d04-q04", topic="loop", type="concept",
             q="Vòng lặp `for x in seq:` chạy trên dãy `seq` có 5 phần tử. Phép kiểm tra \"còn phần tử?\" diễn ra bao nhiêu lần?",
             options=["6", "5", "4", "1"], answer=0,
             explain=r'''Thân vòng lặp chạy 5 lần, nhưng phép kiểm tra diễn ra `n + 1 = 6` lần: 5 lần trả lời "còn" và lần thứ 6 trả lời "hết" để thoát vòng lặp.'''),
        dict(id="d04-q05", topic="loop", type="concept",
             q="Trong vòng lặp `for item in lst:` kèm thân `print(item)`, tên `item` được gọi là gì?",
             options=["Biến vòng lặp", "Dãy để lặp", "Thân vòng lặp", "Biến tích luỹ"], answer=0,
             explain=r'''`item` là biến vòng lặp: mỗi vòng nó được gán phần tử kế tiếp. `lst` là dãy để lặp, còn `print(item)` là thân vòng lặp.'''),
        dict(id="d04-q06", topic="loop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
tich = 1
for i in range(1, 5):
    tich = tich * i
print(tich)
''',
             options=["24", "120", "0", "10"], answer=0, verify="stdout",
             explain=r'''`range(1, 5)` là 1, 2, 3, 4 nên tích là `1 * 2 * 3 * 4 = 24`. Kết quả 120 là do tính cả 5; kết quả 10 là do nhầm thành phép cộng.'''),
        dict(id="d04-q07", topic="loop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
nums = [3, 5, 2]
for x in nums:
    total = 0
    total = total + x
print(total)
''',
             options=["2", "10", "0", "3"], answer=0, verify="stdout",
             explain=r'''`total = 0` nằm **trong** thân vòng lặp nên mỗi vòng lại bị xoá về 0. Sau vòng cuối, `total` chỉ còn bằng phần tử cuối là 2. Phải khởi tạo biến tích luỹ ở ngoài vòng lặp.'''),
        dict(id="d04-q08", topic="loop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "a b  c"
kq = ""
for ch in s:
    if ch != " ":
        kq = kq + ch
print(kq, len(kq))
''',
             options=["abc 3", "a b  c 6", "abc 6", "cba 3"], answer=0, verify="stdout",
             explain=r'''Chuỗi là dãy các ký tự. Vòng lặp chỉ ghép những ký tự khác dấu cách vào biến tích luỹ `kq`, theo đúng thứ tự, nên được `abc` dài 3.'''),
        dict(id="d04-q09", topic="loop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
dem = 0
for ch in "Computational Thinking":
    if ch in "aeiou":
        dem += 1
print(dem)
''',
             options=["8", "7", "6", "22"], answer=0, verify="stdout",
             explain=r'''Đây là mẫu tích luỹ để đếm. `Computational` có 6 nguyên âm (o, u, a, i, o, a) và `Thinking` có 2 (i, i), tổng cộng 8.'''),
        dict(id="d04-q10", topic="loop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
nums = [-5, -2, -9]
lon_nhat = 0
for x in nums:
    if x > lon_nhat:
        lon_nhat = x
print(lon_nhat)
''',
             options=["0", "-2", "-9", "-5"], answer=0, verify="stdout",
             explain=r'''Không số âm nào lớn hơn giá trị khởi tạo `0`, nên `lon_nhat` giữ nguyên là 0, là kết quả sai. Phải khởi tạo `lon_nhat = nums[0]` thì mới ra `-2`.'''),
        dict(id="d04-q11", topic="loop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
kq = []
for i in range(1, 10, 2):
    kq.append(i * i)
print(kq)
''',
             options=["[1, 9, 25, 49, 81]", "[1, 4, 9, 16, 25]", "[1, 9, 25, 49]", "[1, 3, 5, 7, 9]"],
             answer=0, verify="stdout",
             explain=r'''`range(1, 10, 2)` là 1, 3, 5, 7, 9. Biến tích luỹ ở đây là một list: mỗi vòng thêm bình phương của `i` vào cuối.'''),
        dict(id="d04-q12", topic="loop", type="bug",
             q="Đoạn code sau định tạo danh sách `[1, 2, 3, 4]`. Chạy thì điều gì xảy ra?",
             code=r'''
n = 4
nums = []
for i in n:
    nums.append(i)
print(nums)
''',
             options=["Lỗi TypeError", "In ra: [1, 2, 3, 4]", "In ra: [0, 1, 2, 3]", "In ra: [4]"], answer=0,
             verify="error:TypeError",
             explain=r'''Số nguyên không phải là một dãy (sequence) nên không lặp qua được: `TypeError: 'int' object is not iterable`. Cách đúng: `for i in range(1, n + 1):`.'''),
        dict(id="d04-q13", topic="loop", type="concept",
             q="Với một chuỗi `s` bất kỳ, khi gọi `co_chu_so(s)` thì dòng `if d in s:` được thực thi bao nhiêu lần?",
             code=r'''
def co_chu_so(s):
    """Điều kiện: s là chuỗi."""
    for d in "0123456789":
        if d in s:
            return True
    return False
''',
             options=["Từ 1 đến 10 lần", "Chính xác 10 lần", "Chính xác len(s) lần", "Từ 1 đến len(s) lần"],
             answer=0,
             explain=r'''Vòng lặp chạy trên chuỗi 10 chữ số chứ không phải trên `s`. Nếu `s` chứa `0` thì `return True` ngay ở lần đầu (1 lần); nếu `s` không chứa chữ số nào thì dòng `if` chạy đủ 10 lần.'''),
        dict(id="d04-q14", topic="loop", type="output",
             q="Hàm dưới đây bị thụt lề sai dòng `return False`. Đoạn code in ra gì?",
             code=r'''
def co_chu_so(s):
    for d in "0123456789":
        if d in s:
            return True
        return False

print(co_chu_so("a0"), co_chu_so("a5"))
''',
             options=["True False", "True True", "False False", "False True"], answer=0, verify="stdout",
             explain=r'''`return False` nằm trong thân vòng lặp nên hàm luôn kết thúc ở vòng đầu tiên, chỉ kịp kiểm tra chữ số `0`. Chuỗi `"a5"` có chữ số nhưng không có `0` nên bị trả về `False`.'''),
        dict(id="d04-q15", topic="loop", type="fill",
             q="Hàm `count(n)` cần in các số `1, 2, ..., n`, mỗi số một dòng. Cần điền gì vào `___`?",
             code=r'''
def count(n):
    """Điều kiện: n là số nguyên >= 1."""
    for num in range(___):
        print(num)
''',
             options=["1, n + 1", "1, n", "n", "0, n + 1"], answer=0,
             explain=r'''`range(1, n + 1)` sinh từ 1 đến `n`. `range(1, n)` thiếu số `n`; `range(n)` chạy từ 0 đến `n - 1`; `range(0, n + 1)` in thừa số 0.'''),
        dict(id="d04-q16", topic="loop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
for i in range(5, 2):
    print(i)
print("xong")
''',
             options=["xong", "5\n4\n3\nxong", "5\n4\nxong", "2\n3\n4\nxong"], answer=0, verify="stdout",
             explain=r'''Bước mặc định là `+1`, mà 5 đã lớn hơn biên phải 2 nên `range(5, 2)` rỗng, thân vòng lặp chạy 0 lần. Muốn đếm lùi phải viết `range(5, 2, -1)`.'''),
    ],
    exercises=[
        dict(id="d04-e01", topic="loop", level=1, mode="function",
             title="Tổng các số chẵn từ 1 đến n",
             recap=r'''
`range(start, stop, step)` sinh các số từ `start`, mỗi lần tăng `step`, và **không gồm** `stop`.
Muốn đi tới hết `n` phải viết `stop` là `n + 1`.

**Mẫu tích luỹ**: khởi tạo biến tích luỹ **ngoài** vòng lặp (`tong = 0`), cập nhật nó **trong**
vòng lặp, dùng kết quả **sau** vòng lặp.
''',
             example=r'''
Tính tổng mọi số nguyên từ 1 đến `n`:

```python
def tong_den(n):
    tong = 0                      # khởi tạo ngoài vòng lặp
    for i in range(1, n + 1):     # 1, 2, ..., n
        tong = tong + i           # cập nhật trong vòng lặp
    return tong                   # dùng sau vòng lặp

print(tong_den(4))                # 10
```

Bài dưới đây giữ nguyên khung này, chỉ khác ở chỗ **chọn số nào để cộng**: đổi bước nhảy của
`range`, hoặc thêm một lệnh `if` trong thân vòng lặp.
''',
             statement=r'''
Viết hàm `tong_chan(n)` trả về tổng các số **chẵn** trong đoạn từ 1 đến `n` (tính cả `n`).

Ví dụ: `tong_chan(10)` trả về `30` vì 2 + 4 + 6 + 8 + 10 = 30; `tong_chan(1)` trả về `0`.

Hãy dùng vòng lặp `for` với `range` và mẫu tích luỹ.
''',
             starter=r'''
def tong_chan(n):
    """Trả về tổng các số chẵn từ 1 đến n.

    Tham số:
        n (int): n >= 0.
    Trả về:
        int: tổng 2 + 4 + ... (các số chẵn không vượt quá n).
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def tong_chan(n):
    """Trả về tổng các số chẵn từ 1 đến n."""
    tong = 0                        # biến tích luỹ, khởi tạo ngoài vòng lặp
    for i in range(2, n + 1, 2):    # 2, 4, 6, ... không vượt quá n
        tong = tong + i
    return tong
''',
             hints=["Khởi tạo `tong = 0` trước vòng lặp, cộng dồn trong vòng lặp, `return tong` sau vòng lặp.",
                    "Cách 1: lặp `for i in range(1, n + 1)` và chỉ cộng khi `i % 2 == 0`.",
                    "Cách 2: để `range` sinh sẵn số chẵn: `range(2, n + 1, 2)`."],
             tests=[dict(call="tong_chan(10)", expect="30"),
                    dict(call="tong_chan(1)", expect="0"),
                    dict(call="tong_chan(2)", expect="2"),
                    dict(call="tong_chan(0)", expect="0"),
                    dict(call="tong_chan(7)", expect="12"),
                    dict(call="tong_chan(100)", expect="2550")]),
        dict(id="d04-e02", topic="loop", level=2, mode="function",
             title="Lọc lấy chữ số",
             recap=r'''
Chuỗi cũng là một **dãy**: `for ch in s` lần lượt gán từng ký tự của `s` cho biến vòng lặp `ch`.

Biến tích luỹ có thể là một **chuỗi**: khởi tạo bằng chuỗi rỗng `""`, mỗi lần nối thêm một ký tự
bằng `kq = kq + ch`. Phép `ch in "abc"` kiểm tra ký tự `ch` có nằm trong chuỗi `"abc"` hay không.
''',
             example=r'''
Ví dụ của slide, loại bỏ khoảng trắng khỏi chuỗi:

```python
def bo_khoang_trang(s):
    kq = ""                  # biến tích luỹ là chuỗi rỗng
    for ch in s:
        if ch != " ":        # chỉ giữ ký tự không phải khoảng trắng
            kq = kq + ch
    return kq

print(bo_khoang_trang("a b  c"))    # abc
```

Bài dưới đây chỉ thay điều kiện giữ lại ký tự.
''',
             statement=r'''
Slide Bài 5 có ví dụ "loại bỏ khoảng trắng khỏi chuỗi" bằng mẫu tích luỹ. Bài này là biến thể:
chỉ **giữ lại các chữ số**.

Viết hàm `giu_chu_so(s)` trả về chuỗi gồm các ký tự chữ số (`0`–`9`) của `s`, theo đúng thứ tự
xuất hiện. Mọi ký tự khác bị bỏ đi.

Ví dụ: `giu_chu_so("SDT: 0912-345-678")` trả về `"0912345678"`; `giu_chu_so("abc")` trả về `""`.
''',
             starter=r'''
def giu_chu_so(s):
    """Trả về chuỗi chỉ gồm các chữ số của s, giữ nguyên thứ tự.

    Tham số:
        s (str): chuỗi bất kỳ.
    Trả về:
        str: các ký tự chữ số của s.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def giu_chu_so(s):
    """Trả về chuỗi chỉ gồm các chữ số của s, giữ nguyên thứ tự."""
    kq = ""                     # biến tích luỹ là một chuỗi
    for ch in s:
        if ch in "0123456789":
            kq = kq + ch
    return kq
''',
             hints=["Biến tích luỹ lần này là chuỗi: khởi tạo `kq = \"\"`.",
                    "Lặp `for ch in s:` rồi kiểm tra `ch in \"0123456789\"` (hoặc `ch.isdigit()`).",
                    "Ký tự nào thoả thì ghép vào cuối: `kq = kq + ch`. Nhớ `return kq` đặt sau vòng lặp."],
             tests=[dict(call='giu_chu_so("SDT: 0912-345-678")', expect="'0912345678'"),
                    dict(call='giu_chu_so("")', expect="''"),
                    dict(call='giu_chu_so("abc")', expect="''"),
                    dict(call='giu_chu_so("2026")', expect="'2026'"),
                    dict(call='giu_chu_so("a1b2c3")', expect="'123'"),
                    dict(call='giu_chu_so("  7 tuoi, 08 thang ")', expect="'708'")]),
        dict(id="d04-e03", topic="loop", level=3, mode="stdin",
             title="Nhỏ nhất, lớn nhất, trung bình",
             recap=r'''
Đọc một dòng nhiều số: `nums = [int(x) for x in input().split()]`.

Tìm lớn nhất (hay nhỏ nhất) cũng là mẫu tích luỹ, nhưng biến tích luỹ phải khởi tạo bằng **phần tử
đầu tiên** của dãy. Khởi tạo bằng `0` sẽ sai khi mọi số đều âm (tìm lớn nhất) hoặc đều dương (tìm
nhỏ nhất).

In số thực với 2 chữ số thập phân: `f"{x:.2f}"`.
''',
             example=r'''
Tìm số lớn nhất của một dòng số:

```python
nums = [int(x) for x in input().split()]    # ví dụ nhập: 4 -7 9 2
lon_nhat = nums[0]                          # khởi tạo bằng phần tử đầu
for x in nums:
    if x > lon_nhat:
        lon_nhat = x
print("Lớn nhất:", lon_nhat)                # Lớn nhất: 9
```

Bài dưới đây chạy **ba** biến tích luỹ (nhỏ nhất, lớn nhất, tổng) trong cùng một vòng lặp.
''',
             statement=r'''
Viết chương trình thống kê một dãy số nguyên.

**Input:**

- Dòng 1: số nguyên `n` (`n` ≥ 1).
- Dòng 2: `n` số nguyên cách nhau bởi dấu cách.

**Output:** ba dòng theo đúng mẫu sau, trung bình in với **2 chữ số thập phân**.

Ví dụ, với input

```text
3
5 2 9
```

chương trình in ra

```text
Nhỏ nhất: 2
Lớn nhất: 9
Trung bình: 5.33
```

Yêu cầu luyện tập: **không dùng** `min`, `max`, `sum` có sẵn; hãy tự viết bằng mẫu tích luỹ
trong một vòng lặp.
''',
             starter=r'''
n = int(input())
nums = [int(x) for x in input().split()]

# Viết code của bạn ở đây
''',
             solution=r'''
n = int(input())
nums = [int(x) for x in input().split()]

nho_nhat = nums[0]       # khởi tạo bằng phần tử đầu, không phải 0
lon_nhat = nums[0]
tong = 0
for x in nums:
    if x < nho_nhat:
        nho_nhat = x
    if x > lon_nhat:
        lon_nhat = x
    tong = tong + x

print("Nhỏ nhất:", nho_nhat)
print("Lớn nhất:", lon_nhat)
print(f"Trung bình: {tong / n:.2f}")
''',
             hints=["Cần ba biến tích luỹ: `nho_nhat`, `lon_nhat`, `tong`. Cả ba cập nhật trong cùng một vòng lặp.",
                    "Khởi tạo `nho_nhat` và `lon_nhat` bằng `nums[0]`; nếu khởi tạo bằng 0 sẽ sai với dãy toàn số âm.",
                    "Trung bình là `tong / n`, in bằng `f\"Trung bình: {tong / n:.2f}\"`."],
             tests=[dict(stdin="3\n5 2 9\n", stdout="Nhỏ nhất: 2\nLớn nhất: 9\nTrung bình: 5.33\n"),
                    dict(stdin="1\n7\n", stdout="Nhỏ nhất: 7\nLớn nhất: 7\nTrung bình: 7.00\n"),
                    dict(stdin="4\n-3 -8 -1 -5\n", stdout="Nhỏ nhất: -8\nLớn nhất: -1\nTrung bình: -4.25\n"),
                    dict(stdin="5\n10 10 10 10 10\n", stdout="Nhỏ nhất: 10\nLớn nhất: 10\nTrung bình: 10.00\n"),
                    dict(stdin="6\n1 2 3 4 5 6\n", stdout="Nhỏ nhất: 1\nLớn nhất: 6\nTrung bình: 3.50\n"),
                    dict(stdin="2\n0 -1\n", stdout="Nhỏ nhất: -1\nLớn nhất: 0\nTrung bình: -0.50\n")]),
    ],
)
