# Bí kíp luyện rồng (codefun.vn), bài 1–45, chuyển sang Python.
# Định dạng: content/FORMAT.md, mục "Bí kíp luyện rồng".

PROBLEMS = []

PROBLEMS += [
    dict(id="lr-001", num=1, part="I", topic="expr", level=1, mode="stdin",
         title="Số gấp đôi",
         statement=r'''
Cho một số nguyên `A`. Hãy in ra số lớn gấp đôi `A`.

**Input:** một dòng chứa số nguyên `A` (-100 ≤ A ≤ 100).

**Output:** một số nguyên là giá trị `2 × A`.
''',
         samples=1,
         starter=r'''
# Đọc A (nhớ đổi chuỗi sang số nguyên)
# In ra A nhân 2
''',
         solution=r'''
a = int(input())
print(a * 2)
''',
         hints=["Thử với ví dụ: A = 23 thì số gấp đôi là 23 × 2 = 46.",
                "`input()` luôn trả về **chuỗi**, nên phải đổi sang số bằng `int(input())` rồi mới nhân.",
                'Nếu quên `int`, phép `"23" * 2` không báo lỗi mà cho ra chuỗi `"2323"` (lặp chuỗi hai lần).'],
         explain=r'''
Chương trình chỉ có ba việc: đọc, tính `a * 2`, in. Lỗi hay gặp nhất là quên đổi kiểu: trong Python,
chuỗi nhân với số nguyên là phép **lặp chuỗi**, nên `input() * 2` với input `23` in ra `2323` mà
không hề báo lỗi. Số âm và số 0 không cần xử lý riêng: -7 → -14, 0 → 0.
''',
         tests=[dict(stdin="23\n", stdout="46\n"),
                dict(stdin="0\n", stdout="0\n"),
                dict(stdin="-7\n", stdout="-14\n"),
                dict(stdin="100\n", stdout="200\n"),
                dict(stdin="1\n", stdout="2\n"),
                dict(stdin="-100\n", stdout="-200\n")]),
    dict(id="lr-002", num=2, part="I", topic="expr", level=1, mode="stdin",
         title="Phép tính #1",
         statement=r'''
Cho ba số nguyên `A`, `B`, `C`. Hãy tính giá trị biểu thức `(A - B) × C`.

**Input:** một dòng chứa ba số nguyên `A`, `B`, `C` cách nhau một dấu cách (|A|, |B|, |C| ≤ 100).

**Output:** một số nguyên là giá trị của `(A - B) × C`.
''',
         samples=1,
         starter=r'''
# Đọc ba số A, B, C trên cùng một dòng
# In ra (A - B) * C
''',
         solution=r'''
a, b, c = map(int, input().split())
print((a - b) * c)
''',
         hints=["Với `10 1 3`: (10 - 1) × 3 = 9 × 3 = 27.",
                "Ba số nằm trên **một dòng**, nên đọc cả dòng rồi tách: `a, b, c = map(int, input().split())`.",
                "Giữ nguyên dấu ngoặc khi viết biểu thức: `a - b * c` là phép tính khác, vì phép nhân được làm trước phép trừ."],
         explain=r'''
`input().split()` tách dòng theo dấu cách thành ba chuỗi, `map(int, ...)` đổi từng chuỗi thành số.
Biểu thức phải có ngoặc `(a - b) * c`; thiếu ngoặc thì Python (cũng như C) làm phép nhân trước, với
ví dụ sẽ ra 10 - 3 = 7 thay vì 27. Kết quả có thể âm khi A < B hoặc khi C âm.
''',
         tests=[dict(stdin="10 1 3\n", stdout="27\n"),
                dict(stdin="1 10 3\n", stdout="-27\n"),
                dict(stdin="5 5 100\n", stdout="0\n"),
                dict(stdin="-100 100 100\n", stdout="-20000\n"),
                dict(stdin="0 0 0\n", stdout="0\n"),
                dict(stdin="7 2 -4\n", stdout="-20\n")]),
    dict(id="lr-003", num=3, part="I", topic="io", level=1, mode="stdin",
         title="Ký tự mới",
         statement=r'''
Cho một chữ cái in hoa. Hãy in ra chữ cái in thường tương ứng.

**Input:** một dòng chứa đúng một chữ cái in hoa (từ `A` đến `Z`).

**Output:** chữ cái in thường tương ứng.
''',
         samples=1,
         starter=r'''
# Đọc ký tự
# Đổi sang chữ thường (dùng ord/chr hoặc phương thức của chuỗi) rồi in ra
''',
         solution=r'''
c = input().strip()
# Thứ tự của c trong bảng chữ cái hoa, cộng vào mã của chữ 'a'
print(chr(ord(c) - ord("A") + ord("a")))
''',
         hints=["`A` → `a`, `M` → `m`: chữ cái giữ nguyên vị trí trong bảng chữ cái, chỉ đổi từ hoa sang thường.",
                'Mỗi ký tự có một mã số: `ord("A")` là 65, `ord("a")` là 97. Chữ thường có mã lớn hơn chữ hoa tương ứng đúng 32.',
                "Tính mã mới rồi đổi ngược về ký tự bằng `chr(...)`. Cách ngắn hơn của Python: `c.lower()`."],
         explain=r'''
`ord(c) - ord("A")` là thứ tự của chữ cái (0 với A, 25 với Z); cộng thêm `ord("a")` được mã của chữ
thường cùng thứ tự, `chr` đổi mã thành ký tự. Trong C ký tự là số nên viết `c + 32` được ngay; trong
Python phải đi qua `ord`/`chr` vì không cộng chuỗi với số được. `.strip()` bỏ khoảng trắng thừa nếu
dòng input có dấu cách ở cuối. Cách gọn nhất là `print(c.lower())`.
''',
         tests=[dict(stdin="A\n", stdout="a\n"),
                dict(stdin="Z\n", stdout="z\n"),
                dict(stdin="M\n", stdout="m\n"),
                dict(stdin="B\n", stdout="b\n"),
                dict(stdin="Y\n", stdout="y\n")]),
    dict(id="lr-004", num=4, part="I", topic="expr", level=1, mode="stdin",
         title="Số số hạng",
         statement=r'''
Cho số nguyên dương `N`. Hãy đếm xem có bao nhiêu số nguyên dương **lớn hơn** `(N - 1) / 2`
và **không vượt quá** `N`.

**Input:** một dòng chứa số nguyên `N` (1 ≤ N ≤ 50).

**Output:** một số nguyên là số lượng đếm được.
''',
         samples=1,
         starter=r'''
# Đọc N, đếm các số nguyên x thỏa (N - 1) / 2 < x <= N rồi in ra
''',
         solution=r'''
n = int(input())
dem = 0
for x in range(1, n + 1):
    if x > (n - 1) / 2:
        dem += 1
print(dem)
''',
         hints=["Viết thử với N = 9: (9 - 1) / 2 = 4, các số thỏa là 5, 6, 7, 8, 9, nên đáp án là 5.",
                "Duyệt x từ 1 đến N, đếm những x lớn hơn `(N - 1) / 2` (mẫu đếm: khởi tạo 0 trước vòng lặp).",
                "Không cần vòng lặp cũng được: các số thỏa là từ `(N - 1) // 2 + 1` đến N, nên có `N - (N - 1) // 2` số."],
         explain=r'''
Điều kiện `x > (N - 1) / 2` dùng phép chia thực nên đúng cả khi N chẵn (N = 10 → 4.5 → các số 5..10).
Cách dùng công thức `N - (N - 1) // 2` nhanh hơn, nhưng cần chú ý: phép `//` của Python làm tròn
**xuống** (`-1 // 2 == -1`) còn phép chia số nguyên của C làm tròn **về 0**; ở đây N ≥ 1 nên hai cách
cho cùng kết quả.
''',
         tests=[dict(stdin="9\n", stdout="5\n"),
                dict(stdin="10\n", stdout="6\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="2\n"),
                dict(stdin="50\n", stdout="26\n")]),
    dict(id="lr-005", num=5, part="I", topic="expr", level=1, mode="stdin",
         title="Số số hạng #2",
         statement=r'''
Cho số nguyên dương `N`. Hãy đếm xem có bao nhiêu số nguyên `x` thỏa mãn `N + 1 ≤ x ≤ N²`.

**Input:** một dòng chứa số nguyên `N` (1 ≤ N ≤ 15).

**Output:** một số nguyên là số lượng đếm được (bằng 0 nếu không có số nào).
''',
         samples=1,
         starter=r'''
# Đọc N
# Đếm các số nguyên x từ N + 1 đến N * N rồi in ra
''',
         solution=r'''
n = int(input())
# Các số N + 1, N + 2, ..., N*N: có N*N - (N + 1) + 1 = N*N - N số
print(n * n - n)
''',
         hints=["Với N = 3: các số từ 4 đến 9 là 4, 5, 6, 7, 8, 9, tức có 6 số.",
                "Số các số nguyên từ `a` đến `b` (khi a ≤ b) là `b - a + 1`.",
                "Áp dụng với a = N + 1, b = N²: được `N*N - N`. Thử lại với N = 1: không có số nào (2 > 1) và công thức cho 0, vẫn đúng."],
         explain=r'''
Đoạn `[N + 1, N²]` có `N² - (N + 1) + 1 = N² - N` số nguyên. Khi N = 1 đoạn này rỗng và công thức cho 0,
nên không cần xét riêng. Cũng có thể đếm bằng vòng lặp `for x in range(n + 1, n * n + 1)`, nhưng công
thức ngắn hơn và tránh lỗi lệch một đơn vị (quên `+ 1` ở cuối `range`). Lưu ý `N²` trong Python viết là
`n * n` hoặc `n ** 2`, **không phải** `n ^ 2` (`^` là phép XOR bit).
''',
         tests=[dict(stdin="3\n", stdout="6\n"),
                dict(stdin="1\n", stdout="0\n"),
                dict(stdin="2\n", stdout="2\n"),
                dict(stdin="15\n", stdout="210\n"),
                dict(stdin="10\n", stdout="90\n"),
                dict(stdin="4\n", stdout="12\n")]),
    dict(id="lr-006", num=6, part="I", topic="io", level=1, mode="stdin",
         title="Chuỗi mở đầu ngày mới",
         statement=r'''
Cho một chuỗi `Z` gồm các chữ cái viết liền, không dấu. Hãy in chuỗi `Z` theo thứ tự ngược lại
(ký tự cuối in trước).

**Input:** một dòng chứa chuỗi `Z` (độ dài từ 1 đến 1000).

**Output:** chuỗi `Z` viết ngược.
''',
         samples=1,
         starter=r'''
# Đọc chuỗi Z
# In Z theo thứ tự ngược lại
''',
         solution=r'''
z = input().strip()
print(z[::-1])   # lát cắt với bước -1 đi từ cuối về đầu
''',
         hints=["`oahcnix` đọc ngược từ cuối lên đầu là `xinchao`.",
                "Lát cắt `z[::-1]` tạo chuỗi mới đi từ ký tự cuối về ký tự đầu.",
                "Nếu muốn tự làm bằng vòng lặp: duyệt từng ký tự `ch` của `z` và ghép nó **vào trước** kết quả: `kq = ch + kq`."],
         explain=r'''
`z[::-1]` là lát cắt với bước -1, cho chuỗi đảo ngược mà không cần vòng lặp. Cách dùng vòng lặp
`kq = ch + kq` cũng đúng; nếu viết nhầm `kq = kq + ch` thì chỉ chép lại chuỗi cũ. Chuỗi một ký tự hoặc
chuỗi đối xứng (như `level`) đảo xong vẫn như cũ. Trong C phải đảo bằng hai chỉ số chạy từ hai đầu
vào giữa; Python làm gọn trong một biểu thức.
''',
         tests=[dict(stdin="oahcnix\n", stdout="xinchao\n"),
                dict(stdin="a\n", stdout="a\n"),
                dict(stdin="abc\n", stdout="cba\n"),
                dict(stdin="level\n", stdout="level\n"),
                dict(stdin="codefun\n", stdout="nufedoc\n"),
                dict(stdin="ab\n", stdout="ba\n")]),
    dict(id="lr-007", num=7, part="I", topic="expr", level=1, mode="stdin",
         title="Phép tính phức tạp",
         statement=r'''
Cho hai số nguyên `A` và `B`. Hãy tính giá trị biểu thức `A + B + A × B`.

**Input:** một dòng chứa hai số nguyên `A`, `B` cách nhau một dấu cách (|A|, |B| ≤ 1000).

**Output:** một số nguyên là giá trị của biểu thức.
''',
         samples=1,
         starter=r'''
# Đọc A, B trên cùng một dòng
# In ra A + B + A * B
''',
         solution=r'''
a, b = map(int, input().split())
print(a + b + a * b)
''',
         hints=["Với `10 20`: 10 + 20 + 10 × 20 = 30 + 200 = 230.",
                "Phép nhân được ưu tiên trước phép cộng, nên viết thẳng `a + b + a * b` là đúng, không cần thêm ngoặc."],
         explain=r'''
Python tuân theo thứ tự ưu tiên của toán học: `a * b` được tính trước rồi mới cộng. Với số âm vẫn đúng,
ví dụ `-5 3` cho -5 + 3 - 15 = -17. Một nhận xét thú vị: `A + B + A×B = (A + 1)(B + 1) - 1`, có thể
dùng để tự kiểm tra kết quả.
''',
         tests=[dict(stdin="10 20\n", stdout="230\n"),
                dict(stdin="0 0\n", stdout="0\n"),
                dict(stdin="1000 1000\n", stdout="1002000\n"),
                dict(stdin="-5 3\n", stdout="-17\n"),
                dict(stdin="1 1\n", stdout="3\n"),
                dict(stdin="-1 -1\n", stdout="-1\n")]),
    dict(id="lr-008", num=8, part="I", topic="io", level=1, mode="stdin",
         title="Ký tự cũ",
         statement=r'''
Cho một chữ cái in thường. Hãy in ra chữ cái in hoa tương ứng.

**Input:** một dòng chứa đúng một chữ cái in thường (từ `a` đến `z`).

**Output:** chữ cái in hoa tương ứng.
''',
         samples=1,
         starter=r'''
# Đọc ký tự
# Đổi sang chữ hoa rồi in ra
''',
         solution=r'''
c = input().strip()
# Thứ tự của c trong bảng chữ cái thường, cộng vào mã của chữ 'A'
print(chr(ord(c) - ord("a") + ord("A")))
''',
         hints=["Đây là bài ngược của bài *Ký tự mới*: `a` → `A`, `q` → `Q`.",
                'Chữ hoa có mã nhỏ hơn chữ thường tương ứng 32 đơn vị: lấy thứ tự `ord(c) - ord("a")` rồi cộng `ord("A")`.',
                "Đổi mã về ký tự bằng `chr`. Cách ngắn của Python: `c.upper()`."],
         explain=r'''
Bảng mã xếp các chữ hoa `A`…`Z` liên tiếp, các chữ thường `a`…`z` cũng liên tiếp, nên giữ nguyên thứ tự
`ord(c) - ord("a")` và đổi điểm bắt đầu sang `ord("A")` là được chữ hoa. Trong C viết `c - 32` hoặc
`c - 'a' + 'A'`; Python cần `ord`/`chr` vì chuỗi và số không cộng trừ trực tiếp với nhau.
`c.upper()` cho cùng kết quả và dễ đọc hơn.
''',
         tests=[dict(stdin="a\n", stdout="A\n"),
                dict(stdin="z\n", stdout="Z\n"),
                dict(stdin="m\n", stdout="M\n"),
                dict(stdin="b\n", stdout="B\n"),
                dict(stdin="y\n", stdout="Y\n")]),
    dict(id="lr-009", num=9, part="I", topic="expr", level=2, mode="stdin",
         title="Vòng tròn chữ",
         statement=r'''
Bảng chữ cái thường được xếp thành **vòng tròn**: sau `z` lại quay về `a`. Cho chữ cái thường `A` và
số nguyên `N`, hãy in ra chữ cái đứng sau `A` đúng `N` vị trí trên vòng tròn đó. Chẳng hạn chữ `z`
với `N = 1` cho đáp án `a`.

**Input:** một dòng chứa chữ cái thường `A` và số nguyên `N` (1 ≤ N ≤ 10), cách nhau một dấu cách.

**Output:** một chữ cái thường là đáp án.
''',
         samples=1,
         starter=r'''
# Đọc chữ cái và số N
# Tính thứ tự mới của chữ cái (nhớ quay vòng sau 'z') rồi in ra
''',
         solution=r'''
c, n = input().split()
n = int(n)
vi_tri = ord(c) - ord("a")          # 0 với 'a', 25 với 'z'
vi_tri_moi = (vi_tri + n) % 26      # % 26 giúp quay vòng về 'a'
print(chr(ord("a") + vi_tri_moi))
''',
         hints=["`b` dịch 1 bước thành `c`; `z` dịch 1 bước thì quay về `a`; `x` dịch 5 bước: y, z, a, b, c.",
                'Đánh số chữ cái từ 0 (`a`) đến 25 (`z`): thứ tự của `c` là `ord(c) - ord("a")`.',
                'Cộng N vào thứ tự rồi lấy `% 26` để quay vòng, sau đó cộng lại `ord("a")` và đổi bằng `chr`. Nếu chỉ viết `chr(ord(c) + n)` thì `z` dịch 1 bước thành `{` chứ không phải `a`.'],
         explain=r'''
Phép `% 26` là chìa khóa của bài: thứ tự 25 + 1 = 26 chia 26 dư 0, tức quay về `a`. Dòng input chứa hai
giá trị **khác kiểu**, nên tách bằng `split()` rồi chỉ đổi phần thứ hai sang `int`. Lỗi hay gặp là quên
trừ `ord("a")` trước khi lấy dư: `(ord(c) + n) % 26` cho ra số không liên quan gì đến thứ tự chữ cái.
Đây cũng chính là cách mã hóa Caesar.
''',
         tests=[dict(stdin="b 1\n", stdout="c\n"),
                dict(stdin="z 1\n", stdout="a\n"),
                dict(stdin="x 5\n", stdout="c\n"),
                dict(stdin="a 10\n", stdout="k\n"),
                dict(stdin="q 10\n", stdout="a\n"),
                dict(stdin="m 3\n", stdout="p\n")]),
]

PROBLEMS += [
    dict(id="lr-010", num=10, part="I", topic="io", level=1, mode="stdin",
         title="Chữ liền trước",
         statement=r'''
Cho một chữ cái in hoa khác `A`. Hãy in ra chữ cái **in thường** đứng **liền trước** nó trong bảng chữ cái.

**Input:** một dòng chứa một chữ cái in hoa từ `B` đến `Z`.

**Output:** một chữ cái in thường là đáp án.
''',
         samples=1,
         starter=r'''
# Đọc chữ cái hoa
# Tìm chữ đứng liền trước, đổi sang chữ thường rồi in ra
''',
         solution=r'''
c = input().strip()
# Thứ tự của c trong bảng chữ cái, lùi 1 vị trí, rồi lấy chữ thường ở thứ tự đó
vi_tri = ord(c) - ord("A") - 1
print(chr(ord("a") + vi_tri))
''',
         hints=["`C` → chữ liền trước là `B`, viết thường là `b`.",
                'Có hai việc: lùi 1 vị trí trong bảng chữ cái và đổi hoa sang thường. Thứ tự của chữ hoa là `ord(c) - ord("A")`.',
                'Lấy thứ tự trừ 1, cộng vào `ord("a")`, đổi bằng `chr`. Cách khác: `chr(ord(c.lower()) - 1)`.'],
         explain=r'''
Lời đề trong sách in là "chữ cái thường liền **sau**", nhưng tên bài (*Chữ liền trước*) và ví dụ
(`C` → `b`) đều cho thấy cần chữ **liền trước**, nên đề ở đây viết theo tên bài và ví dụ. Vì input khác
`A`, luôn có chữ đứng trước nên không phải quay vòng như bài *Vòng tròn chữ*. Hai thao tác (lùi một chữ,
đổi sang thường) làm theo thứ tự nào cũng được: `chr(ord(c.lower()) - 1)` cho cùng kết quả.
''',
         tests=[dict(stdin="C\n", stdout="b\n"),
                dict(stdin="B\n", stdout="a\n"),
                dict(stdin="Z\n", stdout="y\n"),
                dict(stdin="M\n", stdout="l\n"),
                dict(stdin="D\n", stdout="c\n")]),
    dict(id="lr-011", num=11, part="I", topic="expr", level=2, mode="stdin",
         title="Tam giác",
         statement=r'''
Cho ba số nguyên `a`, `b`, `c` là độ dài ba cạnh của một tam giác (dữ liệu bảo đảm ba cạnh tạo thành
tam giác). Hãy tính diện tích tam giác đó.

**Input:** một dòng chứa ba số nguyên `a`, `b`, `c` cách nhau một dấu cách (1 ≤ a, b, c ≤ 100).

**Output:** diện tích tam giác, in với đúng 6 chữ số sau dấu chấm thập phân.
''',
         samples=1,
         starter=r'''
# Đọc ba cạnh a, b, c
# Tính nửa chu vi p, rồi diện tích theo công thức Heron
# In với 6 chữ số thập phân
''',
         solution=r'''
import math

a, b, c = map(int, input().split())
p = (a + b + c) / 2                                # nửa chu vi
s = math.sqrt(p * (p - a) * (p - b) * (p - c))     # công thức Heron
print(f"{s:.6f}")
''',
         hints=["Tam giác 3, 4, 5 là tam giác vuông với hai cạnh góc vuông 3 và 4, nên diện tích là 3 × 4 / 2 = 6. Đề yêu cầu 6 chữ số thập phân nên in `6.000000`.",
                "Khi chỉ biết ba cạnh, dùng **công thức Heron**: với nửa chu vi `p = (a + b + c) / 2`, diện tích là `S = √(p(p − a)(p − b)(p − c))`.",
                'Dùng `math.sqrt` (nhớ `import math`) và in bằng `f"{s:.6f}"`. Nửa chu vi phải chia bằng `/` (số thực) vì p có thể lẻ nửa đơn vị.'],
         explain=r'''
Công thức Heron tính diện tích chỉ từ ba cạnh. Bảng ví dụ trong sách ghi output `6`, mâu thuẫn với yêu
cầu "6 chữ số sau dấu chấm thập phân" của chính đề; ở đây làm theo lời đề nên ví dụ được sửa thành
`6.000000`. Lỗi kinh điển trong C là chia nguyên `(a + b + c) / 2` làm mất phần `.5` của nửa chu vi;
trong Python `/` luôn cho số thực nên tránh được, còn nếu dùng `//` thì lại mắc đúng lỗi đó.
Định dạng `:.6f` vừa làm tròn vừa thêm số 0 cho đủ 6 chữ số.
''',
         tests=[dict(stdin="3 4 5\n", stdout="6.000000\n"),
                dict(stdin="1 1 1\n", stdout="0.433013\n"),
                dict(stdin="5 5 6\n", stdout="12.000000\n"),
                dict(stdin="100 100 100\n", stdout="4330.127019\n"),
                dict(stdin="2 3 4\n", stdout="2.904738\n"),
                dict(stdin="7 8 9\n", stdout="26.832816\n"),
                dict(stdin="1 100 100\n", stdout="49.999375\n")]),
    dict(id="lr-012", num=12, part="I", topic="loop", level=1, mode="stdin",
         title="Hình chữ nhật thăng",
         statement=r'''
Cho hai số nguyên dương `N` và `M`. Hãy vẽ một hình chữ nhật bằng ký tự `#` gồm `N` hàng, mỗi hàng có
`M` ký tự `#` viết liền nhau.

**Input:** một dòng chứa hai số nguyên `N`, `M` (1 ≤ N, M ≤ 100) là số hàng và số cột.

**Output:** `N` dòng, mỗi dòng gồm `M` ký tự `#`.
''',
         samples=1,
         starter=r'''
# Đọc N, M
# Lặp N lần, mỗi lần in một dòng gồm M ký tự '#'
''',
         solution=r'''
n, m = map(int, input().split())
for i in range(n):
    print("#" * m)   # chuỗi '#' lặp lại m lần
''',
         hints=["Với `2 3`: in 2 dòng, mỗi dòng là `###`.",
                'Một dòng gồm M dấu `#` chính là `"#" * m` (phép lặp chuỗi).',
                "Dùng `for i in range(n)` để in dòng đó N lần. Đừng nhầm thứ tự: N là số **hàng**, M là số **cột**."],
         explain=r'''
`"#" * m` tạo ra chuỗi M ký tự, nên chỉ cần một vòng lặp N lần. Trong C thường phải viết hai vòng lặp
lồng nhau (vòng ngoài theo hàng, vòng trong in từng `#`); cách đó trong Python vẫn làm được với
`print("#", end="")` và một lệnh `print()` để xuống dòng sau mỗi hàng. Lỗi hay gặp là đảo N và M:
với `2 3` sẽ in thành 3 dòng `##`.
''',
         tests=[dict(stdin="2 3\n", stdout="###\n###\n"),
                dict(stdin="1 1\n", stdout="#\n"),
                dict(stdin="3 5\n", stdout="#####\n#####\n#####\n"),
                dict(stdin="4 1\n", stdout="#\n#\n#\n#\n"),
                dict(stdin="1 7\n", stdout="#######\n"),
                dict(stdin="5 10\n", stdout="##########\n##########\n##########\n##########\n##########\n")]),
    dict(id="lr-013", num=13, part="I", topic="loop", level=1, mode="stdin",
         title="Giai thừa",
         statement=r'''
Cho số nguyên dương `N`. Hãy tính `N! = 1 × 2 × ... × N` (tích các số nguyên từ 1 đến N).

**Input:** một dòng chứa số nguyên `N` (1 ≤ N ≤ 10).

**Output:** một số nguyên là giá trị `N!`.
''',
         samples=1,
         starter=r'''
# Đọc N
# Nhân dồn các số từ 1 đến N vào một biến (khởi tạo bằng 1) rồi in ra
''',
         solution=r'''
n = int(input())
tich = 1                      # khởi tạo bằng 1, không phải 0
for i in range(1, n + 1):
    tich *= i
print(tich)
''',
         hints=["3! = 1 × 2 × 3 = 6.",
                "Mẫu tích lũy: tạo biến `tich` trước vòng lặp, rồi nhân dần với từng i từ 1 đến N.",
                "Biến tích phải bắt đầu bằng **1** (bắt đầu bằng 0 thì nhân gì cũng ra 0), và phải dùng `range(1, n + 1)` thì mới chạy tới N."],
         explain=r'''
Đây là mẫu tích lũy cơ bản: khởi tạo trước vòng lặp, cập nhật trong vòng lặp, in sau vòng lặp. Hai lỗi
kinh điển là khởi tạo `tich = 0` và viết `range(1, n)` (thiếu số N). Với N ≤ 10, kết quả lớn nhất là
3628800 nên cả C lẫn Python đều không tràn số; Python còn có sẵn hàm `math.factorial(n)`.
''',
         tests=[dict(stdin="3\n", stdout="6\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="10\n", stdout="3628800\n"),
                dict(stdin="5\n", stdout="120\n"),
                dict(stdin="2\n", stdout="2\n"),
                dict(stdin="7\n", stdout="5040\n")]),
    dict(id="lr-014", num=14, part="I", topic="expr", level=1, mode="stdin",
         title="Chữ cái nằm giữa",
         statement=r'''
Cho hai chữ cái thường `A` và `B`. Hãy đếm xem trong bảng chữ cái có bao nhiêu chữ cái đứng **sau** `A`
và **trước** `B` (không tính chính `A` và `B`). Nếu không có chữ nào như vậy (chẳng hạn `A` trùng `B`
hoặc `A` đứng sau `B`), in 0. Ví dụ, giữa `a` và `d` có hai chữ `b` và `c`.

**Input:** một dòng chứa hai chữ cái thường `A`, `B` cách nhau một dấu cách.

**Output:** một số nguyên là số chữ cái đếm được.
''',
         samples=1,
         starter=r'''
# Đọc hai chữ cái A, B
# Dùng ord để tính khoảng cách giữa hai chữ; nhớ trường hợp không có chữ nào ở giữa
''',
         solution=r'''
a, b = input().split()
dem = ord(b) - ord(a) - 1     # số chữ cái nằm giữa a và b
if dem < 0:                   # a trùng b hoặc a đứng sau b
    dem = 0
print(dem)
''',
         hints=['Giữa `a` và `d` có `b`, `c` nên đáp án là 2. Để ý: `ord("d") - ord("a")` = 3, lớn hơn đáp án đúng 1.',
                "Số chữ nằm giữa hai chữ bằng hiệu mã của chúng trừ đi 1: `ord(b) - ord(a) - 1`.",
                "Nếu A trùng B hoặc A đứng sau B thì hiệu này ra -1 hoặc nhỏ hơn; khi đó phải in 0 (dùng `if` hoặc `max(0, ...)`)."],
         explain=r'''
Các chữ cái có mã liên tiếp nên số chữ nằm **giữa** A và B là `ord(B) - ord(A) - 1` (lỗi lệch một đơn vị
kinh điển: hai đầu không được tính). Hai chữ kề nhau như `c d` cho 0, đúng như mong đợi. Khi A trùng B
hoặc A đứng sau B hiệu này âm, nên ta đưa về 0. Cách dài hơn là duyệt các chữ từ `a` đến `z` và đếm
chữ `ch` thỏa `A < ch < B` (chuỗi một ký tự so sánh theo thứ tự bảng chữ cái).
''',
         tests=[dict(stdin="a d\n", stdout="2\n"),
                dict(stdin="a z\n", stdout="24\n"),
                dict(stdin="c d\n", stdout="0\n"),
                dict(stdin="e e\n", stdout="0\n"),
                dict(stdin="z a\n", stdout="0\n"),
                dict(stdin="m q\n", stdout="3\n")]),
    dict(id="lr-015", num=15, part="I", topic="io", level=1, mode="stdin",
         title="Xâu liền xâu",
         statement=r'''
Cho một chuỗi `Z` gồm các chữ cái thường viết liền. Hãy in ra chuỗi `Z`, ngay sau đó (viết liền, không
có dấu cách) là chuỗi `Z` đảo ngược.

**Input:** một dòng chứa chuỗi `Z` (độ dài từ 1 đến 1000).

**Output:** một dòng là chuỗi `Z` nối với chuỗi đảo ngược của `Z`.
''',
         samples=1,
         starter=r'''
# Đọc Z
# In Z ghép liền với Z viết ngược
''',
         solution=r'''
z = input().strip()
print(z + z[::-1])
''',
         hints=["`abc` đảo ngược là `cba`; ghép liền được `abccba`.",
                "Chuỗi đảo ngược là `z[::-1]`, phép `+` giữa hai chuỗi là ghép liền.",
                "Đừng dùng `print(z, z[::-1])` vì `print` sẽ chèn một dấu cách giữa hai chuỗi."],
         explain=r'''
Kết quả luôn là một chuỗi đối xứng (palindrome) có độ dài gấp đôi. `print(a, b)` tự thêm dấu cách giữa
các đối số nên phải ghép bằng `+` (hoặc dùng `print(z, z[::-1], sep="")`). Chuỗi một ký tự `a` cho `aa`.
''',
         tests=[dict(stdin="abc\n", stdout="abccba\n"),
                dict(stdin="a\n", stdout="aa\n"),
                dict(stdin="ab\n", stdout="abba\n"),
                dict(stdin="xinchao\n", stdout="xinchaooahcnix\n"),
                dict(stdin="zzz\n", stdout="zzzzzz\n")]),
    dict(id="lr-016", num=16, part="I", topic="io", level=1, mode="stdin",
         title="Chữ cái lặp lại",
         statement=r'''
Cho một chữ cái thường. Hãy in chữ cái đó 10 lần, các chữ viết liền nhau trên một dòng.

**Input:** một dòng chứa một chữ cái thường.

**Output:** một chuỗi gồm 10 ký tự, đều là chữ cái đã nhập.
''',
         samples=1,
         starter=r'''
# Đọc chữ cái
# In chữ cái đó 10 lần liền nhau
''',
         solution=r'''
c = input().strip()
print(c * 10)      # phép nhân chuỗi: lặp lại 10 lần
''',
         hints=["Với `b` in ra `bbbbbbbbbb` (đếm kỹ: đúng 10 chữ).",
                'Phép nhân chuỗi với số nguyên lặp lại chuỗi: `"b" * 3` là `"bbb"`.',
                'Nếu dùng vòng lặp thì in bằng `print(c, end="")` để không xuống dòng sau mỗi lần in, và nhớ xuống dòng ở cuối.'],
         explain=r'''
`c * 10` là cách gọn nhất trong Python. Viết vòng lặp 10 lần với `print(c)` sẽ in mỗi chữ trên một dòng,
sai yêu cầu "viết liền"; phải thêm `end=""`. Trong C không có phép nhân chuỗi nên bắt buộc dùng vòng lặp.
''',
         tests=[dict(stdin="b\n", stdout="bbbbbbbbbb\n"),
                dict(stdin="a\n", stdout="aaaaaaaaaa\n"),
                dict(stdin="z\n", stdout="zzzzzzzzzz\n"),
                dict(stdin="q\n", stdout="qqqqqqqqqq\n"),
                dict(stdin="m\n", stdout="mmmmmmmmmm\n")]),
    dict(id="lr-017", num=17, part="I", topic="cond", level=1, mode="stdin",
         title="Lại là tam giác",
         statement=r'''
Cho ba số nguyên `A`, `B`, `C`. Hãy kiểm tra xem chúng có phải là độ dài ba cạnh của một tam giác
(không suy biến) hay không.

**Input:** một dòng chứa ba số nguyên `A`, `B`, `C` cách nhau một dấu cách (|A|, |B|, |C| ≤ 10^9).

**Output:** `YES` nếu `A`, `B`, `C` là ba cạnh của một tam giác, ngược lại in `NO`.
''',
         samples=1,
         starter=r'''
# Đọc A, B, C
# Kiểm tra bất đẳng thức tam giác cho cả ba cạnh rồi in YES hoặc NO
''',
         solution=r'''
a, b, c = map(int, input().split())
# Bất đẳng thức tam giác: tổng hai cạnh bất kỳ lớn hơn cạnh còn lại
if a + b > c and b + c > a and c + a > b:
    print("YES")
else:
    print("NO")
''',
         hints=["3, 4, 5 là ba cạnh của tam giác vuông nên in YES. Còn 1, 2, 3 thì 1 + 2 = 3: ba đoạn nằm thẳng hàng, không tạo thành tam giác.",
                "Ba số là ba cạnh tam giác khi **tổng hai số bất kỳ lớn hơn số còn lại** (dấu `>` chặt).",
                "Kiểm tra đủ ba điều kiện, nối bằng `and`. Không cần xét riêng số âm hay số 0: nếu cả ba bất đẳng thức đều đúng thì cả ba số tự động dương."],
         explain=r'''
Bất đẳng thức tam giác phải đúng với cả ba cạnh; chỉ kiểm tra `a + b > c` là thiếu (ví dụ `5 1 1`).
Dấu `>` chặt loại trường hợp suy biến như `1 2 3`. Cộng hai bất đẳng thức `a + b > c` và `a + c > b`
được `2a > 0`, nên ba điều kiện đã bảo đảm mọi cạnh dương: `0 0 0` hay `-3 4 5` tự động ra NO.
Trong C, `a + b` với hai số cỡ 10^9 có thể tràn kiểu `int`; Python không gặp lỗi này.
''',
         tests=[dict(stdin="3 4 5\n", stdout="YES\n"),
                dict(stdin="1 2 3\n", stdout="NO\n"),
                dict(stdin="0 0 0\n", stdout="NO\n"),
                dict(stdin="-3 4 5\n", stdout="NO\n"),
                dict(stdin="1000000000 1000000000 1000000000\n", stdout="YES\n"),
                dict(stdin="5 1 1\n", stdout="NO\n"),
                dict(stdin="2 2 3\n", stdout="YES\n"),
                dict(stdin="10 1 10\n", stdout="YES\n")]),
    dict(id="lr-018", num=18, part="I", topic="loop", level=1, mode="stdin",
         title="Chặn đầu và chặn cuối",
         statement=r'''
Cho `N` số nguyên. Hãy in ra số đầu tiên và số cuối cùng.

**Input:** dòng đầu chứa số nguyên `N` (1 ≤ N ≤ 1000). `N` dòng tiếp theo, mỗi dòng chứa một số nguyên
có giá trị tuyệt đối không quá 10^6.

**Output:** hai dòng: dòng đầu là số đầu tiên, dòng sau là số cuối cùng.
''',
         samples=1,
         starter=r'''
# Đọc N, sau đó đọc lần lượt N số (mỗi số một dòng)
# Ghi nhớ số đầu tiên và số cuối cùng rồi in ra
''',
         solution=r'''
n = int(input())
dau = cuoi = 0
for i in range(n):
    x = int(input())
    if i == 0:          # số đọc được ở lượt đầu tiên
        dau = x
    cuoi = x            # sau vòng lặp, cuoi giữ số được đọc sau cùng
print(dau)
print(cuoi)
''',
         hints=["Với 5 số 2, 5, 4, 6, 8: số đầu là 2, số cuối là 8.",
                "Mỗi số nằm trên một dòng riêng, nên cần gọi `input()` N lần trong một vòng lặp.",
                "Ghi lại số đầu khi `i == 0`; còn số cuối thì cứ gán lại ở mọi lượt, lượt sau cùng sẽ để lại số cuối. Khi N = 1, số đầu và số cuối là cùng một số."],
         explain=r'''
Không cần lưu cả dãy: chỉ giữ số đầu (gán một lần ở lượt đầu tiên) và số cuối (ghi đè ở mọi lượt).
Với N = 1 chương trình in cùng một số hai lần, đúng yêu cầu. Cách khác là đọc hết vào list rồi in
`a[0]` và `a[-1]` (sẽ học ở phần Mảng). Lỗi hay gặp là đọc N số bằng một lệnh `input().split()`,
sai vì các số nằm trên các dòng khác nhau.
''',
         tests=[dict(stdin="5\n2\n5\n4\n6\n8\n", stdout="2\n8\n"),
                dict(stdin="1\n7\n", stdout="7\n7\n"),
                dict(stdin="3\n-1\n0\n-1000000\n", stdout="-1\n-1000000\n"),
                dict(stdin="2\n1000000\n-5\n", stdout="1000000\n-5\n"),
                dict(stdin="4\n3\n3\n3\n3\n", stdout="3\n3\n")]),
]

PROBLEMS += [
    dict(id="lr-019", num=19, part="I", topic="while", level=2, mode="stdin",
         title="Số 19",
         statement=r'''
Đọc lần lượt các số nguyên, mỗi số trên một dòng. Khi gặp số `19`, in ra số này rồi dừng chương trình
(bỏ qua các số phía sau). Nếu đọc hết dữ liệu mà không có số nào bằng 19, in `IMPOSSIBLE`.

Bài **đọc tới hết dữ liệu**: không biết trước có bao nhiêu số.

**Input:** nhiều dòng, mỗi dòng chứa một số nguyên có giá trị tuyệt đối nhỏ hơn 10^15.

**Output:** `19` nếu dữ liệu có số 19, ngược lại in `IMPOSSIBLE`.
''',
         samples=1,
         starter=r'''
# import sys rồi đọc từng dòng bằng: for line in sys.stdin
# Gặp 19 thì ghi nhận và dừng vòng lặp; sau vòng lặp in 19 hoặc IMPOSSIBLE
''',
         solution=r'''
import sys

thay_19 = False
for line in sys.stdin:
    line = line.strip()
    if line == "":           # bỏ qua dòng trống (nếu có)
        continue
    if int(line) == 19:
        thay_19 = True
        break                # dừng, không đọc các số phía sau
if thay_19:
    print(19)
else:
    print("IMPOSSIBLE")
''',
         hints=["Với dãy 5, 6, 8, 19, 4, 24: tới số thứ tư thì gặp 19, in `19` và dừng; hai số 4, 24 bị bỏ qua.",
                "Không biết trước số lượng nên không dùng được `for i in range(n)`. Đọc tới hết dữ liệu bằng `for line in sys.stdin:` (nhớ `import sys`).",
                "Dùng một biến cờ `thay_19 = False`; gặp 19 thì đặt `True` rồi `break`. Chỉ in `IMPOSSIBLE` **sau** vòng lặp khi cờ vẫn là `False`, đừng in bên trong vòng lặp."],
         explain=r'''
`for line in sys.stdin` lấy từng dòng cho tới khi hết dữ liệu, thay cho vòng `while (scanf(...) != EOF)`
của C. Biến cờ giúp phân biệt hai tình huống "đã gặp 19" và "đọc hết mà không gặp", nên kết luận chỉ
đưa ra sau vòng lặp. Mỗi `line` còn ký tự xuống dòng ở cuối, vì vậy phải `strip()` hoặc đổi sang số
trước khi so sánh (`line == "19"` sẽ luôn sai nếu quên). Số `-19` hay `191` không phải 19.
Lỗi hay gặp là in `IMPOSSIBLE` ngay khi gặp một số khác 19.
''',
         tests=[dict(stdin="5\n6\n8\n19\n4\n24\n", stdout="19\n"),
                dict(stdin="1\n2\n3\n", stdout="IMPOSSIBLE\n"),
                dict(stdin="19\n", stdout="19\n"),
                dict(stdin="-19\n191\n1900\n", stdout="IMPOSSIBLE\n"),
                dict(stdin="999999999999999\n19\n19\n", stdout="19\n"),
                dict(stdin="190\n91\n9\n1\n19\n", stdout="19\n")]),
    dict(id="lr-020", num=20, part="I", topic="io", level=1, mode="stdin",
         title="Từ khóa",
         statement=r'''
Cho một chuỗi `Z` gồm các chữ cái thường viết liền, độ dài ít nhất 20. Hãy in ra chữ cái thứ 5 và chữ
cái thứ 9 của chuỗi (đếm từ 1) dưới dạng chữ in hoa.

**Input:** một dòng chứa chuỗi `Z` (20 ≤ độ dài ≤ 1000).

**Output:** hai chữ cái in hoa trên một dòng, cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Đọc chuỗi Z
# Lấy ký tự thứ 5 và thứ 9 (chỉ số trong Python bắt đầu từ 0), đổi sang chữ hoa rồi in
''',
         solution=r'''
z = input().strip()
# Ký tự thứ 5 có chỉ số 4, ký tự thứ 9 có chỉ số 8
print(z[4].upper(), z[8].upper())
''',
         hints=["Trong `abcdeaaaaabghytujnhg`, đếm từ 1: chữ thứ 5 là `e`, chữ thứ 9 là `a`, nên in `E A`.",
                "Chỉ số trong Python bắt đầu từ 0, nên chữ thứ k nằm ở `z[k - 1]`.",
                "`.upper()` đổi sang chữ hoa; `print(x, y)` tự chèn một dấu cách giữa hai giá trị."],
         explain=r'''
Lỗi dễ mắc nhất là lệch chỉ số: `z[5]` và `z[9]` là chữ thứ **6** và thứ **10**. Vì độ dài ít nhất 20
nên `z[8]` luôn tồn tại, không lo lỗi `IndexError`. `print` với nhiều đối số ngăn cách chúng bằng một
dấu cách, đúng định dạng đề yêu cầu.
''',
         tests=[dict(stdin="abcdeaaaaabghytujnhg\n", stdout="E A\n"),
                dict(stdin="abcdefghijklmnopqrstuvwxyz\n", stdout="E I\n"),
                dict(stdin="zzzzzzzzzzzzzzzzzzzz\n", stdout="Z Z\n"),
                dict(stdin="aaaabaaacaaaaaaaaaaaaa\n", stdout="B C\n"),
                dict(stdin="qwertyuiopasdfghjklzxcvbnm\n", stdout="T O\n")]),
    dict(id="lr-021", num=21, part="I", topic="loop", level=1, mode="stdin",
         title="Tam giác vuông cân",
         statement=r'''
Cho số nguyên dương `n`. Hãy vẽ một tam giác vuông cân bằng dấu `*` có hai cạnh góc vuông dài `n`:
dòng đầu có `n` dấu `*`, mỗi dòng sau ít hơn dòng trước một dấu, dòng cuối có 1 dấu `*`. Các dấu `*`
viết liền nhau, sát lề trái.

**Input:** một dòng chứa số nguyên `n` (1 ≤ n ≤ 100).

**Output:** `n` dòng tạo thành tam giác như mô tả.
''',
         samples=1,
         starter=r'''
# Đọc n
# In lần lượt các dòng có n, n - 1, ..., 1 dấu '*'
''',
         solution=r'''
n = int(input())
for k in range(n, 0, -1):     # k = n, n - 1, ..., 1
    print("*" * k)
''',
         hints=["Với n = 6: các dòng có 6, 5, 4, 3, 2, 1 dấu `*`.",
                "Dòng thứ i (đếm từ 1) có `n - i + 1` dấu. Cũng có thể cho biến đếm chạy ngược từ n về 1.",
                '`range(n, 0, -1)` sinh ra n, n - 1, ..., 1 (điểm dừng 0 không được lấy). Mỗi dòng in `"*" * k`.'],
         explain=r'''
`range` với bước âm chạy lùi và **không** lấy điểm dừng, nên `range(n, 0, -1)` dừng ở 1. Viết
`range(n, 1, -1)` sẽ thiếu dòng cuối, còn `range(n, -1, -1)` thì thừa một dòng trống (0 dấu sao).
Cách khác: `for i in range(n): print("*" * (n - i))`.
''',
         tests=[dict(stdin="6\n", stdout="******\n*****\n****\n***\n**\n*\n"),
                dict(stdin="1\n", stdout="*\n"),
                dict(stdin="2\n", stdout="**\n*\n"),
                dict(stdin="3\n", stdout="***\n**\n*\n"),
                dict(stdin="10\n", stdout="**********\n*********\n********\n*******\n******\n*****\n****\n***\n**\n*\n")]),
    dict(id="lr-022", num=22, part="I", topic="expr", level=1, mode="stdin",
         title="Bình phương",
         statement=r'''
Cho số nguyên `n`. Hãy in ra bình phương của `n`.

**Input:** một dòng chứa số nguyên `n` (|n| ≤ 10^9).

**Output:** một số nguyên là giá trị `n²`.
''',
         samples=1,
         starter=r'''
# Đọc n
# In n bình phương
''',
         solution=r'''
n = int(input())
print(n * n)
''',
         hints=["25² = 625; với số âm, (-3)² = 9.",
                "Tính `n * n` hoặc `n ** 2`. Đừng dùng `n ^ 2`: trong Python (và C) `^` là phép XOR bit, không phải lũy thừa.",
                "Với n = 10^9 kết quả là 10^18: Python tự xử lý số nguyên lớn, còn trong C phải dùng kiểu `long long`."],
         explain=r'''
`n * n` với số nguyên Python luôn chính xác, kể cả khi kết quả tới 10^18. Hai lỗi hay gặp: viết `n ^ 2`
(XOR bit, ví dụ `25 ^ 2` cho 27 mà không báo lỗi) và dùng `math.pow(n, 2)`, hàm trả về số thực nên
in ra `625.0` hay `1e+18` thay vì số nguyên. Số âm không cần xử lý riêng vì bình phương luôn không âm.
''',
         tests=[dict(stdin="25\n", stdout="625\n"),
                dict(stdin="-3\n", stdout="9\n"),
                dict(stdin="0\n", stdout="0\n"),
                dict(stdin="1000000000\n", stdout="1000000000000000000\n"),
                dict(stdin="-1000000000\n", stdout="1000000000000000000\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="-1\n", stdout="1\n")]),
    dict(id="lr-023", num=23, part="I", topic="expr", level=2, mode="stdin",
         title="Dãy số 2",
         statement=r'''
Cho dãy số `F` xác định bởi: `F(0) = 1`, `F(1) = 2` và `F(n + 1) = 2·F(n) − F(n − 1)` với n ≥ 1.
Cho số `n`, hãy in ra `F(n)`.

**Input:** một dòng chứa số nguyên `n` (0 ≤ n ≤ 10^9).

**Output:** một số nguyên là giá trị `F(n)`.
''',
         samples=1,
         starter=r'''
# Tính tay vài số hạng đầu của dãy để tìm quy luật
# n có thể tới 10^9 nên cần công thức, không lặp từng số hạng
''',
         solution=r'''
n = int(input())
# F(0) = 1, F(1) = 2, F(2) = 3, F(3) = 4, ...: mỗi số hạng hơn số hạng trước 1 đơn vị
print(n + 1)
''',
         hints=["Tính tay: F(2) = 2·2 − 1 = 3, F(3) = 2·3 − 2 = 4, F(4) = 2·4 − 3 = 5. Bạn thấy quy luật gì?",
                "Viết lại công thức: `F(n+1) − F(n) = F(n) − F(n−1)`. Hiệu hai số hạng liên tiếp không đổi, luôn bằng F(1) − F(0) = 1, nên dãy là cấp số cộng.",
                "Cấp số cộng bắt đầu từ 1 với công sai 1 cho `F(n) = n + 1`. Với n tới 10^9, vòng lặp từng số hạng quá chậm; công thức cho kết quả ngay."],
         explain=r'''
Từ `F(n+1) = 2F(n) − F(n−1)` suy ra `F(n+1) − F(n) = F(n) − F(n−1)`: các hiệu liên tiếp bằng nhau và
bằng `F(1) − F(0) = 1`, vì thế `F(n) = 1 + n`. Bảng ví dụ trong sách ghi input `3` cho output `3`, nhưng
theo đúng công thức của đề thì F(3) = 4 (giá trị 3 là F(2)), nên ví dụ ở đây được sửa thành `3 → 4`.
Lời giải bằng vòng lặp vẫn đúng với n nhỏ nhưng không kịp thời gian khi n = 10^9.
''',
         tests=[dict(stdin="3\n", stdout="4\n"),
                dict(stdin="0\n", stdout="1\n"),
                dict(stdin="1\n", stdout="2\n"),
                dict(stdin="2\n", stdout="3\n"),
                dict(stdin="10\n", stdout="11\n"),
                dict(stdin="1000000000\n", stdout="1000000001\n")]),
    dict(id="lr-024", num=24, part="I", topic="expr", level=1, mode="stdin",
         title="Dãy số 1",
         statement=r'''
Cho dãy số `F` xác định bởi: `F(0) = 1`, `F(1) = 1` và `F(n + 1) = 2·F(n) − F(n − 1)` với n ≥ 1.
Cho số `n`, hãy in ra `F(n)`.

**Input:** một dòng chứa số nguyên `n` (0 ≤ n ≤ 10^9).

**Output:** một số nguyên là giá trị `F(n)`.
''',
         samples=1,
         starter=r'''
# Tính tay vài số hạng đầu của dãy để tìm quy luật
# n có thể tới 10^9 nên không lặp từng số hạng
''',
         solution=r'''
n = int(input())
# F(2) = 2*1 - 1 = 1, F(3) = 2*1 - 1 = 1, ...: mọi số hạng đều bằng 1
print(1)
''',
         hints=["Tính tay: F(2) = 2·1 − 1 = 1, F(3) = 2·1 − 1 = 1. Thử thêm vài số hạng nữa.",
                "Nếu F(n−1) = F(n) = 1 thì F(n+1) = 2·1 − 1 = 1: dãy đứng yên mãi ở giá trị 1.",
                "Vẫn đọc n cho đúng định dạng input, rồi in 1. Đây là trường hợp công sai bằng 0 của bài *Dãy số 2*."],
         explain=r'''
Như bài *Dãy số 2*, `F(n+1) − F(n) = F(n) − F(n−1) = F(1) − F(0) = 0`, nên dãy là hằng số 1 với mọi n.
Đáp án không phụ thuộc n, nhưng chương trình vẫn nên đọc input. Bài này nhắc rằng trước khi lập trình
nên **tính thử vài giá trị**: nhiều bài tưởng phải lặp hay đệ quy hóa ra có đáp án rất gọn.
''',
         tests=[dict(stdin="3\n", stdout="1\n"),
                dict(stdin="0\n", stdout="1\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="1\n"),
                dict(stdin="1000000000\n", stdout="1\n")]),
    dict(id="lr-025", num=25, part="I", topic="io", level=1, mode="stdin",
         title="Gấp đôi",
         statement=r'''
Cho một chuỗi gồm các chữ cái thường. Hãy in chuỗi đó hai lần trên cùng một dòng, hai lần cách nhau
đúng một dấu cách.

**Input:** một dòng chứa chuỗi (không có dấu cách, độ dài từ 1 đến 1000).

**Output:** chuỗi đã cho, một dấu cách, rồi lại chuỗi đã cho.
''',
         samples=1,
         starter=r'''
# Đọc chuỗi
# In chuỗi hai lần, cách nhau một dấu cách
''',
         solution=r'''
s = input().strip()
print(s, s)       # print tự chèn một dấu cách giữa hai đối số
''',
         hints=["`thisisastring` → `thisisastring thisisastring`.",
                '`print(a, b)` in a và b cách nhau một dấu cách. Cũng có thể ghép chuỗi: `s + " " + s`.',
                "So với bài *Chữ cái lặp lại*: `s * 2` sẽ ghép liền hai lần, thiếu dấu cách ở giữa."],
         explain=r'''
Tham số `sep` mặc định của `print` là một dấu cách nên `print(s, s)` cho đúng định dạng. `s * 2` cho
`thisisastringthisisastring` (thiếu dấu cách), còn `s + " " + s` hay `" ".join([s, s])` đều đúng.
Với chuỗi một ký tự `a`, kết quả là `a a`.
''',
         tests=[dict(stdin="thisisastring\n", stdout="thisisastring thisisastring\n"),
                dict(stdin="a\n", stdout="a a\n"),
                dict(stdin="xinchao\n", stdout="xinchao xinchao\n"),
                dict(stdin="ab\n", stdout="ab ab\n"),
                dict(stdin="zzz\n", stdout="zzz zzz\n")]),
    dict(id="lr-026", num=26, part="I", topic="cond", level=1, mode="stdin",
         title="Sắp xếp",
         statement=r'''
Cho ba số nguyên `a`, `b`, `c`. Hãy in ba số theo thứ tự tăng dần.

**Input:** một dòng chứa ba số nguyên `a`, `b`, `c` cách nhau một dấu cách (giá trị tuyệt đối không quá 10^9).

**Output:** ba số theo thứ tự tăng dần trên một dòng, cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Đọc a, b, c
# Tìm số nhỏ nhất, số lớn nhất, số còn lại ở giữa, rồi in theo thứ tự tăng dần
''',
         solution=r'''
a, b, c = map(int, input().split())
nho = min(a, b, c)
lon = max(a, b, c)
giua = a + b + c - nho - lon      # số còn lại
print(nho, giua, lon)
''',
         hints=["`5 3 4` → nhỏ nhất là 3, lớn nhất là 5, còn lại 4: in `3 4 5`.",
                "Tìm số nhỏ nhất bằng `min(a, b, c)` và lớn nhất bằng `max(a, b, c)`.",
                "Số ở giữa = tổng ba số − nhỏ nhất − lớn nhất. Cách này đúng cả khi có hai số bằng nhau, ví dụ `7 7 1` → `1 7 7`."],
         explain=r'''
Mẹo "tổng trừ min trừ max" cho ngay số ở giữa, kể cả khi các số trùng nhau. Cách cổ điển trong C là
hoán đổi: nếu `a > b` thì đổi chỗ, nếu `b > c` thì đổi chỗ, rồi nếu `a > b` thì đổi chỗ thêm một lần
(Python đổi chỗ gọn bằng `a, b = b, a`). Khi học tới list có thể viết `print(*sorted([a, b, c]))`.
Lỗi hay gặp là tự liệt kê các trường hợp bằng `if` và bỏ sót một trong 6 thứ tự có thể.
''',
         tests=[dict(stdin="5 3 4\n", stdout="3 4 5\n"),
                dict(stdin="1 2 3\n", stdout="1 2 3\n"),
                dict(stdin="3 2 1\n", stdout="1 2 3\n"),
                dict(stdin="7 7 1\n", stdout="1 7 7\n"),
                dict(stdin="-5 0 -10\n", stdout="-10 -5 0\n"),
                dict(stdin="1000000000 -1000000000 0\n", stdout="-1000000000 0 1000000000\n")]),
    dict(id="lr-027", num=27, part="I", topic="while", level=2, mode="stdin",
         title="Primes",
         statement=r'''
Cho số nguyên `n`. Nếu `n` là số nguyên tố, in `YES`; ngược lại in ra ước nguyên tố nhỏ nhất của `n`.

**Input:** một dòng chứa số nguyên `n` (2 ≤ n ≤ 10^9).

**Output:** `YES`, hoặc ước nguyên tố nhỏ nhất của `n` nếu `n` không phải số nguyên tố.
''',
         samples=2,
         starter=r'''
# Đọc n
# Thử chia n cho d = 2, 3, 4, ... khi d * d <= n; ước đầu tiên tìm được là đáp án
# Không tìm được ước nào thì n là số nguyên tố
''',
         solution=r'''
n = int(input())
uoc = n              # nếu không tìm được ước nào nhỏ hơn thì n là số nguyên tố
d = 2
while d * d <= n:    # chỉ cần thử tới căn bậc hai của n
    if n % d == 0:
        uoc = d      # ước đầu tiên tìm được là ước nhỏ nhất
        break
    d += 1
if uoc == n:
    print("YES")
else:
    print(uoc)
''',
         hints=["5 chỉ chia hết cho 1 và 5 nên in `YES`; 6 chia hết cho 2 nên in `2`.",
                "Thử chia n cho d = 2, 3, 4, ... Ước **đầu tiên** tìm được (lớn hơn 1) luôn là số nguyên tố: nếu nó là hợp số thì một ước nhỏ hơn của nó đã chia hết n từ trước.",
                "Chỉ cần thử khi `d * d <= n`: hợp số luôn có một ước không vượt quá √n. Thử tới tận n thì với n ≈ 10^9 sẽ quá chậm. Hết vòng lặp mà không có ước thì n là số nguyên tố."],
         explain=r'''
Ước nhỏ nhất lớn hơn 1 của một số luôn là số nguyên tố, nên không cần kiểm tra lại tính nguyên tố của nó.
Nếu `n = d × e` với d ≤ e thì d ≤ √n, vì vậy vòng lặp chỉ chạy khoảng 31623 lần khi n = 10^9. Điều kiện
phải là `d * d <= n` (không phải `<`) để bắt được số chính phương như 49 = 7 × 7. `break` dừng ngay khi
tìm thấy ước đầu tiên; thiếu `break` thì biến `uoc` sẽ bị ghi đè bởi các ước lớn hơn.
''',
         tests=[dict(stdin="5\n", stdout="YES\n"),
                dict(stdin="6\n", stdout="2\n"),
                dict(stdin="2\n", stdout="YES\n"),
                dict(stdin="9\n", stdout="3\n"),
                dict(stdin="49\n", stdout="7\n"),
                dict(stdin="999999937\n", stdout="YES\n"),
                dict(stdin="1000000000\n", stdout="2\n"),
                dict(stdin="999950443\n", stdout="31601\n"),
                dict(stdin="999002449\n", stdout="31607\n")]),
]

PROBLEMS += [
    dict(id="lr-028", num=28, part="I", topic="loop", level=1, mode="stdin",
         title="Tổng tịnh tiến",
         statement=r'''
Cho hai số nguyên `n` và `k`. Hãy tính tổng

`S = 1·(1 + k) + 2·(2 + k) + ... + n·(n + k)`,

tức là tổng các số `x·(x + k)` với x chạy từ 1 đến n.

**Input:** một dòng chứa hai số nguyên `n`, `k` (1 ≤ n ≤ 10^6, |k| ≤ 10^6).

**Output:** một số nguyên là giá trị của tổng.
''',
         samples=1,
         starter=r'''
# Đọc n, k
# Cộng dồn x * (x + k) với x từ 1 đến n
''',
         solution=r'''
n, k = map(int, input().split())
tong = 0
for x in range(1, n + 1):
    tong += x * (x + k)
print(tong)
''',
         hints=["Với `1 2`: chỉ có một số hạng 1·(1 + 2) = 3. Với `2 5`: 1·6 + 2·7 = 20.",
                "Mẫu tích lũy: `tong = 0`, rồi `for x in range(1, n + 1): tong += x * (x + k)`.",
                "Cũng có thể dùng công thức: tổng = (1² + ... + n²) + k·(1 + ... + n) = n(n+1)(2n+1)/6 + k·n(n+1)/2, nhớ dùng `//` để kết quả là số nguyên."],
         explain=r'''
Vòng lặp n lần (tối đa 10^6) chạy đủ nhanh. Khai triển `x(x + k) = x² + kx` cho công thức đóng
`n(n+1)(2n+1)/6 + k·n(n+1)/2`; hai phân số này luôn là số nguyên nên `//` cho kết quả chính xác.
Kết quả có thể vượt 8·10^17 (khi n = k = 10^6): trong C phải dùng `long long`, còn Python không giới
hạn số nguyên. k âm không cần xử lý riêng.
''',
         tests=[dict(stdin="1 2\n", stdout="3\n"),
                dict(stdin="3 0\n", stdout="14\n"),
                dict(stdin="2 5\n", stdout="20\n"),
                dict(stdin="10 -3\n", stdout="220\n"),
                dict(stdin="5 -10\n", stdout="-95\n"),
                dict(stdin="1000000 1000000\n", stdout="833334333333500000\n"),
                dict(stdin="1 -1000000\n", stdout="-999999\n")]),
    dict(id="lr-029", num=29, part="I", topic="cond", level=2, mode="stdin",
         title="Tam giác",
         statement=r'''
Cho độ dài ba cạnh của một tam giác (dữ liệu bảo đảm là tam giác hợp lệ). Hãy cho biết tam giác đó là
tam giác vuông, tam giác nhọn hay tam giác tù.

**Input:** một dòng chứa ba số nguyên dương là độ dài ba cạnh (không theo thứ tự nào), mỗi số không quá
10^9, cách nhau một dấu cách.

**Output:** `0` nếu tam giác vuông, `1` nếu tam giác nhọn, `2` nếu tam giác tù.
''',
         samples=1,
         starter=r'''
# Đọc ba cạnh, tìm cạnh lớn nhất
# So sánh bình phương cạnh lớn nhất với tổng bình phương hai cạnh còn lại
''',
         solution=r'''
a, b, c = map(int, input().split())
lon = max(a, b, c)
hai_canh = a * a + b * b + c * c - lon * lon   # tổng bình phương hai cạnh còn lại
if lon * lon == hai_canh:
    print(0)        # vuông
elif lon * lon < hai_canh:
    print(1)        # nhọn
else:
    print(2)        # tù
''',
         hints=["3, 4, 5: 5² = 25 = 3² + 4² nên tam giác vuông, in 0.",
                "Góc lớn nhất nằm đối diện cạnh lớn nhất. Gọi cạnh lớn nhất là c: c² = a² + b² thì vuông, c² < a² + b² thì nhọn, c² > a² + b² thì tù.",
                "Cạnh lớn nhất có thể đứng ở vị trí bất kỳ trong input, nên phải tìm `max` trước. Tính bằng số nguyên (`a * a`), đừng dùng căn bậc hai hay số thực để so sánh bằng."],
         explain=r'''
Theo định lý cosin, góc đối diện cạnh lớn nhất là góc vuông, nhọn hay tù tùy theo `c²` bằng, nhỏ hơn hay
lớn hơn `a² + b²`; góc lớn nhất quyết định loại tam giác. Tổng bình phương hai cạnh còn lại tính gọn
bằng "tổng ba bình phương trừ bình phương cạnh lớn nhất". Với cạnh tới 10^9, bình phương cỡ 10^18:
Python tính chính xác, còn C cần `long long`. So sánh bằng số nguyên là tuyệt đối chính xác; dùng
`math.sqrt` hay số thực sẽ có sai số làm phép `==` sai.
''',
         tests=[dict(stdin="3 4 5\n", stdout="0\n"),
                dict(stdin="5 3 4\n", stdout="0\n"),
                dict(stdin="2 2 2\n", stdout="1\n"),
                dict(stdin="2 3 4\n", stdout="2\n"),
                dict(stdin="1000000000 1000000000 1000000000\n", stdout="1\n"),
                dict(stdin="5 12 13\n", stdout="0\n"),
                dict(stdin="6 7 8\n", stdout="1\n"),
                dict(stdin="300000000 400000000 500000000\n", stdout="0\n"),
                dict(stdin="1 999999999 999999999\n", stdout="1\n"),
                dict(stdin="500000000 600000000 1000000000\n", stdout="2\n")]),
    dict(id="lr-030", num=30, part="I", topic="expr", level=1, mode="stdin",
         title="Tổ hợp",
         statement=r'''
Cho số nguyên dương `n`. Hãy tính số tổ hợp chập 3 của `n`:

`C(n, 3) = n·(n − 1)·(n − 2) / 6`

**Input:** một dòng chứa số nguyên `n` (1 ≤ n ≤ 10^6).

**Output:** một số nguyên là giá trị `C(n, 3)`.
''',
         samples=1,
         starter=r'''
# Đọc n
# Tính n*(n-1)*(n-2) rồi chia nguyên cho 6
''',
         solution=r'''
n = int(input())
# Tích ba số nguyên liên tiếp luôn chia hết cho 6 nên dùng // cho kết quả nguyên
print(n * (n - 1) * (n - 2) // 6)
''',
         hints=["n = 6: 6 · 5 · 4 / 6 = 120 / 6 = 20.",
                "Dùng phép chia nguyên `//`: phép `/` cho số thực nên sẽ in `20.0` thay vì `20`.",
                "Nhân hết rồi mới chia: trong ba số liên tiếp luôn có một số chẵn và một số chia hết cho 3, nên tích chia hết cho 6. Với n = 1 hoặc 2 công thức cho 0."],
         explain=r'''
`n(n−1)(n−2)` là tích ba số nguyên liên tiếp nên chia hết cho 6, phép `//` cho đúng kết quả. Nếu chia
trước, ví dụ `n // 6 * (n - 1) * (n - 2)`, sẽ mất phần dư và sai. Với n = 10^6 tích cỡ 10^18 (C cần
`long long`); dùng `/` còn có nguy cơ sai số làm tròn của số thực ở những số lớn như vậy. n = 1, 2 cho 0,
đúng ý nghĩa "không chọn được 3 phần tử".
''',
         tests=[dict(stdin="6\n", stdout="20\n"),
                dict(stdin="3\n", stdout="1\n"),
                dict(stdin="1\n", stdout="0\n"),
                dict(stdin="2\n", stdout="0\n"),
                dict(stdin="4\n", stdout="4\n"),
                dict(stdin="10\n", stdout="120\n"),
                dict(stdin="1000000\n", stdout="166666166667000000\n")]),
    dict(id="lr-031", num=31, part="I", topic="expr", level=1, mode="stdin",
         title="Tổng số",
         statement=r'''
Cho số nguyên dương `n`. Hãy tính tổng các số nguyên liên tiếp từ 1 đến n: `1 + 2 + ... + n`.

**Input:** một dòng chứa số nguyên `n` (1 ≤ n ≤ 10^9).

**Output:** một số nguyên là tổng cần tính.
''',
         samples=1,
         starter=r'''
# Đọc n
# n có thể tới 10^9: dùng công thức tổng thay vì cộng từng số
''',
         solution=r'''
n = int(input())
print(n * (n + 1) // 2)
''',
         hints=["n = 3: 1 + 2 + 3 = 6.",
                "Vòng lặp 10^9 lần trong Python mất rất nhiều thời gian; hãy tìm công thức.",
                "Ghép số đầu với số cuối: 1 + n, 2 + (n − 1), ... mỗi cặp có tổng n + 1 và có n/2 cặp, nên tổng là `n(n + 1)/2`. Dùng `//` để in ra số nguyên."],
         explain=r'''
Công thức Gauss `n(n+1)/2` cho kết quả ngay; `n(n+1)` là tích hai số liên tiếp nên luôn chẵn và `//`
chính xác. Với n = 10^9 kết quả xấp xỉ 5·10^17, trong C cần `long long` (và phải tính `n * (n + 1)`
bằng kiểu `long long` trước khi chia). Dùng `/` sẽ in ra dạng số thực như `6.0`, sai định dạng.
''',
         tests=[dict(stdin="3\n", stdout="6\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="3\n"),
                dict(stdin="10\n", stdout="55\n"),
                dict(stdin="100\n", stdout="5050\n"),
                dict(stdin="1000000000\n", stdout="500000000500000000\n")]),
    dict(id="lr-032", num=32, part="I", topic="loop", level=1, mode="stdin",
         title="Chuỗi thần kỳ",
         statement=r'''
Cho một chuỗi `s`. Hãy in các tiền tố của `s` theo mẫu: lần lượt in tiền tố độ dài 1, 2, ..., cho tới cả
chuỗi; sau đó in ngược lại từ cả chuỗi về tiền tố độ dài 1. Mỗi tiền tố in trên một dòng, vì vậy chuỗi
đầy đủ xuất hiện hai lần liền nhau ở giữa. (Tiền tố độ dài k là k ký tự đầu tiên của chuỗi.)

**Input:** một dòng chứa chuỗi `s` gồm các chữ cái, không có dấu cách (độ dài từ 1 đến 100).

**Output:** `2 × len(s)` dòng theo mẫu trên.
''',
         samples=1,
         starter=r'''
# Đọc chuỗi s
# Vòng lặp thứ nhất in s[:1], s[:2], ..., s[:len(s)]; vòng lặp thứ hai in theo chiều ngược lại
''',
         solution=r'''
s = input().strip()
n = len(s)
for k in range(1, n + 1):       # độ dài tăng dần 1, 2, ..., n
    print(s[:k])
for k in range(n, 0, -1):       # độ dài giảm dần n, n - 1, ..., 1
    print(s[:k])
''',
         hints=["Với `string`: `s`, `st`, `str`, `stri`, `strin`, `string`, rồi `string`, `strin`, `stri`, `str`, `st`, `s` (12 dòng).",
                "Tiền tố độ dài k là lát cắt `s[:k]`.",
                "Dùng hai vòng lặp: k tăng từ 1 đến n bằng `range(1, n + 1)`, rồi k giảm từ n về 1 bằng `range(n, 0, -1)`."],
         explain=r'''
Lát cắt `s[:k]` lấy k ký tự đầu, nên bài chỉ còn là điều khiển biến k chạy lên rồi chạy xuống. Chuỗi đầy
đủ được in **hai lần** liền nhau (cuối vòng thứ nhất và đầu vòng thứ hai), đúng như mẫu của sách.
Trong C phải in từng ký tự bằng hai vòng lặp lồng nhau; Python làm gọn bằng lát cắt. Lỗi hay gặp là dùng
`range(1, n)`, làm mất dòng chứa chuỗi đầy đủ.
''',
         tests=[dict(stdin="string\n", stdout="s\nst\nstr\nstri\nstrin\nstring\nstring\nstrin\nstri\nstr\nst\ns\n"),
                dict(stdin="a\n", stdout="a\na\n"),
                dict(stdin="ab\n", stdout="a\nab\nab\na\n"),
                dict(stdin="xyz\n", stdout="x\nxy\nxyz\nxyz\nxy\nx\n"),
                dict(stdin="codefun\n", stdout="c\nco\ncod\ncode\ncodef\ncodefu\ncodefun\ncodefun\ncodefu\ncodef\ncode\ncod\nco\nc\n")]),
    dict(id="lr-033", num=33, part="I", topic="expr", level=1, mode="stdin",
         title="Phép chia",
         statement=r'''
Cho hai số nguyên dương `n` và `k`. Gọi `q` và `r` là thương và số dư khi chia `n` cho `k`, tức
`n = q·k + r` với 0 ≤ r < k. Hãy in ra `q + r`.

**Input:** một dòng chứa hai số nguyên `n`, `k` (1 ≤ n, k ≤ 10^9).

**Output:** một số nguyên là giá trị `q + r`.
''',
         samples=1,
         starter=r'''
# Đọc n, k
# Tính thương q và số dư r rồi in q + r
''',
         solution=r'''
n, k = map(int, input().split())
q = n // k      # thương
r = n % k       # số dư
print(q + r)
''',
         hints=["5 chia 3 được thương 1, dư 2, nên in 1 + 2 = 3.",
                "Python có sẵn hai phép: `n // k` là thương nguyên, `n % k` là số dư.",
                "Dùng `//` chứ không phải `/`: `5 / 3` là 1.666..., không phải thương nguyên. Khi n < k thì thương bằng 0 và số dư chính là n."],
         explain=r'''
`//` và `%` cho đúng thương và số dư với số dương (cũng có `divmod(n, k)` trả về cả hai cùng lúc).
Với n, k dương, phép chia nguyên của Python và C cho cùng kết quả; khác biệt chỉ xuất hiện với số âm
(Python làm tròn xuống, C làm tròn về 0). Có thể tự kiểm tra: `q * k + r` phải bằng n.
''',
         tests=[dict(stdin="5 3\n", stdout="3\n"),
                dict(stdin="10 2\n", stdout="5\n"),
                dict(stdin="3 5\n", stdout="3\n"),
                dict(stdin="7 7\n", stdout="1\n"),
                dict(stdin="1000000000 1\n", stdout="1000000000\n"),
                dict(stdin="1000000000 999999999\n", stdout="2\n"),
                dict(stdin="17 4\n", stdout="5\n")]),
    dict(id="lr-034", num=34, part="I", topic="expr", level=1, mode="stdin",
         title="Phép tính #2",
         statement=r'''
Cho bốn số nguyên `a`, `b`, `c`, `d`. Hãy tính giá trị `(a − b)·(c + d)`.

**Input:** một dòng chứa bốn số nguyên `a`, `b`, `c`, `d` cách nhau một dấu cách, mỗi số nằm trong đoạn [0, 100].

**Output:** một số nguyên là giá trị biểu thức.
''',
         samples=1,
         starter=r'''
# Đọc bốn số a, b, c, d trên một dòng
# In (a - b) * (c + d)
''',
         solution=r'''
a, b, c, d = map(int, input().split())
print((a - b) * (c + d))
''',
         hints=["`4 5 6 7`: (4 − 5) · (6 + 7) = −1 · 13 = −13.",
                "Đọc bốn số bằng `a, b, c, d = map(int, input().split())` (số biến bên trái phải bằng số giá trị trên dòng).",
                "Giữ đủ hai cặp ngoặc; kết quả âm khi a < b."],
         explain=r'''
Phần INPUT trong sách in nhầm là "ba số nguyên a, b, c, d", thực tế có bốn số; lệnh gán
`a, b, c, d = ...` sẽ báo lỗi `ValueError` nếu dòng input không có đúng bốn giá trị. Thiếu ngoặc, ví dụ
`a - b * c + d`, cho kết quả khác hẳn vì thứ tự ưu tiên của phép nhân. Mọi số nằm trong [0, 100] nên
kết quả nằm trong khoảng ±20000.
''',
         tests=[dict(stdin="4 5 6 7\n", stdout="-13\n"),
                dict(stdin="0 0 0 0\n", stdout="0\n"),
                dict(stdin="100 0 100 100\n", stdout="20000\n"),
                dict(stdin="0 100 100 100\n", stdout="-20000\n"),
                dict(stdin="10 3 2 5\n", stdout="49\n"),
                dict(stdin="7 7 50 50\n", stdout="0\n")]),
    dict(id="lr-035", num=35, part="I", topic="expr", level=2, mode="stdin",
         title="Số dư #1",
         statement=r'''
Cho năm số nguyên `a`, `b`, `c`, `d`, `mod`. Hãy in ra số dư khi chia tích `a·b·c·d` cho `mod`, theo
**quy ước của ngôn ngữ C** (sách gốc viết cho C): số dư cùng dấu với số bị chia và có trị tuyệt đối nhỏ
hơn |mod|. Chẳng hạn theo C thì `-7 % 3` bằng `-1` (Python cho `2`), còn `7 % -3` bằng `1`.

**Input:** một dòng chứa năm số nguyên `a`, `b`, `c`, `d`, `mod`, mỗi số nằm trong đoạn [−100, 100], `mod ≠ 0`.

**Output:** một số nguyên là số dư cần tìm.
''',
         samples=1,
         starter=r'''
# Đọc 5 số, tính tích x = a*b*c*d
# Lấy số dư của |x| cho |mod|, rồi gắn dấu của x (quy ước của C)
''',
         solution=r'''
a, b, c, d, m = map(int, input().split())
x = a * b * c * d
du = abs(x) % abs(m)    # phần dư khi chia hai trị tuyệt đối
if x < 0:
    du = -du            # theo C, số dư cùng dấu với số bị chia
print(du)
''',
         hints=["Ví dụ: 2·5·10·3 = 300 = 13·23 + 1 nên số dư là 1.",
                "Với số không âm, `%` của Python và C giống nhau. Khác biệt chỉ xuất hiện khi có số âm: C cho số dư cùng dấu với **số bị chia**, Python cho số dư cùng dấu với **số chia**.",
                "Cách làm theo C: lấy `abs(x) % abs(m)`, nếu x âm thì đổi dấu kết quả. Thử: x = −300, m = 13 → 300 % 13 = 1 → đáp án −1 (còn `-300 % 13` của Python cho 12)."],
         explain=r'''
Trong C, `x % m = x − (x / m)·m` với `x / m` làm tròn **về 0**, nên số dư mang dấu của x; Python làm tròn
**xuống** nên `-300 % 13` cho 12. Lấy dư trên trị tuyệt đối rồi gắn dấu của x tái tạo đúng quy ước C
(dấu của mod không ảnh hưởng kết quả). Python còn có `math.fmod(x, m)` theo đúng quy ước C nhưng trả về
số thực, phải đổi lại bằng `int(...)`. Tích lớn nhất là 100^4 = 10^8 nên C dùng `int` vẫn đủ.
''',
         tests=[dict(stdin="2 5 10 3 13\n", stdout="1\n"),
                dict(stdin="-2 5 10 3 13\n", stdout="-1\n"),
                dict(stdin="2 5 10 3 -13\n", stdout="1\n"),
                dict(stdin="-2 5 10 3 -13\n", stdout="-1\n"),
                dict(stdin="100 100 100 100 7\n", stdout="2\n"),
                dict(stdin="0 5 5 5 9\n", stdout="0\n"),
                dict(stdin="-1 1 1 1 1\n", stdout="0\n"),
                dict(stdin="-100 100 -100 -100 99\n", stdout="-1\n")]),
    dict(id="lr-036", num=36, part="I", topic="expr", level=2, mode="stdin",
         title="Số dư #2",
         statement=r'''
Cho năm số nguyên `a`, `b`, `c`, `d`, `mod`. Hãy in ra số dư khi chia `(a + b)·(c + d)` cho `mod`, theo
quy ước của C như bài *Số dư #1*: số dư cùng dấu với số bị chia và có trị tuyệt đối nhỏ hơn |mod|.

**Input:** một dòng chứa năm số nguyên `a`, `b`, `c`, `d`, `mod`, mỗi số nằm trong đoạn [−100, 100], `mod ≠ 0`.

**Output:** một số nguyên là số dư cần tìm.
''',
         samples=1,
         starter=r'''
# Đọc 5 số, tính x = (a + b) * (c + d)
# Lấy dư theo quy ước của C: abs(x) % abs(mod), rồi gắn dấu của x
''',
         solution=r'''
a, b, c, d, m = map(int, input().split())
x = (a + b) * (c + d)
du = abs(x) % abs(m)    # phần dư khi chia hai trị tuyệt đối
if x < 0:
    du = -du            # theo C, số dư cùng dấu với số bị chia
print(du)
''',
         hints=["`2 5 10 3 13`: (2 + 5)·(10 + 3) = 7 · 13 = 91, chia hết cho 13 nên in 0.",
                "Tính x = (a + b)·(c + d) với đủ hai cặp ngoặc, rồi lấy dư theo quy ước của C như bài trước.",
                "Thử với x âm: `-20 5 10 3 7` cho x = (−15)·13 = −195; 195 = 7·27 + 6 nên đáp án là −6 (phép `%` của Python sẽ cho 1)."],
         explain=r'''
Bài giống *Số dư #1*, chỉ khác biểu thức: cần ngoặc đầy đủ `(a + b) * (c + d)`, vì `a + b * c + d` là
phép tính khác. Phần lấy dư theo C (`abs(x) % abs(m)` rồi gắn dấu của x) là chỗ dễ sai: dùng thẳng
`x % m` của Python chỉ đúng khi x và m cùng không âm. Khi x chia hết cho mod, kết quả là 0 bất kể dấu.
Nếu cần dùng nhiều lần, nên viết riêng một hàm `du_kieu_c(x, m)` cho phép lấy dư này.
''',
         tests=[dict(stdin="2 5 10 3 13\n", stdout="0\n"),
                dict(stdin="-20 5 10 3 7\n", stdout="-6\n"),
                dict(stdin="2 5 10 3 -4\n", stdout="3\n"),
                dict(stdin="-100 -100 -100 -100 3\n", stdout="1\n"),
                dict(stdin="100 100 -100 0 -7\n", stdout="-1\n"),
                dict(stdin="0 0 5 5 9\n", stdout="0\n"),
                dict(stdin="-1 0 1 0 1\n", stdout="0\n")]),
]

PROBLEMS += [
    dict(id="lr-037", num=37, part="I", topic="io", level=1, mode="stdin",
         title="Cộng trừ nhân chia",
         statement=r'''
Cho hai số thực `a` và `b`. Hãy in ra tổng `a + b`, hiệu `a − b`, tích `a·b` và thương `a / b`.

**Input:** một dòng chứa hai số thực `a`, `b` cách nhau một dấu cách, mỗi số nằm trong đoạn [−100, 100], `b ≠ 0`.

**Output:** bốn dòng lần lượt là tổng, hiệu, tích, thương; mỗi số làm tròn đến 2 chữ số sau dấu chấm thập phân.
''',
         samples=1,
         starter=r'''
# Đọc hai số thực a, b
# In tổng, hiệu, tích, thương, mỗi số một dòng với 2 chữ số thập phân
''',
         solution=r'''
a, b = map(float, input().split())
print(f"{a + b:.2f}")
print(f"{a - b:.2f}")
print(f"{a * b:.2f}")
print(f"{a / b:.2f}")
''',
         hints=["`7 4`: 7 + 4 = 11, 7 − 4 = 3, 7 · 4 = 28, 7 / 4 = 1.75; in mỗi số với đúng 2 chữ số thập phân: `11.00`, `3.00`, `28.00`, `1.75`.",
                "Input là số thực nên đọc bằng `map(float, input().split())`; dùng `int` sẽ lỗi khi gặp `2.5`.",
                'In bằng f-string `f"{x:.2f}"`: vừa làm tròn vừa thêm số 0 cho đủ 2 chữ số. `round(x, 2)` thì không đủ, vì `print(round(11.0, 2))` vẫn in `11.0`.'],
         explain=r'''
Định dạng `:.2f` tương đương `printf("%.2f")` của C. `round` chỉ làm tròn giá trị chứ không quy định số
chữ số khi in, nên `print(round(11.0, 2))` in `11.0` chứ không phải `11.00`. Phép `/` của Python luôn là
chia số thực, kể cả khi hai số nhập vào đều nguyên như `7 4`. Kết quả như `3.3 / 1.1 = 2.9999999999999996`
vẫn được làm tròn thành `3.00` nhờ định dạng.
''',
         tests=[dict(stdin="7 4\n", stdout="11.00\n3.00\n28.00\n1.75\n"),
                dict(stdin="1 3\n", stdout="4.00\n-2.00\n3.00\n0.33\n"),
                dict(stdin="-2.5 0.5\n", stdout="-2.00\n-3.00\n-1.25\n-5.00\n"),
                dict(stdin="100 -100\n", stdout="0.00\n200.00\n-10000.00\n-1.00\n"),
                dict(stdin="3.3 1.1\n", stdout="4.40\n2.20\n3.63\n3.00\n"),
                dict(stdin="0 7\n", stdout="7.00\n-7.00\n0.00\n0.00\n"),
                dict(stdin="-7.2 -2.4\n", stdout="-9.60\n-4.80\n17.28\n3.00\n")]),
    dict(id="lr-038", num=38, part="I", topic="io", level=1, mode="stdin",
         title="Tổng lập phương",
         statement=r'''
Cho hai số thực `a` và `b`. Hãy tính tổng lập phương `a³ + b³`.

**Input:** một dòng chứa hai số thực `a`, `b` cách nhau một dấu cách, mỗi số nằm trong đoạn [−100, 100].

**Output:** giá trị `a³ + b³`, làm tròn đến 2 chữ số sau dấu chấm thập phân.
''',
         samples=1,
         starter=r'''
# Đọc hai số thực a, b
# In a mũ 3 cộng b mũ 3 với 2 chữ số thập phân
''',
         solution=r'''
a, b = map(float, input().split())
print(f"{a ** 3 + b ** 3:.2f}")
''',
         hints=["`4.5 3.2`: 4.5³ = 91.125, 3.2³ = 32.768, tổng 123.893 → in `123.89`.",
                "Lập phương viết `a ** 3` hoặc `a * a * a`. Đừng dùng `a ^ 3`: đó là phép XOR, và với số thực sẽ báo lỗi.",
                'In bằng `f"{x:.2f}"` để có đúng 2 chữ số thập phân, kể cả khi kết quả là số tròn như `0.00`.'],
         explain=r'''
Đọc bằng `float` vì input có thể có phần thập phân. `a ** 3` giữ đúng dấu: số âm lập phương vẫn âm, nên
`-2 2` cho 0. Định dạng `:.2f` làm tròn đến 2 chữ số và luôn in đủ 2 chữ số sau dấu chấm, giống
`printf("%.2f")` trong C. Kết quả lớn nhất là 2·100³ = 2000000, in ra `2000000.00`.
''',
         tests=[dict(stdin="4.5 3.2\n", stdout="123.89\n"),
                dict(stdin="0 0\n", stdout="0.00\n"),
                dict(stdin="-2 2\n", stdout="0.00\n"),
                dict(stdin="100 100\n", stdout="2000000.00\n"),
                dict(stdin="1.1 2.2\n", stdout="11.98\n"),
                dict(stdin="-3.5 1.25\n", stdout="-40.92\n"),
                dict(stdin="-100 0.3\n", stdout="-999999.97\n")]),
    dict(id="lr-039", num=39, part="I", topic="expr", level=1, mode="stdin",
         title="Lũy thừa",
         statement=r'''
Cho hai số nguyên dương `x` và `y`. Hãy tính `x^y` (x lũy thừa y).

**Input:** một dòng chứa hai số nguyên dương `x`, `y` (bảo đảm x^y ≤ 10^9).

**Output:** một số nguyên là giá trị `x^y`.
''',
         samples=1,
         starter=r'''
# Đọc x, y
# In x lũy thừa y (kết quả phải là số nguyên)
''',
         solution=r'''
x, y = map(int, input().split())
print(x ** y)
''',
         hints=["5^6 = 5·5·5·5·5·5 = 15625.",
                "Python có phép lũy thừa `x ** y`, với số nguyên cho kết quả chính xác. Đừng viết `x ^ y` (phép XOR).",
                "Nếu tự cài bằng vòng lặp: `kq = 1` rồi nhân `kq *= x` đúng y lần. Tránh `math.pow` vì nó trả về số thực (in ra `15625.0`)."],
         explain=r'''
`x ** y` với hai số nguyên cho kết quả nguyên chính xác. Trong C, hàm `pow` trả về `double`, phải ép kiểu
và trên một số trình biên dịch có thể bị lệch do làm tròn (ví dụ ra 24.999... thay vì 25), vì vậy lời giải
C thường tự nhân trong vòng lặp. `math.pow` của Python cũng trả về số thực nên in ra dạng `15625.0`.
Khi x = 1 thì kết quả luôn là 1, dù y lớn đến đâu.
''',
         tests=[dict(stdin="5 6\n", stdout="15625\n"),
                dict(stdin="2 10\n", stdout="1024\n"),
                dict(stdin="1 100\n", stdout="1\n"),
                dict(stdin="10 9\n", stdout="1000000000\n"),
                dict(stdin="31622 2\n", stdout="999950884\n"),
                dict(stdin="3 1\n", stdout="3\n"),
                dict(stdin="2 29\n", stdout="536870912\n")]),
    dict(id="lr-040", num=40, part="I", topic="io", level=1, mode="stdin",
         title="Bình phương thiếu",
         statement=r'''
Cho hai số thực `a` và `b`. Hãy tính "bình phương thiếu" của tổng a và b, tức là giá trị `a² + a·b + b²`.

**Input:** một dòng chứa hai số thực `a`, `b` cách nhau một dấu cách, mỗi số nằm trong đoạn [−100, 100].

**Output:** giá trị `a² + a·b + b²`, làm tròn đến 2 chữ số sau dấu chấm thập phân.
''',
         samples=1,
         starter=r'''
# Đọc hai số thực a, b
# In a*a + a*b + b*b với 2 chữ số thập phân
''',
         solution=r'''
a, b = map(float, input().split())
print(f"{a * a + a * b + b * b:.2f}")
''',
         hints=["`4.5 3.2`: 20.25 + 14.4 + 10.24 = 44.89.",
                "Khác với bình phương đủ `(a + b)² = a² + 2ab + b²`, bình phương thiếu chỉ có **một** lần `ab`.",
                "Đọc hai số bằng `float`, tính biểu thức và in với định dạng `:.2f`."],
         explain=r'''
Biểu thức `a² + ab + b²` xuất hiện trong hằng đẳng thức `a³ − b³ = (a − b)(a² + ab + b²)`. Giá trị này
luôn không âm (vì bằng `(a + b/2)² + 3b²/4`), nên không cần lo kết quả âm. Phép tính số thực có sai số
nhỏ, ví dụ `0.1 0.2` cho 0.07000000000000001, nhưng định dạng `:.2f` vẫn in đúng `0.07`.
''',
         tests=[dict(stdin="4.5 3.2\n", stdout="44.89\n"),
                dict(stdin="0 0\n", stdout="0.00\n"),
                dict(stdin="1 -1\n", stdout="1.00\n"),
                dict(stdin="-100 -100\n", stdout="30000.00\n"),
                dict(stdin="2.5 -1.5\n", stdout="4.75\n"),
                dict(stdin="0.1 0.2\n", stdout="0.07\n"),
                dict(stdin="3.3 -7.7\n", stdout="44.77\n")]),
    dict(id="lr-041", num=41, part="I", topic="expr", level=1, mode="stdin",
         title="Căn bậc hai",
         statement=r'''
Cho số nguyên không âm `n`. Hãy in ra căn bậc hai của `n`.

**Input:** một dòng chứa số nguyên `n` (0 ≤ n ≤ 10^9).

**Output:** √n làm tròn đến 2 chữ số sau dấu chấm thập phân.
''',
         samples=1,
         starter=r'''
# Đọc n
# Tính căn bậc hai (math.sqrt) và in với 2 chữ số thập phân
''',
         solution=r'''
import math

n = int(input())
print(f"{math.sqrt(n):.2f}")
''',
         hints=["√8 ≈ 2.828427, làm tròn 2 chữ số thập phân thành `2.83`.",
                "Dùng `math.sqrt(n)` (nhớ `import math`) hoặc `n ** 0.5`.",
                'In bằng `f"{x:.2f}"`: với số chính phương như 16 phải in `4.00`, không phải `4` hay `4.0`.'],
         explain=r'''
`math.sqrt` trả về số thực; định dạng `:.2f` lo việc làm tròn và in đủ 2 chữ số. Không có trường hợp
"nằm giữa" khó làm tròn: nếu √n là số hữu tỉ thì nó phải là số nguyên. Lỗi hay gặp là dùng `round(x, 2)`,
khi đó n = 16 in ra `4.0` thay vì `4.00`. `math.isqrt(n)` chỉ cho phần nguyên của căn nên không dùng
được ở bài này.
''',
         tests=[dict(stdin="8\n", stdout="2.83\n"),
                dict(stdin="0\n", stdout="0.00\n"),
                dict(stdin="1\n", stdout="1.00\n"),
                dict(stdin="1000000000\n", stdout="31622.78\n"),
                dict(stdin="2\n", stdout="1.41\n"),
                dict(stdin="99\n", stdout="9.95\n"),
                dict(stdin="16\n", stdout="4.00\n")]),
    dict(id="lr-042", num=42, part="I", topic="expr", level=1, mode="stdin",
         title="Tính #1",
         statement=r'''
Cho ba số nguyên `a`, `b`, `c`. Hãy tính `a³ − b² + c`.

**Input:** một dòng chứa ba số nguyên `a`, `b`, `c` cách nhau một dấu cách, mỗi số nằm trong đoạn [−1000, 1000].

**Output:** một số nguyên là giá trị biểu thức.
''',
         samples=1,
         starter=r'''
# Đọc a, b, c
# In a mũ 3 trừ b mũ 2 cộng c
''',
         solution=r'''
a, b, c = map(int, input().split())
print(a ** 3 - b ** 2 + c)
''',
         hints=["`10 45 50`: 1000 − 2025 + 50 = −975.",
                "Lũy thừa trong Python là `**` (không phải `^`). Với biến b âm, `b ** 2` vẫn dương: b = −5 thì `b ** 2` = 25.",
                "Cẩn thận khi viết số âm trực tiếp trong code: `-5 ** 2` là −25 vì `**` được tính trước dấu trừ; phải viết `(-5) ** 2`."],
         explain=r'''
`a ** 3` giữ dấu của a, còn `b ** 2` luôn không âm nên `- b ** 2` luôn làm giảm kết quả. Với |a| ≤ 1000,
`a³` tới ±10^9: vẫn vừa kiểu `int` 32 bit của C (khoảng ±2.1·10^9) nhưng khá sát; Python không phải lo.
Lỗi phổ biến là viết `a^3` theo thói quen toán học: Python hiểu là XOR bit và cho kết quả sai mà không
báo lỗi.
''',
         tests=[dict(stdin="10 45 50\n", stdout="-975\n"),
                dict(stdin="0 0 0\n", stdout="0\n"),
                dict(stdin="-1000 1000 -1000\n", stdout="-1001001000\n"),
                dict(stdin="1000 -1000 1000\n", stdout="999001000\n"),
                dict(stdin="-2 3 4\n", stdout="-13\n"),
                dict(stdin="5 -5 5\n", stdout="105\n")]),
    dict(id="lr-043", num=43, part="I", topic="expr", level=2, mode="stdin",
         title="Tính #2",
         statement=r'''
Cho hai số nguyên `a` và `b` khác 0. Hãy tính giá trị biểu thức

`[(a + b)·(a − b)] / [(a·b)·(a / b)]`

trong đó mọi phép chia đều là **chia số thực**.

**Input:** một dòng chứa hai số nguyên `a`, `b` cách nhau một dấu cách, mỗi số nằm trong đoạn
[−1000, 1000], `a ≠ 0`, `b ≠ 0`.

**Output:** giá trị biểu thức, làm tròn đến 2 chữ số sau dấu chấm thập phân.
''',
         samples=1,
         starter=r'''
# Đọc a, b
# Tính tử số, mẫu số (dùng phép chia số thực) rồi in thương với 2 chữ số thập phân
''',
         solution=r'''
a, b = map(int, input().split())
tu = (a + b) * (a - b)
mau = (a * b) * (a / b)     # a / b là phép chia số thực trong Python
print(f"{tu / mau:.2f}")
''',
         hints=["`10 45`: tử số = 55 · (−35) = −1925; mẫu số = 450 · (10/45) = 100; −1925 / 100 = −19.25.",
                "Tính riêng tử số và mẫu số rồi chia. Phép `/` của Python luôn cho số thực, đúng yêu cầu của đề.",
                "Có thể rút gọn: mẫu số `(a·b)·(a/b) = a²`, nên giá trị bằng `(a² − b²) / a²`. Hai cách cho cùng đáp án sau khi làm tròn."],
         explain=r'''
Trong C, nếu a, b khai báo `int` thì `a / b` là chia nguyên: với ví dụ `10 / 45 = 0`, mẫu số bằng 0 và
chương trình lỗi; vì thế phải hiểu đề là chia số thực (C cần viết `(double)a / b`). Python dùng `/` là
chia thực nên viết thẳng như công thức. Vì `(a·b)·(a/b) = a²` luôn dương, mẫu số không bao giờ bằng 0
khi a ≠ 0. Khi `|a| = |b|`, tử số bằng 0 và kết quả là `0.00`.
''',
         tests=[dict(stdin="10 45\n", stdout="-19.25\n"),
                dict(stdin="3 3\n", stdout="0.00\n"),
                dict(stdin="-3 3\n", stdout="0.00\n"),
                dict(stdin="1 1000\n", stdout="-999999.00\n"),
                dict(stdin="1000 1\n", stdout="1.00\n"),
                dict(stdin="7 -2\n", stdout="0.92\n"),
                dict(stdin="-6 4\n", stdout="0.56\n")]),
    dict(id="lr-044", num=44, part="I", topic="expr", level=1, mode="stdin",
         title="Tính #3",
         statement=r'''
Cho bốn số nguyên `a`, `b`, `c`, `d`. Hãy tính `(a + b)·(b + c)·(c + d)·(d + a)`.

**Input:** một dòng chứa bốn số nguyên cách nhau một dấu cách, mỗi số nằm trong đoạn [−100, 100].

**Output:** một số nguyên là giá trị biểu thức.
''',
         samples=1,
         starter=r'''
# Đọc a, b, c, d
# In tích của bốn tổng (a + b), (b + c), (c + d), (d + a)
''',
         solution=r'''
a, b, c, d = map(int, input().split())
print((a + b) * (b + c) * (c + d) * (d + a))
''',
         hints=["`10 15 20 25`: 25 · 35 · 45 · 35 = 1378125.",
                "Viết đủ bốn cặp ngoặc; để ý cặp cuối là `(d + a)` chứ không phải `(d + b)`.",
                "Kết quả có thể âm hoặc bằng 0 (ví dụ khi a = −b), không cần xử lý riêng."],
         explain=r'''
Bài chỉ cần đọc đúng bốn số và viết đúng biểu thức. Giá trị tuyệt đối lớn nhất là 200^4 = 1600000000
(khi bốn số cùng bằng 100 hoặc cùng bằng −100), vẫn vừa kiểu `int` 32 bit của C (giới hạn khoảng
2.147·10^9) nhưng khá sát; Python không có giới hạn này. Kết quả âm khi có một hoặc ba thừa số âm,
bằng 0 khi có một tổng bằng 0.
''',
         tests=[dict(stdin="10 15 20 25\n", stdout="1378125\n"),
                dict(stdin="0 0 0 0\n", stdout="0\n"),
                dict(stdin="100 100 100 100\n", stdout="1600000000\n"),
                dict(stdin="-100 -100 -100 -100\n", stdout="1600000000\n"),
                dict(stdin="1 -2 3 -4\n", stdout="-3\n"),
                dict(stdin="-100 100 -100 100\n", stdout="0\n"),
                dict(stdin="5 -7 2 9\n", stdout="1540\n")]),
    dict(id="lr-045", num=45, part="I", topic="expr", level=1, mode="stdin",
         title="Tính #4",
         statement=r'''
Cho bốn số nguyên `a`, `b`, `c`, `d`. Hãy tính `a^b + c^d` (a lũy thừa b cộng c lũy thừa d).

**Input:** một dòng chứa bốn số nguyên `a`, `b`, `c`, `d` cách nhau một dấu cách, với `b, d ≥ 0` và bảo đảm
|a^b| ≤ 10^9, |c^d| ≤ 10^9.

**Output:** một số nguyên là giá trị `a^b + c^d`.
''',
         samples=1,
         starter=r'''
# Đọc a, b, c, d
# In a lũy thừa b cộng c lũy thừa d (kết quả nguyên)
''',
         solution=r'''
a, b, c, d = map(int, input().split())
print(a ** b + c ** d)
''',
         hints=["`10 9 5 11`: 10^9 + 5^11 = 1000000000 + 48828125 = 1048828125.",
                "Dùng `**` cho lũy thừa nguyên; `math.pow` trả về số thực nên sẽ in ra `1048828125.0`.",
                "Mỗi lũy thừa tới 10^9 nên tổng tới 2·10^9, vượt kiểu `int` 32 bit của C; Python không bị tràn số. Số mũ 0 cho kết quả 1, cơ số âm với số mũ lẻ cho kết quả âm."],
         explain=r'''
`a ** b` với số nguyên và số mũ không âm cho kết quả nguyên chính xác. Trong C, tổng hai số cỡ 10^9 vượt
giới hạn `int` (khoảng 2.147·10^9) nên phải dùng `long long`, và `pow` trả về `double` nên cần ép kiểu.
Với cơ số âm, `(-2) ** 3 = -8`; khi đọc từ input thì a đã là số âm nên `a ** b` đúng, chỉ khi viết hằng
số trực tiếp trong code mới cần ngoặc: `-2 ** 2` là −4.
''',
         tests=[dict(stdin="10 9 5 11\n", stdout="1048828125\n"),
                dict(stdin="2 3 3 2\n", stdout="17\n"),
                dict(stdin="1 0 1 0\n", stdout="2\n"),
                dict(stdin="-2 3 3 2\n", stdout="1\n"),
                dict(stdin="-10 9 -10 9\n", stdout="-2000000000\n"),
                dict(stdin="10 9 10 9\n", stdout="2000000000\n"),
                dict(stdin="7 0 0 5\n", stdout="1\n")]),
]
