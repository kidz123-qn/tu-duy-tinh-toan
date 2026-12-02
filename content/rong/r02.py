# Bí kíp luyện rồng: bài 46–92 (Phần I), viết lại cho Python.
# Định dạng: content/FORMAT.md, mục "Bí kíp luyện rồng".

PROBLEMS = []

PROBLEMS += [
    dict(id="lr-046", num=46, part="I", topic="expr", level=1, mode="stdin",
         title="Tính #5",
         statement=r'''
Cho bốn số nguyên `a`, `b`, `c`, `d`. Hãy tính lũy thừa (a + b)^(c + d), tức là `a + b` nâng lên
số mũ `c + d`. Quy ước 0^0 = 1.

**Input:** một dòng gồm bốn số nguyên `a b c d` cách nhau dấu cách. Dữ liệu bảo đảm c + d ≥ 0 và
giá trị tuyệt đối của (a + b)^(c + d) không vượt quá 10^9.

**Output:** một số nguyên là giá trị (a + b)^(c + d).
''',
         samples=1,
         starter=r'''
# Đọc a, b, c, d trên một dòng
# Tính (a + b) mũ (c + d) rồi in ra
''',
         solution=r'''
a, b, c, d = map(int, input().split())
print((a + b) ** (c + d))
''',
         hints=["Với ví dụ `6 4 1 5`: a + b = 10, c + d = 6, nên kết quả là 10^6 = 1000000.",
                "Python có toán tử lũy thừa `**`; với hai số nguyên và số mũ không âm, kết quả là số nguyên chính xác.",
                "Nhớ đặt ngoặc `(a + b) ** (c + d)`: toán tử `**` được tính trước `+`, nên `a + b ** c + d` là một biểu thức khác hẳn."],
         explain=r'''
Vì đề bảo đảm `c + d ≥ 0`, số mũ không âm và `(a + b) ** (c + d)` là số nguyên chính xác, kể cả khi
cơ số âm (`(-3) ** 3 == -27`). Python quy ước `0 ** 0 == 1`, khớp với quy ước của đề.
Không nên dùng `math.pow`: hàm này trả về số thực nên sẽ in `1000000.0` thay vì `1000000`.
Trong C, sách thường dùng `pow` (trả về `double`) rồi ép kiểu; Python không cần bước đó.
''',
         tests=[dict(stdin="6 4 1 5\n", stdout="1000000\n"),
                dict(stdin="2 -5 3 0\n", stdout="-27\n"),
                dict(stdin="1 1 0 0\n", stdout="1\n"),
                dict(stdin="-3 3 2 2\n", stdout="0\n"),
                dict(stdin="5 -5 0 0\n", stdout="1\n"),
                dict(stdin="10 0 9 0\n", stdout="1000000000\n"),
                dict(stdin="-1 0 5 4\n", stdout="-1\n"),
                dict(stdin="1 2 -3 5\n", stdout="9\n")]),
    dict(id="lr-047", num=47, part="I", topic="expr", level=1, mode="stdin",
         title="Tính #6",
         statement=r'''
Cho bốn số nguyên `a`, `b`, `c`, `d`. Hãy tính giá trị biểu thức `a*b + b*c + c*d + d*a`.

**Input:** một dòng gồm bốn số nguyên `a b c d` (-10000 ≤ a, b, c, d ≤ 10000).

**Output:** một số nguyên là giá trị của biểu thức.
''',
         samples=1,
         starter=r'''
# Đọc bốn số nguyên trên một dòng
# In ra a*b + b*c + c*d + d*a
''',
         solution=r'''
a, b, c, d = map(int, input().split())
print(a * b + b * c + c * d + d * a)
''',
         hints=["Với `6 4 1 5`: 6·4 + 4·1 + 1·5 + 5·6 = 24 + 4 + 5 + 30 = 63.",
                "Đọc bốn số bằng `map(int, input().split())`, rồi viết đúng biểu thức với phép `*` và `+`.",
                "Để ý các số có thể âm; phép nhân trong Python xử lý dấu bình thường, không cần làm gì thêm."],
         explain=r'''
Chỉ cần dịch biểu thức sang Python. Giá trị lớn nhất có thể là 4 · 10^8, Python không lo tràn số
(trong C vẫn vừa kiểu `int`). Mẹo: biểu thức phân tích được thành `(a + c) * (b + d)`
vì `(a + c)(b + d) = ab + ad + cb + cd`, nên có thể tính chỉ bằng một phép nhân.
''',
         tests=[dict(stdin="6 4 1 5\n", stdout="63\n"),
                dict(stdin="0 0 0 0\n", stdout="0\n"),
                dict(stdin="-1 2 -3 4\n", stdout="-24\n"),
                dict(stdin="10000 10000 10000 10000\n", stdout="400000000\n"),
                dict(stdin="-10000 10000 -10000 10000\n", stdout="-400000000\n"),
                dict(stdin="3 -2 0 7\n", stdout="15\n")]),
    dict(id="lr-048", num=48, part="I", topic="expr", level=2, mode="stdin",
         title="Tính #7",
         statement=r'''
Cho bốn số nguyên **khác 0** `a`, `b`, `c`, `d`. Hãy tính `a % b + b % c + c % d + d % a`.

Phép chia lấy dư `%` ở đây hiểu **theo quy ước của C** (sách gốc viết cho C): số dư có **cùng dấu
với số bị chia** và có trị tuyệt đối nhỏ hơn trị tuyệt đối của số chia. Ví dụ: 7 % 3 = 1,
-7 % 3 = -1, 7 % -3 = 1, -7 % -3 = -1.

**Input:** một dòng gồm bốn số nguyên khác 0 `a b c d` (-10^9 ≤ a, b, c, d ≤ 10^9).

**Output:** một số nguyên là kết quả.
''',
         samples=1,
         starter=r'''
# Viết hàm tính số dư theo kiểu C (dấu theo số bị chia)
# Cộng bốn số dư a%b, b%c, c%d, d%a rồi in ra
''',
         solution=r'''
def du_c(x, y):
    # Số dư kiểu C: lấy dư trên trị tuyệt đối, rồi gắn dấu của số bị chia x
    r = abs(x) % abs(y)
    if x < 0:
        r = -r
    return r


a, b, c, d = map(int, input().split())
print(du_c(a, b) + du_c(b, c) + du_c(c, d) + du_c(d, a))
''',
         hints=["Với `6 4 1 5`: 6 % 4 = 2, 4 % 1 = 0, 1 % 5 = 1, 5 % 6 = 5, tổng là 8.",
                "Với số dương, `%` của Python cho đúng kết quả. Với số âm thì khác C: Python cho số dư cùng dấu với **số chia** (`-7 % 3 == 2`), còn C cho cùng dấu với **số bị chia** (`-7 % 3 == -1`).",
                "Viết hàm `du_c(x, y)`: tính `abs(x) % abs(y)` rồi đổi dấu nếu `x < 0`. Gọi hàm bốn lần và cộng lại."],
         explain=r'''
Ta luôn viết được |x| = q·|y| + r với 0 ≤ r < |y|; phép `%` của C chỉ gắn thêm dấu của `x` vào `r`,
nên hàm `du_c` cho đúng kết quả với mọi tổ hợp dấu. Cách khác: `int(math.fmod(x, y))`, vì `fmod`
cũng lấy dấu theo số bị chia (với |x| ≤ 10^9 số thực vẫn biểu diễn chính xác).
Lỗi hay gặp là dùng thẳng `%` của Python: qua được ví dụ (toàn số dương) nhưng sai khi có số âm.
Ví dụ của sách in `7`, nhưng tính đúng theo đề là 2 + 0 + 1 + 5 = 8; bộ test ở đây dùng 8.
''',
         tests=[dict(stdin="6 4 1 5\n", stdout="8\n"),
                dict(stdin="-7 3 -2 5\n", stdout="3\n"),
                dict(stdin="7 -3 7 -3\n", stdout="-4\n"),
                dict(stdin="1000000000 -999999999 1 1\n", stdout="2\n"),
                dict(stdin="-1000000000 -1000000000 -1000000000 -1000000000\n", stdout="0\n"),
                dict(stdin="10 3 4 6\n", stdout="14\n"),
                dict(stdin="-5 -3 -8 2\n", stdout="-3\n")]),
    dict(id="lr-049", num=49, part="I", topic="expr", level=1, mode="stdin",
         title="Tính #8",
         statement=r'''
Cho bốn số nguyên `a`, `b`, `c`, `d` với a ≠ 0. Hãy tính `(a + b) + (b - c) + (c * d) + (d / a)`,
trong đó `d / a` là **phép chia thực** (có phần thập phân).

**Input:** một dòng gồm bốn số nguyên `a b c d` (-1000 ≤ a, b, c, d ≤ 1000, a ≠ 0).

**Output:** kết quả, làm tròn và in đúng **2 chữ số thập phân**.
''',
         samples=1,
         starter=r'''
# Đọc a, b, c, d; tính biểu thức với d / a là chia thực
# In kết quả với 2 chữ số thập phân
''',
         solution=r'''
a, b, c, d = map(int, input().split())
kq = (a + b) + (b - c) + (c * d) + d / a   # phép / của Python luôn cho số thực
print(f"{kq:.2f}")
''',
         hints=["Với `6 4 1 5`: (6 + 4) + (4 - 1) + (1·5) + 5/6 = 10 + 3 + 5 + 0,8333... = 18,8333..., in ra `18.83`.",
                "Trong Python, `/` luôn là chia thực (`5 / 6 == 0.8333...`), còn `//` là chia lấy phần nguyên. Ở đây cần `/`.",
                "In với 2 chữ số thập phân bằng `print(f\"{kq:.2f}\")`; không dùng `round(kq, 2)` vì `round` không in đủ số 0 ở cuối (ví dụ in `4.0` thay vì `4.00`)."],
         explain=r'''
Ba ngoặc đầu là số nguyên, chỉ `d / a` là số thực; cộng lại cho số thực và định dạng `:.2f` vừa làm
tròn vừa in đủ hai chữ số. Ví dụ trong sách in `18` vì chương trình C chia hai số nguyên
(`5/6 = 0` trong C) và không in phần thập phân; nhưng đề yêu cầu làm tròn đến chữ số thập phân
thứ 2 nên ở đây dùng phép chia thực, đáp án ví dụ là `18.83`. Nếu muốn chia nguyên **kiểu C**
(cắt về phía 0) thì dùng `int(d / a)`, không dùng `d // a` (Python làm tròn xuống: `-5 // 6 == -1`).
''',
         tests=[dict(stdin="6 4 1 5\n", stdout="18.83\n"),
                dict(stdin="1 1 1 1\n", stdout="4.00\n"),
                dict(stdin="-4 2 3 -1\n", stdout="-5.75\n"),
                dict(stdin="1000 1000 1000 1000\n", stdout="1002001.00\n"),
                dict(stdin="3 0 0 1\n", stdout="3.33\n"),
                dict(stdin="-3 -3 2 7\n", stdout="0.67\n"),
                dict(stdin="7 -1000 -1000 -1000\n", stdout="998864.14\n")]),
    dict(id="lr-050", num=50, part="I", topic="expr", level=1, mode="stdin",
         title="Tính #9",
         statement=r'''
Cho bốn số nguyên `a`, `b`, `c`, `d` với b ≠ 0 và d ≠ 0. Hãy tính `((a / b) * c) / d`, trong đó các
phép `/` là **phép chia thực**.

**Input:** một dòng gồm bốn số nguyên `a b c d` (-1000 ≤ a, b, c, d ≤ 1000, b ≠ 0, d ≠ 0).

**Output:** kết quả, làm tròn và in đúng **2 chữ số thập phân**.
''',
         samples=1,
         starter=r'''
# Đọc a, b, c, d; tính ((a / b) * c) / d bằng phép chia thực
# In kết quả với 2 chữ số thập phân
''',
         solution=r'''
a, b, c, d = map(int, input().split())
kq = ((a / b) * c) / d
print(f"{kq:.2f}")
''',
         hints=["Với `6 4 1 5`: 6 / 4 = 1,5; 1,5 · 1 = 1,5; 1,5 / 5 = 0,3; in ra `0.30`.",
                "Dùng phép `/` (chia thực) của Python, giữ đúng thứ tự ngoặc của đề.",
                "In bằng `f\"{kq:.2f}\"` để luôn có đủ 2 chữ số sau dấu chấm (`0.30`, không phải `0.3`)."],
         explain=r'''
Python tính `a / b * c / d` từ trái sang phải nên viết có hay không có ngoặc đều cho cùng giá trị với
`((a / b) * c) / d`. Sách gốc để trống ô Output của ví dụ; theo đúng đề (chia thực, làm tròn 2 chữ
số) thì đáp án của `6 4 1 5` là `0.30`. Nếu chia nguyên như trong C (`6/4 = 1`, rồi `1/5 = 0`) sẽ
ra `0.00`, sai ý đề. Lưu ý: khi kết quả là số âm rất nhỏ (ví dụ -0,000001), định dạng `.2f` in ra
`-0.00` (C cũng vậy); bộ test tránh trường hợp này.
''',
         tests=[dict(stdin="6 4 1 5\n", stdout="0.30\n"),
                dict(stdin="1 3 1 1\n", stdout="0.33\n"),
                dict(stdin="-7 2 3 5\n", stdout="-2.10\n"),
                dict(stdin="1000 1 1000 1\n", stdout="1000000.00\n"),
                dict(stdin="1 1000 1 1000\n", stdout="0.00\n"),
                dict(stdin="2 3 -1000 7\n", stdout="-95.24\n"),
                dict(stdin="999 -7 13 -11\n", stdout="168.66\n")]),
    dict(id="lr-051", num=51, part="I", topic="expr", level=2, mode="stdin",
         title="Rút gọn",
         statement=r'''
Cho phân số `a/b` (b ≠ 0). Hãy rút gọn phân số về dạng tối giản `a1/b1` và in ra tử số `a1`, mẫu số `b1`.

Để đáp án là duy nhất: **mẫu số luôn dương** (nếu phân số âm thì dấu trừ đặt ở tử số), và khi
a = 0 thì in `0 1`.

**Input:** một dòng gồm hai số nguyên `a b` (-1000000 ≤ a, b ≤ 1000000, b ≠ 0).

**Output:** hai số nguyên `a1 b1` cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Tìm ước chung lớn nhất g của a và b, chia cả tử và mẫu cho g
# Nếu mẫu âm thì đổi dấu cả tử lẫn mẫu
''',
         solution=r'''
import math

a, b = map(int, input().split())
g = math.gcd(a, b)          # gcd luôn không âm; gcd(0, b) = |b|
a1 = a // g                 # g chia hết a và b nên // cho kết quả chính xác
b1 = b // g
if b1 < 0:                  # đưa dấu âm lên tử số
    a1 = -a1
    b1 = -b1
print(a1, b1)
''',
         hints=["Với `60 40`: ước chung lớn nhất của 60 và 40 là 20, nên 60/40 = 3/2, in `3 2`.",
                "Chia cả tử và mẫu cho ước chung lớn nhất `g = math.gcd(a, b)` (hoặc tự tìm bằng thuật toán Euclid: thay (x, y) bằng (y, x % y) cho tới khi y = 0).",
                "Xử lý dấu sau khi chia: nếu mẫu âm thì đổi dấu cả tử và mẫu. Thử lại với `60 -40` (phải ra `-3 2`) và `0 -7` (phải ra `0 1`)."],
         explain=r'''
Chia tử và mẫu cho ƯCLN cho ra phân số tối giản; `math.gcd` luôn trả về số không âm kể cả khi có số âm,
và `gcd(0, b) = |b|` nên trường hợp a = 0 tự động thành `0 ±1`, sau bước đổi dấu thành `0 1`.
Vì `g` chia hết `a` và `b` nên `//` không làm tròn gì (với số âm vẫn đúng). Lỗi hay gặp: quên chuẩn
hóa dấu nên in `3 -2` cho `60 -40` hoặc `-3 -2` cho `-6 -4`. Cách tự viết Euclid:
`while y: x, y = y, x % y` trên trị tuyệt đối của a và b.
''',
         tests=[dict(stdin="60 40\n", stdout="3 2\n"),
                dict(stdin="-60 40\n", stdout="-3 2\n"),
                dict(stdin="60 -40\n", stdout="-3 2\n"),
                dict(stdin="-6 -4\n", stdout="3 2\n"),
                dict(stdin="0 -7\n", stdout="0 1\n"),
                dict(stdin="7 1\n", stdout="7 1\n"),
                dict(stdin="999999 1000000\n", stdout="999999 1000000\n"),
                dict(stdin="1000000 -250000\n", stdout="-4 1\n"),
                dict(stdin="17 34\n", stdout="1 2\n")]),
    dict(id="lr-052", num=52, part="I", topic="expr", level=1, mode="stdin",
         title="Hình chữ nhật",
         statement=r'''
Cho độ dài hai cạnh của một hình chữ nhật. Hãy tính chu vi và diện tích của hình chữ nhật đó.

**Input:** một dòng gồm hai số thực là độ dài hai cạnh, mỗi số trong đoạn [0, 10000].

**Output:** chu vi và diện tích trên cùng một dòng, cách nhau một dấu cách, mỗi số làm tròn và in đúng
**2 chữ số thập phân**.
''',
         samples=1,
         starter=r'''
# Đọc hai số thực a, b
# Chu vi = 2 * (a + b), diện tích = a * b; in cả hai với 2 chữ số thập phân
''',
         solution=r'''
a, b = map(float, input().split())
chu_vi = 2 * (a + b)
dien_tich = a * b
print(f"{chu_vi:.2f} {dien_tich:.2f}")
''',
         hints=["Với `6.5 4.2`: chu vi = 2 · (6,5 + 4,2) = 21,4 và diện tích = 6,5 · 4,2 = 27,3.",
                "Đọc hai số **thực** bằng `map(float, input().split())` (dùng `int` sẽ lỗi vì có dấu chấm).",
                "In hai giá trị trong một f-string: `f\"{chu_vi:.2f} {dien_tich:.2f}\"`, để có đúng một dấu cách và đủ 2 chữ số thập phân."],
         explain=r'''
Công thức quen thuộc: chu vi `2(a + b)`, diện tích `a·b`. Định dạng `:.2f` làm tròn đến 2 chữ số và
luôn in đủ hai chữ số. Ví dụ của sách viết `21.4 27.3` (bỏ số 0 ở cuối), nhưng đề yêu cầu làm tròn đến
chữ số thập phân thứ 2 nên ở đây in thống nhất `21.40 27.30`. Lỗi hay gặp: đọc bằng `int`, hoặc
dùng `round(x, 2)` rồi in, khi đó `21.4` sẽ thiếu số 0 cuối.
''',
         tests=[dict(stdin="6.5 4.2\n", stdout="21.40 27.30\n"),
                dict(stdin="0 5\n", stdout="10.00 0.00\n"),
                dict(stdin="10000 10000\n", stdout="40000.00 100000000.00\n"),
                dict(stdin="3 4\n", stdout="14.00 12.00\n"),
                dict(stdin="1.1 2.2\n", stdout="6.60 2.42\n"),
                dict(stdin="0.33 0.77\n", stdout="2.20 0.25\n"),
                dict(stdin="123.456 78.9\n", stdout="404.71 9740.68\n")]),
    dict(id="lr-053", num=53, part="I", topic="expr", level=1, mode="stdin",
         title="Đường chéo",
         statement=r'''
Cho độ dài cạnh của một hình vuông. Hãy tính độ dài đường chéo của hình vuông đó.

**Input:** một số thực là độ dài cạnh hình vuông, trong đoạn [0, 10000].

**Output:** độ dài đường chéo, làm tròn và in đúng **2 chữ số thập phân**.
''',
         samples=1,
         starter=r'''
# Đọc cạnh a (số thực)
# Đường chéo = a * căn bậc hai của 2; in với 2 chữ số thập phân
''',
         solution=r'''
import math

a = float(input())
duong_cheo = a * math.sqrt(2)
print(f"{duong_cheo:.2f}")
''',
         hints=["Với cạnh 6,5: đường chéo = 6,5 · √2 ≈ 9,1924, in ra `9.19`.",
                "Theo định lý Pythagore, đường chéo d thỏa d² = a² + a² = 2a², nên d = a·√2.",
                "Dùng `math.sqrt(2)` (nhớ `import math`) hoặc `2 ** 0.5`, rồi in bằng `f\"{d:.2f}\"`."],
         explain=r'''
Đường chéo chia hình vuông thành hai tam giác vuông cân có hai cạnh góc vuông bằng `a`, nên
`d = √(a² + a²) = a√2`. Có thể viết `math.hypot(a, a)` hoặc `(2 * a * a) ** 0.5`, kết quả như nhau.
Đọc cạnh bằng `float` vì đề cho số thực; với cạnh 0, kết quả là `0.00`.
''',
         tests=[dict(stdin="6.5\n", stdout="9.19\n"),
                dict(stdin="0\n", stdout="0.00\n"),
                dict(stdin="1\n", stdout="1.41\n"),
                dict(stdin="10000\n", stdout="14142.14\n"),
                dict(stdin="2.5\n", stdout="3.54\n"),
                dict(stdin="7\n", stdout="9.90\n"),
                dict(stdin="0.01\n", stdout="0.01\n")]),
]

PROBLEMS += [
    dict(id="lr-054", num=54, part="I", topic="while", level=2, mode="stdin",
         title="Phân tích #1",
         statement=r'''
Cho số nguyên dương `n`. Hãy phân tích `n` thành tích các thừa số nguyên tố và in các thừa số đó theo
thứ tự tăng dần; thừa số xuất hiện bao nhiêu lần thì in bấy nhiêu lần (ví dụ 12 = 2·2·3).
Riêng `n = 1` không có thừa số nguyên tố nào, khi đó in ra `1`.

**Input:** một số nguyên dương `n` (1 ≤ n ≤ 10^9).

**Output:** các thừa số nguyên tố của `n` theo thứ tự tăng dần, cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Thử các số chia p = 2, 3, 4, ... khi p * p <= n
# Mỗi lần n chia hết cho p: ghi p lại và chia n cho p; cuối cùng nếu n > 1 thì n cũng là thừa số
''',
         solution=r'''
n = int(input())
if n == 1:
    print(1)
else:
    thua_so = []
    p = 2
    while p * p <= n:
        while n % p == 0:      # chia hết bao nhiêu lần thì ghi bấy nhiêu lần
            thua_so.append(p)
            n //= p
        p += 1
    if n > 1:                  # phần còn lại là một số nguyên tố lớn
        thua_so.append(n)
    print(*thua_so)
''',
         hints=["Với 60: chia cho 2 được 30, chia tiếp cho 2 được 15; 15 không chia hết cho 2 nữa nên chuyển sang 3, được 5; chia cho 5 được 1. Các thừa số là `2 2 3 5`.",
                "Thử lần lượt p = 2, 3, 4, ...; mỗi khi `n % p == 0` thì ghi p và gán `n //= p` (lặp `while` cho tới khi không chia hết nữa). Số p ghi được luôn là số nguyên tố, vì mọi ước nhỏ hơn đã bị chia hết từ trước.",
                "Thử đến 10^9 sẽ quá chậm. Chỉ cần thử khi `p * p <= n`; khi vòng lặp dừng mà `n > 1` thì phần `n` còn lại chính là thừa số nguyên tố cuối cùng (ví dụ n = 97). Đừng quên trường hợp n = 1."],
         explain=r'''
Khi xét tới `p`, mọi thừa số nhỏ hơn `p` đã bị chia hết khỏi `n`, nên nếu `p` chia hết `n` thì `p`
phải là số nguyên tố, và các thừa số được ghi ra tự động theo thứ tự tăng dần. Nếu `n` còn lại không
có ước nào `≤ √n` thì nó là số nguyên tố, nên chỉ cần lặp tới `√n`: khoảng 31 623 bước với n ≤ 10^9,
thay vì một tỉ bước. Lỗi hay gặp: quên thêm phần dư `n > 1` sau vòng lặp, hoặc dùng `n = n / p`
khiến `n` thành số thực (in ra `5.0`).
''',
         tests=[dict(stdin="60\n", stdout="2 2 3 5\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="2\n"),
                dict(stdin="97\n", stdout="97\n"),
                dict(stdin="1024\n", stdout="2 2 2 2 2 2 2 2 2 2\n"),
                dict(stdin="961\n", stdout="31 31\n"),
                dict(stdin="1000000000\n", stdout="2 2 2 2 2 2 2 2 2 5 5 5 5 5 5 5 5 5\n"),
                dict(stdin="999999937\n", stdout="999999937\n"),
                dict(stdin="123456789\n", stdout="3 3 3607 3803\n")]),
    dict(id="lr-055", num=55, part="I", topic="expr", level=1, mode="stdin",
         title="Phân tích #2",
         statement=r'''
Cho số nguyên dương `n`. Hỏi có bao nhiêu cách viết `n` thành tổng của hai số nguyên **không âm**?
Hai cách chỉ khác nhau thứ tự (như `a + b` và `b + a`) được tính là một.

**Input:** một số nguyên dương `n` (1 ≤ n ≤ 10^9).

**Output:** một số nguyên là số cách phân tích.

Ví dụ với n = 6 có 4 cách: 0 + 6, 1 + 5, 2 + 4, 3 + 3.
''',
         samples=1,
         starter=r'''
# Mỗi cách ứng với một cặp (a, n - a) có a <= n - a
# Đếm các giá trị a thỏa mãn bằng công thức (n có thể tới 10^9)
''',
         solution=r'''
n = int(input())
# a chạy từ 0 đến n // 2 (để a <= n - a), nên có n // 2 + 1 cách
print(n // 2 + 1)
''',
         hints=["Với n = 6 các cặp là (0, 6), (1, 5), (2, 4), (3, 3): số nhỏ hơn chạy từ 0 đến 3.",
                "Mỗi cách viết ứng với đúng một số `a` (số nhỏ hơn) thỏa 0 ≤ a ≤ n − a, tức là 0 ≤ a ≤ n / 2.",
                "Số giá trị nguyên của `a` từ 0 đến `n // 2` là `n // 2 + 1`. Không dùng vòng lặp: với n = 10^9, Python lặp một tỉ lần sẽ mất nhiều phút."],
         explain=r'''
Mỗi cách phân tích (không kể thứ tự) xác định duy nhất số hạng nhỏ hơn `a`, và ngược lại mỗi
`a` với `0 ≤ a ≤ n // 2` cho đúng một cách, nên đáp án là `n // 2 + 1` (n lẻ: `(n + 1) / 2` cách,
n chẵn: `n / 2 + 1` cách, có cả cặp `n/2 + n/2`). Phần OUTPUT của sách ghi "2 số nguyên dương"
nhưng đề bài và ví dụ (có cặp 0 + 6) đều dùng số **không âm**; ở đây theo đề và ví dụ.
''',
         tests=[dict(stdin="6\n", stdout="4\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="2\n"),
                dict(stdin="7\n", stdout="4\n"),
                dict(stdin="1000000000\n", stdout="500000001\n"),
                dict(stdin="999999999\n", stdout="500000000\n")]),
    dict(id="lr-056", num=56, part="I", topic="cond", level=1, mode="stdin",
         title="Phân tích #3",
         statement=r'''
Cho số nguyên dương `n`. Hãy kiểm tra xem `n` có viết được thành tổng của **ba số nguyên dương liên
tiếp** hay không (ví dụ 60 = 19 + 20 + 21).

**Input:** một số nguyên dương `n` (1 ≤ n ≤ 10^9).

**Output:** `YES` nếu viết được, ngược lại in `NO`.
''',
         samples=2,
         starter=r'''
# Ba số liên tiếp là k - 1, k, k + 1 với k - 1 >= 1; tổng của chúng bằng bao nhiêu?
# Từ đó suy ra điều kiện của n rồi in YES hoặc NO
''',
         solution=r'''
n = int(input())
# (k - 1) + k + (k + 1) = 3k, cần k - 1 >= 1 nên k >= 2, tức n chia hết cho 3 và n >= 6
if n % 3 == 0 and n >= 6:
    print("YES")
else:
    print("NO")
''',
         hints=["Gọi ba số là k − 1, k, k + 1. Tổng của chúng là 3k, nên 60 = 3·20 cho ba số 19, 20, 21; còn 35 không chia hết cho 3.",
                "Vậy n phải chia hết cho 3. Nhưng chưa đủ: các số phải **dương**, tức k − 1 ≥ 1.",
                "Thử n = 3: 3 = 0 + 1 + 2 có số 0 không dương, nên đáp án là `NO`. Điều kiện đúng: `n % 3 == 0 and n >= 6`."],
         explain=r'''
Tổng ba số liên tiếp `k - 1, k, k + 1` luôn bằng `3k`, nên `n` viết được khi và chỉ khi `n = 3k` với
`k - 1 ≥ 1`, tức `n` chia hết cho 3 và `n ≥ 6`. Lỗi hay gặp nhất là chỉ kiểm tra `n % 3 == 0` và trả
lời sai với `n = 3`. Không cần vòng lặp, nên `n` tới 10^9 vẫn tức thì.
''',
         tests=[dict(stdin="60\n", stdout="YES\n"),
                dict(stdin="35\n", stdout="NO\n"),
                dict(stdin="3\n", stdout="NO\n"),
                dict(stdin="6\n", stdout="YES\n"),
                dict(stdin="9\n", stdout="YES\n"),
                dict(stdin="1\n", stdout="NO\n"),
                dict(stdin="1000000000\n", stdout="NO\n"),
                dict(stdin="999999999\n", stdout="YES\n")]),
    dict(id="lr-057", num=57, part="I", topic="while", level=2, mode="stdin",
         title="Phân tích #4",
         statement=r'''
Cho số nguyên dương `n`. Hỏi có bao nhiêu cách viết `n` thành tích của hai số nguyên dương?
Hai cách chỉ khác thứ tự (như `a*b` và `b*a`) được tính là một.

**Input:** một số nguyên dương `n` (1 ≤ n ≤ 10^9).

**Output:** một số nguyên là số cách phân tích.

Ví dụ với n = 6 có 2 cách: 1·6 và 2·3.
''',
         samples=1,
         starter=r'''
# Mỗi cách a * b (a <= b) có a <= căn bậc hai của n
# Đếm các a từ 1 đến khi a * a > n mà n chia hết cho a
''',
         solution=r'''
n = int(input())
dem = 0
a = 1
while a * a <= n:          # số nhỏ hơn trong cặp không vượt quá căn bậc hai của n
    if n % a == 0:
        dem += 1
    a += 1
print(dem)
''',
         hints=["Với n = 6: các cặp là 1·6 và 2·3. Thử n = 16: 1·16, 2·8, 4·4, nên có 3 cách (cặp 4·4 tính một lần).",
                "Trong mỗi cặp a·b với a ≤ b thì a·a ≤ a·b = n, nên số nhỏ hơn `a` không vượt quá √n.",
                "Đếm các `a` từ 1 khi `a * a <= n` mà `n % a == 0`. Đừng lặp tới n: với n = 10^9 sẽ quá chậm."],
         explain=r'''
Mỗi cách phân tích (không kể thứ tự) ứng với đúng một ước `a ≤ √n`, nên chỉ cần đếm các ước trong
khoảng đó: khoảng 31 623 lần lặp với n = 10^9. Khi `n` là số chính phương, cặp `√n · √n` được đếm
đúng một lần, khớp với yêu cầu. Cách khác: đếm tất cả các ước `d` của `n` rồi lấy `(d + 1) // 2`
(cộng 1 để làm tròn lên khi n là số chính phương).
''',
         tests=[dict(stdin="6\n", stdout="2\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="16\n", stdout="3\n"),
                dict(stdin="13\n", stdout="1\n"),
                dict(stdin="1000000000\n", stdout="50\n"),
                dict(stdin="999999937\n", stdout="1\n"),
                dict(stdin="735134400\n", stdout="672\n")]),
    dict(id="lr-058", num=58, part="I", topic="expr", level=1, mode="stdin",
         title="Phân tích #5",
         statement=r'''
Cho số nguyên `n`. Hãy viết `n` thành tổng của hai số nguyên dương `a + b` (a ≤ b) sao cho tích `a·b`
lớn nhất.

**Input:** một số nguyên `n` (2 ≤ n ≤ 10^9).

**Output:** hai số nguyên dương `a b` (a ≤ b) cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Tích a * (n - a) lớn nhất khi a gần n / 2 nhất
# Tính a, b rồi in ra
''',
         solution=r'''
n = int(input())
a = n // 2        # a càng gần n / 2 thì tích càng lớn
b = n - a
print(a, b)
''',
         hints=["Với n = 6: các cách là 1 + 5 (tích 5), 2 + 4 (tích 8), 3 + 3 (tích 9), nên đáp án là `3 3`.",
                "Hai số có tổng cố định thì tích lớn nhất khi chúng gần nhau nhất, tức là cùng gần n / 2.",
                "Chọn `a = n // 2` và `b = n - a`; với n lẻ ta được hai số hơn kém nhau 1 và a ≤ b tự động đúng."],
         explain=r'''
Ta có `a·(n − a) = n²/4 − (n/2 − a)²`, nên tích càng lớn khi `a` càng gần `n/2`. Với số nguyên,
`a = n // 2`, `b = n − a` là tốt nhất (n lẻ có hai cách gần nhất là `(n−1)/2 + (n+1)/2` và ngược lại,
điều kiện a ≤ b chọn ra một). Không cần vòng lặp nên n = 10^9 vẫn tức thì. Sách ghi n từ 1, nhưng
n = 1 không viết được thành tổng hai số nguyên dương nên ở đây giới hạn n ≥ 2.
''',
         tests=[dict(stdin="6\n", stdout="3 3\n"),
                dict(stdin="2\n", stdout="1 1\n"),
                dict(stdin="7\n", stdout="3 4\n"),
                dict(stdin="3\n", stdout="1 2\n"),
                dict(stdin="1000000000\n", stdout="500000000 500000000\n"),
                dict(stdin="999999999\n", stdout="499999999 500000000\n")]),
    dict(id="lr-059", num=59, part="I", topic="while", level=2, mode="stdin",
         title="Phân tích #6",
         statement=r'''
Cho số nguyên dương `n`. Hãy viết `n` thành tích của hai số nguyên dương `a·b` (a ≤ b) sao cho tổng
`a + b` **nhỏ nhất**.

**Input:** một số nguyên dương `n` (1 ≤ n ≤ 10^9).

**Output:** hai số nguyên dương `a b` (a ≤ b) cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Tổng a + b nhỏ nhất khi a gần căn bậc hai của n nhất
# Đi từ căn bậc hai của n xuống tới khi gặp ước của n
''',
         solution=r'''
import math

n = int(input())
a = math.isqrt(n)          # phần nguyên của căn bậc hai của n
while n % a != 0:          # lùi dần tới ước lớn nhất không vượt quá căn n
    a -= 1
print(a, n // a)
''',
         hints=["Với n = 6: các cách là 1·6 (tổng 7) và 2·3 (tổng 5), nên đáp án là `2 3`.",
                "Tích cố định thì tổng nhỏ nhất khi hai số gần nhau nhất, tức `a` là ước lớn nhất của n mà vẫn ≤ √n.",
                "Bắt đầu từ `a = math.isqrt(n)` rồi giảm dần tới khi `n % a == 0` (chắc chắn dừng vì 1 là ước của mọi n). In `a` và `n // a`."],
         explain=r'''
Với `a ≤ √n`, hàm `a + n/a` giảm khi `a` tăng, nên ước lớn nhất không vượt quá `√n` cho tổng nhỏ nhất.
Vòng lặp lùi từ `√n` tối đa khoảng 31 623 bước (khi n là số nguyên tố, đáp án `1 n`).
Dùng `math.isqrt` để lấy căn nguyên chính xác, tránh sai số của `int(n ** 0.5)` với số lớn.
Sách ghi "tổng lớn nhất" nhưng ví dụ `6 → 2 3` lại ứng với tổng **nhỏ nhất** (nếu tìm tổng lớn nhất thì
đáp án luôn là `1 n`); ở đây theo ví dụ của sách.
''',
         tests=[dict(stdin="6\n", stdout="2 3\n"),
                dict(stdin="1\n", stdout="1 1\n"),
                dict(stdin="16\n", stdout="4 4\n"),
                dict(stdin="13\n", stdout="1 13\n"),
                dict(stdin="12\n", stdout="3 4\n"),
                dict(stdin="1000000000\n", stdout="31250 32000\n"),
                dict(stdin="999999937\n", stdout="1 999999937\n"),
                dict(stdin="999950884\n", stdout="31622 31622\n")]),
    dict(id="lr-060", num=60, part="I", topic="loop", level=1, mode="stdin",
         title="Nguyên tố",
         statement=r'''
Cho số nguyên dương `n`. Hãy tìm số nguyên tố lớn nhất không vượt quá `n`.

**Input:** một số nguyên `n` (2 ≤ n ≤ 100000).

**Output:** số nguyên tố lớn nhất nhỏ hơn hoặc bằng `n`.
''',
         samples=1,
         starter=r'''
# Viết hàm kiểm tra một số có phải số nguyên tố không
# Lùi dần từ n xuống tới khi gặp số nguyên tố đầu tiên
''',
         solution=r'''
def la_nguyen_to(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:      # chỉ cần thử ước tới căn bậc hai của x
        if x % i == 0:
            return False
        i += 1
    return True


n = int(input())
while not la_nguyen_to(n):
    n -= 1
print(n)
''',
         hints=["Với n = 6: 6 không nguyên tố, lùi xuống 5 là số nguyên tố, nên in `5`. Nếu n đã là số nguyên tố thì in chính n.",
                "Viết hàm `la_nguyen_to(x)`: x ≥ 2 và không chia hết cho số nào từ 2 tới √x.",
                "Lặp `while not la_nguyen_to(n): n -= 1`. Vì n ≥ 2 nên vòng lặp chắc chắn dừng (2 là số nguyên tố)."],
         explain=r'''
Duyệt lùi từ `n` và dừng ở số nguyên tố đầu tiên chính là số nguyên tố lớn nhất `≤ n`. Khoảng cách
giữa hai số nguyên tố liên tiếp dưới 10^5 rất nhỏ (tối đa vài chục), và mỗi lần kiểm tra chỉ tốn
khoảng √n ≈ 316 phép chia, nên chương trình chạy tức thì. Lỗi hay gặp: kiểm tra ước tới `x - 1`
(chậm) hoặc tới `int(x ** 0.5)` nhưng dùng `range` thiếu `+ 1` nên bỏ sót ước bằng đúng căn (ví dụ 25).
''',
         tests=[dict(stdin="6\n", stdout="5\n"),
                dict(stdin="2\n", stdout="2\n"),
                dict(stdin="3\n", stdout="3\n"),
                dict(stdin="100000\n", stdout="99991\n"),
                dict(stdin="97\n", stdout="97\n"),
                dict(stdin="1000\n", stdout="997\n"),
                dict(stdin="25\n", stdout="23\n")]),
    dict(id="lr-061", num=61, part="I", topic="loop", level=1, mode="stdin",
         title="Fibonacci #1",
         statement=r'''
Dãy Fibonacci được định nghĩa: f(1) = 1, f(2) = 1 và f(i) = f(i − 1) + f(i − 2) với i ≥ 3.
Cho số nguyên dương `n`, hãy in ra số Fibonacci thứ `n`.

**Input:** một số nguyên `n` (1 ≤ n ≤ 40).

**Output:** giá trị f(n).
''',
         samples=1,
         starter=r'''
# Giữ hai số Fibonacci liên tiếp a, b (ban đầu là 1, 1)
# Lặp n - 1 lần: (a, b) trở thành (b, a + b); cuối cùng in a
''',
         solution=r'''
n = int(input())
a, b = 1, 1            # a = f(1), b = f(2)
for _ in range(n - 1):
    a, b = b, a + b    # dịch sang cặp (f(i+1), f(i+2))
print(a)
''',
         hints=["Viết dãy ra: 1, 1, 2, 3, 5, 8, ... nên f(6) = 8.",
                "Chỉ cần nhớ hai số cuối cùng: từ cặp (f(i), f(i+1)) suy ra cặp tiếp theo (f(i+1), f(i) + f(i+1)).",
                "Bắt đầu `a, b = 1, 1`, lặp `n - 1` lần phép gán đồng thời `a, b = b, a + b`, sau đó `a` là f(n). Kiểm tra lại với n = 1 và n = 2."],
         explain=r'''
Sau `k` lần lặp, `a = f(k + 1)` và `b = f(k + 2)`, nên sau `n - 1` lần thì `a = f(n)`; với n = 1
vòng lặp không chạy và in `1`. Phép gán đồng thời `a, b = b, a + b` tránh phải dùng biến tạm.
Cách viết đệ quy trực tiếp `f(n) = f(n-1) + f(n-2)` đúng nhưng với n = 40 phải gọi hàm hàng trăm triệu
lần, rất chậm; vòng lặp chỉ cần 39 bước.
''',
         tests=[dict(stdin="6\n", stdout="8\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="1\n"),
                dict(stdin="3\n", stdout="2\n"),
                dict(stdin="10\n", stdout="55\n"),
                dict(stdin="25\n", stdout="75025\n"),
                dict(stdin="40\n", stdout="102334155\n")]),
]

PROBLEMS += [
    dict(id="lr-062", num=62, part="I", topic="while", level=1, mode="stdin",
         title="Fibonacci #2",
         statement=r'''
Dãy Fibonacci: f(1) = 1, f(2) = 1, f(i) = f(i − 1) + f(i − 2) với i ≥ 3 (1, 1, 2, 3, 5, 8, ...).
Cho số nguyên dương `n`, hãy tìm số Fibonacci lớn nhất không vượt quá `n`.

**Input:** một số nguyên `n` (1 ≤ n ≤ 100000).

**Output:** số Fibonacci lớn nhất nhỏ hơn hoặc bằng `n`.
''',
         samples=1,
         starter=r'''
# Sinh dần các số Fibonacci bằng hai biến a, b
# Dừng khi số kế tiếp vượt quá n; in số cuối cùng còn <= n
''',
         solution=r'''
n = int(input())
a, b = 1, 1            # hai số Fibonacci liên tiếp, a <= n
while b <= n:          # số kế tiếp vẫn chưa vượt n thì đi tiếp
    a, b = b, a + b
print(a)
''',
         hints=["Với n = 6: dãy là 1, 1, 2, 3, 5, 8; số 8 đã vượt 6 nên đáp án là 5.",
                "Không biết trước cần bao nhiêu số, nên dùng `while`: sinh số Fibonacci tiếp theo chừng nào nó còn ≤ n.",
                "Giữ cặp `a, b` với `a` là số cuối cùng còn ≤ n và `b` là số kế tiếp; lặp `while b <= n: a, b = b, a + b`, rồi in `a`. Thử lại với n = 8 (phải ra 8) và n = 1."],
         explain=r'''
Bất biến của vòng lặp: `a ≤ n` và `b` là số Fibonacci ngay sau `a`. Khi dừng, `b > n` nên `a` là số
Fibonacci lớn nhất `≤ n`. Dãy tăng rất nhanh (số thứ 26 đã vượt 10^5), nên chỉ lặp vài chục lần.
Lỗi hay gặp: dùng điều kiện `b < n` khiến n là số Fibonacci (như 8) bị trả lời thành số đứng trước.
''',
         tests=[dict(stdin="6\n", stdout="5\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="2\n"),
                dict(stdin="8\n", stdout="8\n"),
                dict(stdin="4\n", stdout="3\n"),
                dict(stdin="89\n", stdout="89\n"),
                dict(stdin="88\n", stdout="55\n"),
                dict(stdin="100000\n", stdout="75025\n")]),
    dict(id="lr-063", num=63, part="I", topic="while", level=1, mode="stdin",
         title="Fibonacci #3",
         statement=r'''
Dãy Fibonacci: f(1) = 1, f(2) = 1, f(i) = f(i − 1) + f(i − 2) với i ≥ 3.
Cho số nguyên dương `n`, hãy kiểm tra `n` có phải là một số Fibonacci hay không.

**Input:** một số nguyên `n` (1 ≤ n ≤ 10^9).

**Output:** `YES` nếu `n` là số Fibonacci, ngược lại in `NO`.
''',
         samples=2,
         starter=r'''
# Sinh dần các số Fibonacci cho tới khi đạt hoặc vượt n
# So sánh số đó với n để in YES hoặc NO
''',
         solution=r'''
n = int(input())
a, b = 1, 1
while b < n:           # sinh tới số Fibonacci đầu tiên >= n
    a, b = b, a + b
if b == n:
    print("YES")
else:
    print("NO")
''',
         hints=["Dãy Fibonacci: 1, 1, 2, 3, 5, 8, 13, ... Số 3 có trong dãy; số 9 nằm giữa 8 và 13 nên không có.",
                "Sinh lần lượt các số Fibonacci cho tới số đầu tiên ≥ n. Nếu số đó bằng n thì n là số Fibonacci.",
                "Số Fibonacci tăng gần như gấp 1,6 lần mỗi bước, nên tới 10^9 chỉ cần khoảng 45 bước; dùng `while b < n` rồi so sánh `b == n`."],
         explain=r'''
Dãy Fibonacci tăng (từ số thứ hai), nên số đầu tiên `≥ n` là số duy nhất có thể bằng `n`. Vì
f(45) = 1 134 903 170 > 10^9, vòng lặp chạy không quá 45 lần. Với n = 1, vòng lặp không chạy và
`b == 1` nên in `YES`. Cách khác (toán học): n là số Fibonacci khi và chỉ khi `5n² + 4` hoặc `5n² − 4`
là số chính phương.
''',
         tests=[dict(stdin="3\n", stdout="YES\n"),
                dict(stdin="9\n", stdout="NO\n"),
                dict(stdin="1\n", stdout="YES\n"),
                dict(stdin="2\n", stdout="YES\n"),
                dict(stdin="4\n", stdout="NO\n"),
                dict(stdin="701408733\n", stdout="YES\n"),
                dict(stdin="433494437\n", stdout="YES\n"),
                dict(stdin="433494438\n", stdout="NO\n"),
                dict(stdin="1000000000\n", stdout="NO\n")]),
    dict(id="lr-064", num=64, part="I", topic="while", level=1, mode="stdin",
         title="Số chữ số",
         statement=r'''
Cho số nguyên dương `n`. Hãy đếm số chữ số của `n`.

**Input:** một số nguyên `n` (1 ≤ n ≤ 10^9).

**Output:** số chữ số của `n`.
''',
         samples=1,
         starter=r'''
# Mỗi lần chia nguyên n cho 10 là bỏ đi một chữ số cuối
# Đếm số lần chia cho tới khi n bằng 0
''',
         solution=r'''
n = int(input())
dem = 0
while n > 0:
    dem += 1       # đếm chữ số cuối
    n //= 10       # bỏ chữ số cuối
print(dem)
''',
         hints=["Với 346: bỏ chữ số cuối được 34, rồi 3, rồi 0; bỏ được 3 lần nên có 3 chữ số.",
                "`n // 10` bỏ chữ số cuối của n. Lặp cho tới khi n = 0 và đếm số lần lặp.",
                "Cách ngắn gọn của Python: `len(input().strip())` hoặc `len(str(n))`; nhưng nên tự viết vòng lặp `while` để luyện kỹ năng tách chữ số."],
         explain=r'''
Mỗi lần `n //= 10` bỏ đúng một chữ số, và sau đúng (số chữ số) lần thì `n` về 0, nên `dem` là số chữ số.
Vì n ≥ 1 nên luôn có ít nhất một lần lặp (nếu n có thể bằng 0 thì cần xử lý riêng: 0 có 1 chữ số).
Trong Python cũng có thể dùng `len(str(n))`; chuyển sang chuỗi là cách nhanh nhất để làm việc với chữ số.
''',
         tests=[dict(stdin="346\n", stdout="3\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="9\n", stdout="1\n"),
                dict(stdin="10\n", stdout="2\n"),
                dict(stdin="100\n", stdout="3\n"),
                dict(stdin="999999999\n", stdout="9\n"),
                dict(stdin="1000000000\n", stdout="10\n")]),
    dict(id="lr-065", num=65, part="I", topic="while", level=1, mode="stdin",
         title="Tổng chữ số",
         statement=r'''
Cho số nguyên dương `n`. Hãy tính tổng các chữ số của `n`.

**Input:** một số nguyên `n` (1 ≤ n ≤ 10^9).

**Output:** tổng các chữ số của `n`.
''',
         samples=1,
         starter=r'''
# Lấy chữ số cuối bằng n % 10, cộng vào tổng
# Bỏ chữ số cuối bằng n //= 10, lặp tới khi n bằng 0
''',
         solution=r'''
n = int(input())
tong = 0
while n > 0:
    tong += n % 10     # chữ số cuối
    n //= 10           # bỏ chữ số cuối
print(tong)
''',
         hints=["Với 346: 3 + 4 + 6 = 13.",
                "`n % 10` là chữ số cuối, `n // 10` là phần còn lại sau khi bỏ chữ số cuối.",
                "Khởi tạo `tong = 0` trước vòng lặp, cộng `n % 10` rồi gán `n //= 10` trong vòng lặp `while n > 0`."],
         explain=r'''
Mỗi vòng lặp cộng chữ số cuối rồi bỏ nó đi, nên khi `n` về 0 thì mọi chữ số đã được cộng đúng một lần.
Cách khác bằng chuỗi: `sum(int(c) for c in input().strip())`. Lỗi hay gặp: dùng `n / 10` (chia thực)
khiến vòng lặp không bao giờ về đúng 0 và tổng sai.
''',
         tests=[dict(stdin="346\n", stdout="13\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="9\n", stdout="9\n"),
                dict(stdin="10203\n", stdout="6\n"),
                dict(stdin="999999999\n", stdout="81\n"),
                dict(stdin="1000000000\n", stdout="1\n")]),
    dict(id="lr-066", num=66, part="I", topic="while", level=1, mode="stdin",
         title="Trung bình cộng",
         statement=r'''
Cho số nguyên dương `n`. Hãy tính trung bình cộng các chữ số của `n`.

**Input:** một số nguyên `n` (1 ≤ n ≤ 10^9).

**Output:** trung bình cộng các chữ số, làm tròn và in đúng **2 chữ số thập phân**.
''',
         samples=1,
         starter=r'''
# Tách từng chữ số: cộng dồn vào tổng và đếm số chữ số
# In tổng / số chữ số với 2 chữ số thập phân
''',
         solution=r'''
n = int(input())
tong = 0
dem = 0
while n > 0:
    tong += n % 10
    dem += 1
    n //= 10
print(f"{tong / dem:.2f}")
''',
         hints=["Với 346: tổng các chữ số là 13, có 3 chữ số, trung bình 13 / 3 = 4,333... in ra `4.33`.",
                "Trong cùng một vòng lặp tách chữ số, vừa cộng dồn tổng vừa đếm số chữ số.",
                "Chia bằng `/` (chia thực) rồi in `f\"{tong / dem:.2f}\"`; dùng `//` sẽ mất phần thập phân."],
         explain=r'''
Ghép hai bài trước: một vòng lặp vừa tính tổng vừa đếm số chữ số, sau đó lấy tổng chia số chữ số.
Vì n ≥ 1 nên `dem ≥ 1`, không có phép chia cho 0. Định dạng `:.2f` luôn in đủ 2 chữ số thập phân
(`1.00`, `0.10`). Lỗi hay gặp: dùng `//` nên 13 // 3 = 4 và in `4.00`.
''',
         tests=[dict(stdin="346\n", stdout="4.33\n"),
                dict(stdin="1\n", stdout="1.00\n"),
                dict(stdin="1000000000\n", stdout="0.10\n"),
                dict(stdin="999999999\n", stdout="9.00\n"),
                dict(stdin="29\n", stdout="5.50\n"),
                dict(stdin="100\n", stdout="0.33\n"),
                dict(stdin="908\n", stdout="5.67\n"),
                dict(stdin="123456\n", stdout="3.50\n"),
                dict(stdin="1234567\n", stdout="4.00\n")]),
    dict(id="lr-067", num=67, part="I", topic="while", level=2, mode="stdin",
         title="Chữ số 0 tận cùng",
         statement=r'''
Cho số nguyên dương `n`. Hãy đếm xem `n!` (n giai thừa, bằng 1·2·3·...·n) có bao nhiêu chữ số 0 ở tận
cùng. Ví dụ 10! = 3628800 có 2 chữ số 0 tận cùng.

**Input:** một số nguyên `n` (1 ≤ n ≤ 10^9).

**Output:** số chữ số 0 ở tận cùng của `n!`.
''',
         samples=1,
         starter=r'''
# Mỗi chữ số 0 tận cùng sinh ra từ một cặp thừa số 2 và 5; thừa số 5 hiếm hơn
# Đếm số thừa số 5 trong n!: n // 5 + n // 25 + n // 125 + ...
''',
         solution=r'''
n = int(input())
dem = 0
p = 5
while p <= n:
    dem += n // p      # số bội của 5, 25, 125, ... trong 1..n
    p *= 5
print(dem)
''',
         hints=["Không thể tính n! khi n lớn (10^9! có hàng tỉ chữ số). Hãy nghĩ: chữ số 0 tận cùng xuất hiện khi nào?",
                "Mỗi số 0 tận cùng là một thừa số 10 = 2·5. Trong n! thừa số 2 luôn nhiều hơn thừa số 5, nên số chữ số 0 bằng số thừa số 5.",
                "Các bội của 5 góp một thừa số 5, các bội của 25 góp thêm một nữa, bội của 125 thêm một nữa... Đáp án là `n // 5 + n // 25 + n // 125 + ...`; với n = 10: 10 // 5 = 2."],
         explain=r'''
Số mũ của 5 trong `n!` bằng `⌊n/5⌋ + ⌊n/25⌋ + ⌊n/125⌋ + ...` (công thức Legendre): mỗi số chia hết
cho `5^k` được đếm đúng `k` lần qua các hạng tử. Vì số thừa số 2 nhiều hơn, mỗi thừa số 5 ghép được với
một thừa số 2 để tạo một chữ số 0. Vòng lặp chỉ chạy khoảng 13 lần với n = 10^9. Lỗi hay gặp: chỉ tính
`n // 5` (sai từ n = 25, vì 25 = 5·5 góp hai số 0).
''',
         tests=[dict(stdin="10\n", stdout="2\n"),
                dict(stdin="1\n", stdout="0\n"),
                dict(stdin="4\n", stdout="0\n"),
                dict(stdin="5\n", stdout="1\n"),
                dict(stdin="24\n", stdout="4\n"),
                dict(stdin="25\n", stdout="6\n"),
                dict(stdin="124\n", stdout="28\n"),
                dict(stdin="125\n", stdout="31\n"),
                dict(stdin="100\n", stdout="24\n"),
                dict(stdin="1000000000\n", stdout="249999998\n")]),
    dict(id="lr-068", num=68, part="I", topic="algo", level=3, mode="stdin",
         title="Tận cùng (khó)",
         statement=r'''
Cho số nguyên dương `n`. Hãy tìm chữ số **khác 0** cuối cùng của `n!` (n giai thừa).
Ví dụ 10! = 3628800, bỏ các chữ số 0 ở cuối thì chữ số cuối cùng là 8.

**Input:** một số nguyên `n` (1 ≤ n ≤ 10^9).

**Output:** chữ số khác 0 cuối cùng của `n!`.
''',
         samples=1,
         starter=r'''
# Không tính được n! trực tiếp; viết n = 5q + r rồi dùng công thức truy hồi
# L(n) = 2^q * L(q) * L(r) (mod 10), với L(0..4) = 1, 1, 2, 6, 4
''',
         solution=r'''
D = [1, 1, 2, 6, 4]    # chữ số khác 0 cuối cùng của 0!, 1!, 2!, 3!, 4!

n = int(input())
kq = 1
while n >= 5:
    # n = 5q + r  =>  L(n) = 2^q * L(q) * L(r)  (mod 10)
    q = n // 5
    r = n % 5
    kq = kq * pow(2, q, 10) * D[r] % 10
    n = q              # còn phải nhân thêm L(q): xử lý ở các vòng sau
kq = kq * D[n] % 10
print(kq)
''',
         hints=["10! = 3628800: bỏ các số 0 ở cuối được 36288, chữ số cuối là 8. Với n = 10^9 thì không thể tính n!, cũng không thể lặp từng số trong Python.",
                "Ý tưởng chậm nhưng đúng (dùng để kiểm tra với n nhỏ): duyệt i = 1..n, tách hết thừa số 2 và 5 khỏi i và đếm chúng, nhân phần còn lại theo modulo 10; cuối cùng nhân thêm 2^(số thừa số 2 − số thừa số 5) modulo 10. Chú ý: chỉ giữ chữ số cuối sau khi xóa số 0 là **sai** (thử n = 15).",
                "Công thức truy hồi: viết n = 5q + r (0 ≤ r ≤ 4) thì L(n) = 2^q · L(q) · L(r) mod 10, với L(0), ..., L(4) = 1, 1, 2, 6, 4. Kiểm tra n = 10: q = 2, r = 0 nên L(10) = 4 · L(2) · L(0) = 4 · 2 · 1 = 8.",
                "Mỗi bước thay n bằng n // 5 nên chỉ khoảng 13 bước. Dùng vòng `while n >= 5`: nhân dồn `pow(2, n // 5, 10) * D[n % 5]` vào kết quả (lấy `% 10`), gán `n //= 5`; ra khỏi vòng thì nhân thêm `D[n]`."],
         explain=r'''
Tách `n!` thành `5^q · q! · P`, với `P` là tích các số `≤ n` không chia hết cho 5. Số chữ số 0 tận
cùng là `z(n) = q + z(q)`, nên sau khi bỏ hết số 0 ta còn `L(q) · P / 2^q`. Xét theo modulo 5: mỗi
nhóm 5 số liên tiếp góp vào `P` tích 1·2·3·4 ≡ −1, và 1/2 ≡ 3 (mod 5), suy ra `L(n) ≡ 2^q · L(q) · r!`
(mod 5); kết hợp với việc `L(n)` là số chẵn khi n ≥ 2 thì chữ số cuối được xác định, đó là công thức trên.
Hàm `pow(2, q, 10)` tính lũy thừa theo modulo rất nhanh. Lỗi hay gặp: nhân dồn rồi xóa số 0 nhưng chỉ giữ
chữ số cuối (sai từ n = 15 vì các chữ số phía trước cũng ảnh hưởng khi nhân với 5).
''',
         tests=[dict(stdin="10\n", stdout="8\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="4\n", stdout="4\n"),
                dict(stdin="5\n", stdout="2\n"),
                dict(stdin="15\n", stdout="8\n"),
                dict(stdin="25\n", stdout="4\n"),
                dict(stdin="100\n", stdout="4\n"),
                dict(stdin="1000\n", stdout="2\n"),
                dict(stdin="123456789\n", stdout="8\n"),
                dict(stdin="1000000000\n", stdout="4\n")]),
    dict(id="lr-069", num=69, part="I", topic="list", level=1, mode="stdin",
         title="Chữ số tận cùng",
         statement=r'''
Cho dãy `A` gồm `n` số nguyên. Hãy in chữ số tận cùng (chữ số hàng đơn vị) của tích tất cả các số
trong dãy. Nếu tích là số âm thì xét giá trị tuyệt đối của nó (ví dụ tích −24 có chữ số tận cùng là 4).

**Input:**
- Dòng 1: số nguyên dương `n` (1 ≤ n ≤ 100).
- Dòng 2: `n` số nguyên `a1, a2, ..., an` (-100000 ≤ ai ≤ 100000), cách nhau dấu cách.

**Output:** chữ số tận cùng của tích.
''',
         samples=1,
         starter=r'''
# Đọc n và dãy số
# Nhân dồn, mỗi bước chỉ giữ chữ số hàng đơn vị của giá trị tuyệt đối
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
cs = 1
for x in a:
    cs = cs * abs(x) % 10    # chữ số cuối của tích chỉ phụ thuộc chữ số cuối của các thừa số
print(cs)
''',
         hints=["Với dãy 1, −2, 3, 4: tích là −24, chữ số tận cùng là 4.",
                "Chữ số hàng đơn vị của một tích chỉ phụ thuộc chữ số hàng đơn vị của các thừa số, nên có thể lấy `% 10` sau mỗi phép nhân.",
                "Dùng `abs(x)` để bỏ dấu trước khi nhân: `cs = cs * abs(x) % 10`. Lưu ý trong Python `-24 % 10 == 6`, không phải 4."],
         explain=r'''
Vì `(x · y) mod 10 = ((x mod 10) · (y mod 10)) mod 10`, giữ lại chữ số cuối sau mỗi bước cho cùng kết quả
với tính cả tích, mà số luôn nhỏ (trong C cách này còn để tránh tràn số). Dùng giá trị tuyệt đối để khớp
yêu cầu: `%` của Python với số âm cho kết quả dương khác (`-24 % 10 == 6`). Nếu dãy có số 0 thì kết quả
là 0. Python cũng có thể nhân cả tích (số nguyên không giới hạn) rồi lấy `abs(tich) % 10`.
''',
         tests=[dict(stdin="4\n1 -2 3 4\n", stdout="4\n"),
                dict(stdin="1\n7\n", stdout="7\n"),
                dict(stdin="1\n-100000\n", stdout="0\n"),
                dict(stdin="3\n5 5 5\n", stdout="5\n"),
                dict(stdin="5\n-1 -1 -1 -1 -1\n", stdout="1\n"),
                dict(stdin="3\n12 13 14\n", stdout="4\n"),
                dict(stdin="2\n0 7\n", stdout="0\n"),
                dict(stdin="4\n-3 -7 11 19\n", stdout="9\n"),
                dict(stdin="100\n99999 -99989 99979 -99969 99959 -99949 99939 -99929 99919 -99909 99899 -99889 99879 -99869 99859 -99849 99839 -99829 99819 -99809 99799 -99789 99779 -99769 99759 -99749 99739 -99729 99719 -99709 99699 -99689 99679 -99669 99659 -99649 99639 -99629 99619 -99609 99599 -99589 99579 -99569 99559 -99549 99539 -99529 99519 -99509 99499 -99489 99479 -99469 99459 -99449 99439 -99429 99419 -99409 99399 -99389 99379 -99369 99359 -99349 99339 -99329 99319 -99309 99299 -99289 99279 -99269 99259 -99249 99239 -99229 99219 -99209 99199 -99189 99179 -99169 99159 -99149 99139 -99129 99119 -99109 99099 -99089 99079 -99069 99059 -99049 99039 -99029 99019 13\n", stdout="7\n")]),
]

PROBLEMS += [
    dict(id="lr-070", num=70, part="I", topic="loop", level=2, mode="stdin",
         title="Chữ số thập phân thứ 70",
         statement=r'''
Cho hai số nguyên dương `a` và `b`. Hãy tìm chữ số thứ 70 sau dấu phẩy trong biểu diễn thập phân của
`a / b` (nếu phép chia hết hoặc phần thập phân ngắn hơn thì các chữ số còn lại là 0).

**Input:** một dòng gồm hai số nguyên `a b` (1 ≤ a, b ≤ 1000000).

**Output:** chữ số thập phân thứ 70 của `a / b`.
''',
         samples=1,
         starter=r'''
# Chia tay như ở tiểu học: bắt đầu từ số dư a % b
# Lặp 70 lần: nhân số dư với 10, chữ số tiếp theo là (số dư // b), số dư mới là (số dư % b)
''',
         solution=r'''
a, b = map(int, input().split())
du = a % b                  # bỏ phần nguyên, chỉ giữ số dư
for _ in range(70):
    du *= 10
    chu_so = du // b        # chữ số thập phân tiếp theo
    du %= b
print(chu_so)
''',
         hints=["10 / 3 = 3,3333...: mọi chữ số sau dấu phẩy đều là 3, nên chữ số thứ 70 là 3.",
                "Không dùng `a / b` của máy: số thực chỉ chính xác khoảng 15–17 chữ số, không thể tới chữ số thứ 70.",
                "Làm như chia tay: số dư `du = a % b`; mỗi bước `du *= 10`, chữ số tiếp theo là `du // b`, rồi `du %= b`. Lặp đúng 70 lần, chữ số cuối cùng thu được là đáp án."],
         explain=r'''
Phép chia tay sinh lần lượt từng chữ số thập phân chính xác, và số dư luôn nhỏ hơn `b` nên không bao giờ
lớn. Kiểu `float` chỉ giữ khoảng 16 chữ số có nghĩa, nên in `a / b` với 70 chữ số sẽ ra "rác".
Trong Python còn một cách ngắn nhờ số nguyên không giới hạn: `(a * 10**70 // b) % 10`.
Lỗi hay gặp: lặp 69 hoặc 71 lần (lệch một), hoặc quên bỏ phần nguyên khi a ≥ b.
''',
         tests=[dict(stdin="10 3\n", stdout="3\n"),
                dict(stdin="1 2\n", stdout="0\n"),
                dict(stdin="1 7\n", stdout="8\n"),
                dict(stdin="22 7\n", stdout="8\n"),
                dict(stdin="1 1\n", stdout="0\n"),
                dict(stdin="1000000 999999\n", stdout="0\n"),
                dict(stdin="1 999983\n", stdout="7\n"),
                dict(stdin="123456 997\n", stdout="3\n"),
                dict(stdin="5 1000000\n", stdout="0\n")]),
    dict(id="lr-071", num=71, part="I", topic="cond", level=1, mode="stdin",
         title="Số chính phương #1",
         statement=r'''
Số chính phương là bình phương của một số nguyên (0, 1, 4, 9, 16, ...). Cho số nguyên `n`, hãy kiểm
tra `n` có phải số chính phương hay không.

**Input:** một số nguyên `n` (0 ≤ n ≤ 10^9).

**Output:** `YES` nếu `n` là số chính phương, ngược lại in `NO`.
''',
         samples=2,
         starter=r'''
# Lấy r là phần nguyên căn bậc hai của n
# n là số chính phương khi r * r == n
''',
         solution=r'''
import math

n = int(input())
r = math.isqrt(n)          # phần nguyên của căn bậc hai, tính chính xác trên số nguyên
if r * r == n:
    print("YES")
else:
    print("NO")
''',
         hints=["6 nằm giữa 2² = 4 và 3² = 9 nên không phải số chính phương; 9 = 3² thì có.",
                "Gọi r là phần nguyên của √n. n là số chính phương khi và chỉ khi r · r = n.",
                "Dùng `math.isqrt(n)` để lấy phần nguyên của căn bậc hai một cách chính xác. Đừng quên n = 0 (0 = 0², đáp án YES)."],
         explain=r'''
Nếu `n = k²` thì `isqrt(n) = k` và `k·k = n`; ngược lại `r·r < n`. Hàm `math.isqrt` làm việc trên số
nguyên nên không có sai số. Cách `int(n ** 0.5)` cũng đúng với n ≤ 10^9, nhưng với số rất lớn
(khoảng 10^16 trở lên) phép căn số thực có thể lệch 1, nên `isqrt` là thói quen tốt. Cách khác
không cần căn: lặp `k` từ 0 khi `k * k < n` rồi so sánh `k * k == n` (khoảng 31 623 bước).
''',
         tests=[dict(stdin="6\n", stdout="NO\n"),
                dict(stdin="9\n", stdout="YES\n"),
                dict(stdin="0\n", stdout="YES\n"),
                dict(stdin="1\n", stdout="YES\n"),
                dict(stdin="2\n", stdout="NO\n"),
                dict(stdin="999950884\n", stdout="YES\n"),
                dict(stdin="999950883\n", stdout="NO\n"),
                dict(stdin="1000000000\n", stdout="NO\n")]),
    dict(id="lr-072", num=72, part="I", topic="while", level=1, mode="stdin",
         title="Số chính phương #2",
         statement=r'''
Số chính phương là bình phương của một số nguyên (0, 1, 4, 9, 16, ...). Cho số nguyên `n`, hãy tìm số
chính phương nhỏ nhất lớn hơn hoặc bằng `n`.

**Input:** một số nguyên `n` (0 ≤ n ≤ 100000).

**Output:** số chính phương nhỏ nhất `≥ n`.
''',
         samples=1,
         starter=r'''
# Tăng k từ 0 cho tới khi k * k >= n
# In k * k
''',
         solution=r'''
n = int(input())
k = 0
while k * k < n:       # chưa đủ lớn thì thử số tiếp theo
    k += 1
print(k * k)
''',
         hints=["Với n = 6: các số chính phương là 0, 1, 4, 9, ...; số đầu tiên ≥ 6 là 9.",
                "Thử k = 0, 1, 2, ... và dừng ở k đầu tiên có k·k ≥ n; khi đó k·k là đáp án.",
                "Dùng `while k * k < n: k += 1`. Nếu n đã là số chính phương (như 9) thì kết quả là chính n."],
         explain=r'''
Vòng lặp dừng ở `k` nhỏ nhất thỏa `k² ≥ n`, nên `k²` là số chính phương nhỏ nhất không nhỏ hơn `n`.
Với n ≤ 10^5 chỉ cần khoảng 317 bước. Cách không vòng lặp: `r = math.isqrt(n)`; nếu `r * r < n` thì
tăng `r` thêm 1; đáp án là `r * r`. Lỗi hay gặp: dùng điều kiện `k * k <= n` khiến n = 9 cho ra 16.
''',
         tests=[dict(stdin="6\n", stdout="9\n"),
                dict(stdin="0\n", stdout="0\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="4\n"),
                dict(stdin="9\n", stdout="9\n"),
                dict(stdin="10\n", stdout="16\n"),
                dict(stdin="99856\n", stdout="99856\n"),
                dict(stdin="100000\n", stdout="100489\n")]),
    dict(id="lr-073", num=73, part="I", topic="while", level=1, mode="stdin",
         title="Số may mắn",
         statement=r'''
Một số nguyên dương `n` được gọi là **số may mắn** nếu `n` chia hết cho tổng các chữ số của nó
(ví dụ 12 chia hết cho 1 + 2 = 3). Cho `n`, hãy kiểm tra `n` có phải số may mắn không.

**Input:** một số nguyên dương `n` (1 ≤ n ≤ 10^9).

**Output:** `YES` nếu `n` là số may mắn, ngược lại in `NO`.
''',
         samples=2,
         starter=r'''
# Tính tổng chữ số của n (nhớ giữ lại giá trị n ban đầu)
# Kiểm tra n có chia hết cho tổng đó không
''',
         solution=r'''
n = int(input())
tong = 0
m = n                  # dùng bản sao để tách chữ số, giữ nguyên n
while m > 0:
    tong += m % 10
    m //= 10
if n % tong == 0:
    print("YES")
else:
    print("NO")
''',
         hints=["12: tổng chữ số 1 + 2 = 3 và 12 chia hết cho 3 nên YES. 13: tổng 4, 13 không chia hết cho 4 nên NO.",
                "Tính tổng chữ số như bài Tổng chữ số, rồi kiểm tra `n % tong == 0`.",
                "Bẫy: vòng lặp tách chữ số làm n về 0. Hãy tách trên một biến khác (`m = n`) để còn giữ n ban đầu cho phép chia."],
         explain=r'''
Tách chữ số trên bản sao `m` để biến `n` vẫn còn nguyên khi kiểm tra chia hết. Vì n ≥ 1 nên tổng chữ số
luôn ≥ 1, không có phép chia cho 0. Sách ghi giới hạn [0, 10^9], nhưng với n = 0 tổng chữ số bằng 0 và
phép chia không xác định, nên ở đây xét n ≥ 1 (đúng với chữ "số nguyên dương" trong đề). Lỗi hay gặp:
tách chữ số trực tiếp trên `n` rồi lấy `0 % tong`, luôn ra YES.
''',
         tests=[dict(stdin="12\n", stdout="YES\n"),
                dict(stdin="13\n", stdout="NO\n"),
                dict(stdin="1\n", stdout="YES\n"),
                dict(stdin="10\n", stdout="YES\n"),
                dict(stdin="18\n", stdout="YES\n"),
                dict(stdin="19\n", stdout="NO\n"),
                dict(stdin="111\n", stdout="YES\n"),
                dict(stdin="999999999\n", stdout="YES\n"),
                dict(stdin="999999998\n", stdout="NO\n"),
                dict(stdin="1000000000\n", stdout="YES\n")]),
    dict(id="lr-074", num=74, part="I", topic="while", level=1, mode="stdin",
         title="Đếm #1",
         statement=r'''
Cho số nguyên dương `n`. Hãy đếm xem có bao nhiêu số chính phương dương (1, 4, 9, 16, ...) nhỏ hơn
hoặc bằng `n`.

**Input:** một số nguyên `n` (1 ≤ n ≤ 10^9).

**Output:** số lượng số chính phương dương `≤ n`.
''',
         samples=1,
         starter=r'''
# Các số chính phương dương <= n là 1², 2², ..., k² với k² <= n
# Tìm k lớn nhất như vậy
''',
         solution=r'''
n = int(input())
k = 0
while (k + 1) * (k + 1) <= n:   # còn bình phương tiếp theo <= n thì đếm thêm
    k += 1
print(k)
''',
         hints=["Với n = 10: các số chính phương dương ≤ 10 là 1, 4, 9, có 3 số.",
                "Các số đó là 1², 2², ..., k² với k là số lớn nhất mà k² ≤ n, nên đáp án chính là k (phần nguyên của √n).",
                "Không cần duyệt mọi số từ 1 đến n (10^9 số): chỉ tăng k khi `(k + 1) * (k + 1) <= n`, khoảng 31 623 bước; hoặc dùng `math.isqrt(n)`."],
         explain=r'''
Số chính phương dương thứ `k` là `k²`, nên số lượng số chính phương `≤ n` bằng `k` lớn nhất thỏa `k² ≤ n`,
tức `⌊√n⌋`. Vòng lặp tăng `k` tối đa khoảng 31 623 lần; cách gọn nhất là `print(math.isqrt(n))`.
Duyệt từng số từ 1 đến n và kiểm tra chính phương thì đúng nhưng với n = 10^9 quá chậm.
''',
         tests=[dict(stdin="10\n", stdout="3\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="3\n", stdout="1\n"),
                dict(stdin="4\n", stdout="2\n"),
                dict(stdin="100\n", stdout="10\n"),
                dict(stdin="999950883\n", stdout="31621\n"),
                dict(stdin="999950884\n", stdout="31622\n"),
                dict(stdin="1000000000\n", stdout="31622\n")]),
    dict(id="lr-075", num=75, part="I", topic="loop", level=2, mode="stdin",
         title="Đếm #2",
         statement=r'''
Cho số nguyên dương `n`. Hãy đếm xem có bao nhiêu số nguyên tố nhỏ hơn hoặc bằng `n`.

**Input:** một số nguyên `n` (1 ≤ n ≤ 100000).

**Output:** số lượng số nguyên tố `≤ n`.
''',
         samples=1,
         starter=r'''
# Viết hàm kiểm tra số nguyên tố (thử ước tới căn bậc hai)
# Duyệt từ 2 đến n, đếm các số nguyên tố
''',
         solution=r'''
def la_nguyen_to(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True


n = int(input())
dem = 0
for x in range(2, n + 1):
    if la_nguyen_to(x):
        dem += 1
print(dem)
''',
         hints=["Với n = 10: các số nguyên tố là 2, 3, 5, 7, có 4 số. Lưu ý 1 không phải số nguyên tố.",
                "Viết hàm `la_nguyen_to(x)` thử chia x cho các số từ 2 tới √x, rồi duyệt x từ 2 đến n và đếm.",
                "Thử ước tới `x - 1` sẽ quá chậm với n = 100000; dừng khi `i * i > x` thì nhanh hơn hàng trăm lần."],
         explain=r'''
Mỗi số x được kiểm tra bằng tối đa √x phép chia, tổng cộng vài triệu phép tính với n = 10^5, đủ nhanh.
Cách nhanh hơn nữa là **sàng Eratosthenes**: tạo list đánh dấu `True` cho 0..n, với mỗi số nguyên tố p
gạch bỏ các bội `p*p, p*p + p, ...`, cuối cùng đếm các ô còn `True`. Sách ghi n ≤ 10^9, nhưng đếm số
nguyên tố tới 10^9 cần thuật toán nâng cao (kể cả trong C), nên ở đây giới hạn n ≤ 10^5.
''',
         tests=[dict(stdin="10\n", stdout="4\n"),
                dict(stdin="1\n", stdout="0\n"),
                dict(stdin="2\n", stdout="1\n"),
                dict(stdin="3\n", stdout="2\n"),
                dict(stdin="100\n", stdout="25\n"),
                dict(stdin="1000\n", stdout="168\n"),
                dict(stdin="50000\n", stdout="5133\n"),
                dict(stdin="100000\n", stdout="9592\n")]),
    dict(id="lr-076", num=76, part="I", topic="list", level=1, mode="stdin",
         title="Đếm #3",
         statement=r'''
Cho dãy `A` gồm `n` số nguyên dương. Hãy đếm xem trong dãy có bao nhiêu số là số chính phương.

**Input:**
- Dòng 1: số nguyên dương `n` (1 ≤ n ≤ 100).
- Dòng 2: `n` số nguyên dương `a1, a2, ..., an` (1 ≤ ai ≤ 1000000), cách nhau dấu cách.

**Output:** số lượng số chính phương trong dãy.
''',
         samples=1,
         starter=r'''
# Đọc n và dãy số
# Với mỗi số x, kiểm tra x có phải số chính phương (căn nguyên bình phương lại bằng x) rồi đếm
''',
         solution=r'''
import math

n = int(input())
a = list(map(int, input().split()))
dem = 0
for x in a:
    r = math.isqrt(x)
    if r * r == x:
        dem += 1
print(dem)
''',
         hints=["Dãy 1, 2, 3, 4, 5 có hai số chính phương là 1 và 4.",
                "Dùng lại cách kiểm tra của bài Số chính phương #1 cho từng phần tử: `r = math.isqrt(x)`, chính phương khi `r * r == x`.",
                "Khởi tạo `dem = 0` trước vòng lặp `for x in a`, tăng `dem` khi gặp số chính phương."],
         explain=r'''
Bài kết hợp mẫu "đếm theo điều kiện" với phép kiểm tra số chính phương. `math.isqrt` cho căn nguyên
chính xác nên không lo sai số. Có thể tách phép kiểm tra thành hàm `la_chinh_phuong(x)` cho dễ đọc.
Lỗi hay gặp: viết `x ** 0.5 == int(x ** 0.5)`, đúng trong giới hạn này nhưng phụ thuộc số thực.
''',
         tests=[dict(stdin="5\n1 2 3 4 5\n", stdout="2\n"),
                dict(stdin="1\n1\n", stdout="1\n"),
                dict(stdin="1\n2\n", stdout="0\n"),
                dict(stdin="6\n1000000 999999 998001 4 15 16\n", stdout="4\n"),
                dict(stdin="3\n7 7 7\n", stdout="0\n"),
                dict(stdin="100\n2 5 9 17 26 36 50 65 81 101 122 144 170 197 225 257 290 324 362 401 441 485 530 576 626 677 729 785 842 900 962 1025 1089 1157 1226 1296 1370 1445 1521 1601 1682 1764 1850 1937 2025 2117 2210 2304 2402 2501 2601 2705 2810 2916 3026 3137 3249 3365 3482 3600 3722 3845 3969 4097 4226 4356 4490 4625 4761 4901 5042 5184 5330 5477 5625 5777 5930 6084 6242 6401 6561 6725 6890 7056 7226 7397 7569 7745 7922 8100 8282 8465 8649 8837 9026 9216 9410 9605 9801 10001\n", stdout="33\n")]),
    dict(id="lr-077", num=77, part="I", topic="list", level=1, mode="stdin",
         title="Đếm #4",
         statement=r'''
Cho dãy `A` gồm `n` số nguyên dương. Hãy đếm xem trong dãy có bao nhiêu số là số nguyên tố.

**Input:**
- Dòng 1: số nguyên dương `n` (1 ≤ n ≤ 1000).
- Dòng 2: `n` số nguyên dương `a1, a2, ..., an` (1 ≤ ai ≤ 1000000), cách nhau dấu cách.

**Output:** số lượng số nguyên tố trong dãy.
''',
         samples=1,
         starter=r'''
# Viết hàm kiểm tra số nguyên tố
# Đọc dãy, đếm các phần tử là số nguyên tố
''',
         solution=r'''
def la_nguyen_to(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True


n = int(input())
a = list(map(int, input().split()))
dem = 0
for x in a:
    if la_nguyen_to(x):
        dem += 1
print(dem)
''',
         hints=["Dãy 1, 2, 3, 4, 5 có ba số nguyên tố: 2, 3, 5 (1 không phải số nguyên tố).",
                "Viết hàm `la_nguyen_to(x)` (thử ước từ 2 tới √x) rồi đếm các phần tử làm hàm trả về `True`.",
                "Mỗi lần kiểm tra tốn tối đa khoảng 1000 phép chia (vì √10^6 = 1000), 1000 phần tử vẫn chạy nhanh. Nhớ trả về `False` cho x = 1."],
         explain=r'''
Hàm kiểm tra nguyên tố thử ước tới `√x` là đủ: nếu `x` có ước lớn hơn `√x` thì nó cũng có ước tương ứng
nhỏ hơn `√x`. Tổng khối lượng tối đa khoảng 10^6 phép chia. Lỗi hay gặp nhất là coi 1 là số nguyên tố,
hoặc dùng `range(2, int(x ** 0.5))` thiếu `+ 1` nên coi 4, 9, 25 là số nguyên tố.
''',
         tests=[dict(stdin="5\n1 2 3 4 5\n", stdout="3\n"),
                dict(stdin="1\n1\n", stdout="0\n"),
                dict(stdin="1\n999983\n", stdout="1\n"),
                dict(stdin="4\n1000000 999999 999983 2\n", stdout="2\n"),
                dict(stdin="6\n9 15 21 25 49 91\n", stdout="0\n"),
                dict(stdin="1000\n999000 999001 999002 999003 999004 999005 999006 999007 999008 999009 999010 999011 999012 999013 999014 999015 999016 999017 999018 999019 999020 999021 999022 999023 999024 999025 999026 999027 999028 999029 999030 999031 999032 999033 999034 999035 999036 999037 999038 999039 999040 999041 999042 999043 999044 999045 999046 999047 999048 999049 999050 999051 999052 999053 999054 999055 999056 999057 999058 999059 999060 999061 999062 999063 999064 999065 999066 999067 999068 999069 999070 999071 999072 999073 999074 999075 999076 999077 999078 999079 999080 999081 999082 999083 999084 999085 999086 999087 999088 999089 999090 999091 999092 999093 999094 999095 999096 999097 999098 999099 999100 999101 999102 999103 999104 999105 999106 999107 999108 999109 999110 999111 999112 999113 999114 999115 999116 999117 999118 999119 999120 999121 999122 999123 999124 999125 999126 999127 999128 999129 999130 999131 999132 999133 999134 999135 999136 999137 999138 999139 999140 999141 999142 999143 999144 999145 999146 999147 999148 999149 999150 999151 999152 999153 999154 999155 999156 999157 999158 999159 999160 999161 999162 999163 999164 999165 999166 999167 999168 999169 999170 999171 999172 999173 999174 999175 999176 999177 999178 999179 999180 999181 999182 999183 999184 999185 999186 999187 999188 999189 999190 999191 999192 999193 999194 999195 999196 999197 999198 999199 999200 999201 999202 999203 999204 999205 999206 999207 999208 999209 999210 999211 999212 999213 999214 999215 999216 999217 999218 999219 999220 999221 999222 999223 999224 999225 999226 999227 999228 999229 999230 999231 999232 999233 999234 999235 999236 999237 999238 999239 999240 999241 999242 999243 999244 999245 999246 999247 999248 999249 999250 999251 999252 999253 999254 999255 999256 999257 999258 999259 999260 999261 999262 999263 999264 999265 999266 999267 999268 999269 999270 999271 999272 999273 999274 999275 999276 999277 999278 999279 999280 999281 999282 999283 999284 999285 999286 999287 999288 999289 999290 999291 999292 999293 999294 999295 999296 999297 999298 999299 999300 999301 999302 999303 999304 999305 999306 999307 999308 999309 999310 999311 999312 999313 999314 999315 999316 999317 999318 999319 999320 999321 999322 999323 999324 999325 999326 999327 999328 999329 999330 999331 999332 999333 999334 999335 999336 999337 999338 999339 999340 999341 999342 999343 999344 999345 999346 999347 999348 999349 999350 999351 999352 999353 999354 999355 999356 999357 999358 999359 999360 999361 999362 999363 999364 999365 999366 999367 999368 999369 999370 999371 999372 999373 999374 999375 999376 999377 999378 999379 999380 999381 999382 999383 999384 999385 999386 999387 999388 999389 999390 999391 999392 999393 999394 999395 999396 999397 999398 999399 999400 999401 999402 999403 999404 999405 999406 999407 999408 999409 999410 999411 999412 999413 999414 999415 999416 999417 999418 999419 999420 999421 999422 999423 999424 999425 999426 999427 999428 999429 999430 999431 999432 999433 999434 999435 999436 999437 999438 999439 999440 999441 999442 999443 999444 999445 999446 999447 999448 999449 999450 999451 999452 999453 999454 999455 999456 999457 999458 999459 999460 999461 999462 999463 999464 999465 999466 999467 999468 999469 999470 999471 999472 999473 999474 999475 999476 999477 999478 999479 999480 999481 999482 999483 999484 999485 999486 999487 999488 999489 999490 999491 999492 999493 999494 999495 999496 999497 999498 999499 999500 999501 999502 999503 999504 999505 999506 999507 999508 999509 999510 999511 999512 999513 999514 999515 999516 999517 999518 999519 999520 999521 999522 999523 999524 999525 999526 999527 999528 999529 999530 999531 999532 999533 999534 999535 999536 999537 999538 999539 999540 999541 999542 999543 999544 999545 999546 999547 999548 999549 999550 999551 999552 999553 999554 999555 999556 999557 999558 999559 999560 999561 999562 999563 999564 999565 999566 999567 999568 999569 999570 999571 999572 999573 999574 999575 999576 999577 999578 999579 999580 999581 999582 999583 999584 999585 999586 999587 999588 999589 999590 999591 999592 999593 999594 999595 999596 999597 999598 999599 999600 999601 999602 999603 999604 999605 999606 999607 999608 999609 999610 999611 999612 999613 999614 999615 999616 999617 999618 999619 999620 999621 999622 999623 999624 999625 999626 999627 999628 999629 999630 999631 999632 999633 999634 999635 999636 999637 999638 999639 999640 999641 999642 999643 999644 999645 999646 999647 999648 999649 999650 999651 999652 999653 999654 999655 999656 999657 999658 999659 999660 999661 999662 999663 999664 999665 999666 999667 999668 999669 999670 999671 999672 999673 999674 999675 999676 999677 999678 999679 999680 999681 999682 999683 999684 999685 999686 999687 999688 999689 999690 999691 999692 999693 999694 999695 999696 999697 999698 999699 999700 999701 999702 999703 999704 999705 999706 999707 999708 999709 999710 999711 999712 999713 999714 999715 999716 999717 999718 999719 999720 999721 999722 999723 999724 999725 999726 999727 999728 999729 999730 999731 999732 999733 999734 999735 999736 999737 999738 999739 999740 999741 999742 999743 999744 999745 999746 999747 999748 999749 999750 999751 999752 999753 999754 999755 999756 999757 999758 999759 999760 999761 999762 999763 999764 999765 999766 999767 999768 999769 999770 999771 999772 999773 999774 999775 999776 999777 999778 999779 999780 999781 999782 999783 999784 999785 999786 999787 999788 999789 999790 999791 999792 999793 999794 999795 999796 999797 999798 999799 999800 999801 999802 999803 999804 999805 999806 999807 999808 999809 999810 999811 999812 999813 999814 999815 999816 999817 999818 999819 999820 999821 999822 999823 999824 999825 999826 999827 999828 999829 999830 999831 999832 999833 999834 999835 999836 999837 999838 999839 999840 999841 999842 999843 999844 999845 999846 999847 999848 999849 999850 999851 999852 999853 999854 999855 999856 999857 999858 999859 999860 999861 999862 999863 999864 999865 999866 999867 999868 999869 999870 999871 999872 999873 999874 999875 999876 999877 999878 999879 999880 999881 999882 999883 999884 999885 999886 999887 999888 999889 999890 999891 999892 999893 999894 999895 999896 999897 999898 999899 999900 999901 999902 999903 999904 999905 999906 999907 999908 999909 999910 999911 999912 999913 999914 999915 999916 999917 999918 999919 999920 999921 999922 999923 999924 999925 999926 999927 999928 999929 999930 999931 999932 999933 999934 999935 999936 999937 999938 999939 999940 999941 999942 999943 999944 999945 999946 999947 999948 999949 999950 999951 999952 999953 999954 999955 999956 999957 999958 999959 999960 999961 999962 999963 999964 999965 999966 999967 999968 999969 999970 999971 999972 999973 999974 999975 999976 999977 999978 999979 999980 999981 999982 999983 999984 999985 999986 999987 999988 999989 999990 999991 999992 999993 999994 999995 999996 999997 999998 999999\n", stdout="65\n")]),
]

PROBLEMS += [
    dict(id="lr-078", num=78, part="I", topic="func", level=1, mode="stdin",
         title="Đếm #5",
         statement=r'''
Một số nguyên dương được gọi là **số may mắn** nếu nó chia hết cho tổng các chữ số của nó. Cho dãy `A`
gồm `n` số nguyên dương, hãy đếm xem trong dãy có bao nhiêu số may mắn.

**Input:**
- Dòng 1: số nguyên dương `n` (1 ≤ n ≤ 1000).
- Dòng 2: `n` số nguyên dương `a1, a2, ..., an` (1 ≤ ai ≤ 1000000), cách nhau dấu cách.

**Output:** số lượng số may mắn trong dãy.
''',
         samples=1,
         starter=r'''
# Viết hàm tính tổng chữ số của một số
# Đếm các phần tử x có x % tong_chu_so(x) == 0
''',
         solution=r'''
def tong_chu_so(x):
    tong = 0
    while x > 0:
        tong += x % 10
        x //= 10
    return tong


n = int(input())
a = list(map(int, input().split()))
dem = 0
for x in a:
    if x % tong_chu_so(x) == 0:
        dem += 1
print(dem)
''',
         hints=["Dãy 1, 12, 3, 14, 5: số 1, 3, 5 chia hết cho chính nó, 12 chia hết cho 3, còn 14 không chia hết cho 5. Có 4 số may mắn.",
                "Viết hàm `tong_chu_so(x)` trả về tổng chữ số; biến `x` bên trong hàm là bản sao nên tách chữ số không làm hỏng phần tử của dãy.",
                "Duyệt `for x in a`, đếm khi `x % tong_chu_so(x) == 0`."],
         explain=r'''
Tách phần tính tổng chữ số thành hàm giúp chương trình chính chỉ còn mẫu "đếm theo điều kiện". Gán lại
`x` bên trong hàm không ảnh hưởng tới biến bên ngoài, nên không cần tạo bản sao như ở bài Số may mắn.
Vì mọi ai ≥ 1 nên tổng chữ số luôn ≥ 1, không chia cho 0. Cách khác cho hàm:
`sum(int(c) for c in str(x))`.
''',
         tests=[dict(stdin="5\n1 12 3 14 5\n", stdout="4\n"),
                dict(stdin="1\n1000000\n", stdout="1\n"),
                dict(stdin="1\n19\n", stdout="0\n"),
                dict(stdin="4\n10 11 12 13\n", stdout="2\n"),
                dict(stdin="5\n999999 99999 9999 999 99\n", stdout="1\n"),
                dict(stdin="1000\n1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 102 103 104 105 106 107 108 109 110 111 112 113 114 115 116 117 118 119 120 121 122 123 124 125 126 127 128 129 130 131 132 133 134 135 136 137 138 139 140 141 142 143 144 145 146 147 148 149 150 151 152 153 154 155 156 157 158 159 160 161 162 163 164 165 166 167 168 169 170 171 172 173 174 175 176 177 178 179 180 181 182 183 184 185 186 187 188 189 190 191 192 193 194 195 196 197 198 199 200 201 202 203 204 205 206 207 208 209 210 211 212 213 214 215 216 217 218 219 220 221 222 223 224 225 226 227 228 229 230 231 232 233 234 235 236 237 238 239 240 241 242 243 244 245 246 247 248 249 250 251 252 253 254 255 256 257 258 259 260 261 262 263 264 265 266 267 268 269 270 271 272 273 274 275 276 277 278 279 280 281 282 283 284 285 286 287 288 289 290 291 292 293 294 295 296 297 298 299 300 301 302 303 304 305 306 307 308 309 310 311 312 313 314 315 316 317 318 319 320 321 322 323 324 325 326 327 328 329 330 331 332 333 334 335 336 337 338 339 340 341 342 343 344 345 346 347 348 349 350 351 352 353 354 355 356 357 358 359 360 361 362 363 364 365 366 367 368 369 370 371 372 373 374 375 376 377 378 379 380 381 382 383 384 385 386 387 388 389 390 391 392 393 394 395 396 397 398 399 400 401 402 403 404 405 406 407 408 409 410 411 412 413 414 415 416 417 418 419 420 421 422 423 424 425 426 427 428 429 430 431 432 433 434 435 436 437 438 439 440 441 442 443 444 445 446 447 448 449 450 451 452 453 454 455 456 457 458 459 460 461 462 463 464 465 466 467 468 469 470 471 472 473 474 475 476 477 478 479 480 481 482 483 484 485 486 487 488 489 490 491 492 493 494 495 496 497 498 499 500 501 502 503 504 505 506 507 508 509 510 511 512 513 514 515 516 517 518 519 520 521 522 523 524 525 526 527 528 529 530 531 532 533 534 535 536 537 538 539 540 541 542 543 544 545 546 547 548 549 550 551 552 553 554 555 556 557 558 559 560 561 562 563 564 565 566 567 568 569 570 571 572 573 574 575 576 577 578 579 580 581 582 583 584 585 586 587 588 589 590 591 592 593 594 595 596 597 598 599 600 601 602 603 604 605 606 607 608 609 610 611 612 613 614 615 616 617 618 619 620 621 622 623 624 625 626 627 628 629 630 631 632 633 634 635 636 637 638 639 640 641 642 643 644 645 646 647 648 649 650 651 652 653 654 655 656 657 658 659 660 661 662 663 664 665 666 667 668 669 670 671 672 673 674 675 676 677 678 679 680 681 682 683 684 685 686 687 688 689 690 691 692 693 694 695 696 697 698 699 700 701 702 703 704 705 706 707 708 709 710 711 712 713 714 715 716 717 718 719 720 721 722 723 724 725 726 727 728 729 730 731 732 733 734 735 736 737 738 739 740 741 742 743 744 745 746 747 748 749 750 751 752 753 754 755 756 757 758 759 760 761 762 763 764 765 766 767 768 769 770 771 772 773 774 775 776 777 778 779 780 781 782 783 784 785 786 787 788 789 790 791 792 793 794 795 796 797 798 799 800 801 802 803 804 805 806 807 808 809 810 811 812 813 814 815 816 817 818 819 820 821 822 823 824 825 826 827 828 829 830 831 832 833 834 835 836 837 838 839 840 841 842 843 844 845 846 847 848 849 850 851 852 853 854 855 856 857 858 859 860 861 862 863 864 865 866 867 868 869 870 871 872 873 874 875 876 877 878 879 880 881 882 883 884 885 886 887 888 889 890 891 892 893 894 895 896 897 898 899 900 901 902 903 904 905 906 907 908 909 910 911 912 913 914 915 916 917 918 919 920 921 922 923 924 925 926 927 928 929 930 931 932 933 934 935 936 937 938 939 940 941 942 943 944 945 946 947 948 949 950 951 952 953 954 955 956 957 958 959 960 961 962 963 964 965 966 967 968 969 970 971 972 973 974 975 976 977 978 979 980 981 982 983 984 985 986 987 988 989 990 991 992 993 994 995 996 997 998 999 1000\n", stdout="213\n")]),
    dict(id="lr-079", num=79, part="I", topic="loop", level=1, mode="stdin",
         title="Tổng ước",
         statement=r'''
Cho số nguyên dương `n`. Hãy tính tổng tất cả các ước dương của `n` (kể cả 1 và chính `n`).

**Input:** một số nguyên `n` (1 ≤ n ≤ 1000000).

**Output:** tổng các ước của `n`.
''',
         samples=1,
         starter=r'''
# Duyệt d từ 1 đến n
# Nếu n chia hết cho d thì cộng d vào tổng
''',
         solution=r'''
n = int(input())
tong = 0
for d in range(1, n + 1):
    if n % d == 0:
        tong += d
print(tong)
''',
         hints=["Các ước của 6 là 1, 2, 3, 6, tổng bằng 12.",
                "Duyệt d từ 1 đến n, cộng d vào tổng khi `n % d == 0` (mẫu tích lũy có điều kiện).",
                "Với n ≤ 10^6 vòng lặp này đủ nhanh. Muốn nhanh hơn: chỉ duyệt d tới √n, mỗi ước d cho thêm ước `n // d` (cẩn thận đừng cộng hai lần khi d = n // d)."],
         explain=r'''
Duyệt mọi `d` từ 1 đến `n` là cách trực tiếp nhất và chạy dưới một giây với n = 10^6. Cách tối ưu:
các ước đi theo cặp `(d, n // d)` với `d ≤ √n`, nên chỉ cần khoảng 1000 bước; khi `n` là số chính phương
thì ước `√n` chỉ được cộng một lần. Lỗi hay gặp: dùng `range(1, n)` nên quên cộng chính `n`.
''',
         tests=[dict(stdin="6\n", stdout="12\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="3\n"),
                dict(stdin="12\n", stdout="28\n"),
                dict(stdin="16\n", stdout="31\n"),
                dict(stdin="997\n", stdout="998\n"),
                dict(stdin="720720\n", stdout="3249792\n"),
                dict(stdin="999983\n", stdout="999984\n"),
                dict(stdin="1000000\n", stdout="2480437\n")]),
    dict(id="lr-080", num=80, part="I", topic="expr", level=1, mode="stdin",
         title="Giờ : phút : giây",
         statement=r'''
Cho số nguyên dương `n` là một khoảng thời gian tính bằng giây. Hãy đổi `n` giây ra giờ, phút, giây.

**Input:** một số nguyên `n` (1 ≤ n ≤ 80000).

**Output:** một dòng theo mẫu `xx:yy:zz`, trong đó `xx` là số giờ, `yy` là số phút, `zz` là số giây,
mỗi phần đúng 2 chữ số (thêm số 0 phía trước nếu cần).
''',
         samples=1,
         starter=r'''
# giờ = n // 3600, phút = phần dư sau khi bỏ giờ chia cho 60, giây = n % 60
# In theo mẫu xx:yy:zz, mỗi phần 2 chữ số
''',
         solution=r'''
n = int(input())
gio = n // 3600
phut = n % 3600 // 60
giay = n % 60
print(f"{gio:02d}:{phut:02d}:{giay:02d}")
''',
         hints=["4000 giây = 1 giờ (3600 giây), còn 400 giây = 6 phút 40 giây, nên in `01:06:40`.",
                "Số giờ là `n // 3600`; phần còn lại `n % 3600` đổi ra phút bằng `// 60`; số giây là `n % 60`.",
                "Định dạng `f\"{x:02d}\"` in số nguyên đủ 2 chữ số, thêm 0 phía trước (`1` thành `01`)."],
         explain=r'''
Một giờ có 3600 giây và một phút có 60 giây, nên dùng `//` và `%` để tách lần lượt từng đơn vị.
Với n ≤ 80000 thì số giờ không quá 22, luôn vừa 2 chữ số. Định dạng `:02d` tương đương `%02d` của C.
Lỗi hay gặp: tính phút bằng `n // 60` (quên bỏ phần giờ) hoặc in `1:6:40` thiếu số 0.
''',
         tests=[dict(stdin="4000\n", stdout="01:06:40\n"),
                dict(stdin="1\n", stdout="00:00:01\n"),
                dict(stdin="59\n", stdout="00:00:59\n"),
                dict(stdin="60\n", stdout="00:01:00\n"),
                dict(stdin="3599\n", stdout="00:59:59\n"),
                dict(stdin="3600\n", stdout="01:00:00\n"),
                dict(stdin="45296\n", stdout="12:34:56\n"),
                dict(stdin="80000\n", stdout="22:13:20\n")]),
    dict(id="lr-081", num=81, part="I", topic="io", level=1, mode="stdin",
         title="Ghép số",
         statement=r'''
Cho hai số nguyên dương `a` và `b`. Ghép `a` và `b` (viết `b` ngay sau `a`) thành số `c`, rồi in các chữ
số của `c` theo thứ tự ngược lại. In **đủ mọi chữ số**, kể cả các chữ số 0 đứng đầu sau khi đảo
(ví dụ c = 10100 thì in `00101`).

**Input:** một dòng gồm hai số nguyên `a b` (1 ≤ a, b ≤ 10000).

**Output:** các chữ số của `c` theo thứ tự ngược lại, viết liền nhau.
''',
         samples=1,
         starter=r'''
# Chuyển a, b thành chuỗi rồi nối lại thành c
# In c theo thứ tự ngược
''',
         solution=r'''
a, b = map(int, input().split())
c = str(a) + str(b)        # ghép bằng nối chuỗi: 34 và 56 thành "3456"
print(c[::-1])             # đảo ngược chuỗi
''',
         hints=["Ghép 34 và 56 được 3456; đọc ngược lại là 6543.",
                "Cách dễ nhất trong Python là làm việc với chuỗi: `str(a) + str(b)` là phép nối chuỗi, khác hẳn `a + b`.",
                "Đảo chuỗi bằng `c[::-1]`. Không đổi kết quả về `int`, vì như vậy sẽ mất các số 0 ở đầu (`00101` thành `101`)."],
         explain=r'''
Ghép số chính là nối chuỗi, và đảo chữ số là đảo chuỗi, nên lời giải chỉ hai dòng. Nếu làm bằng số học
như trong C: `c = a * 10**k + b` với `k` là số chữ số của `b`, rồi in lần lượt `c % 10` và `c //= 10`
tới khi `c = 0`; cách này cũng in đủ các số 0. Đề quy định in đủ chữ số 0 ở đầu để đáp án duy nhất.
''',
         tests=[dict(stdin="34 56\n", stdout="6543\n"),
                dict(stdin="1 1\n", stdout="11\n"),
                dict(stdin="10 100\n", stdout="00101\n"),
                dict(stdin="10000 10000\n", stdout="0000100001\n"),
                dict(stdin="9 87\n", stdout="789\n"),
                dict(stdin="120 3\n", stdout="3021\n"),
                dict(stdin="5 10\n", stdout="015\n")]),
    dict(id="lr-082", num=82, part="I", topic="loop", level=2, mode="stdin",
         title="Tích lấy dư",
         statement=r'''
Cho ba số nguyên dương `a`, `b`, `c`. Hãy tính số dư khi chia tích các số nguyên trong đoạn `[a, b]`
(tức a·(a + 1)·...·b) cho `c`.

**Input:** một dòng gồm ba số nguyên `a b c` (1 ≤ a ≤ b ≤ 10^5, 1 ≤ c ≤ 10^9).

**Output:** số dư tìm được.
''',
         samples=1,
         starter=r'''
# Nhân dồn các số từ a đến b
# Sau mỗi phép nhân lấy % c để số luôn nhỏ
''',
         solution=r'''
a, b, c = map(int, input().split())
kq = 1
for x in range(a, b + 1):
    kq = kq * x % c        # lấy dư ngay sau mỗi phép nhân
print(kq)
''',
         hints=["Với `5 10 11`: 5·6·7·8·9·10 = 151200, chia 11 dư 5.",
                "Tính chất: (x · y) % c = ((x % c) · y) % c, nên có thể lấy dư sau **mỗi** phép nhân mà kết quả không đổi.",
                "Nếu nhân hết rồi mới lấy dư, tích của 10^5 số có hàng trăm nghìn chữ số và chương trình rất chậm. Viết `kq = kq * x % c` trong vòng lặp."],
         explain=r'''
Nhờ tính chất của phép chia lấy dư, giữ `kq` luôn nhỏ hơn `c` không làm thay đổi kết quả cuối, và mỗi
phép nhân chỉ trên số nhỏ (dưới 10^14). Trong C đây là cách bắt buộc để tránh tràn số; trong Python số
nguyên không tràn, nhưng nhân số khổng lồ rất chậm. Khi c = 1 mọi số dư đều là 0, vòng lặp tự cho kết quả
đúng vì luôn chạy ít nhất một lần.
''',
         tests=[dict(stdin="5 10 11\n", stdout="5\n"),
                dict(stdin="1 1 1\n", stdout="0\n"),
                dict(stdin="7 7 100\n", stdout="7\n"),
                dict(stdin="3 5 7\n", stdout="4\n"),
                dict(stdin="1 10 1000000000\n", stdout="3628800\n"),
                dict(stdin="1 20 1000000000\n", stdout="176640000\n"),
                dict(stdin="1 100000 999999937\n", stdout="191563943\n"),
                dict(stdin="99990 100000 999999999\n", stdout="19772991\n")]),
    dict(id="lr-083", num=83, part="I", topic="list", level=1, mode="stdin",
         title="Trọng số",
         statement=r'''
Cho dãy số nguyên dương `A = (a1, a2, ..., an)`. Trọng số của dãy được tính bằng
`C = 1·a1 + 2·a2 + ... + n·an` (mỗi phần tử nhân với vị trí của nó, vị trí đánh số từ 1). Hãy tính `C`.

**Input:**
- Dòng 1: số nguyên dương `n` (1 ≤ n ≤ 1000).
- Dòng 2: `n` số nguyên dương `a1, a2, ..., an` (1 ≤ ai ≤ 1000000), cách nhau dấu cách.

**Output:** trọng số `C` của dãy.
''',
         samples=1,
         starter=r'''
# Đọc n và dãy số
# Cộng dồn (vị trí * giá trị), vị trí bắt đầu từ 1
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
c = 0
for i in range(n):
    c += (i + 1) * a[i]    # chỉ số trong list bắt đầu từ 0, vị trí trong đề bắt đầu từ 1
print(c)
''',
         hints=["Với dãy 4 3 2 5: 1·4 + 2·3 + 3·2 + 4·5 = 4 + 6 + 6 + 20 = 36.",
                "Duyệt theo chỉ số `i` và cộng dồn `vị trí × a[i]`.",
                "Bẫy lệch chỉ số: list của Python đánh số từ 0, nên vị trí trong đề là `i + 1`. Có thể dùng `enumerate(a, start=1)` để có luôn vị trí từ 1."],
         explain=r'''
Đây là mẫu cộng dồn, chỉ khác là mỗi số hạng nhân thêm vị trí. Lỗi hay gặp nhất là nhân với `i` thay
vì `i + 1` (kết quả thiếu đúng bằng tổng các phần tử). Cách viết gọn:
`print(sum(i * x for i, x in enumerate(a, start=1)))`. Giá trị lớn nhất khoảng 5·10^11, Python không lo
tràn số (trong C phải dùng `long long`).
''',
         tests=[dict(stdin="4\n4 3 2 5\n", stdout="36\n"),
                dict(stdin="1\n7\n", stdout="7\n"),
                dict(stdin="3\n1 1 1\n", stdout="6\n"),
                dict(stdin="5\n5 4 3 2 1\n", stdout="35\n"),
                dict(stdin="6\n1000000 1 1000000 1 1000000 1\n", stdout="9000012\n"),
                dict(stdin="1000\n1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000\n", stdout="500500000000\n")]),
    dict(id="lr-084", num=84, part="I", topic="while", level=1, mode="stdin",
         title="Chuyển số",
         statement=r'''
Cho số nguyên dương `n` ở hệ thập phân. Hãy viết `n` ở hệ nhị phân (cơ số 2).

**Input:** một số nguyên `n` (1 ≤ n ≤ 10000).

**Output:** biểu diễn nhị phân của `n` (không có chữ số 0 thừa ở đầu).
''',
         samples=1,
         starter=r'''
# Chia n cho 2 liên tiếp, ghi lại các số dư
# Các số dư đọc theo thứ tự ngược lại chính là biểu diễn nhị phân
''',
         solution=r'''
n = int(input())
s = ""
while n > 0:
    s = str(n % 2) + s     # số dư mới nhất là chữ số đứng trước
    n //= 2
print(s)
''',
         hints=["5 chia 2 được 2 dư 1; 2 chia 2 được 1 dư 0; 1 chia 2 được 0 dư 1. Đọc các số dư từ dưới lên: 101.",
                "Lặp `while n > 0`: lấy `n % 2` là chữ số nhị phân cuối, rồi `n //= 2`.",
                "Chữ số tìm được sau lại đứng **trước**, nên ghép `s = str(n % 2) + s` (thêm vào đầu chuỗi). Python cũng có sẵn `bin(n)[2:]`."],
         explain=r'''
Mỗi phép chia cho 2 tách ra chữ số nhị phân hàng thấp nhất còn lại, nên các số dư theo thứ tự ngược chính
là biểu diễn nhị phân. Thêm chữ số vào **đầu** chuỗi giúp không phải đảo ngược ở cuối. Có thể kiểm tra
bằng hàm có sẵn `bin(n)` (trả về `'0b101'`, cần bỏ 2 ký tự đầu) hoặc `format(n, "b")`.
''',
         tests=[dict(stdin="5\n", stdout="101\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="10\n"),
                dict(stdin="6\n", stdout="110\n"),
                dict(stdin="8\n", stdout="1000\n"),
                dict(stdin="255\n", stdout="11111111\n"),
                dict(stdin="1023\n", stdout="1111111111\n"),
                dict(stdin="10000\n", stdout="10011100010000\n")]),
    dict(id="lr-085", num=85, part="I", topic="loop", level=1, mode="stdin",
         title="Chuyển số 2",
         statement=r'''
Cho số nguyên dương `n` viết ở hệ nhị phân. Hãy đổi `n` sang hệ thập phân.

**Input:** một dòng là biểu diễn nhị phân của `n` (chỉ gồm chữ số 0 và 1, bắt đầu bằng 1). Nếu đọc dãy
chữ số này như một số thập phân thì nó không vượt quá 10^30, tức là có không quá 31 chữ số.

**Output:** giá trị của `n` ở hệ thập phân.
''',
         samples=1,
         starter=r'''
# Đọc xâu nhị phân
# Duyệt từ trái sang phải: n = n * 2 + chữ số hiện tại
''',
         solution=r'''
s = input().strip()
n = 0
for ch in s:
    n = n * 2 + int(ch)    # dịch sang trái một chữ số nhị phân rồi thêm chữ số mới
print(n)
''',
         hints=["101 (nhị phân) = 1·4 + 0·2 + 1·1 = 5.",
                "Đọc dữ liệu dưới dạng **chuỗi** rồi xử lý từng ký tự: `int(\"101\")` cho một trăm lẻ một chứ không phải 5 (và trong C, số có 31 chữ số không vừa kiểu số nguyên nào).",
                "Duyệt từng ký tự từ trái sang phải và cập nhật `n = n * 2 + int(ch)` (lược đồ Horner). Kiểm tra: 1 → 2·1 + 0 = 2 → 2·2 + 1 = 5."],
         explain=r'''
Mỗi khi thêm một chữ số vào bên phải, giá trị cũ được nhân 2 (như số thập phân thêm chữ số thì nhân 10),
nên `n = n * 2 + chữ_số` cho đúng giá trị. Kết quả lớn nhất khoảng 2^30, rất nhỏ. Python có sẵn
`int(s, 2)` làm đúng việc này. Lỗi hay gặp: đọc `int(input())` rồi tách chữ số bằng `% 10` vẫn được trong
Python, nhưng trong C số 31 chữ số bị tràn, nên đọc theo chuỗi là cách đúng.
''',
         tests=[dict(stdin="101\n", stdout="5\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="10\n", stdout="2\n"),
                dict(stdin="11001\n", stdout="25\n"),
                dict(stdin="100000\n", stdout="32\n"),
                dict(stdin="111111111111111111111111111111\n", stdout="1073741823\n"),
                dict(stdin="1000000000000000000000000000000\n", stdout="1073741824\n")]),
]

PROBLEMS += [
    dict(id="lr-086", num=86, part="I", topic="list", level=3, mode="stdin",
         title="Chia băng số",
         statement=r'''
Cho một băng số gồm `n` số nguyên dương xếp thành hàng. Hãy cắt băng thành **nhiều đoạn nhất** (mỗi đoạn
gồm các phần tử liên tiếp, mọi phần tử đều thuộc một đoạn) sao cho tổng các phần tử trong mọi đoạn bằng
nhau. Ví dụ băng `10 2 6 2 5 2 1 2` cắt được thành 3 đoạn `10 | 2 6 2 | 5 2 1 2`, mỗi đoạn có tổng 10.

**Input:**
- Dòng 1: số nguyên dương `n` (1 ≤ n ≤ 1000).
- Dòng 2: `n` số nguyên dương `a1, a2, ..., an` (1 ≤ ai ≤ 1000), cách nhau dấu cách.

**Output:** số đoạn nhiều nhất có thể cắt được.
''',
         samples=2,
         starter=r'''
# Nếu cắt được k đoạn thì mỗi đoạn có tổng = (tổng cả băng) / k
# Thử k từ n giảm dần; với mỗi k, cộng dồn từ trái sang và kiểm tra có cắt đúng được không
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
tong = sum(a)
for k in range(n, 0, -1):          # thử số đoạn từ nhiều đến ít
    if tong % k != 0:
        continue                   # tổng mỗi đoạn phải là số nguyên
    muc_tieu = tong // k
    s = 0
    cat_duoc = True
    for x in a:
        s += x
        if s == muc_tieu:          # đủ một đoạn, bắt đầu đoạn mới
            s = 0
        elif s > muc_tieu:         # vượt quá: không cắt được với k này
            cat_duoc = False
            break
    if cat_duoc:
        print(k)
        break
''',
         hints=["Băng `10 2 6 2 5 2 1 2` có tổng 30. Cắt thành 3 đoạn thì mỗi đoạn phải có tổng 30 / 3 = 10, và thật vậy: 10 | 2 6 2 | 5 2 1 2.",
                "Nếu cắt được k đoạn thì tổng mỗi đoạn là `tong / k`, nên k phải là ước của tổng. Thử k từ n giảm dần, k đầu tiên cắt được là đáp án (k = 1 luôn cắt được).",
                "Kiểm tra một mục tiêu `m`: cộng dồn từ trái sang; khi tổng đúng bằng `m` thì đặt lại về 0 (cắt một nhát); nếu tổng vượt `m` thì thất bại. Vì các số đều dương nên chỉ có một cách cắt duy nhất, không cần thử cách khác."],
         explain=r'''
Với mục tiêu `m` cố định, do mọi số đều dương nên tổng cộng dồn tăng ngặt: mỗi đoạn buộc phải kết thúc
đúng tại chỗ tổng đạt `m`, vì vậy cách kiểm tra tham lam ở trên là chính xác. Vì `tong` chia hết cho `k`
và tổng không bao giờ vượt mục tiêu, khi duyệt hết băng thì đoạn cuối cũng vừa đủ `m`. Có tối đa n giá
trị k, mỗi lần kiểm tra O(n), tổng cộng khoảng 10^6 bước. Lỗi hay gặp: quên điều kiện `tong % k == 0`,
hoặc duyệt k tăng dần mà không lấy giá trị lớn nhất.
''',
         tests=[dict(stdin="8\n10 2 6 2 5 2 1 2\n", stdout="3\n"),
                dict(stdin="5\n1 2 3 4 5\n", stdout="1\n"),
                dict(stdin="1\n7\n", stdout="1\n"),
                dict(stdin="4\n3 3 3 3\n", stdout="4\n"),
                dict(stdin="6\n1 1 2 1 1 2\n", stdout="4\n"),
                dict(stdin="6\n2 2 2 3 3 4\n", stdout="1\n"),
                dict(stdin="10\n1 2 3 4 5 5 4 3 2 1\n", stdout="3\n"),
                dict(stdin="1000\n1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000\n", stdout="1000\n"),
                dict(stdin="999\n1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3\n", stdout="666\n"),
                dict(stdin="999\n500 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 2 250 250 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 4\n", stdout="4\n")]),
    dict(id="lr-087", num=87, part="I", topic="loop", level=1, mode="stdin",
         title="Xâu Fibonacci",
         statement=r'''
Dãy xâu Fibonacci được định nghĩa: f(1) = `"A"`, f(2) = `"B"`, và f(i) = f(i − 1) + f(i − 2) với i ≥ 3,
trong đó `+` là phép **nối xâu** (xâu f(i − 1) viết trước, f(i − 2) viết sau). Cho `n`, hãy in xâu f(n).

**Input:** một số nguyên dương `n` (1 ≤ n ≤ 30).

**Output:** xâu Fibonacci thứ `n`.
''',
         samples=2,
         starter=r'''
# Giữ hai xâu liên tiếp a = f(1) = "A", b = f(2) = "B"
# Lặp n - 1 lần: xâu mới là b + a (xâu sau viết trước); cuối cùng in a
''',
         solution=r'''
n = int(input())
a, b = "A", "B"        # a = f(1), b = f(2)
for _ in range(n - 1):
    a, b = b, b + a    # f(i + 2) = f(i + 1) + f(i)
print(a)
''',
         hints=["f(3) = f(2) + f(1) = \"B\" + \"A\" = \"BA\"; f(4) = \"BA\" + \"B\" = \"BAB\"; f(5) = \"BAB\" + \"BA\" = \"BABBA\".",
                "Làm giống bài Fibonacci #1 nhưng với xâu: giữ hai xâu cuối cùng và dùng phép nối `+`.",
                "Chú ý thứ tự nối: xâu **mới hơn** đứng trước, nên cập nhật `a, b = b, b + a` (viết `a + b` sẽ ra xâu khác)."],
         explain=r'''
Sau `k` lần lặp thì `a = f(k + 1)` và `b = f(k + 2)`, nên sau `n - 1` lần `a = f(n)`. Phép `+` giữa hai
xâu là nối xâu, và thứ tự quan trọng: `"B" + "A" = "BA"` khác `"A" + "B"`. Độ dài f(n) đúng bằng số
Fibonacci thứ n, nên f(30) dài 832 040 ký tự; Python vẫn tạo và in nhanh. Trong C phải tự quản lý mảng
ký tự đủ lớn, còn Python thì không.
''',
         tests=[dict(stdin="3\n", stdout="BA\n"),
                dict(stdin="6\n", stdout="BABBABAB\n"),
                dict(stdin="1\n", stdout="A\n"),
                dict(stdin="2\n", stdout="B\n"),
                dict(stdin="4\n", stdout="BAB\n"),
                dict(stdin="10\n", stdout="BABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABAB\n"),
                dict(stdin="16\n", stdout="BABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABABBABBABABBABBABABBABABBABBABABBABAB\n")]),
    dict(id="lr-088", num=88, part="I", topic="list", level=1, mode="stdin",
         title="Đoạn con #1",
         statement=r'''
Cho mảng `A` gồm `n` số nguyên. Hãy tìm đoạn con (các phần tử **liên tiếp**) dài nhất mà mọi phần tử
trong đoạn đều bằng nhau, và in ra độ dài của đoạn đó.

**Input:**
- Dòng 1: số nguyên dương `n` (1 ≤ n ≤ 1000).
- Dòng 2: `n` số nguyên `a1, a2, ..., an` (-1000000 ≤ ai ≤ 1000000).

**Output:** số phần tử của đoạn con dài nhất tìm được.
''',
         samples=1,
         starter=r'''
# Duyệt mảng, giữ độ dài đoạn bằng nhau đang xét (hien_tai) và kỷ lục (dai_nhat)
# Phần tử bằng phần tử trước thì hien_tai tăng 1, khác thì bắt đầu lại từ 1
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
dai_nhat = 1
hien_tai = 1                 # độ dài đoạn bằng nhau kết thúc tại vị trí i
for i in range(1, n):
    if a[i] == a[i - 1]:
        hien_tai += 1
    else:
        hien_tai = 1
    if hien_tai > dai_nhat:
        dai_nhat = hien_tai
print(dai_nhat)
''',
         hints=["Mảng 1 2 2 2 3 4 3 4 có đoạn 2 2 2 dài 3, các đoạn khác chỉ dài 1.",
                "Duyệt một lần, giữ `hien_tai` là độ dài đoạn bằng nhau kết thúc ở phần tử đang xét: bằng phần tử trước thì tăng 1, khác thì đặt lại 1.",
                "Cập nhật kỷ lục `dai_nhat` **sau mỗi bước**, không chỉ lúc đoạn bị ngắt; nếu không, đoạn nằm ở cuối mảng sẽ bị bỏ sót."],
         explain=r'''
Mọi đoạn bằng nhau dài nhất đều kết thúc tại một vị trí nào đó, và `hien_tai` chính là độ dài đoạn dài
nhất kết thúc tại vị trí đó, nên lấy max của `hien_tai` qua mọi vị trí là đáp án. Chỉ duyệt một lần (O(n)).
Mảng có 1 phần tử cho kết quả 1. Lỗi hay gặp: chỉ cập nhật kỷ lục khi gặp phần tử khác, khiến mảng như
`1 2 3 3 3 3` (đoạn dài nhất ở cuối) cho kết quả sai.
''',
         tests=[dict(stdin="8\n1 2 2 2 3 4 3 4\n", stdout="3\n"),
                dict(stdin="1\n5\n", stdout="1\n"),
                dict(stdin="5\n7 7 7 7 7\n", stdout="5\n"),
                dict(stdin="6\n1 2 3 4 5 6\n", stdout="1\n"),
                dict(stdin="6\n1 2 3 3 3 3\n", stdout="4\n"),
                dict(stdin="7\n-1 -1 0 0 0 -1 -1\n", stdout="3\n"),
                dict(stdin="9\n4 4 1 4 4 4 4 1 1\n", stdout="4\n")]),
    dict(id="lr-089", num=89, part="I", topic="list", level=1, mode="stdin",
         title="Đoạn con #2",
         statement=r'''
Cho mảng `A` gồm `n` số nguyên. Hãy tìm đoạn con (các phần tử liên tiếp) dài nhất mà mọi phần tử trong
đoạn đều **dương** (lớn hơn 0), và in ra độ dài của đoạn đó. Nếu mảng không có số dương nào thì in `0`.

**Input:**
- Dòng 1: số nguyên dương `n` (1 ≤ n ≤ 1000).
- Dòng 2: `n` số nguyên `a1, a2, ..., an` (-1000000 ≤ ai ≤ 1000000).

**Output:** số phần tử của đoạn con dài nhất tìm được.
''',
         samples=1,
         starter=r'''
# Giữ độ dài đoạn số dương đang xét và kỷ lục
# Gặp số dương thì tăng độ dài, gặp số <= 0 thì đặt lại 0
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
dai_nhat = 0
hien_tai = 0
for x in a:
    if x > 0:
        hien_tai += 1
        if hien_tai > dai_nhat:
            dai_nhat = hien_tai
    else:
        hien_tai = 0         # số 0 hoặc số âm làm đứt đoạn
print(dai_nhat)
''',
         hints=["Mảng 1 2 2 −2 3 −4 3 3 có các đoạn số dương: 1 2 2 (dài 3), 3 (dài 1), 3 3 (dài 2). Đáp án là 3.",
                "Giữ `hien_tai` = số phần tử dương liên tiếp tính tới phần tử đang xét; gặp số không dương thì đặt lại 0.",
                "Khởi tạo kỷ lục bằng 0 (không phải 1) để mảng toàn số âm hoặc số 0 cho kết quả 0. Nhớ: 0 không phải số dương."],
         explain=r'''
Giống bài Đoạn con #1, nhưng điều kiện nối dài đoạn là "phần tử dương" thay vì "bằng phần tử trước".
Khởi tạo `dai_nhat = 0` xử lý đúng trường hợp không có số dương. Lỗi hay gặp: dùng `x >= 0` (coi 0 là số
dương), hoặc khởi tạo kỷ lục bằng 1.
''',
         tests=[dict(stdin="8\n1 2 2 -2 3 -4 3 3\n", stdout="3\n"),
                dict(stdin="3\n-1 -2 -3\n", stdout="0\n"),
                dict(stdin="4\n0 0 0 0\n", stdout="0\n"),
                dict(stdin="5\n1 0 2 3 0\n", stdout="2\n"),
                dict(stdin="6\n-5 1 2 3 4 5\n", stdout="5\n"),
                dict(stdin="1\n1000000\n", stdout="1\n")]),
    dict(id="lr-090", num=90, part="I", topic="list", level=2, mode="stdin",
         title="Đoạn con #3",
         statement=r'''
Cho mảng `A` gồm `n` số nguyên. Hãy tìm đoạn con (các phần tử liên tiếp) dài nhất mà các phần tử trong
đoạn **tăng dần** hoặc **giảm dần**, và in ra độ dài của đoạn đó. Tăng dần ở đây là tăng ngặt (mỗi phần
tử lớn hơn hẳn phần tử đứng trước), giảm dần cũng vậy; một phần tử đứng riêng là đoạn có độ dài 1.

**Input:**
- Dòng 1: số nguyên dương `n` (1 ≤ n ≤ 1000).
- Dòng 2: `n` số nguyên `a1, a2, ..., an` (-1000000 ≤ ai ≤ 1000000).

**Output:** số phần tử của đoạn con dài nhất tìm được.
''',
         samples=1,
         starter=r'''
# Giữ đồng thời độ dài đoạn tăng và đoạn giảm kết thúc tại phần tử đang xét
# So sánh với phần tử trước để cập nhật hai độ dài đó và kỷ lục
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
tang = 1                     # độ dài đoạn tăng ngặt kết thúc tại i
giam = 1                     # độ dài đoạn giảm ngặt kết thúc tại i
dai_nhat = 1
for i in range(1, n):
    if a[i] > a[i - 1]:
        tang += 1
        giam = 1
    elif a[i] < a[i - 1]:
        giam += 1
        tang = 1
    else:                    # bằng nhau: không tăng cũng không giảm
        tang = 1
        giam = 1
    dai_nhat = max(dai_nhat, tang, giam)
print(dai_nhat)
''',
         hints=["Mảng 1 2 2 −2 −2 2 3 5: đoạn −2 2 3 5 tăng ngặt, dài 4. Đoạn 1 2 2 không tính là tăng vì có hai số 2 bằng nhau.",
                "Giữ hai bộ đếm: `tang` (độ dài đoạn tăng kết thúc ở phần tử đang xét) và `giam` (tương tự cho đoạn giảm).",
                "So sánh `a[i]` với `a[i - 1]`: lớn hơn thì `tang += 1` và `giam = 1`; nhỏ hơn thì ngược lại; bằng nhau thì cả hai về 1. Sau mỗi bước cập nhật kỷ lục bằng `max(dai_nhat, tang, giam)`."],
         explain=r'''
Mỗi đoạn tăng (hoặc giảm) dài nhất kết thúc tại một vị trí nào đó, nên chỉ cần biết độ dài đoạn tăng và
đoạn giảm dài nhất kết thúc tại từng vị trí; hai bộ đếm này cập nhật được chỉ bằng một phép so sánh với
phần tử trước. Hai phần tử bằng nhau làm đứt cả hai loại đoạn; nếu đề cho phép "không giảm" thì ví dụ
sẽ ra 5 thay vì 4, nên ở đây hiểu là tăng/giảm ngặt. Lỗi hay gặp: quên đặt lại bộ đếm còn lại về 1.
''',
         tests=[dict(stdin="8\n1 2 2 -2 -2 2 3 5\n", stdout="4\n"),
                dict(stdin="1\n5\n", stdout="1\n"),
                dict(stdin="5\n3 3 3 3 3\n", stdout="1\n"),
                dict(stdin="5\n5 4 3 2 1\n", stdout="5\n"),
                dict(stdin="6\n1 3 2 4 3 5\n", stdout="2\n"),
                dict(stdin="7\n1 2 3 2 1 0 -1\n", stdout="5\n"),
                dict(stdin="8\n-1000000 0 1000000 1000000 5 4 3 2\n", stdout="5\n")]),
    dict(id="lr-091", num=91, part="I", topic="list", level=2, mode="stdin",
         title="Đoạn con #4",
         statement=r'''
Cho mảng `A` gồm `n` số nguyên. Hãy tìm đoạn con (các phần tử liên tiếp) dài nhất mà các phần tử **âm,
dương đan xen nhau** (hai phần tử kề nhau luôn trái dấu), và in ra độ dài của đoạn đó. Số 0 không âm cũng
không dương nên không thuộc đoạn nào; một số khác 0 đứng riêng là đoạn có độ dài 1. Nếu mảng toàn số 0
thì in `0`.

**Input:**
- Dòng 1: số nguyên dương `n` (1 ≤ n ≤ 1000).
- Dòng 2: `n` số nguyên `a1, a2, ..., an` (-1000000 ≤ ai ≤ 1000000).

**Output:** số phần tử của đoạn con dài nhất tìm được.
''',
         samples=2,
         starter=r'''
# Giữ độ dài đoạn đan dấu kết thúc tại phần tử đang xét
# Số 0 làm đứt đoạn; trái dấu với phần tử trước thì nối dài, cùng dấu thì bắt đầu lại từ 1
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
dai_nhat = 0
hien_tai = 0
for i in range(n):
    if a[i] == 0:
        hien_tai = 0                         # số 0 không thuộc đoạn nào
    elif hien_tai > 0 and a[i] * a[i - 1] < 0:
        hien_tai += 1                        # trái dấu với phần tử trước: nối dài đoạn
    else:
        hien_tai = 1                         # bắt đầu đoạn mới tại a[i]
    dai_nhat = max(dai_nhat, hien_tai)
print(dai_nhat)
''',
         hints=["Mảng 1 2 2 −2 3 −4 3 3: đoạn 2 −2 3 −4 3 đổi dấu liên tục, dài 5.",
                "Hai số khác 0 trái dấu khi và chỉ khi tích của chúng âm: `a[i] * a[i - 1] < 0`.",
                "Giữ `hien_tai`: gặp 0 thì về 0; nếu đoạn đang có (`hien_tai > 0`) và trái dấu với phần tử trước thì tăng 1; còn lại bắt đầu đoạn mới bằng 1."],
         explain=r'''
Cũng là mẫu "độ dài đoạn tốt nhất kết thúc tại vị trí i": đoạn đan dấu kết thúc tại `a[i]` hoặc nối dài
đoạn kết thúc tại `a[i - 1]` (khi trái dấu), hoặc bắt đầu mới. Điều kiện `hien_tai > 0` bảo đảm phần tử
trước khác 0. Tích hai số tới 10^12 không tràn trong Python (trong C nên so sánh dấu thay vì nhân).
Đề gốc không nói về số 0; ở đây quy ước số 0 làm đứt đoạn để đáp án rõ ràng.
''',
         tests=[dict(stdin="8\n1 2 2 -2 3 -4 3 3\n", stdout="5\n"),
                dict(stdin="8\n-1 -2 1 -3 -1 4 -5 5\n", stdout="4\n"),
                dict(stdin="1\n0\n", stdout="0\n"),
                dict(stdin="1\n-3\n", stdout="1\n"),
                dict(stdin="6\n1 1 1 1 1 1\n", stdout="1\n"),
                dict(stdin="7\n1 -1 0 -1 1 -1 1\n", stdout="4\n"),
                dict(stdin="8\n-1 2 -3 4 -5 6 -7 8\n", stdout="8\n"),
                dict(stdin="5\n3 -3 0 0 2\n", stdout="2\n")]),
    dict(id="lr-092", num=92, part="I", topic="list", level=1, mode="stdin",
         title="Đoạn con #5",
         statement=r'''
Cho mảng `A` gồm `n` số nguyên và số nguyên dương `k`. Hãy tìm đoạn con (các phần tử liên tiếp) dài nhất
mà mọi phần tử trong đoạn đều **chia hết cho `k`**, và in ra độ dài của đoạn đó (in `0` nếu không có
phần tử nào chia hết cho `k`). Số 0 chia hết cho mọi `k`.

**Input:**
- Dòng 1: hai số nguyên dương `n k` (1 ≤ n ≤ 1000, 1 ≤ k ≤ 1000000).
- Dòng 2: `n` số nguyên `a1, a2, ..., an` (-1000000 ≤ ai ≤ 1000000).

**Output:** số phần tử của đoạn con dài nhất tìm được.
''',
         samples=2,
         starter=r'''
# Đọc n, k và mảng
# Giữ độ dài đoạn các số chia hết cho k đang xét và kỷ lục
''',
         solution=r'''
n, k = map(int, input().split())
a = list(map(int, input().split()))
dai_nhat = 0
hien_tai = 0
for x in a:
    if x % k == 0:
        hien_tai += 1
        dai_nhat = max(dai_nhat, hien_tai)
    else:
        hien_tai = 0
print(dai_nhat)
''',
         hints=["Với k = 2 và mảng 1 2 2 −2 6 −4 3 3: đoạn 2 2 −2 6 −4 gồm toàn số chẵn, dài 5.",
                "Giống bài Đoạn con #2, chỉ đổi điều kiện thành `x % k == 0`.",
                "Đọc `n` và `k` trên cùng dòng đầu. Với số âm, `x % k == 0` vẫn kiểm tra chia hết đúng trong Python (`-4 % 2 == 0`)."],
         explain=r'''
Mẫu quen thuộc: độ dài đoạn hiện tại tăng khi phần tử thỏa điều kiện, về 0 khi không thỏa, kỷ lục là
max qua mọi bước. Phép kiểm tra chia hết `x % k == 0` cho cùng kết quả trong Python và C dù `%` của hai
ngôn ngữ khác nhau với số âm (chỉ khác khi số dư khác 0). Lỗi hay gặp: đọc `k` ở dòng thứ hai, hoặc khởi
tạo kỷ lục bằng 1 khiến trường hợp không có số nào chia hết in ra 1.
''',
         tests=[dict(stdin="8 2\n1 2 2 -2 6 -4 3 3\n", stdout="5\n"),
                dict(stdin="8 6\n-1 -2 1 -3 -1 4 -5 5\n", stdout="0\n"),
                dict(stdin="1 1\n-7\n", stdout="1\n"),
                dict(stdin="5 3\n0 3 -6 9 1\n", stdout="4\n"),
                dict(stdin="6 1000000\n1000000 -1000000 0 999999 0 0\n", stdout="3\n"),
                dict(stdin="7 5\n5 10 1 15 20 25 -30\n", stdout="4\n")]),
]
