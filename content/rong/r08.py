# Bí kíp luyện rồng: bài 293–335 (Phần V. Mảng: 293–311; Phần VI. Đệ quy: 312–335).
# Định dạng: content/FORMAT.md, mục "Bí kíp luyện rồng".

PROBLEMS = []

PROBLEMS += [
    dict(id="lr-293", num=293, part="V", topic="list", level=1, mode="stdin",
         title="Tổng dương",
         statement=r'''
Cho một mảng gồm `N` số nguyên. Hãy tính tổng các phần tử **dương** (lớn hơn 0) của mảng.

**Input:** dòng đầu là số nguyên `N` (1 ≤ N ≤ 30000); dòng thứ hai gồm `N` số nguyên `a[i]`
cách nhau bởi dấu cách (|a[i]| ≤ 30000).

**Output:** một số nguyên là tổng các phần tử dương (in `0` nếu mảng không có phần tử dương nào).
''',
         samples=1,
         starter=r'''
# Đọc N và mảng a
# Cộng dồn những phần tử lớn hơn 0 rồi in tổng
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
tong = 0
for x in a:
    if x > 0:          # số 0 không phải số dương
        tong += x
print(tong)
''',
         hints=["Với mảng `1 -8 -1 2 9`, các số dương là 1, 2, 9 nên tổng là 12.",
                "Dùng mẫu tích lũy: `tong = 0` trước vòng lặp, duyệt từng phần tử và chỉ cộng khi phần tử `> 0`.",
                "Dòng thứ hai có nhiều số, phải đọc bằng `list(map(int, input().split()))`. "
                "Nếu mảng không có số dương, `tong` giữ nguyên giá trị khởi tạo 0, đúng yêu cầu."],
         explain=r'''
Mỗi phần tử được xét đúng một lần nên chương trình chạy nhanh với N = 30000. Biến `tong` khởi tạo bằng 0
nên mảng toàn số âm (hoặc toàn số 0) cho kết quả 0. Cách viết gọn hơn: `print(sum(x for x in a if x > 0))`.
Lỗi hay gặp: quên đọc dòng đầu chứa N, hoặc đọc cả dòng mảng bằng `int(input())` nên bị lỗi `ValueError`.
''',
         tests=[dict(stdin="5\n1 -8 -1 2 9\n", stdout="12\n"),
                dict(stdin="3\n-1 -2 -3\n", stdout="0\n"),
                dict(stdin="4\n0 0 0 0\n", stdout="0\n"),
                dict(stdin="1\n30000\n", stdout="30000\n"),
                dict(stdin="6\n30000 -30000 30000 5 0 -7\n", stdout="60005\n")]),

    dict(id="lr-294", num=294, part="V", topic="list", level=1, mode="stdin",
         title="Trung bình cộng",
         statement=r'''
Cho một mảng gồm `N` số nguyên, các vị trí đánh số từ 1. Hãy tính trung bình cộng của các phần tử nằm ở
vị trí **lẻ** (vị trí 1, 3, 5, ...).

**Input:** dòng đầu là số nguyên `N` (1 ≤ N ≤ 30000); dòng thứ hai gồm `N` số nguyên `a[i]`
cách nhau bởi dấu cách (|a[i]| ≤ 30000).

**Output:** giá trị trung bình cộng, làm tròn đến 2 chữ số thập phân.

Ở ví dụ, các vị trí 1, 3, 5 chứa 1, -1, 9 nên trung bình là 9 / 3 = 3.00.
''',
         samples=1,
         starter=r'''
# Đọc N và mảng a
# Cộng các phần tử ở vị trí 1, 3, 5... (chỉ số 0, 2, 4... trong Python), đếm số phần tử
# In tổng / số lượng với 2 chữ số thập phân
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
tong = 0
dem = 0
for i in range(0, n, 2):   # chỉ số 0, 2, 4... ứng với vị trí 1, 3, 5...
    tong += a[i]
    dem += 1
print(f"{tong / dem:.2f}")
''',
         hints=["Mảng `1 -8 -1 2 9`: vị trí 1, 3, 5 chứa 1, -1, 9; trung bình là 9 / 3 = 3, in ra `3.00`.",
                "Vị trí trong đề đếm từ 1, còn chỉ số list Python đếm từ 0: vị trí lẻ 1, 3, 5... ứng với "
                "chỉ số **chẵn** 0, 2, 4...",
                "Duyệt `for i in range(0, n, 2)`, cộng `a[i]` vào tổng và tăng biến đếm; cuối cùng in "
                "`f\"{tong / dem:.2f}\"`. Vì N ≥ 1 nên luôn có ít nhất một phần tử, không lo chia cho 0."],
         explain=r'''
Bẫy chính là lệch chỉ số: lấy `a[1], a[3], ...` là lấy các vị trí **chẵn** theo cách đếm của đề.
Số phần tử ở vị trí lẻ là `(N + 1) // 2`, nên cũng có thể viết gọn `sum(a[::2]) / len(a[::2])`.
Phép `/` của Python luôn cho số thực; trong C phải ép kiểu (`(double)tong / dem`), nếu không sẽ bị chia nguyên.
Định dạng `f"{x:.2f}"` làm tròn giống `printf("%.2f")` của C.
''',
         tests=[dict(stdin="5\n1 -8 -1 2 9\n", stdout="3.00\n"),
                dict(stdin="1\n-7\n", stdout="-7.00\n"),
                dict(stdin="2\n4 100\n", stdout="4.00\n"),
                dict(stdin="3\n1 5 2\n", stdout="1.50\n"),
                dict(stdin="7\n1 0 1 0 1 0 0\n", stdout="0.75\n"),
                dict(stdin="3\n-10 3 -1\n", stdout="-5.50\n"),
                dict(stdin="6\n10 1 10 1 11 1\n", stdout="10.33\n")]),

    dict(id="lr-295", num=295, part="V", topic="list", level=1, mode="stdin",
         title="Tìm max",
         statement=r'''
Tìm phần tử lớn nhất của mảng gồm `N` số nguyên và vị trí của nó (vị trí đánh số từ 1).
Nếu có nhiều phần tử cùng bằng giá trị lớn nhất, lấy vị trí **đầu tiên**.

**Input:** dòng đầu là số nguyên `N` (1 ≤ N ≤ 30000); dòng thứ hai gồm `N` số nguyên `a[i]`
cách nhau bởi dấu cách (|a[i]| ≤ 30000).

**Output:** một dòng gồm giá trị lớn nhất và vị trí của nó, cách nhau bởi dấu cách.
''',
         samples=1,
         starter=r'''
# Đọc N và mảng a
# Giữ chỉ số của phần tử lớn nhất đã gặp, cập nhật khi gặp phần tử lớn hơn
# In giá trị và vị trí (đếm từ 1)
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
vt = 0                     # chỉ số của phần tử lớn nhất đã gặp
for i in range(1, n):
    if a[i] > a[vt]:       # dùng > (không phải >=) để giữ vị trí đầu tiên
        vt = i
print(a[vt], vt + 1)
''',
         hints=["Mảng `1 -8 -1 2 9`: lớn nhất là 9 ở vị trí 5, nên in `9 5`.",
                "Giữ chỉ số `vt` của phần tử lớn nhất đã gặp, ban đầu là phần tử đầu tiên; duyệt các phần tử còn lại, "
                "gặp phần tử lớn hơn thì cập nhật `vt`.",
                "So sánh bằng `>` chứ không phải `>=` để giữ vị trí xuất hiện đầu tiên. Nhớ in `vt + 1` vì vị trí "
                "đếm từ 1. Đừng khởi tạo max bằng 0: mảng có thể toàn số âm."],
         explain=r'''
Khởi tạo bằng phần tử đầu tiên (thay vì 0) giúp lời giải đúng cả khi mọi phần tử đều âm.
Dấu `>` chỉ cập nhật khi gặp giá trị lớn **hơn hẳn**, nên khi có nhiều phần tử bằng max, vị trí đầu tiên được giữ lại.
Cách dùng hàm có sẵn: `m = max(a)` rồi `a.index(m) + 1`, vì `index` trả về vị trí xuất hiện đầu tiên.
''',
         tests=[dict(stdin="5\n1 -8 -1 2 9\n", stdout="9 5\n"),
                dict(stdin="1\n-5\n", stdout="-5 1\n"),
                dict(stdin="4\n-3 -1 -1 -2\n", stdout="-1 2\n"),
                dict(stdin="6\n7 2 7 7 1 0\n", stdout="7 1\n"),
                dict(stdin="5\n-30000 -29999 -30000 -29999 -1\n", stdout="-1 5\n"),
                dict(stdin="3\n0 30000 30000\n", stdout="30000 2\n")]),

    dict(id="lr-296", num=296, part="V", topic="list", level=1, mode="stdin",
         title="Tìm min",
         statement=r'''
Tìm phần tử nhỏ nhất của mảng gồm `N` số nguyên và đếm xem có bao nhiêu phần tử bằng giá trị đó.

**Input:** dòng đầu là số nguyên `N` (1 ≤ N ≤ 30000); dòng thứ hai gồm `N` số nguyên `a[i]`
cách nhau bởi dấu cách (|a[i]| ≤ 30000).

**Output:** một dòng gồm giá trị nhỏ nhất và số phần tử bằng giá trị đó, cách nhau bởi dấu cách.
''',
         samples=1,
         starter=r'''
# Đọc N và mảng a
# Tìm giá trị nhỏ nhất, sau đó đếm số phần tử bằng nó
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
nho_nhat = a[0]
for x in a:
    if x < nho_nhat:
        nho_nhat = x
dem = 0
for x in a:
    if x == nho_nhat:
        dem += 1
print(nho_nhat, dem)
''',
         hints=["Mảng `-1 8 -1 2 9`: nhỏ nhất là -1 và xuất hiện 2 lần, nên in `-1 2`.",
                "Làm hai lượt: lượt 1 tìm giá trị nhỏ nhất, lượt 2 đếm số phần tử bằng giá trị đó.",
                "Có thể gộp vào một lượt: gặp giá trị nhỏ hơn thì cập nhật min và đặt lại `dem = 1`; gặp giá trị "
                "bằng min thì `dem += 1`. Khởi tạo min bằng `a[0]`, không phải 0."],
         explain=r'''
Lượt đầu tìm được giá trị nhỏ nhất, lượt sau đếm chính xác số lần nó xuất hiện; mỗi lượt O(N).
Nếu gộp một lượt thì phải nhớ **đặt lại** bộ đếm về 1 mỗi khi tìm thấy min mới, nếu không sẽ đếm cả những
phần tử bằng min cũ. Với hàm có sẵn: `m = min(a)` rồi `a.count(m)`.
''',
         tests=[dict(stdin="5\n-1 8 -1 2 9\n", stdout="-1 2\n"),
                dict(stdin="1\n0\n", stdout="0 1\n"),
                dict(stdin="4\n3 3 3 3\n", stdout="3 4\n"),
                dict(stdin="6\n5 -2 4 -3 -3 -3\n", stdout="-3 3\n"),
                dict(stdin="5\n30000 -30000 0 -30000 1\n", stdout="-30000 2\n"),
                dict(stdin="5\n2 1 3 1 0\n", stdout="0 1\n")]),

    dict(id="lr-297", num=297, part="V", topic="list", level=2, mode="stdin",
         title="Tìm lớn nhì",
         statement=r'''
Cho mảng gồm `N` số nguyên (vị trí đánh số từ 1). Giá trị **lớn thứ hai** là giá trị lớn nhất trong số các phần tử
nhỏ hơn hẳn giá trị lớn nhất của mảng. Hãy in giá trị lớn thứ hai và vị trí của nó; nếu giá trị đó xuất hiện
nhiều lần, in vị trí **nhỏ nhất**.

**Input:** dòng đầu là số nguyên `N` (2 ≤ N ≤ 30000); dòng thứ hai gồm `N` số nguyên `a[i]`
cách nhau bởi dấu cách (|a[i]| ≤ 30000). Dữ liệu bảo đảm mảng có ít nhất hai giá trị khác nhau.

**Output:** một dòng gồm giá trị lớn thứ hai và vị trí của nó, cách nhau bởi dấu cách.

Ở ví dụ, giá trị lớn nhất là 9 (xuất hiện hai lần), giá trị lớn thứ hai là 1 ở vị trí 1.
''',
         samples=1,
         starter=r'''
# Tìm giá trị lớn nhất của mảng
# Trong các phần tử nhỏ hơn giá trị đó, tìm giá trị lớn nhất và vị trí đầu tiên của nó
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
lon_nhat = max(a)
nhi = None
for x in a:
    # chỉ xét các phần tử nhỏ hơn hẳn giá trị lớn nhất
    if x < lon_nhat and (nhi is None or x > nhi):
        nhi = x
print(nhi, a.index(nhi) + 1)
''',
         hints=["Mảng `1 -8 -1 9 9`: số 9 lớn nhất (dù xuất hiện hai lần); trong các số còn lại (1, -8, -1) lớn nhất là 1, "
                "ở vị trí 1. Vậy đáp án là `1 1`, không phải `9 5`.",
                "Làm hai bước: tìm `lon_nhat = max(a)`; rồi tìm giá trị lớn nhất trong các phần tử `< lon_nhat`.",
                "Khi đã có giá trị lớn nhì, vị trí nhỏ nhất của nó là `a.index(gia_tri) + 1`. Đừng sắp xếp rồi lấy "
                "`a[-2]`: nếu max xuất hiện hai lần, `a[-2]` vẫn là max."],
         explain=r'''
"Lớn thứ hai" ở đây hiểu theo **giá trị khác nhau**: các bản sao của giá trị lớn nhất không được tính.
Vì đề bảo đảm có ít nhất hai giá trị khác nhau nên biến `nhi` chắc chắn được gán. Lỗi hay gặp nhất là sắp xếp mảng
rồi lấy phần tử áp chót, sai khi giá trị lớn nhất bị lặp. Cách khác: `nhi = max(x for x in a if x < lon_nhat)`,
hoặc lấy `sorted(set(a))[-2]`.
''',
         tests=[dict(stdin="5\n1 -8 -1 9 9\n", stdout="1 1\n"),
                dict(stdin="2\n5 3\n", stdout="3 2\n"),
                dict(stdin="2\n-2 -1\n", stdout="-2 1\n"),
                dict(stdin="6\n4 7 4 7 2 4\n", stdout="4 1\n"),
                dict(stdin="5\n-5 -3 -3 -1 -2\n", stdout="-2 5\n"),
                dict(stdin="7\n9 8 9 9 8 1 9\n", stdout="8 2\n")]),

    dict(id="lr-298", num=298, part="V", topic="list", level=1, mode="stdin",
         title="Ngược",
         statement=r'''
In mảng gồm `N` số nguyên theo thứ tự ngược lại (từ phần tử cuối về phần tử đầu).

**Input:** dòng đầu là số nguyên `N` (1 ≤ N ≤ 30000); dòng thứ hai gồm `N` số nguyên `a[i]`
cách nhau bởi dấu cách (|a[i]| ≤ 30000).

**Output:** một dòng gồm các phần tử của mảng theo thứ tự ngược lại, cách nhau bởi dấu cách.
''',
         samples=1,
         starter=r'''
# Đọc N và mảng a
# Duyệt chỉ số từ n - 1 về 0 (hoặc đảo list) rồi in trên một dòng
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
nguoc = []
for i in range(n - 1, -1, -1):   # chỉ số n-1, n-2, ..., 0
    nguoc.append(a[i])
print(*nguoc)
''',
         hints=["Mảng `1 -8 -1 2 9` đọc từ cuối lên là `9 2 -1 -8 1`.",
                "Duyệt chỉ số từ `n - 1` về `0` bằng `range(n - 1, -1, -1)`; chú ý điểm dừng là `-1` để còn lấy chỉ số 0.",
                "In list trên một dòng, cách nhau dấu cách bằng `print(*ds)`. Cách ngắn nhất: `print(*a[::-1])`."],
         explain=r'''
`range(n - 1, -1, -1)` sinh các chỉ số n-1, ..., 0; viết nhầm `range(n - 1, 0, -1)` sẽ bỏ sót phần tử đầu tiên.
Python có sẵn cách đảo: lát cắt `a[::-1]` hoặc `a.reverse()` (đảo tại chỗ). `print(*nguoc)` in các phần tử cách
nhau một dấu cách, không thừa dấu cách cuối dòng.
''',
         tests=[dict(stdin="5\n1 -8 -1 2 9\n", stdout="9 2 -1 -8 1\n"),
                dict(stdin="1\n42\n", stdout="42\n"),
                dict(stdin="2\n-1 1\n", stdout="1 -1\n"),
                dict(stdin="6\n1 2 3 3 2 1\n", stdout="1 2 3 3 2 1\n"),
                dict(stdin="4\n30000 0 -30000 7\n", stdout="7 -30000 0 30000\n")]),

    dict(id="lr-299", num=299, part="V", topic="list", level=2, mode="stdin",
         title="Nguyên tố",
         statement=r'''
Tìm các phần tử là **số nguyên tố** trong mảng gồm `N` số nguyên. Số nguyên tố là số tự nhiên lớn hơn 1
chỉ chia hết cho 1 và chính nó (số âm, 0 và 1 không phải số nguyên tố). Nếu một số nguyên tố xuất hiện nhiều lần
thì đếm và in đủ số lần.

**Input:** dòng đầu là số nguyên `N` (1 ≤ N ≤ 30000); dòng thứ hai gồm `N` số nguyên `a[i]`
cách nhau bởi dấu cách (|a[i]| ≤ 30000).

**Output:** dòng đầu là số lượng phần tử nguyên tố; dòng thứ hai là các phần tử nguyên tố theo thứ tự trong mảng,
cách nhau bởi dấu cách. Nếu không có phần tử nguyên tố nào thì chỉ in dòng đầu (số `0`).
''',
         samples=1,
         starter=r'''
# Viết hàm kiểm tra một số có phải số nguyên tố (thử chia đến căn bậc hai)
# Lọc các phần tử nguyên tố theo thứ tự, in số lượng rồi in danh sách
''',
         solution=r'''
def la_nguyen_to(x):
    if x < 2:                 # số âm, 0, 1 không phải số nguyên tố
        return False
    d = 2
    while d * d <= x:         # chỉ cần thử ước đến căn bậc hai của x
        if x % d == 0:
            return False
        d += 1
    return True


n = int(input())
a = list(map(int, input().split()))
ds = []
for x in a:
    if la_nguyen_to(x):
        ds.append(x)
print(len(ds))
if ds:
    print(*ds)
''',
         hints=["Mảng `1 -8 -1 2 9`: 1 và 9 không nguyên tố, -8 và -1 âm; chỉ có 2 là nguyên tố. In `1` rồi `2`.",
                "Viết hàm `la_nguyen_to(x)`: trả về `False` nếu `x < 2`; thử chia x cho d = 2, 3, ... khi `d * d <= x`, "
                "chia hết thì không nguyên tố.",
                "Duyệt mảng, cho các phần tử nguyên tố vào list `ds`; in `len(ds)`, và chỉ in `print(*ds)` khi list "
                "không rỗng."],
         explain=r'''
Nếu x có ước d với 1 < d < x thì x có một ước không vượt quá √x, nên chỉ cần thử `d * d <= x`; mỗi lần kiểm tra
tốn tối đa khoảng 173 phép chia với |x| ≤ 30000. Điều kiện `x < 2` loại cả số âm: -7 không phải số nguyên tố dù 7 là
số nguyên tố. Lỗi hay gặp là thử chia đến `x` (vẫn đúng nhưng chậm) hoặc quên trường hợp x = 1 và x = 2.
Cách khác nhanh hơn khi N lớn là sàng Eratosthenes đến 30000.
''',
         tests=[dict(stdin="5\n1 -8 -1 2 9\n", stdout="1\n2\n"),
                dict(stdin="4\n0 1 -7 -2\n", stdout="0\n"),
                dict(stdin="6\n2 3 4 5 2 3\n", stdout="5\n2 3 5 2 3\n"),
                dict(stdin="4\n29989 29999 30000 29983\n", stdout="2\n29989 29983\n"),
                dict(stdin="5\n9 15 21 25 49\n", stdout="0\n"),
                dict(stdin="1\n2\n", stdout="1\n2\n")]),
]

PROBLEMS += [
    dict(id="lr-300", num=300, part="V", topic="list", level=1, mode="stdin",
         title="Four",
         statement=r'''
Cho mảng gồm `N` số nguyên. Hãy đếm xem trong mảng có bao nhiêu phần tử **chia hết cho 4**.

**Input:** dòng đầu là số nguyên `N` (1 ≤ N ≤ 30000); dòng thứ hai gồm `N` số nguyên `a[i]`
cách nhau bởi dấu cách (|a[i]| ≤ 30000).

**Output:** một số nguyên là số phần tử chia hết cho 4.
''',
         samples=1,
         starter=r'''
# Đọc N và mảng a
# Đếm các phần tử x có x % 4 == 0
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
dem = 0
for x in a:
    if x % 4 == 0:     # đúng cả với số âm và số 0
        dem += 1
print(dem)
''',
         hints=["Mảng `1 -8 -1 2 9`: chỉ có -8 chia hết cho 4, nên đáp án là 1.",
                "x chia hết cho 4 khi số dư `x % 4` bằng 0. Dùng mẫu đếm: `dem = 0`, gặp phần tử thỏa thì `dem += 1`.",
                "Đừng quên số âm và số 0: -8 và 0 đều chia hết cho 4, và `x % 4 == 0` vẫn đúng với chúng trong Python."],
         explain=r'''
Với số âm, phép `%` của Python cho số dư không âm (`-6 % 4 == 2`), còn C cho số dư cùng dấu với số bị chia
(`-6 % 4 == -2`). Tuy khác nhau, hai ngôn ngữ đều cho dư **bằng 0** đúng khi x chia hết cho 4, nên điều kiện
`x % 4 == 0` dùng được ở cả hai. Số 0 chia hết cho mọi số khác 0 nên cũng được đếm. (Dòng INPUT trong sách ghi
"2 số N" là lỗi in; dòng đầu chỉ có N.)
''',
         tests=[dict(stdin="5\n1 -8 -1 2 9\n", stdout="1\n"),
                dict(stdin="4\n0 4 -4 8\n", stdout="4\n"),
                dict(stdin="3\n1 2 3\n", stdout="0\n"),
                dict(stdin="6\n-6 -12 30000 29998 16 2\n", stdout="3\n"),
                dict(stdin="1\n-30000\n", stdout="1\n")]),

    dict(id="lr-301", num=301, part="V", topic="list", level=1, mode="stdin",
         title="Chia K",
         statement=r'''
Cho mảng gồm `N` số nguyên và số nguyên dương `k`. Hãy in các phần tử **chia hết cho k**, giữ nguyên thứ tự
xuất hiện trong mảng.

**Input:** dòng đầu gồm hai số `N` và `k` (1 ≤ N ≤ 30000, 1 ≤ k ≤ 30000); dòng thứ hai gồm `N` số nguyên `a[i]`
cách nhau bởi dấu cách (|a[i]| ≤ 30000).

**Output:** một dòng gồm các phần tử chia hết cho k, cách nhau bởi dấu cách. Nếu không có phần tử nào thì in
một dòng trống.
''',
         samples=1,
         starter=r'''
# Đọc N, k và mảng a
# Gom các phần tử chia hết cho k (theo thứ tự) rồi in trên một dòng
''',
         solution=r'''
n, k = map(int, input().split())
a = list(map(int, input().split()))
kq = []
for x in a:
    if x % k == 0:
        kq.append(x)
print(*kq)          # list rỗng thì print() in ra một dòng trống
''',
         hints=["Với k = 2 và mảng `1 -8 -1 2 9`: các số chia hết cho 2 là -8 và 2, in `-8 2`.",
                "Duyệt mảng theo thứ tự, phần tử nào có `x % k == 0` thì thêm vào list kết quả.",
                "In list bằng `print(*kq)`: các phần tử cách nhau một dấu cách, và khi list rỗng thì in đúng một dòng trống."],
         explain=r'''
Giữ đúng thứ tự trong mảng vì ta duyệt từ đầu đến cuối và chỉ `append`. `print(*kq)` tự xử lý dấu cách giữa các số
và trường hợp không có phần tử nào. Như bài trước, `x % k == 0` đúng cho cả số âm và số 0 (với k > 0).
Nếu in từng số bằng `print(x, end=" ")` thì nhớ in thêm một lần `print()` ở cuối để xuống dòng.
''',
         tests=[dict(stdin="5 2\n1 -8 -1 2 9\n", stdout="-8 2\n"),
                dict(stdin="4 1\n3 -5 0 7\n", stdout="3 -5 0 7\n"),
                dict(stdin="3 7\n1 2 3\n", stdout=""),
                dict(stdin="6 3\n-9 4 0 6 -3 10\n", stdout="-9 0 6 -3\n"),
                dict(stdin="5 30000\n30000 -30000 15000 0 1\n", stdout="30000 -30000 0\n")]),

    dict(id="lr-302", num=302, part="V", topic="list", level=2, mode="stdin",
         title="Tính tổng",
         statement=r'''
Cho mảng gồm `N` số nguyên (vị trí đánh số từ 1) và `m` truy vấn. Mỗi truy vấn gồm hai số `x y`: hãy tính tổng
các phần tử từ vị trí `x` đến vị trí `y`.

**Input:** dòng đầu gồm `N` và `m` (1 ≤ N, m ≤ 30000); dòng thứ hai gồm `N` số nguyên `a[i]` cách nhau bởi dấu
cách (|a[i]| ≤ 1000); `m` dòng tiếp theo, mỗi dòng gồm hai số `x y` (1 ≤ x ≤ y ≤ N).

**Output:** với mỗi truy vấn, in tổng `a[x] + a[x+1] + ... + a[y]` trên một dòng.
''',
         samples=1,
         starter=r'''
# Tính mảng tổng tiền tố: tien_to[i] = tổng i phần tử đầu
# Mỗi truy vấn x y: in tien_to[y] - tien_to[x - 1]
''',
         solution=r'''
n, m = map(int, input().split())
a = list(map(int, input().split()))
# tien_to[i] = a[1] + ... + a[i] (vị trí đếm từ 1), tien_to[0] = 0
tien_to = [0] * (n + 1)
for i in range(n):
    tien_to[i + 1] = tien_to[i] + a[i]
for _ in range(m):
    x, y = map(int, input().split())
    print(tien_to[y] - tien_to[x - 1])
''',
         hints=["Mảng `1 -8 -1 2 9`: truy vấn `1 5` là tổng cả mảng = 3; `3 3` chỉ có -1; `2 4` là -8 - 1 + 2 = -7.",
                "Cộng lại từ x đến y cho mỗi truy vấn tốn tới N phép cộng; với 30000 truy vấn là 9·10^8 phép tính, quá chậm. "
                "Hãy tính trước **tổng tiền tố**: `tien_to[i]` là tổng i phần tử đầu tiên.",
                "Khi đó tổng từ x đến y bằng `tien_to[y] - tien_to[x - 1]`. Tạo list dài `n + 1` với `tien_to[0] = 0` "
                "để công thức đúng cả khi x = 1."],
         explain=r'''
Mảng tiền tố được tính một lần trong O(N); sau đó mỗi truy vấn chỉ là một phép trừ, tổng cộng O(N + m).
Phần tử `tien_to[0] = 0` giúp tránh trường hợp đặc biệt x = 1. Lời giải "cộng lại từng đoạn" vẫn cho đúng kết quả
nhưng có thể quá chậm khi N và m đều lớn. Đây là kỹ thuật rất hay dùng cho các bài hỏi tổng đoạn nhiều lần.
''',
         tests=[dict(stdin="5 3\n1 -8 -1 2 9\n1 5\n3 3\n2 4\n", stdout="3\n-1\n-7\n"),
                dict(stdin="1 1\n-1000\n1 1\n", stdout="-1000\n"),
                dict(stdin="6 4\n1 2 3 4 5 6\n1 6\n1 1\n6 6\n2 5\n", stdout="21\n1\n6\n14\n"),
                dict(stdin="4 3\n1000 -1000 1000 -1000\n1 4\n2 3\n1 3\n", stdout="0\n0\n1000\n"),
                dict(stdin="3 2\n0 0 0\n1 3\n2 2\n", stdout="0\n0\n")]),

    dict(id="lr-303", num=303, part="V", topic="list", level=1, mode="stdin",
         title="Đối xứng",
         statement=r'''
Cho mảng gồm `N` số nguyên. Mảng gọi là **đối xứng** nếu `a[i] = a[N-i+1]` với mọi 1 ≤ i ≤ N (đọc từ trái sang
phải hay từ phải sang trái đều như nhau). Hãy kiểm tra mảng có đối xứng không.

**Input:** dòng đầu là số nguyên `N` (1 ≤ N ≤ 30000); dòng thứ hai gồm `N` số nguyên `a[i]`
cách nhau bởi dấu cách (|a[i]| ≤ 30000).

**Output:** in `YES` nếu mảng đối xứng, ngược lại in `NO`.
''',
         samples=1,
         starter=r'''
# So sánh từng cặp phần tử đối xứng: chỉ số i và n - 1 - i
# Có cặp khác nhau thì in NO, không có thì in YES
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
doi_xung = True
for i in range(n // 2):
    if a[i] != a[n - 1 - i]:    # chỉ số i (từ 0) đối xứng với n - 1 - i
        doi_xung = False
        break
print("YES" if doi_xung else "NO")
''',
         hints=["Mảng `1 2 3 2 1`: cặp (1, 1), (2, 2) bằng nhau, phần tử giữa không cần so, nên in `YES`.",
                "Vị trí i (đếm từ 1) đối xứng với vị trí N - i + 1; đổi sang chỉ số từ 0 thì chỉ số i đối xứng với `n - 1 - i`.",
                "Chỉ cần duyệt nửa đầu `range(n // 2)`; gặp một cặp khác nhau là kết luận `NO` ngay. "
                "Cách ngắn: so sánh `a == a[::-1]`."],
         explain=r'''
Mỗi cặp đối xứng chỉ cần so một lần nên duyệt nửa mảng là đủ; khi N lẻ, phần tử chính giữa luôn đối xứng với chính nó.
Biến cờ `doi_xung` bắt đầu là `True` và chỉ đổi thành `False` khi phát hiện cặp lệch, đây là mẫu "kiểm tra mọi phần tử".
Lỗi hay gặp là dùng `a[n - i]` với i đếm từ 0, khiến chỉ số vượt ra ngoài mảng. Cách gọn trong Python: `a == a[::-1]`.
''',
         tests=[dict(stdin="5\n1 2 3 2 1\n", stdout="YES\n"),
                dict(stdin="1\n-5\n", stdout="YES\n"),
                dict(stdin="4\n1 2 2 1\n", stdout="YES\n"),
                dict(stdin="4\n1 2 3 1\n", stdout="NO\n"),
                dict(stdin="2\n7 -7\n", stdout="NO\n"),
                dict(stdin="6\n-1 0 5 5 0 -1\n", stdout="YES\n"),
                dict(stdin="3\n1 2 2\n", stdout="NO\n")]),

    dict(id="lr-304", num=304, part="V", topic="list", level=2, mode="stdin",
         title="Xem xong xóa",
         statement=r'''
Cho mảng gồm `N` số nguyên và `m` truy vấn. Mỗi truy vấn là một số `x`: xóa phần tử ở vị trí `x` **của mảng ban đầu**
(vị trí đánh số từ 1, không thay đổi sau các lần xóa), rồi in mảng hiện tại.

**Input:** dòng đầu gồm `N` và `m` (1 ≤ N, m ≤ 1000); dòng thứ hai gồm `N` số nguyên `a[i]` cách nhau bởi dấu cách
(|a[i]| ≤ 30000); `m` dòng tiếp theo, mỗi dòng một số `x` (1 ≤ x ≤ N). Các giá trị x đôi một khác nhau.

**Output:** sau mỗi truy vấn, in các phần tử còn lại theo thứ tự ban đầu trên một dòng, cách nhau bởi dấu cách
(mảng rỗng thì in một dòng trống).

Ở ví dụ, lần lượt xóa phần tử thứ 1 (số 1), thứ 5 (số 9) rồi thứ 3 (số -1) của mảng ban đầu.
''',
         samples=1,
         starter=r'''
# Dùng list đánh dấu con[i] = True nếu phần tử thứ i của mảng ban đầu còn trong mảng
# Mỗi truy vấn: đánh dấu đã xóa rồi in các phần tử còn lại
''',
         solution=r'''
n, m = map(int, input().split())
a = list(map(int, input().split()))
con = [True] * n            # con[i]: phần tử ở chỉ số i của mảng ban đầu còn hay đã xóa
for _ in range(m):
    x = int(input())
    con[x - 1] = False      # x là vị trí trong mảng BAN ĐẦU
    ds = []
    for i in range(n):
        if con[i]:
            ds.append(a[i])
    print(*ds)
''',
         hints=["Ví dụ: xóa vị trí 1 còn `-8 -1 2 9`; truy vấn tiếp là 5, tức số 9 (vị trí 5 của mảng **ban đầu**), "
                "dù lúc này mảng chỉ còn 4 phần tử.",
                "Vì vị trí luôn tính theo mảng ban đầu, đừng xóa thật bằng `a.pop(x - 1)` (các phần tử phía sau sẽ dồn lên, "
                "lệch vị trí). Hãy giữ nguyên mảng và dùng một list đánh dấu `con` gồm N giá trị `True`.",
                "Mỗi truy vấn: `con[x - 1] = False`, rồi duyệt i từ 0 đến n - 1, gom các `a[i]` có `con[i]` đúng và "
                "in bằng `print(*ds)`."],
         explain=r'''
Mảng đánh dấu giữ nguyên chỉ số ban đầu nên vị trí x luôn trỏ đúng phần tử cần xóa. Mỗi truy vấn duyệt lại N phần tử
để in, tổng cộng O(N·m) ≤ 10^6 bước, đủ nhanh. Nếu dùng `a.pop(x - 1)`, ngay ví dụ đã sai: sau lần xóa đầu mảng còn
4 phần tử, `pop(4)` báo lỗi `IndexError`. Khi mọi phần tử đã bị xóa, `print(*ds)` với list rỗng in một dòng trống.
''',
         tests=[dict(stdin="5 3\n1 -8 -1 2 9\n1\n5\n3\n", stdout="-8 -1 2 9\n-8 -1 2\n-8 2\n"),
                dict(stdin="1 1\n7\n1\n", stdout=""),
                dict(stdin="4 4\n10 20 30 40\n4\n3\n2\n1\n", stdout="10 20 30\n10 20\n10\n"),
                dict(stdin="6 2\n5 5 5 6 6 6\n4\n1\n", stdout="5 5 5 6 6\n5 5 6 6\n"),
                dict(stdin="3 2\n-1 0 1\n2\n1\n", stdout="-1 1\n1\n")]),

    dict(id="lr-305", num=305, part="V", topic="list", level=2, mode="stdin",
         title="Xóa tiếp",
         statement=r'''
Cho mảng gồm `N` số nguyên. Hãy xóa bớt một số phần tử sao cho các phần tử còn lại **đôi một khác nhau** và số phần
tử còn lại là **nhiều nhất** (tức là mỗi giá trị giữ lại đúng một lần), rồi sắp xếp chúng theo thứ tự **từ lớn đến bé**.

**Input:** dòng đầu là số nguyên `N` (1 ≤ N ≤ 3000); dòng thứ hai gồm `N` số nguyên `a[i]`
cách nhau bởi dấu cách (|a[i]| ≤ 3000).

**Output:** một dòng gồm các phần tử còn lại theo thứ tự giảm dần, cách nhau bởi dấu cách.
''',
         samples=1,
         starter=r'''
# Đánh dấu các giá trị có xuất hiện trong mảng
# In mỗi giá trị đúng một lần, từ lớn đến bé
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
co = [False] * 6001             # co[x + 3000] = True nếu giá trị x có trong mảng
for x in a:
    co[x + 3000] = True
kq = []
for x in range(3000, -3001, -1):    # duyệt các giá trị có thể có, từ lớn đến bé
    if co[x + 3000]:
        kq.append(x)
print(*kq)
''',
         hints=["Mảng `-1 8 -1 2 9` có các giá trị khác nhau là -1, 8, 2, 9; xếp từ lớn đến bé được `9 8 2 -1`.",
                "Giữ lại nhiều phần tử nhất mà không trùng nhau nghĩa là mỗi giá trị giữ đúng một lần. Vì |a[i]| ≤ 3000, "
                "có thể dùng một list đánh dấu 6001 ô: ô `x + 3000` cho biết giá trị x có xuất hiện không.",
                "Sau khi đánh dấu, duyệt x từ 3000 xuống -3000 và in các giá trị được đánh dấu: kết quả tự động "
                "không trùng và đã giảm dần. Nhớ cộng 3000 để chỉ số không âm."],
         explain=r'''
Mảng đánh dấu (còn gọi là mảng đếm) biến giá trị thành chỉ số, nên việc loại trùng và sắp xếp cùng xong trong một lượt
duyệt 6001 giá trị. Cách ngắn trong Python: `print(*sorted(set(a), reverse=True))`. **Lưu ý về đề gốc:** đề sách yêu cầu
sắp xếp từ lớn đến bé nhưng ví dụ lại in `-1 2 8 9` (tăng dần); ở đây làm theo lời đề, nên ví dụ được sửa thành
`9 8 2 -1`.
''',
         tests=[dict(stdin="5\n-1 8 -1 2 9\n", stdout="9 8 2 -1\n"),
                dict(stdin="1\n0\n", stdout="0\n"),
                dict(stdin="6\n3 3 3 3 3 3\n", stdout="3\n"),
                dict(stdin="5\n-3000 3000 0 3000 -3000\n", stdout="3000 0 -3000\n"),
                dict(stdin="7\n5 1 4 2 3 2 5\n", stdout="5 4 3 2 1\n")]),

    dict(id="lr-306", num=306, part="V", topic="list", level=1, mode="stdin",
         title="Tổng chữ nhật",
         statement=r'''
Cho bảng số nguyên `n` dòng, `m` cột (dòng đánh số 1..n từ trên xuống, cột đánh số 1..m từ trái sang) và một hình
chữ nhật có góc trái trên ở ô (x1, y1), góc phải dưới ở ô (x2, y2), trong đó x là số dòng, y là số cột.
Hãy tính tổng các phần tử của bảng nằm trong hình chữ nhật đó (kể cả biên).

**Input:** dòng đầu gồm `n` và `m` (1 ≤ n, m ≤ 1000); `n` dòng tiếp theo, mỗi dòng gồm `m` số nguyên cách nhau bởi
dấu cách (|a[i][j]| ≤ 1000); dòng cuối gồm 4 số `x1 y1 x2 y2` (1 ≤ x1 ≤ x2 ≤ n, 1 ≤ y1 ≤ y2 ≤ m).

**Output:** một số nguyên là tổng cần tìm.
''',
         samples=1,
         starter=r'''
# Đọc bảng n dòng, mỗi dòng m số
# Cộng các ô có dòng từ x1 đến x2 và cột từ y1 đến y2
''',
         solution=r'''
n, m = map(int, input().split())
a = []
for _ in range(n):
    a.append(list(map(int, input().split())))
x1, y1, x2, y2 = map(int, input().split())
tong = 0
for i in range(x1 - 1, x2):         # dòng x1..x2 (chỉ số từ 0)
    for j in range(y1 - 1, y2):     # cột y1..y2
        tong += a[i][j]
print(tong)
''',
         hints=["Bảng `1 1 9 / 8 2 9`, hình chữ nhật từ (1, 1) đến (2, 2) gồm các ô 1, 1, 8, 2; tổng là 12.",
                "Đọc bảng thành list hai chiều: mỗi dòng là `list(map(int, input().split()))`. Dòng cuối chứa 4 tọa độ.",
                "Dùng hai vòng lặp lồng nhau: dòng i chạy `range(x1 - 1, x2)`, cột j chạy `range(y1 - 1, y2)`; "
                "trừ 1 ở đầu vì chỉ số Python đếm từ 0, còn cận cuối của `range` vốn đã không lấy."],
         explain=r'''
Hai vòng lặp duyệt đúng các ô có dòng trong [x1, x2] và cột trong [y1, y2]; ô trên biên cũng được tính.
Bẫy thường gặp: nhầm x là cột, y là dòng, hoặc quên trừ 1 khi chuyển tọa độ (đếm từ 1) sang chỉ số (đếm từ 0).
Khi phải trả lời nhiều hình chữ nhật trên cùng một bảng, có thể dùng tổng tiền tố hai chiều để mỗi câu hỏi chỉ tốn O(1).
(Sách in nhầm dòng cuối là "x1, y1, x2, x2"; đúng là x1, y1, x2, y2.)
''',
         tests=[dict(stdin="2 3\n1 1 9\n8 2 9\n1 1 2 2\n", stdout="12\n"),
                dict(stdin="1 1\n-5\n1 1 1 1\n", stdout="-5\n"),
                dict(stdin="2 3\n1 1 9\n8 2 9\n1 1 2 3\n", stdout="30\n"),
                dict(stdin="3 4\n1 2 3 4\n5 6 7 8\n9 10 11 12\n2 2 3 3\n", stdout="34\n"),
                dict(stdin="3 3\n-1 -2 -3\n4 5 6\n7 8 -9\n1 3 3 3\n", stdout="-6\n"),
                dict(stdin="3 4\n1 2 3 4\n5 6 7 8\n9 10 11 12\n3 1 3 4\n", stdout="42\n")]),
]

PROBLEMS += [
    dict(id="lr-307", num=307, part="V", topic="list", level=1, mode="stdin",
         title="Tổng chẵn",
         statement=r'''
Cho bảng số nguyên `n` dòng, `m` cột (dòng và cột đánh số từ 1). Hãy tính tổng các phần tử `a[i][j]` có `i + j`
là số **chẵn**.

**Input:** dòng đầu gồm `n` và `m` (1 ≤ n, m ≤ 1000); `n` dòng tiếp theo, mỗi dòng gồm `m` số nguyên cách nhau bởi
dấu cách (|a[i][j]| ≤ 1000).

**Output:** một số nguyên là tổng cần tìm.
''',
         samples=1,
         starter=r'''
# Đọc từng dòng của bảng
# Cộng các phần tử ở dòng i, cột j (đếm từ 1) có (i + j) chẵn
''',
         solution=r'''
n, m = map(int, input().split())
tong = 0
for i in range(1, n + 1):
    hang = list(map(int, input().split()))
    for j in range(1, m + 1):
        if (i + j) % 2 == 0:
            tong += hang[j - 1]     # cột j ứng với chỉ số j - 1
print(tong)
''',
         hints=["Bảng `1 1 9 / 8 2 9`: các ô có i + j chẵn là (1, 1) = 1, (1, 3) = 9, (2, 2) = 2; tổng là 12.",
                "Các ô có i + j chẵn xếp xen kẽ như ô cùng màu trên bàn cờ, trong đó có ô góc trên trái (1, 1).",
                "Duyệt dòng i và cột j, kiểm tra `(i + j) % 2 == 0`. Nếu dùng chỉ số từ 0 thì cả i và j cùng giảm 1, "
                "tổng giảm 2, tính chẵn lẻ không đổi, nên điều kiện vẫn như cũ."],
         explain=r'''
Có thể đọc và cộng ngay trên từng dòng, không cần lưu cả bảng. Vì (i - 1) + (j - 1) = i + j - 2 cùng tính chẵn lẻ
với i + j, nên đếm từ 0 hay từ 1 đều cho cùng kết quả; đây là điểm nhiều bạn lo lắng không cần thiết.
Lỗi hay gặp là nhầm thành "i chẵn và j chẵn" (chỉ lấy một phần tư số ô).
''',
         tests=[dict(stdin="2 3\n1 1 9\n8 2 9\n", stdout="12\n"),
                dict(stdin="1 1\n-7\n", stdout="-7\n"),
                dict(stdin="1 4\n1 2 3 4\n", stdout="4\n"),
                dict(stdin="3 3\n1 2 3\n4 5 6\n7 8 9\n", stdout="25\n"),
                dict(stdin="4 1\n5\n-6\n7\n-8\n", stdout="12\n"),
                dict(stdin="2 2\n-1000 1000\n1000 -1000\n", stdout="-2000\n")]),

    dict(id="lr-308", num=308, part="V", topic="list", level=2, mode="stdin",
         title="Tích chéo",
         statement=r'''
Cho bảng vuông `n` dòng, `n` cột. Hãy tính tích các phần tử nằm trên **hai đường chéo** của bảng (đường chéo chính
từ góc trên trái xuống góc dưới phải, đường chéo phụ từ góc trên phải xuống góc dưới trái). Khi n lẻ, ô chính giữa
thuộc cả hai đường chéo nhưng chỉ được nhân **một lần**.

**Input:** dòng đầu là số nguyên `n` (1 ≤ n ≤ 25); `n` dòng tiếp theo, mỗi dòng gồm `n` số nguyên cách nhau bởi
dấu cách (|a[i][j]| ≤ 5).

**Output:** một số nguyên là tích cần tìm.
''',
         samples=1,
         starter=r'''
# Đọc bảng n x n
# Nhân các ô a[i][i] và a[i][n - 1 - i], ô chính giữa (khi n lẻ) chỉ nhân một lần
''',
         solution=r'''
n = int(input())
a = []
for _ in range(n):
    a.append(list(map(int, input().split())))
tich = 1
for i in range(n):
    tich *= a[i][i]                 # đường chéo chính
    if n - 1 - i != i:              # đường chéo phụ, bỏ ô chính giữa vì đã nhân ở trên
        tich *= a[i][n - 1 - i]
print(tich)
''',
         hints=["Bảng 3×3 ở ví dụ: đường chéo chính là 1, 0, -3; đường chéo phụ là 3, 0, 1. Ô giữa bằng 0 nên tích bằng 0.",
                "Với chỉ số từ 0, dòng i có ô `a[i][i]` trên đường chéo chính và ô `a[i][n - 1 - i]` trên đường chéo phụ.",
                "Khởi tạo `tich = 1` (không phải 0). Khi `i == n - 1 - i` (ô chính giữa, chỉ có khi n lẻ) thì hai ô trùng nhau, "
                "chỉ nhân một lần."],
         explain=r'''
Mỗi dòng góp đúng hai ô (một ô với dòng giữa khi n lẻ), nên vòng lặp một lớp là đủ, không cần duyệt cả bảng.
Kiểm tra `n - 1 - i != i` để không nhân ô giữa hai lần; với bảng `2 1 2 / 1 2 1 / 2 1 2` đáp án là 32, nếu nhân trùng
sẽ ra 64. Tích có tới 49 thừa số nên có thể rất lớn (5^49); số nguyên Python không giới hạn độ lớn nên không bị tràn số,
còn trong C phải cẩn thận vì `long long` cũng không chứa nổi.
''',
         tests=[dict(stdin="3\n1 -2 3\n-1 0 5\n1 4 -3\n", stdout="0\n"),
                dict(stdin="1\n-5\n", stdout="-5\n"),
                dict(stdin="2\n1 2\n3 4\n", stdout="24\n"),
                dict(stdin="3\n2 1 2\n1 2 1\n2 1 2\n", stdout="32\n"),
                dict(stdin="4\n1 0 0 -1\n0 2 3 0\n0 -4 5 0\n2 0 0 3\n", stdout="720\n"),
                dict(stdin="7\n5 5 5 5 5 5 5\n5 5 5 5 5 5 5\n5 5 5 5 5 5 5\n5 5 5 5 5 5 5\n5 5 5 5 5 5 5\n5 5 5 5 5 5 5\n5 5 5 5 5 5 5\n", stdout="1220703125\n"),
                dict(stdin="6\n-5 1 1 1 1 -5\n1 -5 1 1 -5 1\n1 1 -5 -5 1 1\n1 1 -5 -5 1 1\n1 -5 1 1 -5 1\n-5 1 1 1 1 -5\n", stdout="244140625\n")]),

    dict(id="lr-309", num=309, part="V", topic="list", level=1, mode="stdin",
         title="Tần suất",
         statement=r'''
Cho mảng hai chiều gồm `n` dòng, `m` cột. Hãy đếm số lần xuất hiện của **giá trị lớn nhất** trong mảng.

**Input:** dòng đầu gồm `n` và `m` (1 ≤ n, m ≤ 1000); `n` dòng tiếp theo, mỗi dòng gồm `m` số nguyên cách nhau bởi
dấu cách (|a[i][j]| ≤ 1000).

**Output:** một số nguyên là số lần xuất hiện của phần tử lớn nhất.
''',
         samples=1,
         starter=r'''
# Đọc bảng, tìm giá trị lớn nhất
# Đếm số ô bằng giá trị đó
''',
         solution=r'''
n, m = map(int, input().split())
a = []
for _ in range(n):
    a.append(list(map(int, input().split())))
lon_nhat = a[0][0]
for hang in a:
    for x in hang:
        if x > lon_nhat:
            lon_nhat = x
dem = 0
for hang in a:
    for x in hang:
        if x == lon_nhat:
            dem += 1
print(dem)
''',
         hints=["Bảng `1 1 9 / 8 2 9`: lớn nhất là 9, xuất hiện 2 lần.",
                "Giống bài tìm min trên mảng một chiều, chỉ khác là phải duyệt hai vòng lặp lồng nhau (từng dòng, từng phần tử).",
                "Khởi tạo max bằng `a[0][0]` chứ không phải 0, vì bảng có thể toàn số âm. Lượt sau đếm các ô bằng max."],
         explain=r'''
Hai lượt duyệt, mỗi lượt đi qua n·m ô: lượt đầu tìm giá trị lớn nhất, lượt sau đếm. Có thể gộp một lượt: gặp giá trị lớn
hơn thì cập nhật max và đặt lại `dem = 1`, gặp giá trị bằng max thì tăng `dem`. Với hàm có sẵn:
`lon_nhat = max(max(hang) for hang in a)` rồi `sum(hang.count(lon_nhat) for hang in a)`.
''',
         tests=[dict(stdin="2 3\n1 1 9\n8 2 9\n", stdout="2\n"),
                dict(stdin="1 1\n-1000\n", stdout="1\n"),
                dict(stdin="2 2\n-3 -3\n-3 -3\n", stdout="4\n"),
                dict(stdin="3 2\n1 2\n3 4\n4 0\n", stdout="2\n"),
                dict(stdin="2 4\n-5 -1 -7 -1\n-2 -1 -9 -8\n", stdout="3\n")]),

    dict(id="lr-310", num=310, part="V", topic="list", level=2, mode="stdin",
         title="Cột max",
         statement=r'''
Cho mảng hai chiều gồm `n` dòng, `m` cột (cột đánh số từ 1). Hãy tìm cột có **tổng các phần tử lớn nhất**.
Nếu có nhiều cột cùng có tổng lớn nhất, chọn cột có số thứ tự **nhỏ nhất**.

**Input:** dòng đầu gồm `n` và `m` (1 ≤ n, m ≤ 1000); `n` dòng tiếp theo, mỗi dòng gồm `m` số nguyên cách nhau bởi
dấu cách (|a[i][j]| ≤ 1000).

**Output:** một dòng gồm tổng các số trong cột đó và số thứ tự của cột, cách nhau bởi dấu cách.
''',
         samples=1,
         starter=r'''
# Tạo list tong_cot gồm m số 0, đọc từng dòng và cộng mỗi phần tử vào cột của nó
# Tìm cột có tổng lớn nhất (cột đầu tiên nếu bằng nhau)
''',
         solution=r'''
n, m = map(int, input().split())
tong_cot = [0] * m
for _ in range(n):
    hang = list(map(int, input().split()))
    for j in range(m):
        tong_cot[j] += hang[j]
vt = 0
for j in range(1, m):
    if tong_cot[j] > tong_cot[vt]:   # dùng > để giữ cột có số thứ tự nhỏ nhất
        vt = j
print(tong_cot[vt], vt + 1)
''',
         hints=["Bảng `1 1 9 / 8 2 9`: tổng các cột lần lượt là 9, 3, 18; lớn nhất là 18 ở cột 3, in `18 3`.",
                "Dùng list `tong_cot` gồm m số 0. Đọc mỗi dòng, cộng phần tử thứ j vào `tong_cot[j]`.",
                "Sau đó tìm vị trí lớn nhất của `tong_cot` như bài Tìm max: so sánh bằng `>` để giữ cột đầu tiên khi bằng "
                "nhau, và in `vt + 1`."],
         explain=r'''
Tổng mỗi cột được tích lũy dần khi đọc từng dòng, nên không cần lưu cả bảng; tổng chi phí O(n·m).
Bài này ghép hai mẫu quen thuộc: tích lũy vào list và tìm vị trí lớn nhất đầu tiên. Lỗi hay gặp: khởi tạo max bằng 0
(sai khi mọi cột có tổng âm), hoặc dùng `>=` làm chọn nhầm cột cuối cùng khi có nhiều cột bằng nhau.
''',
         tests=[dict(stdin="2 3\n1 1 9\n8 2 9\n", stdout="18 3\n"),
                dict(stdin="1 1\n-5\n", stdout="-5 1\n"),
                dict(stdin="2 3\n1 2 3\n3 2 1\n", stdout="4 1\n"),
                dict(stdin="3 2\n-1 -2\n-3 -1\n-1 -1\n", stdout="-4 2\n"),
                dict(stdin="1 4\n7 9 9 2\n", stdout="9 2\n"),
                dict(stdin="4 1\n1\n2\n3\n4\n", stdout="10 1\n")]),

    dict(id="lr-311", num=311, part="V", topic="list", level=2, mode="stdin",
         title="Số",
         statement=r'''
Cho bảng vuông `n` × `n`. Chia bảng thành các **hình vuông đồng tâm** (các vành): vành ngoài cùng gồm các ô nằm trên
biên của bảng, bỏ vành đó đi thì biên của phần còn lại là vành tiếp theo, và cứ thế. Vành trong cùng là ô chính giữa
(khi n lẻ) hoặc hình vuông 2 × 2 ở giữa (khi n chẵn). Hãy tính tổng các số trên mỗi vành.

**Input:** dòng đầu là số nguyên `n` (1 ≤ n ≤ 300); `n` dòng tiếp theo, mỗi dòng gồm `n` số nguyên cách nhau bởi
dấu cách (|a[i][j]| ≤ 1000).

**Output:** một dòng gồm tổng của từng vành theo thứ tự **từ trong ra ngoài**, cách nhau bởi dấu cách.

Ở ví dụ, vành trong cùng là ô giữa (số 2), vành ngoài gồm 8 ô trên biên có tổng 39.
''',
         samples=1,
         starter=r'''
# Ô (i, j) thuộc vành thứ k tính từ ngoài vào, với k là khoảng cách từ ô đến biên gần nhất
# Cộng mỗi ô vào tổng của vành của nó, rồi in các tổng theo thứ tự từ trong ra ngoài
''',
         solution=r'''
n = int(input())
so_vanh = (n + 1) // 2
tong = [0] * so_vanh          # tong[k]: tổng vành thứ k tính từ ngoài vào (k = 0 là biên bảng)
for i in range(n):
    hang = list(map(int, input().split()))
    for j in range(n):
        k = min(i, j, n - 1 - i, n - 1 - j)    # khoảng cách từ ô đến biên gần nhất
        tong[k] += hang[j]
tong.reverse()                # đổi sang thứ tự từ trong ra ngoài
print(*tong)
''',
         hints=["Bảng 3×3 ở ví dụ: ô giữa là 2; tám ô biên 1, 1, 9, 9, 6, 4, 1, 8 có tổng 39. In `2 39`.",
                "Ô ở dòng i, cột j (chỉ số từ 0) cách biên trên i ô, biên trái j ô, biên dưới n - 1 - i ô, biên phải "
                "n - 1 - j ô. Nó thuộc vành số `k = min(i, j, n - 1 - i, n - 1 - j)` (vành 0 là biên bảng).",
                "Có `(n + 1) // 2` vành. Tạo list tổng, cộng mỗi ô vào `tong[k]`, cuối cùng đảo list (vì đề muốn từ trong ra "
                "ngoài) rồi `print(*tong)`."],
         explain=r'''
Công thức `min(i, j, n - 1 - i, n - 1 - j)` cho biết ô nằm trên vành nào mà không cần duyệt từng cạnh của từng hình
vuông, nên mỗi ô được xét đúng một lần (O(n²)) và không sợ cộng trùng các ô góc. Với n chẵn, vành trong cùng gồm 4 ô
ở giữa; với n = 1 chỉ có một vành là chính ô đó. Cách làm theo từng cạnh (trên, phải, dưới, trái) cũng được nhưng rất dễ
cộng trùng 4 ô góc hoặc sai khi vành chỉ còn 1 ô. (Đề gốc ghi "1 ≤ n, m ≤ 300" nhưng bảng là n × n.)
''',
         tests=[dict(stdin="3\n1 1 9\n8 2 9\n1 4 6\n", stdout="2 39\n"),
                dict(stdin="1\n-7\n", stdout="-7\n"),
                dict(stdin="2\n1 2\n3 4\n", stdout="10\n"),
                dict(stdin="4\n1 1 1 1\n1 2 2 1\n1 2 2 1\n1 1 1 1\n", stdout="8 12\n"),
                dict(stdin="5\n1 1 1 1 1\n1 2 2 2 1\n1 2 3 2 1\n1 2 2 2 1\n1 1 1 1 1\n", stdout="3 16 16\n"),
                dict(stdin="6\n1 2 3 4 5 6\n7 8 9 10 11 12\n13 14 15 16 17 18\n19 20 21 22 23 24\n25 26 27 28 29 30\n31 32 33 34 35 36\n", stdout="74 222 370\n"),
                dict(stdin="3\n-1000 0 1000\n5 -5 5\n1000 0 -1000\n", stdout="-5 10\n")]),

    dict(id="lr-312", num=312, part="VI", topic="rec", level=1, mode="stdin",
         title="Số Fibo",
         statement=r'''
Dãy Fibonacci trong bài này được định nghĩa: `F(0) = F(1) = 1`, `F(n) = F(n-1) + F(n-2)` với n ≥ 2.
Nhập số `n`, in ra `F(n)`.

**Input:** một số nguyên `n` (0 ≤ n ≤ 10).

**Output:** số `F(n)`.
''',
         samples=1,
         starter=r'''
# Viết hàm đệ quy fibo(n): trường hợp cơ sở n <= 1, còn lại gọi fibo(n - 1) và fibo(n - 2)
''',
         solution=r'''
def fibo(n):
    if n <= 1:                  # F(0) = F(1) = 1
        return 1
    return fibo(n - 1) + fibo(n - 2)


n = int(input())
print(fibo(n))
''',
         hints=["Theo định nghĩa: F(0) = 1, F(1) = 1, F(2) = 2, F(3) = 3, F(4) = 5, ... Với n = 1, đáp án là 1.",
                "Hàm đệ quy cần trường hợp cơ sở: khi `n <= 1` trả về 1 ngay, không gọi tiếp.",
                "Trường hợp còn lại trả về `fibo(n - 1) + fibo(n - 2)`. Chú ý định nghĩa của bài có F(0) = 1, khác cách "
                "định nghĩa thường gặp F(0) = 0."],
         explain=r'''
Hàm đệ quy viết đúng như công thức truy hồi; mỗi lần gọi n giảm nên chắc chắn chạm trường hợp cơ sở `n <= 1`.
Với n ≤ 10 số lần gọi rất nhỏ, nhưng cách đệ quy trực tiếp này tính lặp lại cùng một giá trị nhiều lần nên số lần gọi
tăng theo cấp số nhân; với n cỡ 35 trở lên sẽ rất chậm (các bài Phòng 3, Số 0 và 1 phía sau cần lưu kết quả lại).
Bẫy riêng của bài: định nghĩa F(0) = 1, nên F(10) = 89 chứ không phải 55.
''',
         tests=[dict(stdin="1\n", stdout="1\n"),
                dict(stdin="0\n", stdout="1\n"),
                dict(stdin="2\n", stdout="2\n"),
                dict(stdin="5\n", stdout="8\n"),
                dict(stdin="7\n", stdout="21\n"),
                dict(stdin="10\n", stdout="89\n")]),

    dict(id="lr-313", num=313, part="VI", topic="rec", level=2, mode="stdin",
         title="Số 0 và 1",
         statement=r'''
Đếm số dãy độ dài `n` chỉ gồm các chữ số 0 và 1 sao cho **không có hai số 0 nào đứng cạnh nhau**.
Với n = 0 chỉ có một dãy (dãy rỗng).

**Input:** một số nguyên `n` (0 ≤ n ≤ 30).

**Output:** số dãy thỏa mãn.

Ví dụ với n = 1 có 2 dãy: `0` và `1`.
''',
         samples=1,
         starter=r'''
# Gọi dem(n) là số dãy độ dài n thỏa mãn; xét chữ số cuối cùng là 1 hay 0 để viết công thức đệ quy
''',
         solution=r'''
nho = {0: 1, 1: 2}          # kết quả đã tính: dem(0) = 1, dem(1) = 2


def dem(n):
    # số dãy độ dài n gồm 0, 1 không có hai số 0 cạnh nhau
    if n not in nho:
        # cuối là 1: phần trước là dãy độ dài n-1 bất kỳ thỏa mãn
        # cuối là 0: chữ số trước nó phải là 1, phần trước nữa dài n-2
        nho[n] = dem(n - 1) + dem(n - 2)
    return nho[n]


n = int(input())
print(dem(n))
''',
         hints=["Liệt kê tay: n = 1 có `0`, `1` (2 dãy); n = 2 có `01`, `10`, `11` (3 dãy, loại `00`); n = 3 có 5 dãy.",
                "Xét chữ số cuối. Nếu là 1 thì phần đứng trước là một dãy hợp lệ độ dài n - 1. Nếu là 0 thì chữ số ngay trước "
                "phải là 1, phần còn lại là dãy hợp lệ độ dài n - 2. Vậy `dem(n) = dem(n - 1) + dem(n - 2)`.",
                "Trường hợp cơ sở: `dem(0) = 1`, `dem(1) = 2`. Lưu các kết quả đã tính vào một dict để không tính lại nhiều lần; "
                "đệ quy không lưu với n = 30 phải gọi hàm hàng triệu lần."],
         explain=r'''
Mỗi dãy hợp lệ kết thúc bằng 1 hoặc bằng "10", hai nhóm không giao nhau, nên công thức `dem(n) = dem(n-1) + dem(n-2)`
đếm đủ và không trùng; đây chính là dãy Fibonacci dịch đi (1, 2, 3, 5, 8, ...). Dict `nho` lưu kết quả đã tính
(kỹ thuật **ghi nhớ**), nên mỗi giá trị chỉ tính một lần. Không có ghi nhớ, số lần gọi hàm cũng tăng như Fibonacci,
khoảng 2,7 triệu lần với n = 30, chậm thấy rõ. Cách khác: tính dần bằng vòng lặp từ 2 đến n.
''',
         tests=[dict(stdin="1\n", stdout="2\n"),
                dict(stdin="0\n", stdout="1\n"),
                dict(stdin="2\n", stdout="3\n"),
                dict(stdin="3\n", stdout="5\n"),
                dict(stdin="10\n", stdout="144\n"),
                dict(stdin="30\n", stdout="2178309\n")]),
]

PROBLEMS += [
    dict(id="lr-314", num=314, part="VI", topic="rec", level=2, mode="stdin",
         title="Số 1 và 0",
         statement=r'''
Đếm số dãy độ dài `n` chỉ gồm các chữ số 0 và 1 sao cho **không có hai số 1 nào đứng cạnh nhau**.
Với n = 0 chỉ có một dãy (dãy rỗng).

**Input:** một số nguyên `n` (0 ≤ n ≤ 30).

**Output:** số dãy thỏa mãn.
''',
         samples=1,
         starter=r'''
# Gọi dem(n) là số dãy độ dài n thỏa mãn; xét chữ số cuối là 0 hay 1 để viết công thức đệ quy
''',
         solution=r'''
nho = {0: 1, 1: 2}          # dem(0) = 1 (dãy rỗng), dem(1) = 2 ("0" và "1")


def dem(n):
    if n not in nho:
        # cuối là 0: phần trước là dãy hợp lệ độ dài n-1
        # cuối là 1: chữ số trước phải là 0, phần trước nữa dài n-2
        nho[n] = dem(n - 1) + dem(n - 2)
    return nho[n]


n = int(input())
print(dem(n))
''',
         hints=["n = 1 có `0`, `1` (2 dãy); n = 2 có `00`, `01`, `10` (3 dãy, loại `11`).",
                "Xét chữ số cuối: nếu là 0 thì phần trước là dãy hợp lệ độ dài n - 1; nếu là 1 thì chữ số trước phải là 0, "
                "phần còn lại là dãy hợp lệ độ dài n - 2.",
                "Vậy `dem(n) = dem(n - 1) + dem(n - 2)` với `dem(0) = 1`, `dem(1) = 2`. Nhớ lưu kết quả đã tính (dict) "
                "để n = 30 vẫn chạy tức thì."],
         explain=r'''
Bài này cho cùng đáp án với bài "Số 0 và 1": đổi mỗi chữ số 0 thành 1 và ngược lại thì một dãy "không có hai số 0 cạnh
nhau" biến thành một dãy "không có hai số 1 cạnh nhau" và ngược lại, nên hai tập dãy có cùng số phần tử.
Công thức đệ quy giống hệt, chỉ đổi vai trò 0 và 1 khi lập luận. Dict `nho` giúp mỗi `dem(k)` chỉ tính một lần;
thiếu nó, đệ quy với n = 30 phải gọi hàm vài triệu lần.
''',
         tests=[dict(stdin="1\n", stdout="2\n"),
                dict(stdin="0\n", stdout="1\n"),
                dict(stdin="4\n", stdout="8\n"),
                dict(stdin="5\n", stdout="13\n"),
                dict(stdin="20\n", stdout="17711\n"),
                dict(stdin="29\n", stdout="1346269\n")]),

    dict(id="lr-315", num=315, part="VI", topic="expr", level=2, mode="stdin",
         title="Bước đi",
         statement=r'''
Cho bảng `n` × `n` (dòng đánh số 1..n từ trên xuống, cột 1..n từ trái sang). Một người xuất phát ở ô (1, 1) và đi
theo kiểu "rắn bò": phải đi **hết một dòng** rồi mới được xuống dòng tiếp theo, dòng lẻ đi từ trái sang phải, dòng chẵn
đi từ phải sang trái. Ví dụ với n = 3:
(1, 1) → (1, 2) → (1, 3) → (2, 3) → (2, 2) → (2, 1) → (3, 1) → (3, 2) → (3, 3).

Hỏi từ ô (1, 1) cho đến khi **lần đầu đặt chân tới ô (n, n)**, người đó đi qua bao nhiêu ô (tính cả ô đầu và ô cuối)?

**Input:** một số nguyên `n` (1 ≤ n ≤ 10^9).

**Output:** số ô đi qua.
''',
         samples=1,
         starter=r'''
# Xét n lẻ và n chẵn: dòng n được đi theo chiều nào, ô (n, n) là ô đầu hay ô cuối của dòng đó?
''',
         solution=r'''
n = int(input())
if n % 2 == 1:
    # dòng n (lẻ) đi từ trái sang phải: (n, n) là ô cuối cùng, đã đi qua cả bảng
    print(n * n)
else:
    # dòng n (chẵn) đi từ phải sang trái: vừa xuống dòng n là tới ngay (n, n)
    print((n - 1) * n + 1)
''',
         hints=["Với n = 3, ô (3, 3) là ô thứ 9. Thử n = 2: (1, 1) → (1, 2) → (2, 2), mới 3 ô đã tới đích, không phải 4.",
                "Trước khi xuống dòng n, người đó đã đi hết n - 1 dòng đầu, tức `(n - 1) * n` ô. Câu hỏi còn lại: trong dòng n, "
                "ô (n, n) là ô thứ mấy?",
                "Dòng n lẻ được đi từ trái sang phải, (n, n) là ô thứ n của dòng; dòng n chẵn được đi từ phải sang trái, "
                "(n, n) là ô đầu tiên. Với n tới 10^9 phải dùng công thức, không mô phỏng từng ô."],
         explain=r'''
Số ô đi qua bằng `(n - 1) * n` (các dòng trước) cộng vị trí của ô (n, n) trong dòng cuối: n nếu n lẻ, 1 nếu n chẵn.
Vì vậy đáp án là n² khi n lẻ và n² - n + 1 khi n chẵn. Ví dụ của sách chỉ có n = 3 nên dễ đoán nhầm "luôn là n²";
hãy tự vẽ n = 2 và n = 4 để kiểm tra. Với n = 10^9 kết quả cỡ 10^18: Python tính đúng, còn C phải dùng `long long`.
''',
         tests=[dict(stdin="3\n", stdout="9\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="3\n"),
                dict(stdin="4\n", stdout="13\n"),
                dict(stdin="5\n", stdout="25\n"),
                dict(stdin="1000000000\n", stdout="999999999000000001\n"),
                dict(stdin="999999999\n", stdout="999999998000000001\n")]),

    dict(id="lr-316", num=316, part="VI", topic="rec", level=2, mode="stdin",
         title="Lũy thừa",
         statement=r'''
Tính `x` mũ `n` (x^n) bằng hàm đệ quy.

**Input:** một dòng gồm hai số nguyên dương `x` và `n` (0 < x, n ≤ 100000). Dữ liệu bảo đảm x^n ≤ 10^9.

**Output:** giá trị x^n.
''',
         samples=1,
         starter=r'''
# Viết hàm đệ quy luy_thua(x, n); trường hợp cơ sở n == 0
# Gợi ý: x^n = (x^(n//2))^2, nhân thêm x nếu n lẻ
''',
         solution=r'''
def luy_thua(x, n):
    if n == 0:
        return 1
    nua = luy_thua(x, n // 2)       # x^(n // 2), chỉ gọi đệ quy một lần
    if n % 2 == 0:
        return nua * nua
    return nua * nua * x


x, n = map(int, input().split())
print(luy_thua(x, n))
''',
         hints=["2^3 = 2 · 2 · 2 = 8. Chú ý với x = 1, n có thể lên tới 100000.",
                "Cách đệ quy đơn giản `x^n = x · x^(n-1)` cần n tầng gọi hàm; với n = 100000 sẽ vượt giới hạn đệ quy của Python "
                "(khoảng 1000 tầng) và báo `RecursionError`.",
                "Chia đôi số mũ: tính `nua = x^(n // 2)` một lần, rồi trả về `nua * nua` nếu n chẵn, `nua * nua * x` nếu n lẻ. "
                "Mỗi lần gọi n giảm một nửa nên chỉ cần khoảng 17 tầng."],
         explain=r'''
Lời giải dùng **lũy thừa nhanh**: x^n = (x^(n//2))² nếu n chẵn và (x^(n//2))² · x nếu n lẻ; độ sâu đệ quy chỉ khoảng
log₂ n ≈ 17. Cần lưu `nua` vào biến: nếu viết `luy_thua(x, n // 2) * luy_thua(x, n // 2)` thì lại gọi hai lần và mất hết
lợi ích. Đề gốc ghi x là số thực nhưng phần INPUT và ví dụ đều là số nguyên, nên ở đây x, n đều nguyên. Trong thực tế
Python có sẵn `x ** n` hoặc `pow(x, n)`.
''',
         tests=[dict(stdin="2 3\n", stdout="8\n"),
                dict(stdin="1 100000\n", stdout="1\n"),
                dict(stdin="10 9\n", stdout="1000000000\n"),
                dict(stdin="31622 2\n", stdout="999950884\n"),
                dict(stdin="3 18\n", stdout="387420489\n"),
                dict(stdin="7 1\n", stdout="7\n"),
                dict(stdin="2 29\n", stdout="536870912\n"),
                dict(stdin="100000 1\n", stdout="100000\n")]),

    dict(id="lr-317", num=317, part="VI", topic="rec", level=1, mode="stdin",
         title="Ước chung",
         statement=r'''
Tìm ước chung lớn nhất của hai số nguyên dương `a` và `b`.

**Input:** một dòng gồm hai số nguyên `a`, `b` (0 < a, b ≤ 100000).

**Output:** ước chung lớn nhất của a và b.
''',
         samples=1,
         starter=r'''
# Viết hàm đệ quy ucln(a, b) theo thuật toán Euclid: ucln(a, b) = ucln(b, a % b), dừng khi b == 0
''',
         solution=r'''
def ucln(a, b):
    if b == 0:                  # ucln(a, 0) = a
        return a
    return ucln(b, a % b)


a, b = map(int, input().split())
print(ucln(a, b))
''',
         hints=["Ước của 2 là 1, 2; ước của 4 là 1, 2, 4; ước chung lớn nhất là 2.",
                "Thuật toán Euclid: ước chung của a và b cũng là ước chung của b và `a % b`, nên `ucln(a, b) = ucln(b, a % b)`.",
                "Trường hợp cơ sở: khi b = 0 thì đáp án là a. Số dư luôn nhỏ hơn b nên mỗi lần gọi đối số thứ hai giảm, "
                "chắc chắn dừng."],
         explain=r'''
Nếu d chia hết cả a và b thì d chia hết `a % b = a - q·b`, và ngược lại; vì thế cặp (a, b) và (b, a % b) có cùng tập
ước chung. Số dư giảm rất nhanh nên đệ quy chỉ sâu vài chục tầng. Không cần đảm bảo a ≥ b: nếu a < b thì lần gọi đầu
`ucln(b, a % b) = ucln(b, a)` tự đổi chỗ. Cách thử mọi số từ min(a, b) trở xuống cũng đúng nhưng chậm hơn nhiều;
Python còn có sẵn `math.gcd(a, b)`.
''',
         tests=[dict(stdin="2 4\n", stdout="2\n"),
                dict(stdin="7 7\n", stdout="7\n"),
                dict(stdin="1 100000\n", stdout="1\n"),
                dict(stdin="84 36\n", stdout="12\n"),
                dict(stdin="100000 75000\n", stdout="25000\n"),
                dict(stdin="99991 100000\n", stdout="1\n"),
                dict(stdin="17 51\n", stdout="17\n")]),

    dict(id="lr-318", num=318, part="VI", topic="rec", level=1, mode="stdin",
         title="Ước chung 2",
         statement=r'''
Tìm ước chung lớn nhất của một dãy gồm `n` số nguyên dương.

**Input:** số đầu tiên là `n` (1 ≤ n ≤ 1000); tiếp theo là `n` số nguyên dương, mỗi số không quá 10^9. Các số có thể
nằm trên cùng một dòng hoặc trên nhiều dòng (cách nhau bởi dấu cách hoặc xuống dòng).

**Output:** ước chung lớn nhất của cả dãy.
''',
         samples=1,
         starter=r'''
# Đọc toàn bộ dữ liệu bằng sys.stdin.read().split()
# Lấy ucln dần: g = a[0], rồi g = ucln(g, a[i]) với từng số tiếp theo
''',
         solution=r'''
import sys


def ucln(a, b):
    if b == 0:
        return a
    return ucln(b, a % b)


du_lieu = sys.stdin.read().split()      # đọc mọi số, không phụ thuộc cách xuống dòng
n = int(du_lieu[0])
a = list(map(int, du_lieu[1:n + 1]))
g = a[0]
for x in a[1:]:
    g = ucln(g, x)
print(g)
''',
         hints=["Dãy `4 2`: ước chung lớn nhất là 2.",
                "Ước chung lớn nhất của nhiều số tính dần được: ucln(a, b, c) = ucln(ucln(a, b), c). Dùng lại hàm Euclid "
                "đệ quy của bài trước.",
                "Đề sách nói mỗi số một dòng nhưng ví dụ lại để các số trên cùng một dòng; đọc hết dữ liệu bằng "
                "`sys.stdin.read().split()` thì cách nào cũng đúng."],
         explain=r'''
Ước chung của cả dãy phải là ước của g = ucln(a1, ..., ak) và của a(k+1), nên gộp dần từng số cho đúng kết quả.
Khi n = 1, vòng lặp không chạy và đáp án là chính số đó. Đọc bằng `sys.stdin.read().split()` lấy được mọi số bất kể
chúng nằm trên một hay nhiều dòng; đây là cách an toàn khi định dạng đầu vào không chắc chắn (đề gốc mô tả mỗi số một
dòng nhưng ví dụ lại ghi `4 2` trên một dòng). Có thể dừng sớm khi g = 1 vì không thể nhỏ hơn nữa.
''',
         tests=[dict(stdin="2\n4 2\n", stdout="2\n"),
                dict(stdin="1\n17\n", stdout="17\n"),
                dict(stdin="3\n12\n18\n30\n", stdout="6\n"),
                dict(stdin="4\n7 14 21 22\n", stdout="1\n"),
                dict(stdin="5\n1000000000 500000000\n250000000 750000000 125000000\n", stdout="125000000\n"),
                dict(stdin="3\n6 6 6\n", stdout="6\n")]),

    dict(id="lr-319", num=319, part="VI", topic="rec", level=1, mode="stdin",
         title="Giai thừa",
         statement=r'''
Tính `x!` = 1 · 2 · 3 · ... · x bằng hàm đệ quy.

**Input:** một số nguyên `x` (0 < x ≤ 10).

**Output:** giá trị x!.
''',
         samples=1,
         starter=r'''
# Viết hàm đệ quy giai_thua(x): trường hợp cơ sở x == 1, còn lại x * giai_thua(x - 1)
''',
         solution=r'''
def giai_thua(x):
    if x <= 1:                  # 1! = 1 (và 0! = 1)
        return 1
    return x * giai_thua(x - 1)


x = int(input())
print(giai_thua(x))
''',
         hints=["3! = 1 · 2 · 3 = 6.",
                "Nhận xét x! = x · (x - 1)!: muốn tính x! chỉ cần biết (x - 1)!, đó là bài toán nhỏ hơn.",
                "Trường hợp cơ sở `x <= 1` trả về 1; trường hợp còn lại trả về `x * giai_thua(x - 1)`."],
         explain=r'''
Mỗi lần gọi, x giảm 1 nên sau x - 1 lần sẽ tới trường hợp cơ sở; kết quả được nhân dần khi các lời gọi trả về.
Điều kiện `x <= 1` (thay vì `x == 1`) an toàn hơn nếu lỡ gọi với 0. Với x ≤ 10 kết quả lớn nhất là 3628800, còn với x lớn
Python vẫn tính đúng nhờ số nguyên không giới hạn, chỉ bị giới hạn độ sâu đệ quy (khoảng 1000). Cách khác: vòng lặp
nhân dần hoặc `math.factorial(x)`.
''',
         tests=[dict(stdin="3\n", stdout="6\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="2\n"),
                dict(stdin="5\n", stdout="120\n"),
                dict(stdin="7\n", stdout="5040\n"),
                dict(stdin="10\n", stdout="3628800\n")]),

    dict(id="lr-320", num=320, part="VI", topic="rec", level=2, mode="stdin",
         title="Tổ hợp",
         statement=r'''
Tính tổ hợp `C(k, n)`: số cách chọn ra `k` phần tử từ `n` phần tử (không quan tâm thứ tự),
C(k, n) = n! / (k! · (n - k)!).

**Input:** một dòng gồm hai số nguyên `k` và `n` theo thứ tự đó (0 ≤ k ≤ n ≤ 15).

**Output:** giá trị C(k, n).
''',
         samples=1,
         starter=r'''
# Viết hàm đệ quy to_hop(k, n) theo tam giác Pascal: C(k, n) = C(k - 1, n - 1) + C(k, n - 1)
# Trường hợp cơ sở: k == 0 hoặc k == n
''',
         solution=r'''
def to_hop(k, n):
    if k == 0 or k == n:        # chọn 0 phần tử hoặc chọn tất cả: 1 cách
        return 1
    # phần tử cuối được chọn: C(k-1, n-1); không được chọn: C(k, n-1)
    return to_hop(k - 1, n - 1) + to_hop(k, n - 1)


k, n = map(int, input().split())
print(to_hop(k, n))
''',
         hints=["Input `3 6` nghĩa là chọn 3 phần tử từ 6 phần tử: C = 6! / (3! · 3!) = 720 / 36 = 20.",
                "Xét phần tử cuối cùng: hoặc nó được chọn (còn phải chọn k - 1 phần tử trong n - 1 phần tử còn lại), "
                "hoặc không được chọn (chọn đủ k phần tử trong n - 1 phần tử). Vậy C(k, n) = C(k-1, n-1) + C(k, n-1).",
                "Trường hợp cơ sở: k = 0 hoặc k = n thì chỉ có 1 cách. Chú ý thứ tự đọc: số đầu là k, số sau là n."],
         explain=r'''
Công thức Pascal chia mọi cách chọn thành hai nhóm không giao nhau (có hoặc không có phần tử cuối), nên cộng hai nhóm cho
đúng tổng số cách. Mỗi lời gọi giảm n đi 1 và luôn giữ 0 ≤ k ≤ n, nên chắc chắn chạm trường hợp cơ sở. Với n ≤ 15 số lần
gọi chỉ vài chục nghìn; với n lớn hơn nên lưu kết quả (ghi nhớ) hoặc dùng `math.comb(n, k)`. Tính trực tiếp bằng giai thừa
cũng được trong Python, nhưng trong C dễ tràn số.
''',
         tests=[dict(stdin="3 6\n", stdout="20\n"),
                dict(stdin="0 0\n", stdout="1\n"),
                dict(stdin="0 5\n", stdout="1\n"),
                dict(stdin="15 15\n", stdout="1\n"),
                dict(stdin="7 15\n", stdout="6435\n"),
                dict(stdin="1 9\n", stdout="9\n"),
                dict(stdin="4 10\n", stdout="210\n")]),
]

PROBLEMS += [
    dict(id="lr-321", num=321, part="VI", topic="list", level=1, mode="stdin",
         title="Tần suất",
         statement=r'''
Đếm số lần xuất hiện của số `x` trong một danh sách gồm `n` số nguyên.

**Input:** hai số đầu tiên là `n` và `x` (1 ≤ n ≤ 10^5, |x| ≤ 10^9); tiếp theo là `n` số nguyên của danh sách
(mỗi số có giá trị tuyệt đối không quá 10^9). Các số có thể nằm trên một hay nhiều dòng.

**Output:** số lần xuất hiện của x trong danh sách.
''',
         samples=1,
         starter=r'''
# Đọc toàn bộ dữ liệu bằng sys.stdin.read().split()
# Đếm các số trong danh sách bằng x
''',
         solution=r'''
import sys

du_lieu = sys.stdin.read().split()      # đọc mọi số, không phụ thuộc cách xuống dòng
n = int(du_lieu[0])
x = int(du_lieu[1])
dem = 0
for i in range(2, n + 2):               # n số của danh sách bắt đầu từ vị trí 2
    if int(du_lieu[i]) == x:
        dem += 1
print(dem)
''',
         hints=["Input `4 1` rồi `1 2 1 3`: số 1 xuất hiện 2 lần.",
                "Đề sách nói mỗi số một dòng nhưng ví dụ lại để cả danh sách trên một dòng; đọc hết bằng "
                "`sys.stdin.read().split()` để cách nào cũng đúng. Hai phần tử đầu là n và x.",
                "Duyệt n số còn lại, nhớ đổi sang `int` trước khi so sánh (so chuỗi `\"01\"` với `\"1\"` sẽ sai), "
                "đếm những số bằng x."],
         explain=r'''
Danh sách được duyệt đúng một lần nên chương trình chạy nhanh với n = 10^5. Có thể viết đệ quy
`dem(i) = (a[i] == x) + dem(i + 1)`, nhưng với n = 10^5 sẽ vượt giới hạn độ sâu đệ quy của Python (khoảng 1000 tầng),
nên ở đây vòng lặp là lựa chọn đúng. Cách ngắn khác: chuyển danh sách sang số nguyên rồi dùng `a.count(x)`.
''',
         tests=[dict(stdin="4 1\n1 2 1 3\n", stdout="2\n"),
                dict(stdin="3 5\n1 2 3\n", stdout="0\n"),
                dict(stdin="5 7\n7\n7\n7\n7\n7\n", stdout="5\n"),
                dict(stdin="6 -3\n-3 3 -3 0 -33 3\n", stdout="2\n"),
                dict(stdin="1 1000000000\n1000000000\n", stdout="1\n")]),

    dict(id="lr-322", num=322, part="VI", topic="algo", level=2, mode="stdin",
         title="Đường đi",
         statement=r'''
Có `n` thành phố đánh số từ 1 đến n và `n - 1` con đường một chiều; đường `u v` cho phép đi từ u đến v. Mạng đường
có dạng **cây**: mỗi thành phố có nhiều nhất một đường đi vào (một "cha") và không có vòng. Hãy tìm đường đi từ thành
phố 1 đến thành phố n. Dữ liệu bảo đảm đường đi đó tồn tại.

**Input:** dòng đầu là số nguyên `n` (1 ≤ n < 100000); `n - 1` dòng tiếp theo, mỗi dòng gồm hai số `u v`
(có đường một chiều từ u đến v).

**Output:** một dòng gồm các thành phố trên đường đi từ 1 đến n (kể cả 1 và n) theo thứ tự đi, cách nhau bởi dấu cách.
''',
         samples=1,
         starter=r'''
# Lưu cha[v] = u cho mỗi đường u -> v
# Lần ngược từ n theo cha cho tới khi gặp 1, rồi đảo ngược danh sách
''',
         solution=r'''
n = int(input())
cha = [0] * (n + 1)             # cha[v] = u nếu có đường u -> v
for _ in range(n - 1):
    u, v = map(int, input().split())
    cha[v] = u
duong = [n]
while duong[-1] != 1:           # lần ngược từ n lên tới 1
    duong.append(cha[duong[-1]])
duong.reverse()                 # đổi thành thứ tự đi từ 1 đến n
print(*duong)
''',
         hints=["Ví dụ có đường 1 → 2 và 2 → 3, nên đường đi từ 1 đến 3 là `1 2 3`.",
                "Mỗi thành phố chỉ có một đường đi vào, nên từ n đi **ngược** chiều mũi tên luôn có đúng một lựa chọn. "
                "Lưu `cha[v] = u` cho mỗi đường `u v`.",
                "Bắt đầu từ n, lặp `x = cha[x]` cho tới khi gặp 1, ghi lại các thành phố đi qua; danh sách thu được bị ngược "
                "nên đảo lại trước khi in. Với n = 1 đường đi chỉ gồm thành phố 1."],
         explain=r'''
Vì mỗi đỉnh có duy nhất một cha, đường từ 1 đến n (nếu có) là duy nhất và chính là chuỗi cha của n tính ngược lên tới 1;
cách làm này tốn O(n) và không cần biết đỉnh nào là gốc. Tìm theo chiều xuôi bằng đệ quy (thử mọi con của 1) cũng được,
nhưng đường đi có thể dài tới gần 10^5 đỉnh, vượt giới hạn độ sâu đệ quy của Python; vòng lặp `while` tránh được vấn
đề này. Lỗi hay gặp: lưu ngược `cha[u] = v`, hoặc quên đảo danh sách nên in từ n về 1.
''',
         tests=[dict(stdin="3\n1 2\n2 3\n", stdout="1 2 3\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="4\n1 2\n1 3\n1 4\n", stdout="1 4\n"),
                dict(stdin="5\n3 1\n1 4\n4 5\n3 2\n", stdout="1 4 5\n"),
                dict(stdin="6\n1 2\n2 3\n1 4\n4 6\n3 5\n", stdout="1 4 6\n"),
                dict(stdin="7\n6 7\n5 6\n4 5\n3 4\n2 3\n1 2\n", stdout="1 2 3 4 5 6 7\n")]),

    dict(id="lr-323", num=323, part="VI", topic="algo", level=3, mode="stdin",
         title="Mã",
         statement=r'''
Cho bàn cờ `n` × `n` (góc dưới bên trái là ô (1, 1)) và một quân mã đứng ở ô (x, y). Mỗi nước, quân mã đi theo hình
chữ L: 2 ô theo một hướng rồi 1 ô theo hướng vuông góc (tối đa 8 nước đi), không được ra khỏi bàn cờ. Hỏi quân mã có
thể tới được bao nhiêu ô khác nhau sau một số nước đi bất kỳ (tính cả ô xuất phát, mỗi ô chỉ đếm một lần)?

**Input:** một dòng gồm ba số nguyên `n x y` (0 < n ≤ 500; 0 < x, y ≤ n).

**Output:** số ô quân mã có thể tới được.

Ở ví dụ (bàn 3 × 3, mã ở góc), quân mã tới được mọi ô trừ ô chính giữa, tức 8 ô.
''',
         samples=1,
         starter=r'''
# Đánh dấu các ô đã tới; dùng một list làm "danh sách ô cần xét"
# Lấy dần từng ô ra, thử 8 nước đi, ô hợp lệ chưa đánh dấu thì đánh dấu, đếm và thêm vào danh sách
''',
         solution=r'''
n, x, y = map(int, input().split())
da_den = [[False] * (n + 1) for _ in range(n + 1)]
buoc = [(1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2)]
da_den[x][y] = True
can_xet = [(x, y)]              # các ô đã tới nhưng chưa thử đi tiếp
dem = 1
while can_xet:
    u, v = can_xet.pop()
    for du, dv in buoc:
        a, b = u + du, v + dv
        if 1 <= a <= n and 1 <= b <= n and not da_den[a][b]:
            da_den[a][b] = True
            dem += 1
            can_xet.append((a, b))
print(dem)
''',
         hints=["Bàn 3 × 3, mã ở (1, 1): từ góc đi được tới (2, 3), (3, 2), rồi tiếp tục lan ra mọi ô trừ ô giữa (2, 2), "
                "vì từ ô giữa không có nước đi nào nằm trong bàn. Đáp án 8.",
                "Đây là bài **loang**: từ các ô đã tới, thử 8 nước đi để tới ô mới. Cần một bảng `da_den` để mỗi ô chỉ "
                "đếm và xét một lần.",
                "Đệ quy loang có thể sâu tới n² = 250000 tầng, vượt giới hạn của Python. Hãy dùng một list làm ngăn xếp: "
                "`pop()` một ô, thử 8 hướng, ô hợp lệ và chưa đánh dấu thì đánh dấu, tăng bộ đếm, `append` vào list."],
         explain=r'''
Mỗi ô được đánh dấu và đưa vào danh sách đúng một lần, mỗi lần thử 8 hướng, nên tổng thời gian O(8·n²) (khoảng 2·10^6
bước với n = 500). Đánh dấu ngay khi thêm vào danh sách (chứ không phải khi lấy ra) giúp không đếm trùng một ô.
Ý tưởng loang bằng đệ quy rất tự nhiên nhưng độ sâu có thể lên tới số ô, gây `RecursionError`, nên ngăn xếp tự quản lý
là cách an toàn. Nhận xét thêm: với n ≥ 4 quân mã tới được mọi ô (đáp án n²), với n = 3 là 8 ô (hoặc 1 nếu đứng ở giữa),
với n ≤ 2 chỉ có ô xuất phát; nhưng loang là cách làm chung, không cần đoán quy luật.
''',
         tests=[dict(stdin="3 1 1\n", stdout="8\n"),
                dict(stdin="3 2 2\n", stdout="1\n"),
                dict(stdin="1 1 1\n", stdout="1\n"),
                dict(stdin="2 1 2\n", stdout="1\n"),
                dict(stdin="3 1 2\n", stdout="8\n"),
                dict(stdin="4 1 1\n", stdout="16\n"),
                dict(stdin="8 3 5\n", stdout="64\n"),
                dict(stdin="500 250 250\n", stdout="250000\n")]),

    dict(id="lr-324", num=324, part="VI", topic="list", level=1, mode="stdin",
         title="Tăng",
         statement=r'''
Cho dãy gồm `n` số nguyên. Hãy kiểm tra dãy có **tăng dần** không, tức là mỗi số lớn hơn hẳn số đứng ngay trước nó
(a1 < a2 < ... < an). Dãy chỉ có một số được coi là tăng dần.

**Input:** số đầu tiên là `n` (1 ≤ n ≤ 10^5); tiếp theo là `n` số nguyên, mỗi số có giá trị tuyệt đối không quá 10^9.
Các số có thể nằm trên một hay nhiều dòng.

**Output:** in `YES` nếu dãy tăng dần, ngược lại in `NO`.
''',
         samples=1,
         starter=r'''
# Đọc toàn bộ dữ liệu, tách n và dãy a
# So sánh từng cặp đứng cạnh nhau: có cặp a[i] <= a[i - 1] thì không tăng
''',
         solution=r'''
import sys

du_lieu = sys.stdin.read().split()
n = int(du_lieu[0])
a = list(map(int, du_lieu[1:n + 1]))
tang = True
for i in range(1, n):
    if a[i] <= a[i - 1]:        # bằng nhau cũng không phải tăng dần
        tang = False
        break
print("YES" if tang else "NO")
''',
         hints=["Dãy `1 2 3` tăng dần nên in `YES`; dãy `1 2 2 3` có hai số bằng nhau đứng cạnh nhau nên in `NO`.",
                "Chỉ cần so sánh các cặp **đứng cạnh nhau**: dãy tăng dần khi và chỉ khi mọi cặp `a[i - 1] < a[i]`.",
                "Dùng biến cờ `tang = True`, gặp cặp `a[i] <= a[i - 1]` thì gán `False` và dừng. Đọc dữ liệu bằng "
                "`sys.stdin.read().split()` vì đề sách mô tả mỗi số một dòng nhưng ví dụ lại ghi trên một dòng."],
         explain=r'''
Nếu mọi cặp kề nhau đều tăng thì theo tính bắc cầu, mọi cặp i < j đều có a[i] < a[j]; vì vậy chỉ cần n - 1 phép so sánh.
"Tăng dần" ở đây là tăng **ngặt** (giống định nghĩa dãy tăng ở các bài Dãy phía sau), nên hai số bằng nhau cho `NO`.
Với n = 1 vòng lặp không chạy và kết quả là `YES`. Cách ngắn: `all(a[i - 1] < a[i] for i in range(1, n))`.
''',
         tests=[dict(stdin="3\n1 2 3\n", stdout="YES\n"),
                dict(stdin="1\n5\n", stdout="YES\n"),
                dict(stdin="4\n1 2 2 3\n", stdout="NO\n"),
                dict(stdin="3\n3 2 1\n", stdout="NO\n"),
                dict(stdin="5\n-10\n-5\n0\n5\n10\n", stdout="YES\n"),
                dict(stdin="4\n1 3 2 4\n", stdout="NO\n"),
                dict(stdin="2\n-1000000000 1000000000\n", stdout="YES\n")]),

    dict(id="lr-325", num=325, part="VI", topic="loop", level=1, mode="stdin",
         title="Tổng",
         statement=r'''
Cho dãy gồm `n` số nguyên không âm. Hãy tính tổng các phần tử **chia 5 dư 1** và **chia hết cho 2**.

**Input:** số đầu tiên là `n` (0 < n ≤ 100000); tiếp theo là `n` số nguyên không âm, mỗi số không quá 10^9.
Các số có thể nằm trên một hay nhiều dòng.

**Output:** tổng các phần tử thỏa mãn (in `0` nếu không có phần tử nào).
''',
         samples=1,
         starter=r'''
# Đọc n và dãy số
# Cộng các số x có x % 5 == 1 và x % 2 == 0
''',
         solution=r'''
import sys

du_lieu = sys.stdin.read().split()
n = int(du_lieu[0])
tong = 0
for i in range(1, n + 1):
    x = int(du_lieu[i])
    if x % 5 == 1 and x % 2 == 0:
        tong += x
print(tong)
''',
         hints=["Dãy `6 5 4 1 2 3 5`: số 1 chia 5 dư 1 nhưng lẻ; số 6 chia 5 dư 1 và chẵn. Tổng là 6.",
                "Hai điều kiện phải đúng **cùng lúc**, nên nối bằng `and`: `x % 5 == 1 and x % 2 == 0`.",
                "Đọc dữ liệu bằng `sys.stdin.read().split()` (đề nói mỗi số một dòng nhưng ví dụ ghi trên một dòng). "
                "Khởi tạo tổng bằng 0 để trường hợp không có số nào vẫn in 0."],
         explain=r'''
Một số chia 5 dư 1 thì có chữ số tận cùng là 1 hoặc 6; thêm điều kiện chẵn thì chỉ còn tận cùng 6, nên điều kiện tương
đương `x % 10 == 6`. Đề gốc không nói rõ về số âm; ở đây các số đều không âm, vì với số âm phép `%` của C và Python
cho kết quả khác nhau (`-4 % 5` là 1 trong Python nhưng -4 trong C). Tổng có thể vượt 2^31 (tới khoảng 10^14):
Python không lo tràn số, còn trong C phải dùng `long long`.
''',
         tests=[dict(stdin="7\n6 5 4 1 2 3 5\n", stdout="6\n"),
                dict(stdin="3\n1 11 21\n", stdout="0\n"),
                dict(stdin="4\n16\n26\n36\n6\n", stdout="84\n"),
                dict(stdin="5\n0 1 2 3 4\n", stdout="0\n"),
                dict(stdin="3\n999999996 1000000000 6\n", stdout="1000000002\n")]),

    dict(id="lr-326", num=326, part="VI", topic="rec", level=3, mode="stdin",
         title="Phòng",
         statement=r'''
Có `n` phòng đánh số từ 1 đến n. Từ phòng `i` luôn đi được sang phòng `i + 1`; ngoài ra phòng i có thể có một lối
tắt tới phòng `b(i)` > i (nếu `b(i) = i` thì phòng i không có lối tắt, chỉ đi được sang phòng i + 1).
Hỏi có bao nhiêu cách đi khác nhau từ phòng 1 đến phòng n? Hai cách đi là khác nhau nếu dãy các phòng đi qua khác nhau
(lối tắt dẫn tới đúng phòng i + 1 thì không tạo thêm cách mới).

**Input:** dòng đầu là số nguyên `n` (0 < n ≤ 100); `n - 1` dòng tiếp theo, dòng thứ i ghi số `b(i)` (i ≤ b(i) ≤ n).

**Output:** số cách đi khác nhau từ phòng 1 đến phòng n.

Ở ví dụ có 2 cách: 1 → 2 → 3 → 4 và 1 → 2 → 4.
''',
         samples=1,
         starter=r'''
# Gọi so_cach(i) là số cách đi từ phòng i đến phòng n; so_cach(n) = 1
# so_cach(i) = so_cach(i + 1) + (so_cach(b[i]) nếu lối tắt dẫn tới phòng khác i + 1); nhớ lưu kết quả đã tính
''',
         solution=r'''
import sys

du_lieu = sys.stdin.read().split()
n = int(du_lieu[0])
b = [0] * (n + 1)
for i in range(1, n):
    b[i] = int(du_lieu[i])

nho = {}                        # nho[i] = số cách đi từ phòng i đến phòng n (đã tính)


def so_cach(i):
    if i == n:
        return 1
    if i in nho:
        return nho[i]
    kq = so_cach(i + 1)         # đi sang phòng kế tiếp
    if b[i] > i + 1:            # lối tắt tới một phòng khác i + 1
        kq += so_cach(b[i])
    nho[i] = kq
    return kq


print(so_cach(1))
''',
         hints=["Ví dụ: b(1) = 1 (không có lối tắt), b(2) = 4, b(3) = 4. Từ 1 chỉ sang 2; từ 2 sang 3 hoặc nhảy tới 4; "
                "từ 3 sang 4 (lối tắt cũng tới 4, không tính thêm). Có 2 cách.",
                "Gọi `so_cach(i)` là số cách đi từ phòng i đến n. Bước đầu tiên từ i hoặc sang i + 1, hoặc dùng lối tắt tới b(i), "
                "nên `so_cach(i) = so_cach(i + 1) + so_cach(b(i))`, với `so_cach(n) = 1`.",
                "Chỉ cộng phần lối tắt khi `b(i) > i + 1` (b(i) = i là không có lối tắt, b(i) = i + 1 trùng với đi thường). "
                "Lưu kết quả vào dict: không lưu thì với n = 100 số lần gọi có thể lên tới hàng tỉ tỉ."],
         explain=r'''
Mỗi cách đi từ phòng i bắt đầu bằng đúng một bước (sang i + 1 hoặc theo lối tắt), hai nhóm không trùng nhau khi
b(i) > i + 1, nên công thức cộng cho đúng số cách. Mọi bước đều đi tới phòng có số lớn hơn nên đệ quy luôn dừng ở phòng n.
Ghi nhớ là bắt buộc: khi mọi phòng có lối tắt b(i) = i + 2, số cách là số Fibonacci thứ 100 (khoảng 3,5·10^20), nếu
không lưu thì số lần gọi hàm cũng lớn cỡ đó. Số cách có thể rất lớn; Python tự xử lý số nguyên lớn. Cách khác: tính
`so_cach` bằng vòng lặp từ i = n về 1.
''',
         tests=[dict(stdin="4\n1\n4\n4\n", stdout="2\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n2\n", stdout="1\n"),
                dict(stdin="5\n5\n5\n5\n5\n", stdout="4\n"),
                dict(stdin="6\n3\n4\n5\n6\n5\n", stdout="8\n"),
                dict(stdin="12\n6\n4\n9\n4\n6\n12\n11\n8\n11\n12\n11\n", stdout="18\n"),
                dict(stdin="100\n3\n4\n5\n6\n7\n8\n9\n10\n11\n12\n13\n14\n15\n16\n17\n18\n19\n20\n21\n22\n23\n24\n25\n26\n27\n28\n29\n30\n31\n32\n33\n34\n35\n36\n37\n38\n39\n40\n41\n42\n43\n44\n45\n46\n47\n48\n49\n50\n51\n52\n53\n54\n55\n56\n57\n58\n59\n60\n61\n62\n63\n64\n65\n66\n67\n68\n69\n70\n71\n72\n73\n74\n75\n76\n77\n78\n79\n80\n81\n82\n83\n84\n85\n86\n87\n88\n89\n90\n91\n92\n93\n94\n95\n96\n97\n98\n99\n100\n100\n", stdout="354224848179261915075\n")]),

    dict(id="lr-327", num=327, part="VI", topic="rec", level=2, mode="stdin",
         title="Phòng 2",
         statement=r'''
Có `n` phòng đánh số từ 1 đến n. Từ một phòng, bạn có thể đi thẳng tới **bất kỳ phòng nào ở phía sau** nó (phòng có
số lớn hơn). Hỏi có bao nhiêu cách đi từ phòng 1 đến phòng n? (Với n = 1, bạn đã ở sẵn phòng n: có 1 cách.)

**Input:** một số nguyên `n` (0 < n ≤ 20).

**Output:** số cách đi từ phòng 1 đến phòng n.

Ở ví dụ có 4 cách: 1 → 2 → 3 → 4, 1 → 4, 1 → 2 → 4, 1 → 3 → 4.
''',
         samples=1,
         starter=r'''
# Gọi so_cach(i) là số cách đi từ phòng i đến phòng n; so_cach(n) = 1
# so_cach(i) = tổng so_cach(j) với mọi j từ i + 1 đến n
''',
         solution=r'''
n = int(input())
nho = {}                        # nho[i] = số cách đi từ phòng i đến phòng n


def so_cach(i):
    if i == n:
        return 1
    if i in nho:
        return nho[i]
    kq = 0
    for j in range(i + 1, n + 1):   # bước tiếp theo tới phòng j bất kỳ phía sau
        kq += so_cach(j)
    nho[i] = kq
    return kq


print(so_cach(1))
''',
         hints=["n = 4: liệt kê được 4 cách (xem ví dụ). Thử n = 3: 1 → 3 và 1 → 2 → 3, có 2 cách.",
                "Gọi `so_cach(i)` là số cách đi từ phòng i đến n. Bước đầu tiên có thể tới bất kỳ phòng j > i, nên "
                "`so_cach(i)` bằng tổng các `so_cach(j)` với j từ i + 1 đến n; `so_cach(n) = 1`.",
                "Lưu kết quả đã tính vào dict cho nhanh. Kiểm tra lại: các đáp án 1, 1, 2, 4, 8, ... gấp đôi mỗi lần, "
                "bạn có giải thích được vì sao không?"],
         explain=r'''
Công thức đệ quy chia các cách đi theo phòng đến ở bước đầu tiên, nên đếm đủ và không trùng. Có một cách nhìn ngắn
hơn: mỗi cách đi ứng với việc chọn ghé hay không ghé từng phòng 2, 3, ..., n - 1, nên với n ≥ 2 đáp án là 2^(n-2)
(n = 20 cho 262144). Không ghi nhớ thì số lần gọi hàm cũng tăng gấp đôi theo n (khoảng nửa triệu với n = 20), vẫn chạy
được nhưng chậm hơn rõ. Lỗi hay gặp: quên trường hợp n = 1 (đáp án 1, không phải 0).
''',
         tests=[dict(stdin="4\n", stdout="4\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="1\n"),
                dict(stdin="3\n", stdout="2\n"),
                dict(stdin="10\n", stdout="256\n"),
                dict(stdin="20\n", stdout="262144\n")]),

    dict(id="lr-328", num=328, part="VI", topic="rec", level=2, mode="stdin",
         title="Phòng 3",
         statement=r'''
Có các phòng đánh số 1, 2, 3, ... Từ phòng `u`, bạn có thể đi tới phòng `u + 1` hoặc phòng `u + 2` tùy ý.
Hỏi có bao nhiêu cách đi từ phòng 1 đến phòng `n`? (Với n = 1, bạn đã ở sẵn phòng n: có 1 cách.)

**Input:** một số nguyên `n` (0 < n ≤ 40).

**Output:** số cách đi từ phòng 1 đến phòng n.

Ở ví dụ có 3 cách: 1 → 2 → 3 → 4, 1 → 2 → 4, 1 → 3 → 4.
''',
         samples=1,
         starter=r'''
# Gọi so_cach(k) là số cách đi từ phòng 1 đến phòng k; bước cuối tới k từ phòng k - 1 hoặc k - 2
# Nhớ lưu kết quả đã tính, nếu không n = 40 sẽ chạy rất lâu
''',
         solution=r'''
nho = {1: 1, 2: 1}              # so_cach(1) = 1 (đứng yên), so_cach(2) = 1 (1 -> 2)


def so_cach(k):
    # số cách đi từ phòng 1 đến phòng k: bước cuối xuất phát từ phòng k - 1 hoặc k - 2
    if k not in nho:
        nho[k] = so_cach(k - 1) + so_cach(k - 2)
    return nho[k]


n = int(input())
print(so_cach(n))
''',
         hints=["n = 4 có 3 cách (xem ví dụ); n = 3 có 2 cách (1 → 2 → 3, 1 → 3); n = 2 chỉ có 1 cách.",
                "Nhìn vào **bước cuối cùng**: muốn tới phòng k thì trước đó phải ở phòng k - 1 hoặc k - 2. "
                "Vậy `so_cach(k) = so_cach(k - 1) + so_cach(k - 2)`, với `so_cach(1) = so_cach(2) = 1`.",
                "Đây là dãy Fibonacci. Đệ quy không ghi nhớ với n = 40 cần khoảng 2·10^8 lần gọi hàm, chạy rất lâu; "
                "hãy lưu kết quả vào dict (hoặc tính bằng vòng lặp)."],
         explain=r'''
Mọi cách đi tới phòng k chia thành hai nhóm không giao nhau theo phòng đứng ngay trước k (k - 1 hoặc k - 2), nên công
thức cộng đếm đúng; kết quả là dãy Fibonacci 1, 1, 2, 3, 5, ... và n = 40 cho 102334155. Dict `nho` bảo đảm mỗi giá trị
chỉ tính một lần (40 lần gọi thay vì hàng trăm triệu). Lỗi hay gặp: viết đệ quy thuần không ghi nhớ nên bị quá thời gian,
hoặc đặt sai trường hợp cơ sở (ví dụ cho `so_cach(2) = 2`). Đề gốc ở phần mô tả ghi 0 ≤ n nhưng phần INPUT ghi 0 < n;
không có phòng 0 nên ở đây n ≥ 1.
''',
         tests=[dict(stdin="4\n", stdout="3\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="1\n"),
                dict(stdin="3\n", stdout="2\n"),
                dict(stdin="10\n", stdout="55\n"),
                dict(stdin="40\n", stdout="102334155\n")]),
]

PROBLEMS += [
    dict(id="lr-329", num=329, part="VI", topic="rec", level=1, mode="stdin",
         title="Chia bóng",
         statement=r'''
Có `n` quả bóng **giống hệt nhau** và 2 cái thùng **khác nhau** (thùng 1 và thùng 2). Hãy đếm số cách chia hết n quả
bóng vào hai thùng; một thùng có thể không có quả nào. Hai cách chia khác nhau nếu số bóng trong thùng 1 khác nhau.

**Input:** một số nguyên `n` (0 < n ≤ 15).

**Output:** số cách chia.

Ở ví dụ n = 3 có 4 cách: (0, 3), (1, 2), (2, 1), (3, 0), trong đó (a, b) là số bóng ở thùng 1 và thùng 2.
''',
         samples=1,
         starter=r'''
# Viết hàm đệ quy chia(bong, thung): thùng đầu nhận a quả (a = 0..bong), phần còn lại chia cho các thùng sau
''',
         solution=r'''
def chia(bong, thung):
    # số cách chia `bong` quả bóng giống nhau vào `thung` cái thùng khác nhau
    if thung == 1:
        return 1                    # dồn hết số bóng còn lại vào thùng cuối
    tong = 0
    for a in range(bong + 1):       # thùng đầu tiên nhận a quả
        tong += chia(bong - a, thung - 1)
    return tong


n = int(input())
print(chia(n, 2))
''',
         hints=["n = 3: thùng 1 có thể nhận 0, 1, 2 hoặc 3 quả, phần còn lại vào thùng 2. Có 4 cách.",
                "Bóng giống nhau nên một cách chia chỉ phụ thuộc vào **số** bóng ở mỗi thùng. Chọn số bóng a cho thùng đầu "
                "(0 ≤ a ≤ n), phần còn lại n - a quả chia cho các thùng còn lại.",
                "Viết `chia(bong, thung)`: nếu chỉ còn 1 thùng thì có 1 cách; ngược lại cộng `chia(bong - a, thung - 1)` "
                "với mọi a từ 0 đến bong. Đáp án là `chia(n, 2)`."],
         explain=r'''
Với 2 thùng, mỗi cách chia ứng với một giá trị a = số bóng ở thùng 1, từ 0 đến n, nên đáp án là n + 1; hàm đệ quy trên
tính đúng điều đó và dùng được cho số thùng bất kỳ. **Lưu ý về đề gốc:** sách không nói bóng có giống nhau không. Ta hiểu
bóng giống nhau, thùng khác nhau (cách hiểu tự nhiên nhất, khớp ví dụ n = 3 → 4). Nếu bóng khác nhau và hai thùng
giống nhau thì đáp án là 2^(n-1), cũng ra 4 khi n = 3 nhưng khác ở các n khác, nên đề ở đây nói rõ cách hiểu.
''',
         tests=[dict(stdin="3\n", stdout="4\n"),
                dict(stdin="1\n", stdout="2\n"),
                dict(stdin="2\n", stdout="3\n"),
                dict(stdin="10\n", stdout="11\n"),
                dict(stdin="15\n", stdout="16\n")]),

    dict(id="lr-330", num=330, part="VI", topic="rec", level=2, mode="stdin",
         title="Dãy",
         statement=r'''
Đếm số **dãy tăng** gồm `n` số nguyên dương, mỗi số không quá `m`, sao cho số `u` **không đứng trước** số `v` trong dãy.
Dãy tăng là dãy mà với mọi 0 < i < j ≤ n thì a[i] < a[j]. Vì dãy tăng và u < v, điều kiện trên nghĩa là dãy không được
chứa **cùng lúc** cả u và v (ví dụ u = 1, v = 2 thì dãy 1, 2, 3 không thỏa mãn).

**Input:** dòng đầu gồm hai số `n`, `m` (0 < n < m ≤ 20); dòng thứ hai gồm hai số `u`, `v` (0 < u < v < m).

**Output:** số dãy thỏa mãn.

Ở ví dụ (n = 3, m = 4, u = 1, v = 2) có 2 dãy: (1, 3, 4) và (2, 3, 4).
''',
         samples=1,
         starter=r'''
# Đệ quy dem(x, k, co_u): số cách chọn thêm k số tăng dần trong x..m, co_u cho biết đã chọn u chưa
# Với số x: không chọn, hoặc chọn (trừ khi x == v mà đã có u); nhớ lưu kết quả
''',
         solution=r'''
n, m = map(int, input().split())
u, v = map(int, input().split())
nho = {}


def dem(x, k, co_u):
    # số cách chọn thêm k số tăng dần trong các số x, x + 1, ..., m
    # co_u: dãy đã chứa số u hay chưa
    if k == 0:
        return 1
    if x > m:
        return 0
    khoa = (x, k, co_u)
    if khoa in nho:
        return nho[khoa]
    kq = dem(x + 1, k, co_u)                    # không chọn x
    if not (x == v and co_u):                   # chọn x, trừ khi x = v mà dãy đã có u
        kq += dem(x + 1, k - 1, co_u or x == u)
    nho[khoa] = kq
    return kq


print(dem(1, n, False))
''',
         hints=["Các dãy tăng 3 số từ 1..4 là 123, 124, 134, 234. Hai dãy đầu chứa cả 1 và 2 nên bị loại; còn 2 dãy.",
                "Một dãy tăng chính là một cách chọn n số khác nhau trong 1..m (thứ tự đã cố định là tăng dần). Xét lần lượt "
                "các số x = 1, 2, ..., m: mỗi số hoặc được chọn hoặc không.",
                "Hàm `dem(x, k, co_u)`: còn phải chọn k số trong x..m và biết đã chọn u chưa. Không được chọn x khi `x == v` "
                "và `co_u` đúng. Lưu kết quả theo bộ `(x, k, co_u)` để không tính lại."],
         explain=r'''
Mỗi dãy tăng ứng với đúng một tập n số, nên đếm dãy tức là đếm cách chọn "lấy / không lấy" từng số x; tham số `co_u`
ghi nhớ thông tin duy nhất cần để kiểm tra điều kiện khi tới số v. Có ít hơn 20 · 21 · 2 trạng thái nên ghi nhớ làm bài chạy
tức thì, trong khi thử hết mọi cách chọn có thể tới cả triệu nhánh. Cách khác bằng tổ hợp: tổng số dãy là C(m, n), số dãy
chứa cả u và v là C(m - 2, n - 2), nên đáp án là hiệu của hai số này.
''',
         tests=[dict(stdin="3 4\n1 2\n", stdout="2\n"),
                dict(stdin="1 3\n1 2\n", stdout="3\n"),
                dict(stdin="2 3\n1 2\n", stdout="2\n"),
                dict(stdin="2 5\n2 4\n", stdout="9\n"),
                dict(stdin="5 12\n3 11\n", stdout="672\n"),
                dict(stdin="10 20\n5 15\n", stdout="140998\n"),
                dict(stdin="19 20\n1 19\n", stdout="2\n")]),

    dict(id="lr-331", num=331, part="VI", topic="rec", level=3, mode="stdin",
         title="Dãy 2",
         statement=r'''
Đếm số **dãy tăng** gồm `n` số nguyên dương, mỗi số không quá `m`, thỏa mãn `k` điều kiện. Mỗi điều kiện có dạng `u v`
(u < v), nghĩa là số u không được đứng trước số v; vì dãy tăng nên điều đó có nghĩa là dãy không được chứa **cùng lúc**
cả u và v. Dãy tăng là dãy mà với mọi 0 < i < j ≤ n thì a[i] < a[j].

**Input:** dòng đầu gồm hai số `n`, `m` (0 < n < m ≤ 50); dòng thứ hai là số `k` (0 ≤ k ≤ 10); `k` dòng tiếp theo, mỗi
dòng gồm hai số `u v` (0 < u < v < m).

**Output:** số dãy thỏa mãn (có thể rất lớn, tới cỡ 10^14).
''',
         samples=1,
         starter=r'''
# Số "đặc biệt" là số có mặt trong ít nhất một điều kiện; các số còn lại là số "tự do"
# Đệ quy thử chọn / không chọn từng số đặc biệt (bỏ các cách vi phạm), rồi chọn nốt bằng tổ hợp từ các số tự do
''',
         solution=r'''
import math

n, m = map(int, input().split())
k = int(input())
cam = set()                 # các cặp (u, v) không được cùng có mặt
dac_biet = set()            # các số xuất hiện trong ít nhất một điều kiện
for _ in range(k):
    u, v = map(int, input().split())
    cam.add((u, v))
    dac_biet.add(u)
    dac_biet.add(v)
ds = sorted(dac_biet)
tu_do = m - len(ds)         # số lượng số không dính điều kiện nào


def dem(i, da_chon):
    # đang xét số đặc biệt ds[i]; da_chon: các số đặc biệt đã chọn (tăng dần)
    if len(da_chon) > n:
        return 0
    if i == len(ds):
        # chọn nốt các số còn thiếu trong nhóm tự do; thứ tự tăng dần là duy nhất
        return math.comb(tu_do, n - len(da_chon))
    kq = dem(i + 1, da_chon)                # không chọn ds[i]
    x = ds[i]
    hop_le = True
    for y in da_chon:
        if (y, x) in cam:                   # y < x và cặp (y, x) bị cấm
            hop_le = False
    if hop_le:
        da_chon.append(x)
        kq += dem(i + 1, da_chon)           # chọn ds[i]
        da_chon.pop()
    return kq


print(dem(0, []))
''',
         hints=["Ví dụ n = 3, m = 4, điều kiện `1 2`: giống bài Dãy, chỉ có (1, 3, 4) và (2, 3, 4).",
                "Với m = 50 số dãy có thể lên tới C(50, 25) ≈ 1,26·10^14, không thể liệt kê từng dãy. Nhận xét: chỉ những số "
                "có mặt trong điều kiện (nhiều nhất 20 số) mới cần xét kỹ; các số còn lại chọn tự do.",
                "Đệ quy thử chọn / không chọn từng số đặc biệt, bỏ nhánh chọn x khi đã chọn một y mà `(y, x)` bị cấm. "
                "Khi đã quyết định hết các số đặc biệt và đã chọn c số, số cách chọn nốt là `math.comb(tu_do, n - c)`."],
         explain=r'''
Một dãy tăng tương ứng với một tập n số. Tập đó gồm một phần là các số đặc biệt (phải không chứa cặp cấm nào) và phần còn
lại là số tự do chọn tùy ý; hai phần độc lập nên số cách là tích, và lời giải cộng `C(tu_do, n - c)` cho từng cách chọn
hợp lệ phần đặc biệt. Với k ≤ 10 có nhiều nhất 20 số đặc biệt và nhiều nhất khoảng 3^10 ≈ 59000 cách chọn hợp lệ, nên
chạy nhanh. Liệt kê toàn bộ dãy rồi kiểm tra chỉ dùng được khi m nhỏ. Đề gốc không cho giới hạn của k; ở đây thêm
k ≤ 10 để bài giải được trong thời gian cho phép.
''',
         tests=[dict(stdin="3 4\n1\n1 2\n", stdout="2\n"),
                dict(stdin="3 4\n0\n", stdout="4\n"),
                dict(stdin="2 5\n2\n1 2\n1 3\n", stdout="8\n"),
                dict(stdin="3 6\n3\n1 2\n2 3\n1 3\n", stdout="10\n"),
                dict(stdin="4 8\n3\n2 5\n2 5\n5 7\n", stdout="45\n"),
                dict(stdin="25 50\n0\n", stdout="126410606437752\n"),
                dict(stdin="20 49\n10\n1 2\n3 4\n5 6\n7 8\n9 10\n11 12\n13 14\n15 16\n17 18\n19 20\n", stdout="3790184315085\n"),
                dict(stdin="10 30\n10\n1 29\n2 29\n3 29\n4 29\n5 29\n6 29\n7 29\n8 29\n9 29\n10 29\n", stdout="20122388\n")]),

    dict(id="lr-332", num=332, part="VI", topic="rec", level=2, mode="stdin",
         title="Dãy tăng",
         statement=r'''
Đếm số cách tạo một **dãy tăng** gồm `k` số nguyên dương, mỗi số không quá `n`. Dãy tăng là dãy mà với mọi
0 < i < j ≤ k thì a[i] < a[j].

**Input:** một dòng gồm hai số nguyên `n` và `k` theo thứ tự đó (0 < n ≤ 20, 0 < k ≤ 20).

**Output:** số dãy thỏa mãn (in `0` nếu không tạo được dãy nào).

Ví dụ với n = 3, k = 2 có 3 dãy: (1, 2), (1, 3), (2, 3).
''',
         samples=1,
         starter=r'''
# Đệ quy dem(n, k): dãy tăng k số trong 1..n hoặc không dùng số n, hoặc kết thúc bằng số n
# Trường hợp cơ sở: k == 0 (1 dãy rỗng), n < k (0 dãy)
''',
         solution=r'''
nho = {}


def dem(n, k):
    # số dãy tăng gồm k số lấy trong 1..n
    if k == 0:
        return 1                    # dãy rỗng
    if n < k:
        return 0                    # không đủ số để chọn
    if (n, k) not in nho:
        # dãy không dùng số n, hoặc dãy kết thúc bằng n (k - 1 số trước lấy trong 1..n-1)
        nho[(n, k)] = dem(n - 1, k) + dem(n - 1, k - 1)
    return nho[(n, k)]


n, k = map(int, input().split())
print(dem(n, k))
''',
         hints=["n = 3, k = 2: các dãy tăng 2 số không quá 3 là (1, 2), (1, 3), (2, 3), có 3 dãy. Nếu k > n thì không có dãy nào.",
                "Xét số lớn nhất có thể là n: hoặc dãy không dùng n (k số trong 1..n-1), hoặc dãy kết thúc bằng n (k - 1 số "
                "đứng trước lấy trong 1..n-1). Vậy `dem(n, k) = dem(n - 1, k) + dem(n - 1, k - 1)`.",
                "Trường hợp cơ sở: `k == 0` trả về 1, `n < k` trả về 0. Lưu kết quả theo cặp `(n, k)` để chạy nhanh với "
                "n = 20."],
         explain=r'''
Dãy tăng k số chính là một cách chọn k số khác nhau trong 1..n, nên đáp án là tổ hợp C(n, k); công thức đệ quy trên
chính là tam giác Pascal. Ghi nhớ giúp mỗi cặp (n, k) chỉ tính một lần (tối đa 21 · 21 cặp). **Lưu ý về đề gốc:** sách ghi
input là "n, k" nhưng ví dụ `2 3` → `3` lại ứng với k = 2, n = 3. Ở đây làm theo thứ tự của đề (n trước, k sau), nên ví dụ
được sửa thành `3 2` → `3`; còn input `2 3` (n = 2, k = 3) cho đáp án 0.
''',
         tests=[dict(stdin="3 2\n", stdout="3\n"),
                dict(stdin="2 3\n", stdout="0\n"),
                dict(stdin="1 1\n", stdout="1\n"),
                dict(stdin="5 5\n", stdout="1\n"),
                dict(stdin="20 1\n", stdout="20\n"),
                dict(stdin="15 7\n", stdout="6435\n"),
                dict(stdin="20 10\n", stdout="184756\n")]),

    dict(id="lr-333", num=333, part="VI", topic="rec", level=2, mode="stdin",
         title="Dãy tăng (cơ bản)",
         statement=r'''
Đếm số **dãy tăng** (có ít nhất một số, độ dài tùy ý) mà mọi số trong dãy đều là số nguyên nằm trong đoạn từ `n` đến
`m` (n ≤ số ≤ m). Dãy tăng là dãy mà với mọi i < j thì a[i] < a[j].

**Input:** một dòng gồm hai số nguyên `n`, `m` (0 < n < m ≤ 15).

**Output:** số dãy thỏa mãn.

Ví dụ với n = 2, m = 4 có 7 dãy: (2), (3), (4), (2, 3), (3, 4), (2, 4), (2, 3, 4).
''',
         samples=1,
         starter=r'''
# Đệ quy dem(x): số dãy tăng (kể cả dãy rỗng) chỉ dùng các số từ x đến m
# Mỗi dãy hoặc không chứa x, hoặc bắt đầu bằng x; cuối cùng bỏ dãy rỗng
''',
         solution=r'''
n, m = map(int, input().split())


def dem(x):
    # số dãy tăng (kể cả dãy rỗng) chỉ dùng các số từ x đến m
    if x > m:
        return 1                    # chỉ còn dãy rỗng
    # dãy không chứa x: dem(x + 1) cách; dãy chứa x thì x đứng đầu,
    # phía sau là một dãy bất kỳ của x + 1..m: cũng dem(x + 1) cách
    return 2 * dem(x + 1)


print(dem(n) - 1)                   # bỏ dãy rỗng
''',
         hints=["n = 2, m = 4: các số được dùng là 2, 3, 4; liệt kê được 7 dãy tăng (xem ví dụ).",
                "Dãy tăng được xác định hoàn toàn bởi **tập** các số có mặt (sắp tăng dần là xong). Với mỗi số x trong đoạn, "
                "ta chỉ quyết định: có dùng x hay không.",
                "Gọi `dem(x)` là số dãy (kể cả rỗng) dùng các số từ x đến m: `dem(x) = 2 * dem(x + 1)`, `dem(m + 1) = 1`. "
                "Đáp án là `dem(n) - 1` vì đề không tính dãy rỗng."],
         explain=r'''
Có m - n + 1 số, mỗi số có hai lựa chọn (dùng hoặc không), nên có 2^(m-n+1) tập con, bỏ tập rỗng còn 2^(m-n+1) - 1 dãy;
ví dụ 2^3 - 1 = 7. Hàm đệ quy chỉ gọi `dem(x + 1)` **một lần** rồi nhân 2; nếu viết `dem(x + 1) + dem(x + 1)` vẫn đúng
nhưng số lần gọi tăng gấp đôi ở mỗi tầng. **Lưu ý về đề gốc:** sách viết "mỗi số không quá n và không bé hơn m", điều
không thể xảy ra khi n < m; ví dụ cho thấy ý đúng là các số nằm giữa n và m.
''',
         tests=[dict(stdin="2 4\n", stdout="7\n"),
                dict(stdin="1 2\n", stdout="3\n"),
                dict(stdin="14 15\n", stdout="3\n"),
                dict(stdin="5 10\n", stdout="63\n"),
                dict(stdin="3 9\n", stdout="127\n"),
                dict(stdin="1 15\n", stdout="32767\n")]),

    dict(id="lr-334", num=334, part="VI", topic="rec", level=2, mode="stdin",
         title="Dãy giảm",
         statement=r'''
Đếm số **dãy giảm** gồm `k` số nguyên dương, mỗi số không quá `n`. Dãy giảm là dãy mà với mọi 0 < i < j ≤ k thì
a[i] > a[j].

**Input:** một dòng gồm hai số nguyên `n` và `k` theo thứ tự đó (0 < n ≤ 20, 0 < k ≤ 20).

**Output:** số dãy thỏa mãn (in `0` nếu không tạo được dãy nào).

Ví dụ với n = 3, k = 2 có 3 dãy: (3, 2), (2, 1), (3, 1).
''',
         samples=1,
         starter=r'''
# Đệ quy dem(tren, k): số dãy giảm gồm k số, mọi số nhỏ hơn `tren`
# Thử số tiếp theo x từ tren - 1 xuống 1 rồi gọi dem(x, k - 1); lưu kết quả đã tính
''',
         solution=r'''
nho = {}


def dem(tren, k):
    # số dãy giảm gồm k số nguyên dương, mọi số nhỏ hơn `tren`
    if k == 0:
        return 1
    if (tren, k) not in nho:
        tong = 0
        for x in range(tren - 1, 0, -1):    # số tiếp theo của dãy
            tong += dem(x, k - 1)
        nho[(tren, k)] = tong
    return nho[(tren, k)]


n, k = map(int, input().split())
print(dem(n + 1, k))                        # số đầu tiên phải nhỏ hơn n + 1
''',
         hints=["n = 3, k = 2: các dãy giảm 2 số không quá 3 là (3, 2), (3, 1), (2, 1), có 3 dãy.",
                "Xây dãy từ trái sang phải: số tiếp theo phải nhỏ hơn số vừa đặt. Gọi `dem(tren, k)` là số cách đặt thêm k số, "
                "mỗi số nhỏ hơn `tren`; số đầu tiên chỉ cần nhỏ hơn `n + 1`.",
                "`dem(tren, k)` bằng tổng `dem(x, k - 1)` với x từ tren - 1 xuống 1; `dem(tren, 0) = 1`. Khi không còn số nào "
                "để chọn, vòng lặp không chạy và kết quả tự bằng 0. Lưu kết quả theo cặp `(tren, k)`."],
         explain=r'''
Mỗi dãy giảm k số ứng với đúng một tập k số (sắp giảm dần), nên đáp án cũng là C(n, k), bằng với số dãy tăng ở bài
"Dãy tăng". Cách đệ quy ở đây khác: chọn lần lượt từng số của dãy; ghi nhớ giúp tránh tính lại cùng một trạng thái
(không ghi nhớ thì với n = 20, k = 10 có hàng trăm nghìn lời gọi). **Lưu ý về đề gốc:** giống bài Dãy tăng, sách ghi input
"n, k" nhưng ví dụ `2 3` → `3` ứng với k = 2, n = 3; ở đây làm theo thứ tự của đề nên ví dụ được sửa thành `3 2` → `3`.
''',
         tests=[dict(stdin="3 2\n", stdout="3\n"),
                dict(stdin="2 3\n", stdout="0\n"),
                dict(stdin="1 1\n", stdout="1\n"),
                dict(stdin="6 3\n", stdout="20\n"),
                dict(stdin="10 4\n", stdout="210\n"),
                dict(stdin="20 20\n", stdout="1\n"),
                dict(stdin="20 10\n", stdout="184756\n")]),

    dict(id="lr-335", num=335, part="VI", topic="rec", level=2, mode="stdin",
         title="Dãy giảm again",
         statement=r'''
Đếm số cách tạo một **dãy giảm** (có ít nhất một số, độ dài tùy ý) mà mọi số trong dãy đều là số nguyên nằm trong đoạn
từ `n` đến `m` (n ≤ số ≤ m). Dãy giảm là dãy mà với mọi i < j thì a[i] > a[j].

**Input:** một dòng gồm hai số nguyên `n`, `m` (0 < n < m ≤ 10).

**Output:** số dãy thỏa mãn.

Ví dụ với n = 2, m = 4 có 7 dãy: (2), (3), (4), (3, 2), (4, 3), (4, 2), (4, 3, 2).
''',
         samples=1,
         starter=r'''
# Đệ quy dem(x): số dãy giảm bắt đầu bằng x với mọi số không bé hơn n
# Đáp án là tổng dem(x) với x từ n đến m
''',
         solution=r'''
n, m = map(int, input().split())


def dem(x):
    # số dãy giảm bắt đầu bằng x, mọi số không bé hơn n
    kq = 1                          # dãy chỉ gồm một số x
    for y in range(n, x):           # số đứng sau x là y, với n <= y < x
        kq += dem(y)
    return kq


tong = 0
for x in range(n, m + 1):           # số đứng đầu dãy
    tong += dem(x)
print(tong)
''',
         hints=["n = 2, m = 4: liệt kê theo số đứng đầu: bắt đầu bằng 2 có 1 dãy, bằng 3 có 2 dãy, bằng 4 có 4 dãy; tổng 7.",
                "Gọi `dem(x)` là số dãy giảm bắt đầu bằng x. Dãy đó hoặc chỉ có mình x, hoặc tiếp theo là một số y với "
                "n ≤ y < x, và phần từ y trở đi lại là một dãy giảm bắt đầu bằng y.",
                "Vậy `dem(x) = 1 + tổng dem(y)` với y từ n đến x - 1; đáp án là tổng `dem(x)` với x từ n đến m. Nhận xét các "
                "số 1, 2, 4, 8, ... để đoán công thức."],
         explain=r'''
Chia các dãy theo số đứng đầu rồi theo số đứng thứ hai cho một cách đếm đủ và không trùng. Kết quả bằng 2^(m-n+1) - 1,
giống bài "Dãy tăng (cơ bản)": một dãy giảm cũng được xác định bởi tập các số có mặt, chỉ khác là sắp giảm dần.
Với m - n + 1 ≤ 10 số lần gọi hàm chỉ khoảng một nghìn nên không cần ghi nhớ. **Lưu ý về đề gốc:** sách viết "không quá n
và không bé hơn m", điều không thể khi n < m; ví dụ cho thấy ý đúng là các số nằm giữa n và m.
''',
         tests=[dict(stdin="2 4\n", stdout="7\n"),
                dict(stdin="1 2\n", stdout="3\n"),
                dict(stdin="9 10\n", stdout="3\n"),
                dict(stdin="5 9\n", stdout="31\n"),
                dict(stdin="3 8\n", stdout="63\n"),
                dict(stdin="1 10\n", stdout="1023\n")]),
]
