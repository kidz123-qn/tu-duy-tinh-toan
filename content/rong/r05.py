# Bí kíp luyện rồng: bài 175–216 (Phần III. Vòng lặp). Định dạng: content/FORMAT.md.
# Bài 179 và 180 trong sách chỉ có số bài và khung trống (không có đề), nên không chuyển.

PROBLEMS = []

PROBLEMS += [
    dict(id="lr-175", num=175, part="III", topic="loop", level=2, mode="stdin",
         title="Break the law",
         statement=r'''
Bạn lái xe trên một con đường thẳng (trục hoành), xuất phát từ điểm 0 và đi theo chiều tăng của tọa độ.
Trên đường có `n` điểm bắn tốc độ; bạn luôn chạy quá tốc độ nên đi qua điểm bắn nào cũng bị phạt.
Có điều, sau mỗi lần bị phạt bạn phải đi thêm một quãng dài `d` mới tăng tốc lại được: những điểm bắn
cách chỗ vừa bị phạt **nhỏ hơn** `d` sẽ không phạt bạn, còn điểm cách **đúng** `d` hoặc xa hơn thì vẫn phạt.
Hãy đếm số lần bạn bị phạt.

**Input:** dòng 1 gồm hai số nguyên `n` và `d` (1 ≤ n, d ≤ 100). Dòng 2 gồm `n` số nguyên là tọa độ các
điểm bắn tốc độ (0 ≤ tọa độ < 100000), không nhất thiết theo thứ tự tăng dần.

**Output:** một số nguyên là số lần bị phạt.

Ở ví dụ, `d = 1`: bị phạt ở 1, ở 4 (cách 1 ba đơn vị) và ở 5 (cách 4 đúng 1 đơn vị), tổng cộng 3 lần.
''',
         samples=1,
         starter=r'''
# Sắp xếp các tọa độ, nhớ vị trí lần bị phạt gần nhất,
# đi qua từng điểm: nếu cách chỗ bị phạt gần nhất từ d trở lên thì bị phạt tiếp
''',
         solution=r'''
n, d = map(int, input().split())
a = list(map(int, input().split()))
a.sort()                  # đi từ 0 theo chiều tăng nên gặp các điểm theo thứ tự tọa độ
dem = 0
lan_cuoi = None           # tọa độ của lần bị phạt gần nhất (chưa có)
for x in a:
    if lan_cuoi is None or x - lan_cuoi >= d:
        dem += 1
        lan_cuoi = x
print(dem)
''',
         hints=["Ví dụ: d = 1, các điểm 1, 4, 5. Ở 1 bị phạt; 4 cách 1 ba đơn vị nên bị phạt; 5 cách 4 đúng 1 = d nên vẫn bị phạt. Đáp án 3.",
                "Bạn gặp các điểm theo thứ tự tọa độ tăng dần, nên trước hết hãy sắp xếp dãy tọa độ.",
                "Giữ biến `lan_cuoi` là tọa độ lần bị phạt gần nhất. Điểm `x` gây phạt khi chưa bị phạt lần nào hoặc `x - lan_cuoi >= d`; khi đó tăng bộ đếm và cập nhật `lan_cuoi = x`.",
                "Bẫy: so sánh với lần **bị phạt** gần nhất, không phải với điểm bắn ngay trước đó (điểm trước có thể không phạt bạn)."],
         explain=r'''
Sau khi sắp xếp, ta đi qua các điểm đúng như thứ tự xe gặp chúng. Một điểm chỉ "vô hại" khi nó nằm trong
quãng `d` ngay sau chỗ vừa bị phạt, nên chỉ cần so với `lan_cuoi`, và chỉ cập nhật `lan_cuoi` khi thật sự
bị phạt. Ví dụ của sách cho thấy điểm cách đúng `d` vẫn bị phạt, vì vậy điều kiện là `>=` chứ không phải `>`.
Hai điểm trùng tọa độ chỉ bị phạt một lần (khoảng cách 0 < d). Lỗi hay gặp là quên sắp xếp, hoặc so sánh
với điểm đứng ngay trước trong dãy.
''',
         tests=[dict(stdin="3 1\n1 4 5\n", stdout="3\n"),
                dict(stdin="5 3\n0 1 2 3 4\n", stdout="2\n"),
                dict(stdin="4 10\n50 5 30 12\n", stdout="3\n"),
                dict(stdin="1 100\n99999\n", stdout="1\n"),
                dict(stdin="6 2\n7 7 8 9 10 11\n", stdout="3\n"),
                dict(stdin="5 100\n10 20 30 40 109\n", stdout="1\n"),
                dict(stdin="3 100\n199 0 100\n", stdout="2\n")]),

    dict(id="lr-176", num=176, part="III", topic="loop", level=2, mode="stdin",
         title="Cân và các loại",
         statement=r'''
Trong trò chơi Teeworlds, bạn là chủ phòng và cần chọn hai số nguyên dương `x`, `y`: đội "cân" được thêm
1 mạng sau mỗi `x` đơn vị thời gian, còn đội kia mất 1 mạng sau mỗi `y` đơn vị thời gian. Thời gian chơi
là `t`, và số lần cộng/trừ mạng phải chia đều cho thời gian chơi. Ở đây ta quy ước điều đó là
**`x · y = t`** (khi đó `t` chia hết cho cả `x` và `y`). Hãy chọn `x`, `y` sao cho hiệu `|x - y|` nhỏ nhất
và in ra hiệu đó.

**Input:** một số nguyên `t` (1 ≤ t ≤ 100000).

**Output:** một số nguyên là giá trị nhỏ nhất của `|x - y|` với `x · y = t`.
''',
         samples=2,
         starter=r'''
# Thử mọi x từ 1 khi x * x <= t; nếu t chia hết cho x thì y = t // x,
# cập nhật hiệu y - x nhỏ nhất
''',
         solution=r'''
t = int(input())
nho_nhat = t - 1          # luôn chọn được x = 1, y = t
x = 1
while x * x <= t:         # chỉ cần xét x <= căn t, khi đó y = t // x >= x
    if t % x == 0:
        y = t // x
        if y - x < nho_nhat:
            nho_nhat = y - x
    x += 1
print(nho_nhat)
''',
         hints=["Ví dụ t = 12: các cặp (x, y) có tích 12 là (1, 12), (2, 6), (3, 4); hiệu nhỏ nhất là 4 - 3 = 1.",
                "Mỗi ước `x` của `t` cho một cặp `(x, t // x)`. Hãy duyệt các ước và lấy hiệu nhỏ nhất.",
                "Chỉ cần duyệt `x` khi `x * x <= t`: cặp `(x, y)` và `(y, x)` cho cùng một hiệu, nên xét nửa đầu là đủ. Khởi tạo đáp án bằng `t - 1` (cặp 1 và t)."],
         explain=r'''
Đề gốc chỉ nói "t chia hết cho x và y" và cần hiệu nhỏ nhất; nếu hiểu đúng từng chữ thì chọn `x = y = 1`
và đáp án luôn là 0, mâu thuẫn với ví dụ. Vì vậy ở đây quy ước `x · y = t`, cách hiểu này khớp cả hai ví dụ
của sách (12 = 3 · 4, 20 = 4 · 5). Duyệt `x` tới căn bậc hai của `t` là đủ vì ước còn lại `t // x` luôn
lớn hơn hoặc bằng `x`; khi `t` là số chính phương, `x = y` và đáp án là 0. Với `t` nguyên tố chỉ có cặp
(1, t) nên đáp án là `t - 1`.
''',
         tests=[dict(stdin="12\n", stdout="1\n"),
                dict(stdin="20\n", stdout="1\n"),
                dict(stdin="1\n", stdout="0\n"),
                dict(stdin="16\n", stdout="0\n"),
                dict(stdin="13\n", stdout="12\n"),
                dict(stdin="99991\n", stdout="99990\n"),
                dict(stdin="100000\n", stdout="150\n"),
                dict(stdin="30\n", stdout="1\n")]),

    dict(id="lr-177", num=177, part="III", topic="while", level=2, mode="stdin",
         title="Số toàn chữ số 1",
         statement=r'''
Cho số nguyên dương `N` nguyên tố cùng nhau với 10 (nghĩa là `N` không chia hết cho 2 và không chia hết
cho 5). Xét các số chỉ gồm toàn chữ số 1: 1, 11, 111, 1111, ... Hãy tìm số nhỏ nhất trong dãy này chia hết
cho `N` và in ra số chữ số 1 của nó.

**Input:** một số nguyên `N` (1 ≤ N ≤ 10^6, `N` nguyên tố cùng nhau với 10).

**Output:** số nguyên `m` sao cho số gồm `m` chữ số 1 là số nhỏ nhất như vậy chia hết cho `N`.

Ví dụ: 111 = 3 · 37 nên với `N = 37` đáp án là 3.
''',
         samples=1,
         starter=r'''
# Không cần tạo số 11...1 thật; chỉ giữ số dư khi chia cho N:
# thêm một chữ số 1 vào cuối thì số dư mới = (số dư cũ * 10 + 1) % N
''',
         solution=r'''
n = int(input())
du = 1 % n                # số dư của số 1 khi chia cho n
m = 1                     # số chữ số 1 hiện có
while du != 0:
    du = (du * 10 + 1) % n    # thêm một chữ số 1 vào cuối
    m += 1
print(m)
''',
         hints=["Với N = 37: 1 và 11 không chia hết cho 37, còn 111 = 3 · 37 nên đáp án là 3.",
                "Số có m + 1 chữ số 1 bằng (số có m chữ số 1) · 10 + 1. Lặp `while` cho tới khi số đó chia hết cho N.",
                "Số 11...1 có thể dài hàng trăm nghìn chữ số. Hãy chỉ giữ **số dư** khi chia cho N: `du = (du * 10 + 1) % n`, dừng khi `du == 0`. Nhớ bắt đầu từ `1 % n` để N = 1 cho đáp án 1."],
         explain=r'''
Vì `(a · 10 + 1) mod N` chỉ phụ thuộc vào `a mod N`, ta theo dõi số dư thay cho cả số, nên mỗi bước chỉ là
vài phép tính nhỏ. Khi `N` nguyên tố cùng nhau với 10, vòng lặp chắc chắn dừng sau không quá `N` bước
(có `N` số dư khả dĩ, hai số trùng dư thì hiệu của chúng là `11...1 · 10^k` chia hết cho N). Nếu làm trực
tiếp với số nguyên lớn của Python, chương trình vẫn đúng nhưng rất chậm khi đáp án lớn (ví dụ N = 999983).
Trong C, cách giữ số dư còn là cách duy nhất vì `long long` sẽ tràn ngay sau 19 chữ số.
''',
         tests=[dict(stdin="37\n", stdout="3\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="3\n", stdout="3\n"),
                dict(stdin="7\n", stdout="6\n"),
                dict(stdin="41\n", stdout="5\n"),
                dict(stdin="9\n", stdout="9\n"),
                dict(stdin="999999\n", stdout="54\n"),
                dict(stdin="999983\n", stdout="999982\n")]),

    dict(id="lr-178", num=178, part="III", topic="loop", level=2, mode="stdin",
         title="Dãy tăng liên tiếp dài nhất",
         statement=r'''
Cho dãy gồm `N` số nguyên, mỗi số thuộc đoạn [1, 10^9]. Hãy tìm đoạn con gồm các phần tử **liên tiếp**
tăng nghiêm ngặt (phần tử sau lớn hơn hẳn phần tử đứng trước) dài nhất và in ra độ dài của nó.

**Input:** dòng đầu ghi số `N` (1 ≤ N ≤ 10^5). Dòng sau ghi `N` số nguyên.

**Output:** một số nguyên là độ dài đoạn con liên tiếp tăng nghiêm ngặt dài nhất.
''',
         samples=1,
         starter=r'''
# Đi qua dãy, giữ độ dài đoạn tăng đang kết thúc tại phần tử hiện tại
# và độ dài lớn nhất gặp được
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
dai_nhat = 1
hien_tai = 1              # độ dài đoạn tăng kết thúc tại a[i]
for i in range(1, n):
    if a[i] > a[i - 1]:
        hien_tai += 1     # nối dài đoạn tăng
    else:
        hien_tai = 1      # bắt đầu đoạn mới từ a[i]
    if hien_tai > dai_nhat:
        dai_nhat = hien_tai
print(dai_nhat)
''',
         hints=["Dãy 1 2 2 1: đoạn \"1 2\" tăng (độ dài 2); \"2 2\" không tăng nghiêm ngặt. Đáp án 2.",
                "Duyệt từ trái sang phải, giữ `hien_tai` là độ dài đoạn tăng kết thúc ở phần tử đang xét.",
                "Nếu `a[i] > a[i-1]` thì `hien_tai += 1`, ngược lại đặt lại `hien_tai = 1`. Sau mỗi bước cập nhật `dai_nhat`. Đừng quên N = 1 (đáp án 1)."],
         explain=r'''
Mỗi đoạn tăng liên tiếp hoặc nối dài từ đoạn kết thúc ngay trước, hoặc bắt đầu lại từ một phần tử, nên một
lần duyệt O(N) là đủ; không cần thử mọi đoạn con (O(N²) sẽ quá chậm khi N = 10^5). Hai phần tử bằng nhau
làm đứt đoạn vì đề yêu cầu tăng **nghiêm ngặt**. Lỗi hay gặp là chỉ cập nhật `dai_nhat` khi đoạn bị đứt,
khiến đoạn tăng nằm ở cuối dãy bị bỏ sót; cập nhật ở mỗi bước như lời giải sẽ tránh được.
''',
         tests=[dict(stdin="4\n1 2 2 1\n", stdout="2\n"),
                dict(stdin="1\n5\n", stdout="1\n"),
                dict(stdin="5\n1 2 3 4 5\n", stdout="5\n"),
                dict(stdin="5\n5 4 3 2 1\n", stdout="1\n"),
                dict(stdin="8\n3 1 2 3 1 2 3 4\n", stdout="4\n"),
                dict(stdin="6\n1 1 1 1 1 1\n", stdout="1\n"),
                dict(stdin="7\n1000000000 1 2 3 1000000000 999999999 1000000000\n", stdout="4\n")]),

    dict(id="lr-181", num=181, part="III", topic="loop", level=1, mode="stdin",
         title="Tổng đơn giản",
         statement=r'''
Tính tổng các số nguyên từ 1 đến `n`.

**Input:** một số nguyên `n` (1 ≤ n < 100).

**Output:** tổng 1 + 2 + ... + n.
''',
         samples=1,
         starter=r'''
# Khởi tạo tong = 0, cộng dần i với i chạy từ 1 đến n
''',
         solution=r'''
n = int(input())
tong = 0
for i in range(1, n + 1):
    tong += i
print(tong)
''',
         hints=["Với n = 3: 1 + 2 + 3 = 6.",
                "Mẫu tích lũy: `tong = 0` trước vòng lặp, `tong += i` trong vòng lặp `for i in range(1, n + 1)`, in sau vòng lặp."],
         explain=r'''
`range(1, n + 1)` chạy từ 1 đến **n** (cận phải không được lấy nên phải ghi `n + 1`); quên `+ 1` là lỗi phổ
biến nhất, khi đó tổng thiếu số `n`. Cũng có thể dùng công thức Gauss `n * (n + 1) // 2` hoặc `sum(range(1, n + 1))`.
''',
         tests=[dict(stdin="3\n", stdout="6\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="3\n"),
                dict(stdin="10\n", stdout="55\n"),
                dict(stdin="50\n", stdout="1275\n"),
                dict(stdin="99\n", stdout="4950\n")]),

    dict(id="lr-182", num=182, part="III", topic="loop", level=1, mode="stdin",
         title="Tổng chẵn",
         statement=r'''
Tính tổng các số **chẵn** trong khoảng từ 1 đến `n`.

**Input:** một số nguyên `n` (1 ≤ n ≤ 10000).

**Output:** tổng các số chẵn từ 1 đến `n` (bằng 0 nếu không có số chẵn nào).
''',
         samples=1,
         starter=r'''
# Duyệt các số chẵn 2, 4, 6, ... không vượt quá n và cộng dồn
''',
         solution=r'''
n = int(input())
tong = 0
for i in range(2, n + 1, 2):   # 2, 4, 6, ... <= n
    tong += i
print(tong)
''',
         hints=["Với n = 4: các số chẵn là 2 và 4, tổng 6.",
                "Có thể duyệt mọi `i` từ 1 đến n và cộng khi `i % 2 == 0`, hoặc dùng bước nhảy: `range(2, n + 1, 2)`.",
                "Với n = 1 không có số chẵn nào, vòng lặp không chạy lần nào và tổng vẫn là 0."],
         explain=r'''
`range(2, n + 1, 2)` sinh trực tiếp các số chẵn nên số vòng lặp giảm một nửa so với việc kiểm tra `i % 2`.
Cận `n + 1` đảm bảo `n` được tính khi `n` chẵn. Công thức đóng: có `k = n // 2` số chẵn, tổng là `k * (k + 1)`.
''',
         tests=[dict(stdin="4\n", stdout="6\n"),
                dict(stdin="1\n", stdout="0\n"),
                dict(stdin="2\n", stdout="2\n"),
                dict(stdin="7\n", stdout="12\n"),
                dict(stdin="10\n", stdout="30\n"),
                dict(stdin="10000\n", stdout="25005000\n")]),

    dict(id="lr-183", num=183, part="III", topic="loop", level=1, mode="stdin",
         title="Tổng lẻ",
         statement=r'''
Tính tổng các số **lẻ** trong khoảng từ 1 đến `n`.

**Input:** một số nguyên `n` (1 ≤ n ≤ 10000).

**Output:** tổng các số lẻ từ 1 đến `n`.
''',
         samples=1,
         starter=r'''
# Duyệt các số lẻ 1, 3, 5, ... không vượt quá n và cộng dồn
''',
         solution=r'''
n = int(input())
tong = 0
for i in range(1, n + 1, 2):   # 1, 3, 5, ... <= n
    tong += i
print(tong)
''',
         hints=["Với n = 4: các số lẻ là 1 và 3, tổng 4.",
                "Duyệt bằng `range(1, n + 1, 2)` hoặc duyệt mọi số và chỉ cộng khi `i % 2 == 1`."],
         explain=r'''
Bắt đầu từ 1 với bước 2 cho đúng các số lẻ; cận `n + 1` giúp tính cả `n` khi `n` lẻ. Một tính chất đẹp:
tổng `k` số lẻ đầu tiên bằng `k²`, với `k = (n + 1) // 2`, nên có thể kiểm tra lại kết quả (n = 9 → 25).
''',
         tests=[dict(stdin="4\n", stdout="4\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="1\n"),
                dict(stdin="7\n", stdout="16\n"),
                dict(stdin="9\n", stdout="25\n"),
                dict(stdin="10000\n", stdout="25000000\n")]),

    dict(id="lr-184", num=184, part="III", topic="loop", level=1, mode="stdin",
         title="Nhập cơ bản",
         statement=r'''
Tạo bảng số: in ra bảng gồm `n` hàng, `n` cột, mọi ô đều là số `n`.

**Input:** một số nguyên `n` (1 ≤ n < 100).

**Output:** `n` dòng, mỗi dòng gồm `n` số `n` cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Lặp n lần, mỗi lần in một dòng gồm n số n cách nhau dấu cách
''',
         solution=r'''
n = int(input())
for hang in range(n):
    dong = []
    for cot in range(n):
        dong.append(str(n))
    print(" ".join(dong))
''',
         hints=["Với n = 2 cần in 2 dòng, mỗi dòng \"2 2\".",
                "Dùng hai vòng lặp lồng nhau: vòng ngoài cho các hàng, vòng trong tạo các ô của một hàng.",
                "Ghép các ô bằng `\" \".join(...)` để giữa các số có đúng một dấu cách; cũng có thể dùng `print(*([n] * n))`."],
         explain=r'''
Vòng ngoài chạy `n` lần, mỗi lần in đúng một dòng; vòng trong gom `n` ô của dòng đó. Dùng `join` tránh được
dấu cách thừa ở cuối dòng (cách `print(n, end=" ")` của C cũng in được nhưng để lại dấu cách cuối dòng và
phải nhớ `print()` để xuống dòng). Chú ý phải đổi số sang chuỗi bằng `str(n)` trước khi `join`.
''',
         tests=[dict(stdin="2\n", stdout="2 2\n2 2\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="3\n", stdout="3 3 3\n3 3 3\n3 3 3\n"),
                dict(stdin="5\n", stdout="5 5 5 5 5\n5 5 5 5 5\n5 5 5 5 5\n5 5 5 5 5\n5 5 5 5 5\n"),
                dict(stdin="10\n", stdout="10 10 10 10 10 10 10 10 10 10\n10 10 10 10 10 10 10 10 10 10\n10 10 10 10 10 10 10 10 10 10\n10 10 10 10 10 10 10 10 10 10\n10 10 10 10 10 10 10 10 10 10\n10 10 10 10 10 10 10 10 10 10\n10 10 10 10 10 10 10 10 10 10\n10 10 10 10 10 10 10 10 10 10\n10 10 10 10 10 10 10 10 10 10\n10 10 10 10 10 10 10 10 10 10\n")]),

    dict(id="lr-185", num=185, part="III", topic="loop", level=1, mode="stdin",
         title="Nhập cao siêu",
         statement=r'''
Bảng ký tự đặc biệt: cho hai số `m` và `n`, in ra bảng gồm `m` hàng, `n` cột toàn ký tự `#`.

**Input:** một dòng gồm hai số nguyên `m` và `n` (1 ≤ m, n < 100).

**Output:** `m` dòng, mỗi dòng gồm `n` ký tự `#` viết liền nhau.
''',
         samples=1,
         starter=r'''
# Lặp m lần, mỗi lần in một dòng gồm n ký tự #
''',
         solution=r'''
m, n = map(int, input().split())
for hang in range(m):
    dong = ""
    for cot in range(n):
        dong += "#"
    print(dong)
''',
         hints=["Với \"4 5\": 4 dòng, mỗi dòng \"#####\" (5 ký tự).",
                "Vòng ngoài chạy `m` lần (số hàng), vòng trong nối `n` ký tự `#` vào một chuỗi rồi in.",
                "Chú ý thứ tự trong input: số đầu là số **hàng** `m`, số sau là số **cột** `n`."],
         explain=r'''
Hai vòng lặp lồng nhau: vòng trong dựng một hàng, vòng ngoài lặp lại hàng đó `m` lần. Trong Python có thể
viết gọn `print("#" * n)` vì phép nhân chuỗi lặp lại chuỗi. Lỗi hay gặp là đảo vai trò `m` và `n`
(in `n` hàng `m` cột); ví dụ "4 5" phải ra 4 hàng, 5 cột.
''',
         tests=[dict(stdin="4 5\n", stdout="#####\n#####\n#####\n#####\n"),
                dict(stdin="1 1\n", stdout="#\n"),
                dict(stdin="3 1\n", stdout="#\n#\n#\n"),
                dict(stdin="1 7\n", stdout="#######\n"),
                dict(stdin="6 10\n", stdout="##########\n##########\n##########\n##########\n##########\n##########\n")]),

    dict(id="lr-186", num=186, part="III", topic="loop", level=1, mode="stdin",
         title="Nhập cao thủ",
         statement=r'''
Cho hai số `n`, `m` và một ký tự `c`. In ra bảng gồm `n` **cột** và `m` **hàng**, mọi ô đều là ký tự `c`.

**Input:** một dòng gồm `n`, `m` (1 ≤ n, m < 100) và ký tự `c` (một ký tự khác dấu cách), cách nhau bởi dấu cách.

**Output:** `m` dòng, mỗi dòng gồm `n` ký tự `c` viết liền nhau.
''',
         samples=1,
         starter=r'''
# Tách dòng input thành n, m, c; in m dòng, mỗi dòng n ký tự c
''',
         solution=r'''
phan = input().split()
n = int(phan[0])      # số cột
m = int(phan[1])      # số hàng
c = phan[2]
for hang in range(m):
    dong = ""
    for cot in range(n):
        dong += c
    print(dong)
''',
         hints=["Với \"3 4 !\": n = 3 cột, m = 4 hàng, nên in 4 dòng \"!!!\".",
                "Đọc cả dòng rồi `split()`: hai phần đầu đổi sang `int`, phần thứ ba giữ nguyên là chuỗi một ký tự.",
                "Vòng ngoài chạy `m` lần (hàng), mỗi hàng gồm `n` ký tự `c`."],
         explain=r'''
Bài giống bài 185, khác ở chỗ ký tự được nhập vào và thứ tự là **cột trước, hàng sau**. Ví dụ trong sách
in 3 hàng "!!!!" cho input "3 4 !", tức là coi 3 là số hàng, trái với chính đề ("n cột, m hàng"); ở đây
làm theo đề nên ví dụ đã được sửa thành 4 hàng "!!!". Vì input trộn số và ký tự, cần tách bằng `split()`
rồi chỉ đổi hai phần đầu sang số.
''',
         tests=[dict(stdin="3 4 !\n", stdout="!!!\n!!!\n!!!\n!!!\n"),
                dict(stdin="1 1 a\n", stdout="a\n"),
                dict(stdin="5 2 *\n", stdout="*****\n*****\n"),
                dict(stdin="2 3 #\n", stdout="##\n##\n##\n"),
                dict(stdin="10 1 @\n", stdout="@@@@@@@@@@\n"),
                dict(stdin="1 3 7\n", stdout="7\n7\n7\n")]),
]

PROBLEMS += [
    dict(id="lr-187", num=187, part="III", topic="loop", level=1, mode="stdin",
         title="Xuất cơ bản",
         statement=r'''
In ra các số từ 1 đến `n` trên cùng một dòng, cuối dòng là dấu `!`. Giữa hai số liên tiếp, và giữa số cuối
cùng với dấu `!`, có đúng một dấu cách.

**Input:** một số nguyên `n` (1 ≤ n < 100).

**Output:** một dòng dạng `1 2 ... n !`.
''',
         samples=1,
         starter=r'''
# Nối các số 1..n, mỗi số kèm một dấu cách, rồi thêm "!" ở cuối và in ra
''',
         solution=r'''
n = int(input())
dong = ""
for i in range(1, n + 1):
    dong += str(i) + " "
print(dong + "!")
''',
         hints=["Với n = 5, kết quả là \"1 2 3 4 5 !\": dấu `!` cũng cách số 5 một dấu cách.",
                "Dựng một chuỗi: mỗi vòng lặp nối thêm `str(i) + \" \"`, sau vòng lặp nối `\"!\"`.",
                "Cách khác: `print(*range(1, n + 1), \"!\")` vì `print` tự chèn một dấu cách giữa các đối số."],
         explain=r'''
Mỗi số được nối kèm một dấu cách ở sau, nên sau số `n` cũng có sẵn một dấu cách và chỉ cần thêm `!`.
Cần đổi `i` sang chuỗi bằng `str(i)` trước khi nối, vì Python không cộng được chuỗi với số. Trong C người ta
thường `printf("%d ", i)` trong vòng lặp rồi `printf("!")`; cách dựng chuỗi ở đây cho đúng kết quả đó.
''',
         tests=[dict(stdin="5\n", stdout="1 2 3 4 5 !\n"),
                dict(stdin="1\n", stdout="1 !\n"),
                dict(stdin="2\n", stdout="1 2 !\n"),
                dict(stdin="10\n", stdout="1 2 3 4 5 6 7 8 9 10 !\n"),
                dict(stdin="99\n", stdout="1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 !\n")]),

    dict(id="lr-188", num=188, part="III", topic="loop", level=1, mode="stdin",
         title="Xuất cao siêu",
         statement=r'''
Cho số `n`. In ra bảng gồm `n - 1` hàng, `n - 1` cột, mọi ô đều là số `n - 1`.

**Input:** một số nguyên `n` (2 ≤ n ≤ 100).

**Output:** `n - 1` dòng, mỗi dòng gồm `n - 1` số `n - 1` cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Đặt k = n - 1, in k dòng, mỗi dòng gồm k số k cách nhau dấu cách
''',
         solution=r'''
n = int(input())
k = n - 1
for hang in range(k):
    dong = []
    for cot in range(k):
        dong.append(str(k))
    print(" ".join(dong))
''',
         hints=["Với n = 5: k = 4, in 4 dòng \"4 4 4 4\".",
                "Tính trước `k = n - 1`, sau đó làm giống bài 184 với `k` thay cho `n`."],
         explain=r'''
Đặt `k = n - 1` giúp code gọn và tránh viết `n - 1` nhiều lần (dễ sai). Hai vòng lặp lồng nhau in đúng `k`
dòng, mỗi dòng `k` số; `" ".join` đảm bảo giữa các số có đúng một dấu cách. Với `n = 2` bảng chỉ có một ô là 1.
''',
         tests=[dict(stdin="5\n", stdout="4 4 4 4\n4 4 4 4\n4 4 4 4\n4 4 4 4\n"),
                dict(stdin="2\n", stdout="1\n"),
                dict(stdin="3\n", stdout="2 2\n2 2\n"),
                dict(stdin="4\n", stdout="3 3 3\n3 3 3\n3 3 3\n"),
                dict(stdin="11\n", stdout="10 10 10 10 10 10 10 10 10 10\n10 10 10 10 10 10 10 10 10 10\n10 10 10 10 10 10 10 10 10 10\n10 10 10 10 10 10 10 10 10 10\n10 10 10 10 10 10 10 10 10 10\n10 10 10 10 10 10 10 10 10 10\n10 10 10 10 10 10 10 10 10 10\n10 10 10 10 10 10 10 10 10 10\n10 10 10 10 10 10 10 10 10 10\n10 10 10 10 10 10 10 10 10 10\n")]),

    dict(id="lr-189", num=189, part="III", topic="loop", level=1, mode="stdin",
         title="Xuất cao thủ",
         statement=r'''
Cho hai số `n` và `m`. In ra bảng gồm `n` hàng, `n` cột, mọi ô đều là số `m`.

**Input:** một dòng gồm hai số nguyên `n` và `m` (1 ≤ n ≤ 50, 0 ≤ m ≤ 1000).

**Output:** `n` dòng, mỗi dòng gồm `n` số `m` cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# In n dòng, mỗi dòng gồm n số m cách nhau dấu cách
''',
         solution=r'''
n, m = map(int, input().split())
for hang in range(n):
    dong = []
    for cot in range(n):
        dong.append(str(m))
    print(" ".join(dong))
''',
         hints=["Với \"4 5\": in 4 dòng, mỗi dòng \"5 5 5 5\".",
                "Kích thước bảng do `n` quyết định (cả hàng lẫn cột), còn `m` chỉ là giá trị ghi vào mỗi ô."],
         explain=r'''
Số hàng và số cột đều là `n`; giá trị trong ô là `m`. Lỗi hay gặp là dùng `m` làm số cột (in bảng `n × m`).
Dòng in có thể viết gọn bằng `print(" ".join([str(m)] * n))` hoặc `print(*([m] * n))`.
''',
         tests=[dict(stdin="4 5\n", stdout="5 5 5 5\n5 5 5 5\n5 5 5 5\n5 5 5 5\n"),
                dict(stdin="1 7\n", stdout="7\n"),
                dict(stdin="3 0\n", stdout="0 0 0\n0 0 0\n0 0 0\n"),
                dict(stdin="2 100\n", stdout="100 100\n100 100\n"),
                dict(stdin="5 9\n", stdout="9 9 9 9 9\n9 9 9 9 9\n9 9 9 9 9\n9 9 9 9 9\n9 9 9 9 9\n")]),

    dict(id="lr-190", num=190, part="III", topic="loop", level=1, mode="stdin",
         title="Tổng các số",
         statement=r'''
Nhập `n` số nguyên và in ra tổng của chúng.

**Input:** dòng đầu là số `n` (1 ≤ n ≤ 1000). Dòng tiếp theo gồm `n` số nguyên, mỗi số có giá trị tuyệt đối
không quá 10^9.

**Output:** tổng các số vừa nhập.
''',
         samples=1,
         starter=r'''
# Đọc n, đọc dãy số trên dòng thứ hai rồi cộng dồn bằng vòng lặp
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
tong = 0
for x in a:
    tong += x
print(tong)
''',
         hints=["Với 2 4 5 6: 2 + 4 + 5 + 6 = 17.",
                "Đọc dòng thứ hai bằng `input().split()` và đổi từng phần sang `int`, rồi cộng dồn vào biến `tong` khởi tạo bằng 0."],
         explain=r'''
Mẫu tích lũy: `tong = 0` trước vòng lặp, cộng từng số trong vòng lặp. Có thể dùng `sum(a)` cho gọn.
Tổng có thể lên tới 10^12, vượt kiểu `int` 32 bit của C (cần `long long`); số nguyên của Python không
bị tràn nên không phải lo. Đừng quên số âm: không được bỏ qua chúng khi cộng.
''',
         tests=[dict(stdin="4\n2 4 5 6\n", stdout="17\n"),
                dict(stdin="1\n-5\n", stdout="-5\n"),
                dict(stdin="3\n-1 -2 -3\n", stdout="-6\n"),
                dict(stdin="5\n1000000000 1000000000 1000000000 1000000000 1000000000\n", stdout="5000000000\n"),
                dict(stdin="6\n0 0 0 0 0 7\n", stdout="7\n"),
                dict(stdin="4\n10 -10 25 -5\n", stdout="20\n")]),

    dict(id="lr-191", num=191, part="III", topic="loop", level=1, mode="stdin",
         title="Nhập số khác không",
         statement=r'''
Tổng các số khác 0: nhập một dãy số nguyên, gặp số 0 thì dừng. In ra tổng các số đứng **trước** số 0 đầu tiên
(số 0 và mọi số sau nó không được tính).

**Input:** một dòng gồm các số nguyên cách nhau bởi dấu cách (giá trị tuyệt đối không quá 10^6); dãy luôn
có ít nhất một số 0.

**Output:** tổng các số đứng trước số 0 đầu tiên.
''',
         samples=1,
         starter=r'''
# Duyệt từng số trên dòng; gặp 0 thì dừng vòng lặp (break), ngược lại cộng vào tổng
''',
         solution=r'''
tong = 0
for s in input().split():
    x = int(s)
    if x == 0:
        break             # gặp số 0 thì dừng, bỏ qua phần còn lại
    tong += x
print(tong)
''',
         hints=["Với 1 2 3 4 5 0: các số trước số 0 có tổng 15.",
                "Duyệt lần lượt các số; khi gặp 0 thì thoát vòng lặp bằng `break`.",
                "Đặt kiểm tra `x == 0` **trước** khi cộng, và nhớ rằng có thể có số đứng sau số 0 (không được cộng chúng)."],
         explain=r'''
`break` kết thúc vòng lặp ngay khi gặp số 0, nên các số phía sau không được cộng. Trong C, chương trình
thường đọc từng số bằng `scanf` trong vòng `while` cho tới khi gặp 0; ở Python dòng số được đọc một lần
rồi duyệt bằng `for`. Nếu số đầu tiên đã là 0 thì tổng bằng 0. Dãy có thể chứa số âm, vẫn cộng bình thường.
''',
         tests=[dict(stdin="1 2 3 4 5 0\n", stdout="15\n"),
                dict(stdin="0\n", stdout="0\n"),
                dict(stdin="-5 3 0\n", stdout="-2\n"),
                dict(stdin="7 0 100 200\n", stdout="7\n"),
                dict(stdin="10 -20 30 -40 0\n", stdout="-20\n"),
                dict(stdin="1000000 1000000 1000000 0 5\n", stdout="3000000\n")]),

    dict(id="lr-192", num=192, part="III", topic="loop", level=1, mode="stdin",
         title="Chuỗi kí tự",
         statement=r'''
Một bạn học sinh hay viết một loạt chữ cái vô nghĩa rồi đếm xem mình đã viết bao nhiêu ký tự. Cho chuỗi đó,
kết thúc bằng một dấu chấm `.`; hãy đếm số ký tự đứng trước dấu chấm (không tính dấu chấm).

**Input:** một dòng chứa chuỗi chỉ gồm chữ cái thường, kết thúc bằng dấu `.` (độ dài không quá 1000).

**Output:** số ký tự trước dấu chấm.
''',
         samples=1,
         starter=r'''
# Duyệt từng ký tự, gặp dấu chấm thì dừng, chưa gặp thì tăng bộ đếm
''',
         solution=r'''
s = input()
dem = 0
for ch in s:
    if ch == ".":
        break
    dem += 1
print(dem)
''',
         hints=["\"bancucdz.\" có 8 chữ cái trước dấu chấm.",
                "Duyệt từng ký tự của chuỗi, tăng bộ đếm cho tới khi gặp `.` thì `break`.",
                "Cách ngắn: vị trí của dấu chấm chính là số ký tự đứng trước nó, `s.index(\".\")`. Đừng dùng `len(s)` vì sẽ tính cả dấu chấm."],
         explain=r'''
Vòng lặp dừng ngay ở dấu chấm nên dấu chấm không được đếm. Trong C, chương trình đọc từng ký tự bằng
`getchar`/`scanf("%c")` cho tới khi gặp `.`; ở Python đọc cả dòng rồi duyệt. Dùng `len(s) - 1` cũng đúng nếu
dòng không có ký tự thừa phía sau, nhưng cách dừng ở dấu chấm an toàn hơn. Chuỗi chỉ có dấu chấm cho kết quả 0.
''',
         tests=[dict(stdin="bancucdz.\n", stdout="8\n"),
                dict(stdin=".\n", stdout="0\n"),
                dict(stdin="a.\n", stdout="1\n"),
                dict(stdin="abcdefghijklmnopqrstuvwxyz.\n", stdout="26\n"),
                dict(stdin="zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz.\n", stdout="50\n")]),

    dict(id="lr-193", num=193, part="III", topic="loop", level=1, mode="stdin",
         title="Đếm chuỗi",
         statement=r'''
Cho một chuỗi ký tự bất kỳ kết thúc bằng dấu chấm `.`. Hãy đếm trong phần đứng trước dấu chấm đầu tiên có
bao nhiêu chữ `a`, bao nhiêu chữ `b`, bao nhiêu chữ `c` (chữ thường) và bao nhiêu ký tự còn lại (kể cả dấu
cách, chữ hoa, chữ số...). Dấu chấm kết thúc không được tính.

**Input:** một dòng chứa chuỗi, kết thúc bằng dấu `.` (độ dài không quá 1000).

**Output:** 4 dòng lần lượt là số chữ `a`, số chữ `b`, số chữ `c` và số ký tự còn lại.
''',
         samples=1,
         starter=r'''
# Bốn bộ đếm a, b, c, khác; duyệt từng ký tự tới dấu chấm và tăng bộ đếm phù hợp
''',
         solution=r'''
s = input()
dem_a = dem_b = dem_c = khac = 0
for ch in s:
    if ch == ".":
        break
    if ch == "a":
        dem_a += 1
    elif ch == "b":
        dem_b += 1
    elif ch == "c":
        dem_c += 1
    else:
        khac += 1
print(dem_a)
print(dem_b)
print(dem_c)
print(khac)
''',
         hints=["\"abcdedabcc.\": có 2 chữ a, 2 chữ b, 3 chữ c, còn lại d, e, d là 3 ký tự.",
                "Dùng bốn biến đếm, duyệt từng ký tự và phân loại bằng chuỗi `if / elif / else`.",
                "Dừng ở dấu chấm đầu tiên (`break`) để không đếm dấu chấm vào nhóm \"còn lại\"."],
         explain=r'''
Chuỗi `if / elif / else` bảo đảm mỗi ký tự rơi vào đúng một nhóm, nên tổng bốn số bằng số ký tự trước dấu
chấm. So sánh phân biệt hoa thường: `A` thuộc nhóm còn lại. Có thể dùng `s[:s.index(".")].count("a")` cho
từng chữ, nhưng cách một vòng lặp chỉ duyệt chuỗi một lần. Lỗi hay gặp là đếm cả dấu chấm vào nhóm còn lại.
''',
         tests=[dict(stdin="abcdedabcc.\n", stdout="2\n2\n3\n3\n"),
                dict(stdin=".\n", stdout="0\n0\n0\n0\n"),
                dict(stdin="aaa bbb ccc.\n", stdout="3\n3\n3\n2\n"),
                dict(stdin="ABC abc xyz.\n", stdout="1\n1\n1\n8\n"),
                dict(stdin="cab123!.\n", stdout="1\n1\n1\n4\n"),
                dict(stdin="cccccccccc.\n", stdout="0\n0\n10\n0\n")]),

    dict(id="lr-194", num=194, part="III", topic="loop", level=1, mode="stdin",
         title="Con số",
         statement=r'''
Cho hai số `m` và `n`. In ra các số từ 1 đến `n` chia hết cho `m`, theo thứ tự tăng dần, mỗi số trên một dòng.

**Input:** một dòng gồm hai số nguyên `m` và `n` (0 < m < n < 100).

**Output:** các số trong đoạn [1, n] chia hết cho `m`, mỗi số một dòng.
''',
         samples=1,
         starter=r'''
# Duyệt i từ 1 đến n, in i nếu i chia hết cho m
''',
         solution=r'''
m, n = map(int, input().split())
for i in range(1, n + 1):
    if i % m == 0:
        print(i)
''',
         hints=["Với \"3 8\": các số chia hết cho 3 trong 1..8 là 3 và 6.",
                "Duyệt `i` từ 1 đến `n`, kiểm tra `i % m == 0` thì in ra.",
                "Cách khác: các bội của `m` là `m, 2m, 3m, ...`, nên có thể dùng `range(m, n + 1, m)`."],
         explain=r'''
`i % m == 0` nghĩa là `i` chia hết cho `m`. Vì `m < n` nên luôn có ít nhất một số được in (chính `m`). Dùng
`range(m, n + 1, m)` sinh thẳng các bội và không cần `if`. Chú ý thứ tự input: số đầu là `m` (số chia),
số sau là `n` (cận trên).
''',
         tests=[dict(stdin="3 8\n", stdout="3\n6\n"),
                dict(stdin="1 5\n", stdout="1\n2\n3\n4\n5\n"),
                dict(stdin="7 99\n", stdout="7\n14\n21\n28\n35\n42\n49\n56\n63\n70\n77\n84\n91\n98\n"),
                dict(stdin="50 99\n", stdout="50\n"),
                dict(stdin="10 20\n", stdout="10\n20\n"),
                dict(stdin="98 99\n", stdout="98\n")]),

    dict(id="lr-195", num=195, part="III", topic="loop", level=1, mode="stdin",
         title="Trung bình cộng",
         statement=r'''
Tính trung bình cộng của `n` số nguyên.

**Input:** dòng đầu là số `n` (1 ≤ n < 50). Dòng tiếp theo gồm `n` số nguyên (giá trị tuyệt đối không quá 1000).

**Output:** trung bình cộng, lấy đúng 2 chữ số sau dấu thập phân.
''',
         samples=1,
         starter=r'''
# Cộng dồn các số, chia cho n, in với định dạng 2 chữ số thập phân
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
tong = 0
for x in a:
    tong += x
tb = tong / n
print(f"{tb:.2f}")
''',
         hints=["19, 20, 21 có tổng 60, chia 3 được 20, in ra \"20.00\".",
                "Cộng dồn các số rồi chia cho `n` bằng phép chia thực `/`.",
                "In bằng `f\"{tb:.2f}\"` để luôn có đúng 2 chữ số sau dấu chấm (kể cả khi kết quả là số nguyên)."],
         explain=r'''
Python dùng `/` cho phép chia thực nên `60 / 3` ra `20.0`; trong C phải ép kiểu (`(double)tong / n`) nếu không
sẽ bị chia nguyên. Định dạng `:.2f` làm tròn tới 2 chữ số và luôn in đủ 2 chữ số, như `printf("%.2f")` của
C. In thẳng `print(tb)` sẽ ra `20.0` và bị chấm sai. Dãy có thể có số âm, trung bình âm vẫn in bình thường.
''',
         tests=[dict(stdin="3\n19 20 21\n", stdout="20.00\n"),
                dict(stdin="1\n5\n", stdout="5.00\n"),
                dict(stdin="2\n1 2\n", stdout="1.50\n"),
                dict(stdin="3\n1 1 2\n", stdout="1.33\n"),
                dict(stdin="3\n2 2 1\n", stdout="1.67\n"),
                dict(stdin="4\n-1 -2 -3 -5\n", stdout="-2.75\n"),
                dict(stdin="6\n1000 999 0 -7 13 2\n", stdout="334.50\n")]),

    dict(id="lr-196", num=196, part="III", topic="loop", level=1, mode="stdin",
         title="Những con số kì diệu",
         statement=r'''
Rảnh rỗi, bạn viết ra một số `n` rồi viết tất cả các số từ 1 đến `n`. Hãy làm việc đó bằng chương trình.

**Input:** một số nguyên `n` (1 ≤ n < 100).

**Output:** các số từ 1 đến `n`, mỗi số trên một dòng.
''',
         samples=1,
         starter=r'''
# Dùng vòng for in lần lượt các số từ 1 đến n
''',
         solution=r'''
n = int(input())
for i in range(1, n + 1):
    print(i)
''',
         hints=["Với n = 5 in 5 dòng: 1, 2, 3, 4, 5.",
                "`for i in range(1, n + 1): print(i)`; nhớ cận phải là `n + 1`."],
         explain=r'''
`range(1, n + 1)` cho các số 1, 2, ..., n; mỗi lần `print` tự xuống dòng nên mỗi số nằm trên một dòng.
Viết `range(n)` sẽ in từ 0 đến n - 1, sai cả hai đầu. Có thể in gọn bằng `print(*range(1, n + 1), sep="\n")`.
''',
         tests=[dict(stdin="5\n", stdout="1\n2\n3\n4\n5\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="1\n2\n"),
                dict(stdin="10\n", stdout="1\n2\n3\n4\n5\n6\n7\n8\n9\n10\n"),
                dict(stdin="99\n", stdout="1\n2\n3\n4\n5\n6\n7\n8\n9\n10\n11\n12\n13\n14\n15\n16\n17\n18\n19\n20\n21\n22\n23\n24\n25\n26\n27\n28\n29\n30\n31\n32\n33\n34\n35\n36\n37\n38\n39\n40\n41\n42\n43\n44\n45\n46\n47\n48\n49\n50\n51\n52\n53\n54\n55\n56\n57\n58\n59\n60\n61\n62\n63\n64\n65\n66\n67\n68\n69\n70\n71\n72\n73\n74\n75\n76\n77\n78\n79\n80\n81\n82\n83\n84\n85\n86\n87\n88\n89\n90\n91\n92\n93\n94\n95\n96\n97\n98\n99\n")]),
]

PROBLEMS += [
    dict(id="lr-197", num=197, part="III", topic="loop", level=1, mode="stdin",
         title="So sánh",
         statement=r'''
So sánh các số: nhập `n` số nguyên và in ra số lớn nhất.

**Input:** dòng đầu là số `n` (1 ≤ n < 100). Dòng thứ hai gồm `n` số nguyên (giá trị tuyệt đối không quá 10^9).

**Output:** số lớn nhất trong dãy.
''',
         samples=1,
         starter=r'''
# Gán lon_nhat bằng phần tử đầu tiên, duyệt các số còn lại và cập nhật khi gặp số lớn hơn
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
lon_nhat = a[0]
for x in a:
    if x > lon_nhat:
        lon_nhat = x
print(lon_nhat)
''',
         hints=["Dãy 1 3 5 6 7 có số lớn nhất là 7.",
                "Giữ biến `lon_nhat`; đi qua từng số, nếu số đó lớn hơn `lon_nhat` thì cập nhật.",
                "Khởi tạo `lon_nhat` bằng **phần tử đầu tiên**, không phải 0: nếu mọi số đều âm thì 0 sẽ cho kết quả sai."],
         explain=r'''
Đây là mẫu tìm cực trị: bắt đầu từ một giá trị chắc chắn có trong dãy rồi so sánh dần. Khởi tạo bằng 0 là
lỗi kinh điển, sai khi cả dãy âm (ví dụ -5 -2 -9 phải ra -2). Python có sẵn `max(a)` cho kết quả tương tự;
tự viết vòng lặp giúp hiểu cách hàm này làm việc.
''',
         tests=[dict(stdin="5\n1 3 5 6 7\n", stdout="7\n"),
                dict(stdin="1\n-4\n", stdout="-4\n"),
                dict(stdin="4\n-5 -2 -9 -3\n", stdout="-2\n"),
                dict(stdin="6\n4 9 2 9 1 0\n", stdout="9\n"),
                dict(stdin="3\n1000000 999999 1000001\n", stdout="1000001\n"),
                dict(stdin="5\n8 1 2 3 4\n", stdout="8\n")]),

    dict(id="lr-198", num=198, part="III", topic="loop", level=2, mode="stdin",
         title="Tiêu tiền",
         statement=r'''
Bạn có `n` loại tờ tiền (mỗi loại có không giới hạn số tờ) và phải trả đúng số tiền `m`. Bạn luôn trả theo
quy tắc "tiêu tờ to trước": xét các mệnh giá từ lớn đến nhỏ, với mỗi mệnh giá lấy **nhiều tờ nhất có thể**
mà tổng chưa vượt phần tiền còn phải trả, rồi chuyển sang mệnh giá tiếp theo. Hãy in số tờ dùng cho mỗi loại.

**Input:** dòng đầu gồm hai số nguyên `n`, `m` (1 ≤ n < 100, 1 < m < 1000). Dòng tiếp theo gồm `n` mệnh giá
khác nhau, theo thứ tự **giảm dần**, mỗi mệnh giá nhỏ hơn `m`; mệnh giá cuối cùng luôn là 1.

**Output:** `n` dòng, dòng thứ `i` là số tờ của mệnh giá thứ `i` (theo thứ tự trong input).
''',
         samples=1,
         starter=r'''
# Với từng mệnh giá (từ lớn đến nhỏ): số tờ = phần còn lại // mệnh giá,
# phần còn lại giảm đi tương ứng
''',
         solution=r'''
n, m = map(int, input().split())
menh_gia = list(map(int, input().split()))
con_lai = m
for g in menh_gia:
    so_to = con_lai // g      # lấy nhiều tờ nhất có thể
    print(so_to)
    con_lai -= so_to * g      # hoặc con_lai = con_lai % g
''',
         hints=["Trả 246 bằng 50, 25, 10, 5, 1: lấy 4 tờ 50 (200), còn 46 → 1 tờ 25, còn 21 → 2 tờ 10, còn 1 → 0 tờ 5, 1 tờ 1.",
                "Với mỗi mệnh giá `g`, số tờ là `con_lai // g` và phần còn lại là `con_lai % g`.",
                "Vì mệnh giá cuối là 1 nên sau vòng lặp phần còn lại luôn bằng 0. Nhớ in cả những mệnh giá dùng 0 tờ."],
         explain=r'''
Phép chia nguyên cho biết lấy được nhiều nhất bao nhiêu tờ, phép chia lấy dư cho phần còn phải trả; làm lần
lượt từ mệnh giá lớn đến nhỏ là đúng quy tắc của đề. Sách nói cách này cho "ít tờ nhất"; điều đó đúng với
các bộ mệnh giá quen thuộc như 50, 25, 10, 5, 1, nhưng **không** đúng với mọi bộ: với mệnh giá 4, 3, 1 và
m = 6, cách tham lam cho 4 + 1 + 1 (3 tờ) trong khi 3 + 3 chỉ cần 2 tờ. Vì vậy đề ở đây quy định rõ cách trả
"tiêu tờ to trước" để đáp án là duy nhất. Tìm số tờ ít nhất cho bộ mệnh giá bất kỳ là bài quy hoạch động, khó hơn.
''',
         tests=[dict(stdin="5 246\n50 25 10 5 1\n", stdout="4\n1\n2\n0\n1\n"),
                dict(stdin="1 7\n1\n", stdout="7\n"),
                dict(stdin="3 99\n20 7 1\n", stdout="4\n2\n5\n"),
                dict(stdin="3 6\n4 3 1\n", stdout="1\n0\n2\n"),
                dict(stdin="6 999\n500 200 100 50 2 1\n", stdout="1\n2\n0\n1\n24\n1\n"),
                dict(stdin="4 30\n10 5 2 1\n", stdout="3\n0\n0\n0\n")]),

    dict(id="lr-199", num=199, part="III", topic="loop", level=1, mode="stdin",
         title="In chuỗi",
         statement=r'''
Cho số `n` và một chuỗi ký tự. In chuỗi đó ra `n` lần, mỗi lần trên một dòng.

**Input:** một dòng gồm số nguyên `n` (1 ≤ n < 100), một dấu cách, rồi tới chuỗi cần in (chuỗi kéo dài tới hết
dòng và có thể chứa dấu cách).

**Output:** `n` dòng, mỗi dòng là chuỗi đã cho.
''',
         samples=1,
         starter=r'''
# Tách dòng tại dấu cách đầu tiên: phần trước là n, phần sau là chuỗi; in chuỗi n lần
''',
         solution=r'''
dong = input()
vi_tri = dong.find(" ")           # dấu cách đầu tiên ngăn cách n và chuỗi
n = int(dong[:vi_tri])
s = dong[vi_tri + 1:]
for i in range(n):
    print(s)
''',
         hints=["Với \"5 Coca calo\": n = 5, chuỗi là \"Coca calo\" (có dấu cách bên trong), in 5 dòng.",
                "Không dùng `split()` thường vì nó cắt chuỗi \"Coca calo\" thành hai phần. Hãy tìm vị trí dấu cách **đầu tiên** bằng `find(\" \")`.",
                "Phần trước dấu cách đổi sang `int`, phần sau (cắt bằng lát cắt `dong[vi_tri + 1:]`) giữ nguyên; sau đó lặp `n` lần `print(s)`."],
         explain=r'''
Chuỗi có thể chứa dấu cách nên chỉ được tách ở dấu cách đầu tiên; `dong.split(" ", 1)` (tách tối đa 1 lần)
cũng cho đúng hai phần. Nếu dùng `split()` rồi lấy phần tử thứ hai, chuỗi "Coca calo" sẽ chỉ còn "Coca".
Lát cắt giữ nguyên mọi dấu cách bên trong chuỗi, kể cả khi có hai dấu cách liền nhau.
''',
         tests=[dict(stdin="5 Coca calo\n", stdout="Coca calo\nCoca calo\nCoca calo\nCoca calo\nCoca calo\n"),
                dict(stdin="1 a\n", stdout="a\n"),
                dict(stdin="3 Xin chao ban\n", stdout="Xin chao ban\nXin chao ban\nXin chao ban\n"),
                dict(stdin="2 hello  world\n", stdout="hello  world\nhello  world\n"),
                dict(stdin="4 x\n", stdout="x\nx\nx\nx\n"),
                dict(stdin="12 Python 3!\n", stdout="Python 3!\nPython 3!\nPython 3!\nPython 3!\nPython 3!\nPython 3!\nPython 3!\nPython 3!\nPython 3!\nPython 3!\nPython 3!\nPython 3!\n")]),

    dict(id="lr-200", num=200, part="III", topic="loop", level=1, mode="stdin",
         title="Tính số mũ",
         statement=r'''
Cho số `n`, tính `n` mũ `n` (tích của `n` thừa số `n`).

**Input:** một số nguyên `n` (1 ≤ n < 10).

**Output:** giá trị của n^n.
''',
         samples=2,
         starter=r'''
# Khởi tạo ket_qua = 1 rồi nhân thêm n, lặp n lần
''',
         solution=r'''
n = int(input())
ket_qua = 1
for i in range(n):
    ket_qua *= n
print(ket_qua)
''',
         hints=["2^2 = 4, 3^3 = 3 · 3 · 3 = 27.",
                "Mẫu tích lũy cho phép nhân: khởi tạo `ket_qua = 1` (không phải 0), nhân thêm `n` đúng `n` lần."],
         explain=r'''
Khởi tạo bằng 1 vì 1 là phần tử trung hòa của phép nhân; khởi tạo bằng 0 sẽ luôn ra 0. Vòng lặp chạy `n`
lần nên kết quả là tích của `n` thừa số `n`. Python có sẵn `n ** n`; giá trị lớn nhất 9^9 = 387420489 vẫn
nằm trong kiểu `int` của C.
''',
         tests=[dict(stdin="2\n", stdout="4\n"),
                dict(stdin="3\n", stdout="27\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="5\n", stdout="3125\n"),
                dict(stdin="7\n", stdout="823543\n"),
                dict(stdin="9\n", stdout="387420489\n")]),

    dict(id="lr-201", num=201, part="III", topic="loop", level=1, mode="stdin",
         title="Tập đếm",
         statement=r'''
Tập đếm: in ra các số từ 1 đến `n`, mỗi số trên một dòng.

**Input:** một số tự nhiên `n` (1 ≤ n ≤ 1000).

**Output:** các số 1, 2, ..., n, mỗi số một dòng.
''',
         samples=1,
         starter=r'''
# Dùng vòng lặp in các số từ 1 đến n
''',
         solution=r'''
n = int(input())
i = 1
while i <= n:
    print(i)
    i += 1
''',
         hints=["Với n = 5 in các dòng 1, 2, 3, 4, 5.",
                "Có thể dùng `for i in range(1, n + 1)` hoặc vòng `while` với biến đếm tăng dần.",
                "Nếu dùng `while`, đừng quên `i += 1` trong thân vòng lặp, nếu không chương trình lặp vô hạn."],
         explain=r'''
Lời giải dùng `while` để luyện mẫu "khởi tạo, kiểm tra, cập nhật": `i = 1`, điều kiện `i <= n`, tăng `i`
sau mỗi lần in. Đây đúng là cách vòng `for (i = 1; i <= n; i++)` của C làm việc. Với Python, `for` cùng
`range(1, n + 1)` ngắn hơn và không thể quên bước tăng.
''',
         tests=[dict(stdin="5\n", stdout="1\n2\n3\n4\n5\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="3\n", stdout="1\n2\n3\n"),
                dict(stdin="12\n", stdout="1\n2\n3\n4\n5\n6\n7\n8\n9\n10\n11\n12\n"),
                dict(stdin="100\n", stdout="1\n2\n3\n4\n5\n6\n7\n8\n9\n10\n11\n12\n13\n14\n15\n16\n17\n18\n19\n20\n21\n22\n23\n24\n25\n26\n27\n28\n29\n30\n31\n32\n33\n34\n35\n36\n37\n38\n39\n40\n41\n42\n43\n44\n45\n46\n47\n48\n49\n50\n51\n52\n53\n54\n55\n56\n57\n58\n59\n60\n61\n62\n63\n64\n65\n66\n67\n68\n69\n70\n71\n72\n73\n74\n75\n76\n77\n78\n79\n80\n81\n82\n83\n84\n85\n86\n87\n88\n89\n90\n91\n92\n93\n94\n95\n96\n97\n98\n99\n100\n")]),

    dict(id="lr-202", num=202, part="III", topic="loop", level=1, mode="stdin",
         title="Tổng phân số Ai Cập",
         statement=r'''
Cho số tự nhiên `n`, tính tổng S = 1 + 1/2 + 1/3 + ... + 1/n.

**Input:** một số nguyên `n` (1 ≤ n ≤ 100000).

**Output:** giá trị S, lấy đúng 3 chữ số sau dấu thập phân.
''',
         samples=1,
         starter=r'''
# Cộng dồn 1 / i với i chạy từ 1 đến n, in kết quả với 3 chữ số thập phân
''',
         solution=r'''
n = int(input())
s = 0
for i in range(1, n + 1):
    s += 1 / i
print(f"{s:.3f}")
''',
         hints=["Với n = 2: S = 1 + 1/2 = 1.5, in ra \"1.500\".",
                "Cộng dồn `1 / i` trong vòng lặp `for i in range(1, n + 1)`.",
                "In bằng `f\"{s:.3f}\"` để có đúng 3 chữ số sau dấu chấm."],
         explain=r'''
Trong Python `1 / i` là phép chia thực nên cho đúng phân số; trong C phải viết `1.0 / i`, nếu viết `1 / i`
thì mọi số hạng từ 1/2 trở đi đều bằng 0 do chia nguyên, đây là lỗi kinh điển của bài này. Định dạng `:.3f`
làm tròn tới 3 chữ số. Tổng này tăng rất chậm (khoảng `ln n + 0.577`), nên với n = 100000 S chỉ khoảng 12.09.
Ví dụ trong sách in "1. 500" là lỗi dàn trang, kết quả đúng là "1.500".
''',
         tests=[dict(stdin="2\n", stdout="1.500\n"),
                dict(stdin="1\n", stdout="1.000\n"),
                dict(stdin="3\n", stdout="1.833\n"),
                dict(stdin="10\n", stdout="2.929\n"),
                dict(stdin="100\n", stdout="5.187\n"),
                dict(stdin="100000\n", stdout="12.090\n")]),

    dict(id="lr-203", num=203, part="III", topic="while", level=1, mode="stdin",
         title="69 and stop",
         statement=r'''
Đọc vào một dãy số, mỗi số trên một dòng (0 < số < 100), và in lại các số đó theo thứ tự, mỗi số một dòng.
Ngừng in khi gặp số 69: số 69 và mọi số sau nó không được in. Nếu không có số 69 thì in hết.

**Input:** nhiều dòng, mỗi dòng một số nguyên; đọc tới khi gặp 69 hoặc hết dữ liệu.

**Output:** các số đứng trước số 69 đầu tiên, mỗi số một dòng (không in gì nếu số đầu tiên là 69).
''',
         samples=1,
         starter=r'''
# import sys rồi duyệt for line in sys.stdin; gặp 69 thì break, ngược lại in số đó
''',
         solution=r'''
import sys

for line in sys.stdin:
    line = line.strip()
    if line == "":            # bỏ qua dòng trống (nếu có)
        continue
    x = int(line)
    if x == 69:
        break
    print(x)
''',
         hints=["Dãy 2, 54, 65, 12, 69, 12, 21, 69, 73: in 2, 54, 65, 12 rồi dừng ở số 69 đầu tiên.",
                "Không biết trước có bao nhiêu dòng, nên đọc tới hết dữ liệu bằng `for line in sys.stdin:` (cần `import sys`).",
                "Kiểm tra `x == 69` **trước** khi in, gặp thì `break`; nhờ vậy 69 không bị in và các số sau bị bỏ qua."],
         explain=r'''
`for line in sys.stdin` đọc từng dòng cho tới hết dữ liệu nên chương trình vẫn đúng khi dãy không có số 69
(dùng `input()` trong `while True` sẽ gặp `EOFError` lúc hết dòng). Thứ tự "kiểm tra rồi mới in" bảo đảm
số 69 không xuất hiện trong output. `strip()` bỏ ký tự xuống dòng trước khi đổi sang số. Đây là bài kinh
điển "Life, the Universe, and Everything" (gốc dùng số 42) trên các trang luyện thuật toán.
''',
         tests=[dict(stdin="2\n54\n65\n12\n69\n12\n21\n69\n73\n", stdout="2\n54\n65\n12\n"),
                dict(stdin="69\n1\n", stdout=""),
                dict(stdin="1\n2\n3\n", stdout="1\n2\n3\n"),
                dict(stdin="96\n6\n9\n69\n", stdout="96\n6\n9\n"),
                dict(stdin="68\n70\n69\n69\n", stdout="68\n70\n"),
                dict(stdin="99\n", stdout="99\n")]),

    dict(id="lr-204", num=204, part="III", topic="loop", level=1, mode="stdin",
         title="No more minus here!",
         statement=r'''
Cho `n` số nguyên a1, a2, ..., an. Tính tổng các số xuất hiện **trước** số âm đầu tiên (số âm đó và các số
sau nó không được tính). Nếu dãy không có số âm thì tính tổng cả dãy.

**Input:** dòng đầu là `n` (0 < n < 1000). Dòng tiếp theo gồm `n` số nguyên (-100 < ai < 100).

**Output:** tổng tìm được.
''',
         samples=1,
         starter=r'''
# Duyệt dãy, gặp số âm thì dừng (break), chưa gặp thì cộng dồn
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
tong = 0
for x in a:
    if x < 0:
        break
    tong += x
print(tong)
''',
         hints=["Dãy 10 12 0 1 -7 6 5 20 11: số âm đầu tiên là -7, tổng các số trước nó là 10 + 12 + 0 + 1 = 23.",
                "Duyệt từ đầu dãy, cộng dồn; gặp số âm thì `break`.",
                "Chú ý số 0 không phải số âm (điều kiện là `x < 0`), và nếu số đầu tiên đã âm thì đáp án là 0."],
         explain=r'''
Vòng lặp dừng ngay ở số âm đầu tiên nên chỉ các số đứng trước được cộng; nếu không có số âm, vòng lặp chạy
hết và ta được tổng cả dãy. Lỗi hay gặp là dùng `x <= 0` (dừng nhầm ở số 0) hoặc bỏ qua số âm rồi cộng tiếp
các số phía sau (đó là "tổng các số không âm", một bài khác).
''',
         tests=[dict(stdin="9\n10 12 0 1 -7 6 5 20 11\n", stdout="23\n"),
                dict(stdin="3\n-1 5 6\n", stdout="0\n"),
                dict(stdin="4\n1 2 3 4\n", stdout="10\n"),
                dict(stdin="5\n0 0 -1 50 50\n", stdout="0\n"),
                dict(stdin="6\n99 99 99 99 99 -99\n", stdout="495\n"),
                dict(stdin="1\n7\n", stdout="7\n")]),

    dict(id="lr-205", num=205, part="III", topic="loop", level=1, mode="stdin",
         title="Tính giai thừa",
         statement=r'''
Tính giai thừa của một số: n! = 1 · 2 · 3 · ... · n.

**Input:** một số tự nhiên `n` (0 < n ≤ 15).

**Output:** giá trị của n!.
''',
         samples=1,
         starter=r'''
# Khởi tạo gt = 1, nhân lần lượt với 1, 2, ..., n
''',
         solution=r'''
n = int(input())
gt = 1
for i in range(1, n + 1):
    gt *= i
print(gt)
''',
         hints=["3! = 1 · 2 · 3 = 6.",
                "Mẫu tích lũy với phép nhân: `gt = 1` trước vòng lặp, `gt *= i` với `i` từ 1 đến n."],
         explain=r'''
Khởi tạo bằng 1 vì nhân với 1 không đổi giá trị. 15! = 1307674368000 vượt quá kiểu `int` 32 bit, nên trong
C phải dùng `long long`; từ 13! trở đi `int` đã tràn. Số nguyên Python không giới hạn nên không cần lo.
Thư viện `math` cũng có sẵn `math.factorial(n)`.
''',
         tests=[dict(stdin="3\n", stdout="6\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="2\n"),
                dict(stdin="10\n", stdout="3628800\n"),
                dict(stdin="13\n", stdout="6227020800\n"),
                dict(stdin="15\n", stdout="1307674368000\n")]),

    dict(id="lr-206", num=206, part="III", topic="loop", level=2, mode="stdin",
         title="Đếm tiền",
         statement=r'''
Bạn làm thêm ở cửa hàng tạp hóa; khách chỉ bo tiền nếu bạn nói đúng **số cách** trả chính xác số tiền `N`
bằng các tờ 1, 2 và 5 đồng (mỗi loại dùng bao nhiêu tờ cũng được, có thể không dùng). Hai cách khác nhau
nếu số tờ của ít nhất một loại khác nhau. Hãy đếm số cách.

**Input:** một số nguyên `N` (1 ≤ N < 1000).

**Output:** số cách trả tiền.

Ví dụ với `N = 5` có 4 cách (số tờ 1 – 2 – 5 đồng): 5-0-0, 3-1-0, 1-2-0, 0-0-1.
''',
         samples=1,
         starter=r'''
# Thử số tờ 5 đồng z và số tờ 2 đồng y; phần còn lại trả bằng tờ 1 đồng (luôn được)
''',
         solution=r'''
n = int(input())
dem = 0
for z in range(n // 5 + 1):               # số tờ 5 đồng
    con_lai = n - 5 * z
    for y in range(con_lai // 2 + 1):     # số tờ 2 đồng
        dem += 1                          # phần còn lại trả bằng tờ 1 đồng
print(dem)
''',
         hints=["Với N = 5: 5 tờ 1 đồng; 3 tờ 1 + 1 tờ 2; 1 tờ 1 + 2 tờ 2; 1 tờ 5. Có 4 cách.",
                "Một cách trả được xác định bởi số tờ 5 đồng `z` và số tờ 2 đồng `y`; số tờ 1 đồng là phần còn lại `N - 5z - 2y` (phải không âm).",
                "Duyệt `z` từ 0 đến `N // 5`, với mỗi `z` duyệt `y` từ 0 đến `(N - 5z) // 2` và đếm. Không cần vòng lặp thứ ba cho tờ 1 đồng."],
         explain=r'''
Khi đã chọn số tờ 5 và 2 đồng mà tổng không vượt `N`, số tờ 1 đồng được xác định duy nhất, nên đếm cặp
`(z, y)` là đủ. Hai vòng lặp chạy khoảng `N²/20` lần, rất nhanh với N < 1000; ba vòng lặp lồng nhau thử cả
số tờ 1 đồng cũng đúng nhưng chậm hơn nhiều. Có thể bỏ luôn vòng trong: với mỗi `z` có `(N - 5z) // 2 + 1`
cách chọn `y`, nên chỉ cần cộng các giá trị đó.
''',
         tests=[dict(stdin="5\n", stdout="4\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="2\n"),
                dict(stdin="10\n", stdout="10\n"),
                dict(stdin="100\n", stdout="541\n"),
                dict(stdin="999\n", stdout="50300\n")]),
]

PROBLEMS += [
    dict(id="lr-207", num=207, part="III", topic="loop", level=1, mode="stdin",
         title="Nói lắp",
         statement=r'''
Robot Nortrom bị trục trặc âm thanh nên nói lắp: mỗi khi định nói một xâu `s`, nó nói xâu đó `n` lần. Hãy in
ra những lời Nortrom nói.

**Input:** dòng đầu ghi số `n` (1 ≤ n ≤ 1000). Dòng thứ hai ghi xâu `s` (có thể chứa dấu cách, độ dài không quá 100).

**Output:** `n` dòng, mỗi dòng là xâu `s`.
''',
         samples=1,
         starter=r'''
# Đọc n và cả dòng s, in s ra n lần
''',
         solution=r'''
n = int(input())
s = input()
for i in range(n):
    print(s)
''',
         hints=["Với n = 3 và s = \"silence\", in ba dòng \"silence\".",
                "Đọc `s` bằng `input()` nguyên dòng (không `split()`), rồi lặp `n` lần `print(s)`."],
         explain=r'''
Đọc cả dòng bằng `input()` giữ nguyên mọi dấu cách bên trong xâu; nếu `split()` thì xâu có nhiều từ sẽ bị
cắt mất. Vòng `for i in range(n)` chạy đúng `n` lần, biến `i` không được dùng tới nên có thể đặt tên `_`.
Trong C, đọc một dòng có dấu cách cần `fgets` hoặc `scanf(" %[^\n]")`, phức tạp hơn nhiều so với Python.
''',
         tests=[dict(stdin="3\nsilence\n", stdout="silence\nsilence\nsilence\n"),
                dict(stdin="1\nhello world\n", stdout="hello world\n"),
                dict(stdin="4\nA\n", stdout="A\nA\nA\nA\n"),
                dict(stdin="2\nxin chao  cac ban\n", stdout="xin chao  cac ban\nxin chao  cac ban\n"),
                dict(stdin="5\n123\n", stdout="123\n123\n123\n123\n123\n")]),

    dict(id="lr-208", num=208, part="III", topic="loop", level=2, mode="stdin",
         title="Nhanh mắt nhanh mồm",
         statement=r'''
Cho dãy `n` số nguyên a1, a2, ..., an. Hãy tìm cặp chỉ số `i < j` sao cho tích `ai · aj` lớn nhất. Nếu có
nhiều cặp cùng cho tích lớn nhất, in cặp nhỏ nhất theo thứ tự từ điển (`i` nhỏ nhất; nếu bằng nhau thì `j`
nhỏ nhất).

**Input:** dòng đầu ghi số `n` (2 ≤ n < 100). Dòng tiếp theo ghi `n` số nguyên (-100 < ai < 100). Chỉ số
đánh từ 1.

**Output:** hai số `i` và `j` cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Thử mọi cặp i < j bằng hai vòng lặp lồng nhau,
# chỉ cập nhật khi gặp tích lớn hơn hẳn tích tốt nhất hiện có
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
tot_nhat = None
bi, bj = 0, 0
for i in range(n):
    for j in range(i + 1, n):
        tich = a[i] * a[j]
        if tot_nhat is None or tich > tot_nhat:   # chỉ dấu > để giữ cặp đến trước
            tot_nhat = tich
            bi, bj = i, j
print(bi + 1, bj + 1)        # chỉ số trong đề đánh từ 1
''',
         hints=["Dãy 1 2 3 4 5 6: tích lớn nhất là 5 · 6 = 30 ở vị trí 5 và 6.",
                "Thử mọi cặp `i < j` bằng hai vòng lặp lồng nhau (`j` chạy từ `i + 1`). Với n < 100 chỉ có khoảng 5000 cặp.",
                "Duyệt `i` tăng dần rồi `j` tăng dần chính là thứ tự từ điển, nên chỉ cập nhật khi tích **lớn hơn hẳn** (`>`), không dùng `>=`.",
                "Đừng nghĩ chỉ cần hai số lớn nhất: hai số âm nhỏ nhất (như -9 và -8) có thể cho tích lớn hơn. Nhớ in chỉ số cộng 1."],
         explain=r'''
Hai vòng lặp lồng nhau xét đủ mọi cặp nên không bỏ sót trường hợp hai số âm cho tích dương lớn. Vì các cặp
được xét theo đúng thứ tự từ điển, dùng `>` sẽ giữ lại cặp gặp đầu tiên trong số các cặp cùng tích lớn nhất,
đúng yêu cầu của đề; dùng `>=` sẽ ra cặp cuối cùng. Khởi tạo `tot_nhat` bằng 0 là sai khi mọi tích đều âm
(ví dụ dãy -5 3). Chỉ số Python bắt đầu từ 0 nên khi in phải cộng 1.
''',
         tests=[dict(stdin="6\n1 2 3 4 5 6\n", stdout="5 6\n"),
                dict(stdin="2\n-5 3\n", stdout="1 2\n"),
                dict(stdin="4\n-9 -8 1 2\n", stdout="1 2\n"),
                dict(stdin="5\n3 3 3 3 3\n", stdout="1 2\n"),
                dict(stdin="5\n0 -1 0 -2 0\n", stdout="2 4\n"),
                dict(stdin="6\n2 -3 5 -7 5 1\n", stdout="3 5\n"),
                dict(stdin="4\n-1 1 -1 1\n", stdout="1 3\n"),
                dict(stdin="4\n-5 2 3 -4\n", stdout="1 4\n")]),

    dict(id="lr-209", num=209, part="III", topic="loop", level=2, mode="stdin",
         title="Keep moving forward",
         statement=r'''
Hiệp sĩ Davion lần lượt đi qua `n` thành phố, đánh số từ 1 đến `n`, ban đầu chưa có quân. Ở thành phố thứ
`i`, quân số thay đổi một lượng `ai`: thành phố chưa bị chiếm cho thêm quân (`ai > 0`), thành phố bị giặc
chiếm làm hao quân (`ai < 0`). Davion dừng ngay khi quân số **nhỏ hơn 0**, hoặc khi đã đi hết `n` thành phố.

**Input:** dòng đầu ghi số `n` (1 ≤ n < 10000). Dòng tiếp theo ghi `n` số nguyên a1, ..., an (-1000 < ai < 1000).

**Output:** nếu đi hết `n` thành phố, in `VICTORY`; nếu không, in `DEFEATED AT CITY M` với `M` là số thứ tự
thành phố nơi Davion phải dừng.
''',
         samples=2,
         starter=r'''
# Cộng dồn quân số qua từng thành phố; khi quân số < 0 thì in DEFEATED AT CITY i và dừng
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
quan = 0
thua_tai = 0                 # 0 nghĩa là chưa thua
for i in range(n):
    quan += a[i]
    if quan < 0:
        thua_tai = i + 1     # thành phố đánh số từ 1
        break
if thua_tai == 0:
    print("VICTORY")
else:
    print("DEFEATED AT CITY", thua_tai)
''',
         hints=["Ví dụ 2: quân số sau từng thành phố là 2, 1, -2. Tới thành phố 3 quân số âm nên in \"DEFEATED AT CITY 3\".",
                "Cộng dồn `quan += a[i]` và kiểm tra `quan < 0` ngay sau mỗi thành phố.",
                "Ghi lại thành phố thua rồi `break`; sau vòng lặp mới quyết định in `VICTORY` hay thông báo thua. Quân số đúng bằng 0 vẫn đi tiếp."],
         explain=r'''
Quân số sau thành phố `i` là tổng tiền tố `a1 + ... + ai`, nên chỉ cần cộng dồn và dừng ở lần đầu tổng âm.
Điều kiện là `< 0` đúng như đề: quân số bằng 0 chưa phải thua. Cách dùng biến cờ `thua_tai` (hoặc cấu trúc
`for ... else` của Python) tách việc tìm kiếm khỏi việc in kết quả. Lỗi hay gặp là in chỉ số bắt đầu từ 0,
hoặc cộng hết cả dãy rồi mới kiểm tra (khi đó tổng cuối có thể dương dù giữa đường đã âm).
''',
         tests=[dict(stdin="4\n5 2 -3 6\n", stdout="VICTORY\n"),
                dict(stdin="5\n2 -1 -3 6 -5\n", stdout="DEFEATED AT CITY 3\n"),
                dict(stdin="1\n-1\n", stdout="DEFEATED AT CITY 1\n"),
                dict(stdin="3\n0 0 0\n", stdout="VICTORY\n"),
                dict(stdin="4\n5 -5 0 -1\n", stdout="DEFEATED AT CITY 4\n"),
                dict(stdin="6\n999 -999 3 -2 -1 -1\n", stdout="DEFEATED AT CITY 6\n"),
                dict(stdin="5\n-3 100 100 100 100\n", stdout="DEFEATED AT CITY 1\n")]),

    dict(id="lr-210", num=210, part="III", topic="loop", level=2, mode="stdin",
         title="Những tia sáng",
         statement=r'''
Xứ Eyrie được biểu diễn bằng một dãy ký tự chỉ gồm `D` (tối) và `L` (sáng). Một nhóm ký tự `D` liên tiếp
(không mở rộng thêm được) là một **vùng tối**, diện tích của nó là số ký tự `D` trong nhóm. Hoàng tử
Dragonus chỉ đủ phép thuật để đem ánh sáng tới **tối đa 2 vùng tối**. Hãy cho biết tổng diện tích lớn nhất
mà anh có thể làm sáng.

**Input:** một dòng chứa dãy ký tự `D`/`L`, độ dài không quá 100000.

**Output:** tổng diện tích lớn nhất của tối đa 2 vùng tối (bằng 0 nếu không có vùng tối nào).

Ở ví dụ đầu, các vùng tối có diện tích 1, 1, 2, 2; chọn hai vùng diện tích 2 được 4.
''',
         samples=2,
         starter=r'''
# Đếm độ dài từng nhóm D liên tiếp, giữ hai độ dài lớn nhất, in tổng của chúng
''',
         solution=r'''
s = input().strip()
lon1 = 0                  # vùng tối lớn nhất
lon2 = 0                  # vùng tối lớn thứ hai
dem = 0                   # độ dài nhóm D đang đếm
for ch in s + "L":        # thêm một 'L' để chốt nhóm D ở cuối dãy
    if ch == "D":
        dem += 1
    else:
        if dem > lon1:
            lon2 = lon1
            lon1 = dem
        elif dem > lon2:
            lon2 = dem
        dem = 0
print(lon1 + lon2)
''',
         hints=["LDLDLLDDLLLDDL có các vùng tối dài 1, 1, 2, 2 nên đáp án 2 + 2 = 4. LLDDDDDLLLL chỉ có một vùng dài 5, đáp án 5.",
                "Duyệt dãy, đếm độ dài nhóm `D` hiện tại; khi gặp `L` thì nhóm vừa kết thúc, đem so với hai giá trị lớn nhất.",
                "Giữ `lon1 >= lon2`: nếu nhóm mới lớn hơn `lon1` thì `lon1` cũ lùi xuống thành `lon2`. Đừng quên nhóm `D` nằm ở cuối dãy (mẹo: duyệt `s + \"L\"`)."],
         explain=r'''
Mỗi vùng tối được chốt đúng một lần khi gặp ký tự `L` ngay sau nó; ký tự `L` thêm vào cuối bảo đảm vùng tối
ở cuối dãy cũng được chốt. Hai biến `lon1`, `lon2` lưu hai diện tích lớn nhất nên chỉ cần một lần duyệt
O(n), không cần lưu và sắp xếp mọi vùng. Khi chỉ có một vùng, `lon2` vẫn là 0 và đáp án bằng diện tích vùng
đó; không có vùng nào thì đáp án 0. Lỗi hay gặp là quên cập nhật `lon2` khi `lon1` bị thay.
''',
         tests=[dict(stdin="LDLDLLDDLLLDDL\n", stdout="4\n"),
                dict(stdin="LLDDDDDLLLL\n", stdout="5\n"),
                dict(stdin="LLLL\n", stdout="0\n"),
                dict(stdin="D\n", stdout="1\n"),
                dict(stdin="DDDLDDLDDDD\n", stdout="7\n"),
                dict(stdin="DLDLDLD\n", stdout="2\n"),
                dict(stdin="DDDDDDDDDDLDDDDDDDDDDDDLLLDDDDDDDDDDDDDDDLDLLLLDDDDDDDDDDDDDDDDDDDDLDD\n", stdout="35\n")]),

    dict(id="lr-211", num=211, part="III", topic="list", level=2, mode="stdin",
         title="Mũi tên trúng đích",
         statement=r'''
Bảng bắn cung của Lyralei là một bảng chữ nhật `n × m` gồm các chữ cái Latinh thường. Một **mục tiêu** là
hình chữ thập (dấu `+`) gồm một ô và bốn ô kề cạnh nó (trên, dưới, trái, phải), cả năm ô cùng một chữ cái;
chữ cái đó đại diện cho mục tiêu. Các mục tiêu có thể dùng chung ô với nhau. Hãy thống kê số mục tiêu theo
từng chữ cái.

**Input:** dòng đầu gồm hai số `n` và `m` (0 < n, m < 100). `n` dòng tiếp theo, mỗi dòng gồm `m` chữ cái thường.

**Output:** với mỗi chữ cái có ít nhất một mục tiêu, in một dòng gồm chữ cái đó và số mục tiêu của nó, cách
nhau một dấu cách; các chữ cái in theo thứ tự từ điển. Nếu không có mục tiêu nào thì không in gì.
''',
         samples=3,
         starter=r'''
# Với mỗi ô không nằm ở viền, kiểm tra 4 ô kề có cùng chữ với nó không;
# đếm theo chữ cái rồi in các chữ có số đếm > 0 theo thứ tự a..z
''',
         solution=r'''
n, m = map(int, input().split())
bang = []
for i in range(n):
    bang.append(input().strip())

dem = [0] * 26                       # dem[k]: số mục tiêu của chữ cái thứ k
for i in range(1, n - 1):            # tâm chữ thập không thể nằm ở viền
    for j in range(1, m - 1):
        ch = bang[i][j]
        if (bang[i - 1][j] == ch and bang[i + 1][j] == ch
                and bang[i][j - 1] == ch and bang[i][j + 1] == ch):
            dem[ord(ch) - ord("a")] += 1

for k in range(26):
    if dem[k] > 0:
        print(chr(k + ord("a")), dem[k])
''',
         hints=["Ví dụ 2 (dad / aaa / aaa / dad): ô (1, 1) và ô (2, 1) đều là tâm của một chữ thập chữ `a`, hai chữ thập dùng chung ô, nên in \"a 2\".",
                "Mỗi mục tiêu ứng với đúng một ô **tâm**. Hãy duyệt mọi ô có thể làm tâm và kiểm tra 4 ô kề cạnh.",
                "Ô tâm phải có đủ 4 ô kề nên `i` chạy từ 1 đến n - 2 và `j` từ 1 đến m - 2 (tránh truy cập ra ngoài bảng).",
                "Đếm bằng list 26 phần tử với chỉ số `ord(ch) - ord(\"a\")`; duyệt chỉ số từ 0 đến 25 là đã đúng thứ tự từ điển."],
         explain=r'''
Một chữ thập được xác định hoàn toàn bởi ô tâm, nên đếm số ô tâm hợp lệ là đếm đúng số mục tiêu, kể cả khi
các chữ thập chồng lên nhau. Giới hạn vòng lặp từ 1 đến n - 2 (và m - 2) vừa loại các ô viền vừa tránh lỗi
chỉ số; nếu bảng có ít hơn 3 hàng hoặc 3 cột thì không có mục tiêu nào. Mảng đếm 26 phần tử tự cho thứ tự
từ điển khi in; cũng có thể dùng dict rồi `sorted` các khóa. Lỗi hay gặp là quên rằng chỉ số `-1` trong
Python không báo lỗi mà lấy phần tử cuối, khiến ô viền bị đếm sai.
''',
         tests=[dict(stdin="3 3\ndad\naaa\ndad\n", stdout="a 1\n"),
                dict(stdin="4 3\ndad\naaa\naaa\ndad\n", stdout="a 2\n"),
                dict(stdin="5 5\nabacd\nbbbed\nabeee\nbbbef\nfbeze\n", stdout="b 2\ne 1\n"),
                dict(stdin="1 1\na\n", stdout=""),
                dict(stdin="3 5\nzzzzz\nzzzzz\nzzzzz\n", stdout="z 3\n"),
                dict(stdin="4 7\nqzqqqcq\nzzzqccc\nqzqqqcq\nqqqqqqq\n", stdout="c 1\nq 1\nz 1\n"),
                dict(stdin="2 4\naaaa\naaaa\n", stdout="")]),

    dict(id="lr-212", num=212, part="III", topic="loop", level=2, mode="stdin",
         title="Tính dân số",
         statement=r'''
Dân số hiện tại của một nước là `n`, mỗi năm dân số tăng thêm `m`% so với năm trước. Tính dân số của nước
đó sau `k` năm, làm tròn tới số nguyên gần nhất (phần lẻ từ 0.5 trở lên thì làm tròn lên). Chỉ làm tròn
kết quả cuối cùng.

**Input:** một dòng gồm số tự nhiên `n` (0 < n < 10000), số thực `m` (0 < m < 100) và số tự nhiên `k` (0 < k < 100).

**Output:** dân số sau `k` năm (một số nguyên).
''',
         samples=1,
         starter=r'''
# Lặp k lần: dân số mới = dân số cũ * (1 + m / 100); cuối cùng làm tròn rồi in
''',
         solution=r'''
phan = input().split()
dan_so = int(phan[0])
m = float(phan[1])
k = int(phan[2])
for nam in range(k):
    dan_so = dan_so * (1 + m / 100)   # mỗi năm tăng m%
print(int(dan_so + 0.5))              # làm tròn tới số nguyên gần nhất
''',
         hints=["1000 người, tăng 1% trong 1 năm: 1000 · 1.01 = 1010.",
                "Tăng `m`% nghĩa là nhân với `1 + m / 100`. Lặp `k` năm thì nhân `k` lần (hoặc dùng `(1 + m / 100) ** k`).",
                "Chú ý `m` là số thực nên đọc bằng `float`. Làm tròn ở cuối bằng `int(x + 0.5)`; tránh `round()` vì Python làm tròn kiểu \"về số chẵn\" khi phần lẻ đúng bằng 0.5."],
         explain=r'''
Dân số tăng theo lãi kép: sau `k` năm là `n · (1 + m/100)^k`, vòng lặp nhân dần đúng công thức này. Chỉ làm
tròn kết quả cuối; làm tròn sau từng năm sẽ cho số khác. `int(x + 0.5)` làm tròn "nửa lên" cho số dương,
trùng cách làm tròn thông thường; còn `round(2.5)` của Python cho 2. Các ca thử tránh những giá trị có phần
lẻ quá gần 0.5, vì khi đó sai số rất nhỏ của số thực có thể làm hai cách tính khác nhau cho kết quả lệch 1.
Với `m`, `k` lớn kết quả có thể rất lớn (cỡ 10^33), lúc đó số thực không còn chính xác tới hàng đơn vị.
''',
         tests=[dict(stdin="1000 1 1\n", stdout="1010\n"),
                dict(stdin="5000 2.5 10\n", stdout="6400\n"),
                dict(stdin="1 50 10\n", stdout="58\n"),
                dict(stdin="9999 0.5 99\n", stdout="16383\n"),
                dict(stdin="2 99.9 20\n", stdout="2076280\n"),
                dict(stdin="123 7.25 13\n", stdout="306\n"),
                dict(stdin="5 12.5 40\n", stdout="556\n"),
                dict(stdin="100 10 3\n", stdout="133\n")]),

    dict(id="lr-213", num=213, part="III", topic="loop", level=1, mode="stdin",
         title="Tính mũ",
         statement=r'''
Tính `x` mũ `n`.

**Input:** một dòng gồm hai số nguyên `x` và `n` (x ≥ 1, 0 ≤ n ≤ 64), bảo đảm x^n < 2^64.

**Output:** giá trị của x^n (viết đầy đủ mọi chữ số).
''',
         samples=1,
         starter=r'''
# Khởi tạo ket_qua = 1, nhân thêm x đúng n lần
''',
         solution=r'''
x, n = map(int, input().split())
ket_qua = 1
for i in range(n):
    ket_qua *= x
print(ket_qua)
''',
         hints=["2^5 = 2 · 2 · 2 · 2 · 2 = 32.",
                "Khởi tạo `ket_qua = 1` rồi nhân với `x` đúng `n` lần; khi `n = 0` vòng lặp không chạy và kết quả là 1.",
                "Kết quả có thể tới gần 2^64 ≈ 1.8 · 10^19. Đừng dùng số thực (`math.pow` hay `x ** n` với `x` là `float`) vì sẽ mất chữ số cuối."],
         explain=r'''
Vòng lặp nhân dồn cho đúng lũy thừa và trường hợp `n = 0` tự nhiên ra 1. Số nguyên Python không giới hạn
nên giá trị cỡ 10^19 vẫn chính xác; trong C phải dùng `unsigned long long` và in bằng `%llu`, vì ngay cả
`long long` có dấu cũng chỉ chứa tới khoảng 9.2 · 10^18. `math.pow(2, 63)` trả về số thực
`9.223372036854776e+18`, in ra sẽ sai định dạng; `x ** n` với hai số nguyên thì vẫn đúng.
''',
         tests=[dict(stdin="2 5\n", stdout="32\n"),
                dict(stdin="2 63\n", stdout="9223372036854775808\n"),
                dict(stdin="10 19\n", stdout="10000000000000000000\n"),
                dict(stdin="1 64\n", stdout="1\n"),
                dict(stdin="7 0\n", stdout="1\n"),
                dict(stdin="18446744073709551615 1\n", stdout="18446744073709551615\n"),
                dict(stdin="3 40\n", stdout="12157665459056928801\n")]),

    dict(id="lr-214", num=214, part="III", topic="loop", level=2, mode="stdin",
         title="Blink!!",
         statement=r'''
Envy phải chạy thoát khỏi hòn đảo theo một con đường thẳng dài `n` đơn vị, gồm `n` ô dài 1 đơn vị: ô `L` là
đường bình thường, ô `H` là hố. Envy đứng ngay trước ô đầu tiên và cần tới chỗ ngay sau ô cuối cùng (hai chỗ
này là đất liền). Nhờ cỗ máy dịch chuyển, mỗi bước Envy có thể tiến lên từ 1 đến `m` đơn vị, miễn là chỗ đáp
xuống không phải hố. Hỏi Envy có thoát được không?

**Input:** dòng đầu gồm hai số `n`, `m` (1 ≤ n, m ≤ 100000). Dòng thứ hai là dãy `n` ký tự `L`/`H`.

**Output:** in `YOLO!` nếu Envy thoát được, ngược lại in `R. I. P`.
''',
         samples=2,
         starter=r'''
# Tìm đoạn hố liên tiếp dài nhất; muốn vượt h hố liền nhau cần bước dài h + 1
''',
         solution=r'''
n, m = map(int, input().split())
s = input().strip()
dai_nhat = 0          # số hố liên tiếp nhiều nhất
dem = 0
for ch in s:
    if ch == "H":
        dem += 1
        if dem > dai_nhat:
            dai_nhat = dem
    else:
        dem = 0
if dai_nhat + 1 <= m:
    print("YOLO!")
else:
    print("R. I. P")
''',
         hints=["LLHHLHLLLH: đoạn hố dài nhất gồm 2 ô (vị trí 3, 4), phải nhảy từ ô 2 sang ô 5, tức 3 đơn vị. Với m = 3 thoát được, với m = 2 thì không.",
                "Envy chỉ gặp khó ở các đoạn hố liên tiếp: vượt `h` hố liền nhau cần một bước dài `h + 1`. Hố ở cuối đường cũng phải nhảy qua để tới đất liền.",
                "Vậy chỉ cần tìm số hố liên tiếp nhiều nhất `dai_nhat` bằng một lần duyệt, rồi so sánh `dai_nhat + 1 <= m`."],
         explain=r'''
Envy có thể đi từng bước 1 trên các ô `L`, nên đường đi chỉ bị chặn khi một đoạn hố dài hơn khả năng nhảy.
Bước nhảy qua `h` hố liền nhau dài `h + 1` đơn vị (từ ô đất trước đến ô đất sau), nên điều kiện thoát là
đoạn hố dài nhất `+ 1 <= m`; đất liền ở hai đầu giúp hố ở đầu hoặc cuối đường được xử lý như mọi đoạn khác.
Cách hiểu này khớp cả hai ví dụ. Lỗi hay gặp là so `dai_nhat <= m` (quên rằng phải đáp xuống ô sau đoạn hố)
và in sai chuỗi kết quả: phải đúng `R. I. P` có dấu cách sau mỗi dấu chấm.
''',
         tests=[dict(stdin="10 3\nLLHHLHLLLH\n", stdout="YOLO!\n"),
                dict(stdin="10 2\nLLHHLHLLLH\n", stdout="R. I. P\n"),
                dict(stdin="5 1\nLLLLL\n", stdout="YOLO!\n"),
                dict(stdin="1 1\nH\n", stdout="R. I. P\n"),
                dict(stdin="1 2\nH\n", stdout="YOLO!\n"),
                dict(stdin="6 4\nHHHLLL\n", stdout="YOLO!\n"),
                dict(stdin="6 3\nHHHLLL\n", stdout="R. I. P\n"),
                dict(stdin="8 2\nHLHLHLHL\n", stdout="YOLO!\n")]),

    dict(id="lr-215", num=215, part="III", topic="loop", level=2, mode="stdin",
         title="Ice is not always nice",
         statement=r'''
Con rồng băng Auroth muốn biến con đường dài `n` km dẫn tới hang của nó thành dãy đỉnh núi cao và thấp xen
kẽ. Độ cao của km thứ 1, 3, 5, ... (vị trí lẻ, km đầu tiên luôn là núi cao) được thổi băng nâng lên bằng độ
cao **lớn nhất** của cả con đường; độ cao của km thứ 2, 4, 6, ... (vị trí chẵn) bị san xuống bằng độ cao
**nhỏ nhất** của cả con đường. Hãy tính tổng độ cao phải nâng thêm và tổng độ cao phải san bớt.

**Input:** dòng đầu là số `n` (1 ≤ n ≤ 10^5). Dòng thứ hai gồm `n` số tự nhiên (không quá 10^9) là độ cao ban
đầu của từng km.

**Output:** dòng đầu là tổng độ cao phải nâng thêm, dòng thứ hai là tổng độ cao phải san bớt.
''',
         samples=2,
         starter=r'''
# Tìm cao nhất và thấp nhất của cả dãy;
# vị trí lẻ (1, 3, 5, ...) cộng (cao nhất - h), vị trí chẵn cộng (h - thấp nhất)
''',
         solution=r'''
n = int(input())
h = list(map(int, input().split()))
cao_nhat = h[0]
thap_nhat = h[0]
for x in h:
    if x > cao_nhat:
        cao_nhat = x
    if x < thap_nhat:
        thap_nhat = x
nang = 0
san = 0
for i in range(n):
    if i % 2 == 0:            # km thứ i + 1 là vị trí lẻ: núi cao
        nang += cao_nhat - h[i]
    else:                     # vị trí chẵn: thung lũng
        san += h[i] - thap_nhat
print(nang)
print(san)
''',
         hints=["Dãy 1 4 5 3 2: cao nhất 5, thấp nhất 1. Nâng km 1, 3, 5: (5-1) + (5-5) + (5-2) = 7; san km 2, 4: (4-1) + (3-1) = 5.",
                "Bước 1: một vòng lặp tìm độ cao lớn nhất và nhỏ nhất của **cả dãy**. Bước 2: vòng lặp thứ hai cộng phần chênh lệch theo vị trí lẻ/chẵn.",
                "Python đánh chỉ số từ 0, nên km thứ nhất (vị trí lẻ) có chỉ số 0: núi cao ứng với `i % 2 == 0`."],
         explain=r'''
Mỗi km chỉ có một việc: km ở vị trí lẻ được nâng lên đúng `cao_nhat - h`, km ở vị trí chẵn bị san đúng
`h - thap_nhat`, nên cộng các phần chênh lệch là ra hai tổng. Cực đại và cực tiểu lấy trên cả con đường
(theo đề và ví dụ), không phải riêng nhóm lẻ hay nhóm chẵn. Lỗi hay gặp nhất là lệch chỉ số: coi chỉ số 1
của Python là "km thứ nhất". Tổng có thể tới cỡ 5 · 10^13, cần `long long` trong C; Python không bị tràn.
Ví dụ thứ hai của sách in dãy "1 7 3 5 13 6 2" khá sát nhau, rất dễ đọc nhầm thành tám số.
''',
         tests=[dict(stdin="5\n1 4 5 3 2\n", stdout="7\n5\n"),
                dict(stdin="7\n1 7 3 5 13 6 2\n", stdout="33\n15\n"),
                dict(stdin="1\n5\n", stdout="0\n0\n"),
                dict(stdin="2\n3 3\n", stdout="0\n0\n"),
                dict(stdin="4\n10 1 10 1\n", stdout="0\n0\n"),
                dict(stdin="6\n1 2 3 4 5 6\n", stdout="9\n9\n"),
                dict(stdin="5\n0 1000000000 0 1000000000 0\n", stdout="3000000000\n2000000000\n")]),

    dict(id="lr-216", num=216, part="III", topic="loop", level=1, mode="stdin",
         title="Mission... possible?!?!",
         statement=r'''
Envy được giao nhiệm vụ: kiểm tra xem trong bản mật mã thu được, chuỗi `hendricks` có xuất hiện như một
**đoạn liên tiếp** hay không.

**Input:** một dòng chứa xâu `s` gồm các chữ cái Latinh thường (độ dài từ 1 đến 1000).

**Output:** in `HENDRICKS FOUND.` nếu `s` chứa đoạn liên tiếp `hendricks`, ngược lại in `TRASH DOCUMENT.`.
''',
         samples=3,
         starter=r'''
# Xét mọi vị trí bắt đầu i, so đoạn s[i:i+9] với "hendricks"
''',
         solution=r'''
s = input().strip()
mau = "hendricks"
tim_thay = False
for i in range(len(s) - len(mau) + 1):
    if s[i:i + len(mau)] == mau:
        tim_thay = True
        break
if tim_thay:
    print("HENDRICKS FOUND.")
else:
    print("TRASH DOCUMENT.")
''',
         hints=["\"hendricksisindubai\" bắt đầu bằng \"hendricks\" nên tìm thấy; \"hendrickisnotindubai\" thiếu chữ s ngay sau \"hendrick\" nên không.",
                "Thử mọi vị trí bắt đầu `i`, lấy đoạn dài 9 ký tự `s[i:i + 9]` và so với `\"hendricks\"`.",
                "Vị trí bắt đầu cuối cùng là `len(s) - 9`, nên dùng `range(len(s) - 9 + 1)`; nếu xâu ngắn hơn 9 ký tự thì vòng lặp không chạy và kết quả là không tìm thấy."],
         explain=r'''
Duyệt mọi vị trí bắt đầu và so sánh lát cắt là cách tìm xâu con trực tiếp nhất, đúng với tinh thần phần vòng
lặp. Trong thực tế Python viết gọn `"hendricks" in s` cho cùng kết quả. "Đoạn liên tiếp" khác với "dãy con":
các chữ h, e, n, d, r, i, c, k, s rải rác (như trong "hendrickisnotindubai") không được tính. Chú ý in
đúng chuỗi kết quả, có dấu chấm ở cuối.
''',
         tests=[dict(stdin="hendricksisindubai\n", stdout="HENDRICKS FOUND.\n"),
                dict(stdin="hendrickisnotindubai\n", stdout="TRASH DOCUMENT.\n"),
                dict(stdin="thisisatrashdocumentabouthendricks\n", stdout="HENDRICKS FOUND.\n"),
                dict(stdin="hendrick\n", stdout="TRASH DOCUMENT.\n"),
                dict(stdin="hhendricks\n", stdout="HENDRICKS FOUND.\n"),
                dict(stdin="skcirdneh\n", stdout="TRASH DOCUMENT.\n"),
                dict(stdin="a\n", stdout="TRASH DOCUMENT.\n"),
                dict(stdin="xxhendricksxx\n", stdout="HENDRICKS FOUND.\n")]),
]
