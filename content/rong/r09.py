# Bí kíp luyện rồng: bài 336–383 (Phần VI. Đệ quy, Phần VII. Toán), chuyển sang Python.
# Định dạng: content/FORMAT.md, mục "Bí kíp luyện rồng".
# Bài 360 (Hình căn bản) chưa đưa vào: đề dựa trên hình vẽ mà nhãn các cạnh trong bản scan không đọc được.

PROBLEMS = []

PROBLEMS += [
    dict(id="lr-336", num=336, part="VI", topic="rec", level=2, mode="stdin",
         title="Dãy tăng (rất dễ)",
         statement=r'''
Đếm số dãy **không giảm** gồm `k` số nguyên a1 ≤ a2 ≤ … ≤ ak, trong đó mỗi số thỏa 1 ≤ ai ≤ `n`.

**Input:** một dòng gồm hai số nguyên `k` và `n` (1 ≤ k ≤ n ≤ 15).

**Output:** số dãy đếm được.

Ví dụ k = 2, n = 2 có 3 dãy: (1, 1), (1, 2), (2, 2).
''',
         samples=1,
         starter=r'''
# Đọc k, n
# Viết hàm đệ quy đếm số cách điền các vị trí còn lại sao cho dãy không giảm
''',
         solution=r'''
k, n = map(int, input().split())
nho = {}   # lưu kết quả đã tính: (con_lai, nho_nhat) -> số cách


def dem(con_lai, nho_nhat):
    # Số cách điền con_lai vị trí còn lại, mỗi số nằm trong [nho_nhat, n], dãy không giảm
    if con_lai == 0:
        return 1
    if (con_lai, nho_nhat) not in nho:
        tong = 0
        for v in range(nho_nhat, n + 1):
            tong += dem(con_lai - 1, v)   # số tiếp theo phải >= v
        nho[(con_lai, nho_nhat)] = tong
    return nho[(con_lai, nho_nhat)]


print(dem(k, 1))
''',
         hints=["Với k = 2, n = 2: các dãy là (1, 1), (1, 2), (2, 2), nên đáp án là 3. Dãy (2, 1) không được tính vì nó giảm.",
                "Điền lần lượt từng vị trí; số điền sau phải lớn hơn hoặc bằng số vừa điền. Gọi `dem(con_lai, nho_nhat)` là số cách điền `con_lai` vị trí còn lại khi mỗi số phải nằm trong đoạn [nho_nhat, n].",
                "Trường hợp cơ sở: `con_lai == 0` thì có đúng 1 cách (đã điền xong). Ngược lại thử mọi giá trị v từ `nho_nhat` đến n rồi cộng các `dem(con_lai - 1, v)`.",
                "Với n = 15, k = 14 đáp án là hơn 40 triệu, liệt kê từng dãy sẽ quá chậm. Hãy lưu kết quả của mỗi cặp (con_lai, nho_nhat) vào một dict để mỗi trạng thái chỉ tính một lần."],
         explain=r'''
Hàm `dem` chia các dãy theo giá trị của số được điền tiếp theo, nên mỗi dãy được đếm đúng một lần.
Chỉ có khoảng 15 × 15 trạng thái `(con_lai, nho_nhat)`, nên khi ghi nhớ kết quả chương trình chạy tức thì;
nếu chỉ quay lui sinh từng dãy thì với n = 15, k = 14 phải sinh 40 116 600 dãy, quá chậm với Python.
Sách ghi giới hạn 0 < k < n nhưng ví dụ lại có k = n = 2, nên ở đây cho phép k ≤ n.
Cách khác: đáp án chính là số tổ hợp lặp C(n + k − 1, k), ví dụ C(3, 2) = 3.
''',
         tests=[dict(stdin="2 2\n", stdout="3\n"),
                dict(stdin="1 1\n", stdout="1\n"),
                dict(stdin="1 15\n", stdout="15\n"),
                dict(stdin="3 4\n", stdout="20\n"),
                dict(stdin="5 7\n", stdout="462\n"),
                dict(stdin="14 15\n", stdout="40116600\n"),
                dict(stdin="15 15\n", stdout="77558760\n")]),

    dict(id="lr-337", num=337, part="VI", topic="rec", level=2, mode="stdin",
         title="Dãy tăng (dễ)",
         statement=r'''
Đếm số dãy **không tăng** gồm `k` số nguyên a1 ≥ a2 ≥ … ≥ ak, trong đó mỗi số **lớn hơn** `m` và
**không vượt quá** `n`, tức là m < ai ≤ n.

**Input:** một dòng gồm ba số nguyên `m`, `n`, `k` (0 ≤ m < n ≤ 15, 1 ≤ k < n).

**Output:** số dãy đếm được.

Ví dụ m = 2, n = 4, k = 2: các số được dùng là 3 và 4, có 3 dãy (3, 3), (4, 3), (4, 4).
''',
         samples=1,
         starter=r'''
# Đọc m, n, k
# Viết hàm đệ quy: chọn lần lượt từng số, số sau không lớn hơn số trước và vẫn phải lớn hơn m
''',
         solution=r'''
m, n, k = map(int, input().split())
nho = {}


def dem(con_lai, lon_nhat):
    # Số cách điền con_lai số còn lại, mỗi số trong (m, lon_nhat], dãy không tăng
    if con_lai == 0:
        return 1
    if (con_lai, lon_nhat) not in nho:
        tong = 0
        for v in range(m + 1, lon_nhat + 1):
            tong += dem(con_lai - 1, v)   # số tiếp theo không được lớn hơn v
        nho[(con_lai, lon_nhat)] = tong
    return nho[(con_lai, lon_nhat)]


print(dem(k, n))
''',
         hints=["Với m = 2, n = 4, k = 2 chỉ được dùng các số 3 và 4 (phải lớn hơn 2). Các dãy không tăng là (3, 3), (4, 3), (4, 4).",
                "Chọn từ số đầu tiên: số sau không được lớn hơn số trước. Gọi `dem(con_lai, lon_nhat)` là số cách điền `con_lai` số còn lại khi mỗi số nằm trong (m, lon_nhat].",
                "Cơ sở: `con_lai == 0` trả về 1. Ngược lại cộng `dem(con_lai - 1, v)` với v chạy từ m + 1 đến `lon_nhat`; lời gọi đầu tiên là `dem(k, n)`.",
                "Ghi nhớ kết quả từng cặp (con_lai, lon_nhat) trong dict; không ghi nhớ thì với m = 0, n = 15, k = 14 phải duyệt hơn 40 triệu dãy."],
         explain=r'''
Mỗi dãy không tăng được xác định duy nhất bởi số đầu tiên và phần còn lại, nên phép cộng theo v đếm đúng mỗi dãy một lần.
Ví dụ trong sách in đáp án 6 và liệt kê cả các dãy chứa số 2 = m, mâu thuẫn với chữ "lớn hơn m" trong đề;
ở đây làm theo đề (m < ai ≤ n) nên đáp án ví dụ là 3. Nếu muốn tính cả số m, chỉ cần cho v chạy từ m thay vì m + 1.
Số dãy không tăng bằng số dãy không giảm (đảo ngược dãy), và bằng tổ hợp lặp C((n − m) + k − 1, k).
''',
         tests=[dict(stdin="2 4 2\n", stdout="3\n"),
                dict(stdin="0 4 2\n", stdout="10\n"),
                dict(stdin="3 4 1\n", stdout="1\n"),
                dict(stdin="1 2 1\n", stdout="1\n"),
                dict(stdin="5 15 3\n", stdout="220\n"),
                dict(stdin="13 15 14\n", stdout="15\n"),
                dict(stdin="0 15 14\n", stdout="40116600\n")]),

    dict(id="lr-338", num=338, part="VI", topic="rec", level=2, mode="stdin",
         title="Dãy tăng (vừa)",
         statement=r'''
Có bao nhiêu cách tạo một dãy **không giảm** gồm `k` số nguyên, mỗi số từ 1 đến `n`?

**Input:** một dòng gồm hai số nguyên `k` và `n` (1 ≤ k ≤ n ≤ 15).

**Output:** số cách tạo dãy.
''',
         samples=1,
         starter=r'''
# Gọi f(k, n) là số dãy không giảm độ dài k với các số từ 1 đến n
# Tìm công thức đệ quy cho f(k, n) theo các bài toán nhỏ hơn
''',
         solution=r'''
nho = {}


def f(k, n):
    # Số dãy không giảm độ dài k, mỗi số từ 1 đến n
    if k == 0:
        return 1
    if n == 0:
        return 0
    if (k, n) not in nho:
        # Không dùng số n: f(k, n - 1). Có dùng n: n đứng cuối, bỏ nó đi còn f(k - 1, n)
        nho[(k, n)] = f(k, n - 1) + f(k - 1, n)
    return nho[(k, n)]


k, n = map(int, input().split())
print(f(k, n))
''',
         hints=["Với k = 2, n = 2 có 3 dãy (1, 1), (1, 2), (2, 2). Sách liệt kê ở dạng đảo ngược (2, 2), (1, 1), (2, 1); số lượng như nhau.",
                "Gọi f(k, n) là đáp án. Chia các dãy thành hai nhóm: có dùng số n và không dùng số n.",
                "Không dùng n: còn f(k, n − 1) dãy. Có dùng n: số n phải đứng cuối dãy; bỏ một số n cuối đi được một dãy độ dài k − 1 với các số ≤ n, tức f(k − 1, n).",
                "Cơ sở: f(0, n) = 1 (dãy rỗng), f(k, 0) = 0 khi k > 0. Lưu kết quả vào dict, nếu không số lần gọi hàm sẽ lớn cỡ chính đáp án (hàng chục triệu)."],
         explain=r'''
Hai nhóm "có số n" và "không có số n" rời nhau và phủ hết mọi dãy, nên f(k, n) = f(k, n − 1) + f(k − 1, n) đúng.
Mỗi lời gọi giảm k hoặc n nên đệ quy luôn dừng ở trường hợp cơ sở. Chỉ có tối đa 16 × 16 cặp (k, n) khác nhau,
nhờ ghi nhớ mà chương trình chạy tức thì. Đề sách ghi "không giảm" nhưng phần giải thích liệt kê dãy không tăng;
hai cách hiểu cho cùng đáp án vì đảo ngược một dãy không giảm được một dãy không tăng.
Công thức này giống tam giác Pascal: f(k, n) = C(n + k − 1, k).
''',
         tests=[dict(stdin="2 2\n", stdout="3\n"),
                dict(stdin="1 3\n", stdout="3\n"),
                dict(stdin="2 3\n", stdout="6\n"),
                dict(stdin="3 3\n", stdout="10\n"),
                dict(stdin="4 4\n", stdout="35\n"),
                dict(stdin="10 15\n", stdout="1961256\n"),
                dict(stdin="15 15\n", stdout="77558760\n")]),

    dict(id="lr-339", num=339, part="VI", topic="rec", level=3, mode="stdin",
         title="Dãy tăng (khó)",
         statement=r'''
Đếm số dãy **không giảm** gồm `k` số nguyên a1 ≤ a2 ≤ … ≤ ak sao cho mỗi số **lớn hơn** `m` và
**không vượt quá** `n` (m < ai ≤ n).

**Input:** một dòng gồm ba số nguyên `m`, `n`, `k` (0 ≤ m < n ≤ 15, 1 ≤ k < n).

**Output:** số dãy đếm được.

Ví dụ m = 2, n = 4, k = 2 có 3 dãy: (3, 3), (3, 4), (4, 4).
''',
         samples=1,
         starter=r'''
# Đọc m, n, k; các giá trị được dùng là m+1, ..., n
# Đưa về bài đếm dãy không giảm với n - m giá trị, rồi đếm bằng đệ quy
''',
         solution=r'''
m, n, k = map(int, input().split())
nho = {}


def C(a, b):
    # Tổ hợp chập b của a, tính theo tam giác Pascal
    if b == 0 or b == a:
        return 1
    if (a, b) not in nho:
        nho[(a, b)] = C(a - 1, b - 1) + C(a - 1, b)
    return nho[(a, b)]


so_gia_tri = n - m   # các giá trị dùng được: m + 1, m + 2, ..., n
# Dãy không giảm độ dài k từ s giá trị = chọn k phần tử có lặp: C(s + k - 1, k)
print(C(so_gia_tri + k - 1, k))
''',
         hints=["Với m = 2, n = 4 chỉ dùng được 3 và 4. Dãy không giảm độ dài 2: (3, 3), (3, 4), (4, 4), đáp án 3.",
                "Chỉ số lượng giá trị dùng được mới quan trọng: s = n − m. Bài toán trở thành đếm dãy không giảm độ dài k với s giá trị, giống bài 338.",
                "Một dãy không giảm tương ứng với một cách chọn k phần tử có lặp từ s giá trị, nên đáp án là C(s + k − 1, k) (bài toán chia kẹo).",
                "Tính C(a, b) bằng đệ quy Pascal: C(a, b) = C(a − 1, b − 1) + C(a − 1, b), cơ sở C(a, 0) = C(a, a) = 1; nhớ lưu kết quả vào dict."],
         explain=r'''
Dãy không giảm chỉ phụ thuộc vào việc mỗi giá trị xuất hiện bao nhiêu lần, nên số dãy bằng số cách chọn k phần tử có lặp
từ s = n − m giá trị, tức C(s + k − 1, k). Đệ quy Pascal có ghi nhớ chỉ tính mỗi C(a, b) một lần.
Sách in đáp án 6 cho ví dụ và liệt kê cả dãy chứa số 2 = m, mâu thuẫn với chữ "lớn hơn m"; ở đây làm theo đề nên đáp án là 3.
Nếu hiểu là m ≤ ai ≤ n thì chỉ cần đổi s thành n − m + 1 (ví dụ sẽ ra C(4, 2) = 6 như sách).
''',
         tests=[dict(stdin="2 4 2\n", stdout="3\n"),
                dict(stdin="0 4 2\n", stdout="10\n"),
                dict(stdin="0 3 2\n", stdout="6\n"),
                dict(stdin="1 15 1\n", stdout="14\n"),
                dict(stdin="14 15 5\n", stdout="1\n"),
                dict(stdin="3 10 4\n", stdout="210\n"),
                dict(stdin="0 15 14\n", stdout="40116600\n")]),

    dict(id="lr-340", num=340, part="VI", topic="cond", level=2, mode="stdin",
         title="Tượng",
         statement=r'''
Trên bàn cờ `n × n` có một quân tượng ở ô (x, y) (hàng x, cột y, đánh số từ 1). Quân tượng đi chéo, được đi
bao nhiêu nước tùy ý. Hỏi quân tượng có thể có mặt ở nhiều nhất bao nhiêu ô khác nhau (tính cả ô xuất phát)?

**Input:** dòng đầu là `n` (1 ≤ n ≤ 1000); dòng thứ hai gồm hai số `x`, `y` (1 ≤ x, y ≤ n).

**Output:** số ô quân tượng có thể đến.
''',
         samples=1,
         starter=r'''
# Đọc n và tọa độ (x, y)
# Nhận xét: quân tượng đi chéo nên không bao giờ đổi màu ô
''',
         solution=r'''
n = int(input())
x, y = map(int, input().split())
tong = n * n
# Ô (i, j) có i + j chẵn: (tong + 1) // 2 ô; i + j lẻ: tong // 2 ô
if (x + y) % 2 == 0:
    print((tong + 1) // 2)
else:
    print(tong // 2)
''',
         hints=["Trong ví dụ, tượng ở ô (2, 1) trên bàn 3 × 3 đi tới được (1, 2), (3, 2), rồi từ đó tới (2, 3): tổng cộng 4 ô, đúng bằng số ô cùng màu với ô xuất phát.",
                "Đi chéo một bước thì cả hàng và cột cùng đổi 1 đơn vị, nên tính chẵn lẻ của x + y không đổi: tượng chỉ ở trên các ô cùng màu. Ngược lại, khi n ≥ 2 mọi ô cùng màu đều đi tới được.",
                "Vậy chỉ cần đếm số ô (i, j) có i + j cùng tính chẵn lẻ với x + y. Ô (1, 1) có tổng chẵn; khi n lẻ số ô 'chẵn' nhiều hơn số ô 'lẻ' một ô.",
                "Số ô có i + j chẵn là `(n*n + 1) // 2`, số ô có i + j lẻ là `n*n // 2`. Không cần loang từng ô (1 000 000 ô với đệ quy sẽ vượt giới hạn độ sâu của Python)."],
         explain=r'''
Mỗi nước đi chéo thay đổi cả hàng lẫn cột đúng 1 đơn vị nên x + y giữ nguyên tính chẵn lẻ; với n ≥ 2 các ô cùng màu
liên thông với nhau qua các đường chéo, nên đáp án là số ô cùng màu với ô xuất phát. Trường hợp n = 1 cũng đúng:
(1 + 1) // 2 = 1. Cách "loang" bằng đệ quy (DFS) từ ô xuất phát cũng cho đúng kết quả nhưng với n = 1000 phải đệ quy
sâu tới hàng trăm nghìn tầng, vượt giới hạn mặc định của Python. Lưu ý đếm cả ô đang đứng (ví dụ ra 4 chứ không phải 3).
''',
         tests=[dict(stdin="3\n2 1\n", stdout="4\n"),
                dict(stdin="3\n2 2\n", stdout="5\n"),
                dict(stdin="1\n1 1\n", stdout="1\n"),
                dict(stdin="2\n1 2\n", stdout="2\n"),
                dict(stdin="8\n1 1\n", stdout="32\n"),
                dict(stdin="999\n1 1\n", stdout="499001\n"),
                dict(stdin="999\n1 2\n", stdout="499000\n"),
                dict(stdin="1000\n500 1\n", stdout="500000\n")]),

    dict(id="lr-341", num=341, part="VI", topic="rec", level=1, mode="stdin",
         title="Tích",
         statement=r'''
Cho hai số nguyên `m`, `n`. Tính tích các số từ m đến n: m × (m + 1) × (m + 2) × … × n.

**Input:** một dòng gồm hai số nguyên `m` và `n` (1 ≤ m ≤ n ≤ 15).

**Output:** tích tìm được.
''',
         samples=1,
         starter=r'''
# Viết hàm đệ quy tich(m, n): nếu m == n thì trả về m, ngược lại tich(m, n - 1) * n
''',
         solution=r'''
def tich(m, n):
    # Tích các số nguyên từ m đến n
    if m == n:
        return m
    return tich(m, n - 1) * n


m, n = map(int, input().split())
print(tich(m, n))
''',
         hints=["Với m = 3, n = 4: tích là 3 × 4 = 12.",
                "Tích từ m đến n bằng (tích từ m đến n − 1) × n. Đó là công thức đệ quy.",
                "Trường hợp cơ sở: khi m == n tích chỉ gồm một số là m. Mỗi lần gọi n giảm 1 nên sẽ chạm tới cơ sở."],
         explain=r'''
Hàm `tich(m, n)` dựa trên đẳng thức m × … × n = (m × … × (n − 1)) × n và dừng khi đoạn chỉ còn một số.
Sách in đáp án 3 cho ví dụ "3 4", mâu thuẫn với định nghĩa trong đề (3 × 4 = 12), có lẽ chép nhầm từ bài 343;
ở đây dùng đáp án đúng 12. Trong C, tích 1 × … × 15 = 1 307 674 368 000 vượt kiểu `int`, phải dùng `long long`;
số nguyên Python không bị tràn.
''',
         tests=[dict(stdin="3 4\n", stdout="12\n"),
                dict(stdin="1 1\n", stdout="1\n"),
                dict(stdin="5 5\n", stdout="5\n"),
                dict(stdin="2 6\n", stdout="720\n"),
                dict(stdin="10 15\n", stdout="3603600\n"),
                dict(stdin="1 15\n", stdout="1307674368000\n")]),

    dict(id="lr-342", num=342, part="VI", topic="rec", level=1, mode="stdin",
         title="Tích lẻ",
         statement=r'''
Cho số nguyên dương `n`. Tính tích các số lẻ từ 1 đến n.

**Input:** một số nguyên `n` (1 ≤ n ≤ 20).

**Output:** tích các số lẻ không vượt quá n.
''',
         samples=1,
         starter=r'''
# Viết hàm đệ quy tich_le(n): nếu n chẵn thì bỏ qua n, nếu n lẻ thì nhân n với phần còn lại
''',
         solution=r'''
def tich_le(n):
    # Tích các số lẻ từ 1 đến n
    if n <= 0:
        return 1
    if n % 2 == 0:
        return tich_le(n - 1)
    return n * tich_le(n - 2)


n = int(input())
print(tich_le(n))
''',
         hints=["Với n = 4: các số lẻ là 1 và 3, tích bằng 3.",
                "Nếu n lẻ thì tích = n × (tích các số lẻ đến n − 2); nếu n chẵn thì tích bằng tích các số lẻ đến n − 1.",
                "Trường hợp cơ sở: n ≤ 0 thì không còn số nào, trả về 1 (phần tử trung hòa của phép nhân, giống như tổng rỗng bằng 0)."],
         explain=r'''
Hàm đệ quy xét số lớn nhất n: số lẻ thì nhân vào kết quả, số chẵn thì bỏ qua, rồi gọi với số nhỏ hơn.
Cơ sở trả về 1 chứ không phải 0, nếu không mọi tích đều thành 0. Với n = 1 hoặc n = 2 đáp án là 1.
Tích lớn nhất (n = 19 hoặc 20) là 654 729 075, vẫn vừa kiểu `int` của C.
''',
         tests=[dict(stdin="4\n", stdout="3\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="1\n"),
                dict(stdin="7\n", stdout="105\n"),
                dict(stdin="15\n", stdout="2027025\n"),
                dict(stdin="20\n", stdout="654729075\n")]),

    dict(id="lr-343", num=343, part="VI", topic="rec", level=1, mode="stdin",
         title="Tích lẻ again",
         statement=r'''
Cho hai số nguyên `n` < `m`. Tính tích các số lẻ trong đoạn từ n đến m.

**Input:** một dòng gồm hai số nguyên `n` và `m` (1 ≤ n < m ≤ 15).

**Output:** tích các số lẻ x thỏa n ≤ x ≤ m.
''',
         samples=1,
         starter=r'''
# Viết hàm đệ quy tich_le(a, b): xét số a, nếu a lẻ thì nhân vào, rồi gọi tiếp với a + 1
''',
         solution=r'''
def tich_le(a, b):
    # Tích các số lẻ trong đoạn [a, b]
    if a > b:
        return 1
    if a % 2 == 1:
        return a * tich_le(a + 1, b)
    return tich_le(a + 1, b)


n, m = map(int, input().split())
print(tich_le(n, m))
''',
         hints=["Với n = 2, m = 4: số lẻ duy nhất trong đoạn là 3, nên tích bằng 3.",
                "Xét số đầu đoạn a: nếu a lẻ thì tích = a × (tích của đoạn [a + 1, b]), nếu a chẵn thì bằng tích của đoạn [a + 1, b].",
                "Cơ sở: đoạn rỗng (a > b) có tích bằng 1. Chú ý thứ tự input: số nhỏ n đứng trước, số lớn m đứng sau."],
         explain=r'''
Mỗi lời gọi bỏ đi số đầu đoạn nên đoạn ngắn dần tới khi rỗng; tích của đoạn rỗng là 1.
Vì n < m nên đoạn luôn chứa ít nhất một số lẻ. Có thể làm gọn hơn bằng vòng lặp `for x in range(n, m + 1)`,
nhưng bài thuộc phần đệ quy nên lời giải dùng hàm đệ quy. Kết quả lớn nhất là 1 × 3 × … × 15 = 2 027 025.
''',
         tests=[dict(stdin="2 4\n", stdout="3\n"),
                dict(stdin="1 2\n", stdout="1\n"),
                dict(stdin="3 5\n", stdout="15\n"),
                dict(stdin="6 8\n", stdout="7\n"),
                dict(stdin="14 15\n", stdout="15\n"),
                dict(stdin="1 15\n", stdout="2027025\n")]),
]

PROBLEMS += [
    dict(id="lr-344", num=344, part="VI", topic="rec", level=1, mode="stdin",
         title="Fibonacci 2",
         statement=r'''
Dãy Fibonacci: F(1) = F(2) = 1, F(i) = F(i − 1) + F(i − 2) với i ≥ 3.
Gọi f(n) = F(1) + F(2) + … + F(n). Cho `n`, hãy tính f(n).

**Input:** một số nguyên `n` (1 ≤ n ≤ 15).

**Output:** giá trị f(n).
''',
         samples=1,
         starter=r'''
# Viết hàm đệ quy fib(i), rồi hàm đệ quy tong_fib(n) = tong_fib(n - 1) + fib(n)
''',
         solution=r'''
def fib(i):
    # Số Fibonacci thứ i, F(1) = F(2) = 1
    if i <= 2:
        return 1
    return fib(i - 1) + fib(i - 2)


def tong_fib(n):
    # F(1) + F(2) + ... + F(n)
    if n == 0:
        return 0
    return tong_fib(n - 1) + fib(n)


n = int(input())
print(tong_fib(n))
''',
         hints=["Với n = 3: F(1) + F(2) + F(3) = 1 + 1 + 2 = 4.",
                "Có hai đại lượng đệ quy: F(i) = F(i − 1) + F(i − 2) (cơ sở F(1) = F(2) = 1) và f(n) = f(n − 1) + F(n) (cơ sở f(0) = 0).",
                "Viết hai hàm `fib(i)` và `tong_fib(n)`; với n ≤ 15 gọi đệ quy trực tiếp vẫn đủ nhanh."],
         explain=r'''
`tong_fib(n)` cộng dồn từng số Fibonacci, mỗi số tính bằng hàm đệ quy `fib`. Với n ≤ 15 số lời gọi chỉ vài nghìn.
Có một đẳng thức đẹp: F(1) + … + F(n) = F(n + 2) − 1 (ví dụ n = 3: F(5) − 1 = 5 − 1 = 4), nên chỉ cần một lần gọi `fib`.
Sách ghi n ≤ 15 ở đề nhưng n ≤ 10 ở phần INPUT; ở đây lấy giới hạn rộng hơn là 15.
''',
         tests=[dict(stdin="3\n", stdout="4\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="2\n"),
                dict(stdin="5\n", stdout="12\n"),
                dict(stdin="10\n", stdout="143\n"),
                dict(stdin="15\n", stdout="1596\n")]),

    dict(id="lr-345", num=345, part="VI", topic="expr", level=1, mode="stdin",
         title="Tổng chẵn",
         statement=r'''
Tính tổng các số chẵn từ 1 đến `n`.

**Input:** một số nguyên `n` (1 ≤ n ≤ 100000).

**Output:** tổng các số chẵn không vượt quá n.
''',
         samples=1,
         starter=r'''
# Đọc n; các số chẵn là 2, 4, ..., 2k với k = n // 2
# Tính tổng của chúng rồi in ra
''',
         solution=r'''
n = int(input())
k = n // 2              # các số chẵn: 2, 4, ..., 2k
print(k * (k + 1))      # 2 + 4 + ... + 2k = 2 * (1 + 2 + ... + k) = k * (k + 1)
''',
         hints=["Với n = 4: các số chẵn là 2 và 4, tổng bằng 6. Với n = 1 không có số chẵn nào, tổng bằng 0.",
                "Công thức đệ quy tự nhiên: S(n) = S(n − 1) nếu n lẻ, S(n) = S(n − 2) + n nếu n chẵn, S(0) = 0. Nhưng với n = 100000 hàm phải gọi lồng hàng chục nghìn tầng.",
                "Python mặc định chỉ cho đệ quy sâu khoảng 1000 tầng, nên hãy dùng vòng lặp hoặc công thức: có k = n // 2 số chẵn và 2 + 4 + … + 2k = k(k + 1)."],
         explain=r'''
Các số chẵn không vượt quá n là 2, 4, …, 2k với k = n // 2, tổng của chúng là 2 × (1 + … + k) = k(k + 1).
Công thức cho đúng cả khi n lẻ (n = 7 → k = 3 → 12) và khi n = 1 (k = 0 → 0).
Lời giải đệ quy đúng về mặt toán học nhưng ở Python sẽ gặp `RecursionError` khi n lớn vì độ sâu đệ quy vượt giới hạn
mặc định (khoảng 1000); trong C nó vẫn chạy được. Kết quả lớn nhất 2 500 050 000 vượt kiểu `int` của C, cần `long long`.
''',
         tests=[dict(stdin="4\n", stdout="6\n"),
                dict(stdin="1\n", stdout="0\n"),
                dict(stdin="2\n", stdout="2\n"),
                dict(stdin="7\n", stdout="12\n"),
                dict(stdin="99999\n", stdout="2499950000\n"),
                dict(stdin="100000\n", stdout="2500050000\n")]),

    dict(id="lr-346", num=346, part="VI", topic="rec", level=1, mode="stdin",
         title="Tổng tích",
         statement=r'''
Tính tích các số chẵn từ 1 đến `n`. Nếu không có số chẵn nào thì tích bằng 1.

**Input:** một số nguyên `n` (1 ≤ n ≤ 20).

**Output:** tích các số chẵn không vượt quá n.
''',
         samples=1,
         starter=r'''
# Viết hàm đệ quy tich_chan(n): n lẻ thì bỏ qua, n chẵn thì nhân n với tich_chan(n - 2)
''',
         solution=r'''
def tich_chan(n):
    # Tích các số chẵn từ 1 đến n
    if n < 2:
        return 1
    if n % 2 == 1:
        return tich_chan(n - 1)
    return n * tich_chan(n - 2)


n = int(input())
print(tich_chan(n))
''',
         hints=["Với n = 4: các số chẵn là 2 và 4, tích bằng 8.",
                "Nếu n chẵn thì tích = n × (tích các số chẵn đến n − 2); nếu n lẻ thì tích bằng tích các số chẵn đến n − 1.",
                "Cơ sở: n < 2 thì không còn số chẵn nào, trả về 1. Khi n = 1 đáp án là 1."],
         explain=r'''
Hàm xét số lớn nhất: số chẵn thì nhân vào, số lẻ thì bỏ qua, rồi gọi với số nhỏ hơn; cơ sở trả về 1 (tích rỗng).
Với n = 20 tích là 2 × 4 × … × 20 = 2^10 × 10! = 3 715 891 200, vượt kiểu `int` 32 bit của C nên trong C phải dùng
`long long`; Python không lo tràn số. Tên bài là "Tổng tích" nhưng đề yêu cầu tính tích.
''',
         tests=[dict(stdin="4\n", stdout="8\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="2\n"),
                dict(stdin="3\n", stdout="2\n"),
                dict(stdin="10\n", stdout="3840\n"),
                dict(stdin="20\n", stdout="3715891200\n")]),

    dict(id="lr-347", num=347, part="VI", topic="rec", level=2, mode="stdin",
         title="Hoán vị",
         statement=r'''
Cho một chuỗi `s`. Đổi chỗ các ký tự của s theo mọi cách, hỏi thu được bao nhiêu chuỗi **khác nhau**
(tính cả chính s)?

**Input:** một dòng chứa chuỗi `s` gồm chữ cái thường, không có dấu cách (1 ≤ độ dài ≤ 20).

**Output:** số hoán vị khác nhau của s.
''',
         samples=1,
         starter=r'''
# Viết hàm đệ quy giai_thua(n)
# Đếm số lần xuất hiện của mỗi chữ cái rồi dùng công thức hoán vị lặp
''',
         solution=r'''
def giai_thua(n):
    if n <= 1:
        return 1
    return n * giai_thua(n - 1)


s = input().strip()
kq = giai_thua(len(s))
for ch in set(s):
    kq //= giai_thua(s.count(ch))   # chia cho số cách đổi chỗ các chữ giống nhau
print(kq)
''',
         hints=["\"code\" có 4 chữ cái khác nhau nên có 4! = 24 cách sắp xếp. Nhưng \"aab\" chỉ có 3 chuỗi khác nhau: aab, aba, baa.",
                "Nếu mọi ký tự khác nhau, số hoán vị là n!. Khi một chữ xuất hiện c lần, đổi chỗ c chữ đó với nhau không tạo chuỗi mới, nên phải chia cho c!.",
                "Công thức: n! / (c1! × c2! × …) với c1, c2, … là số lần xuất hiện của từng chữ cái khác nhau. Viết hàm giai thừa đệ quy và dùng phép chia nguyên `//`.",
                "Đừng sinh hết các hoán vị rồi bỏ vào set: với 20 ký tự có tới 20! ≈ 2,4 × 10^18 hoán vị."],
         explain=r'''
Mỗi chuỗi khác nhau ứng với đúng c1! × c2! × … cách sắp xếp nếu coi các chữ giống nhau là phân biệt,
nên số chuỗi khác nhau là n! / (c1! × c2! × …); phép chia luôn chia hết nên dùng `//` để giữ số nguyên.
Ví dụ "banana": 6! / (3! × 2! × 1!) = 60. Đề sách ghi "chuỗi các từ" mà không nói rõ; ở đây quy ước chuỗi
chỉ gồm chữ cái thường. Python tính 20! chính xác, còn trong C cần `unsigned long long` (20! vẫn vừa 64 bit).
''',
         tests=[dict(stdin="code\n", stdout="24\n"),
                dict(stdin="a\n", stdout="1\n"),
                dict(stdin="aab\n", stdout="3\n"),
                dict(stdin="aaaa\n", stdout="1\n"),
                dict(stdin="banana\n", stdout="60\n"),
                dict(stdin="mississippi\n", stdout="34650\n"),
                dict(stdin="zzzzzzzzzzyyyyyyyyyy\n", stdout="184756\n"),
                dict(stdin="abcdefghijklmnopqrst\n", stdout="2432902008176640000\n")]),

    dict(id="lr-348", num=348, part="VI", topic="rec", level=1, mode="stdin",
         title="Tribonacci",
         statement=r'''
Dãy Tribonacci được định nghĩa: f(0) = 1, f(1) = 1, f(2) = 1 và f(i) = f(i − 1) + f(i − 2) + f(i − 3) với i ≥ 3.
Cho `n`, in ra f(n).

**Input:** một số nguyên `n` (1 ≤ n ≤ 10).

**Output:** giá trị f(n).
''',
         samples=1,
         starter=r'''
# Viết hàm đệ quy f(i) theo đúng định nghĩa, nhớ ba trường hợp cơ sở i = 0, 1, 2
''',
         solution=r'''
def f(i):
    if i <= 2:          # f(0) = f(1) = f(2) = 1
        return 1
    return f(i - 1) + f(i - 2) + f(i - 3)


n = int(input())
print(f(n))
''',
         hints=["Tính tay theo định nghĩa: f(3) = 1 + 1 + 1 = 3, f(4) = 3 + 1 + 1 = 5, f(5) = 5 + 3 + 1 = 9.",
                "Hàm đệ quy gọi lại chính nó với i − 1, i − 2, i − 3; cần đủ ba trường hợp cơ sở i = 0, 1, 2, nếu thiếu thì i âm sẽ đệ quy mãi.",
                "Gộp cơ sở thành một điều kiện `if i <= 2: return 1`."],
         explain=r'''
Lời giải dịch thẳng định nghĩa sang hàm đệ quy; với n ≤ 10 số lời gọi rất nhỏ.
Sách in đáp án 7 cho n = 5, không khớp với định nghĩa f(0) = 1 trong đề (theo đề f(5) = 9).
Số 7 ứng với dãy Tribonacci "chuẩn" bắt đầu 0, 1, 1, 2, 4, 7 (tức f(0) = 0); ở đây làm theo định nghĩa của đề nên ví dụ là 9.
Nếu n lớn (vài chục trở lên) nên lưu kết quả hoặc tính bằng vòng lặp, vì số lời gọi tăng theo hàm mũ.
''',
         tests=[dict(stdin="5\n", stdout="9\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="1\n"),
                dict(stdin="3\n", stdout="3\n"),
                dict(stdin="7\n", stdout="31\n"),
                dict(stdin="10\n", stdout="193\n")]),

    dict(id="lr-349", num=349, part="VI", topic="list", level=1, mode="stdin",
         title="Cộng trừ",
         statement=r'''
Cho dãy `n` số a1, a2, …, an. Đặt dấu cộng trước các số ở vị trí lẻ và dấu trừ trước các số ở vị trí chẵn
(vị trí đánh số từ 1), tức là tính a1 − a2 + a3 − a4 + …

**Input:** dòng đầu là `n` (1 ≤ n ≤ 10000); dòng thứ hai gồm n số nguyên ai (0 ≤ ai ≤ 1000).

**Output:** giá trị của biểu thức.
''',
         samples=1,
         starter=r'''
# Đọc n và danh sách a
# Duyệt từng phần tử, cộng hoặc trừ tùy theo vị trí
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
kq = 0
for i in range(n):
    if i % 2 == 0:      # chỉ số 0, 2, 4... của list là vị trí lẻ 1, 3, 5... trong đề
        kq += a[i]
    else:
        kq -= a[i]
print(kq)
''',
         hints=["Ví dụ 6 3 4: 6 − 3 + 4 = 7.",
                "Duyệt dãy, số ở vị trí lẻ thì cộng vào kết quả, vị trí chẵn thì trừ đi.",
                "Cẩn thận chỉ số: đề đánh số từ 1 còn list Python đánh số từ 0, nên phần tử `a[0]` (vị trí 1) được cộng, `a[1]` bị trừ, ..."],
         explain=r'''
Vị trí i trong đề ứng với chỉ số i − 1 của list, nên chỉ số chẵn được cộng, chỉ số lẻ bị trừ.
Kết quả có thể âm (ví dụ 0 1000 → −1000). Có thể viết gọn `sum(a[0::2]) - sum(a[1::2])`.
Bài nằm trong phần đệ quy, nhưng đệ quy theo từng phần tử với n = 10000 sẽ vượt giới hạn độ sâu đệ quy mặc định
của Python (khoảng 1000), nên dùng vòng lặp là an toàn.
''',
         tests=[dict(stdin="3\n6 3 4\n", stdout="7\n"),
                dict(stdin="1\n5\n", stdout="5\n"),
                dict(stdin="2\n0 1000\n", stdout="-1000\n"),
                dict(stdin="4\n1 2 3 4\n", stdout="-2\n"),
                dict(stdin="5\n1000 0 1000 0 1000\n", stdout="3000\n"),
                dict(stdin="9999\n" + " ".join(["1000"] * 9999) + "\n", stdout="1000\n"),
                dict(stdin="10000\n" + " ".join(str(i % 1001) for i in range(10000)) + "\n", stdout="5\n")]),

    dict(id="lr-350", num=350, part="VI", topic="list", level=1, mode="stdin",
         title="Nhân chia",
         statement=r'''
Cho dãy `n` số a1, a2, …, an. Đặt phép nhân trước các số ở vị trí lẻ và phép chia trước các số ở vị trí chẵn,
rồi tính từ trái sang phải: a1 : a2 × a3 : a4 × …

Dữ liệu bảo đảm mỗi phép chia đều có số chia khác 0 và **chia hết** (kết quả luôn là số nguyên).

**Input:** dòng đầu là `n` (1 ≤ n ≤ 100); dòng thứ hai gồm n số nguyên ai (0 ≤ ai ≤ 100).

**Output:** giá trị của biểu thức (số nguyên).
''',
         samples=1,
         starter=r'''
# Đọc n và danh sách a; bắt đầu với kq = 1
# Vị trí lẻ thì nhân, vị trí chẵn thì chia (từ trái sang phải)
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
kq = 1
for i in range(n):
    if i % 2 == 0:          # vị trí lẻ trong đề: nhân
        kq = kq * a[i]
    else:                   # vị trí chẵn: chia (đề bảo đảm chia hết)
        kq = kq // a[i]
print(kq)
''',
         hints=["Ví dụ 6 3 4: (6 : 3) × 4 = 8.",
                "Bắt đầu với kq = 1 (vì số đầu tiên mang phép nhân), rồi duyệt dãy: vị trí lẻ nhân, vị trí chẵn chia.",
                "Dùng phép chia nguyên `//`: phép `/` của Python luôn cho số thực nên sẽ in `8.0` thay vì `8`."],
         explain=r'''
Biểu thức được tính đúng thứ tự từ trái sang phải giống như C. Vì đề bảo đảm mọi phép chia đều chia hết, phép `//`
cho kết quả chính xác; nếu dùng `/` thì kết quả là số thực, in ra `8.0` và bị chấm sai, đồng thời với số lớn còn mất
độ chính xác. Với n = 100 kết quả có thể rất lớn (ví dụ 2^50), Python vẫn tính đúng nhờ số nguyên không giới hạn,
còn C sẽ bị tràn số. Đề sách chỉ nói "luôn chia được"; ở đây nói rõ là chia hết để đáp án là số nguyên duy nhất.
''',
         tests=[dict(stdin="3\n6 3 4\n", stdout="8\n"),
                dict(stdin="1\n7\n", stdout="7\n"),
                dict(stdin="2\n100 4\n", stdout="25\n"),
                dict(stdin="5\n0 7 5 3 9\n", stdout="0\n"),
                dict(stdin="6\n10 5 9 6 100 50\n", stdout="6\n"),
                dict(stdin="7\n100 1 100 1 100 1 100\n", stdout="100000000\n"),
                dict(stdin="100\n" + " ".join(["2", "1"] * 50) + "\n", stdout="1125899906842624\n")]),

    dict(id="lr-351", num=351, part="VI", topic="rec", level=2, mode="stdin",
         title="Con mã",
         statement=r'''
Trên bàn cờ `n × n` có một quân tướng đứng yên và một quân mã. Quân mã đi theo hình chữ L (2 ô theo một hướng
rồi 1 ô theo hướng vuông góc) và được đi bao nhiêu nước tùy ý. Hỏi quân mã có thể đến được ô của quân tướng (ăn tướng) không?

**Input:** dòng đầu là `n` (1 ≤ n ≤ 15); dòng thứ hai gồm 4 số: hàng, cột của quân tướng rồi hàng, cột của quân mã
(đánh số từ 1). Hai quân đứng ở hai ô khác nhau.

**Output:** `YES` nếu mã đến được ô của tướng, ngược lại `NO`.

Ví dụ: bàn 3 × 3, tướng ở giữa bàn; quân mã đi được tới mọi ô trừ ô chính giữa nên không ăn được tướng.
''',
         samples=1,
         starter=r'''
# Đọc n và tọa độ; tạo bảng da_den đánh dấu các ô mã đã tới
# Viết hàm đệ quy loang(x, y) thử 8 nước đi của mã
''',
         solution=r'''
n = int(input())
xt, yt, xm, ym = map(int, input().split())
da_den = [[False] * (n + 1) for _ in range(n + 1)]
BUOC = [(1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2)]


def loang(x, y):
    # Đánh dấu mọi ô quân mã đi tới được từ ô (x, y)
    da_den[x][y] = True
    for dx, dy in BUOC:
        u, v = x + dx, y + dy
        if 1 <= u <= n and 1 <= v <= n and not da_den[u][v]:
            loang(u, v)


loang(xm, ym)
print("YES" if da_den[xt][yt] else "NO")
''',
         hints=["Vẽ bàn 3 × 3 với mã ở (1, 2): mã nhảy được tới (3, 1), (3, 3), rồi tiếp tục tới các ô viền khác, nhưng không bao giờ tới được ô (2, 2) ở giữa.",
                "\"Đi bao nhiêu nước tùy ý\" nghĩa là hỏi ô của tướng có nằm trong vùng liên thông với ô của mã hay không. Hãy loang (DFS) từ ô của mã.",
                "Hàm `loang(x, y)` đánh dấu ô (x, y) rồi thử 8 nước nhảy; nước nào còn trong bàn và chưa đánh dấu thì gọi đệ quy. Phải đánh dấu trước khi gọi tiếp, nếu không sẽ đệ quy vô hạn.",
                "Loang xong chỉ cần xem ô của tướng đã được đánh dấu chưa. Bàn 2 × 2 thì mã không nhảy được nước nào."],
         explain=r'''
Loang theo chiều sâu đánh dấu đúng tập các ô mã có thể tới sau một số nước bất kỳ; mỗi ô được thăm tối đa một lần
nên độ sâu đệ quy không quá n² = 225 tầng, an toàn với Python. Tướng đứng yên nên chỉ cần kiểm tra ô của tướng có
được đánh dấu hay không. Nhận xét thêm: với n ≥ 4 quân mã đi tới được mọi ô, nên đáp án chỉ có thể là `NO` khi n ≤ 3.
Sách ghi n ≤ 10000 ở đề nhưng n ≤ 15 ở phần INPUT; ở đây dùng n ≤ 15 (với n lớn thì nên dùng nhận xét trên thay vì loang).
''',
         tests=[dict(stdin="3\n2 2 1 2\n", stdout="NO\n"),
                dict(stdin="3\n1 1 3 3\n", stdout="YES\n"),
                dict(stdin="3\n3 2 1 1\n", stdout="YES\n"),
                dict(stdin="3\n1 2 2 2\n", stdout="NO\n"),
                dict(stdin="2\n1 1 2 2\n", stdout="NO\n"),
                dict(stdin="4\n1 1 1 2\n", stdout="YES\n"),
                dict(stdin="4\n2 2 3 3\n", stdout="YES\n"),
                dict(stdin="15\n15 15 1 1\n", stdout="YES\n")]),
]

PROBLEMS += [
    dict(id="lr-352", num=352, part="VII", topic="cond", level=2, mode="stdin",
         title="Tam giác #1",
         statement=r'''
Cho bốn điểm A, B, C, D có tọa độ nguyên. Kiểm tra điểm D có nằm trong tam giác ABC hay không;
D nằm trên một cạnh (hoặc trùng đỉnh) cũng tính là nằm trong. Dữ liệu bảo đảm A, B, C không thẳng hàng.

**Input:** một dòng gồm 8 số nguyên xa ya xb yb xc yc xd yd (|mỗi số| ≤ 10^6).

**Output:** `YES` nếu D nằm trong tam giác ABC, ngược lại `NO`.
''',
         samples=1,
         starter=r'''
# Đọc 8 số; viết hàm tính hai lần diện tích tam giác từ tọa độ (dùng tích có hướng)
# So sánh tổng diện tích ABD + BCD + CAD với diện tích ABC
''',
         solution=r'''
def s2(x1, y1, x2, y2, x3, y3):
    # Hai lần diện tích tam giác (luôn là số nguyên không âm)
    return abs((x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1))


xa, ya, xb, yb, xc, yc, xd, yd = map(int, input().split())
abc = s2(xa, ya, xb, yb, xc, yc)
tong = s2(xa, ya, xb, yb, xd, yd) + s2(xb, yb, xc, yc, xd, yd) + s2(xc, yc, xa, ya, xd, yd)
print("YES" if tong == abc else "NO")
''',
         hints=["Ví dụ: tam giác (0, 0), (0, 3), (3, 0) là tam giác vuông có cạnh huyền x + y = 3; điểm (1, 1) có 1 + 1 < 3 nên nằm trong.",
                "Nối D với ba đỉnh, được ba tam giác ABD, BCD, CAD. Nếu D nằm trong (hoặc trên cạnh) thì tổng diện tích ba tam giác đúng bằng diện tích ABC; nếu D nằm ngoài thì tổng lớn hơn.",
                "Diện tích từ tọa độ: S = |(xb − xa)(yc − ya) − (xc − xa)(yb − ya)| / 2. Hãy so sánh **hai lần** diện tích để mọi phép tính đều là số nguyên, tránh sai số số thực."],
         explain=r'''
Khi D ở trong tam giác (kể cả trên cạnh), ba tam giác ABD, BCD, CAD lát kín ABC nên tổng diện tích bằng nhau;
khi D ở ngoài, chúng phủ ABC và còn thừa ra ngoài, tổng lớn hơn hẳn. Dùng hai lần diện tích (số nguyên) giúp so sánh
bằng `==` chính xác tuyệt đối; nếu chia 2 và so sánh số thực có thể gặp sai số. Với tọa độ tới 10^6 tích lên tới cỡ 10^13,
Python không tràn số (trong C cần `long long`). Cách khác: xét dấu ba tích có hướng, D ở trong khi chúng không trái dấu nhau.
''',
         tests=[dict(stdin="0 0 0 3 3 0 1 1\n", stdout="YES\n"),
                dict(stdin="0 0 0 3 3 0 2 2\n", stdout="NO\n"),
                dict(stdin="0 0 0 3 3 0 1 2\n", stdout="YES\n"),
                dict(stdin="0 0 0 3 3 0 0 0\n", stdout="YES\n"),
                dict(stdin="0 0 0 3 3 0 -1 0\n", stdout="NO\n"),
                dict(stdin="0 0 0 3 3 0 0 4\n", stdout="NO\n"),
                dict(stdin="-1000000 -1000000 1000000 -1000000 0 1000000 0 0\n", stdout="YES\n"),
                dict(stdin="-1000000 -1000000 1000000 -1000000 0 1000000 999999 999999\n", stdout="NO\n")]),

    dict(id="lr-353", num=353, part="VII", topic="expr", level=1, mode="stdin",
         title="Phương trình bậc 1",
         statement=r'''
Cho ba số nguyên a, b, c. Giải phương trình a·x + b = c. Dữ liệu bảo đảm a ≠ 0 và nghiệm x là số nguyên.

**Input:** một dòng gồm ba số nguyên `a`, `b`, `c` (|a|, |b|, |c| ≤ 10000).

**Output:** nghiệm x.
''',
         samples=1,
         starter=r'''
# Đọc a, b, c; chuyển vế: x = (c - b) / a
# Nhớ in ra số nguyên, không in dạng 1.0
''',
         solution=r'''
a, b, c = map(int, input().split())
print((c - b) // a)     # đề bảo đảm (c - b) chia hết cho a
''',
         hints=["Với 1 1 2: x + 1 = 2 nên x = 1.",
                "Chuyển vế: a·x = c − b, suy ra x = (c − b) / a.",
                "Phép `/` của Python cho số thực (in ra `1.0`). Vì đề bảo đảm chia hết, dùng `//` để được số nguyên."],
         explain=r'''
Từ a·x + b = c suy ra x = (c − b) / a. Vì (c − b) chia hết cho a nên phép `//` cho đúng nghiệm, kể cả khi số âm
(phép `//` của Python làm tròn xuống, nhưng khi chia hết thì không có gì để làm tròn). Lỗi hay gặp là dùng `/` rồi in
`-4.0` thay vì `-4`, hoặc quên đổi dấu b khi chuyển vế.
''',
         tests=[dict(stdin="1 1 2\n", stdout="1\n"),
                dict(stdin="2 3 -5\n", stdout="-4\n"),
                dict(stdin="-3 0 9\n", stdout="-3\n"),
                dict(stdin="5 7 7\n", stdout="0\n"),
                dict(stdin="-10000 10000 -10000\n", stdout="2\n"),
                dict(stdin="4 -10000 10000\n", stdout="5000\n")]),

    dict(id="lr-354", num=354, part="VII", topic="cond", level=1, mode="stdin",
         title="Phương trình bậc hai",
         statement=r'''
Cho ba số nguyên a, b, c với a ≠ 0. Cho biết phương trình a·x² + b·x + c = 0 có bao nhiêu nghiệm thực **phân biệt**.

**Input:** một dòng gồm ba số nguyên `a`, `b`, `c` (|a|, |b|, |c| ≤ 10000, a ≠ 0).

**Output:** số nghiệm phân biệt (0, 1 hoặc 2).
''',
         samples=2,
         starter=r'''
# Đọc a, b, c; tính biệt thức delta = b*b - 4*a*c
# So sánh delta với 0 để kết luận
''',
         solution=r'''
a, b, c = map(int, input().split())
delta = b * b - 4 * a * c
if delta > 0:
    print(2)
elif delta == 0:
    print(1)
else:
    print(0)
''',
         hints=["Với 1 3 2: Δ = 9 − 8 = 1 > 0 nên có 2 nghiệm (−1 và −2). Với −1 0 −1: Δ = 0 − 4 = −4 < 0 nên vô nghiệm.",
                "Tính Δ = b² − 4ac: Δ > 0 có 2 nghiệm phân biệt, Δ = 0 có 1 nghiệm (kép), Δ < 0 vô nghiệm.",
                "a, b, c là số nguyên nên Δ cũng là số nguyên, so sánh với 0 hoàn toàn chính xác; không cần tính căn."],
         explain=r'''
Số nghiệm thực của phương trình bậc hai chỉ phụ thuộc dấu của biệt thức Δ = b² − 4ac. Vì Δ tính bằng số nguyên nên
không có sai số. Nghiệm kép chỉ tính là 1 nghiệm phân biệt (ví dụ 1 2 1 → 1). Với |a|, |b|, |c| ≤ 10000 thì |Δ| ≤ 5·10^8,
vẫn vừa kiểu `int` của C. Đề sách không nói a có thể bằng 0 hay không; ở đây quy ước a ≠ 0 (bài 356 xét đủ trường hợp a = 0).
''',
         tests=[dict(stdin="1 3 2\n", stdout="2\n"),
                dict(stdin="-1 0 -1\n", stdout="0\n"),
                dict(stdin="1 2 1\n", stdout="1\n"),
                dict(stdin="1 0 0\n", stdout="1\n"),
                dict(stdin="4 4 1\n", stdout="1\n"),
                dict(stdin="-5 1 -1\n", stdout="0\n"),
                dict(stdin="10000 -10000 -10000\n", stdout="2\n")]),

    dict(id="lr-355", num=355, part="VII", topic="cond", level=1, mode="stdin",
         title="Hình tròn #1",
         statement=r'''
Cho đường tròn tâm O(x0, y0) bán kính r và điểm M(xm, ym), tất cả là số nguyên. Kiểm tra M có nằm trong hình tròn
hay không; M nằm trên đường tròn cũng tính là nằm trong.

**Input:** một dòng gồm 5 số nguyên x0 y0 xm ym r (|x0|, |y0|, |xm|, |ym| ≤ 10^6, 0 ≤ r ≤ 10^6).

**Output:** `YES` nếu M nằm trong hình tròn, ngược lại `NO`.
''',
         samples=1,
         starter=r'''
# Đọc 5 số; so sánh bình phương khoảng cách OM với r*r
''',
         solution=r'''
x0, y0, xm, ym, r = map(int, input().split())
d2 = (xm - x0) ** 2 + (ym - y0) ** 2     # bình phương khoảng cách OM
print("YES" if d2 <= r * r else "NO")
''',
         hints=["Ví dụ: O(0, 0), M(1, 1) cách O một khoảng √2 ≈ 1,41 ≤ 6 nên M nằm trong.",
                "M nằm trong (hoặc trên) đường tròn khi OM ≤ r, với OM = √((xm − x0)² + (ym − y0)²).",
                "So sánh OM² ≤ r² để chỉ dùng số nguyên, không cần căn bậc hai và không lo sai số; nhớ dùng `<=` vì điểm trên đường tròn cũng tính."],
         explain=r'''
Vì cả hai vế không âm nên OM ≤ r tương đương OM² ≤ r², và phép so sánh số nguyên này chính xác tuyệt đối.
Nếu dùng `math.sqrt` rồi so sánh số thực thì điểm nằm đúng trên đường tròn (ví dụ (3, 4) với r = 5) vẫn đúng ở đây,
nhưng nói chung dễ gặp sai số. Với tọa độ tới 10^6, OM² có thể tới 8·10^12, trong C phải dùng `long long`.
''',
         tests=[dict(stdin="0 0 1 1 6\n", stdout="YES\n"),
                dict(stdin="0 0 3 4 5\n", stdout="YES\n"),
                dict(stdin="0 0 3 4 4\n", stdout="NO\n"),
                dict(stdin="5 5 5 5 0\n", stdout="YES\n"),
                dict(stdin="0 0 0 1000000 1000000\n", stdout="YES\n"),
                dict(stdin="-1000000 -1000000 1000000 1000000 1000000\n", stdout="NO\n")]),

    dict(id="lr-356", num=356, part="VII", topic="cond", level=2, mode="stdin",
         title="Phương trình bậc 2 (2)",
         statement=r'''
Cho ba số nguyên a, b, c. Giải phương trình a·x² + b·x + c = 0 (a có thể bằng 0).

**Input:** một dòng gồm ba số nguyên `a`, `b`, `c` (|a|, |b|, |c| ≤ 10000).

**Output:**
- `NO` nếu phương trình vô nghiệm;
- một số thực nếu phương trình có đúng một nghiệm;
- hai số thực cách nhau một dấu cách nếu có hai nghiệm phân biệt (nghiệm nhỏ in trước);
- `Inf` nếu phương trình có vô số nghiệm.

Mọi số in ra làm tròn đến 2 chữ số sau dấu thập phân; nếu kết quả làm tròn là `-0.00` thì in `0.00`.
''',
         samples=2,
         starter=r'''
# Xét a == 0 trước (phương trình bậc nhất b*x + c = 0), sau đó mới xét delta
# Viết hàm định dạng số với 2 chữ số thập phân, đổi "-0.00" thành "0.00"
''',
         solution=r'''
import math

a, b, c = map(int, input().split())


def dep(x):
    # Định dạng 2 chữ số thập phân, tránh in "-0.00"
    s = f"{x:.2f}"
    if s == "-0.00":
        s = "0.00"
    return s


if a == 0:
    if b == 0:
        print("Inf" if c == 0 else "NO")
    else:
        print(dep(-c / b))
else:
    delta = b * b - 4 * a * c
    if delta < 0:
        print("NO")
    elif delta == 0:
        print(dep(-b / (2 * a)))
    else:
        x1 = (-b - math.sqrt(delta)) / (2 * a)
        x2 = (-b + math.sqrt(delta)) / (2 * a)
        if x1 > x2:          # a < 0 thì thứ tự bị đảo
            x1, x2 = x2, x1
        print(dep(x1), dep(x2))
''',
         hints=["Với 1 3 2: Δ = 1, hai nghiệm −2 và −1, in nghiệm nhỏ trước: `-2.00 -1.00`. Với −1 0 −1: Δ < 0 nên in `NO`.",
                "Chia trường hợp: a = 0 thì là phương trình b·x + c = 0 (b = 0 và c = 0: vô số nghiệm `Inf`; b = 0, c ≠ 0: `NO`; b ≠ 0: một nghiệm −c/b). a ≠ 0 thì xét Δ = b² − 4ac.",
                "Khi Δ > 0 tính x1, x2 = (−b ∓ √Δ) / (2a). Nếu a < 0 thì x1 lại lớn hơn x2, nên phải so sánh rồi đổi chỗ trước khi in.",
                "In bằng `f\"{x:.2f}\"`. Phép chia 0 cho số âm cho ra −0.0 và in thành `-0.00`; hãy viết một hàm nhỏ đổi chuỗi `-0.00` thành `0.00`."],
         explain=r'''
Lời giải xét đủ bốn tình huống: vô số nghiệm, vô nghiệm, một nghiệm (bậc nhất hoặc nghiệm kép) và hai nghiệm.
Δ tính bằng số nguyên nên việc phân loại chính xác; chỉ phần căn và phép chia dùng số thực, sai số nhỏ không ảnh hưởng
khi làm tròn 2 chữ số. Hai bẫy thường gặp: quên trường hợp a = 0 (chia cho 0), và quên đổi thứ tự nghiệm khi a < 0.
Số thực −0.0 (ví dụ 0 / (−5)) được Python và C đều in thành `-0.00`; đề sách không nói rõ, ở đây quy ước in `0.00`.
''',
         tests=[dict(stdin="1 3 2\n", stdout="-2.00 -1.00\n"),
                dict(stdin="-1 0 -1\n", stdout="NO\n"),
                dict(stdin="0 0 0\n", stdout="Inf\n"),
                dict(stdin="0 0 5\n", stdout="NO\n"),
                dict(stdin="0 2 -3\n", stdout="1.50\n"),
                dict(stdin="0 -5 0\n", stdout="0.00\n"),
                dict(stdin="1 -2 1\n", stdout="1.00\n"),
                dict(stdin="-3 0 0\n", stdout="0.00\n"),
                dict(stdin="-1 0 4\n", stdout="-2.00 2.00\n"),
                dict(stdin="1 1 -1\n", stdout="-1.62 0.62\n"),
                dict(stdin="2 10000 3\n", stdout="-5000.00 0.00\n")]),

    dict(id="lr-357", num=357, part="VII", topic="expr", level=1, mode="stdin",
         title="Đường thẳng #1",
         statement=r'''
Cho hai đường thẳng y = a1·x + b1 và y = a2·x + b2. Tìm tọa độ giao điểm của chúng.
Dữ liệu bảo đảm a1 ≠ a2 và giao điểm có tọa độ nguyên.

**Input:** một dòng gồm 4 số nguyên `a1`, `b1`, `a2`, `b2` (|a1|, |a2|, |b1|, |b2| ≤ 1000).

**Output:** hai số nguyên x và y của giao điểm, cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Đọc a1, b1, a2, b2; giải a1*x + b1 = a2*x + b2 để tìm x, rồi tính y
''',
         solution=r'''
a1, b1, a2, b2 = map(int, input().split())
x = (b2 - b1) // (a1 - a2)      # đề bảo đảm chia hết
y = a1 * x + b1
print(x, y)
''',
         hints=["Ví dụ y = x và y = 2x − 2: cho x = 2x − 2 được x = 2, y = 2.",
                "Tại giao điểm hai tung độ bằng nhau: a1·x + b1 = a2·x + b2, suy ra x = (b2 − b1) / (a1 − a2).",
                "Thay x vào một trong hai phương trình để có y. Dùng `//` vì đề bảo đảm x nguyên, tránh in `2.0`."],
         explain=r'''
Giao điểm là nghiệm của hệ hai phương trình; trừ vế theo vế được (a1 − a2)·x = b2 − b1. Vì a1 ≠ a2 nên có đúng một
nghiệm, và đề bảo đảm nó nguyên nên phép `//` cho kết quả chính xác (kể cả khi tử hoặc mẫu âm). Đề sách không nói định dạng
khi giao điểm không nguyên hoặc hai đường song song; ở đây thêm điều kiện bảo đảm để đáp án khớp với ví dụ `2 2`.
''',
         tests=[dict(stdin="1 0 2 -2\n", stdout="2 2\n"),
                dict(stdin="0 5 1 0\n", stdout="5 5\n"),
                dict(stdin="-3 7 2 -8\n", stdout="3 -2\n"),
                dict(stdin="2 3 -1 3\n", stdout="0 3\n"),
                dict(stdin="1000 -1000 -1000 1000\n", stdout="1 0\n"),
                dict(stdin="-1 -1000 1 1000\n", stdout="-1000 0\n")]),

    dict(id="lr-358", num=358, part="VII", topic="loop", level=1, mode="stdin",
         title="Đường gấp khúc",
         statement=r'''
Cho n điểm A1, A2, …, An có tọa độ nguyên. Tính độ dài đường gấp khúc A1A2…An, tức tổng độ dài các đoạn
A1A2, A2A3, …, An−1An.

**Input:** dòng đầu là `n` (1 ≤ n ≤ 100000); n dòng tiếp theo, mỗi dòng gồm hai số nguyên x, y là tọa độ một điểm
(−10000 ≤ x, y ≤ 10000).

**Output:** độ dài đường gấp khúc, in đúng 6 chữ số sau dấu thập phân.
''',
         samples=1,
         starter=r'''
# Đọc n và lần lượt từng điểm; giữ lại điểm trước đó
# Cộng dồn khoảng cách giữa hai điểm liên tiếp, in với 6 chữ số thập phân
''',
         solution=r'''
import math

n = int(input())
tong = 0.0
x_truoc, y_truoc = map(int, input().split())
for _ in range(n - 1):
    x, y = map(int, input().split())
    tong += math.hypot(x - x_truoc, y - y_truoc)   # độ dài đoạn nối hai điểm liên tiếp
    x_truoc, y_truoc = x, y
print(f"{tong:.6f}")
''',
         hints=["Ví dụ hai điểm (0, 0) và (0, 1): đường gấp khúc chỉ có một đoạn dài 1, in `1.000000`.",
                "Độ dài đoạn nối (x1, y1) và (x2, y2) là √((x2 − x1)² + (y2 − y1)²), có thể dùng `math.hypot(x2 - x1, y2 - y1)`.",
                "Không cần lưu cả n điểm: chỉ giữ điểm vừa đọc trước đó, mỗi lần đọc điểm mới thì cộng độ dài đoạn vào tổng. In bằng `f\"{tong:.6f}\"`."],
         explain=r'''
Đường gấp khúc gồm n − 1 đoạn nối các điểm liên tiếp, nên chỉ cần cộng dồn độ dài từng đoạn; lời giải chạy O(n).
Khi n = 1 không có đoạn nào, kết quả là `0.000000`. Lỗi hay gặp là nối thêm đoạn từ An về A1 (đó là chu vi đa giác,
không phải đường gấp khúc) hoặc in thiếu chữ số thập phân. `math.hypot` tương đương `math.sqrt(dx*dx + dy*dy)`.
''',
         tests=[dict(stdin="2\n0 0\n0 1\n", stdout="1.000000\n"),
                dict(stdin="1\n5 5\n", stdout="0.000000\n"),
                dict(stdin="3\n0 0\n3 4\n3 4\n", stdout="5.000000\n"),
                dict(stdin="4\n0 0\n1 1\n2 0\n3 1\n", stdout="4.242641\n"),
                dict(stdin="3\n-10000 -10000\n10000 10000\n-10000 10000\n", stdout="48284.271247\n"),
                dict(stdin="2000\n" + "0 0\n3 4\n" * 1000, stdout="9995.000000\n")]),

    dict(id="lr-359", num=359, part="VII", topic="cond", level=2, mode="stdin",
         title="Tam giác #2",
         statement=r'''
Cho bốn số A, B, C, D. Chọn ra ba số trong bốn số làm độ dài ba cạnh. Hỏi có tạo được tam giác không?
- In `NONDEGENERATE` nếu có cách chọn tạo được tam giác thật sự (tổng hai cạnh bất kỳ lớn hơn cạnh còn lại);
- nếu không, in `DEGENERATE` nếu có cách chọn tạo được tam giác suy biến (tổng hai cạnh bằng cạnh thứ ba);
- nếu cả hai đều không được, in `IMPOSSIBLE`.

**Input:** một dòng gồm 4 số nguyên `A`, `B`, `C`, `D` (0 ≤ A, B, C, D ≤ 100).

**Output:** một trong ba từ trên.
''',
         samples=1,
         starter=r'''
# Đọc 4 số; thử cả 4 cách chọn bộ ba
# Với mỗi bộ ba đã sắp xếp x <= y <= z: so sánh x + y với z
''',
         solution=r'''
a = list(map(int, input().split()))
co_that = False         # có bộ ba tạo tam giác thật sự
co_suy_bien = False     # có bộ ba tạo tam giác suy biến
for i in range(4):
    for j in range(i + 1, 4):
        for k in range(j + 1, 4):
            x, y, z = sorted([a[i], a[j], a[k]])
            if x + y > z:
                co_that = True
            elif x + y == z:
                co_suy_bien = True
if co_that:
    print("NONDEGENERATE")
elif co_suy_bien:
    print("DEGENERATE")
else:
    print("IMPOSSIBLE")
''',
         hints=["Với 3 4 5 6: chọn 3, 4, 5 có 3 + 4 > 5 nên tạo được tam giác thật sự.",
                "Có 4 cách chọn 3 số trong 4 số. Sắp xếp bộ ba thành x ≤ y ≤ z thì chỉ cần so sánh x + y với z: lớn hơn là tam giác thật, bằng là suy biến.",
                "Ghi nhận kết quả của mọi bộ ba rồi mới kết luận theo thứ tự ưu tiên: NONDEGENERATE trước, DEGENERATE sau, cuối cùng IMPOSSIBLE. Đừng in ngay khi gặp bộ ba suy biến đầu tiên."],
         explain=r'''
Ba đoạn x ≤ y ≤ z tạo tam giác khi x + y > z (hai bất đẳng thức còn lại tự đúng), và tạo tam giác suy biến (ba điểm
thẳng hàng) khi x + y = z. Lời giải thử cả 4 bộ ba rồi kết luận theo mức ưu tiên, nên bộ 3 4 5 1 vẫn ra NONDEGENERATE dù
bộ (1, 3, 4) suy biến. Sách gọi tam giác suy biến là "tam giác lõm". Ví dụ của sách chỉ in ba số "3 4 5" trong khi đề cần
bốn số; ở đây bổ sung thành "3 4 5 6" (đáp án không đổi).
''',
         tests=[dict(stdin="3 4 5 6\n", stdout="NONDEGENERATE\n"),
                dict(stdin="3 4 5 1\n", stdout="NONDEGENERATE\n"),
                dict(stdin="1 2 3 10\n", stdout="DEGENERATE\n"),
                dict(stdin="1 2 4 8\n", stdout="IMPOSSIBLE\n"),
                dict(stdin="0 0 0 0\n", stdout="DEGENERATE\n"),
                dict(stdin="0 1 5 10\n", stdout="IMPOSSIBLE\n"),
                dict(stdin="100 100 100 100\n", stdout="NONDEGENERATE\n")]),
]

PROBLEMS += [
    dict(id="lr-361", num=361, part="VII", topic="expr", level=2, mode="stdin",
         title="Hệ phương trình bậc 1",
         statement=r'''
Giải hệ phương trình hai ẩn x, y:

- a·x + b·y = c
- a'·x + b'·y = c'

Dữ liệu bảo đảm hệ có nghiệm duy nhất và x, y đều là số nguyên.

**Input:** một dòng gồm 6 số nguyên a, b, c, a', b', c' (giá trị tuyệt đối mỗi số ≤ 1000).

**Output:** hai số nguyên x và y, cách nhau một dấu cách (x in trước).
''',
         samples=1,
         starter=r'''
# Đọc 6 số; tính định thức D = a*b' - a'*b và Dx, Dy theo quy tắc Cramer
# In x = Dx / D, y = Dy / D (là số nguyên)
''',
         solution=r'''
a, b, c, a2, b2, c2 = map(int, input().split())
d = a * b2 - a2 * b          # định thức của hệ (khác 0 vì nghiệm duy nhất)
dx = c * b2 - c2 * b
dy = a * c2 - a2 * c
print(dx // d, dy // d)      # đề bảo đảm chia hết
''',
         hints=["Với 1 1 2 2 3 5: hệ x + y = 2, 2x + 3y = 5 có nghiệm x = 1, y = 1.",
                "Quy tắc Cramer: D = a·b' − a'·b, Dx = c·b' − c'·b, Dy = a·c' − a'·c. Khi D ≠ 0 thì x = Dx / D, y = Dy / D.",
                "Mọi phép tính đều là số nguyên; vì đề bảo đảm nghiệm nguyên nên dùng `//` để in ra số nguyên chứ không phải `1.0`."],
         explain=r'''
Nhân phương trình thứ nhất với b', phương trình thứ hai với b rồi trừ đi sẽ khử y và được D·x = Dx; tương tự với y.
Vì nghiệm duy nhất nên D ≠ 0, và vì nghiệm nguyên nên Dx, Dy chia hết cho D, phép `//` cho kết quả đúng kể cả khi số âm.
Đề sách ghi "in ra nghiệm nhỏ trước", không rõ nghĩa với hệ hai ẩn; ở đây quy ước in x rồi đến y.
Trong sách, bảng "8 3 5 → 8" đặt cạnh bài này là ví dụ của bài trước (Hình căn bản) nên không dùng.
''',
         tests=[dict(stdin="1 1 2 2 3 5\n", stdout="1 1\n"),
                dict(stdin="2 -1 0 1 1 9\n", stdout="3 6\n"),
                dict(stdin="1 0 -7 0 1 4\n", stdout="-7 4\n"),
                dict(stdin="3 2 1 5 3 2\n", stdout="1 -1\n"),
                dict(stdin="0 3 -9 2 0 8\n", stdout="4 -3\n"),
                dict(stdin="-4 7 1 1 1 8\n", stdout="5 3\n")]),

    dict(id="lr-362", num=362, part="VII", topic="while", level=2, mode="stdin",
         title="Lũy thừa",
         statement=r'''
Cho ba số nguyên a, n, mod. Tính a^n % mod (số dư khi chia a^n cho mod). Quy ước a^0 = 1.

**Input:** một dòng gồm ba số nguyên `a`, `n`, `mod` (0 ≤ a ≤ 10^9, 0 ≤ n ≤ 10^18, 1 ≤ mod ≤ 10^9).

**Output:** giá trị a^n % mod.
''',
         samples=1,
         starter=r'''
# Đọc a, n, mod
# Dùng lũy thừa nhanh: bình phương a và chia đôi n sau mỗi bước, luôn lấy dư cho mod
''',
         solution=r'''
a, n, mod = map(int, input().split())
kq = 1 % mod        # mod = 1 thì mọi số dư đều là 0
a %= mod
while n > 0:
    if n % 2 == 1:          # bit cuối của n bằng 1: nhân thêm a vào kết quả
        kq = kq * a % mod
    a = a * a % mod         # a, a^2, a^4, a^8, ...
    n //= 2
print(kq)
''',
         hints=["Ví dụ 2^10 = 1024, chia 1000 dư 24.",
                "n có thể tới 10^18 nên không thể nhân a với chính nó n lần. Dùng tính chất a^n = (a^(n/2))² khi n chẵn và a^n = a · a^(n−1) khi n lẻ: chỉ cần khoảng log2(n) ≈ 60 bước.",
                "Cài bằng vòng lặp: trong khi n > 0, nếu n lẻ thì nhân a vào kết quả; sau đó a = a·a, n = n // 2. Luôn lấy `% mod` sau mỗi phép nhân để số không phình to.",
                "Khởi tạo kết quả bằng `1 % mod` chứ không phải 1, để trường hợp mod = 1 vẫn in 0."],
         explain=r'''
Viết n ở dạng nhị phân, a^n là tích các a^(2^i) ứng với các bit 1 của n; vòng lặp lần lượt tạo a, a², a⁴, … và nhân
những lũy thừa cần thiết, nên chỉ mất khoảng 60 vòng với n ≤ 10^18. Lấy dư sau mỗi phép nhân là hợp lệ vì
(x·y) % m = ((x % m)·(y % m)) % m, và giữ các số luôn nhỏ hơn 10^18 (trong C vẫn vừa `long long`).
Python có sẵn `pow(a, n, mod)` làm đúng việc này. Lỗi hay gặp: tính `a ** n % mod` (quá chậm với n lớn) hoặc quên
trường hợp mod = 1.
''',
         tests=[dict(stdin="2 10 1000\n", stdout="24\n"),
                dict(stdin="3 0 7\n", stdout="1\n"),
                dict(stdin="5 3 1\n", stdout="0\n"),
                dict(stdin="7 2 50\n", stdout="49\n"),
                dict(stdin="0 5 13\n", stdout="0\n"),
                dict(stdin="2 1000000000000000000 1000000007\n", stdout="719476260\n"),
                dict(stdin="123456789 987654321 1000000000\n", stdout="974933589\n")]),

    dict(id="lr-363", num=363, part="VII", topic="loop", level=1, mode="stdin",
         title="Tổng các giai thừa",
         statement=r'''
Cho n và mod. Tính S = (1! + 2! + 3! + … + n!) % mod.

**Input:** một dòng gồm hai số nguyên `n`, `mod` (1 ≤ n ≤ 10^6, 1 ≤ mod ≤ 10^9).

**Output:** giá trị S.
''',
         samples=1,
         starter=r'''
# Đọc n, mod; dùng một biến giữ i! % mod, cập nhật bằng cách nhân thêm i
# Cộng dồn vào tổng, nhớ lấy dư
''',
         solution=r'''
n, mod = map(int, input().split())
gt = 1          # i! % mod
tong = 0
for i in range(1, n + 1):
    gt = gt * i % mod           # i! = (i - 1)! * i
    tong = (tong + gt) % mod
print(tong)
''',
         hints=["Với n = 2, mod = 10: 1! + 2! = 1 + 2 = 3, chia 10 dư 3.",
                "Không tính lại từng giai thừa từ đầu: i! = (i − 1)! × i, nên chỉ cần một biến nhân dồn.",
                "Lấy `% mod` sau mỗi phép nhân và phép cộng; nếu để giai thừa lớn nguyên vẹn thì với n = 10^6 các số có hàng triệu chữ số, chạy rất chậm."],
         explain=r'''
Biến `gt` luôn bằng i! % mod nhờ hệ thức i! = (i − 1)! · i và tính chất lấy dư của phép nhân; tổng cũng lấy dư sau mỗi
lần cộng. Thuật toán chạy O(n), với n = 10^6 vẫn nhanh. Khi mod = 1 kết quả là 0. Python không tràn số nhưng nếu
không lấy dư thì 10^6! có khoảng 5,5 triệu chữ số, mỗi phép nhân rất tốn thời gian; trong C thì sẽ tràn số ngay.
''',
         tests=[dict(stdin="2 10\n", stdout="3\n"),
                dict(stdin="1 1\n", stdout="0\n"),
                dict(stdin="5 1000\n", stdout="153\n"),
                dict(stdin="10 1000000007\n", stdout="4037913\n"),
                dict(stdin="100 7\n", stdout="5\n"),
                dict(stdin="1000000 1000000007\n", stdout="370927276\n")]),

    dict(id="lr-364", num=364, part="VII", topic="cond", level=1, mode="stdin",
         title="Tính tổng (1)",
         statement=r'''
Cho số nguyên dương n. Tính F(n) = −1 + 2 − 3 + 4 − 5 + … + (−1)^n · n.

**Input:** một số nguyên `n` (1 ≤ n ≤ 10^18).

**Output:** giá trị F(n).
''',
         samples=1,
         starter=r'''
# n rất lớn nên không thể cộng từng số
# Ghép từng cặp (-1 + 2), (-3 + 4), ... để tìm công thức theo n chẵn / lẻ
''',
         solution=r'''
n = int(input())
if n % 2 == 0:
    print(n // 2)               # n/2 cặp, mỗi cặp (-(2k-1) + 2k) = 1
else:
    print(-((n + 1) // 2))      # F(n - 1) - n = (n - 1)/2 - n = -(n + 1)/2
''',
         hints=["Với n = 5: −1 + 2 − 3 + 4 − 5 = −3.",
                "n tới 10^18 nên vòng lặp không chạy kịp. Ghép từng cặp: (−1 + 2) + (−3 + 4) + … mỗi cặp bằng 1.",
                "n chẵn: có n/2 cặp nên F(n) = n/2. n lẻ: F(n) = F(n − 1) − n = (n − 1)/2 − n = −(n + 1)/2."],
         explain=r'''
Ghép các số thành cặp liên tiếp, mỗi cặp có tổng 1, nên F(n) = n/2 khi n chẵn; khi n lẻ còn thừa số hạng −n ở cuối,
F(n) = (n − 1)/2 − n = −(n + 1)/2. Viết `-((n + 1) // 2)` có ngoặc rõ ràng; vì n + 1 chẵn nên không có vấn đề làm tròn,
nhưng nên nhớ `//` của Python làm tròn xuống còn phép chia nguyên của C làm tròn về 0, hai cách chỉ khác nhau với số âm
không chia hết. Đáp án lớn nhất 5·10^17 vẫn vừa `long long` của C.
''',
         tests=[dict(stdin="5\n", stdout="-3\n"),
                dict(stdin="1\n", stdout="-1\n"),
                dict(stdin="2\n", stdout="1\n"),
                dict(stdin="4\n", stdout="2\n"),
                dict(stdin="999999999999999999\n", stdout="-500000000000000000\n"),
                dict(stdin="1000000000000000000\n", stdout="500000000000000000\n")]),

    dict(id="lr-365", num=365, part="VII", topic="loop", level=2, mode="stdin",
         title="nCk",
         statement=r'''
Cho n và k. Tính số tổ hợp chập k của n phần tử: C(n, k) = n! / (k! · (n − k)!).

**Input:** một dòng gồm hai số nguyên `n`, `k` (0 ≤ k ≤ n ≤ 100).

**Output:** giá trị C(n, k).
''',
         samples=1,
         starter=r'''
# Đọc n, k; tính C(n, k) bằng cách nhân dần (n - k + i) rồi chia cho i, với i từ 1 đến k
''',
         solution=r'''
n, k = map(int, input().split())
kq = 1
for i in range(1, k + 1):
    kq = kq * (n - k + i) // i      # sau bước i, kq = C(n - k + i, i) nên luôn chia hết
print(kq)
''',
         hints=["Với n = 4, k = 3: C(4, 3) = 4 (chọn 3 trong 4 phần tử, tương đương bỏ đi 1 phần tử).",
                "C(n, k) = (n − k + 1)(n − k + 2)…n / (1 · 2 · … · k). Có thể nhân dần từng thừa số ở tử rồi chia cho thừa số ở mẫu.",
                "Làm theo thứ tự: nhân trước, chia sau `kq = kq * (n - k + i) // i`. Sau mỗi bước kq chính là C(n − k + i, i) nên phép chia luôn chia hết; nếu chia trước rồi mới nhân thì sẽ sai."],
         explain=r'''
Sau bước thứ i, `kq` bằng C(n − k + i, i), một số nguyên, nên phép `//` không làm mất gì; đến bước k ta có C(n, k).
C(n, 0) = C(n, n) = 1 và C(0, 0) = 1 đều đúng vì vòng lặp không chạy hoặc cho ra 1. Với n = 100 kết quả có thể tới cỡ 10^29,
vượt `long long` của C nhưng Python tính chính xác. Cách khác: dùng tam giác Pascal C(n, k) = C(n − 1, k − 1) + C(n − 1, k),
hoặc hàm có sẵn `math.comb(n, k)`. Tính thẳng bằng giai thừa cũng được ở Python, nhưng trong C sẽ tràn số rất sớm.
''',
         tests=[dict(stdin="4 3\n", stdout="4\n"),
                dict(stdin="5 0\n", stdout="1\n"),
                dict(stdin="0 0\n", stdout="1\n"),
                dict(stdin="10 5\n", stdout="252\n"),
                dict(stdin="100 1\n", stdout="100\n"),
                dict(stdin="60 30\n", stdout="118264581564861424\n"),
                dict(stdin="100 50\n", stdout="100891344545564193334812497256\n")]),

    dict(id="lr-366", num=366, part="VII", topic="loop", level=1, mode="stdin",
         title="Tính tổng (2)",
         statement=r'''
Cho số nguyên dương n. Tính f(n) = 1·2 + 2·3 + 3·4 + … + (n − 1)·n. Khi n = 1 tổng không có số hạng nào và bằng 0.

**Input:** một số nguyên `n` (1 ≤ n ≤ 10^6).

**Output:** giá trị f(n).
''',
         samples=1,
         starter=r'''
# Đọc n; cộng dồn i * (i + 1) với i chạy từ 1 đến n - 1
''',
         solution=r'''
n = int(input())
tong = 0
for i in range(1, n):
    tong += i * (i + 1)
print(tong)
''',
         hints=["Với n = 3: 1·2 + 2·3 = 2 + 6 = 8.",
                "Số hạng thứ i là i·(i + 1), với i chạy từ 1 đến n − 1. Dùng `range(1, n)` (không gồm n).",
                "Không cần vòng lặp cũng được: f(n) = (n − 1)·n·(n + 1) / 3."],
         explain=r'''
Vòng lặp cộng đúng n − 1 số hạng i·(i + 1); khi n = 1 vòng lặp không chạy nên kết quả là 0. Lỗi hay gặp là chạy tới
`range(1, n + 1)`, cộng thừa số hạng n·(n + 1). Công thức đóng f(n) = (n − 1)n(n + 1)/3 suy ra từ Σi² + Σi và cho kết quả
tức thì. Với n = 10^6 đáp án khoảng 3,3·10^17, Python không tràn số; trong C cần `long long`.
''',
         tests=[dict(stdin="3\n", stdout="8\n"),
                dict(stdin="1\n", stdout="0\n"),
                dict(stdin="2\n", stdout="2\n"),
                dict(stdin="4\n", stdout="20\n"),
                dict(stdin="100\n", stdout="333300\n"),
                dict(stdin="1000000\n", stdout="333333333333000000\n")]),

    dict(id="lr-367", num=367, part="VII", topic="while", level=2, mode="stdin",
         title="Đếm ước",
         statement=r'''
Cho số nguyên dương n. Đếm số ước nguyên dương của n.

**Input:** một số nguyên `n` (1 ≤ n ≤ 10^12).

**Output:** số ước nguyên dương của n.
''',
         samples=1,
         starter=r'''
# Đọc n; chỉ duyệt i từ 1 khi i * i <= n
# Mỗi ước i tìm được đi kèm ước n // i (cẩn thận khi hai ước trùng nhau)
''',
         solution=r'''
n = int(input())
dem = 0
i = 1
while i * i <= n:
    if n % i == 0:
        if i * i == n:
            dem += 1        # i và n // i trùng nhau
        else:
            dem += 2        # cặp ước i và n // i
    i += 1
print(dem)
''',
         hints=["Với n = 10: các ước là 1, 2, 5, 10, có 4 ước.",
                "Duyệt i từ 1 đến n mất tới 10^12 bước, quá chậm. Các ước đi theo cặp (i, n / i) và một trong hai số luôn ≤ √n.",
                "Duyệt i trong khi `i * i <= n`; nếu i là ước thì cộng 2 (cho i và n // i), riêng khi i * i == n chỉ cộng 1. Như vậy chỉ cần khoảng 10^6 bước."],
         explain=r'''
Mỗi ước d > √n ghép được với ước n/d < √n, nên chỉ cần duyệt tới √n và đếm theo cặp; trường hợp n là số chính phương
thì ước √n chỉ được đếm một lần (ví dụ 36 có 9 ước). Điều kiện `i * i <= n` dùng số nguyên nên không bị sai số như khi so sánh
với `n ** 0.5`. Với n = 10^12 vòng lặp chạy 10^6 lần, vẫn kịp trong Python. n = 1 có đúng 1 ước.
''',
         tests=[dict(stdin="10\n", stdout="4\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="2\n"),
                dict(stdin="36\n", stdout="9\n"),
                dict(stdin="999983\n", stdout="2\n"),
                dict(stdin="735134400\n", stdout="1344\n"),
                dict(stdin="999966000289\n", stdout="3\n"),
                dict(stdin="1000000000000\n", stdout="169\n")]),

    dict(id="lr-368", num=368, part="VII", topic="while", level=1, mode="stdin",
         title="Số nguyên tố",
         statement=r'''
Cho số nguyên dương n. Kiểm tra n có phải số nguyên tố hay không.

**Input:** một số nguyên `n` (1 ≤ n ≤ 10^12).

**Output:** `1` nếu n là số nguyên tố, ngược lại `0`.
''',
         samples=1,
         starter=r'''
# Đọc n; số nhỏ hơn 2 không phải số nguyên tố
# Thử chia n cho i = 2, 3, ... trong khi i * i <= n
''',
         solution=r'''
n = int(input())
la_nguyen_to = n >= 2
i = 2
while i * i <= n:
    if n % i == 0:
        la_nguyen_to = False
        break
    i += 1
print(1 if la_nguyen_to else 0)
''',
         hints=["17 chỉ chia hết cho 1 và 17 nên là số nguyên tố, in 1.",
                "n là số nguyên tố khi n ≥ 2 và không chia hết cho số nào từ 2 đến √n (nếu n = a·b với a ≤ b thì a ≤ √n).",
                "Duyệt i từ 2 trong khi `i * i <= n`, gặp ước thì dừng ngay. Nhớ xử lý riêng n = 1 (không phải số nguyên tố)."],
         explain=r'''
Nếu n là hợp số thì n có một ước nằm trong [2, √n], nên chỉ cần thử tới √n: với n ≤ 10^12 là tối đa 10^6 phép chia.
Lỗi hay gặp là coi 1 là số nguyên tố, hoặc duyệt tới n − 1 (quá chậm). Số 999966000289 = 999983² là hợp số dù không có
ước nhỏ, nên điều kiện dừng phải là `i * i <= n` (có dấu bằng), không phải `i * i < n`.
''',
         tests=[dict(stdin="17\n", stdout="1\n"),
                dict(stdin="1\n", stdout="0\n"),
                dict(stdin="2\n", stdout="1\n"),
                dict(stdin="4\n", stdout="0\n"),
                dict(stdin="1000000007\n", stdout="1\n"),
                dict(stdin="999966000289\n", stdout="0\n"),
                dict(stdin="999999999989\n", stdout="1\n")]),
]

PROBLEMS += [
    dict(id="lr-369", num=369, part="VII", topic="while", level=1, mode="stdin",
         title="Ước chung bự nhất",
         statement=r'''
Cho hai số nguyên dương a, b. In ước chung lớn nhất của a và b.

**Input:** một dòng gồm hai số nguyên `a`, `b` (1 ≤ a, b ≤ 10^18).

**Output:** ước chung lớn nhất của a và b.
''',
         samples=1,
         starter=r'''
# Đọc a, b; dùng thuật toán Euclid: thay (a, b) bằng (b, a % b) cho tới khi b = 0
''',
         solution=r'''
a, b = map(int, input().split())
while b != 0:
    a, b = b, a % b     # ƯCLN(a, b) = ƯCLN(b, a % b)
print(a)
''',
         hints=["Với 4 và 6: các ước chung là 1 và 2, lớn nhất là 2.",
                "a, b tới 10^18 nên không thể thử từng số. Thuật toán Euclid: ƯCLN(a, b) = ƯCLN(b, a % b), và ƯCLN(a, 0) = a.",
                "Lặp `a, b = b, a % b` trong khi b khác 0; khi dừng, a chính là đáp án."],
         explain=r'''
Mọi ước chung của a và b cũng là ước của a % b = a − q·b và ngược lại, nên ƯCLN không đổi qua mỗi bước; số b giảm rất nhanh
(sau hai bước ít nhất giảm một nửa), nên chỉ cần khoảng 100 vòng lặp cho số cỡ 10^18. Python có sẵn `math.gcd(a, b)`.
Cách thử chia từ min(a, b) giảm dần chỉ dùng được khi số nhỏ.
''',
         tests=[dict(stdin="4 6\n", stdout="2\n"),
                dict(stdin="7 7\n", stdout="7\n"),
                dict(stdin="17 5\n", stdout="1\n"),
                dict(stdin="12 18\n", stdout="6\n"),
                dict(stdin="1 1000000000000000000\n", stdout="1\n"),
                dict(stdin="1000000000000000000 250000000000000000\n", stdout="250000000000000000\n"),
                dict(stdin="123456789012 987654321098\n", stdout="2\n")]),

    dict(id="lr-370", num=370, part="VII", topic="while", level=1, mode="stdin",
         title="Bội chung bé xíu nhất",
         statement=r'''
Cho hai số nguyên dương a, b. In bội chung nhỏ nhất của a và b.

**Input:** một dòng gồm hai số nguyên `a`, `b` (1 ≤ a, b ≤ 10^9).

**Output:** bội chung nhỏ nhất của a và b.
''',
         samples=1,
         starter=r'''
# Tìm ƯCLN bằng thuật toán Euclid, rồi dùng BCNN = a * b / ƯCLN
''',
         solution=r'''
a, b = map(int, input().split())
x, y = a, b
while y != 0:
    x, y = y, x % y     # x là ƯCLN(a, b) khi vòng lặp dừng
print(a // x * b)
''',
         hints=["Với 4 và 6: các bội chung là 12, 24, …, nhỏ nhất là 12.",
                "Liên hệ quen thuộc: ƯCLN(a, b) × BCNN(a, b) = a × b.",
                "Tính ƯCLN bằng Euclid trên bản sao của a, b (đừng làm hỏng a, b gốc), rồi in `a // g * b`."],
         explain=r'''
Từ ƯCLN(a, b) · BCNN(a, b) = a · b suy ra BCNN = a · b / ƯCLN; chia trước rồi nhân (`a // g * b`) cho kết quả như nhau
vì g chia hết a, và trong C giúp giảm nguy cơ tràn số. Đáp án lớn nhất cỡ 10^18 (ví dụ 10^9 và 10^9 − 1). Lỗi hay gặp là chạy
Euclid trực tiếp trên a, b rồi dùng lại a, b đã bị thay đổi. Có thể dùng `math.gcd` (hoặc `math.lcm` từ Python 3.9).
''',
         tests=[dict(stdin="4 6\n", stdout="12\n"),
                dict(stdin="1 1\n", stdout="1\n"),
                dict(stdin="7 13\n", stdout="91\n"),
                dict(stdin="5 10\n", stdout="10\n"),
                dict(stdin="12 18\n", stdout="36\n"),
                dict(stdin="1000000000 999999999\n", stdout="999999999000000000\n")]),

    dict(id="lr-371", num=371, part="VII", topic="algo", level=3, mode="stdin",
         title="Bội chung bé xíu (khó)",
         statement=r'''
Cho số nguyên dương n. Chọn ba số a, b, c (1 ≤ a, b, c ≤ n, được phép trùng nhau) sao cho bội chung nhỏ nhất
lcm(a, b, c) lớn nhất. In giá trị lớn nhất đó.

**Input:** một số nguyên `n` (1 ≤ n ≤ 10^6).

**Output:** giá trị lớn nhất của lcm(a, b, c).

Ví dụ n = 9: chọn 9, 8, 7 được lcm = 504.
''',
         samples=1,
         starter=r'''
# Thử tay với n nhỏ để tìm quy luật: ba số lớn nhất, đôi một nguyên tố cùng nhau
# Chia trường hợp n lẻ, n chẵn không chia hết cho 3, n chẵn chia hết cho 3 (và n nhỏ)
''',
         solution=r'''
n = int(input())
if n <= 2:
    print(n)                            # n = 1: 1; n = 2: lcm(2, 1, 1) = 2
elif n % 2 == 1:
    print(n * (n - 1) * (n - 2))        # ba số liên tiếp, hai số lẻ: đôi một nguyên tố cùng nhau
elif n % 3 != 0:
    print(n * (n - 1) * (n - 3))        # n chẵn: bỏ n - 2 (cùng chẵn với n), lấy n - 3
else:
    print((n - 1) * (n - 2) * (n - 3))  # n chia hết cho 6: n và n - 3 cùng chia hết cho 3
''',
         hints=["Với n = 9: 9, 8, 7 đôi một nguyên tố cùng nhau nên lcm = 9 × 8 × 7 = 504, và không thể lớn hơn tích ba số lớn nhất.",
                "lcm(a, b, c) ≤ a·b·c, dấu bằng khi ba số đôi một nguyên tố cùng nhau. Vậy hãy tìm ba số lớn nhất có thể mà đôi một nguyên tố cùng nhau.",
                "n lẻ: n, n − 1, n − 2 đôi một nguyên tố cùng nhau. n chẵn: n và n − 2 cùng chẵn nên thử n, n − 1, n − 3; nhưng nếu n chia hết cho 3 thì n và n − 3 lại có ước chung 3, khi đó dùng n − 1, n − 2, n − 3.",
                "Xử lý riêng n = 1 và n = 2. Kiểm chứng quy luật bằng cách duyệt hết mọi bộ ba với n nhỏ."],
         explain=r'''
Hai số liên tiếp luôn nguyên tố cùng nhau, hai số lẻ cách nhau 2 cũng vậy, nên với n lẻ bộ n, n − 1, n − 2 đạt tích lớn nhất có thể.
Với n chẵn, bộ n, n − 1, n − 2 có ước chung 2 giữa n và n − 2; bộ n, n − 1, n − 3 đôi một nguyên tố cùng nhau khi n không chia hết
cho 3, còn nếu 3 | n thì bộ lẻ n − 1, n − 2, n − 3 tốt hơn. Duyệt mọi bộ ba mất O(n³), chỉ dùng để kiểm tra với n nhỏ.
Đáp án lớn nhất cỡ 10^18, trong C phải dùng `long long`. Đề sách không ghi giới hạn của n; ở đây chọn n ≤ 10^6.
''',
         tests=[dict(stdin="9\n", stdout="504\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="2\n"),
                dict(stdin="3\n", stdout="6\n"),
                dict(stdin="4\n", stdout="12\n"),
                dict(stdin="6\n", stdout="60\n"),
                dict(stdin="7\n", stdout="210\n"),
                dict(stdin="12\n", stdout="990\n"),
                dict(stdin="999996\n", stdout="999982000106999790\n"),
                dict(stdin="999999\n", stdout="999994000010999994\n"),
                dict(stdin="1000000\n", stdout="999996000003000000\n")]),

    dict(id="lr-372", num=372, part="VII", topic="cond", level=1, mode="stdin",
         title="EvenOdd",
         statement=r'''
Một bạn viết dãy S gồm các số lẻ từ 1 đến n theo thứ tự tăng dần, sau đó viết tiếp các số chẵn từ 1 đến n theo thứ tự tăng dần.
Ví dụ n = 5 thì S = {1, 3, 5, 2, 4}. Tìm số thứ k của dãy S.

**Input:** một dòng gồm hai số nguyên `n`, `k` (1 ≤ k ≤ n ≤ 10^12).

**Output:** số ở vị trí thứ k của S (đánh số từ 1).
''',
         samples=1,
         starter=r'''
# Đếm số lượng số lẻ từ 1 đến n
# So sánh k với số đó để biết số thứ k là số lẻ hay số chẵn
''',
         solution=r'''
n, k = map(int, input().split())
so_le = (n + 1) // 2            # số lượng số lẻ từ 1 đến n
if k <= so_le:
    print(2 * k - 1)            # số lẻ thứ k
else:
    print(2 * (k - so_le))      # số chẵn thứ (k - so_le)
''',
         hints=["Với n = 5: S = 1, 3, 5, 2, 4 nên số thứ 4 là 2.",
                "n tới 10^12 nên không thể tạo cả dãy. Phần đầu có (n + 1) // 2 số lẻ, phần sau là các số chẵn.",
                "Nếu k nằm trong phần lẻ thì đáp án là số lẻ thứ k, tức 2k − 1; ngược lại là số chẵn thứ (k − số lượng số lẻ), tức 2·(k − số lượng số lẻ)."],
         explain=r'''
Số lẻ thứ i là 2i − 1 và số chẵn thứ i là 2i, nên chỉ cần biết k rơi vào phần nào của dãy; mọi phép tính là số nguyên nên đúng
cả với n = 10^12. Số lượng số lẻ từ 1 đến n là (n + 1) // 2 cho cả n chẵn lẫn n lẻ. Tạo list S thật sẽ tốn quá nhiều bộ nhớ và
thời gian với n lớn. Trong C, n và k phải khai báo `long long`.
''',
         tests=[dict(stdin="5 4\n", stdout="2\n"),
                dict(stdin="1 1\n", stdout="1\n"),
                dict(stdin="10 3\n", stdout="5\n"),
                dict(stdin="10 6\n", stdout="2\n"),
                dict(stdin="7 7\n", stdout="6\n"),
                dict(stdin="1000000000000 500000000000\n", stdout="999999999999\n"),
                dict(stdin="1000000000000 500000000001\n", stdout="2\n"),
                dict(stdin="999999999999 999999999999\n", stdout="999999999998\n")]),

    dict(id="lr-373", num=373, part="VII", topic="expr", level=1, mode="stdin",
         title="Hình tròn #2",
         statement=r'''
Cho hình tròn bán kính r (số nguyên). Tính diện tích hình tròn S = π·r², lấy π = 22/7, rồi in **phần nguyên** của S
(bỏ phần thập phân).

**Input:** một số nguyên `r` (1 ≤ r ≤ 10^6).

**Output:** phần nguyên của diện tích.
''',
         samples=1,
         starter=r'''
# Đọc r; S = 22 * r * r / 7
# In phần nguyên, nên làm bằng phép chia nguyên để tránh sai số số thực
''',
         solution=r'''
r = int(input())
print(22 * r * r // 7)      # nhân trước, chia nguyên sau: chính xác tuyệt đối
''',
         hints=["Với r = 7: S = 22/7 × 49 = 154.",
                "S = 22·r²/7. Phần nguyên của một phân số dương là phép chia nguyên của tử cho mẫu.",
                "Viết `22 * r * r // 7` (nhân hết rồi mới chia). Nếu tính `22 / 7 * r * r` bằng số thực rồi lấy `int(...)` thì có thể bị sai số kiểu 153.99999… → 153."],
         explain=r'''
Vì S = 22r²/7 là phân số dương nên phần nguyên của nó đúng bằng `22 * r * r // 7`, tính hoàn toàn bằng số nguyên.
Cách dùng số thực tiềm ẩn sai số làm tròn: 22/7 không biểu diễn chính xác được trong máy, nên kết quả có thể lệch đi một chút
ngay dưới một số nguyên. Đề sách không nói rõ định dạng output; ví dụ in 154 (số nguyên), giống phép chia nguyên của C
`22 * r * r / 7`, nên ở đây quy ước in phần nguyên. Với r = 10^6 tử số 2,2·10^13 vượt `int` của C, cần `long long`.
''',
         tests=[dict(stdin="7\n", stdout="154\n"),
                dict(stdin="1\n", stdout="3\n"),
                dict(stdin="2\n", stdout="12\n"),
                dict(stdin="10\n", stdout="314\n"),
                dict(stdin="14\n", stdout="616\n"),
                dict(stdin="999999\n", stdout="3142850857146\n"),
                dict(stdin="1000000\n", stdout="3142857142857\n")]),

    dict(id="lr-374", num=374, part="VII", topic="loop", level=2, mode="stdin",
         title="Hình tròn #3",
         statement=r'''
Có n hình tròn đồng tâm O với bán kính nguyên r1 < r2 < … < rn. Hình tròn có bán kính **chẵn** tô màu trắng,
bán kính lẻ tô màu đen. Các hình được tô từ lớn đến nhỏ, hình nhỏ đè lên hình lớn, nên phần vành khăn giữa
r(i−1) và ri (với r0 = 0) mang màu của hình tròn bán kính ri. Tính tổng diện tích phần màu đen (dùng π = `math.pi`).

**Input:** một dòng gồm số `n` rồi n số nguyên r1, r2, …, rn (1 ≤ n < 10, 0 < r1 < r2 < … < rn < 10^6).

**Output:** diện tích phần màu đen, làm tròn 2 chữ số sau dấu thập phân.
''',
         samples=1,
         starter=r'''
# Đọc cả dòng: số đầu là n, các số sau là bán kính
# Duyệt từng hình, nếu bán kính lẻ thì cộng diện tích vành khăn pi*(ri^2 - r(i-1)^2)
''',
         solution=r'''
import math

ds = list(map(int, input().split()))
n = ds[0]
r = ds[1:]
den = 0             # tổng (ri^2 - r(i-1)^2) của các vành màu đen
truoc = 0           # bán kính hình tròn ngay bên trong
for ri in r:
    if ri % 2 == 1:
        den += ri * ri - truoc * truoc
    truoc = ri
print(f"{math.pi * den:.2f}")
''',
         hints=["Ví dụ bán kính 1, 2, 3: hình tròn bán kính 1 màu đen (π), vành từ 1 đến 2 màu trắng, vành từ 2 đến 3 màu đen (π·(9 − 4) = 5π). Tổng 6π ≈ 18.85.",
                "Phần mang màu của hình thứ i là vành khăn giữa r(i−1) và ri, diện tích π·(ri² − r(i−1)²), với r0 = 0.",
                "Duyệt các bán kính theo thứ tự tăng, giữ lại bán kính trước đó; bán kính lẻ thì cộng diện tích vành. Có thể cộng phần ri² − r(i−1)² bằng số nguyên rồi nhân π một lần ở cuối.",
                "Input nằm trên một dòng (n rồi các bán kính), nên đọc cả dòng rồi tách: số đầu là n, phần còn lại là bán kính."],
         explain=r'''
Hình nhỏ đè lên hình lớn nên mặt phẳng được chia thành hình tròn trong cùng và các vành khăn; mỗi vành mang màu của đường tròn
bao ngoài nó, nên diện tích đen là tổng π·(ri² − r(i−1)²) với ri lẻ. Cộng phần bình phương bằng số nguyên rồi mới nhân π giúp
giảm sai số. Đề sách ghi "ri chia hết cho 2 thì màu trắng", tức xét tính chẵn lẻ của bán kính; ví dụ 1 2 3 không phân biệt được
với cách hiểu theo chỉ số i, các ca thử khác thì có (ví dụ bán kính 2, 3). Bán kính đều chẵn thì diện tích đen bằng 0.00.
''',
         tests=[dict(stdin="3 1 2 3\n", stdout="18.85\n"),
                dict(stdin="1 1\n", stdout="3.14\n"),
                dict(stdin="1 2\n", stdout="0.00\n"),
                dict(stdin="2 2 3\n", stdout="15.71\n"),
                dict(stdin="3 1 3 5\n", stdout="78.54\n"),
                dict(stdin="4 2 4 6 8\n", stdout="0.00\n"),
                dict(stdin="9 1 2 3 4 5 6 7 8 999999\n", stdout="3141586370294.53\n")]),

    dict(id="lr-375", num=375, part="VII", topic="expr", level=1, mode="stdin",
         title="Tam giác #3",
         statement=r'''
Cho tam giác ABC vuông tại A với độ dài hai cạnh góc vuông AB, AC là số nguyên. Tính độ dài cạnh huyền BC.
Dữ liệu bảo đảm BC là số nguyên.

**Input:** một dòng gồm hai số nguyên AB, AC (0 < AB, AC < 10^6).

**Output:** độ dài BC (số nguyên).
''',
         samples=1,
         starter=r'''
# Đọc AB, AC; theo định lý Pythagore BC^2 = AB^2 + AC^2
# Lấy căn bậc hai nguyên rồi in
''',
         solution=r'''
import math

ab, ac = map(int, input().split())
print(math.isqrt(ab * ab + ac * ac))    # căn bậc hai nguyên, chính xác với số lớn
''',
         hints=["Với AB = 3, AC = 4: BC² = 9 + 16 = 25 nên BC = 5.",
                "Định lý Pythagore: BC² = AB² + AC², vậy BC = √(AB² + AC²).",
                "Đề bảo đảm BC nguyên, nên in số nguyên: dùng `math.isqrt(...)`. Nếu dùng `math.sqrt` thì được số thực `5.0`, phải đổi sang `int` (cẩn thận sai số)."],
         explain=r'''
Định lý Pythagore cho BC² = AB² + AC². `math.isqrt` tính căn bậc hai nguyên chính xác cho mọi số nguyên, nên không gặp sai số
như `int(math.sqrt(x))` có thể gặp với số rất lớn. Đề sách ghi input là "AB, BC" và giới hạn "AB, BC" nhưng ý là hai cạnh góc
vuông AB, AC; đề không nói định dạng khi BC không nguyên, nên ở đây bảo đảm BC nguyên để đáp án khớp với ví dụ `5`.
''',
         tests=[dict(stdin="3 4\n", stdout="5\n"),
                dict(stdin="4 3\n", stdout="5\n"),
                dict(stdin="5 12\n", stdout="13\n"),
                dict(stdin="20 21\n", stdout="29\n"),
                dict(stdin="8 15\n", stdout="17\n"),
                dict(stdin="749997 999996\n", stdout="1249995\n")]),

    dict(id="lr-376", num=376, part="VII", topic="cond", level=1, mode="stdin",
         title="Tam giác #1",
         statement=r'''
Cho độ dài ba cạnh của tam giác ABC (số nguyên, bảo đảm tạo thành tam giác). Cho biết tam giác nhọn, vuông hay tù.

**Input:** một dòng gồm ba số nguyên AB, BC, CA (0 < AB, BC, CA < 100).

**Output:** `ACUTE` nếu tam giác nhọn, `RIGHT` nếu tam giác vuông, `OBTUSE` nếu tam giác tù.
''',
         samples=1,
         starter=r'''
# Sắp xếp ba cạnh tăng dần x <= y <= z
# So sánh z*z với x*x + y*y
''',
         solution=r'''
x, y, z = sorted(map(int, input().split()))     # z là cạnh dài nhất
if z * z == x * x + y * y:
    print("RIGHT")
elif z * z > x * x + y * y:
    print("OBTUSE")
else:
    print("ACUTE")
''',
         hints=["Với 3 4 5: 5² = 25 = 9 + 16 nên tam giác vuông.",
                "Góc lớn nhất nằm đối diện cạnh dài nhất z. Theo định lý cosin, góc đó vuông khi z² = x² + y², tù khi z² > x² + y², nhọn khi z² < x² + y².",
                "Sắp xếp ba cạnh để biết cạnh dài nhất (các cạnh có thể nhập theo thứ tự bất kỳ), rồi so sánh bằng số nguyên."],
         explain=r'''
Tam giác nhọn khi cả ba góc nhọn, mà chỉ góc lớn nhất (đối diện cạnh dài nhất) mới có thể vuông hoặc tù, nên chỉ cần xét
z² so với x² + y². Phép so sánh số nguyên chính xác, không cần tính góc bằng `math.acos`. Lỗi hay gặp là luôn coi cạnh thứ ba
nhập vào là cạnh huyền mà không sắp xếp (ví dụ 5 3 4).
''',
         tests=[dict(stdin="3 4 5\n", stdout="RIGHT\n"),
                dict(stdin="5 3 4\n", stdout="RIGHT\n"),
                dict(stdin="2 2 2\n", stdout="ACUTE\n"),
                dict(stdin="2 3 4\n", stdout="OBTUSE\n"),
                dict(stdin="5 5 7\n", stdout="ACUTE\n"),
                dict(stdin="8 5 5\n", stdout="OBTUSE\n"),
                dict(stdin="99 99 1\n", stdout="ACUTE\n")]),
]

PROBLEMS += [
    dict(id="lr-377", num=377, part="VII", topic="cond", level=3, mode="stdin",
         title="Tứ giác #1",
         statement=r'''
Cho bốn điểm A, B, C, D có tọa độ nguyên, trong đó không có ba điểm nào thẳng hàng. Nối bốn điểm này theo một thứ tự
thích hợp ta được một tứ giác. Cho biết tứ giác đó lồi hay lõm. Tứ giác là **lõm** khi có một điểm nằm bên trong
tam giác tạo bởi ba điểm còn lại; ngược lại tứ giác là **lồi**.

**Input:** một dòng gồm 8 số nguyên xa ya xb yb xc yc xd yd (−1000 ≤ mỗi số ≤ 1000).

**Output:** `CONVEX` nếu là tứ giác lồi, `CONCAVE` nếu là tứ giác lõm.
''',
         samples=1,
         starter=r'''
# Viết hàm tính hai lần diện tích tam giác từ tọa độ
# Với mỗi điểm, kiểm tra nó có nằm trong tam giác của ba điểm còn lại không
''',
         solution=r'''
def s2(p, q, r):
    # Hai lần diện tích tam giác pqr
    return abs((q[0] - p[0]) * (r[1] - p[1]) - (r[0] - p[0]) * (q[1] - p[1]))


def nam_trong(p, a, b, c):
    # p nằm trong tam giác abc khi ba tam giác con lát kín abc
    return s2(a, b, p) + s2(b, c, p) + s2(c, a, p) == s2(a, b, c)


ds = list(map(int, input().split()))
diem = [(ds[0], ds[1]), (ds[2], ds[3]), (ds[4], ds[5]), (ds[6], ds[7])]
lom = False
for i in range(4):
    con_lai = [diem[j] for j in range(4) if j != i]
    if nam_trong(diem[i], con_lai[0], con_lai[1], con_lai[2]):
        lom = True
print("CONCAVE" if lom else "CONVEX")
''',
         hints=["Ví dụ (0, 0), (1, 0), (0, 1), (1, 1) là bốn đỉnh hình vuông (nối theo thứ tự (0, 0), (1, 0), (1, 1), (0, 1)) nên là tứ giác lồi.",
                "Với bốn điểm không có ba điểm thẳng hàng chỉ có hai khả năng: cả bốn điểm là đỉnh của bao lồi (tứ giác lồi), hoặc một điểm nằm lọt trong tam giác của ba điểm kia (tứ giác lõm).",
                "Lần lượt lấy từng điểm, kiểm tra nó có nằm trong tam giác tạo bởi ba điểm còn lại không, bằng phép so sánh tổng diện tích như bài 352. Dùng hai lần diện tích để mọi phép tính là số nguyên."],
         explain=r'''
Nếu một điểm nằm trong tam giác của ba điểm kia thì mọi cách nối bốn điểm thành tứ giác đều có một góc lớn hơn 180°, tức tứ giác lõm;
nếu không có điểm nào như vậy thì bốn điểm nằm ở vị trí lồi và nối theo thứ tự quanh bao lồi được tứ giác lồi.
Lưu ý ví dụ của sách: nối đúng theo thứ tự A, B, C, D = (0, 0), (1, 0), (0, 1), (1, 1) sẽ được hình "con bướm" tự cắt, vậy mà sách vẫn
in CONVEX; vì thế đề ở đây hiểu là tứ giác tạo bởi bốn điểm, không bắt buộc nối theo thứ tự nhập vào. Kiểm tra bằng tích có hướng
của bốn cạnh liên tiếp cũng là một cách phổ biến khi đã biết thứ tự các đỉnh.
''',
         tests=[dict(stdin="0 0 1 0 0 1 1 1\n", stdout="CONVEX\n"),
                dict(stdin="0 0 4 0 0 4 1 1\n", stdout="CONCAVE\n"),
                dict(stdin="0 0 2 0 2 2 0 2\n", stdout="CONVEX\n"),
                dict(stdin="1 1 0 0 4 0 0 4\n", stdout="CONCAVE\n"),
                dict(stdin="0 0 3 1 1 3 5 5\n", stdout="CONVEX\n"),
                dict(stdin="0 0 10 0 0 10 3 3\n", stdout="CONCAVE\n"),
                dict(stdin="0 0 10 0 0 10 6 6\n", stdout="CONVEX\n"),
                dict(stdin="-1000 -1000 1000 -1000 0 1000 0 0\n", stdout="CONCAVE\n")]),

    dict(id="lr-378", num=378, part="VII", topic="cond", level=2, mode="stdin",
         title="Tam giác #1",
         statement=r'''
Cho một góc α (số nguyên, đơn vị độ). Hỏi có tồn tại đa giác đều nào mà mỗi góc trong của nó bằng đúng α không?

**Input:** một số nguyên `α` (0 < α < 180).

**Output:** `YES` nếu có, `NO` nếu không.
''',
         samples=1,
         starter=r'''
# Góc trong của đa giác đều n cạnh là 180 - 360 / n
# Từ đó suy ra n theo alpha và kiểm tra n có phải số nguyên hợp lệ không
''',
         solution=r'''
alpha = int(input())
ngoai = 180 - alpha             # góc ngoài của đa giác đều
if 360 % ngoai == 0:            # số cạnh n = 360 / ngoai phải là số nguyên
    print("YES")
else:
    print("NO")
''',
         hints=["Với α = 60: tam giác đều có mỗi góc 60° nên in YES.",
                "Đa giác đều n cạnh có tổng các góc ngoài bằng 360°, nên mỗi góc ngoài là 360/n và mỗi góc trong là 180 − 360/n.",
                "Từ α = 180 − 360/n suy ra n = 360 / (180 − α). Cần n là số nguyên, tức `360 % (180 - alpha) == 0`. Điều kiện n ≥ 3 tự thỏa vì α > 0."],
         explain=r'''
Góc ngoài 180 − α của đa giác đều phải bằng 360/n, nên đáp án là YES khi và chỉ khi 180 − α là ước của 360. Khi 0 < α < 180 thì
0 < 180 − α < 180, nên nếu chia hết thì n = 360 / (180 − α) ≥ 3 (với α < 60 không có ước nào của 360 nằm trong khoảng (120, 180),
nên điều kiện tự loại). Dùng phép `%` trên số nguyên tránh được sai số khi tính `360 / (180 - alpha)` bằng số thực.
Tên bài trong sách là "Tam giác #1" dù đề hỏi về đa giác đều.
''',
         tests=[dict(stdin="60\n", stdout="YES\n"),
                dict(stdin="90\n", stdout="YES\n"),
                dict(stdin="108\n", stdout="YES\n"),
                dict(stdin="30\n", stdout="NO\n"),
                dict(stdin="100\n", stdout="NO\n"),
                dict(stdin="61\n", stdout="NO\n"),
                dict(stdin="135\n", stdout="YES\n"),
                dict(stdin="179\n", stdout="YES\n"),
                dict(stdin="1\n", stdout="NO\n")]),

    dict(id="lr-379", num=379, part="VII", topic="cond", level=2, mode="stdin",
         title="Tìm đường",
         statement=r'''
Các phố của thành phố X song song hoặc vuông góc với nhau. Một người vừa đi từ điểm A tới điểm B (lưng quay về phía A,
mặt nhìn theo hướng từ A sang B) và muốn đi tiếp tới điểm C. Hãy chỉ cho người đó phải rẽ phải, rẽ trái hay đi thẳng.
Dữ liệu bảo đảm A, B, C phân biệt và: hoặc B nằm trên đoạn AC, hoặc góc ABC là góc vuông.

**Input:** một dòng gồm 6 số nguyên xa ya xb yb xc yc (−10^9 < mỗi số < 10^9).

**Output:** `RIGHT` nếu phải rẽ phải, `LEFT` nếu phải rẽ trái, `TOWARD` nếu đi thẳng.
''',
         samples=1,
         starter=r'''
# Tính vectơ AB và BC, rồi tích có hướng AB x BC
# Dấu của tích có hướng cho biết rẽ trái, rẽ phải hay đi thẳng
''',
         solution=r'''
xa, ya, xb, yb, xc, yc = map(int, input().split())
ux, uy = xb - xa, yb - ya       # hướng đang đi (A -> B)
vx, vy = xc - xb, yc - yb       # hướng cần đi (B -> C)
tich = ux * vy - uy * vx        # tích có hướng
if tich > 0:
    print("LEFT")               # C nằm bên trái hướng đi
elif tich < 0:
    print("RIGHT")
else:
    print("TOWARD")
''',
         hints=["Ví dụ A(0, 0), B(0, 1), C(1, 1): người đi lên phía bắc, C ở phía đông nên phải rẽ phải.",
                "Đặt u = AB (hướng đang đi) và v = BC (hướng cần đi). Tích có hướng u × v = ux·vy − uy·vx cho biết v quay về phía nào so với u.",
                "u × v > 0: rẽ trái (ngược chiều kim đồng hồ); u × v < 0: rẽ phải; u × v = 0: hai vectơ cùng phương, đi thẳng. Mọi phép tính là số nguyên nên so sánh chính xác."],
         explain=r'''
Dấu của tích có hướng u × v cho biết chiều quay từ u sang v trong hệ trục Đề-các thông thường: dương là quay ngược chiều kim
đồng hồ (rẽ trái), âm là quay cùng chiều kim đồng hồ (rẽ phải), bằng 0 khi cùng phương (theo đề thì khi đó B nằm giữa A và C nên
đi thẳng). Tọa độ tới 10^9 nên tích có thể tới cỡ 4·10^18: Python không tràn số, trong C phải dùng `long long` và vẫn sát giới hạn.
Ví dụ in trong sách ("0 0 0 3 3 0 1 1" → "YES") bị chép nhầm từ bài 352 vì có 8 số và đáp án không phải hướng đi; ở đây thay bằng
ví dụ "0 0 0 1 1 1" → RIGHT.
''',
         tests=[dict(stdin="0 0 0 1 1 1\n", stdout="RIGHT\n"),
                dict(stdin="0 0 0 1 -1 1\n", stdout="LEFT\n"),
                dict(stdin="0 0 0 1 0 5\n", stdout="TOWARD\n"),
                dict(stdin="-1 -1 -3 -3 -4 -4\n", stdout="TOWARD\n"),
                dict(stdin="-4 -6 -3 -7 -2 -6\n", stdout="LEFT\n"),
                dict(stdin="999999999 0 0 0 0 999999999\n", stdout="RIGHT\n"),
                dict(stdin="-999999999 -999999999 999999997 999999997 999999996 999999998\n", stdout="LEFT\n")]),

    dict(id="lr-380", num=380, part="VII", topic="loop", level=2, mode="stdin",
         title="Phương trình",
         statement=r'''
Cho phương trình y = a·x² + b·x + c. Tìm mọi cặp số nguyên (x, y) thỏa phương trình với |x| < n và |y| < n.

**Input:** một dòng gồm 4 số nguyên `a`, `b`, `c`, `n` (0 ≤ a, b, c ≤ 10, 1 ≤ n ≤ 1000).

**Output:** in tất cả các cặp trên **một dòng**, theo thứ tự x tăng dần, mỗi cặp in x rồi y, mọi số cách nhau một dấu cách.
Nếu không có cặp nào thì in một dòng trống.
''',
         samples=1,
         starter=r'''
# Duyệt x từ -(n - 1) đến n - 1, tính y theo phương trình
# Giữ lại các cặp có |y| < n, cuối cùng in tất cả trên một dòng
''',
         solution=r'''
a, b, c, n = map(int, input().split())
kq = []
for x in range(-(n - 1), n):        # |x| < n
    y = a * x * x + b * x + c
    if abs(y) < n:
        kq.append(x)
        kq.append(y)
print(*kq)
''',
         hints=["Với y = x², n = 10: x chạy từ −9 đến 9 nhưng chỉ x từ −3 đến 3 cho y = x² < 10, nên in −3 9 −2 4 −1 1 0 0 1 1 2 4 3 9.",
                "x là số nguyên với |x| < n, tức x chạy từ −(n − 1) đến n − 1; mỗi x cho đúng một y, nên chỉ cần duyệt x.",
                "Duyệt x tăng dần, tính y, nếu |y| < n thì thêm x và y vào một list; cuối cùng `print(*kq)` in tất cả trên một dòng (list rỗng thì in dòng trống)."],
         explain=r'''
Vì y được xác định duy nhất bởi x, nên duyệt mọi x nguyên trong khoảng (−n, n) và lọc theo |y| < n là đủ, chỉ mất O(n) bước;
duyệt x tăng dần nên các cặp tự đúng thứ tự. Lỗi hay gặp: dùng `range(-n, n)` làm lọt x = −n (vi phạm |x| < n), hoặc quên rằng
y có thể âm khi b > 0 và x âm. Bảng ví dụ trong sách bị ngắt dòng vì ô hẹp, nhưng các số liên tiếp nhau trên một dòng; đề sách không
nói trường hợp không có cặp nào, ở đây quy ước in dòng trống.
''',
         tests=[dict(stdin="1 0 0 10\n", stdout="-3 9 -2 4 -1 1 0 0 1 1 2 4 3 9\n"),
                dict(stdin="0 0 10 5\n", stdout="\n"),
                dict(stdin="0 0 0 1\n", stdout="0 0\n"),
                dict(stdin="0 1 0 3\n", stdout="-2 -2 -1 -1 0 0 1 1 2 2\n"),
                dict(stdin="2 3 1 50\n", stdout="-5 36 -4 21 -3 10 -2 3 -1 0 0 1 1 6 2 15 3 28 4 45\n"),
                dict(stdin="10 10 10 1000\n", stdout="-10 910 -9 730 -8 570 -7 430 -6 310 -5 210 -4 130 -3 70 -2 30 -1 10 0 10 1 30 2 70 3 130 4 210 5 310 6 430 7 570 8 730 9 910\n"),
                dict(stdin="0 10 3 100\n", stdout="-10 -97 -9 -87 -8 -77 -7 -67 -6 -57 -5 -47 -4 -37 -3 -27 -2 -17 -1 -7 0 3 1 13 2 23 3 33 4 43 5 53 6 63 7 73 8 83 9 93\n")]),

    dict(id="lr-381", num=381, part="VII", topic="expr", level=1, mode="stdin",
         title="Tam giác #4",
         statement=r'''
Cho tọa độ nguyên của ba điểm A, B, C. Tính diện tích tam giác ABC (ba điểm thẳng hàng thì diện tích bằng 0).

**Input:** một dòng gồm 6 số nguyên xa ya xb yb xc yc (|mỗi số| ≤ 10^6).

**Output:** diện tích tam giác, in đúng 9 chữ số sau dấu thập phân.
''',
         samples=1,
         starter=r'''
# Đọc 6 số; dùng công thức tích có hướng: S = |(xb-xa)*(yc-ya) - (xc-xa)*(yb-ya)| / 2
''',
         solution=r'''
xa, ya, xb, yb, xc, yc = map(int, input().split())
hai_s = abs((xb - xa) * (yc - ya) - (xc - xa) * (yb - ya))    # hai lần diện tích
print(f"{hai_s / 2:.9f}")
''',
         hints=["Ví dụ A(0, 0), B(3, 0), C(0, 4): tam giác vuông có hai cạnh góc vuông 3 và 4, diện tích 6.",
                "Công thức diện tích theo tọa độ: S = |(xb − xa)(yc − ya) − (xc − xa)(yb − ya)| / 2 (nửa giá trị tuyệt đối của tích có hướng AB × AC).",
                "Tính phần trong dấu trị tuyệt đối bằng số nguyên, chỉ chia 2 ở bước cuối, rồi in với `f\"{s:.9f}\"`. Nhớ lấy trị tuyệt đối vì thứ tự đỉnh có thể theo chiều kim đồng hồ."],
         explain=r'''
Tích có hướng AB × AC bằng diện tích hình bình hành dựng trên hai vectơ (có dấu theo chiều đi của các đỉnh), nên diện tích tam giác
là nửa giá trị tuyệt đối của nó. Phần tích có hướng tính bằng số nguyên nên chính xác; kết quả luôn là bội của 0,5 nên in 9 chữ số
thập phân không bị sai số (2·S ≤ 8·10^12, nhỏ hơn nhiều so với giới hạn biểu diễn chính xác của số thực). Công thức Heron cũng đúng
nhưng phải lấy căn, dễ có sai số với tam giác rất dẹt.
''',
         tests=[dict(stdin="0 0 3 0 0 4\n", stdout="6.000000000\n"),
                dict(stdin="0 0 1 0 0 1\n", stdout="0.500000000\n"),
                dict(stdin="1 1 2 2 3 3\n", stdout="0.000000000\n"),
                dict(stdin="0 0 0 4 3 0\n", stdout="6.000000000\n"),
                dict(stdin="2 3 -4 5 7 -1\n", stdout="7.000000000\n"),
                dict(stdin="-1000000 -1000000 1000000 -1000000 0 1000000\n", stdout="2000000000000.000000000\n")]),

    dict(id="lr-382", num=382, part="VII", topic="loop", level=2, mode="stdin",
         title="Đa giác #1",
         statement=r'''
Cho tọa độ nguyên các đỉnh A1, A2, …, An của một đa giác lồi, được liệt kê theo chiều kim đồng hồ. Tính diện tích đa giác.

**Input:** dòng đầu là `n` (3 ≤ n ≤ 1000); n dòng tiếp theo, mỗi dòng gồm hai số nguyên là tọa độ một đỉnh
(|mỗi số| ≤ 10^6).

**Output:** diện tích đa giác, in đúng 9 chữ số sau dấu thập phân.
''',
         samples=1,
         starter=r'''
# Đọc n đỉnh vào list
# Dùng công thức shoelace: cộng x[i]*y[i+1] - x[i+1]*y[i] cho mọi cạnh (đỉnh cuối nối về đỉnh đầu)
''',
         solution=r'''
n = int(input())
x = []
y = []
for _ in range(n):
    a, b = map(int, input().split())
    x.append(a)
    y.append(b)
tong = 0
for i in range(n):
    j = (i + 1) % n                 # đỉnh kế tiếp, đỉnh cuối nối về đỉnh đầu
    tong += x[i] * y[j] - x[j] * y[i]
print(f"{abs(tong) / 2:.9f}")
''',
         hints=["Ví dụ (0, 0), (0, 1), (1, 1), (1, 0) là hình vuông cạnh 1, diện tích 1.",
                "Công thức shoelace (công thức Gauss): S = |Σ (xi·y(i+1) − x(i+1)·yi)| / 2, trong đó đỉnh sau đỉnh cuối là đỉnh đầu.",
                "Dùng chỉ số `(i + 1) % n` để nối đỉnh cuối về đỉnh đầu. Liệt kê theo chiều kim đồng hồ làm tổng bị âm, nên lấy trị tuyệt đối trước khi chia 2."],
         explain=r'''
Công thức shoelace cộng diện tích có dấu của các tam giác O·Ai·A(i+1); phần nằm ngoài đa giác triệt tiêu nhau nên tổng bằng hai lần
diện tích đa giác, mang dấu âm khi đỉnh đi theo chiều kim đồng hồ. Tổng tính bằng số nguyên nên chính xác, kết quả là bội của 0,5.
Lỗi hay gặp là quên cạnh nối An về A1. Ví dụ trong sách liệt kê các điểm (0, 0), (0, 1), (1, 0), (1, 1) không theo chiều kim đồng hồ
(nối theo thứ tự đó là hình tự cắt, shoelace cho 0) trong khi đáp án là 1; ở đây sắp lại thứ tự thành (0, 0), (0, 1), (1, 1), (1, 0)
cho đúng đề. Sách ghi mỗi dòng gồm "tung độ và hoành độ"; diện tích không đổi khi đổi vai trò hai trục.
''',
         tests=[dict(stdin="4\n0 0\n0 1\n1 1\n1 0\n", stdout="1.000000000\n"),
                dict(stdin="3\n0 0\n0 4\n3 0\n", stdout="6.000000000\n"),
                dict(stdin="3\n0 0\n0 1\n1 0\n", stdout="0.500000000\n"),
                dict(stdin="5\n0 0\n0 2\n2 3\n4 2\n4 0\n", stdout="10.000000000\n"),
                dict(stdin="6\n-2 0\n-1 2\n1 2\n2 0\n1 -2\n-1 -2\n", stdout="12.000000000\n"),
                dict(stdin="4\n-1000000 -1000000\n-1000000 1000000\n1000000 1000000\n1000000 -1000000\n", stdout="4000000000000.000000000\n"),
                dict(stdin="1000\n" + "".join("%d %d\n" % (i, i * i) for i in range(999, -1, -1)), stdout="166167000.000000000\n")]),

    dict(id="lr-383", num=383, part="VII", topic="func", level=3, mode="stdin",
         title="Tam giác #5",
         statement=r'''
Cho tọa độ nguyên của ba đỉnh tam giác ABC (bảo đảm ba điểm không thẳng hàng). Tam giác gọi là **"suýt" vuông** nếu nó
chưa vuông nhưng có thể dịch **một** trong ba đỉnh đi đúng 1 đơn vị theo một trong 4 hướng (lên, xuống, trái, phải)
để được một tam giác vuông (không suy biến).

**Input:** một dòng gồm 6 số nguyên xa ya xb yb xc yc (|mỗi số| ≤ 100).

**Output:** `RIGHT` nếu ABC vuông, `ALMOST` nếu ABC "suýt" vuông, `NEITHER` nếu không thuộc hai loại trên.
''',
         samples=1,
         starter=r'''
# Viết hàm vuong(p) kiểm tra ba điểm p[0], p[1], p[2] có tạo tam giác vuông không
# Nếu chưa vuông, thử dịch từng đỉnh theo 4 hướng rồi gọi lại hàm vuong
''',
         solution=r'''
def vuong(p):
    # Ba điểm tạo tam giác vuông (diện tích khác 0 và có một góc vuông)?
    (x1, y1), (x2, y2), (x3, y3) = p
    if (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1) == 0:
        return False                      # thẳng hàng hoặc trùng điểm: không phải tam giác
    a = (x2 - x1) ** 2 + (y2 - y1) ** 2   # bình phương ba cạnh
    b = (x3 - x2) ** 2 + (y3 - y2) ** 2
    c = (x1 - x3) ** 2 + (y1 - y3) ** 2
    return a + b == c or b + c == a or c + a == b


ds = list(map(int, input().split()))
diem = [[ds[0], ds[1]], [ds[2], ds[3]], [ds[4], ds[5]]]
if vuong(diem):
    print("RIGHT")
else:
    suyt = False
    for i in range(3):
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            diem[i][0] += dx
            diem[i][1] += dy
            if vuong(diem):
                suyt = True
            diem[i][0] -= dx              # trả đỉnh về chỗ cũ
            diem[i][1] -= dy
    print("ALMOST" if suyt else "NEITHER")
''',
         hints=["Ví dụ (0, 0), (3, 0), (0, 4): hai cạnh 3 và 4 vuông góc tại gốc tọa độ, cạnh huyền 5, nên in RIGHT.",
                "Viết hàm `vuong(p)`: tính bình phương ba cạnh rồi kiểm tra định lý Pythagore đảo (tổng hai bình phương bằng bình phương còn lại). Mọi phép tính là số nguyên.",
                "Nếu chưa vuông, thử 3 đỉnh × 4 hướng = 12 tam giác mới; chỉ cần một tam giác vuông là ALMOST. Nhớ trả đỉnh về vị trí cũ sau mỗi lần thử.",
                "Bẫy: sau khi dịch, đỉnh có thể trùng đỉnh khác hoặc ba điểm thẳng hàng; khi đó một 'cạnh' dài 0 làm đẳng thức Pythagore đúng sai lệch. Phải loại trường hợp diện tích bằng 0 trước."],
         explain=r'''
Hàm `vuong` dùng định lý Pythagore đảo trên bình phương độ dài (số nguyên) nên không có sai số; điều kiện diện tích khác 0 loại các
"tam giác" suy biến: với (0, 0), (1, 0), (4, 1), dịch B về (0, 0) trùng A thì a = 0 và b = c nên đẳng thức Pythagore vẫn đúng,
nhưng đó không phải tam giác; không có cách dịch hợp lệ nào khác nên đáp án là NEITHER (bỏ kiểm tra diện tích sẽ ra ALMOST sai).
Chỉ có 12 cách dịch nên duyệt hết là đủ. Ví dụ trong sách "0 0 0 3 0 4" là ba điểm thẳng hàng, không thể in RIGHT; có lẽ
sách gõ nhầm thứ tự tọa độ, ở đây dùng "0 0 3 0 0 4". Thay Pythagore bằng tích vô hướng tại mỗi đỉnh bằng 0 cũng được.
''',
         tests=[dict(stdin="0 0 3 0 0 4\n", stdout="RIGHT\n"),
                dict(stdin="0 0 2 0 0 1\n", stdout="RIGHT\n"),
                dict(stdin="2 3 4 5 6 6\n", stdout="NEITHER\n"),
                dict(stdin="-1 0 2 0 0 1\n", stdout="ALMOST\n"),
                dict(stdin="0 0 1 1 2 0\n", stdout="RIGHT\n"),
                dict(stdin="0 0 3 1 0 4\n", stdout="ALMOST\n"),
                dict(stdin="0 0 1 0 4 1\n", stdout="NEITHER\n"),
                dict(stdin="60 4 90 -53 32 -12\n", stdout="ALMOST\n"),
                dict(stdin="-100 -100 100 -100 0 100\n", stdout="NEITHER\n")]),
]
