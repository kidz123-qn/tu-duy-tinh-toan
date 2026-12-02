DAY = dict(
    day=21,
    theory=[
        dict(h="Đệ quy với hai base case: Fibonacci", md=r'''
Các hàm đệ quy hôm trước mỗi lần chỉ gọi lại chính nó **một** lần và có một điểm dừng. Dãy
Fibonacci là ví dụ đầu tiên mà mỗi bước cần tới **hai** kết quả nhỏ hơn.

Dãy Fibonacci là 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, … Hai số đầu được cho sẵn; từ vị trí thứ 2, mỗi
số bằng tổng của hai số đứng ngay trước nó (vị trí đánh số từ 0):

| `n` | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| `F(n)` | 0 | 1 | 1 | 2 | 3 | 5 | 8 |

Định nghĩa đệ quy cần **hai base case**, một điều rất phổ biến trong đệ quy:

- `F(0) = 0` và `F(1) = 1` (base case: cho sẵn, không phải tính)
- `F(n) = F(n-1) + F(n-2)` với `n >= 2` (recursive case)

```python
def fibo_rec(n):
    """Trả về F(n). n: số nguyên không âm."""
    if n == 0 or n == 1:
        return n
    else:
        return fibo_rec(n-1) + fibo_rec(n-2)
```

Hàm gần như chép lại định nghĩa toán học nên ngắn gọn, dễ đọc, dễ cài đặt. Dòng `return n` gộp cả
hai base case: `n` là 0 thì trả về 0, `n` là 1 thì trả về 1. Thử lần theo `fibo_rec(3)`:

1. 3 không phải base case, nên cần `fibo_rec(2) + fibo_rec(1)`.
2. `fibo_rec(2)` cần `fibo_rec(1) + fibo_rec(0)`, hai lời gọi này là base case: `1 + 0 = 1`.
3. `fibo_rec(1)` còn lại là base case, trả về 1.
4. Kết quả: `1 + 1 = 2`.

**Vì sao cần hai base case?** Recursive case lùi về **hai** bài toán nhỏ hơn, `n-1` và `n-2`, và
bước lùi `n-2` có thể nhảy qua một điểm dừng. Nếu chỉ dừng ở `n == 0` thì `fibo_rec(1)` sẽ gọi
`fibo_rec(-1)`; lời gọi này lùi tiếp về -2, -3, … và không bao giờ gặp điểm dừng.

> Recursive case lùi xa nhất mấy bước thì cần bấy nhiêu base case liên tiếp để chặn. Ở đây lùi xa
> nhất 2 bước nên cần chặn cả `n == 0` lẫn `n == 1`.
'''),
        dict(h="Vì sao fibo_rec chậm, và bản lặp fibo_iter", md=r'''
`fibo_rec` cho kết quả đúng nhưng làm rất nhiều việc thừa. Dưới đây là **cây lời gọi** của
`fibo_rec(4)`: mỗi dòng là một lời gọi, dòng thụt vào là lời gọi do dòng phía trên nó sinh ra.

```text
fibo_rec(4)
    fibo_rec(3)
        fibo_rec(2)
            fibo_rec(1)
            fibo_rec(0)
        fibo_rec(1)
    fibo_rec(2)
        fibo_rec(1)
        fibo_rec(0)
```

Có 9 lời gọi, trong đó `fibo_rec(2)` bị tính lại từ đầu **hai lần**. Hàm không nhớ kết quả đã có:
cần giá trị nào là nó tính lại cả nhánh của giá trị đó. Khi `n` lớn, cây lời gọi phình to rất nhanh.

| `n` | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 10 | 20 |
|---|---|---|---|---|---|---|---|---|---|
| Số lời gọi `fibo_rec` | 1 | 1 | 3 | 5 | 9 | 15 | 25 | 177 | 21891 |

Số lời gọi của `n` bằng số lời gọi của `n-1` cộng số lời gọi của `n-2` cộng 1 (chính nó). Ví dụ với
`n = 4`: 5 + 3 + 1 = 9. Vì vậy số khung gọi hàm (frame) tăng **gần như theo cấp số nhân**: `n` tăng
từ 10 lên 20 thì số lời gọi tăng hơn 100 lần.

Bản lặp thì không tính lại gì. Nó đi từ dưới lên, tính mỗi số Fibonacci đúng một lần, và chỉ giữ
**hai số gần nhất** vì chừng đó là đủ để tính số kế tiếp:

```python
def fibo_iter(n):
    if n == 0 or n == 1:
        return n
    else:
        a = 0
        b = 1
        for i in range(2, n+1):   # đầu mỗi vòng lặp: a = F(i-2), b = F(i-1)
            t = a
            a = b
            b = a + t             # cuối vòng lặp:    a = F(i-1), b = F(i)
        return b
```

Truy vết `fibo_iter(5)`, giá trị các biến ở **cuối** mỗi vòng lặp:

| `i` | `t` | `a` | `b` |
|---|---|---|---|
| trước vòng lặp | | 0 | 1 |
| 2 | 0 | 1 | 1 |
| 3 | 1 | 1 | 2 |
| 4 | 1 | 2 | 3 |
| 5 | 2 | 3 | 5 |

Vòng lặp chạy 4 lần rồi hàm trả về `b`, tức 5. Biến `t` giữ tạm giá trị cũ của `a`: thiếu nó thì
sau lệnh `a = b`, giá trị cũ của `a` bị mất trước khi kịp cộng vào `b`.

Fibonacci dễ viết bằng đệ quy; viết bằng vòng lặp phải nghĩ kỹ hơn về giới hạn lặp và ý nghĩa của
`a`, `b`, `t`, nhưng đổi lại chạy hiệu quả hơn nhiều: `fibo_iter(20)` chỉ lặp 19 lần, còn
`fibo_rec(20)` cần 21891 lời gọi.
'''),
        dict(h="Dữ liệu lồng nhau: vòng for lồng là không đủ", md=r'''
Fibonacci còn viết lại được bằng vòng lặp. Có một loại bài toán mà vòng lặp không lo nổi: dữ liệu
**lồng nhau** với độ sâu không biết trước, tức là list chứa list, list con lại chứa list khác. Ví
dụ một mục lục nhiều cấp:

```python
muc_luc = [
    'Lời nói đầu',
    '1 Nền tảng',
    ['1.1 Biến',
     '1.2 Hàm',
     ['Tham số', 'Giá trị trả về'],
     '1.3 Vòng lặp'],
    '2 Sắp xếp',
]
```

List ngoài cùng có 4 phần tử: ba chuỗi và **một** list con chứa các mục nhỏ của chương 1. Trong list
con đó lại có một list con nữa, nên dữ liệu này lồng hai mức.

Ta muốn in mỗi mục một dòng, mục con thụt vào. Một vòng `for` chỉ đi qua 4 phần tử cấp ngoài cùng;
gặp list con, nó in nguyên cả list dạng `['1.1 Biến', ...]`. Thêm `if isinstance(item, list)` (hàm
này cho `True` khi `item` là một list) cùng một vòng `for` bên trong thì xử lý được **một** mức lồng:

```python
def print_outline_v2(outline):
    for item in outline:
        if isinstance(item, list):            # item là list con
            for subitem in item:
                print(' ' * 4 + str(subitem))
        else:
            print(item)
```

Gọi `print_outline_v2(muc_luc)` thì được:

```text
Lời nói đầu
1 Nền tảng
    1.1 Biến
    1.2 Hàm
    ['Tham số', 'Giá trị trả về']
    1.3 Vòng lặp
2 Sắp xếp
```

Vòng `for` bên trong chỉ biết in từng `subitem`. Khi `subitem` lại là một list, nó vẫn in nguyên cả
list, vì trong code không còn vòng lặp nào để đi sâu thêm. Muốn xử lý hai mức lồng phải viết ba vòng
`for` lồng nhau, và cứ thêm một mức lồng lại phải thêm một vòng.

Vấn đề là số vòng `for` phải cố định ngay lúc viết chương trình, còn dữ liệu lồng sâu bao nhiêu mức
thì ta **không biết trước**. Không thể viết sẵn chương trình cho "độ sâu bất kỳ" bằng vòng `for`.
'''),
        dict(h="In mục lục bằng đệ quy", md=r'''
Nhìn lại dữ liệu: mục lục là một list, mỗi phần tử của nó hoặc là một chuỗi, hoặc là **một mục lục
nhỏ hơn**. Dữ liệu chứa bản thu nhỏ của chính nó, nên hàm xử lý cũng có thể gọi lại chính nó: gặp
list con thì giao list con đó cho **chính hàm này**, với mức thụt lề tăng thêm 1.

```python
def indent(level):
    return ' ' * level

def print_outline_rec(outline, level):
    for item in outline:
        if isinstance(item, list):
            print_outline_rec(item, level+1)   # recursive case
        else:
            print(indent(level) + item)        # base case
```

- **Base case**: phần tử là chuỗi → in ra với mức thụt lề hiện tại, không gọi đệ quy.
- **Recursive case**: phần tử là list → gọi lại chính hàm với list con và `level+1`.
- Tham số `level` cho biết đang ở mức lồng thứ mấy. Mỗi lời gọi có `level` riêng trong khung của nó,
  nên khi lời gọi con kết thúc, lời gọi cha chạy tiếp với `level` cũ.

Lần theo `print_outline_rec(outline, 0)` với

```python
outline = ['Intro', ['Part 1', ['Detail 1.1', 'Detail 1.2'], 'Part 2'], 'Conclusion']
```

1. Lời gọi 1 (`level` là 0): in `Intro`. Phần tử kế tiếp là list nên gọi đệ quy và **tạm dừng** ở đó.
2. Lời gọi 2 (`level` là 1): in `Part 1` thụt 1 dấu cách. Lại gặp list con, lại gọi đệ quy.
3. Lời gọi 3 (`level` là 2): in hai dòng `Detail` thụt 2 dấu cách. Hết list nên kết thúc.
4. Quay về lời gọi 2: in `Part 2`, rồi kết thúc.
5. Quay về lời gọi 1: in `Conclusion`.

```text
Intro
 Part 1
  Detail 1.1
  Detail 1.2
 Part 2
Conclusion
```

Cùng một đoạn mã xử lý được mục lục lồng sâu bao nhiêu cũng được, không phải thêm vòng lặp. Vòng
`for` vẫn còn đó, nhưng nó chỉ đi **ngang** qua các phần tử cùng cấp; việc đi **xuống** cấp sâu hơn
là của lời gọi đệ quy.

**Đếm số lời gọi:** lời gọi ban đầu tính là 1, sau đó **mỗi list con** (ở bất kỳ độ sâu nào, kể cả
list rỗng) gây thêm đúng một lời gọi; chuỗi không gây lời gọi nào. Ví dụ trên có 2 list con nên
`print_outline_rec(outline, 0)` dẫn tới tổng cộng 3 lời gọi.
'''),
        dict(h="Mẫu lập trình đệ quy và chia để trị", md=r'''
Giai thừa, Fibonacci và in mục lục trông khác nhau nhưng dùng chung một khuôn. Để giải bài toán P
trên một dữ liệu đầu vào bằng đệ quy, đi theo ba bước:

1. **Phân rã dữ liệu**: chia dữ liệu thành một hay nhiều phần nhỏ hơn.
2. **Base case**: phần đủ nhỏ thì trả lời trực tiếp.
3. **Recursive case**: phần còn lớn thì gọi đệ quy để giải P trên phần nhỏ hơn, rồi **kết hợp**
   (recombine) các kết quả thành lời giải cuối.

Kỹ thuật này thường được gọi là **chia để trị** (divide and conquer): chia bài toán lớn thành các
bài toán nhỏ cùng dạng, giải từng bài nhỏ, rồi ghép các lời giải lại.

| Bài toán | Phân rã | Base case | Recursive case | Kết hợp |
|---|---|---|---|---|
| Giai thừa `n!` | `n` thành bài toán `n-1` | `n == 0` → trả về 1 | cần `(n-1)!` | nhân với `n` |
| Fibonacci `F(n)` | hai bài toán `n-1` và `n-2` | `n` là 0 hoặc 1 → trả về `n` | cần `F(n-1)` và `F(n-2)` | cộng hai kết quả |
| In mục lục | từng item trong list | item là chuỗi → in ra | item là list → gọi với `level+1` | các dòng in ra ghép thành mục lục |

Cách đọc một hàng, lấy giai thừa của 4 làm ví dụ: phân rã thành bài toán nhỏ hơn là `3!`; lời gọi
đệ quy trả về 6; bước kết hợp nhân 6 với 4, được 24.

Hai điều kiện để mẫu này chạy đúng:

- Mỗi lời gọi đệ quy phải nhận phần dữ liệu **nhỏ hơn thật sự**, để từng bước **tiến tới base
  case**. Nếu có lời gọi nhận lại đúng dữ liệu cũ thì hàm quay vòng vô hạn.
- Kết quả của lời gọi đệ quy phải được **dùng** trong bước kết hợp. Gọi đệ quy rồi bỏ kết quả đi
  thì công sức của các lời gọi con mất hết.

**Đệ quy hay vòng lặp?** Giai thừa và Fibonacci làm được bằng cả hai: bản đệ quy sát định nghĩa nên
dễ viết và dễ đọc, bản lặp thường chạy hiệu quả hơn. Với dữ liệu lồng nhau có độ sâu bất kỳ, ta
không biết trước cần bao nhiêu vòng lặp, nên đệ quy là **cần thiết**.
'''),
    ],
    pitfalls=[
        r'''Thiếu một base case của Fibonacci: nếu chỉ kiểm tra `n == 0` thì `fibo(1)` gọi `fibo(-1)`, đi mãi về số âm và kết thúc bằng `RecursionError`.''',
        r'''`fibo_rec` ngắn nhưng rất tốn: `fibo_rec(5)` đã cần 15 lời gọi, `fibo_rec(20)` cần 21891 lời gọi. Bản lặp `fibo_iter` chỉ cần một vòng `for`.''',
        r'''Trong `fibo_iter` phải lưu `t = a` trước khi gán `a = b`; nếu viết `a = b` rồi `b = a + a` thì mất giá trị cũ của `a`.''',
        r'''Gọi đệ quy trên list con mà quên dùng kết quả (viết `dem(x)` thay vì `n += dem(x)`) thì mọi thứ nằm trong list con bị bỏ sót.''',
        r'''Quên tăng mức khi đi xuống (`level` thay vì `level+1`) thì mọi dòng bị in cùng một mức thụt lề.''',
        r'''Khi đếm số lời gọi của hàm xử lý list lồng nhau: mỗi **list con** gây một lời gọi, còn chuỗi hay số thì không. Đừng quên cộng lời gọi ban đầu.''',
        r'''Một vòng `for` lồng thêm chỉ xử lý thêm đúng một mức lồng. Thấy đề nói "độ sâu bất kỳ" là phải nghĩ tới đệ quy.''',
    ],
    quiz=[
        dict(id="d21-q01", topic="rec", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def fibo_rec(n):
    if n == 0 or n == 1:
        return n
    else:
        return fibo_rec(n-1) + fibo_rec(n-2)

print(fibo_rec(6))
''',
             options=["8", "13", "5", "6"], answer=0, verify="stdout",
             explain=r'''Dãy bắt đầu từ `F(0) = 0`: 0, 1, 1, 2, 3, 5, 8. Vậy `F(6) = 8`. Chọn 13 là do đếm vị trí từ 1 hoặc bắt đầu dãy bằng 1, 1.'''),
        dict(id="d21-q02", topic="rec", type="concept",
             q="Hàm `fibo_rec` trong slide có những base case nào?",
             options=["Hai base case: `n == 0` và `n == 1`", "Một base case: `n == 0`",
                      "Một base case: `n == 1`", "Không có base case vì hàm luôn gọi lại chính nó"],
             answer=0,
             explain=r'''Recursive case lùi về cả `n-1` lẫn `n-2` nên cần hai điểm dừng `F(0) = 0` và `F(1) = 1`. Trong code chúng được gộp thành `if n == 0 or n == 1: return n`.'''),
        dict(id="d21-q03", topic="rec", type="output",
             q="Biến `dem` đếm số lần hàm `fibo_rec` được gọi. Đoạn code sau in ra gì?",
             code=r'''
dem = 0

def fibo_rec(n):
    global dem
    dem += 1
    if n == 0 or n == 1:
        return n
    return fibo_rec(n-1) + fibo_rec(n-2)

fibo_rec(5)
print(dem)
''',
             options=["15", "5", "9", "25"], answer=0, verify="stdout",
             explain=r'''Số lời gọi C(n) = C(n-1) + C(n-2) + 1 với C(0) = C(1) = 1, nên C(2) = 3, C(3) = 5, C(4) = 9, C(5) = 15. Đây là lý do `fibo_rec` chạy chậm khi `n` lớn.'''),
        dict(id="d21-q04", topic="rec", type="concept",
             q="Trong `fibo_iter`, ngay **đầu** mỗi vòng lặp với biến vòng lặp `i` (trước khi chạy `t = a`), `a` và `b` đang giữ giá trị nào?",
             code=r'''
def fibo_iter(n):
    if n == 0 or n == 1:
        return n
    else:
        a = 0
        b = 1
        for i in range(2, n+1):    # a = F(???), b = F(???)
            t = a
            a = b
            b = a + t
        return b
''',
             options=["a = F(i-2), b = F(i-1)", "a = F(i-1), b = F(i-2)",
                      "a = F(i-1), b = F(i)", "a = F(i), b = F(i-1)"],
             answer=0,
             check=r'''
def F(n):
    return n if n < 2 else F(n-1) + F(n-2)

a, b = 0, 1
ok = True
for i in range(2, 15):
    ok = ok and a == F(i-2) and b == F(i-1)
    t = a
    a = b
    b = a + t
print("a = F(i-2), b = F(i-1)" if ok else "sai")
''',
             explain=r'''Lần lặp đầu `i = 2` có `a = 0 = F(0)` và `b = 1 = F(1)`. Thân vòng lặp đẩy cả hai tiến một bước, nên **cuối** vòng lặp mới là `a = F(i-1), b = F(i)`.'''),
        dict(id="d21-q05", topic="rec", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
a = 0
b = 1
for i in range(2, 6):
    t = a
    a = b
    b = a + t
print(a, b)
''',
             options=["3 5", "5 8", "2 3", "5 5"], answer=0, verify="stdout",
             explain=r'''Vòng lặp chạy với `i` = 2, 3, 4, 5. Cặp `(a, b)` lần lượt là (1, 1), (1, 2), (2, 3), (3, 5), tức `a = F(4)` và `b = F(5)`.'''),
        dict(id="d21-q06", topic="rec", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
muc_luc = ['Mở đầu', ['Biến', 'Kiểu'], 'Kết']
for item in muc_luc:
    print(item)
''',
             options=["Mở đầu\n['Biến', 'Kiểu']\nKết", "Mở đầu\nBiến\nKiểu\nKết",
                      "Mở đầu\n    Biến\n    Kiểu\nKết", "Mở đầu\nKết"],
             answer=0, verify="stdout",
             explain=r'''Một vòng `for` chỉ duyệt cấp ngoài cùng. Phần tử thứ hai là cả một list nên bị in nguyên dạng list, giống `print_outline_v1` trong slide.'''),
        dict(id="d21-q07", topic="rec", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def in_muc_luc(ds, level):
    for item in ds:
        if isinstance(item, list):
            in_muc_luc(item, level + 1)
        else:
            print('-' * level + item)

in_muc_luc(['A', ['B', ['C'], 'D'], 'E'], 0)
''',
             options=["A\n-B\n--C\n-D\nE", "A\n-B\n--C\n--D\nE", "A\nB\nC\nD\nE", "A\n-B\n-C\n-D\n-E"],
             answer=0, verify="stdout",
             explain=r'''`level` là tham số riêng của từng lời gọi. Sau khi lời gọi cho `['C']` (mức 2) kết thúc, ta quay về lời gọi mức 1 nên `D` chỉ có một dấu gạch; `E` thuộc lời gọi mức 0.'''),
        dict(id="d21-q08", topic="rec", type="concept",
             q="Tổng cộng hàm `print_outline_rec` được gọi bao nhiêu lần (kể cả lần gọi đầu tiên)?",
             code=r'''
def print_outline_rec(outline, level):
    for item in outline:
        if isinstance(item, list):
            print_outline_rec(item, level+1)
        else:
            print(' ' * level + item)

outline = ['Chương 1',
           ['Mục 1.1',
            ['Ý a', 'Ý b'],
            'Mục 1.2',
            ['Ý c']],
           'Chương 2',
           ['Mục 2.1']]
print_outline_rec(outline, 0)
''',
             options=["5", "4", "8", "3"], answer=0,
             check=r'''
dem = 0

def print_outline_rec(outline, level):
    global dem
    dem += 1
    for item in outline:
        if isinstance(item, list):
            print_outline_rec(item, level+1)

outline = ['Chương 1',
           ['Mục 1.1',
            ['Ý a', 'Ý b'],
            'Mục 1.2',
            ['Ý c']],
           'Chương 2',
           ['Mục 2.1']]
print_outline_rec(outline, 0)
print(dem)
''',
             explain=r'''Có 4 list con (list bắt đầu bằng `'Mục 1.1'`, `['Ý a', 'Ý b']`, `['Ý c']`, `['Mục 2.1']`), mỗi list con gây một lời gọi, cộng lời gọi ban đầu là 5. Số 8 là số dòng được in ra, không phải số lời gọi.'''),
        dict(id="d21-q09", topic="rec", type="concept",
             q="Trong `print_outline_rec`, trường hợp nào là **base case**?",
             options=["Phần tử là chuỗi: in ra với mức thụt lề hiện tại, không gọi đệ quy",
                      "Phần tử là list: gọi lại hàm với `level+1`",
                      "Khi `level` bằng 0",
                      "Khi hàm được gọi lần đầu tiên"],
             answer=0,
             explain=r'''Base case là trường hợp trả lời trực tiếp mà không gọi đệ quy: phần tử là chuỗi thì in luôn. Phần tử là list mới là recursive case.'''),
        dict(id="d21-q10", topic="rec", type="concept",
             q="Theo slide, trường hợp nào đệ quy là **cần thiết** chứ không chỉ là một lựa chọn?",
             options=["Tính giai thừa của `n`",
                      "Tính số Fibonacci thứ `n`",
                      "Tính tổng một list phẳng gồm `n` số",
                      "Xử lý dữ liệu lồng nhau có độ sâu bất kỳ, không biết trước"],
             answer=3,
             explain=r'''Giai thừa, Fibonacci và list phẳng đều làm được bằng vòng lặp. Với dữ liệu lồng nhau độ sâu bất kỳ, ta không biết trước cần bao nhiêu vòng `for` lồng nhau nên phải dùng đệ quy.'''),
        dict(id="d21-q11", topic="rec", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def dem(ds):
    n = 0
    for x in ds:
        if isinstance(x, list):
            n += dem(x)
        else:
            n += 1
    return n

print(dem([1, [2, 3], [4, [5, 6]], []]))
''',
             options=["6", "4", "7", "3"], answer=0, verify="stdout",
             explain=r'''Hàm đếm các phần tử **không phải list** ở mọi độ sâu: 1, 2, 3, 4, 5, 6. List rỗng đóng góp 0. Số 4 là `len` của list ngoài cùng.'''),
        dict(id="d21-q12", topic="rec", type="bug",
             q="Hàm `dem` định đếm mọi số trong list lồng nhau nhưng có lỗi. Đoạn code in ra gì?",
             code=r'''
def dem(ds):
    n = 0
    for x in ds:
        if isinstance(x, list):
            dem(x)
        else:
            n += 1
    return n

print(dem([1, [2, 3], 4]))
''',
             options=["2", "4", "3", "Lỗi RecursionError"], answer=0, verify="stdout",
             explain=r'''Lời gọi `dem(x)` có chạy và trả về 2, nhưng kết quả bị bỏ đi vì không được cộng vào `n`. Chỉ còn 1 và 4 được đếm. Sửa: `n += dem(x)`. Đây là bước "kết hợp" trong mẫu đệ quy.'''),
        dict(id="d21-q13", topic="rec", type="concept",
             q="Thứ tự nào đúng với **mẫu lập trình đệ quy** trong slide?",
             options=["Phân rã dữ liệu → xác định base case → thiết kế recursive case và kết hợp kết quả",
                      "Viết vòng lặp → thêm biến tích luỹ → trả về kết quả",
                      "Kết hợp kết quả → phân rã dữ liệu → xác định base case",
                      "Xác định recursive case → bỏ base case nếu dữ liệu nhỏ → in kết quả"],
             answer=0,
             explain=r'''Ba bước: (1) phân rã dữ liệu thành phần nhỏ hơn, (2) phần đủ nhỏ thì trả lời trực tiếp, (3) phần còn lớn thì gọi đệ quy rồi kết hợp kết quả. Base case không bao giờ được bỏ.'''),
        dict(id="d21-q14", topic="rec", type="concept",
             q="Khi `n` tăng, số khung gọi hàm (frame) mà `fibo_rec(n)` tạo ra tăng như thế nào?",
             options=["Gần như theo cấp số nhân", "Tăng đều, mỗi lần thêm đúng 1 khung",
                      "Tỉ lệ thuận với `n`", "Không đổi, luôn là 2 khung"],
             answer=0,
             explain=r'''Mỗi lời gọi sinh ra hai lời gọi con và rất nhiều giá trị bị tính lại, nên cây lời gọi phình to rất nhanh. Vì thế hàm dễ viết nhưng không hiệu quả với `n` lớn.'''),
        dict(id="d21-q15", topic="rec", type="bug",
             q="Hàm `fibo` dưới đây chỉ có một base case. Chạy đoạn code thì điều gì xảy ra?",
             code=r'''
def fibo(n):
    if n == 0:
        return 0
    return fibo(n-1) + fibo(n-2)

print(fibo(3))
''',
             options=["Lỗi RecursionError", "In ra 2", "In ra 0", "In ra 3"], answer=0,
             verify="error:RecursionError",
             explain=r'''`fibo(1)` không gặp base case nên gọi `fibo(0)` và `fibo(-1)`; `fibo(-1)` lại gọi `fibo(-2)`, `fibo(-3)`… không bao giờ dừng, cho tới khi Python chặn lại bằng `RecursionError`.'''),
        dict(id="d21-q16", topic="rec", type="concept",
             q="Kỹ thuật \"chia dữ liệu thành các phần nhỏ hơn, giải từng phần bằng đệ quy rồi kết hợp kết quả\" thường được gọi là gì?",
             options=["Chia để trị (divide and conquer)", "Mẫu tích luỹ (accumulator pattern)",
                      "Phát triển hướng kiểm thử (TDD)", "Lặp theo chỉ số"],
             answer=0,
             explain=r'''Slide gọi mẫu lập trình đệ quy (phân rã → base case → recursive case và kết hợp) là "chia để trị". Merge Sort và Quick Sort ở Bài 9 cũng dùng đúng kỹ thuật này.'''),
    ],
    exercises=[
        dict(id="d21-e01", topic="rec", level=1, mode="function",
             title="Số cách leo cầu thang",
             recap=r'''
Một hàm đệ quy có thể có **hai base case** và **hai lời gọi đệ quy**, như dãy Fibonacci:
`F(0) = 0`, `F(1) = 1`, `F(n) = F(n-1) + F(n-2)`.

Thiếu một base case thì có lời gọi nhảy qua điểm dừng và đệ quy vô hạn. Cách viết này ngắn và sát
định nghĩa toán học, nhưng tính lặp lại nhiều nên chậm khi `n` lớn.
''',
             example=r'''
Hàm Fibonacci đệ quy của slide:

```python
def fibo_rec(n):
    if n == 0 or n == 1:                         # hai base case
        return n
    return fibo_rec(n - 1) + fibo_rec(n - 2)     # hai lời gọi đệ quy

print(fibo_rec(6))                               # 8
```

Bài dưới đây có cùng công thức truy hồi, chỉ khác giá trị ở hai base case.
''',
             statement=r'''
Bạn leo một cầu thang `n` bậc, mỗi bước leo **1 hoặc 2 bậc**. Bước cuối cùng hoặc dài 1 bậc
(trước đó đã leo `n-1` bậc) hoặc dài 2 bậc (trước đó đã leo `n-2` bậc), nên:

- số cách leo `n` bậc = số cách leo `n-1` bậc + số cách leo `n-2` bậc;
- quy ước có đúng 1 cách leo 0 bậc (đứng yên) và 1 cách leo 1 bậc.

Viết hàm **đệ quy** `so_cach_leo(n)` trả về số cách leo `n` bậc.

Ví dụ: `so_cach_leo(3)` trả về `3` (các cách: 1+1+1, 1+2, 2+1).
''',
             starter=r'''
def so_cach_leo(n):
    """Trả về số cách leo cầu thang n bậc, mỗi bước 1 hoặc 2 bậc.

    Tham số:
        n (int): số bậc, >= 0.
    Trả về:
        int: số cách leo.
    """
    # Viết code của bạn ở đây (hai base case, một recursive case)
    pass
''',
             solution=r'''
def so_cach_leo(n):
    """Trả về số cách leo cầu thang n bậc, mỗi bước 1 hoặc 2 bậc."""
    if n == 0 or n == 1:        # hai base case
        return 1
    return so_cach_leo(n-1) + so_cach_leo(n-2)
''',
             hints=["Bài này có cùng cấu trúc với Fibonacci: hai base case và một recursive case gọi đệ quy hai lần.",
                    "Base case: `n == 0` hoặc `n == 1` đều trả về 1.",
                    "Recursive case: `return so_cach_leo(n-1) + so_cach_leo(n-2)`."],
             tests=[dict(call="so_cach_leo(3)", expect="3"),
                    dict(call="so_cach_leo(0)", expect="1"),
                    dict(call="so_cach_leo(1)", expect="1"),
                    dict(call="so_cach_leo(2)", expect="2"),
                    dict(call="so_cach_leo(5)", expect="8"),
                    dict(call="so_cach_leo(10)", expect="89"),
                    dict(call="so_cach_leo(20)", expect="10946")]),
        dict(id="d21-e02", topic="rec", level=2, mode="function",
             title="Tổng các số trong list lồng nhau",
             recap=r'''
Với dữ liệu **lồng nhau độ sâu bất kỳ**, không biết trước cần bao nhiêu vòng `for` lồng, nên phải
dùng đệ quy. Khuôn mẫu: duyệt từng phần tử; `isinstance(x, list)` cho biết phần tử có phải list
con hay không.

- Phần tử thường → xử lý ngay (base case).
- Phần tử là list → gọi lại chính hàm trên list con và **dùng kết quả trả về** (recursive case).
''',
             example=r'''
Đếm số phần tử (không phải list) trong một list lồng nhau:

```python
def dem_long(ds):
    dem = 0
    for x in ds:
        if isinstance(x, list):
            dem += dem_long(x)      # cộng kết quả của list con vào
        else:
            dem += 1
    return dem

print(dem_long([1, [2, 3], [4, [5]]]))   # 5
```

Lỗi hay gặp: viết `dem_long(x)` mà quên `dem +=`, khiến kết quả của list con bị bỏ đi.
''',
             statement=r'''
Viết hàm **đệ quy** `tong_long(ds)` trả về tổng của mọi số trong `ds`. Mỗi phần tử của `ds` hoặc là
một số, hoặc là một list có cùng cấu trúc (lồng nhau sâu bao nhiêu cũng được). List rỗng có tổng bằng 0.

Ví dụ: `tong_long([1, [2, 3], [4, [5]]])` trả về `15`.

Gợi ý cách nghĩ theo mẫu đệ quy: phân rã thành từng phần tử; phần tử là số thì cộng luôn (base case);
phần tử là list thì nhờ chính hàm tính tổng của list đó rồi cộng vào (recursive case và kết hợp).
''',
             starter=r'''
def tong_long(ds):
    """Trả về tổng mọi số trong list lồng nhau ds.

    Tham số:
        ds (list): mỗi phần tử là số (int/float) hoặc một list cùng cấu trúc.
    Trả về:
        int hoặc float: tổng các số; list rỗng cho 0.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def tong_long(ds):
    """Trả về tổng mọi số trong list lồng nhau ds."""
    tong = 0
    for x in ds:
        if isinstance(x, list):
            tong += tong_long(x)    # recursive case: cộng tổng của list con
        else:
            tong += x               # base case: x là số
    return tong
''',
             hints=["Dùng mẫu tích luỹ: `tong = 0` rồi duyệt từng phần tử `x` của `ds`.",
                    "Kiểm tra `isinstance(x, list)` để biết `x` là list con hay là số.",
                    "Với list con, phải **cộng kết quả** lời gọi đệ quy vào tổng: `tong += tong_long(x)`."],
             tests=[dict(call="tong_long([1, [2, 3], [4, [5]]])", expect="15"),
                    dict(call="tong_long([])", expect="0"),
                    dict(call="tong_long([1, 2, 3])", expect="6"),
                    dict(call="tong_long([[[[7]]]])", expect="7"),
                    dict(call="tong_long([[], [[]], 2.5])", expect="2.5"),
                    dict(call="tong_long([1, [-1], [[10, [20]], 30]])", expect="60")]),
        dict(id="d21-e03", topic="rec", level=3, mode="function",
             title="Các dòng của mục lục",
             recap=r'''
Hàm đệ quy **trả về list** thay vì in: tạo một list kết quả, gặp phần tử thường thì `append`, gặp
list con thì gọi đệ quy và nối kết quả vào bằng `extend` (hoặc `+=`).

Tham số phụ như `level` mang thông tin "đang ở tầng nào" xuống các lời gọi sâu hơn: mỗi lần đi vào
list con thì truyền `level + 1`.
''',
             example=r'''
Làm phẳng một list lồng nhau, kèm độ sâu của từng phần tử:

```python
def lam_phang(ds, level):
    ket_qua = []
    for x in ds:
        if isinstance(x, list):
            ket_qua.extend(lam_phang(x, level + 1))   # nối cả list kết quả của tầng dưới
        else:
            ket_qua.append((x, level))
    return ket_qua

print(lam_phang(["a", ["b", ["c"]], "d"], 0))
# [('a', 0), ('b', 1), ('c', 2), ('d', 0)]
```

Dùng `append` cho lời gọi đệ quy sẽ sai: nó nhét nguyên một list con vào kết quả thay vì nối các phần tử.
''',
             statement=r'''
Hàm `print_outline_rec` trong slide **in** mục lục ra màn hình. Hãy viết phiên bản **trả về** kết quả
để chương trình khác dùng tiếp.

Viết hàm đệ quy `dong_muc_luc(outline, level)` trả về **list các chuỗi**, mỗi chuỗi là một dòng của
mục lục, theo đúng thứ tự xuất hiện. Một mục ở mức `level` được thụt vào `2 * level` dấu cách.
Mỗi phần tử của `outline` là một chuỗi, hoặc một list con (mục lục con, sâu hơn một mức).

Ví dụ:

```python
dong_muc_luc(['A', ['B', ['C'], 'D'], 'E'], 0)
# ['A', '  B', '    C', '  D', 'E']
```

Hàm không được in gì ra màn hình.
''',
             starter=r'''
def dong_muc_luc(outline, level):
    """Trả về list các dòng của mục lục outline, bắt đầu ở mức thụt lề level.

    Tham số:
        outline (list): mỗi phần tử là chuỗi hoặc list con cùng cấu trúc.
        level (int): mức hiện tại, >= 0; mỗi mức thụt vào 2 dấu cách.
    Trả về:
        list: các chuỗi đã thụt lề, theo thứ tự xuất hiện.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def dong_muc_luc(outline, level):
    """Trả về list các dòng của mục lục outline, bắt đầu ở mức thụt lề level."""
    ket_qua = []
    for item in outline:
        if isinstance(item, list):
            # recursive case: lấy các dòng của mục lục con rồi nối vào kết quả
            ket_qua.extend(dong_muc_luc(item, level + 1))
        else:
            # base case: một dòng với mức thụt lề hiện tại
            ket_qua.append("  " * level + item)
    return ket_qua
''',
             hints=["Biến tích luỹ lần này là một list: `ket_qua = []`, cuối hàm `return ket_qua`.",
                    "Phần tử là chuỗi: `ket_qua.append(\"  \" * level + item)`.",
                    "Phần tử là list: lời gọi đệ quy trả về một list các dòng; nối vào bằng `ket_qua.extend(...)` (dùng `append` sẽ tạo list lồng nhau)."],
             tests=[dict(call="dong_muc_luc(['A', ['B', ['C'], 'D'], 'E'], 0)",
                         expect="['A', '  B', '    C', '  D', 'E']"),
                    dict(call="dong_muc_luc([], 0)", expect="[]"),
                    dict(call="dong_muc_luc(['Mở đầu', 'Kết'], 0)", expect="['Mở đầu', 'Kết']"),
                    dict(call="dong_muc_luc(['X', ['Y']], 1)", expect="['  X', '    Y']"),
                    dict(call="dong_muc_luc([[['sâu']]], 0)", expect="['    sâu']"),
                    dict(call="dong_muc_luc(['1', ['1.1', '1.2', ['a', 'b'], '1.3'], '2', ['2.1']], 0)",
                         expect="['1', '  1.1', '  1.2', '    a', '    b', '  1.3', '2', '  2.1']"),
                    dict(call="dong_muc_luc(['A', ['B']], 0)", stdout="",
                         label="dong_muc_luc(['A', ['B']], 0) không được in gì ra màn hình")]),
    ],
)
