from genlib import run, options

BANK = dict(
    topic="rec",
    recap=r'''
**Đệ quy** (recursion): hàm gọi lại chính nó. Hàm có ít nhất một lời gọi đệ quy là **hàm đệ quy**.
Đệ quy và vòng lặp đều là mẫu lập trình cho sự **lặp lại**.

| Thành phần | Ý nghĩa | Ví dụ với `n!` |
|---|---|---|
| **Base case** | Không gọi đệ quy, trả lời ngay | `n == 0` → `1` |
| **Recursive case** | Có ít nhất một lời gọi đệ quy cho bài **nhỏ hơn**, rồi kết hợp | `n * factorial(n - 1)` |

```python
def factorial_rec(n):
    if n == 0:                         # base case
        return 1
    return n * factorial_rec(n - 1)    # recursive case
```

**Call stack.** Mỗi lần gọi hàm (kể cả gọi chính nó) tạo một **khung** (frame) mới với biến cục bộ
riêng. `factorial_rec(4)` tạo các khung `n = 4, 3, 2, 1, 0`; khung `n = 0` trả `1`, rồi kết quả được
trả ngược lên từng khung phía trên.

**Đệ quy vô hạn.** Thiếu base case, hoặc mỗi bước **không tiến về** base case (quên giảm `n`, gọi
`n + 1`…) → Python dừng với `RecursionError: maximum recursion depth exceeded` (mặc định khoảng
1000 khung). Luôn kiểm tra: *có base case không?* và *mỗi bước có tiến tới base case không?*

**Fibonacci** có hai base case: `F(0) = 0`, `F(1) = 1`, `F(n) = F(n-1) + F(n-2)`. Bản đệ quy giống
hệt định nghĩa nhưng **tính lại** cùng một giá trị rất nhiều lần: số khung tăng gần như cấp số nhân.
Bản lặp `fibo_iter` khó viết hơn (phải nghĩ giới hạn vòng lặp và ý nghĩa của `a`, `b`) nhưng không
lặp lại tính toán.

**Dữ liệu lồng nhau.** Mục lục là list lồng list, độ sâu bất kỳ: với độ sâu N phải viết N vòng `for`
lồng nhau. `print_outline_rec(outline, level)`: phần tử là chuỗi → in với thụt lề (base case);
phần tử là list → gọi lại chính nó với `level + 1` (recursive case). Ở đây đệ quy là **cần thiết**.

**Mẫu lập trình đệ quy** ("chia để trị"): (1) phân rã dữ liệu thành phần nhỏ hơn, (2) base case:
phần đủ nhỏ thì trả lời trực tiếp, (3) recursive case: gọi đệ quy trên phần nhỏ hơn rồi **kết hợp**
kết quả.
''',
    examples=[
        dict(title="Vẽ các khung gọi hàm", md=r'''
**Đề:** `print(tong(4))` in ra gì?

```python
def tong(n):
    if n == 1:
        return 1
    return n + tong(n - 1)
```

**Cách làm:** đi **xuống** để mở các khung cho tới base case, rồi đi **lên** để tính kết quả.

| Khung | Đang chờ | Trả về |
|---|---|---|
| `tong(4)` | `4 + tong(3)` | `4 + 6 = 10` |
| `tong(3)` | `3 + tong(2)` | `3 + 3 = 6` |
| `tong(2)` | `2 + tong(1)` | `2 + 1 = 3` |
| `tong(1)` | base case | `1` |

Đọc cột "Trả về" từ dưới lên: 1 → 3 → 6 → 10.

**Đáp án:** `10`.
'''),
        dict(title="Lệnh in trước và sau lời gọi đệ quy", md=r'''
**Đề:** `dem(3)` in ra gì?

```python
def dem(n):
    if n == 0:
        print("*", end=" ")
        return
    print(n, end=" ")
    dem(n - 1)
    print(n, end=" ")
```

**Cách làm:** lệnh **trước** lời gọi chạy khi đi xuống; lệnh **sau** lời gọi phải chờ lời gọi con
trả về, nên chạy khi đi lên, theo thứ tự ngược lại.

1. Đi xuống: in `3`, `2`, `1`.
2. Chạm base case `n == 0`: in `*`.
3. Đi lên: khung `n = 1` in `1`, rồi khung `2` in `2`, khung `3` in `3`.

**Đáp án:** `3 2 1 * 1 2 3`.
'''),
        dict(title="Đếm số lời gọi khi có hai nhánh đệ quy", md=r'''
**Đề:** gọi `f(4)` thì hàm `f` được gọi tổng cộng bao nhiêu lần (kể cả lần đầu)?

```python
def f(n):
    if n <= 1:
        return n
    return f(n - 1) + f(n - 2)
```

**Cách làm:** gọi `C(n)` là số lời gọi khi bắt đầu từ `f(n)`. Base case chỉ có một lời gọi:
`C(0) = C(1) = 1`. Còn lại: `C(n) = 1 + C(n-1) + C(n-2)` (chính nó cộng hai nhánh con).

| n | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| C(n) | 1 | 1 | 3 | 5 | 9 |

**Đáp án:** `9` lời gọi, trong đó `f(2)` bị tính 2 lần, `f(1)` 3 lần. Đây chính là lý do Fibonacci
đệ quy chạy chậm khi `n` lớn.
'''),
    ],
    questions=[
        dict(id="bk-rec-001", topic="rec", type="concept", level=1,
             q="Theo slide, **hàm đệ quy** là gì?",
             options=["Hàm có ít nhất một lời gọi tới chính nó trong thân hàm",
                      "Hàm được gọi nhiều lần ở nhiều nơi trong chương trình",
                      "Hàm có chứa vòng lặp `for` hoặc `while`",
                      "Hàm gọi tới một hàm trợ giúp khác"], answer=0,
             explain=r'''Gọi hàm trợ giúp khác là chuyện bình thường; khi hàm gọi chính nó thì đó là lời gọi đệ quy, và hàm chứa ít nhất một lời gọi như vậy là hàm đệ quy.'''),
        dict(id="bk-rec-002", topic="rec", type="concept", level=1,
             q="Trong một hàm đệ quy, **recursive case** là gì?",
             options=["Trường hợp có ít nhất một lời gọi đệ quy để giải bài nhỏ hơn rồi kết hợp kết quả",
                      "Trường hợp trả lời ngay mà không gọi đệ quy",
                      "Trường hợp hàm bị lỗi `RecursionError`",
                      "Lần gọi đầu tiên của hàm từ chương trình chính"], answer=0,
             explain=r'''Recursive case "nhờ chính mình" giải bài toán nhỏ hơn. Trường hợp trả lời ngay là base case.'''),
        dict(id="bk-rec-003", topic="rec", type="concept", level=1,
             q="Theo slide, đệ quy và vòng lặp có điểm chung gì?",
             options=["Đều là mẫu lập trình dùng để lặp lại một công việc",
                      "Đều bắt buộc phải có biến đếm",
                      "Đều luôn chạy với tốc độ như nhau",
                      "Đều không thể chạy vô hạn"], answer=0,
             explain=r'''Slide: "Đệ quy: dùng hàm đệ quy để lặp lại công việc. Lặp: dùng vòng lặp for hoặc while. Cả hai đều là mẫu lập trình cho sự lặp lại." Cả hai đều có thể chạy vô hạn nếu thiết kế sai.'''),
        dict(id="bk-rec-004", topic="rec", type="concept", level=1,
             q="Mỗi lần một hàm được gọi (kể cả khi nó gọi chính nó), Python làm gì trên **call stack**?",
             options=["Tạo một khung (frame) mới chứa các biến cục bộ của lần gọi đó",
                      "Dùng lại khung của lần gọi trước và ghi đè biến cục bộ",
                      "Xoá toàn bộ call stack rồi bắt đầu lại",
                      "Không làm gì, chỉ nhảy về đầu hàm như một vòng lặp"], answer=0,
             explain=r'''Mỗi lời gọi có khung riêng, nên `n` trong khung `n = 4` và `n` trong khung `n = 3` là hai biến khác nhau. Khi hàm `return`, khung của nó bị xoá khỏi stack.'''),
        dict(id="bk-rec-005", topic="rec", type="concept", level=1,
             q="Định nghĩa đệ quy nào của giai thừa là đúng (như trong slide)?",
             options=["`n! = n × (n − 1)!` và `0! = 1`",
                      "`n! = n × (n + 1)!` và `0! = 1`",
                      "`n! = (n − 1)! + (n − 2)!` và `0! = 0`",
                      "`n! = n × (n − 1)!`, không cần trường hợp cơ sở"], answer=0,
             explain=r'''`n × (n−1)!` thu nhỏ bài toán về `n − 1`, và `0! = 1` là base case để dừng. Thiếu base case thì định nghĩa vòng tròn mãi.'''),
        dict(id="bk-rec-006", topic="rec", type="concept", level=1,
             q="Chương trình dừng với thông báo `maximum recursion depth exceeded`. Đó là ngoại lệ nào?",
             options=["`RecursionError`", "`OverflowError`", "`MemoryError`", "`IndexError`"], answer=0,
             check=r'''
def f():
    f()
try:
    f()
except RecursionError as e:
    if "maximum recursion depth exceeded" in str(e):
        print("`RecursionError`")
''',
             explain=r'''Python giới hạn số khung trên call stack; vượt quá thì ném `RecursionError` kèm thông báo này, thay vì để chương trình chạy mãi.'''),
        dict(id="bk-rec-007", topic="rec", type="concept", level=1,
             q="Định nghĩa đệ quy của dãy Fibonacci trong slide là gì?",
             options=["`F(0) = 0`, `F(1) = 1`, `F(n) = F(n − 1) + F(n − 2)`",
                      "`F(0) = 1`, `F(n) = n × F(n − 1)`",
                      "`F(1) = 1`, `F(n) = F(n − 1) + 1`",
                      "`F(0) = 0`, `F(n) = F(n − 1) + F(n − 2)`, chỉ cần một base case"], answer=0,
             explain=r'''Vì `F(n)` dựa vào **hai** giá trị trước nên cần **hai** base case. Chỉ có `F(0)` thì `F(1)` sẽ gọi `F(−1)` và đệ quy mãi.'''),
        dict(id="bk-rec-008", topic="rec", type="concept", level=1,
             q="Trong hàm `blast_off_no_loop(n)` của slide (in đếm ngược rồi in `BLAST OFF!`), đâu là base case?",
             options=["`n == 0`: in `BLAST OFF!` và không gọi đệ quy",
                      "`n > 0`: in `n` rồi gọi `blast_off_no_loop(n - 1)`",
                      "Lần gọi đầu tiên với giá trị `n` lớn nhất",
                      "Hàm không có base case vì không có lệnh `return`"], answer=0,
             explain=r'''Base case không nhất thiết phải có `return` giá trị: ở đây nó chỉ in `BLAST OFF!` rồi kết thúc mà không gọi đệ quy nữa.'''),
        dict(id="bk-rec-009", topic="rec", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def nhan(a, b):
    if b == 0:
        return 0
    return a + nhan(a, b - 1)

print(nhan(4, 3))
''',
             options=["12", "7", "16", "0"], answer=0, verify="stdout",
             explain=r'''`nhan(4, 3) = 4 + nhan(4, 2) = 4 + 4 + nhan(4, 1) = 4 + 4 + 4 + nhan(4, 0) = 12`: cộng `a` đúng `b` lần.'''),
        dict(id="bk-rec-010", topic="rec", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def f(n):
    if n == 1:
        return 1
    return 2 * f(n - 1)

print(f(5))
''',
             options=["16", "32", "10", "8"], answer=0, verify="stdout",
             explain=r'''`f(1) = 1`, mỗi bước nhân đôi: 1, 2, 4, 8, 16. Có 4 lần nhân 2 (từ `n = 5` xuống `n = 2`), nên là `2⁴ = 16`, không phải `2⁵`.'''),
        dict(id="bk-rec-011", topic="rec", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def tong(ds):
    if ds == []:
        return 0
    return ds[0] + tong(ds[1:])

print(tong([3, 1, 4, 1, 5]))
''',
             options=["14", "3", "13", "5"], answer=0, verify="stdout",
             explain=r'''Mỗi lần lấy phần tử đầu `ds[0]` cộng với tổng phần còn lại `ds[1:]`; list rỗng có tổng `0`. `3 + 1 + 4 + 1 + 5 = 14`.'''),
        dict(id="bk-rec-012", topic="rec", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def dem_xuoi(n):
    if n == 0:
        return ""
    return dem_xuoi(n - 1) + str(n)

print(dem_xuoi(4))
''',
             options=["1234", "4321", "01234", "123"], answer=0, verify="stdout",
             explain=r'''Chuỗi của bài nhỏ hơn (`dem_xuoi(n - 1)`) đứng **trước**, rồi mới nối `str(n)`. Nên `"" + "1" + "2" + "3" + "4"`. Nếu viết `str(n) + dem_xuoi(n - 1)` mới ra `4321`.'''),
        dict(id="bk-rec-013", topic="rec", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def lap(s, n):
    if n == 0:
        return ""
    return s + lap(s, n - 1)

print(lap("ab", 3))
''',
             options=["ababab", "ab", "aaabbb", "abab"], answer=0, verify="stdout",
             explain=r'''Mỗi lần gọi nối thêm một `"ab"` và giảm `n`; khi `n == 0` trả chuỗi rỗng. Ba lần nối được `"ababab"`, giống `"ab" * 3`.'''),
        dict(id="bk-rec-014", topic="rec", type="concept", level=2,
             q="\"Định nghĩa một thứ bằng chính nó\" (như `n! = n × (n−1)!`) có phải là vòng tròn vô lý không? Theo slide, vì sao không?",
             options=["Không vô lý, nếu có base case và mỗi bước đều tiến dần tới base case",
                      "Không vô lý, vì Python tự phát hiện và bỏ qua lời gọi lặp lại",
                      "Có vô lý, nên đệ quy chỉ dùng được với Fibonacci",
                      "Không vô lý, vì mỗi lời gọi dùng chung biến với lời gọi trước"], answer=0,
             explain=r'''Slide: nếu có base case và mỗi bước tiến tới đó thì định nghĩa hợp lệ; nếu không cẩn thận thì dẫn tới đệ quy vô hạn.'''),
        dict(id="bk-rec-015", topic="rec", type="concept", level=2,
             q="Khi các lời gọi đệ quy bắt đầu **quay lui** (return), kết quả được chuyển như thế nào?",
             options=["Khung dưới cùng (base case) trả kết quả lên khung đã gọi nó, lần lượt ngược lên tới lần gọi đầu tiên",
                      "Mọi khung trả kết quả cùng lúc về chương trình chính",
                      "Chỉ khung đầu tiên trả kết quả, các khung khác bị bỏ qua",
                      "Kết quả được lưu vào một biến toàn cục rồi các khung tự đọc lại"], answer=0,
             explain=r'''Mỗi khung đang dừng ở dòng có lời gọi đệ quy, chờ kết quả của khung con; nhận được rồi mới tính tiếp và trả lên khung phía trên.'''),
        dict(id="bk-rec-016", topic="rec", type="concept", level=2,
             q="Vì sao hàm `fibo_rec` của slide chạy rất chậm khi `n` lớn?",
             options=["Vì cùng một giá trị bị tính lại nhiều lần, ví dụ `fibo_rec(3)` được gọi ở nhiều nhánh khác nhau",
                      "Vì Python luôn chạy hàm đệ quy chậm hơn hàm thường",
                      "Vì hàm có hai base case nên phải kiểm tra hai lần",
                      "Vì mỗi lời gọi phải in kết quả ra màn hình"], answer=0,
             explain=r'''`fibo_rec(5)` gọi `fibo_rec(4)` và `fibo_rec(3)`, trong đó `fibo_rec(4)` lại gọi `fibo_rec(3)`… Nhiều tính toán bị lặp lại nên số khung tăng gần như cấp số nhân.'''),
        dict(id="bk-rec-017", topic="rec", type="concept", level=2,
             q="So với `fibo_rec`, bản lặp `fibo_iter` của slide có đặc điểm gì?",
             options=["Khó viết hơn (phải nghĩ giới hạn vòng lặp và ý nghĩa của `a`, `b`) nhưng không lặp lại tính toán",
                      "Dễ viết hơn và giống định nghĩa toán học hơn",
                      "Cho kết quả khác `fibo_rec` với `n` lớn",
                      "Cũng tính lại nhiều lần nhưng không bị `RecursionError`"], answer=0,
             explain=r'''Slide: Fibonacci dễ cài bằng đệ quy (giống định nghĩa), khó hơn một chút bằng vòng lặp nhưng chạy hiệu quả hơn, vì mỗi giá trị chỉ tính một lần.'''),
        dict(id="bk-rec-018", topic="rec", type="concept", level=2,
             q="Theo slide, nếu chỉ dùng vòng `for` để in một mục lục lồng nhau có độ sâu N thì gặp vấn đề gì?",
             options=["Cần N vòng `for` lồng nhau, nên không thể viết sẵn một chương trình cho độ sâu bất kỳ",
                      "Vòng `for` không lặp được qua list lồng nhau",
                      "Chỉ cần một vòng `for` nhưng phải chạy N lần",
                      "Vòng `for` in được nhưng không thụt lề được"], answer=0,
             explain=r'''`print_outline_v2` xử lý một mức, `v3` hai mức, mỗi mức thêm một vòng lặp, mã dài và khó bảo trì. Đệ quy giải quyết mọi độ sâu bằng cùng một đoạn mã.'''),
        dict(id="bk-rec-019", topic="rec", type="concept", level=2,
             q="Áp dụng mẫu lập trình đệ quy cho giai thừa: bước **phân rã dữ liệu** là gì?",
             options=["Biến bài toán với `n` thành bài toán với `n − 1`",
                      "Chia `n` thành hai nửa `n // 2`",
                      "Tách `n` thành từng chữ số",
                      "Tạo list `[1, 2, ..., n]` rồi duyệt"], answer=0,
             explain=r'''Slide: "Phân rã: biến dữ liệu `n` thành bài toán `n-1`. Base case: `n == 0` → 1. Recursive case: `n! = n * (n-1)!`. Kết hợp: nhân `n` với kết quả đệ quy."'''),
        dict(id="bk-rec-020", topic="rec", type="concept", level=2,
             q="Áp dụng mẫu lập trình đệ quy cho Fibonacci: bước **kết hợp** (recombine) là gì?",
             options=["Cộng hai kết quả con `F(n − 1)` và `F(n − 2)`",
                      "Nhân `n` với kết quả con",
                      "In từng kết quả con ra màn hình",
                      "Chọn kết quả con lớn hơn"], answer=0,
             explain=r'''Fibonacci phân rã thành hai bài nhỏ hơn (`n−1` và `n−2`), rồi kết hợp bằng phép cộng. Nhân với `n` là bước kết hợp của giai thừa.'''),
        dict(id="bk-rec-021", topic="rec", type="concept", level=2,
             q="Vì sao Python giới hạn số khung trên call stack (mặc định khoảng 1000)?",
             options=["Để chương trình bị kẹt trong đệ quy vô hạn dừng sớm bằng `RecursionError` thay vì chạy mãi",
                      "Để hàm đệ quy chạy nhanh hơn",
                      "Vì mỗi chương trình Python chỉ được gọi tối đa 1000 hàm",
                      "Để bắt buộc lập trình viên dùng vòng lặp thay cho đệ quy"], answer=0,
             explain=r'''Slide: "Nhờ đó ta không thực sự chạy mã vô hạn, chỉ gặp lỗi báo sớm." Giới hạn tính theo số khung **cùng lúc** trên stack, không phải tổng số lần gọi hàm.'''),
        dict(id="bk-rec-022", topic="rec", type="concept", level=2,
             q="Hàm `tong(ds)` tính tổng list bằng đệ quy với recursive case `ds[0] + tong(ds[1:])`. Base case nào giúp hàm chạy đúng **kể cả với list rỗng**?",
             options=["`if ds == []: return 0`", "`if len(ds) == 1: return ds[0]`",
                      "`if ds[0] == 0: return 0`", "`if ds == []: return ds[0]`"], answer=0,
             check=r'''
def thu(base):
    def tong(ds):
        if base == 1 and ds == []:
            return 0
        if base == 2 and len(ds) == 1:
            return ds[0]
        if base == 3 and ds[0] == 0:
            return 0
        if base == 4 and ds == []:
            return ds[0]
        return ds[0] + tong(ds[1:])
    try:
        return tong([]) == 0 and tong([2, 3]) == 5
    except (IndexError, RecursionError):
        return False
ten = {1: "`if ds == []: return 0`", 2: "`if len(ds) == 1: return ds[0]`",
       3: "`if ds[0] == 0: return 0`", 4: "`if ds == []: return ds[0]`"}
print(*[ten[k] for k in ten if thu(k)])
''',
             explain=r'''Mỗi lần gọi bỏ đi một phần tử nên cuối cùng luôn tới list rỗng, có tổng `0`. Base case `len(ds) == 1` chạy được với list có phần tử nhưng `tong([])` sẽ lỗi `IndexError` khi đọc `ds[0]`.'''),
        dict(id="bk-rec-023", topic="rec", type="concept", level=2,
             q="Trong `print_outline_rec(outline, level)` của slide, tham số `level` dùng để làm gì?",
             options=["Ghi nhớ độ sâu hiện tại để in thụt lề tương ứng; mỗi lần đi vào list con thì tăng 1",
                      "Đếm tổng số dòng đã in",
                      "Giới hạn số lần gọi đệ quy tối đa",
                      "Lưu chỉ số của phần tử đang xét trong list"], answer=0,
             explain=r'''Phần tử là chuỗi thì in `indent(level) + item`; phần tử là list thì gọi `print_outline_rec(item, level + 1)`, nên mục con được thụt sâu hơn một mức.'''),
        dict(id="bk-rec-024", topic="rec", type="concept", level=2,
             q="Khi `factorial_rec(4)` đang chạy, có khung `n = 4` và khung `n = 3` cùng nằm trên call stack. Hai biến `n` này liên quan thế nào?",
             options=["Là hai biến cục bộ riêng của hai khung; đổi biến này không ảnh hưởng biến kia",
                      "Là cùng một biến, giá trị bị ghi đè từ 4 thành 3",
                      "Là biến toàn cục dùng chung cho mọi lần gọi",
                      "Khung `n = 4` đã bị xoá khi khung `n = 3` được tạo"], answer=0,
             explain=r'''Mỗi lời gọi có khung riêng với biến cục bộ riêng. Khung `n = 4` vẫn còn, đang chờ kết quả của `factorial_rec(3)` để nhân với **chính `n` của nó** là 4.'''),
        dict(id="bk-rec-025", topic="rec", type="concept", level=2,
             q="Theo slide Bài 11a, vì sao đệ quy \"mạnh hơn\" vòng lặp `for`?",
             options=["Đệ quy biểu diễn được sự lặp lại không biết trước số lần, còn `for` thường dựa vào một dãy hữu hạn",
                      "Đệ quy luôn chạy nhanh hơn `for`",
                      "Đệ quy không bao giờ gây lỗi còn `for` thì có",
                      "Đệ quy dùng ít bộ nhớ hơn `for`"], answer=0,
             explain=r'''Slide: đệ quy mạnh hơn lặp với `for`, và **tương đương** về sức mạnh với `while`. Về tốc độ và bộ nhớ, đệ quy thường không hơn (mỗi lời gọi tốn một khung).'''),
        dict(id="bk-rec-026", topic="rec", type="concept", level=2,
             q="Cần viết hàm đệ quy `dem_chu_so(n)` đếm số chữ số của số nguyên `n >= 0`. Cách phân rã và base case nào hợp lý?",
             options=["Bỏ chữ số cuối: bài với `n` thành bài với `n // 10`; base case `n < 10` có 1 chữ số",
                      "Bài với `n` thành bài với `n - 1`; base case `n == 0` có 0 chữ số",
                      "Bài với `n` thành bài với `n % 10`; base case `n == 0`",
                      "Bài với `n` thành bài với `n * 10`; base case `n > 1000`"], answer=0,
             check=r'''
def dem_chu_so(n):
    if n < 10:
        return 1
    return 1 + dem_chu_so(n // 10)
if [dem_chu_so(x) for x in (0, 7, 10, 4072)] == [1, 1, 2, 4]:
    print("Bỏ chữ số cuối: bài với `n` thành bài với `n // 10`; base case `n < 10` có 1 chữ số")
''',
             explain=r'''`n // 10` bỏ đúng một chữ số nên mỗi bước giảm 1 chữ số và luôn tiến tới `n < 10`. Giảm `n - 1` thì vừa sai (đếm theo giá trị chứ không theo chữ số) vừa đệ quy quá sâu với số lớn.'''),
        dict(id="bk-rec-027", topic="rec", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def tong_cs(n):
    if n == 0:
        return 0
    return n % 10 + tong_cs(n // 10)

print(tong_cs(4072))
''',
             options=["13", "4", "2704", "11"], answer=0, verify="stdout",
             explain=r'''`n % 10` lấy chữ số cuối, `n // 10` bỏ chữ số đó: `2 + 7 + 0 + 4 + 0 = 13`. Đáp án `4` là số chữ số, không phải tổng.'''),
        dict(id="bk-rec-028", topic="rec", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def dao(s):
    if len(s) <= 1:
        return s
    return dao(s[1:]) + s[0]

print(dao("UET"))
''',
             options=["TEU", "UET", "ETU", "TUE"], answer=0, verify="stdout",
             explain=r'''`dao("UET") = dao("ET") + "U" = (dao("T") + "E") + "U" = "T" + "E" + "U"`. Ký tự đầu luôn bị đưa xuống cuối.'''),
        dict(id="bk-rec-029", topic="rec", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def lon_nhat(ds):
    if len(ds) == 1:
        return ds[0]
    m = lon_nhat(ds[1:])
    if ds[0] > m:
        return ds[0]
    return m

print(lon_nhat([4, 9, 2, 7]))
''',
             options=["9", "4", "7", "2"], answer=0, verify="stdout",
             explain=r'''Phần còn lại `[9, 2, 7]` có lớn nhất là 9 (tính bằng đệ quy), rồi so với phần tử đầu `4`: 4 không lớn hơn 9 nên trả về 9.'''),
        dict(id="bk-rec-030", topic="rec", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def dem(n):
    if n < 2:
        return 0
    return 1 + dem(n // 2)

print(dem(40))
''',
             options=["5", "6", "4", "20"], answer=0, verify="stdout",
             explain=r'''40 → 20 → 10 → 5 → 2 → 1: có 5 lần chia đôi trước khi `n < 2`. Mỗi lần chia cộng thêm 1, base case cộng 0.'''),
        dict(id="bk-rec-031", topic="rec", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
def dem_ky_tu(s):
    if s == "":
        return 0
    return 1 + dem_ky_tu(s[0:])

print(dem_ky_tu("abc"))
''',
             options=["Lỗi RecursionError", "In ra: 3", "In ra: 1", "In ra: 0"], answer=0,
             verify="error:RecursionError",
             explain=r'''`s[0:]` là **cả chuỗi** `s`, nên lời gọi đệ quy nhận đúng dữ liệu cũ, không tiến tới base case `s == ""`. Phải viết `s[1:]` để bỏ ký tự đầu.'''),
        dict(id="bk-rec-032", topic="rec", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def chan(ds):
    if ds == []:
        return []
    if ds[0] % 2 == 0:
        return [ds[0]] + chan(ds[1:])
    return chan(ds[1:])

print(chan([5, 2, 8, 3, 6]))
''',
             options=["[2, 8, 6]", "[5, 3]", "[2, 8]", "[6, 8, 2]"], answer=0, verify="stdout",
             explain=r'''Phần tử chẵn được giữ lại và đặt **trước** kết quả của phần còn lại, nên thứ tự ban đầu được giữ nguyên: 2, 8, 6.'''),
        dict(id="bk-rec-033", topic="rec", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def boc(s, n):
    if n == 0:
        return s
    return "(" + boc(s, n - 1) + ")"

print(boc("x", 3))
''',
             options=["(((x)))", "((x))", "(x)", "()()()x"], answer=0, verify="stdout",
             explain=r'''Mỗi mức đệ quy bọc thêm một cặp ngoặc quanh kết quả của mức trong: `x` → `(x)` → `((x))` → `(((x)))`.'''),
        dict(id="bk-rec-034", topic="rec", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def dem(ds, x):
    if ds == []:
        return 0
    return (ds[0] == x) + dem(ds[1:], x)

print(dem([1, 2, 1, 1, 3], 1))
''',
             options=["3", "1", "5", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''`ds[0] == x` là `True` hoặc `False`; khi cộng với số, `True` được tính là 1 và `False` là 0. Ba phần tử bằng 1 nên kết quả là 3.'''),
        dict(id="bk-rec-035", topic="rec", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def ucln(a, b):
    if b == 0:
        return a
    return ucln(b, a % b)

print(ucln(48, 18))
''',
             options=["6", "18", "2", "144"], answer=0, verify="stdout",
             explain=r'''`ucln(48, 18)` → `ucln(18, 12)` → `ucln(12, 6)` → `ucln(6, 0)` → base case trả về 6. Đáp án `144` là bội chung nhỏ nhất, không phải ước chung lớn nhất.'''),
        dict(id="bk-rec-036", topic="rec", type="concept", level=3,
             q="Phát biểu nào **sai** khi so sánh đệ quy với vòng lặp?",
             options=["Đệ quy luôn chạy nhanh hơn vòng lặp vì mã ngắn hơn",
                      "Giai thừa viết được dễ dàng bằng cả đệ quy lẫn vòng lặp",
                      "Với dữ liệu lồng nhau có độ sâu bất kỳ, đệ quy là cách cần thiết",
                      "Theo slide, đệ quy tương đương về sức mạnh với vòng lặp `while`"], answer=0,
             explain=r'''Mã ngắn không có nghĩa là chạy nhanh: `fibo_rec` ngắn gọn nhưng chậm hơn hẳn `fibo_iter` vì tính lại nhiều lần, và mỗi lời gọi đệ quy còn tốn một khung trên stack.'''),
        dict(id="bk-rec-037", topic="rec", type="concept", level=3,
             q="Theo slide, muốn tính số Fibonacci thứ `n` lớn mà không bị tính lại nhiều lần thì nên làm gì?",
             options=["Viết lại bằng vòng lặp như `fibo_iter`, mỗi bước chỉ giữ hai giá trị liền trước",
                      "Thêm một base case thứ ba `n == 2`",
                      "Đổi thứ tự hai lời gọi thành `fibo_rec(n-2) + fibo_rec(n-1)`",
                      "Tăng giới hạn số khung của Python lên thật lớn"], answer=0,
             explain=r'''Thêm base case hay đổi thứ tự cộng không làm giảm số lần tính lại đáng kể; tăng giới hạn khung chỉ tránh `RecursionError` chứ không làm nhanh hơn. `fibo_iter` tính mỗi giá trị đúng một lần.'''),
        dict(id="bk-rec-038", topic="rec", type="concept", level=3,
             q="Hàm `f` có hai base case `n == 0` và `n == 1`, còn recursive case gọi `f(n - 2)`. Khi gọi `f(7)`, base case nào được chạm tới?",
             code=r'''
def f(n):
    if n == 0:
        return "A"
    if n == 1:
        return "B"
    return f(n - 2)
''',
             options=["`n == 1`, vì 7 → 5 → 3 → 1 đều là số lẻ",
                      "`n == 0`, vì mọi lời gọi cuối cùng đều giảm về 0",
                      "Cả hai base case, mỗi cái một lần",
                      "Không base case nào, hàm đệ quy vô hạn"], answer=0,
             check=r'''
def f(n):
    if n == 0:
        return "A"
    if n == 1:
        return "B"
    return f(n - 2)
if f(7) == "B" and f(6) == "A":
    print("`n == 1`, vì 7 → 5 → 3 → 1 đều là số lẻ")
''',
             explain=r'''Bước nhảy 2 giữ nguyên tính chẵn lẻ: số lẻ chỉ tới được `1`, số chẵn chỉ tới được `0`. Vì vậy hàm bước 2 cần đủ **cả hai** base case.'''),
        dict(id="bk-rec-039", topic="rec", type="concept", level=3,
             q="Tiền điều kiện là `n >= 0`. Đánh giá hàm sau theo hai câu hỏi kiểm tra của slide (có base case không? mỗi bước có tiến tới base case không?).",
             code=r'''
def f(n):
    if n == 10:
        return 0
    return 1 + f(n + 1)
''',
             options=["Có base case; với `n <= 10` thì tiến tới được, nhưng với `n > 10` thì không bao giờ tới nên gây `RecursionError`",
                      "Không có base case nên luôn gây `RecursionError`",
                      "Có base case và luôn tiến tới nó với mọi `n >= 0`",
                      "Có base case nhưng không bao giờ tiến tới nó, kể cả với `n = 3`"], answer=0,
             check=r'''
def f(n):
    if n == 10:
        return 0
    return 1 + f(n + 1)
try:
    f(12)
    xa = False
except RecursionError:
    xa = True
if f(3) == 7 and xa:
    print("Có base case; với `n <= 10` thì tiến tới được, nhưng với `n > 10` thì không bao giờ tới nên gây `RecursionError`")
''',
             explain=r'''`n` tăng dần nên chỉ "tiến tới" `10` khi xuất phát từ dưới 10. Với `n = 12` thì `n` cứ tăng mãi, bỏ qua base case. Base case dùng `==` rất dễ bị "nhảy qua"; `n >= 10` an toàn hơn.'''),
        dict(id="bk-rec-040", topic="rec", type="concept", level=3,
             q="Vì sao một hàm `print_outline_rec` duy nhất xử lý được mục lục lồng nhau ở **mọi** độ sâu?",
             options=["Vì gặp list con thì nó giao phần đó cho chính nó với `level + 1`, nên không cần biết trước có bao nhiêu mức",
                      "Vì Python tự làm phẳng list lồng nhau trước khi gọi hàm",
                      "Vì hàm dùng sẵn N vòng `for` lồng nhau cho mọi N",
                      "Vì `isinstance` tự duyệt hết các mức lồng bên trong"], answer=0,
             explain=r'''Slide: "Ý tưởng: để chính hàm xử lý phần sub-outline." Mỗi mức lồng thêm chỉ tạo thêm một lời gọi đệ quy, không cần sửa mã.'''),
        dict(id="bk-rec-041", topic="rec", type="concept", level=3,
             q="Hàm `ucln(a, b)` gọi `ucln(b, a % b)` và dừng khi `b == 0` (với `a, b` nguyên dương). Vì sao hàm chắc chắn tiến tới base case?",
             options=["Vì `a % b` luôn nhỏ hơn `b`, nên đối số thứ hai là số nguyên không âm giảm dần và cuối cùng bằng 0",
                      "Vì `a` giảm đi 1 sau mỗi lần gọi",
                      "Vì Python tự dừng sau khoảng 1000 lần gọi",
                      "Vì hai đối số được hoán đổi nên sau vài bước chúng bằng nhau"], answer=0,
             explain=r'''Số dư khi chia cho `b` luôn nằm trong khoảng `0` đến `b − 1`. Một số nguyên không âm cứ giảm mãi thì phải về `0`: đó chính là câu hỏi "mỗi bước có tiến tới base case không?".'''),
        dict(id="bk-rec-042", topic="rec", type="concept", level=3,
             q="Gọi `fibo_rec(5)` (base case `n <= 1`, gọi `fibo_rec(n-1) + fibo_rec(n-2)`). Tại một thời điểm, call stack chứa **tối đa** bao nhiêu khung `fibo_rec`?",
             options=["5", "15", "6", "8"], answer=0,
             check=r'''
sau = 0
toi_da = 0
def fibo_rec(n):
    global sau, toi_da
    sau += 1
    toi_da = max(toi_da, sau)
    kq = n if n <= 1 else fibo_rec(n - 1) + fibo_rec(n - 2)
    sau -= 1
    return kq
fibo_rec(5)
print(toi_da)
''',
             explain=r'''Tổng số lời gọi là 15, nhưng chúng không nằm trên stack cùng lúc: nhánh sâu nhất là 5 → 4 → 3 → 2 → 1, tức 5 khung. Khung nào trả về thì bị xoá trước khi nhánh khác được mở.'''),
        dict(id="bk-rec-043", topic="rec", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def f(n):
    if n <= 0:
        return
    print(n, end=" ")
    f(n - 1)
    f(n - 2)

f(3)
''',
             options=["3 2 1 1", "3 2 1", "3 2 1 0", "3 2 1 1 0"], answer=0, verify="stdout",
             explain=r'''`f(3)` in 3, gọi `f(2)` (in 2, gọi `f(1)` in 1; `f(0)` và `f(-1)` không in gì), rồi mới gọi `f(1)` của chính nó và in thêm một số 1. Base case `n <= 0` không in gì.'''),
        dict(id="bk-rec-044", topic="rec", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
dem = 0

def g(n):
    global dem
    dem += 1
    if n <= 1:
        return 1
    return g(n - 1) + g(n - 1)

print(g(4), dem)
''',
             options=["8 15", "8 4", "16 15", "8 8"], answer=0, verify="stdout",
             explain=r'''Mỗi mức gấp đôi số lời gọi: 1 + 2 + 4 + 8 = 15 lời gọi; giá trị `g(n) = 2 × g(n−1)` với `g(1) = 1` nên `g(4) = 8`. Các đối số của `print` được tính sau khi `g(4)` chạy xong, nên `dem` đã là 15.'''),
        dict(id="bk-rec-045", topic="rec", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def lon_nhat(ds):
    m = None
    for x in ds:
        if isinstance(x, list):
            x = lon_nhat(x)
        if m is None or x > m:
            m = x
    return m

print(lon_nhat([3, [7, [2, 9]], 5]))
''',
             options=["9", "7", "5", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''Gặp list con thì thay nó bằng số lớn nhất bên trong (tính bằng đệ quy): `[2, 9]` → 9, rồi `[7, 9]` → 9. So với 3 và 5, lớn nhất là 9.'''),
        dict(id="bk-rec-046", topic="rec", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def tong(ds, muc):
    t = 0
    for x in ds:
        if isinstance(x, list):
            t += tong(x, muc + 1)
        else:
            t += x * muc
    return t

print(tong([1, [2, [3]], 4], 1))
''',
             options=["18", "10", "14", "20"], answer=0, verify="stdout",
             explain=r'''Mỗi số được nhân với độ sâu của nó: `1×1 + 2×2 + 3×3 + 4×1 = 1 + 4 + 9 + 4 = 18`. Đáp án `10` là tổng thường, bỏ qua `muc`.'''),
        dict(id="bk-rec-047", topic="rec", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def ve(n):
    if n == 0:
        return
    ve(n - 1)
    print("*" * n)
    ve(n - 1)

ve(3)
''',
             options=["*\n**\n*\n***\n*\n**\n*", "*\n**\n***", "***\n**\n*", "*\n**\n*\n***"], answer=0, verify="stdout",
             explain=r'''`ve(n)` = in `ve(n−1)`, rồi dòng `n` sao, rồi lại `ve(n−1)`. `ve(1)` in `*`; `ve(2)` in `*`, `**`, `*`; `ve(3)` in khối của `ve(2)`, `***`, rồi khối của `ve(2)` lần nữa: 7 dòng.'''),
        dict(id="bk-rec-048", topic="rec", type="bug", level=3,
             q="Hàm sau định tính **tích** các phần tử của list. Đoạn code in ra gì?",
             code=r'''
def tich(ds):
    if ds == []:
        return 0
    return ds[0] * tich(ds[1:])

print(tich([2, 3, 4]))
''',
             options=["0", "24", "9", "Lỗi RecursionError"], answer=0, verify="stdout",
             explain=r'''Base case trả sai giá trị: tích của list rỗng phải là `1` (phần tử trung hoà của phép nhân). Trả `0` thì mọi kết quả nhân với 0 đều thành 0.'''),
        dict(id="bk-rec-049", topic="rec", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def t(n):
    if n <= 2:
        return 1
    return t(n - 1) + t(n - 3)

print(t(6))
''',
             options=["6", "8", "4", "13"], answer=0, verify="stdout",
             explain=r'''Tính từ dưới lên: `t(0) = t(1) = t(2) = 1`; `t(3) = t(2) + t(0) = 2`; `t(4) = t(3) + t(1) = 3`; `t(5) = t(4) + t(2) = 4`; `t(6) = t(5) + t(3) = 6`. Đáp án `8` là Fibonacci, do nhầm `n − 3` thành `n − 2`.'''),
        dict(id="bk-rec-050", topic="rec", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def mm(ds):
    if len(ds) == 1:
        return ds[0], ds[0]
    nho, lon = mm(ds[1:])
    return min(nho, ds[0]), max(lon, ds[0])

print(mm([5, 2, 9, 4]))
''',
             options=["(2, 9)", "(9, 2)", "[2, 9]", "(4, 9)"], answer=0, verify="stdout",
             explain=r'''Hàm trả về tuple `(nhỏ nhất, lớn nhất)`. Phần còn lại `[2, 9, 4]` cho `(2, 9)`; so với `5` vẫn giữ `(2, 9)`. `print` một tuple hiển thị dấu ngoặc tròn.'''),
        # --- hết danh sách câu hỏi ---
    ],
    exercises=[
        dict(id="bk-rec-e01", topic="rec", level=1, mode="function",
             title="Đếm ký tự bằng đệ quy",
             recap=r'''
Hàm đệ quy có hai phần:

- **Base case:** trường hợp đủ nhỏ để trả lời ngay, không gọi đệ quy. Với chuỗi, thường là chuỗi rỗng `""`.
- **Recursive case:** tách dữ liệu thành phần đầu `s[0]` và phần còn lại `s[1:]`, gọi đệ quy trên phần
  còn lại (nhỏ hơn), rồi **kết hợp** với phần đầu.

Mỗi lời gọi phải tiến gần về base case; `s[1:]` ngắn hơn `s` một ký tự nên chắc chắn về tới `""`.
''',
             example=r'''
Tính độ dài chuỗi mà không dùng `len`:

```python
def do_dai(s):
    if s == "":                 # base case: chuỗi rỗng dài 0
        return 0
    return 1 + do_dai(s[1:])    # 1 ký tự đầu + độ dài phần còn lại

print(do_dai("uet"))            # 3
```

Truy vết: `do_dai("uet") = 1 + do_dai("et") = 1 + 1 + do_dai("t") = 1 + 1 + 1 + do_dai("") = 3`.
''',
             statement=r'''
Viết hàm **đệ quy** `dem_ky_tu(s, ch)` trả về số lần ký tự `ch` xuất hiện trong chuỗi `s`. Không dùng
vòng lặp và không dùng `s.count`.

Ví dụ: `dem_ky_tu("banana", "a")` trả về `3`.
''',
             starter=r'''
def dem_ky_tu(s, ch):
    """Trả về số lần ký tự ch xuất hiện trong chuỗi s (cài đặt bằng đệ quy).

    Tham số:
        s (str): chuỗi cần đếm.
        ch (str): một ký tự.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def dem_ky_tu(s, ch):
    """Trả về số lần ký tự ch xuất hiện trong chuỗi s (cài đặt bằng đệ quy)."""
    if s == "":                              # base case
        return 0
    dau = 1 if s[0] == ch else 0             # ký tự đầu có phải ch không
    return dau + dem_ky_tu(s[1:], ch)        # cộng với kết quả của phần còn lại
''',
             hints=["Base case: chuỗi rỗng thì có 0 lần xuất hiện.",
                    "Xét riêng ký tự đầu `s[0]`: nó đóng góp 1 nếu bằng `ch`, ngược lại 0.",
                    "Trả về phần đóng góp đó cộng với `dem_ky_tu(s[1:], ch)`."],
             tests=[dict(call='dem_ky_tu("banana", "a")', expect="3"),
                    dict(call='dem_ky_tu("", "a")', expect="0"),
                    dict(call='dem_ky_tu("abc", "z")', expect="0"),
                    dict(call='dem_ky_tu("aaaa", "a")', expect="4"),
                    dict(call='dem_ky_tu("Hello", "l")', expect="2"),
                    dict(call="'dem_ky_tu' in dem_ky_tu.__code__.co_names", expect="True",
                         label="Hàm có gọi lại chính nó (bắt buộc dùng đệ quy)")]),
        dict(id="bk-rec-e02", topic="rec", level=2, mode="function",
             title="Phần tử lớn nhất bằng đệ quy",
             recap=r'''
Với list, cách phân rã quen thuộc là **phần tử đầu** `ds[0]` và **phần còn lại** `ds[1:]`.

Base case không nhất thiết là dữ liệu rỗng: nếu bài toán chỉ có nghĩa với list **không rỗng** (như tìm
lớn nhất), base case là list có **một** phần tử.

Bước kết hợp: lấy kết quả đệ quy của phần còn lại, so sánh hoặc cộng với phần tử đầu.
''',
             example=r'''
Tính tổng các phần tử của một list bằng đệ quy:

```python
def tong_ds(ds):
    if ds == []:                       # base case: list rỗng có tổng 0
        return 0
    return ds[0] + tong_ds(ds[1:])     # phần tử đầu + tổng phần còn lại

print(tong_ds([4, 1, 5]))              # 10
```

Bài dưới đây dùng cùng cách phân rã, chỉ khác ở bước kết hợp (so sánh thay vì cộng) và base case.
''',
             statement=r'''
Viết hàm **đệ quy** `lon_nhat(ds)` trả về phần tử lớn nhất của list số `ds` (không rỗng). Không dùng
vòng lặp, không dùng `max`, `sort` hay `sorted`.

Ví dụ: `lon_nhat([3, 9, 2])` trả về `9`.
''',
             starter=r'''
def lon_nhat(ds):
    """Trả về phần tử lớn nhất của ds (cài đặt bằng đệ quy).

    Tham số:
        ds (list): list các số, không rỗng.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def lon_nhat(ds):
    """Trả về phần tử lớn nhất của ds (cài đặt bằng đệ quy)."""
    if len(ds) == 1:                 # base case: chỉ còn một phần tử
        return ds[0]
    con_lai = lon_nhat(ds[1:])       # lớn nhất của phần còn lại
    if ds[0] > con_lai:
        return ds[0]
    return con_lai
''',
             hints=["Base case: list một phần tử thì phần tử đó là lớn nhất.",
                    "Gọi `lon_nhat(ds[1:])` để có phần tử lớn nhất của phần còn lại.",
                    "So sánh kết quả đó với `ds[0]` rồi trả về số lớn hơn."],
             tests=[dict(call="lon_nhat([3, 9, 2])", expect="9"),
                    dict(call="lon_nhat([5])", expect="5"),
                    dict(call="lon_nhat([-4, -2, -9])", expect="-2"),
                    dict(call="lon_nhat([7, 7, 1])", expect="7"),
                    dict(call="lon_nhat([1, 2, 3, 4, 5, 6])", expect="6"),
                    dict(call="'lon_nhat' in lon_nhat.__code__.co_names", expect="True",
                         label="Hàm có gọi lại chính nó (bắt buộc dùng đệ quy)"),
                    dict(call="'max' not in lon_nhat.__code__.co_names", expect="True",
                         label="Không dùng hàm max")]),
        dict(id="bk-rec-e03", topic="rec", level=3, mode="function",
             title="Làm phẳng list lồng nhau",
             recap=r'''
Dữ liệu lồng nhau **độ sâu bất kỳ** là trường hợp đệ quy **thật sự cần thiết**: không biết trước cần bao
nhiêu vòng `for` lồng nhau.

Mẫu xử lý: duyệt từng phần tử; nếu `isinstance(x, list)` thì gọi đệ quy trên `x` (recursive case),
ngược lại xử lý trực tiếp (base case). Hàm tự lo mọi mức lồng nhau bên trong.

`kq.extend(ds2)` nối **các phần tử** của `ds2` vào `kq`; `kq.append(ds2)` thì thêm nguyên `ds2` thành một phần tử.
''',
             example=r'''
Đếm số phần tử không phải list trong một list lồng nhau:

```python
def dem_la(ds):
    dem = 0
    for x in ds:
        if isinstance(x, list):
            dem += dem_la(x)       # list con: để chính hàm này đếm
        else:
            dem += 1               # phần tử thường: đếm 1
    return dem

print(dem_la([1, [2, [3, 4]], 5]))   # 5
```

Bài dưới đây đi theo đúng khung này, nhưng **gom** các phần tử vào một list mới thay vì đếm.
''',
             statement=r'''
Viết hàm `lam_phang(ds)` nhận một list có thể lồng nhau ở độ sâu bất kỳ và trả về một **list mới** chứa
mọi phần tử không phải list, theo đúng thứ tự xuất hiện. Không được làm thay đổi `ds`.

Ví dụ: `lam_phang([1, [2, 3], [4, [5, [6]]]])` trả về `[1, 2, 3, 4, 5, 6]`.
''',
             starter=r'''
def lam_phang(ds):
    """Trả về list mới gồm mọi phần tử không phải list trong ds, theo thứ tự.

    Tham số:
        ds (list): list có thể lồng nhau ở độ sâu bất kỳ.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def lam_phang(ds):
    """Trả về list mới gồm mọi phần tử không phải list trong ds, theo thứ tự."""
    kq = []
    for x in ds:
        if isinstance(x, list):
            kq.extend(lam_phang(x))    # nối các phần tử đã làm phẳng của list con
        else:
            kq.append(x)
    return kq
''',
             hints=["Tạo list kết quả rỗng rồi duyệt từng phần tử `x` của `ds`.",
                    "Nếu `x` là list thì gọi `lam_phang(x)` để làm phẳng nó trước.",
                    "Dùng `extend` để nối các phần tử của kết quả đệ quy, dùng `append` cho phần tử thường."],
             tests=[dict(call="lam_phang([1, [2, 3], [4, [5, [6]]]])", expect="[1, 2, 3, 4, 5, 6]"),
                    dict(call="lam_phang([])", expect="[]"),
                    dict(call="lam_phang([[[]]])", expect="[]"),
                    dict(call='lam_phang(["a", ["b"], "c"])', expect='["a", "b", "c"]'),
                    dict(call="lam_phang([1, 2, 3])", expect="[1, 2, 3]"),
                    dict(setup="a = [1, [2, [3]]]", call="lam_phang(a)", after="a", expect="[1, [2, [3]]]",
                         label="a = [1, [2, [3]]]; lam_phang(a)  → list a không bị thay đổi")]),
    ],
)


# ---- Hàm sinh câu hỏi số liệu ngẫu nhiên --------------------------------------

def gen_cong_don(rng):
    """Truy vết hàm đệ quy cộng hoặc nhân dồn."""
    n = rng.randint(3, 7)
    kieu = rng.choice(["tong", "tich", "cach2"])
    if kieu == "tong":
        body = "    if n == 0:\n        return 0\n    return n + f(n - 1)"
        trai = " + ".join(str(i) for i in range(n, 0, -1)) + " + 0"
    elif kieu == "tich":
        body = "    if n == 1:\n        return 1\n    return n * f(n - 1)"
        trai = " * ".join(str(i) for i in range(n, 0, -1))
    else:
        body = "    if n <= 1:\n        return n\n    return n + f(n - 2)"
        trai = " + ".join(str(i) for i in range(n, -1, -2) if i >= 0 and (i > 1 or i == n % 2))
    code = f"def f(n):\n{body}\n\nprint(f({n}))"
    dung = run(code)
    v = int(dung)
    giai_thua = 1
    for i in range(2, n + 1):
        giai_thua *= i
    sai = [v - n, v + n + 1, n, n * (n + 1) // 2, giai_thua, v + 1, v - 1, v * 2]
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=1,
                explain=f"Mở các lời gọi cho tới base case rồi kết hợp ngược lên: `f({n})` = {trai} = `{v}`.")


def gen_dem_loi_goi(rng):
    """Đếm số lời gọi bằng biến toàn cục: đệ quy một nhánh so với hai nhánh."""
    n = rng.randint(3, 7)
    hai_nhanh = rng.random() < 0.5
    if hai_nhanh:
        base, ret = "if n <= 1:\n        return n", "return f(n - 1) + f(n - 2)"
    else:
        base, ret = "if n == 0:\n        return 0", "return f(n - 1) + 1"
    code = f"dem = 0\n\ndef f(n):\n    global dem\n    dem += 1\n    {base}\n    {ret}\n\nf({n})\nprint(dem)"
    dung = run(code)
    v = int(dung)
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    sai = [n, n + 1, n - 1, 2 ** n, a, v - 1, v + 1, 2 * n]
    opts, ans = options(dung, sai)
    if hai_nhanh:
        explain = (f"Mỗi lời gọi với `n >= 2` sinh **hai** lời gọi con, nhiều giá trị bị tính lặp lại; "
                   f"tổng số lời gọi của `f({n})`, kể cả lần đầu, là `{v}`. Đây là lý do Fibonacci đệ quy chạy chậm khi `n` lớn.")
    else:
        explain = f"Mỗi lời gọi sinh đúng một lời gọi con: `f({n})`, `f({n - 1})`, ..., `f(0)`, tổng cộng `{n + 1}` lời gọi kể cả lần đầu."
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=3, explain=explain)


def gen_thu_tu_in(rng):
    """In trước hay sau lời gọi đệ quy quyết định thứ tự xuất hiện."""
    n = rng.randint(3, 5)
    kieu = rng.choice(["truoc", "sau", "ca_hai"])
    lenh = '    print(n, end=" ")\n'
    code = ("def f(n):\n    if n == 0:\n        return\n"
            + (lenh if kieu in ("truoc", "ca_hai") else "") + "    f(n - 1)\n"
            + (lenh if kieu in ("sau", "ca_hai") else "") + f"\nf({n})")
    dung = run(code)
    xuoi = " ".join(str(i) for i in range(1, n + 1))
    nguoc = " ".join(str(i) for i in range(n, 0, -1))
    sai = [nguoc, xuoi, nguoc + " " + xuoi, xuoi + " " + nguoc, nguoc + " 0", "0 " + xuoi, nguoc + " " + nguoc]
    opts, ans = options(dung, sai)
    giai = {"truoc": "Lệnh `print` chạy **trước** lời gọi đệ quy, nên số lớn được in trước khi đi xuống.",
            "sau": "Lệnh `print` chạy **sau** khi lời gọi đệ quy trả về, nên các số được in khi các khung lần lượt rời call stack: nhỏ trước, lớn sau.",
            "ca_hai": "Mỗi khung in một lần khi đi xuống và một lần khi quay lên, nên dãy đi xuống rồi đi lên."}[kieu]
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2,
                explain=giai + " `f(0)` là base case, chỉ `return` nên không in gì.")


def gen_long_nhau(rng):
    """Tổng hoặc số phần tử của list lồng nhau, xử lý bằng đệ quy."""
    def tao(sau):
        out = []
        for _ in range(rng.randint(2, 3)):
            if sau < 2 and rng.random() < 0.45:
                out.append(tao(sau + 1))
            else:
                out.append(rng.randint(1, 9))
        return out
    L = tao(0)
    if not any(isinstance(x, list) for x in L):
        L.append([rng.randint(1, 9), [rng.randint(1, 9)]])

    def phang(ds):
        kq = []
        for x in ds:
            kq.extend(phang(x) if isinstance(x, list) else [x])
        return kq
    tat_ca = phang(L)
    tang_dau = [x for x in L if not isinstance(x, list)]
    tang_hai = tang_dau + [y for x in L if isinstance(x, list) for y in x if not isinstance(y, list)]
    if rng.random() < 0.5:
        ten, cong = "tong", "x"
        sai = [sum(tang_dau), sum(tang_hai), len(tat_ca), len(L), sum(tat_ca) + 1, sum(tat_ca) - min(tat_ca)]
        y_nghia = f"tổng mọi số ở mọi mức lồng nhau, bằng `{sum(tat_ca)}`"
    else:
        ten, cong = "dem", "1"
        sai = [len(L), len(tang_dau), len(tang_hai), sum(tat_ca), len(tat_ca) + 1, len(tat_ca) - 1]
        y_nghia = f"số phần tử không phải list ở mọi mức lồng nhau, bằng `{len(tat_ca)}`"
    code = (f"def {ten}(ds):\n    s = 0\n    for x in ds:\n        if isinstance(x, list):\n"
            f"            s += {ten}(x)\n        else:\n            s += {cong}\n    return s\n\nprint({ten}({L}))")
    dung = run(code)
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=3,
                explain=f"Gặp list con thì hàm gọi lại chính nó, nên xử lý được mọi mức lồng nhau. Kết quả là {y_nghia}.")


def gen_chuoi(rng):
    """Đệ quy trên chuỗi: thứ tự ghép phần đầu và phần còn lại."""
    s = rng.choice(["python", "uet", "dequy", "abcd", "hanoi", "code", "while", "list"])
    kieu = rng.choice(["dao", "giu", "nhan_doi"])
    expr = {"dao": "f(s[1:]) + s[0]", "giu": "s[0] + f(s[1:])", "nhan_doi": "s[0] * 2 + f(s[1:])"}[kieu]
    code = f'def f(s):\n    if s == "":\n        return ""\n    return {expr}\n\nprint(f("{s}"))'
    dung = run(code)
    sai = [s, s[::-1], s[1:], s[::-1][1:], "".join(c * 2 for c in s), "".join(c * 2 for c in s[::-1]), s[0], s + s[0]]
    opts, ans = options(dung, sai)
    giai = {"dao": "Ký tự đầu được ghép vào **sau** kết quả của phần còn lại, nên chuỗi bị đảo ngược.",
            "giu": "Ký tự đầu được ghép vào **trước** kết quả của phần còn lại, nên chuỗi giữ nguyên thứ tự.",
            "nhan_doi": "Mỗi lời gọi ghép ký tự đầu (nhân đôi) vào trước kết quả của phần còn lại, nên mỗi ký tự lặp hai lần, thứ tự giữ nguyên."}[kieu]
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2,
                explain=giai + f" Kết quả: `{dung}`.")


GENERATORS = [gen_cong_don, gen_dem_loi_goi, gen_thu_tu_in, gen_long_nhau, gen_chuoi]
