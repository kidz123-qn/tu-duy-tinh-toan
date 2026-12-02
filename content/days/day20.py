DAY = dict(
    day=20,
    theory=[
        dict(h="Đệ quy: lặp lại mà không cần vòng lặp", md=r'''
Một hàm có thể gọi các hàm trợ giúp khác. Nó cũng có thể **gọi chính nó**: đó là *lời gọi đệ quy*.
Hàm chứa ít nhất một lời gọi đệ quy là **hàm đệ quy** (recursive function).

Vì sao lại cần? Vì nhiều bài toán chứa sẵn một bản nhỏ hơn của chính nó: "đếm ngược từ 3" chính là
"in 3, rồi đếm ngược từ 2". Hai hàm dưới đây làm cùng một việc theo hai cách:

```python
def blast_off_loop(n):
    """In đếm ngược bắt đầu từ n. n: số nguyên không âm"""
    for i in range(n, 0, -1):      # n, n-1, ..., 1
        print(i)
    print('BLAST OFF!')

def blast_off_no_loop(n):
    """In đếm ngược bắt đầu từ n. n: số nguyên không âm"""
    if n == 0:
        print('BLAST OFF!')
    else:
        print(n)
        blast_off_no_loop(n - 1)   # tự gọi lại với bài toán nhỏ hơn
```

Lời gọi `blast_off_no_loop(2)` diễn ra như sau:

1. `n` là 2, khác 0: in `2` rồi gọi `blast_off_no_loop(1)`.
2. Trong lời gọi mới, `n` là 1: in `1` rồi gọi `blast_off_no_loop(0)`.
3. Lần này `n` là 0: in `BLAST OFF!` và không gọi tiếp. Các lời gọi lần lượt kết thúc.

Mỗi lời gọi là một lần chạy riêng của hàm, có biến `n` **riêng** (khung gọi hàm riêng, như ở ngày
6), nên `n` của lời gọi này không lẫn với `n` của lời gọi khác.

Hai hàm in ra kết quả giống hệt nhau. Bản thứ nhất là cách **lặp** (iteration), bản thứ hai là
**đệ quy** (recursion); cả hai đều là mẫu lập trình cho sự lặp lại.

`range` nhận tham số thứ ba là bước nhảy (`step`), có thể âm để đếm lùi:

```python
list(range(10, 0, -1))    # [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]  (không gồm 0)
range(0, 10, 2).step      # 2
```
'''),
        dict(h="Base case và recursive case", md=r'''
Giai thừa của `n`, viết là `n!`, là tích các số từ 1 đến `n`: `4! = 4 * 3 * 2 * 1 = 24`. Để ý rằng
`4! = 4 * 3!`: trong bài toán có sẵn một bài toán nhỏ hơn cùng dạng. Đó là định nghĩa đệ quy
`n! = n * (n - 1)!`, với quy ước `0! = 1`.

```python
def factorial_iter(n):
    """Returns n!.  n: a non-negative integer"""
    product = 1
    for i in range(1, n + 1):
        product = product * i
    return product

def factorial_rec(n):
    """Returns n!.  n: a non-negative integer"""
    if n == 0:                                  # base case
        return 1
    else:                                       # recursive case
        n_minus_1_fact = factorial_rec(n - 1)
        return n * n_minus_1_fact
```

Mọi hàm đệ quy đều có hai loại nhánh:

- **Base case** (trường hợp cơ sở): **không** gọi đệ quy, tự tính được đáp án ngay lập tức.
- **Recursive case** (trường hợp đệ quy): có ít nhất một lời gọi đệ quy; hàm "nhờ chính mình" giải
  bài toán nhỏ hơn rồi kết hợp lại (ở đây là nhân với `n`).

Khi đọc nhánh đệ quy, cứ coi như `factorial_rec(n - 1)` đã trả về đúng `(n - 1)!`. Việc của nhánh
này chỉ còn là nhân thêm `n`.

"Định nghĩa một thứ bằng chính nó" không phải vòng luẩn quẩn, miễn là có base case và mỗi bước đều
tiến về phía base case. Muốn biết `3!` cần `2!`, muốn biết `2!` cần `1!`, muốn biết `1!` cần `0!`,
và `0!` thì biết ngay là 1. Mỗi bước `n` giảm đi 1 nên chắc chắn chạm tới 0.
'''),
        dict(h="Hình dung bằng call stack", md=r'''
Mỗi lần gọi hàm tạo một **khung gọi hàm** (call frame) mới trên call stack, chứa tham số và biến cục
bộ của riêng lần gọi đó. Với hàm đệ quy, cùng một hàm có nhiều khung cùng lúc, mỗi khung một giá
trị `n`. Khung nào gọi đệ quy thì **dừng lại chờ** ở đúng dòng đó cho tới khi lời gọi kia trả về.

`factorial_rec(4)` có 5 khung, ứng với `n = 4, 3, 2, 1, 0`, và diễn ra theo hai chặng:

```text
factorial_rec(4)
    cần factorial_rec(3)
        cần factorial_rec(2)
            cần factorial_rec(1)
                cần factorial_rec(0)    base case, trả về 1
            trả về 1 * 1 = 1
        trả về 2 * 1 = 2
    trả về 3 * 2 = 6
trả về 4 * 6 = 24
```

Chặng **đi xuống** chỉ xếp thêm khung, chưa phép nhân nào được thực hiện. Khung `n = 0` gặp base
case và trả về trước; từ đó kết quả được "trả ngược" lên các khung đang chờ:

| Khung | Đang chờ | Trả về |
|---|---|---|
| `n = 0` | (base case) | 1 |
| `n = 1` | `1 * factorial_rec(0)` | 1 |
| `n = 2` | `2 * factorial_rec(1)` | 2 |
| `n = 3` | `3 * factorial_rec(2)` | 6 |
| `n = 4` | `4 * factorial_rec(3)` | 24 |

Lệnh đứng **trước** lời gọi đệ quy chạy trên đường đi xuống; lệnh đứng **sau** lời gọi đệ quy chỉ
chạy khi các khung quay về, nên theo thứ tự ngược lại:

```python
def di(n):
    if n == 0:
        return
    print('xuống', n)
    di(n - 1)
    print('lên', n)

di(2)
```

```text
xuống 2
xuống 1
lên 1
lên 2
```

`di(2)` in `xuống 2` rồi dừng chờ `di(1)`. `di(1)` in `xuống 1`, gọi `di(0)` (trả về ngay), rồi in
`lên 1` và kết thúc. Lúc đó `di(2)` mới chạy tiếp dòng cuối của nó và in `lên 2`.
'''),
        dict(h="Đệ quy vô hạn và RecursionError", md=r'''
Hàm đệ quy không bao giờ chạm base case sẽ tự gọi mãi, giống vòng lặp không có điểm dừng:

```python
def infinite_recursion():
    infinite_recursion()          # không có base case

def bad_blast_off_v1(n):
    if n == 0:
        print('BLAST OFF!')
    else:
        print(n)
        bad_blast_off_v1(n)       # BUG: quên giảm n, phải là n - 1

def bad_blast_off_v2(n):
    print(n)                      # BUG: không có base case
    bad_blast_off_v2(n - 1)
```

- `bad_blast_off_v1(3)` có base case nhưng gọi lại với đúng `n = 3`: in 3, 3, 3... và không bao giờ
  tới 0.
- `bad_blast_off_v2(3)` có giảm `n` nhưng không có gì chặn lại: in 3, 2, 1, 0, -1, -2...

Cả ba đều tự gọi mãi mãi. Mỗi lời gọi chưa xong vẫn giữ một khung trên call stack, mà số khung là
hữu hạn (mặc định khoảng **1000**). Khi vượt quá, Python dừng chương trình với lỗi
`RecursionError: maximum recursion depth exceeded`.

Mỗi khi viết hàm đệ quy, hãy tự hỏi hai câu:

- Có **base case** hay không?
- Mỗi lời gọi đệ quy có **tiến tới base case** không? Tiến tới có thể là giảm dần về 0, cắt ngắn
  dần một chuỗi, hoặc tăng dần tới một ngưỡng.

> ⚠️ Vi phạm tiền điều kiện cũng gây đệ quy vô hạn: `factorial_rec(-1)` gọi tiếp với -2, -3, ...
> và không bao giờ gặp `n == 0`.
'''),
        dict(h="Ba bước viết một hàm đệ quy", md=r'''
1. **Phân rã dữ liệu**: bài toán lớn thành bài toán nhỏ hơn cùng dạng thế nào? (`n` thành `n - 1`,
   số thành số bỏ đi chữ số cuối, chuỗi `s` thành `s[1:]`...)
2. **Base case**: khi nào dữ liệu đủ nhỏ để trả lời trực tiếp? Viết nhánh này **đầu tiên**.
3. **Recursive case**: gọi lại hàm trên phần nhỏ hơn rồi **kết hợp** kết quả, và nhớ `return`.

Ví dụ tính tổng các chữ số của một số nguyên không âm:

```python
def tong_chu_so(n):
    """Trả về tổng các chữ số của n (n >= 0)."""
    if n < 10:                               # base case: chỉ còn một chữ số
        return n
    return n % 10 + tong_chu_so(n // 10)     # chữ số cuối + tổng các chữ số còn lại

print(tong_chu_so(2026))    # 6 + 2 + 0 + 2 = 10
```

Áp ba bước vào bài này:

1. Tách 2026 thành chữ số cuối 6 (`n % 10`) và phần còn lại 202 (`n // 10`). Tổng các chữ số của
   2026 bằng 6 cộng tổng các chữ số của 202, một bài toán cùng dạng nhưng nhỏ hơn.
2. Số chỉ có một chữ số (`n < 10`) thì tổng các chữ số là chính nó.
3. Kết hợp bằng phép cộng: `n % 10 + tong_chu_so(n // 10)`.

Lần theo các lời gọi:

```text
tong_chu_so(2026) = 6 + tong_chu_so(202)
                  = 6 + 2 + tong_chu_so(20)
                  = 6 + 2 + 0 + tong_chu_so(2)
                  = 6 + 2 + 0 + 2 = 10
```

> ⚠️ Quên `return` ở nhánh đệ quy thì hàm vẫn tính nhưng kết quả bị bỏ đi, và hàm trả về `None`.

Giá trị trả về ở base case phải hợp với phép kết hợp, vì nó có mặt trong mọi kết quả: bài toán
**tổng** thường trả về `0`, bài toán **tích** trả về `1` (trả về 0 thì nhân lên vẫn là 0), bài toán
ghép chuỗi trả về `""`.
'''),
    ],
    pitfalls=[
        r'''Thiếu base case: hàm gọi chính nó mãi cho đến khi Python ném `RecursionError: maximum recursion depth exceeded`.''',
        r'''Lời gọi đệ quy không tiến về base case: viết `f(n)` hoặc `f(n + 1)` thay cho `f(n - 1)` cũng gây đệ quy vô hạn.''',
        r'''Quên `return` ở nhánh đệ quy: viết `n * f(n - 1)` mà không `return` thì hàm trả về `None`, và tầng trên gặp `TypeError` khi nhân một số với `None`.''',
        r'''Base case trả về sai giá trị: giai thừa phải trả về `1` khi `n == 0`; trả về `0` thì mọi kết quả đều thành 0.''',
        r'''Gọi hàm với đối số vi phạm tiền điều kiện (ví dụ `n` âm khi base case là `n == 0`): không bao giờ chạm base case, kết quả vẫn là `RecursionError`.''',
        r'''`range(n, 0, -1)` dừng ở 1, không gồm 0. Muốn đếm ngược tới 0 phải viết `range(n, -1, -1)`.''',
        r'''Lệnh đặt **sau** lời gọi đệ quy chạy theo thứ tự ngược (khi các khung quay về): `f(n - 1)` rồi mới `print(n)` sẽ in tăng dần 1, 2, ..., n.''',
    ],
    quiz=[
        dict(id="d20-q01", topic="rec", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def mystery(n):
    if n == 0:
        return 0
    else:
        n_minus_1_result = mystery(n - 1)
        return n + n_minus_1_result

print(mystery(5))
''',
             options=["15", "10", "5", "120"], answer=0, verify="stdout",
             explain=r'''`mystery(n)` trả về `n + mystery(n - 1)` và `mystery(0)` là 0, nên đây là tổng `5 + 4 + 3 + 2 + 1 + 0 = 15`. Kết quả 120 là giai thừa (nhân thay vì cộng); 10 là `mystery(4)` như ví dụ trong slide.'''),
        dict(id="d20-q02", topic="rec", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def factorial_rec(n):
    if n == 0:
        return 1
    else:
        return n * factorial_rec(n - 1)

print(factorial_rec(0), factorial_rec(4))
''',
             options=["1 24", "0 24", "1 10", "0 0"], answer=0, verify="stdout",
             explain=r'''`factorial_rec(0)` gặp ngay base case và trả về 1 (quy ước `0! = 1`). `factorial_rec(4)` là `4 * 3 * 2 * 1 * 1 = 24`.'''),
        dict(id="d20-q03", topic="rec", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def blast_off(n):
    if n == 0:
        print("BLAST OFF!")
    else:
        print(n)
        blast_off(n - 1)

blast_off(3)
''',
             options=["3\n2\n1\nBLAST OFF!", "BLAST OFF!\n1\n2\n3", "3\n2\n1\n0\nBLAST OFF!", "3\n2\n1"],
             answer=0, verify="stdout",
             explain=r'''Mỗi khung in `n` **trước** khi gọi đệ quy với `n - 1`, nên in 3, 2, 1. Khi `n == 0`, base case in `BLAST OFF!` chứ không in số 0.'''),
        dict(id="d20-q04", topic="rec", type="output",
             q="Lệnh `print` nằm **sau** lời gọi đệ quy. Đoạn code sau in ra gì?",
             code=r'''
def dem(n):
    if n == 0:
        return
    dem(n - 1)
    print(n, end=" ")

dem(4)
''',
             options=["1 2 3 4", "4 3 2 1", "0 1 2 3 4", "4"], answer=0, verify="stdout",
             explain=r'''Khung `n = 4` phải chờ `dem(3)` xong mới in, `dem(3)` lại chờ `dem(2)`... Khung `n = 1` in đầu tiên, rồi các khung lần lượt quay về: 1 2 3 4. Base case `n == 0` chỉ `return`, không in gì.'''),
        dict(id="d20-q05", topic="rec", type="concept",
             q="Lời gọi `factorial_rec(4)` (hàm của slide, base case `n == 0`) tạo ra tổng cộng bao nhiêu khung gọi hàm `factorial_rec`?",
             options=["5", "4", "24", "3"], answer=0,
             check=r'''
dem = 0

def factorial_rec(n):
    global dem
    dem += 1
    if n == 0:
        return 1
    return n * factorial_rec(n - 1)

factorial_rec(4)
print(dem)
''',
             explain=r'''Có một khung cho mỗi giá trị `n = 4, 3, 2, 1, 0`, tổng cộng 5 khung. Khung `n = 0` (base case) cũng là một lời gọi hàm nên phải tính. 24 là giá trị trả về, không phải số khung.'''),
        dict(id="d20-q06", topic="rec", type="bug",
             q="Tiền điều kiện của cả hai hàm là `n >= 0`. Gọi mỗi hàm với `n = 3` thì hàm nào gây `RecursionError`?",
             code=r'''
def recurse_a(n):
    if n == 0:
        return
    recurse_a(n - 1)

def recurse_b(n):
    if n == 0:
        return
    recurse_b(n + 1)
''',
             options=["Chỉ recurse_b", "Chỉ recurse_a", "Cả hai hàm", "Không hàm nào"], answer=0,
             check=r'''
def recurse_a(n):
    if n == 0:
        return
    recurse_a(n - 1)

def recurse_b(n):
    if n == 0:
        return
    recurse_b(n + 1)

def bi_loi(f):
    try:
        f(3)
        return False
    except RecursionError:
        return True

a, b = bi_loi(recurse_a), bi_loi(recurse_b)
if b and not a:
    print("Chỉ recurse_b")
elif a and not b:
    print("Chỉ recurse_a")
elif a and b:
    print("Cả hai hàm")
else:
    print("Không hàm nào")
''',
             explain=r'''Cả hai đều có base case `n == 0`, nhưng chỉ `recurse_a` tiến về phía đó (3 → 2 → 1 → 0). `recurse_b` đi ngược chiều (3 → 4 → 5 → ...), không bao giờ chạm base case nên vượt giới hạn call stack.'''),
        dict(id="d20-q07", topic="rec", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
def bad_blast_off(n):
    if n == 0:
        print("BLAST OFF!")
    else:
        bad_blast_off(n)

bad_blast_off(3)
''',
             options=["Lỗi RecursionError", "In ra BLAST OFF!", "(không in gì)", "Lỗi NameError"], answer=0,
             verify="error:RecursionError",
             explain=r'''Có base case nhưng lời gọi đệ quy vẫn truyền `n` chứ không phải `n - 1`: mỗi khung mới giống hệt khung cũ, không bao giờ tới `n == 0`. Sau khoảng 1000 khung, Python ném `RecursionError`.'''),
        dict(id="d20-q08", topic="rec", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
def fact(n):
    if n == 0:
        return 1
    n * fact(n - 1)

print(fact(3))
''',
             options=["Lỗi TypeError", "In ra 6", "In ra None", "Lỗi RecursionError"], answer=0,
             verify="error:TypeError",
             explain=r'''Nhánh đệ quy thiếu `return`. `fact(1)` tính `1 * fact(0)` nhưng không trả kết quả, nên trả về `None`. Khung `fact(2)` tính `2 * None` và gặp `TypeError`. Lỗi xuất hiện trước khi kịp in ra `None`.'''),
        dict(id="d20-q09", topic="rec", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
print(list(range(10, 0, -3)), range(0, 10, 2).step)
''',
             options=["[10, 7, 4, 1] 2", "[10, 7, 4, 1, -2] 2", "[10, 7, 4] 2", "[10, 7, 4, 1] 5"],
             answer=0, verify="stdout",
             explain=r'''Với bước `-3`, `range(10, 0, -3)` sinh 10, 7, 4, 1 và dừng trước khi chạm hoặc vượt qua 0. Thuộc tính `step` là bước nhảy giữa hai giá trị liên tiếp, ở đây là 2 (không phải số phần tử).'''),
        dict(id="d20-q10", topic="rec", type="concept",
             q="Trong một hàm đệ quy, **base case** là gì?",
             options=["Trường hợp hàm tự trả lời được ngay, không cần gọi đệ quy",
                      "Trường hợp hàm gọi lại chính nó với dữ liệu nhỏ hơn",
                      "Lời gọi đầu tiên tới hàm đệ quy từ bên ngoài",
                      "Trường hợp gây ra RecursionError"], answer=0,
             explain=r'''Base case không gọi đệ quy và tính được đáp án ngay lập tức, ví dụ `n == 0` thì trả về `1`. "Gọi lại chính nó với dữ liệu nhỏ hơn" là recursive case.'''),
        dict(id="d20-q11", topic="rec", type="concept",
             q="Để tránh đệ quy vô hạn, slide yêu cầu luôn kiểm tra hai điều nào?",
             options=["Có base case, và mỗi bước đều tiến tới base case",
                      "Có vòng lặp for trong hàm, và có lệnh return",
                      "Hàm chỉ có một tham số, và tham số đó là số nguyên",
                      "Hàm được gọi dưới 1000 lần, và có lệnh print để theo dõi"], answer=0,
             explain=r'''Thiếu base case (`bad_blast_off_v2`) hoặc không tiến về base case (`bad_blast_off_v1` quên `n - 1`) đều dẫn tới `RecursionError`. Hàm đệ quy không cần vòng lặp và có thể có nhiều tham số.'''),
        dict(id="d20-q12", topic="rec", type="concept",
             q="Theo slide, số khung gọi hàm tối đa mà Python cho phép trên call stack (mặc định) là khoảng bao nhiêu?",
             options=["Khoảng 1000", "Khoảng 100", "Khoảng 1 triệu", "Không giới hạn"], answer=0,
             explain=r'''Giới hạn mặc định khoảng 1000 khung. Nhờ giới hạn này, một hàm đệ quy vô hạn không chạy mãi mà bị dừng sớm với `RecursionError: maximum recursion depth exceeded`.'''),
        dict(id="d20-q13", topic="rec", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def luy_thua(a, n):
    if n == 0:
        return 1
    return a * luy_thua(a, n - 1)

print(luy_thua(2, 5), luy_thua(7, 0))
''',
             options=["32 1", "10 0", "32 7", "64 1"], answer=0, verify="stdout",
             explain=r'''Mỗi tầng nhân thêm một lần `a`: `2 * 2 * 2 * 2 * 2 * 1 = 32`. Với `n = 0` gặp ngay base case và trả về 1 (không nhân lần nào). Base case của bài toán tích phải là 1.'''),
        dict(id="d20-q14", topic="rec", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def dem_a(s):
    if s == "":
        return 0
    if s[0] == "a":
        return 1 + dem_a(s[1:])
    return dem_a(s[1:])

print(dem_a("banana"))
''',
             options=["3", "6", "2", "1"], answer=0, verify="stdout",
             explain=r'''Mỗi lời gọi xét ký tự đầu rồi đệ quy trên phần còn lại `s[1:]`; chuỗi rỗng là base case trả về 0. Chuỗi `"banana"` có 3 ký tự `a` nên kết quả là 3. Số 6 là độ dài chuỗi (cộng 1 ở mọi ký tự).'''),
        dict(id="d20-q15", topic="rec", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def f(n):
    if n <= 1:
        return 1
    return n * f(n - 2)

print(f(6), f(5))
''',
             options=["48 15", "720 120", "48 30", "24 15"], answer=0, verify="stdout",
             explain=r'''Mỗi bước giảm 2 chứ không phải 1: `f(6) = 6 * 4 * 2 * f(0) = 48` và `f(5) = 5 * 3 * f(1) = 15`. Base case `n <= 1` bắt được cả 0 và 1. Kết quả `720 120` là giai thừa thông thường.'''),
        dict(id="d20-q16", topic="rec", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def f(n):
    if n == 0:
        print("x", end=" ")
        return
    print(n, end=" ")
    f(n - 1)
    print(n, end=" ")

f(2)
''',
             options=["2 1 x 1 2", "2 1 x 2 1", "2 1 x", "x 1 2 2 1"], answer=0, verify="stdout",
             explain=r'''Trên đường đi xuống, mỗi khung in `n` trước khi gọi đệ quy: `2 1`. Base case in `x`. Trên đường quay về, lệnh `print` sau lời gọi đệ quy chạy theo thứ tự ngược: khung `n = 1` in trước, rồi tới khung `n = 2`.'''),
    ],
    exercises=[
        dict(id="d20-e01", topic="rec", level=1, mode="function",
             title="Tổng bình phương bằng đệ quy",
             recap=r'''
Hàm **đệ quy** là hàm gọi chính nó. Nó luôn có hai phần:

- **Base case**: trường hợp nhỏ nhất, trả lời được ngay, không gọi đệ quy.
- **Recursive case**: gọi lại chính hàm với dữ liệu **nhỏ hơn** rồi kết hợp kết quả.

Mỗi lời gọi phải tiến gần tới base case, nếu không sẽ đệ quy vô hạn và gặp `RecursionError`.
''',
             example=r'''
Tổng `1 + 2 + ... + n` viết bằng đệ quy, không dùng vòng lặp:

```python
def tong(n):
    if n == 0:                  # base case: tổng của "không có số nào" là 0
        return 0
    return n + tong(n - 1)      # recursive case: n cộng với tổng của n - 1 số đầu

print(tong(4))                  # 10
```

Cách nghĩ: giả sử `tong(n - 1)` đã cho kết quả đúng, mình chỉ còn việc cộng thêm `n`.
''',
             statement=r'''
Viết hàm **đệ quy** `tong_binh_phuong(n)` trả về tổng `1² + 2² + ... + n²`, với `n` là số nguyên
không âm. Khi `n = 0`, tổng bằng `0`.

Ví dụ: `tong_binh_phuong(3)` trả về `14` vì `1 + 4 + 9 = 14`.

Không dùng vòng lặp `for`, `while` hay hàm `sum`. Hãy xác định:

- **Base case**: với `n` nào thì trả lời được ngay?
- **Recursive case**: `tong_binh_phuong(n)` liên hệ thế nào với `tong_binh_phuong(n - 1)`?
''',
             starter=r'''
def tong_binh_phuong(n):
    """Trả về 1² + 2² + ... + n² (bằng 0 khi n = 0).

    Tham số:
        n (int): số nguyên, n >= 0.
    """
    # Viết code của bạn ở đây (dùng đệ quy, không dùng vòng lặp)
    pass
''',
             solution=r'''
def tong_binh_phuong(n):
    """Trả về 1² + 2² + ... + n² (bằng 0 khi n = 0)."""
    if n == 0:                                  # base case
        return 0
    return n * n + tong_binh_phuong(n - 1)      # recursive case
''',
             hints=["Base case: `n == 0` thì tổng là `0`.",
                    "Tổng tới `n` bằng `n²` cộng với tổng tới `n - 1`.",
                    "Nhánh đệ quy: `return n * n + tong_binh_phuong(n - 1)`. Đừng quên `return`."],
             tests=[dict(call="tong_binh_phuong(3)", expect="14"),
                    dict(call="tong_binh_phuong(0)", expect="0"),
                    dict(call="tong_binh_phuong(1)", expect="1"),
                    dict(call="tong_binh_phuong(10)", expect="385"),
                    dict(call="tong_binh_phuong(100)", expect="338350"),
                    dict(call="'tong_binh_phuong' in tong_binh_phuong.__code__.co_names", expect="True",
                         label="Hàm phải gọi lại chính nó (đệ quy)")]),
        dict(id="d20-e02", topic="rec", level=2, mode="function",
             title="Chuỗi đối xứng",
             recap=r'''
Đệ quy trên **chuỗi**: làm bài toán nhỏ đi bằng cách bỏ bớt ký tự. `s[0]` là ký tự đầu, `s[-1]` là
ký tự cuối, `s[1:]` bỏ ký tự đầu, `s[1:-1]` bỏ cả đầu lẫn cuối.

Base case thường là chuỗi rất ngắn (rỗng hoặc một ký tự). Một hàm có thể có **nhiều** base case.
''',
             example=r'''
Đảo ngược một chuỗi bằng đệ quy:

```python
def dao(s):
    if len(s) <= 1:              # base case: chuỗi rỗng hoặc 1 ký tự thì đảo là chính nó
        return s
    return dao(s[1:]) + s[0]     # đảo phần còn lại, rồi đặt ký tự đầu xuống cuối

print(dao("abc"))                # cba
```

Mỗi lời gọi làm chuỗi ngắn đi một ký tự, nên chắc chắn tới được base case.
''',
             statement=r'''
Một chuỗi là **đối xứng** (palindrome) nếu đọc từ trái sang phải giống hệt đọc từ phải sang trái,
ví dụ `"radar"`, `"abba"`. Chuỗi rỗng và chuỗi một ký tự cũng là chuỗi đối xứng.

Viết hàm **đệ quy** `la_doi_xung(s)` trả về `True` nếu `s` đối xứng, ngược lại trả về `False`.
Phép so sánh có phân biệt hoa thường (`"Aa"` không đối xứng).

Ví dụ: `la_doi_xung("radar")` là `True`, `la_doi_xung("abca")` là `False`.

Không dùng vòng lặp, không dùng `s[::-1]` hay `reversed`. Ý tưởng: một chuỗi dài đối xứng khi ký
tự đầu bằng ký tự cuối **và** phần ở giữa cũng đối xứng. Bài này có hai kiểu base case.
''',
             starter=r'''
def la_doi_xung(s):
    """Trả về True nếu chuỗi s đối xứng, ngược lại False."""
    # Viết code của bạn ở đây (dùng đệ quy, không dùng vòng lặp)
    pass
''',
             solution=r'''
def la_doi_xung(s):
    """Trả về True nếu chuỗi s đối xứng, ngược lại False."""
    if len(s) <= 1:                 # base case 1: rỗng hoặc một ký tự
        return True
    if s[0] != s[-1]:               # base case 2: hai đầu khác nhau
        return False
    return la_doi_xung(s[1:-1])     # recursive case: xét phần ở giữa
''',
             hints=["Base case thứ nhất: `len(s) <= 1` thì trả về `True`.",
                    "Base case thứ hai: nếu `s[0] != s[-1]` thì trả về `False` ngay, không cần xét tiếp.",
                    "Recursive case: phần ở giữa là `s[1:-1]` (bỏ ký tự đầu và cuối); `return la_doi_xung(s[1:-1])`."],
             tests=[dict(call='la_doi_xung("radar")', expect="True"),
                    dict(call='la_doi_xung("abca")', expect="False"),
                    dict(call='la_doi_xung("")', expect="True"),
                    dict(call='la_doi_xung("a")', expect="True"),
                    dict(call='la_doi_xung("aa")', expect="True"),
                    dict(call='la_doi_xung("ab")', expect="False"),
                    dict(call='la_doi_xung("abba")', expect="True"),
                    dict(call='la_doi_xung("Aa")', expect="False"),
                    dict(call='la_doi_xung("abcdxba")', expect="False"),
                    dict(call="'la_doi_xung' in la_doi_xung.__code__.co_names", expect="True",
                         label="Hàm phải gọi lại chính nó (đệ quy)")]),
        dict(id="d20-e03", topic="rec", level=3, mode="function",
             title="Đổi sang nhị phân bằng đệ quy",
             recap=r'''
Đệ quy trên **số nguyên** thường tách số bằng `//` và `%`: `n % 10` là chữ số cuối, `n // 10` là
phần còn lại (nhỏ hơn `n`, nên tiến về base case).

Khi kết quả là **chuỗi**, hãy đổi từng mảnh bằng `str(...)` rồi nối; thứ tự nối quyết định mảnh
nào đứng trước.
''',
             example=r'''
Viết các chữ số của một số, cách nhau bằng dấu gạch:

```python
def tach(n):
    if n < 10:                               # base case: chỉ còn một chữ số
        return str(n)
    return tach(n // 10) + "-" + str(n % 10) # phần đầu trước, chữ số cuối sau

print(tach(472))                             # 4-7-2
```

Lời gọi đệ quy xử lý phần **đầu** của số, nên kết quả của nó phải đứng **trước** chữ số cuối.
''',
             statement=r'''
Viết hàm **đệ quy** `nhi_phan(n)` trả về **chuỗi** biểu diễn nhị phân của số nguyên không âm `n`.

Ví dụ: `nhi_phan(5)` trả về `"101"`, `nhi_phan(10)` trả về `"1010"`, `nhi_phan(0)` trả về `"0"`.

Nhắc lại cách đổi thủ công: chữ số nhị phân **cuối cùng** của `n` là `n % 2`; các chữ số đứng trước
nó chính là biểu diễn nhị phân của `n // 2`. Ví dụ với 5: `5 % 2 = 1`, và `5 // 2 = 2` có dạng nhị
phân là `"10"`, ghép lại thành `"101"`.

Không dùng `bin`, `format`, f-string với định dạng `b`, và không dùng vòng lặp.
''',
             starter=r'''
def nhi_phan(n):
    """Trả về chuỗi biểu diễn nhị phân của n.

    Tham số:
        n (int): số nguyên, n >= 0.
    """
    # Viết code của bạn ở đây (dùng đệ quy, không dùng vòng lặp)
    pass
''',
             solution=r'''
def nhi_phan(n):
    """Trả về chuỗi biểu diễn nhị phân của n."""
    if n < 2:                               # base case: 0 -> "0", 1 -> "1"
        return str(n)
    return nhi_phan(n // 2) + str(n % 2)    # các chữ số đầu + chữ số cuối
''',
             hints=["Base case: khi `n` là 0 hoặc 1 thì kết quả chính là `str(n)`.",
                    "Recursive case: chuỗi của `n // 2` là phần đứng **trước**, chữ số `n % 2` đứng **cuối**.",
                    "Nối chuỗi nên phải ép kiểu: `return nhi_phan(n // 2) + str(n % 2)`. Viết ngược thứ tự sẽ ra chuỗi bị đảo."],
             tests=[dict(call="nhi_phan(5)", expect="'101'"),
                    dict(call="nhi_phan(10)", expect="'1010'"),
                    dict(call="nhi_phan(0)", expect="'0'"),
                    dict(call="nhi_phan(1)", expect="'1'"),
                    dict(call="nhi_phan(2)", expect="'10'"),
                    dict(call="nhi_phan(255)", expect="'11111111'"),
                    dict(call="nhi_phan(1024)", expect="'10000000000'"),
                    dict(call="nhi_phan(2026)", expect="'11111101010'"),
                    dict(call="'nhi_phan' in nhi_phan.__code__.co_names", expect="True",
                         label="Hàm phải gọi lại chính nó (đệ quy)")]),
    ],
)
