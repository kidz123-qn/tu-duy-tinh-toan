# Bí kíp luyện rồng: bài 384–416 (Phần VII. Toán), chuyển sang Python.
# Định dạng: content/FORMAT.md, mục "Bí kíp luyện rồng".

PROBLEMS = []

PROBLEMS += [
    dict(id="lr-384", num=384, part="VII", topic="algo", level=3, mode="stdin",
         title="Đa giác #1",
         statement=r'''
Cho một đa giác `n` đỉnh và một điểm `X`. Các đỉnh được liệt kê lần lượt theo thứ tự trên biên
(chiều nào cũng được); đa giác không tự cắt nhưng **có thể lõm**. Hãy kiểm tra `X` có nằm trong
đa giác không: in `YES` nếu có, `NO` nếu không. Điểm nằm **trên cạnh** (kể cả trùng đỉnh) cũng
tính là nằm trong, tức in `YES`.

**Bài có nhiều test:** đọc đến hết dữ liệu.

**Input:** gồm nhiều test liên tiếp. Mỗi test gồm: một dòng chứa `n` (3 ≤ n ≤ 1000); `n` dòng tiếp
theo, mỗi dòng hai số nguyên là tọa độ một đỉnh; dòng cuối của test chứa hai số nguyên là tọa độ
điểm `X`. Mọi tọa độ nằm trong khoảng (-10^9, 10^9).

**Output:** với mỗi test, in `YES` hoặc `NO` trên một dòng.
''',
         samples=1,
         starter=r'''
# Đọc lần lượt từng test (n, n đỉnh, điểm X) cho tới hết dữ liệu
# Với mỗi test: kiểm tra X nằm trên cạnh nào không, nếu không thì đếm số cạnh mà tia ngang từ X cắt
''',
         solution=r'''
import sys

def tren_canh(ax, ay, bx, by, px, py):
    # P nằm trên đoạn AB: thẳng hàng với A, B và nằm giữa hai đầu mút
    if (bx - ax) * (py - ay) - (by - ay) * (px - ax) != 0:
        return False
    return min(ax, bx) <= px <= max(ax, bx) and min(ay, by) <= py <= max(ay, by)

def nam_trong(dinh, px, py):
    n = len(dinh)
    trong = False
    for i in range(n):
        ax, ay = dinh[i]
        bx, by = dinh[(i + 1) % n]          # cạnh cuối nối đỉnh cuối với đỉnh đầu
        if tren_canh(ax, ay, bx, by, px, py):
            return True
        # Tia ngang từ P chạy sang phải: cạnh AB cắt tia khi đúng một đầu mút cao hơn P
        if (ay > py) != (by > py):
            t = (bx - ax) * (py - ay) - (by - ay) * (px - ax)
            # Giao điểm nằm bên phải P  <=>  t cùng dấu với (by - ay)
            if (t > 0) == (by > ay):
                trong = not trong
    return trong

dong = [line for line in sys.stdin if line.strip()]
i = 0
while i < len(dong):
    n = int(dong[i])
    dinh = []
    for k in range(1, n + 1):
        x, y = map(int, dong[i + k].split())
        dinh.append((x, y))
    px, py = map(int, dong[i + n + 1].split())
    print("YES" if nam_trong(dinh, px, py) else "NO")
    i += n + 2                              # mỗi test chiếm n + 2 dòng
''',
         hints=["Vẽ ví dụ: tam giác (0, 0), (0, 3), (3, 0) và điểm (1, 1) nằm giữa tam giác nên in YES. Vì đa giác có thể lõm, không thể chỉ kiểm tra X nằm cùng phía với mọi cạnh.",
                "Kỹ thuật **bắn tia**: từ X kẻ một tia nằm ngang sang phải và đếm số cạnh mà tia cắt. Mỗi lần cắt biên, tia đổi giữa trong và ngoài, nên số lần cắt lẻ thì X ở trong, chẵn thì X ở ngoài. Trường hợp X nằm trên cạnh phải kiểm tra riêng trước.",
                "Cạnh AB được tính là cắt tia khi `(ay > py) != (by > py)`: quy tắc này bỏ qua cạnh nằm ngang và không đếm hai lần khi tia đi qua đúng một đỉnh. Để biết giao điểm có ở bên phải X không, đừng tính hoành độ giao điểm bằng phép chia (tọa độ tới 10^9, số thực dễ sai) mà xét dấu của tích có hướng `(bx - ax)(py - ay) - (by - ay)(px - ax)`.",
                "Đọc nhiều test: gom các dòng khác rỗng vào một list rồi dùng chỉ số `i` nhảy qua từng test, mỗi test chiếm `n + 2` dòng."],
         explain=r'''
Thuật toán bắn tia dựa vào nhận xét: mỗi lần tia cắt biên nó đi từ trong ra ngoài hoặc ngược lại,
nên tính chẵn lẻ của số lần cắt cho biết vị trí của X. Bất đẳng thức "giao điểm nằm bên phải X"
được nhân hai vế với `by - ay` để thành dấu của tích có hướng `t`, vì vậy chương trình chỉ dùng số
nguyên và luôn chính xác (trong C cần `long long` vì tích tới cỡ 4·10^18). Khi `t = 0` thì X nằm trên
cạnh, trường hợp này đã được `tren_canh` xử lý trước. Sách không nói rõ điểm nằm trên biên tính thế nào;
ở đây quy ước in `YES`. Lỗi hay gặp: quên cạnh nối đỉnh cuối với đỉnh đầu (dùng `(i + 1) % n`).
''',
         tests=[dict(stdin="3\n0 0\n0 3\n3 0\n1 1\n", stdout="YES\n"),
                dict(stdin="3\n0 0\n0 3\n3 0\n2 2\n", stdout="NO\n"),
                dict(stdin="3\n0 0\n0 3\n3 0\n1 2\n3\n0 0\n0 3\n3 0\n3 0\n", stdout="YES\nYES\n"),
                dict(stdin="8\n0 0\n6 0\n6 6\n4 6\n4 2\n2 2\n2 6\n0 6\n3 4\n8\n0 0\n6 0\n6 6\n4 6\n4 2\n2 2\n2 6\n0 6\n1 4\n8\n0 0\n6 0\n6 6\n4 6\n4 2\n2 2\n2 6\n0 6\n3 1\n", stdout="NO\nYES\nYES\n"),
                dict(stdin="4\n0 -2\n2 0\n0 2\n-2 0\n-1 0\n4\n0 -2\n2 0\n0 2\n-2 0\n-3 0\n4\n0 -2\n2 0\n0 2\n-2 0\n1 1\n", stdout="YES\nNO\nYES\n"),
                dict(stdin="4\n-999999999 -999999999\n999999999 -999999999\n999999999 999999999\n-999999999 999999999\n0 999999998\n3\n-999999999 -999999999\n999999999 999999998\n999999999 999999999\n0 1\n3\n-999999999 -999999999\n999999999 999999998\n999999999 999999999\n0 0\n", stdout="YES\nNO\nYES\n"),
                dict(stdin="5\n0 0\n10 0\n10 10\n5 3\n0 10\n5 5\n5\n0 0\n10 0\n10 10\n5 3\n0 10\n5 2\n", stdout="NO\nYES\n")]),

    dict(id="lr-385", num=385, part="VII", topic="expr", level=1, mode="stdin",
         title="Hình tròn #3",
         statement=r'''
Cho đường tròn bán kính `r`. Hãy tính chu vi của đường tròn (chu vi bằng 2πr).

**Input:** một số thực `r` (0 < r ≤ 10^7).

**Output:** chu vi đường tròn, làm tròn đúng 2 chữ số sau dấu thập phân.
''',
         samples=1,
         starter=r'''
# Đọc r (số thực), tính 2 * pi * r rồi in với 2 chữ số thập phân
''',
         solution=r'''
import math

r = float(input())
print(f"{2 * math.pi * r:.2f}")
''',
         hints=["Với r = 3: 2 · π · 3 ≈ 18.8496, làm tròn 2 chữ số được 18.85.",
                "Dùng hằng số `math.pi` (sau khi `import math`). Nếu lấy π = 3.14 thì 2 · 3.14 · 3 = 18.84, sai ví dụ.",
                "Đọc r bằng `float(input())` vì r có thể là số thực, in bằng `f\"{x:.2f}\"`."],
         explain=r'''
Chu vi đường tròn là `2 * math.pi * r`; định dạng `:.2f` làm tròn tới 2 chữ số thập phân giống
`printf("%.2f")` của C. Lỗi hay gặp nhất là dùng π = 3.14: sai số 0.0016 · 2r đủ làm lệch chữ số thứ hai
(ví dụ r = 3 cho 18.84 thay vì 18.85). Trong C có thể lấy π bằng `acos(-1)`.
''',
         tests=[dict(stdin="3\n", stdout="18.85\n"),
                dict(stdin="1\n", stdout="6.28\n"),
                dict(stdin="0.5\n", stdout="3.14\n"),
                dict(stdin="2.5\n", stdout="15.71\n"),
                dict(stdin="7\n", stdout="43.98\n"),
                dict(stdin="10000000\n", stdout="62831853.07\n")]),

    dict(id="lr-386", num=386, part="VII", topic="loop", level=1, mode="stdin",
         title="Tam giác #1",
         statement=r'''
Cho tọa độ `n` đỉnh của một đa giác, liệt kê lần lượt theo chiều kim đồng hồ. Hãy tính chu vi đa giác,
tức tổng độ dài các cạnh, **kể cả cạnh nối đỉnh cuối với đỉnh đầu**.

**Input:** dòng đầu chứa `n` (3 ≤ n ≤ 10^4). `n` dòng sau, mỗi dòng hai số nguyên là tọa độ một đỉnh;
mọi tọa độ nằm trong khoảng (-10^5, 10^5).

**Output:** chu vi đa giác, làm tròn đúng 2 chữ số sau dấu thập phân.
''',
         samples=1,
         starter=r'''
# Đọc n và n đỉnh vào một list
# Cộng độ dài cạnh từ đỉnh i tới đỉnh i + 1 (đỉnh cuối nối về đỉnh đầu), in với 2 chữ số thập phân
''',
         solution=r'''
import math

n = int(input())
dinh = []
for _ in range(n):
    x, y = map(int, input().split())
    dinh.append((x, y))
chu_vi = 0
for i in range(n):
    x1, y1 = dinh[i]
    x2, y2 = dinh[(i + 1) % n]          # i = n - 1 thì nối về đỉnh 0
    chu_vi += math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
print(f"{chu_vi:.2f}")
''',
         hints=["Hình vuông đơn vị (0, 0), (0, 1), (1, 1), (1, 0) có 4 cạnh dài 1, nên chu vi là 4.00.",
                "Độ dài cạnh nối (x1, y1) với (x2, y2) là căn bậc hai của (x2 − x1)² + (y2 − y1)². Cộng độ dài của n cạnh.",
                "Lưu các đỉnh vào list. Cạnh thứ i nối đỉnh `i` với đỉnh `(i + 1) % n`: phép `% n` giúp đỉnh cuối nối về đỉnh đầu, đừng quên cạnh này."],
         explain=r'''
Chu vi là tổng n cạnh; dùng chỉ số `(i + 1) % n` để cạnh cuối cùng khép kín đa giác, lỗi hay gặp là chỉ
cộng n − 1 cạnh. Chiều liệt kê (kim đồng hồ hay ngược lại) không ảnh hưởng tới chu vi. Ví dụ trong sách
ghi các đỉnh hình vuông theo thứ tự (0, 0), (0, 1), (1, 0), (1, 1), không phải chiều kim đồng hồ (nối
theo thứ tự đó được hình chữ "nơ" có chu vi khoảng 4.83), và in "4" mà không nói định dạng. Ở đây ví dụ
được sửa thành thứ tự đúng chiều kim đồng hồ và kết quả in với 2 chữ số thập phân: 4.00.
''',
         tests=[dict(stdin="4\n0 0\n0 1\n1 1\n1 0\n", stdout="4.00\n"),
                dict(stdin="3\n0 0\n0 3\n4 0\n", stdout="12.00\n"),
                dict(stdin="3\n0 0\n1 1\n2 0\n", stdout="4.83\n"),
                dict(stdin="3\n-5 2\n3 7\n1 -4\n", stdout="29.10\n"),
                dict(stdin="5\n0 0\n-3 4\n2 9\n8 5\n6 -1\n", stdout="31.69\n"),
                dict(stdin="4\n-99999 -99999\n-99999 99999\n99999 99999\n99999 -99999\n", stdout="799992.00\n")]),

    dict(id="lr-387", num=387, part="VII", topic="loop", level=3, mode="stdin",
         title="Cấp số cộng",
         statement=r'''
Một dãy (ít nhất 2 số) là **cấp số cộng** nếu hiệu hai số liên tiếp luôn bằng cùng một hằng số (công sai);
ví dụ 2 4 6 8 là cấp số cộng có công sai 2.

Cho các số nguyên 1, 2, ..., N. Hãy đếm số cách chọn ra một tập con gồm **ít nhất 2 số** sao cho khi
xếp tăng dần, các số đó tạo thành một cấp số cộng.

**Input:** một số nguyên `N` (1 ≤ N ≤ 10^6).

**Output:** số cách chọn, lấy theo modulo **100000007** (= 10^8 + 7, đúng như sách ghi).

Với N = 3 có 4 cách: {1, 2}, {1, 3}, {2, 3}, {1, 2, 3}.
''',
         samples=1,
         starter=r'''
# Cố định công sai d, đếm các cấp số cộng có công sai d nằm trong 1..N
# Cộng dồn cho mọi d rồi in kết quả theo modulo 100000007
''',
         solution=r'''
MOD = 100000007

n = int(input())
tong = 0
for d in range(1, n):               # công sai d
    m = (n - 1) // d                # số bước nhiều nhất: số đầu + m * d <= n
    # dãy có k bước (k + 1 số): số đầu a thỏa a + k * d <= n nên có n - k * d cách chọn a
    # cộng với k = 1..m: m * n - d * (1 + 2 + ... + m)
    tong += m * n - d * m * (m + 1) // 2
print(tong % MOD)
''',
         hints=["Với N = 3: công sai 1 cho {1, 2}, {2, 3}, {1, 2, 3}; công sai 2 cho {1, 3}. Tổng 4. Một cấp số cộng được xác định bởi số đầu `a`, công sai `d ≥ 1` và số bước `k ≥ 1` (dãy có k + 1 số).",
                "Duyệt mọi tập con hay mọi bộ (a, d, k) đều quá chậm với N = 10^6. Cố định d và k: số cuối là a + k·d ≤ N nên a có đúng N − k·d cách chọn.",
                "Với mỗi d, k chạy từ 1 đến m = (N − 1) // d, tổng (N − k·d) bằng m·N − d·m(m + 1)/2. Vậy chỉ cần một vòng lặp theo d, độ phức tạp O(N). Nhớ lấy modulo 100000007 khi in."],
         explain=r'''
Mỗi tập con là cấp số cộng ứng với đúng một bộ (số đầu a, công sai d ≥ 1, số bước k ≥ 1) vì khi xếp tăng
dần các số được xác định duy nhất. Với d, k cố định có N − k·d cách chọn a, cộng theo k bằng công thức tổng
1 + 2 + ... + m nên mỗi d chỉ tốn O(1). Python không tràn số nên có thể lấy modulo một lần ở cuối; trong C
phải lấy modulo sau mỗi bước và dùng `long long`. Sách ghi modulo là 100000007 (10^8 + 7), khác với số quen
thuộc 10^9 + 7; bài này giữ đúng số của sách. N = 1 không có tập con nào có ít nhất 2 số nên đáp án là 0.
''',
         tests=[dict(stdin="3\n", stdout="4\n"),
                dict(stdin="1\n", stdout="0\n"),
                dict(stdin="2\n", stdout="1\n"),
                dict(stdin="4\n", stdout="9\n"),
                dict(stdin="10\n", stdout="100\n"),
                dict(stdin="1000\n", stdout="3281346\n"),
                dict(stdin="1000000\n", stdout="70721191\n")]),

    dict(id="lr-388", num=388, part="VII", topic="loop", level=2, mode="stdin",
         title="Pythagore",
         statement=r'''
Một tam giác vuông có một cạnh góc vuông dài `x`, cạnh góc vuông còn lại dài `y` với `y > x`. Hãy đếm
số giá trị nguyên `y > x` sao cho cạnh huyền `z` cũng là số nguyên, tức là x² + y² = z².

**Input:** một số nguyên `x` (1 ≤ x ≤ 10^6).

**Output:** số giá trị `y` thỏa mãn.

Với x = 12 có hai bộ (12, 16, 20) và (12, 35, 37).
''',
         samples=1,
         starter=r'''
# Biến đổi z^2 - y^2 = x^2 thành (z - y)(z + y) = x^2
# Duyệt các ước p = z - y của x^2, suy ra y và đếm các y nguyên lớn hơn x
''',
         solution=r'''
x = int(input())
x2 = x * x
dem = 0
# z^2 - y^2 = x^2  <=>  (z - y)(z + y) = x^2. Đặt p = z - y, q = z + y thì p * q = x^2, p < q
for p in range(1, x):               # p < q và p * q = x^2 nên p < x
    if x2 % p == 0:
        q = x2 // p
        # y = (q - p) / 2 phải nguyên (q - p chẵn) và lớn hơn x
        if (q - p) % 2 == 0 and (q - p) // 2 > x:
            dem += 1
print(dem)
''',
         hints=["Với x = 12: y = 16 (z = 20) và y = 35 (z = 37) thỏa. Bộ (9, 12, 15) không tính vì y = 9 < x.",
                "y có thể lớn tới (x² − 1)/2 ≈ 5·10^11 nên không thể duyệt y. Biến đổi: z² − y² = x² ⇔ (z − y)(z + y) = x².",
                "Đặt p = z − y, q = z + y. Duyệt p từ 1 đến x − 1, nếu p chia hết x² thì q = x² // p. Khi đó y = (q − p)/2: cần q − p chẵn và y > x."],
         explain=r'''
Mỗi nghiệm (y, z) ứng với đúng một cách viết x² = p·q với p = z − y < q = z + y và p, q cùng tính chẵn lẻ;
ngược lại mỗi cặp như vậy cho y = (q − p)/2, z = (q + p)/2 nguyên. Vì p < q nên p < x, vòng lặp chỉ chạy
tới x − 1, tức O(x) = 10^6 bước. Điều kiện y > x tương đương q − p > 2x; thiếu điều kiện này sẽ đếm cả
các bộ như (12, 9, 15). Trong C, x² tới 10^12 nên phải dùng `long long`.
''',
         tests=[dict(stdin="12\n", stdout="2\n"),
                dict(stdin="1\n", stdout="0\n"),
                dict(stdin="3\n", stdout="1\n"),
                dict(stdin="4\n", stdout="0\n"),
                dict(stdin="5\n", stdout="1\n"),
                dict(stdin="60\n", stdout="9\n"),
                dict(stdin="1000000\n", stdout="66\n")]),

    dict(id="lr-389", num=389, part="VII", topic="expr", level=3, mode="stdin",
         title="Lưới ô vuông",
         statement=r'''
Một lưới `n × m` ô được tô đen trắng xen kẽ như bàn cờ. Mỗi lượt, Hiếu chọn một hình chữ nhật con của
lưới (gồm các ô liền nhau, xác định bởi ô trên trái (x1, y1) và ô dưới phải (x2, y2)) rồi đổi màu mọi ô
trong đó: đen thành trắng, trắng thành đen. Trò chơi kết thúc khi cả lưới chỉ còn một màu (toàn trắng
hoặc toàn đen). Hãy tìm số lượt ít nhất để kết thúc trò chơi.

**Input:** hai số nguyên `n` và `m` (1 ≤ n, m ≤ 10^9).

**Output:** số lượt ít nhất.
''',
         samples=1,
         starter=r'''
# Đọc n, m. Thử đổi màu từng hàng chẵn rồi từng cột chẵn: cần bao nhiêu lượt?
''',
         solution=r'''
n, m = map(int, input().split())
# Đổi màu các hàng thứ 2, 4, ... (n // 2 lượt) thì mọi hàng giống nhau,
# rồi đổi màu các cột thứ 2, 4, ... (m // 2 lượt) thì cả lưới cùng màu
print(n // 2 + m // 2)
''',
         hints=["Lưới 2 × 3: đổi màu hàng 2, hai hàng trở nên giống nhau (các cột xen kẽ đen trắng); đổi tiếp màu cột 2 thì cả lưới cùng màu. Vậy 2 lượt.",
                "Tổng quát: đổi màu mọi hàng chẵn (n // 2 lượt) làm các hàng giống hệt nhau, sau đó đổi màu mọi cột chẵn (m // 2 lượt). Tổng n // 2 + m // 2 lượt.",
                "n, m tới 10^9 nên không thể mô phỏng lưới; đáp án là công thức n // 2 + m // 2. Có thể tự kiểm tra bằng tay với lưới 1 × 1 (0 lượt), 1 × 2 (1 lượt), 3 × 3 (2 lượt)."],
         explain=r'''
Cách làm "đổi các hàng chẵn rồi các cột chẵn" cho n // 2 + m // 2 lượt. Không thể ít hơn: đây là kết quả
quen thuộc (bài bàn cờ 98 × 98 cần 98 lượt), chứng minh bằng cách xét các cặp ô kề nhau dọc theo viền lưới,
lúc đầu mọi cặp đều khác màu, lúc cuối phải cùng màu, mà mỗi hình chữ nhật chỉ làm đổi trạng thái được ít cặp.
Với lưới nhỏ (n, m ≤ 4) có thể kiểm chứng công thức bằng cách duyệt BFS qua mọi trạng thái tô màu.
Chú ý dùng `//` (chia lấy phần nguyên) chứ không phải `/`.
''',
         tests=[dict(stdin="2 3\n", stdout="2\n"),
                dict(stdin="1 1\n", stdout="0\n"),
                dict(stdin="1 2\n", stdout="1\n"),
                dict(stdin="4 4\n", stdout="4\n"),
                dict(stdin="5 7\n", stdout="5\n"),
                dict(stdin="999999999 1\n", stdout="499999999\n"),
                dict(stdin="1000000000 1000000000\n", stdout="1000000000\n")]),

    dict(id="lr-390", num=390, part="VII", topic="loop", level=2, mode="stdin",
         title="Dãy số",
         statement=r'''
Cho dãy gồm `n` số nguyên dương. Có thể thực hiện thao tác sau bao nhiêu lần cũng được: chọn hai phần tử
có giá trị khác nhau, rồi giảm phần tử lớn hơn đi một lượng bằng phần tử bé hơn. Hãy tìm tổng nhỏ nhất
có thể của các phần tử sau khi biến đổi.

**Input:** dòng đầu chứa `n` (1 ≤ n ≤ 10^5). Dòng thứ hai chứa `n` số nguyên a1, a2, ..., an
(1 ≤ ai ≤ 10^5).

**Output:** tổng nhỏ nhất của dãy sau khi biến đổi.
''',
         samples=1,
         starter=r'''
# Đọc n và dãy a
# Tìm đại lượng không đổi qua mọi thao tác, từ đó suy ra tổng nhỏ nhất
''',
         solution=r'''
import math

n = int(input())
a = list(map(int, input().split()))
g = 0
for x in a:
    g = math.gcd(g, x)              # gcd(0, x) = x nên bắt đầu từ 0
# Mọi phần tử luôn là bội của g và có thể đưa tất cả về đúng g
print(g * n)
''',
         hints=["Với 2 5 3 4: 5 − 3 = 2, 4 − 2 = 2, 3 − 2 = 1, 2 − 1 = 1, ... cuối cùng mọi số bằng 1, tổng 4.",
                "Thao tác \"lấy số lớn trừ số bé\" chính là thuật toán Euclid dạng trừ: ước chung lớn nhất g của cả dãy không đổi, nên mọi phần tử luôn là bội của g và tổng luôn ≥ n·g.",
                "Ngược lại, lặp lại thao tác như thuật toán Euclid sẽ đưa được mọi phần tử về đúng g. Vậy đáp án là n · gcd(a1, ..., an); tính gcd dồn bằng `math.gcd`, khởi tạo g = 0."],
         explain=r'''
Nếu x > y thì gcd(x − y, y) = gcd(x, y), nên ƯCLN g của cả dãy là bất biến và không phần tử nào nhỏ hơn g
được (mọi phần tử luôn dương và chia hết cho g). Thuật toán Euclid trên từng cặp đưa được hai số về
gcd của chúng, lặp lại cho cả dãy thì mọi phần tử bằng g, nên tổng nhỏ nhất là n·g. Mô phỏng trực tiếp các
thao tác vừa chậm vừa dễ sai; chỉ cần tính gcd trong O(n log max a). Khởi tạo `g = 0` tiện vì `gcd(0, x) = x`.
''',
         tests=[dict(stdin="4\n2 5 3 4\n", stdout="4\n"),
                dict(stdin="1\n7\n", stdout="7\n"),
                dict(stdin="3\n6 6 6\n", stdout="18\n"),
                dict(stdin="3\n12 18 30\n", stdout="18\n"),
                dict(stdin="5\n100000 50000 25000 75000 100000\n", stdout="125000\n"),
                dict(stdin="120\n17430 89226 2676 42666 61782 53940 42402 67842 9582 51438 17262 59616 13296 94434 61152 36996 33636 92364 14040 4614 19128 86208 39072 34104 62016 36018 74328 28944 43830 58422 8274 24774 47718 96528 81450 53178 13932 36996 35838 12246 58656 7554 83532 82650 76146 79260 21654 72810 76140 30522 31986 23574 87132 89568 83100 87444 69606 19740 86460 4500 35268 74256 37062 78594 61980 79716 78570 87300 58536 66984 59700 64176 8130 51516 44976 67152 26196 65838 47022 14256 39786 55836 73578 45924 95214 81006 1854 23664 72630 90294 2334 36576 9726 18318 81702 16446 16962 29748 39738 68394 25416 10020 93402 59778 74850 40716 87132 72888 14028 12384 4482 30090 86358 56496 62934 17916 99738 79848 90114 30792\n", stdout="720\n")]),

    dict(id="lr-391", num=391, part="VII", topic="algo", level=2, mode="stdin",
         title="Bộ số",
         statement=r'''
Xét các dãy gồm `2n` số a1, a2, ..., a2n, mỗi số là 0 hoặc 1, trong đó số chữ số 0 bằng số chữ số 1
(đều bằng n). Hãy đếm số dãy sao cho **tồn tại** một vị trí k mà trong k số đầu tiên a1, ..., ak,
số chữ số 1 nhiều hơn số chữ số 0.

**Input:** một số nguyên `n` (1 ≤ n ≤ 10).

**Output:** số dãy thỏa mãn.

Với n = 2 có 4 dãy thỏa mãn: 0110, 1001, 1010, 1100.
''',
         samples=1,
         starter=r'''
# Đếm tất cả các dãy có n số 0 và n số 1, rồi trừ đi các dãy mà mọi đoạn đầu có số 1 không nhiều hơn số 0
''',
         solution=r'''
import math

n = int(input())
tat_ca = math.comb(2 * n, n)        # chọn n vị trí cho số 1 trong 2n vị trí
khong_vuot = tat_ca // (n + 1)      # số Catalan: mọi đoạn đầu có số 1 <= số 0
print(tat_ca - khong_vuot)
''',
         hints=["Với n = 2 có 6 dãy gồm hai số 0 và hai số 1. Chỉ 0011 và 0101 là không có đoạn đầu nào mà số 1 nhiều hơn số 0, nên đáp án 6 − 2 = 4.",
                "Đếm phần bù: lấy tổng số dãy C(2n, n) trừ đi số dãy \"không bao giờ vượt\", tức mọi đoạn đầu có số chữ số 1 ≤ số chữ số 0.",
                "Coi 0 là dấu mở ngoặc, 1 là dấu đóng ngoặc: dãy \"không bao giờ vượt\" chính là dãy ngoặc đúng, số lượng là số Catalan C(2n, n) / (n + 1). Dùng `math.comb(2 * n, n)`."],
         explain=r'''
Tổng số dãy có n số 0 và n số 1 là C(2n, n). Dãy mà mọi đoạn đầu có số 1 không vượt số 0 tương ứng với
một dãy ngoặc đúng gồm n cặp, số lượng là số Catalan C(2n, n)/(n + 1); phần còn lại là các dãy cần đếm.
Cách khác: quay lui sinh mọi dãy cân bằng (với n = 10 có 184756 dãy) và kiểm tra từng dãy, hoặc quy hoạch
động đếm số cách đặt i số 0 và j số 1 mà chưa lần nào vượt. Kiểm tra: n = 1 cho 2 − 1 = 1 (dãy 10).
''',
         tests=[dict(stdin="2\n", stdout="4\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="3\n", stdout="15\n"),
                dict(stdin="5\n", stdout="210\n"),
                dict(stdin="7\n", stdout="3003\n"),
                dict(stdin="10\n", stdout="167960\n")]),
]

PROBLEMS += [
    dict(id="lr-392", num=392, part="VII", topic="cond", level=2, mode="stdin",
         title="Hiệu chính phương",
         statement=r'''
Cho số nguyên dương `n`. Hãy kiểm tra `n` có viết được dưới dạng hiệu của hai số chính phương
`a² − b²` hay không (a, b là số nguyên không âm; số 0 = 0² cũng được coi là số chính phương).

**Input:** một số nguyên `n` (1 ≤ n ≤ 10^9).

**Output:** `YES` nếu viết được, ngược lại in `NO`.

Ví dụ 144 = 13² − 5².
''',
         samples=1,
         starter=r'''
# Thử viết vài số nhỏ thành a^2 - b^2 để tìm quy luật, rồi kiểm tra n theo quy luật đó
''',
         solution=r'''
n = int(input())
# a^2 - b^2 = (a - b)(a + b), hai thừa số luôn cùng tính chẵn lẻ:
# tích là số lẻ hoặc chia hết cho 4, không bao giờ chia 4 dư 2
if n % 4 == 2:
    print("NO")
else:
    print("YES")
''',
         hints=["Thử với số nhỏ: 1 = 1² − 0², 3 = 2² − 1², 4 = 2² − 0², 5 = 3² − 2², 8 = 3² − 1², nhưng 2 và 6 thì không viết được.",
                "Phân tích a² − b² = (a − b)(a + b). Hai thừa số có tổng 2a chẵn nên cùng chẵn hoặc cùng lẻ: tích là số lẻ hoặc chia hết cho 4.",
                "Ngược lại, n lẻ thì n = ((n + 1)/2)² − ((n − 1)/2)², n = 4k thì n = (k + 1)² − (k − 1)². Vậy chỉ cần xét `n % 4`; duyệt a, b sẽ quá chậm vì a có thể tới khoảng 5·10^8."],
         explain=r'''
Vì a − b và a + b cùng tính chẵn lẻ, tích của chúng không thể chia 4 dư 2; hai công thức ở hướng tư duy cho
thấy mọi số lẻ và mọi bội của 4 đều viết được. Do đó đáp án chỉ phụ thuộc `n % 4 == 2`, độ phức tạp O(1).
Ví dụ 144 = 4 · 36 cho 37² − 35²; cách viết 13² − 5² của sách cũng đúng, đề chỉ hỏi có hay không. Với n = 1
và n = 4 cần dùng b = 0, nên đề quy ước 0 là số chính phương.
''',
         tests=[dict(stdin="144\n", stdout="YES\n"),
                dict(stdin="2\n", stdout="NO\n"),
                dict(stdin="1\n", stdout="YES\n"),
                dict(stdin="4\n", stdout="YES\n"),
                dict(stdin="6\n", stdout="NO\n"),
                dict(stdin="15\n", stdout="YES\n"),
                dict(stdin="999999998\n", stdout="NO\n"),
                dict(stdin="1000000000\n", stdout="YES\n")]),

    dict(id="lr-393", num=393, part="VII", topic="loop", level=2, mode="stdin",
         title="Tổng giai thừa",
         statement=r'''
Cho số nguyên dương `n`. Hãy tìm 4 chữ số cuối của tổng P = 1! + 2! + 3! + ... + n!.

**Input:** một số nguyên `n` (1 ≤ n ≤ 10^6).

**Output:** 4 chữ số cuối của P, in **đủ 4 chữ số** (thêm số 0 ở đầu nếu cần).
''',
         samples=1,
         starter=r'''
# Tính dần k! và tổng, chỉ giữ phần dư khi chia cho 10000
# In kết quả đủ 4 chữ số
''',
         solution=r'''
n = int(input())
MOD = 10000
gt = 1          # k! theo modulo 10000
tong = 0
for k in range(1, n + 1):
    gt = gt * k % MOD
    if gt == 0:     # từ 20! trở đi, k! tận cùng bằng ít nhất 4 chữ số 0
        break
    tong = (tong + gt) % MOD
print(f"{tong:04d}")
''',
         hints=["Với n = 4: 1 + 2 + 6 + 24 = 33, in đủ 4 chữ số là 0033. Với n = 1 in 0001.",
                "Chỉ cần 4 chữ số cuối nên mọi phép tính lấy phần dư khi chia cho 10000: k! mod 10000 = ((k − 1)! mod 10000) · k mod 10000.",
                "Từ 20! trở đi, giai thừa có ít nhất bốn thừa số 5 và nhiều thừa số 2 nên tận cùng bằng 0000, có thể dừng sớm. In bằng `f\"{tong:04d}\"` để có đủ 4 chữ số."],
         explain=r'''
Lấy modulo 10000 sau mỗi phép nhân và cộng giữ các số nhỏ mà vẫn đúng 4 chữ số cuối. Từ k = 20, k! chia hết
cho 10^4 nên các số hạng sau không làm đổi kết quả; vòng lặp dừng ngay khi `gt` bằng 0 (chạy hết tới 10^6
cũng vẫn kịp). Định dạng `04d` thêm số 0 ở đầu, lỗi hay gặp là in 1 thay vì 0001. Sách ghi "in ra đủ 3 chữ
số" nhưng đề và ví dụ (0001) đều cho thấy cần đủ 4 chữ số.
''',
         tests=[dict(stdin="1\n", stdout="0001\n"),
                dict(stdin="2\n", stdout="0003\n"),
                dict(stdin="4\n", stdout="0033\n"),
                dict(stdin="7\n", stdout="5913\n"),
                dict(stdin="10\n", stdout="7913\n"),
                dict(stdin="19\n", stdout="0313\n"),
                dict(stdin="20\n", stdout="0313\n"),
                dict(stdin="1000000\n", stdout="0313\n")]),

    dict(id="lr-394", num=394, part="VII", topic="dict", level=2, mode="stdin",
         title="Đường thẳng #3",
         statement=r'''
Cho `n` đường thẳng, đường thứ i có phương trình y = aᵢ·x + bᵢ. Hãy đếm số cặp đường thẳng (i < j)
**song song** với nhau. Hai đường thẳng trùng nhau (cùng a và cùng b) không được tính là song song.

**Input:** dòng đầu chứa `n` (0 < n ≤ 10000). `n` dòng tiếp theo, mỗi dòng hai số nguyên a, b
(−100 ≤ a, b ≤ 1000).

**Output:** số cặp đường thẳng song song.
''',
         samples=1,
         starter=r'''
# Đọc n đường thẳng (a, b)
# Đếm số cặp cùng hệ số góc a nhưng khác b
''',
         solution=r'''
n = int(input())
dem_a = {}      # số đường thẳng có hệ số góc a
dem_ab = {}     # số đường thẳng có đúng cặp (a, b)
for _ in range(n):
    a, b = map(int, input().split())
    dem_a[a] = dem_a.get(a, 0) + 1
    dem_ab[(a, b)] = dem_ab.get((a, b), 0) + 1
cap = 0
for c in dem_a.values():
    cap += c * (c - 1) // 2     # mọi cặp cùng hệ số góc
for c in dem_ab.values():
    cap -= c * (c - 1) // 2     # bỏ các cặp trùng nhau
print(cap)
''',
         hints=["Trong ví dụ, hai đường y = −x + 5 và y = −x + 3 cùng hệ số góc −1, khác b nên song song: có 1 cặp. Đường y = x + 4 không song song với đường nào.",
                "Hai đường thẳng y = ax + b song song khi cùng a và khác b. Duyệt mọi cặp tốn khoảng n²/2 = 5·10^7 phép so sánh, quá chậm với Python.",
                "Dùng dict đếm số đường theo hệ số góc a: nhóm có c đường cho c(c − 1)/2 cặp cùng a. Trừ đi các cặp trùng hẳn nhau, đếm bằng một dict thứ hai theo cặp (a, b)."],
         explain=r'''
Số cặp cùng hệ số góc trừ số cặp trùng nhau chính là số cặp song song, vì mỗi cặp cùng a hoặc song song
hoặc trùng nhau. Dùng dict nên chỉ duyệt dữ liệu một lần, O(n). Lỗi hay gặp: tính luôn cặp trùng nhau là
song song; đề này coi hai đường trùng nhau không song song (bài 396 đếm riêng các cặp trùng nhau).
''',
         tests=[dict(stdin="3\n-1 5\n-1 3\n1 4\n", stdout="1\n"),
                dict(stdin="3\n2 1\n2 1\n2 1\n", stdout="0\n"),
                dict(stdin="1\n5 5\n", stdout="0\n"),
                dict(stdin="4\n1 0\n1 1\n1 2\n1 0\n", stdout="5\n"),
                dict(stdin="5\n0 0\n0 5\n-100 3\n-100 1000\n7 7\n", stdout="2\n"),
                dict(stdin="400\n-97 -93\n-95 -94\n-93 -98\n-95 -89\n-97 -95\n-90 -88\n-91 -94\n-93 -87\n-91 -98\n-93 -83\n-95 -94\n-99 -93\n-91 -99\n-91 -93\n-94 -91\n-91 -82\n-100 -98\n-96 -80\n-94 -90\n-100 -88\n-94 -80\n-99 -89\n-94 -86\n-96 -93\n-96 -88\n-96 -80\n-99 -89\n-100 -90\n-96 -85\n-92 -97\n-91 -83\n-100 -88\n-91 -90\n-96 -94\n-97 -88\n-94 -89\n-99 -98\n-95 -84\n-94 -93\n-93 -98\n-97 -87\n-97 -95\n-96 -83\n-96 -86\n-92 -93\n-92 -94\n-98 -81\n-96 -92\n-100 -86\n-92 -88\n-92 -91\n-99 -81\n-93 -100\n-92 -87\n-96 -96\n-96 -82\n-95 -84\n-93 -91\n-90 -92\n-90 -82\n-94 -84\n-98 -96\n-90 -99\n-100 -80\n-97 -82\n-93 -91\n-96 -99\n-99 -91\n-99 -84\n-92 -92\n-91 -81\n-93 -97\n-94 -86\n-90 -90\n-97 -80\n-98 -98\n-99 -81\n-94 -83\n-100 -100\n-90 -96\n-95 -85\n-95 -91\n-98 -90\n-95 -89\n-95 -93\n-100 -84\n-90 -90\n-93 -89\n-90 -85\n-90 -86\n-94 -96\n-99 -95\n-91 -97\n-95 -93\n-96 -97\n-94 -100\n-91 -98\n-93 -83\n-91 -96\n-97 -86\n-93 -88\n-92 -86\n-94 -100\n-93 -89\n-96 -98\n-100 -93\n-92 -98\n-95 -89\n-97 -83\n-97 -91\n-94 -82\n-90 -96\n-94 -86\n-94 -90\n-90 -86\n-90 -83\n-91 -93\n-99 -86\n-98 -98\n-97 -87\n-94 -94\n-94 -96\n-100 -91\n-97 -97\n-100 -89\n-98 -82\n-100 -93\n-99 -86\n-94 -97\n-91 -93\n-99 -100\n-98 -94\n-92 -91\n-94 -94\n-95 -87\n-96 -84\n-100 -100\n-92 -87\n-90 -90\n-93 -80\n-90 -100\n-94 -100\n-100 -99\n-92 -92\n-97 -92\n-100 -94\n-90 -97\n-96 -99\n-98 -94\n-93 -96\n-91 -87\n-95 -90\n-94 -97\n-93 -95\n-91 -86\n-91 -90\n-93 -99\n-90 -100\n-90 -98\n-95 -84\n-98 -91\n-90 -96\n-100 -88\n-98 -83\n-91 -84\n-90 -98\n-96 -98\n-98 -96\n-93 -90\n-99 -94\n-98 -88\n-93 -84\n-91 -84\n-91 -80\n-94 -91\n-92 -91\n-98 -95\n-98 -97\n-90 -90\n-96 -97\n-95 -81\n-94 -99\n-90 -83\n-93 -83\n-94 -80\n-95 -94\n-93 -92\n-91 -99\n-100 -95\n-92 -82\n-98 -91\n-97 -83\n-94 -96\n-100 -87\n-98 -90\n-98 -98\n-96 -99\n-90 -92\n-99 -98\n-99 -82\n-99 -98\n-91 -89\n-91 -100\n-92 -99\n-94 -91\n-94 -98\n-99 -86\n-91 -94\n-100 -89\n-99 -96\n-91 -93\n-99 -97\n-94 -90\n-90 -94\n-98 -91\n-91 -88\n-90 -80\n-93 -97\n-100 -88\n-92 -83\n-90 -99\n-92 -89\n-98 -90\n-98 -100\n-99 -100\n-97 -90\n-93 -87\n-94 -87\n-100 -92\n-98 -93\n-97 -84\n-95 -98\n-92 -91\n-96 -89\n-95 -89\n-96 -83\n-92 -91\n-96 -87\n-100 -97\n-100 -84\n-98 -87\n-91 -80\n-100 -97\n-93 -93\n-100 -99\n-100 -82\n-90 -95\n-90 -86\n-100 -87\n-97 -96\n-99 -83\n-90 -81\n-95 -97\n-91 -84\n-94 -91\n-98 -96\n-93 -85\n-93 -92\n-93 -96\n-91 -98\n-100 -91\n-98 -81\n-96 -87\n-98 -94\n-93 -92\n-95 -93\n-95 -91\n-90 -98\n-93 -93\n-91 -91\n-98 -88\n-100 -80\n-96 -91\n-100 -83\n-95 -88\n-96 -99\n-92 -82\n-94 -98\n-100 -100\n-97 -85\n-98 -83\n-97 -84\n-91 -90\n-90 -87\n-100 -87\n-97 -100\n-94 -95\n-90 -86\n-90 -94\n-98 -94\n-90 -82\n-100 -100\n-94 -84\n-93 -82\n-93 -81\n-93 -90\n-94 -89\n-93 -94\n-93 -80\n-98 -93\n-92 -91\n-97 -81\n-94 -84\n-95 -80\n-93 -85\n-90 -85\n-94 -96\n-100 -98\n-96 -86\n-96 -98\n-91 -100\n-91 -98\n-90 -83\n-95 -90\n-100 -80\n-94 -99\n-91 -92\n-96 -99\n-96 -80\n-92 -84\n-98 -99\n-96 -84\n-99 -86\n-91 -87\n-94 -96\n-92 -93\n-90 -93\n-100 -84\n-98 -81\n-96 -83\n-93 -89\n-93 -92\n-97 -87\n-96 -90\n-93 -94\n-99 -93\n-90 -99\n-98 -100\n-91 -85\n-94 -95\n-100 -96\n-96 -95\n-98 -92\n-98 -89\n-99 -94\n-99 -83\n-91 -93\n-100 -95\n-99 -97\n-94 -81\n-93 -91\n-90 -80\n-99 -93\n-95 -88\n-93 -92\n-92 -99\n-99 -85\n-93 -89\n-92 -96\n-97 -89\n-90 -92\n-95 -95\n-100 -87\n-96 -90\n-93 -94\n-92 -98\n-94 -82\n-96 -82\n-96 -91\n-93 -84\n-96 -97\n-96 -87\n-93 -86\n-91 -94\n-100 -82\n-91 -96\n-97 -98\n-90 -89\n-96 -82\n-96 -90\n-96 -87\n-99 -94\n-94 -96\n-95 -96\n-95 -96\n-94 -82\n-97 -85\n-100 -87\n-98 -85\n-99 -87\n-96 -80\n-95 -81\n-90 -80\n-95 -91\n-97 -97\n-90 -83\n-97 -80\n-91 -95\n-96 -92\n-100 -94\n", stdout="6994\n")]),

    dict(id="lr-395", num=395, part="VII", topic="loop", level=1, mode="stdin",
         title="Đường thẳng #2",
         statement=r'''
Cho `n` đường thẳng, đường thứ i có phương trình y = aᵢ·x + bᵢ với aᵢ, bᵢ nguyên. Hãy đếm số cặp
đường thẳng (i < j) **vuông góc** với nhau.

**Input:** dòng đầu chứa `n` (0 < n ≤ 10000). `n` dòng tiếp theo, mỗi dòng hai số nguyên a, b
(−1000 ≤ a, b ≤ 2000).

**Output:** số cặp đường thẳng vuông góc.
''',
         samples=1,
         starter=r'''
# Hai đường y = ax + b và y = a'x + b' vuông góc khi a * a' = -1
# Với a, a' nguyên, điều đó xảy ra khi nào? Đếm rồi tính số cặp
''',
         solution=r'''
n = int(input())
duong_1 = 0     # số đường có hệ số góc 1
am_1 = 0        # số đường có hệ số góc -1
for _ in range(n):
    a, b = map(int, input().split())
    if a == 1:
        duong_1 += 1
    elif a == -1:
        am_1 += 1
# a * a' = -1 với a, a' nguyên chỉ khi {a, a'} = {1, -1}
print(duong_1 * am_1)
''',
         hints=["Trong ví dụ có hai đường hệ số góc −1 và một đường hệ số góc 1; mỗi đường hệ số góc −1 vuông góc với đường hệ số góc 1, nên có 2 cặp.",
                "Hai đường y = ax + b và y = a'x + b' vuông góc khi a · a' = −1. Với a, a' nguyên, tích bằng −1 chỉ khi một số là 1 và số kia là −1.",
                "Đếm số đường có a = 1 và số đường có a = −1, đáp án là tích hai số đếm. Hệ số b không ảnh hưởng."],
         explain=r'''
Điều kiện vuông góc a·a' = −1 cùng với a, a' nguyên buộc {a, a'} = {1, −1}, nên mỗi đường có a = 1 ghép với
mỗi đường có a = −1 thành một cặp: tích hai số đếm. Cách này O(n), không cần duyệt mọi cặp. Các đường trùng
nhau vẫn được tính riêng từng đường (dữ liệu có thể lặp lại một đường thẳng). Lưu ý điều kiện này chỉ đúng
khi cả hai đường đều có dạng y = ax + b (không có đường thẳng đứng).
''',
         tests=[dict(stdin="3\n-1 5\n-1 3\n1 4\n", stdout="2\n"),
                dict(stdin="3\n2 1\n-2 3\n0 0\n", stdout="0\n"),
                dict(stdin="1\n1 0\n", stdout="0\n"),
                dict(stdin="4\n1 0\n1 5\n-1 2\n-1 2\n", stdout="4\n"),
                dict(stdin="2\n1 7\n1 -7\n", stdout="0\n"),
                dict(stdin="500\n0 378\n-1 -486\n1 533\n1 488\n1 703\n1 220\n-1 1356\n2 -315\n1000 1712\n-1 1924\n1 1762\n1000 164\n-1 1043\n2 841\n2 -302\n-1 1653\n1000 -655\n-1 687\n2 1082\n-1 -583\n2 -61\n1 1874\n-1 -451\n1 1908\n0 -268\n-1000 -350\n1 955\n0 -257\n2 206\n1 1160\n-1000 145\n-1 -488\n-1000 1723\n-1 1824\n2 251\n-1 -442\n1 -174\n2 667\n2 892\n1 1088\n1 -979\n1000 185\n1 181\n0 -102\n-1 1321\n1000 302\n-1 664\n1 1256\n1 255\n1 1928\n2 -843\n0 938\n-1 294\n1 1347\n1 -48\n-1000 1882\n2 -388\n-1 260\n1 603\n1 1893\n-1 1481\n2 135\n1 -921\n1 1114\n-1 -28\n-1 131\n1000 1014\n-1 4\n-1000 1304\n2 -405\n2 826\n-1000 -576\n1 585\n1000 1862\n0 1325\n1000 -2\n1 -702\n-1 388\n0 1497\n1 -486\n-1 -588\n1 1886\n1 1611\n0 1642\n-1000 941\n-1 1155\n1 1971\n0 27\n1000 170\n1 1278\n1 535\n2 241\n-1 -57\n1 1744\n-1 204\n1000 1638\n1 264\n0 -316\n-1000 524\n2 464\n-1 -467\n2 1823\n1000 253\n2 452\n1 653\n1 1049\n2 762\n1 898\n-1 533\n1 548\n2 812\n0 -796\n2 -518\n-1 202\n0 96\n1 550\n-1 -506\n1 1365\n1 600\n-1 -350\n-1 1442\n2 -414\n0 -591\n-1 -157\n1 -76\n1000 863\n1000 1197\n1 853\n-1 -236\n-1 876\n-1 428\n2 749\n-1 321\n-1 726\n1 -14\n1 1856\n1 1617\n0 1165\n1 753\n0 237\n0 939\n-1 947\n1000 1733\n0 679\n-1000 924\n1 1643\n0 10\n-1 -497\n2 460\n0 -37\n2 -417\n1000 556\n-1 967\n-1000 654\n-1 1842\n-1000 843\n1 40\n1 942\n-1 -337\n1000 806\n0 381\n1 469\n2 1481\n-1 542\n-1 1261\n0 1904\n-1 -878\n-1000 -356\n1 950\n1 1807\n1 -174\n-1 -479\n0 1054\n1 -908\n0 786\n1000 1365\n-1000 -495\n-1000 892\n1 -578\n0 -46\n2 1712\n-1 -892\n2 -478\n-1000 1718\n1 721\n2 1689\n1 500\n1 1823\n1000 -97\n1000 344\n0 629\n1 1388\n2 -816\n1 213\n1000 -959\n1000 101\n-1 -421\n0 -948\n-1000 -917\n0 1893\n2 181\n-1 1808\n2 1401\n-1000 -695\n-1000 350\n-1 1884\n-1 503\n-1 1307\n0 -852\n-1000 1391\n1000 1126\n2 -762\n-1 1060\n1 369\n1 881\n1000 -672\n1000 365\n-1 962\n1000 1082\n-1 464\n1 1048\n1000 -378\n1 -356\n0 -637\n1000 -636\n1000 -568\n-1000 776\n-1 694\n2 1704\n1000 -756\n1000 954\n-1 1823\n-1 200\n-1 -275\n1000 666\n-1 670\n-1000 1357\n0 1699\n-1 1757\n2 -579\n0 258\n-1000 -184\n1 118\n-1000 678\n2 984\n0 83\n-1 -634\n1 -24\n2 -390\n1 1677\n-1 -363\n1000 1193\n1 -523\n2 -294\n1 -287\n1 -196\n1 1557\n-1000 -636\n-1 -135\n1000 1422\n1 750\n2 960\n2 284\n-1 1294\n2 -643\n0 1672\n1 1221\n-1000 567\n0 1055\n-1 935\n1 764\n-1000 611\n0 1025\n-1 1440\n0 182\n-1 631\n0 -143\n1 895\n-1 -861\n0 561\n1 1140\n-1 -503\n1 -247\n1 -764\n1 1900\n-1 -854\n-1 1562\n-1 -761\n1000 462\n-1000 -195\n2 -834\n-1 249\n1 -805\n-1 -3\n1000 -349\n-1000 -311\n-1000 324\n1000 -595\n1000 -91\n1 459\n-1 480\n1 845\n-1000 -828\n1 -873\n-1 -716\n0 1628\n-1000 -803\n1 1025\n2 1098\n1 970\n1000 1378\n0 903\n1000 873\n-1 651\n1 674\n-1 -677\n-1 1894\n1 1604\n1000 -991\n2 -874\n-1000 723\n1 1988\n2 1764\n1 1458\n1000 559\n-1 1692\n1 -403\n2 1833\n1 207\n-1 -188\n2 -607\n0 -311\n1 1610\n2 1858\n1000 565\n1 243\n1 1510\n2 1645\n1 1517\n1 -127\n-1000 1629\n-1 1732\n0 141\n-1 1813\n1 1040\n1 122\n0 1991\n1 922\n1 1167\n1 1106\n-1 1495\n0 869\n1 683\n-1 -388\n2 1942\n1000 1876\n2 -48\n-1000 1857\n0 -239\n2 1679\n0 379\n-1 -995\n1 886\n1000 1476\n-1 1406\n2 -897\n1 98\n1000 1003\n-1 762\n1 599\n0 770\n-1 91\n1 1924\n1 1744\n-1 322\n0 1766\n1 1999\n-1 -609\n-1 1825\n2 -996\n1 -978\n-1000 -883\n0 1593\n0 -785\n-1 1634\n-1 579\n1 -223\n1 1081\n-1000 389\n-1 1955\n0 476\n0 1609\n2 1295\n1 105\n-1 -888\n1000 1734\n1 1396\n-1 684\n-1000 487\n1 -680\n-1 1279\n-1000 367\n1000 166\n1 222\n1000 151\n-1 1851\n-1 -250\n1000 355\n-1 -649\n-1 -166\n1 1862\n-1 602\n-1000 113\n2 1617\n1 256\n0 1201\n1000 -515\n-1000 1107\n1 -372\n1 479\n1000 -9\n-1 -821\n1 -575\n-1 -117\n-1000 -858\n-1000 398\n0 312\n-1000 -843\n-1 1455\n2 705\n1 974\n-1 -181\n-1 253\n-1 -899\n1 446\n2 -816\n-1000 -102\n-1 125\n0 1650\n1 -147\n-1 1730\n1 1284\n-1000 905\n-1000 -664\n2 -347\n-1 838\n1 -585\n1000 445\n-1000 1197\n-1000 276\n1 -94\n1 840\n1 1631\n1 -492\n-1 -378\n1 184\n2 1455\n-1 906\n0 -746\n1 -949\n1 1771\n-1 1469\n0 830\n1 921\n0 71\n2 600\n1 -238\n1 845\n2 491\n-1 822\n-1000 1976\n1 -483\n-1 -454\n1000 1555\n1 -861\n1000 1436\n-1 1574\n-1 552\n1 1252\n1 1203\n0 854\n1000 1902\n-1000 -576\n1 -958\n1000 -140\n-1000 -458\n1 1224\n1000 120\n0 49\n1 1663\n2 487\n1 58\n-1 1794\n1 -138\n1 -405\n1 1020\n2 807\n1 369\n-1 385\n-1 -260\n", stdout="17812\n")]),

    dict(id="lr-396", num=396, part="VII", topic="loop", level=1, mode="stdin",
         title="Đường thẳng #1",
         statement=r'''
Cho `n` đường thẳng, đường thứ i có phương trình y = aᵢ·x + bᵢ với hệ số nguyên. Hãy đếm số cặp
đường thẳng (i < j) **trùng nhau**.

**Input:** dòng đầu chứa `n` (0 < n ≤ 1000). `n` dòng tiếp theo, mỗi dòng hai số nguyên a, b cách nhau
một dấu cách (0 ≤ a, b ≤ 10000).

**Output:** một số nguyên là số cặp đường thẳng trùng nhau.
''',
         samples=1,
         starter=r'''
# Đọc n cặp (a, b) vào một list
# Đếm các cặp chỉ số i < j có cùng a và cùng b
''',
         solution=r'''
n = int(input())
ds = []
for _ in range(n):
    a, b = map(int, input().split())
    ds.append((a, b))
dem = 0
for i in range(n):
    for j in range(i + 1, n):       # mỗi cặp chỉ xét một lần
        if ds[i] == ds[j]:          # cùng a và cùng b
            dem += 1
print(dem)
''',
         hints=["Trong ví dụ ba đường y = x + 7, y = x + 5, y = 2x + 4 đôi một khác nhau, nên không có cặp nào trùng: in 0.",
                "Hai đường y = ax + b trùng nhau khi và chỉ khi cùng a và cùng b.",
                "n ≤ 1000 nên có thể duyệt mọi cặp i < j (khoảng 5·10^5 cặp). Vòng trong bắt đầu từ i + 1 để không đếm một cặp hai lần và không ghép một đường với chính nó."],
         explain=r'''
Duyệt mọi cặp i < j với n ≤ 1000 chỉ tốn khoảng 500 nghìn phép so sánh, đủ nhanh. Cho `j` chạy từ `i + 1`
giúp mỗi cặp được đếm đúng một lần. Cách nhanh hơn khi n lớn: dùng dict đếm số lần xuất hiện của từng cặp
(a, b), nhóm có c đường góp c(c − 1)/2 cặp; ví dụ 4 đường giống nhau cho 6 cặp.
''',
         tests=[dict(stdin="3\n1 7\n1 5\n2 4\n", stdout="0\n"),
                dict(stdin="4\n1 1\n1 1\n1 1\n1 1\n", stdout="6\n"),
                dict(stdin="1\n0 0\n", stdout="0\n"),
                dict(stdin="5\n3 4\n4 3\n3 4\n0 0\n4 3\n", stdout="2\n"),
                dict(stdin="3\n10000 0\n0 10000\n10000 10000\n", stdout="0\n"),
                dict(stdin="1000\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n0 5\n1000 5\n2000 5\n3000 5\n4000 5\n5000 5\n6000 5\n7000 5\n8000 5\n9000 5\n", stdout="49500\n")]),

    dict(id="lr-397", num=397, part="VII", topic="loop", level=2, mode="stdin",
         title="Đạt và dãy Fibonacci",
         statement=r'''
Đạt nhờ các bạn giải giúp một bài về dãy Fibonacci: F(1) = F(2) = 1, F(k) = F(k − 1) + F(k − 2) với k ≥ 3.
Cho `n` và `m`, hãy tính ước chung lớn nhất của F(n) và F(m), rồi lấy theo modulo 10^9 + 7.

**Input:** hai số nguyên `n` và `m` (1 ≤ n, m ≤ 10^5).

**Output:** ƯCLN(F(n), F(m)) theo modulo 10^9 + 7.
''',
         samples=1,
         starter=r'''
# Dùng tính chất ƯCLN(F(n), F(m)) = F(ƯCLN(n, m))
# Tính số Fibonacci đó, lấy modulo 10^9 + 7 ở mỗi bước
''',
         solution=r'''
import math

MOD = 10 ** 9 + 7
n, m = map(int, input().split())
g = math.gcd(n, m)          # tính chất: gcd(F(n), F(m)) = F(gcd(n, m))
a, b = 1, 1                 # F1, F2
for _ in range(g - 1):
    a, b = b, (a + b) % MOD
print(a)                    # a lúc này là F(g) theo modulo
''',
         hints=["Với n = 10, m = 20: F(10) = 55, F(20) = 6765 = 55 · 123, nên ƯCLN là 55.",
                "Không thể lấy modulo trước rồi mới tính ƯCLN: ƯCLN của các phần dư không phải là phần dư của ƯCLN. Cần một tính chất của dãy Fibonacci: ƯCLN(F(n), F(m)) = F(g) với g = ƯCLN(n, m).",
                "Tính g = gcd(n, m) bằng `math.gcd`, rồi tính F(g) bằng vòng lặp với hai biến a, b, lấy modulo 10^9 + 7 sau mỗi phép cộng."],
         explain=r'''
Dãy Fibonacci có tính chất ƯCLN(F(n), F(m)) = F(ƯCLN(n, m)) (chứng minh dựa vào F(n + m) = F(n + 1)·F(m) + F(n)·F(m − 1)
và thuật toán Euclid), nên bài quy về tính một số Fibonacci, O(g) bước. Lấy modulo trong lúc cộng là đúng vì chỉ
cần F(g) theo modulo. Python có thể tính chính xác F(100000) (khoảng 20899 chữ số) rồi dùng `math.gcd`, nhưng
chậm hơn nhiều và trong C thì không làm được; lấy modulo trước rồi mới tính ƯCLN thì cho kết quả sai.
''',
         tests=[dict(stdin="10 20\n", stdout="55\n"),
                dict(stdin="1 1\n", stdout="1\n"),
                dict(stdin="3 6\n", stdout="2\n"),
                dict(stdin="84 120\n", stdout="144\n"),
                dict(stdin="50 75\n", stdout="75025\n"),
                dict(stdin="99999 100000\n", stdout="1\n"),
                dict(stdin="60000 90000\n", stdout="393965141\n"),
                dict(stdin="100000 100000\n", stdout="911435502\n")]),

    dict(id="lr-398", num=398, part="VII", topic="expr", level=1, mode="stdin",
         title="Đạt & tập con",
         statement=r'''
Cho một tập hợp gồm `N` phần tử đôi một phân biệt. Hãy đếm số tập con của tập hợp đó (tính cả tập rỗng
và chính nó).

**Input:** một số nguyên `N` (0 ≤ N ≤ 50).

**Output:** số tập con.
''',
         samples=1,
         starter=r'''
# Mỗi phần tử có hai lựa chọn: có mặt hoặc không có mặt trong tập con
''',
         solution=r'''
n = int(input())
print(2 ** n)       # mỗi phần tử: chọn hoặc không chọn
''',
         hints=["Tập {a, b} có 4 tập con: {}, {a}, {b}, {a, b}.",
                "Mỗi phần tử có đúng 2 lựa chọn (thuộc hay không thuộc tập con), các lựa chọn độc lập nhau, nên có 2 · 2 · ... · 2 = 2^N tập con.",
                "Dùng `2 ** n`. Nhớ trường hợp N = 0: tập rỗng có đúng 1 tập con là chính nó."],
         explain=r'''
Theo quy tắc nhân, N phần tử, mỗi phần tử 2 lựa chọn, cho 2^N tập con, kể cả tập rỗng. Số nguyên Python
không giới hạn độ lớn nên `2 ** 50` tính trực tiếp được; trong C, 2^50 vượt `int` nên phải dùng
`long long` và viết `1LL << n` (viết `1 << n` sẽ tràn số khi n ≥ 31).
''',
         tests=[dict(stdin="2\n", stdout="4\n"),
                dict(stdin="0\n", stdout="1\n"),
                dict(stdin="1\n", stdout="2\n"),
                dict(stdin="10\n", stdout="1024\n"),
                dict(stdin="31\n", stdout="2147483648\n"),
                dict(stdin="50\n", stdout="1125899906842624\n")]),

    dict(id="lr-399", num=399, part="VII", topic="loop", level=2, mode="stdin",
         title="Ước số",
         statement=r'''
Cho hai số nguyên dương `n` và `k`. Xếp các ước dương của `n` theo thứ tự tăng dần, hãy in ước thứ `k`;
nếu `n` có ít hơn `k` ước thì in `-1`.

**Input:** hai số nguyên `n` và `k` cách nhau một dấu cách (1 ≤ n ≤ 10^15, 1 ≤ k ≤ 10^9).

**Output:** một số nguyên là đáp án.
''',
         samples=1,
         starter=r'''
# Tìm các ước i <= căn n và ước đối n // i tương ứng
# Ghép lại thành danh sách tăng dần rồi lấy phần tử thứ k (nếu có)
''',
         solution=r'''
n, k = map(int, input().split())
nho = []        # các ước i với i * i <= n, tăng dần
lon = []        # các ước n // i tương ứng, giảm dần
i = 1
while i * i <= n:
    if n % i == 0:
        nho.append(i)
        if i != n // i:         # tránh lặp lại căn bậc hai khi n là số chính phương
            lon.append(n // i)
    i += 1
uoc = nho + lon[::-1]
if k <= len(uoc):
    print(uoc[k - 1])
else:
    print(-1)
''',
         hints=["Với n = 4: các ước tăng dần là 1, 2, 4, ước thứ 2 là 2. Với n = 5, k = 3: 5 chỉ có 2 ước nên in −1.",
                "Duyệt i từ 1 đến n quá chậm (n tới 10^15). Các ước đi theo cặp i và n // i, trong đó i ≤ √n, nên chỉ cần duyệt i tới √n.",
                "Gom các ước nhỏ i vào một list (đã tăng dần) và các ước lớn n // i vào list khác (đang giảm dần); nối list nhỏ với list lớn đảo ngược. Cẩn thận khi i * i = n: chỉ thêm một lần."],
         explain=r'''
Mỗi ước d > √n ứng với ước n // d < √n, nên duyệt i tới √n là tìm đủ mọi ước, O(√n). Các ước nhỏ tìm được
theo thứ tự tăng, các ước lớn theo thứ tự giảm, nên `nho + lon[::-1]` là danh sách tăng dần. Lỗi hay gặp:
thêm căn bậc hai hai lần khi n là số chính phương (ví dụ n = 36 có 9 ước chứ không phải 10). Với n = 10^15,
vòng lặp cần khoảng 3·10^7 bước: C chạy kịp nhưng Python mất nhiều giây, nên các ca thử của trang dùng
n ≤ 10^12.
''',
         tests=[dict(stdin="4 2\n", stdout="2\n"),
                dict(stdin="5 3\n", stdout="-1\n"),
                dict(stdin="12 5\n", stdout="6\n"),
                dict(stdin="1 1\n", stdout="1\n"),
                dict(stdin="1 2\n", stdout="-1\n"),
                dict(stdin="36 5\n", stdout="6\n"),
                dict(stdin="36 9\n", stdout="36\n"),
                dict(stdin="1000000000000 100\n", stdout="6400000\n"),
                dict(stdin="999999999989 2\n", stdout="999999999989\n")]),
]

PROBLEMS += [
    dict(id="lr-400", num=400, part="VII", topic="expr", level=1, mode="stdin",
         title="Tùng & kẹo",
         statement=r'''
Tùng đứng ở vị trí 0, kho kẹo ở vị trí `n` trên một đường thẳng. Mỗi lần dịch chuyển, từ vị trí `x`
Tùng có thể tới một trong các vị trí x + 1, x + 2, x + 3, x + 4 hoặc x + 5. Hãy tìm số lần dịch chuyển
ít nhất để Tùng tới đúng kho kẹo.

**Input:** một số nguyên `n` (1 ≤ n ≤ 10^6).

**Output:** một số nguyên là số lần dịch chuyển ít nhất.
''',
         samples=1,
         starter=r'''
# Mỗi lần đi xa nhất 5 bước: cần ít nhất bao nhiêu lần để đi được quãng đường n?
''',
         solution=r'''
n = int(input())
# Đi 5 bước mỗi lần, lần cuối đi phần còn lại: số lần = n / 5 làm tròn lên
print((n + 4) // 5)
''',
         hints=["Với n = 12: đi 5 + 5 + 2 = 12, mất 3 lần. Hai lần chỉ đi được tối đa 10 < 12 nên không đủ.",
                "Mỗi lần đi tối đa 5 nên k lần đi tối đa 5k; cần 5k ≥ n. Số lần ít nhất là n / 5 làm tròn lên, và luôn đạt được: đi 5 cho tới khi phần còn lại không quá 5.",
                "Làm tròn lên với số nguyên dương: `(n + 4) // 5`, hoặc `n // 5` rồi cộng thêm 1 nếu `n % 5 != 0`. Tránh dùng `n / 5` (số thực)."],
         explain=r'''
Chặn dưới: k lần đi được nhiều nhất 5k nên k ≥ n/5; chặn trên: đi 5 bước liên tục rồi bù phần dư bằng một
lần đi ngắn hơn. Vì vậy đáp án là ⌈n/5⌉ = `(n + 4) // 5`, tính trong O(1). Lỗi hay gặp: viết `n // 5`
(thiếu một lần khi n không chia hết cho 5) hoặc `n // 5 + 1` (thừa một lần khi n chia hết cho 5).
''',
         tests=[dict(stdin="12\n", stdout="3\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="5\n", stdout="1\n"),
                dict(stdin="6\n", stdout="2\n"),
                dict(stdin="10\n", stdout="2\n"),
                dict(stdin="999999\n", stdout="200000\n"),
                dict(stdin="1000000\n", stdout="200000\n")]),

    dict(id="lr-401", num=401, part="VII", topic="loop", level=2, mode="stdin",
         title="Tùng & sách",
         statement=r'''
Quyển sách của Tùng có `n` trang nhưng chưa được đánh số. Tùng đánh số các trang lần lượt từ 1 đến `n`.
Hỏi Tùng phải viết tất cả bao nhiêu chữ số?

**Input:** một số nguyên `n` (1 ≤ n ≤ 10^9).

**Output:** tổng số chữ số Tùng phải viết.
''',
         samples=1,
         starter=r'''
# Chia các số 1..n thành nhóm có 1 chữ số, 2 chữ số, 3 chữ số, ...
# Cộng (số lượng số trong nhóm) * (số chữ số của nhóm)
''',
         solution=r'''
n = int(input())
tong = 0
so_chu_so = 1
dau = 1                             # số nhỏ nhất có so_chu_so chữ số
while dau <= n:
    cuoi = min(n, dau * 10 - 1)     # số lớn nhất của nhóm, không vượt n
    tong += (cuoi - dau + 1) * so_chu_so
    dau *= 10
    so_chu_so += 1
print(tong)
''',
         hints=["Với n = 13: các trang 1..9 cần 9 chữ số, các trang 10..13 cần 4 · 2 = 8 chữ số, tổng 17.",
                "n tới 10^9 nên không nên duyệt từng trang. Gom theo số chữ số: 1..9 (9 số, 1 chữ số), 10..99 (90 số, 2 chữ số), 100..999 (900 số, 3 chữ số), ...",
                "Dùng biến `dau` = 1, 10, 100, ... là số đầu của mỗi nhóm; số cuối của nhóm là `min(n, dau * 10 - 1)`. Cộng số lượng số trong nhóm nhân số chữ số, dừng khi `dau > n`."],
         explain=r'''
Mỗi nhóm số có cùng số chữ số được cộng một lần, nhóm cuối bị cắt tại n bằng `min`, nên vòng lặp chỉ chạy
tối đa 10 lần. Duyệt từng trang và đếm `len(str(i))` cũng đúng nhưng 10^9 lần lặp thì quá chậm. Kiểm tra
biên: n = 9 cho 9, n = 10 cho 11, n = 100 cho 9 + 180 + 3 = 192.
''',
         tests=[dict(stdin="13\n", stdout="17\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="9\n", stdout="9\n"),
                dict(stdin="10\n", stdout="11\n"),
                dict(stdin="100\n", stdout="192\n"),
                dict(stdin="123456789\n", stdout="999999999\n"),
                dict(stdin="1000000000\n", stdout="8888888899\n")]),

    dict(id="lr-402", num=402, part="VII", topic="algo", level=3, mode="stdin",
         title="Đường thẳng (khó)",
         statement=r'''
Cho 3 đường thẳng y = a1·x + b1, y = a2·x + b2, y = a3·x + b3. Hãy tìm các giao điểm (khác nhau) của
chúng.

- Nếu có vô số giao điểm (có ít nhất hai đường thẳng trùng nhau), chỉ in `oo`.
- Ngược lại, dòng đầu in số giao điểm khác nhau; mỗi dòng tiếp theo in tọa độ `x y` của một giao điểm,
  làm tròn đúng 2 chữ số sau dấu thập phân. Các giao điểm xếp tăng dần theo x, cùng x thì theo y.
  Nếu một tọa độ sau khi làm tròn bằng 0 thì in `0.00` (không in `-0.00`).

**Input:** 6 số nguyên a1, b1, a2, b2, a3, b3 (−1000 ≤ a1, b1, a2, b2, a3, b3 ≤ 1000).

**Output:** như mô tả ở trên.
''',
         samples=1,
         starter=r'''
# Nếu có hai đường trùng nhau: in "oo"
# Ngược lại: với mỗi cặp đường khác hệ số góc, tính giao điểm; bỏ điểm trùng, sắp xếp rồi in
''',
         solution=r'''
import math

def dinh_dang(v):
    s = f"{v:.2f}"
    if s == "-0.00":                # số âm rất nhỏ làm tròn thành 0
        s = "0.00"
    return s

a1, b1, a2, b2, a3, b3 = map(int, input().split())
ds = [(a1, b1), (a2, b2), (a3, b3)]

vo_so = False
for i in range(3):
    for j in range(i + 1, 3):
        if ds[i] == ds[j]:          # hai đường trùng nhau
            vo_so = True

if vo_so:
    print("oo")
else:
    diem = []
    for i in range(3):
        for j in range(i + 1, 3):
            a, b = ds[i]
            c, d = ds[j]
            if a != c:              # khác hệ số góc thì cắt nhau tại đúng một điểm
                # x = (d - b) / (a - c), giữ dạng phân số tối giản tu / mau với mau > 0
                tu, mau = d - b, a - c
                if mau < 0:
                    tu, mau = -tu, -mau
                g = math.gcd(abs(tu), mau)
                tu, mau = tu // g, mau // g
                tu_y = a * tu + b * mau             # y = a * x + b = tu_y / mau
                if (tu, mau, tu_y) not in diem:     # ba đường đồng quy: chỉ giữ một điểm
                    diem.append((tu, mau, tu_y))
    diem.sort(key=lambda p: (p[0] / p[1], p[2] / p[1]))
    print(len(diem))
    for tu, mau, tu_y in diem:
        print(dinh_dang(tu / mau), dinh_dang(tu_y / mau))
''',
         hints=["Trong ví dụ, hai đường đầu đều là y = 4x + 1 nên trùng nhau, có vô số giao điểm: in `oo`. Nếu không có hai đường nào trùng nhau thì số giao điểm khác nhau chỉ có thể là 0, 1, 2 hoặc 3.",
                "Hai đường y = ax + b và y = cx + d với a ≠ c cắt nhau tại x = (d − b)/(a − c), y = a·x + b; nếu a = c (và b ≠ d) thì song song, không có giao điểm. Ba đường có thể cùng đi qua một điểm, khi đó ba cặp cho cùng một giao điểm, phải bỏ điểm trùng.",
                "Để so sánh hai giao điểm cho chính xác, lưu x dưới dạng phân số tối giản `tu / mau` (mẫu dương, rút gọn bằng `math.gcd`); khi đó y = (a·tu + b·mau)/mau. Hai điểm trùng nhau khi bộ `(tu, mau, tu_y)` giống nhau.",
                "Sắp xếp theo giá trị x rồi y, in bằng `f\"{v:.2f}\"`. Chú ý số như −0.001 in ra `-0.00`, cần đổi thành `0.00`; còn `0 / (-3)` trong Python cho `-0.0`, nên giữ mẫu số dương."],
         explain=r'''
Có vô số giao điểm chỉ khi hai đường trùng nhau; ngoài ra mỗi cặp khác hệ số góc cho đúng một giao điểm.
Lưu tọa độ bằng phân số nguyên tối giản giúp phát hiện điểm trùng (ba đường đồng quy) mà không lo sai số số
thực; chỉ khi in mới đổi sang số thực. Vì mỗi hai giao điểm cùng nằm trên một đường thẳng không thẳng đứng,
hai điểm khác nhau không thể có cùng x, nên sắp theo x là đủ. Sách không nói rõ cách in nhiều giao điểm; ở
đây mỗi điểm nằm trên một dòng, và quy ước không in `-0.00` để kết quả là duy nhất.
''',
         tests=[dict(stdin="4 1 4 1 2 7\n", stdout="oo\n"),
                dict(stdin="1 0 -1 0 2 0\n", stdout="1\n0.00 0.00\n"),
                dict(stdin="1 0 -1 2 0 0\n", stdout="3\n0.00 0.00\n1.00 1.00\n2.00 0.00\n"),
                dict(stdin="2 1 2 3 2 -5\n", stdout="0\n"),
                dict(stdin="1 1 1 5 -1 0\n", stdout="2\n-2.50 2.50\n-0.50 0.50\n"),
                dict(stdin="3 1 -1 2 0 0\n", stdout="3\n-0.33 0.00\n0.25 1.75\n2.00 0.00\n"),
                dict(stdin="1000 1 0 0 -1000 -1\n", stdout="1\n0.00 0.00\n"),
                dict(stdin="1 2 1 2 1 2\n", stdout="oo\n"),
                dict(stdin="0 5 1 0 0 5\n", stdout="oo\n"),
                dict(stdin="7 0 -3 1 0 0\n", stdout="3\n0.00 0.00\n0.10 0.70\n0.33 0.00\n")]),

    dict(id="lr-403", num=403, part="VII", topic="cond", level=1, mode="stdin",
         title="Đường thẳng #2",
         statement=r'''
Cho đường thẳng y = ax + b và điểm A(x0, y0). Hãy kiểm tra đường thẳng có đi qua A hay không.

**Input:** 4 số nguyên a, b, x0, y0 (−1000000 ≤ a, b, x0, y0 ≤ 1000000).

**Output:** `CO` nếu đường thẳng đi qua A, ngược lại in `KHONG`.
''',
         samples=1,
         starter=r'''
# Thay x0 vào phương trình đường thẳng và so sánh với y0
''',
         solution=r'''
a, b, x0, y0 = map(int, input().split())
if a * x0 + b == y0:
    print("CO")
else:
    print("KHONG")
''',
         hints=["Với a = 2, b = 7, A(3, 13): 2 · 3 + 7 = 13 đúng bằng y0, nên đường thẳng đi qua A.",
                "Điểm A nằm trên đường thẳng khi tọa độ của nó thỏa phương trình: a·x0 + b = y0.",
                "Mọi số đều nguyên nên so sánh bằng `==` là chính xác, không cần số thực."],
         explain=r'''
Một điểm thuộc đường thẳng khi và chỉ khi tọa độ thỏa phương trình, nên chỉ cần một phép so sánh số nguyên.
Trong C, `a * x0` có thể tới 10^12, vượt `int`, phải dùng `long long`; Python không gặp vấn đề tràn số.
Tránh chuyển sang số thực (ví dụ tính (y0 − b)/a): vừa có thể chia cho 0 khi a = 0, vừa có sai số.
''',
         tests=[dict(stdin="2 7 3 13\n", stdout="CO\n"),
                dict(stdin="2 7 3 12\n", stdout="KHONG\n"),
                dict(stdin="0 5 -1000000 5\n", stdout="CO\n"),
                dict(stdin="0 0 0 0\n", stdout="CO\n"),
                dict(stdin="1000000 1000000 -1 0\n", stdout="CO\n"),
                dict(stdin="-1000000 -1000000 1000000 -1000000\n", stdout="KHONG\n")]),

    dict(id="lr-404", num=404, part="VII", topic="loop", level=2, mode="stdin",
         title="Đường thẳng #3",
         statement=r'''
Cho `n` điểm trên mặt phẳng tọa độ (có thể có điểm trùng nhau). Hỏi có **đúng một** đường thẳng đi qua
tất cả các điểm đó không? Lưu ý: nếu mọi điểm trùng nhau (kể cả khi n = 1) thì có vô số đường thẳng đi qua
chúng, nên câu trả lời là `KHONG`.

**Input:** dòng đầu chứa `n` (1 ≤ n ≤ 100000). `n` dòng sau, mỗi dòng hai số nguyên x[i], y[i] là tọa độ
điểm thứ i (−1000000 ≤ x[i], y[i] ≤ 1000000).

**Output:** `CO` nếu có đúng một đường thẳng như vậy, ngược lại in `KHONG`.
''',
         samples=1,
         starter=r'''
# Tìm một điểm khác điểm đầu tiên; nếu không có thì in KHONG
# Kiểm tra mọi điểm có thẳng hàng với hai điểm đó không (dùng tích có hướng)
''',
         solution=r'''
n = int(input())
diem = []
for _ in range(n):
    x, y = map(int, input().split())
    diem.append((x, y))

x0, y0 = diem[0]
khac = -1                       # vị trí một điểm khác điểm đầu tiên
for i in range(1, n):
    if diem[i] != diem[0]:
        khac = i
        break

if khac == -1:
    print("KHONG")              # mọi điểm trùng nhau: vô số đường thẳng
else:
    dx = diem[khac][0] - x0
    dy = diem[khac][1] - y0
    thang_hang = True
    for x, y in diem:
        # tích có hướng bằng 0  <=>  (x, y) nằm trên đường thẳng qua hai điểm đã chọn
        if dx * (y - y0) - dy * (x - x0) != 0:
            thang_hang = False
            break
    print("CO" if thang_hang else "KHONG")
''',
         hints=["Ba điểm (0, 0), (1, 1), (2, 2) cùng nằm trên đường y = x, và đó là đường thẳng duy nhất qua chúng: in CO.",
                "Hai điểm phân biệt xác định đúng một đường thẳng. Vậy chọn điểm đầu P và một điểm Q khác P; nếu không tìm được Q (mọi điểm trùng nhau) thì có vô số đường thẳng, in KHONG.",
                "Điểm M nằm trên đường thẳng PQ khi tích có hướng (Q − P) × (M − P) = dx·(y − y0) − dy·(x − x0) bằng 0. Dùng phép nhân số nguyên thay cho so sánh hệ số góc bằng phép chia (tránh chia cho 0 khi đường thẳng đứng và tránh sai số)."],
         explain=r'''
Hai điểm phân biệt xác định duy nhất một đường thẳng, nên đáp án là CO khi và chỉ khi có ít nhất hai điểm
phân biệt và mọi điểm thẳng hàng với chúng. Tích có hướng chỉ dùng số nguyên nên chính xác, và xử lý được
đường thẳng đứng (dx = 0) mà công thức hệ số góc dy/dx không làm được. Trong C, tích tới cỡ 4·10^12 cần
`long long`. Đề hỏi "đúng một đường thẳng" nên trường hợp mọi điểm trùng nhau (kể cả n = 1) được quy ước là
KHONG.
''',
         tests=[dict(stdin="3\n0 0\n1 1\n2 2\n", stdout="CO\n"),
                dict(stdin="3\n0 0\n1 1\n2 3\n", stdout="KHONG\n"),
                dict(stdin="1\n5 5\n", stdout="KHONG\n"),
                dict(stdin="2\n0 0\n3 -7\n", stdout="CO\n"),
                dict(stdin="3\n4 4\n4 4\n4 4\n", stdout="KHONG\n"),
                dict(stdin="4\n1 1\n1 1\n2 5\n3 9\n", stdout="CO\n"),
                dict(stdin="3\n2 -1000000\n2 0\n2 1000000\n", stdout="CO\n"),
                dict(stdin="1000\n-500 -1507\n-499 -1504\n-498 -1501\n-497 -1498\n-496 -1495\n-495 -1492\n-494 -1489\n-493 -1486\n-492 -1483\n-491 -1480\n-490 -1477\n-489 -1474\n-488 -1471\n-487 -1468\n-486 -1465\n-485 -1462\n-484 -1459\n-483 -1456\n-482 -1453\n-481 -1450\n-480 -1447\n-479 -1444\n-478 -1441\n-477 -1438\n-476 -1435\n-475 -1432\n-474 -1429\n-473 -1426\n-472 -1423\n-471 -1420\n-470 -1417\n-469 -1414\n-468 -1411\n-467 -1408\n-466 -1405\n-465 -1402\n-464 -1399\n-463 -1396\n-462 -1393\n-461 -1390\n-460 -1387\n-459 -1384\n-458 -1381\n-457 -1378\n-456 -1375\n-455 -1372\n-454 -1369\n-453 -1366\n-452 -1363\n-451 -1360\n-450 -1357\n-449 -1354\n-448 -1351\n-447 -1348\n-446 -1345\n-445 -1342\n-444 -1339\n-443 -1336\n-442 -1333\n-441 -1330\n-440 -1327\n-439 -1324\n-438 -1321\n-437 -1318\n-436 -1315\n-435 -1312\n-434 -1309\n-433 -1306\n-432 -1303\n-431 -1300\n-430 -1297\n-429 -1294\n-428 -1291\n-427 -1288\n-426 -1285\n-425 -1282\n-424 -1279\n-423 -1276\n-422 -1273\n-421 -1270\n-420 -1267\n-419 -1264\n-418 -1261\n-417 -1258\n-416 -1255\n-415 -1252\n-414 -1249\n-413 -1246\n-412 -1243\n-411 -1240\n-410 -1237\n-409 -1234\n-408 -1231\n-407 -1228\n-406 -1225\n-405 -1222\n-404 -1219\n-403 -1216\n-402 -1213\n-401 -1210\n-400 -1207\n-399 -1204\n-398 -1201\n-397 -1198\n-396 -1195\n-395 -1192\n-394 -1189\n-393 -1186\n-392 -1183\n-391 -1180\n-390 -1177\n-389 -1174\n-388 -1171\n-387 -1168\n-386 -1165\n-385 -1162\n-384 -1159\n-383 -1156\n-382 -1153\n-381 -1150\n-380 -1147\n-379 -1144\n-378 -1141\n-377 -1138\n-376 -1135\n-375 -1132\n-374 -1129\n-373 -1126\n-372 -1123\n-371 -1120\n-370 -1117\n-369 -1114\n-368 -1111\n-367 -1108\n-366 -1105\n-365 -1102\n-364 -1099\n-363 -1096\n-362 -1093\n-361 -1090\n-360 -1087\n-359 -1084\n-358 -1081\n-357 -1078\n-356 -1075\n-355 -1072\n-354 -1069\n-353 -1066\n-352 -1063\n-351 -1060\n-350 -1057\n-349 -1054\n-348 -1051\n-347 -1048\n-346 -1045\n-345 -1042\n-344 -1039\n-343 -1036\n-342 -1033\n-341 -1030\n-340 -1027\n-339 -1024\n-338 -1021\n-337 -1018\n-336 -1015\n-335 -1012\n-334 -1009\n-333 -1006\n-332 -1003\n-331 -1000\n-330 -997\n-329 -994\n-328 -991\n-327 -988\n-326 -985\n-325 -982\n-324 -979\n-323 -976\n-322 -973\n-321 -970\n-320 -967\n-319 -964\n-318 -961\n-317 -958\n-316 -955\n-315 -952\n-314 -949\n-313 -946\n-312 -943\n-311 -940\n-310 -937\n-309 -934\n-308 -931\n-307 -928\n-306 -925\n-305 -922\n-304 -919\n-303 -916\n-302 -913\n-301 -910\n-300 -907\n-299 -904\n-298 -901\n-297 -898\n-296 -895\n-295 -892\n-294 -889\n-293 -886\n-292 -883\n-291 -880\n-290 -877\n-289 -874\n-288 -871\n-287 -868\n-286 -865\n-285 -862\n-284 -859\n-283 -856\n-282 -853\n-281 -850\n-280 -847\n-279 -844\n-278 -841\n-277 -838\n-276 -835\n-275 -832\n-274 -829\n-273 -826\n-272 -823\n-271 -820\n-270 -817\n-269 -814\n-268 -811\n-267 -808\n-266 -805\n-265 -802\n-264 -799\n-263 -796\n-262 -793\n-261 -790\n-260 -787\n-259 -784\n-258 -781\n-257 -778\n-256 -775\n-255 -772\n-254 -769\n-253 -766\n-252 -763\n-251 -760\n-250 -757\n-249 -754\n-248 -751\n-247 -748\n-246 -745\n-245 -742\n-244 -739\n-243 -736\n-242 -733\n-241 -730\n-240 -727\n-239 -724\n-238 -721\n-237 -718\n-236 -715\n-235 -712\n-234 -709\n-233 -706\n-232 -703\n-231 -700\n-230 -697\n-229 -694\n-228 -691\n-227 -688\n-226 -685\n-225 -682\n-224 -679\n-223 -676\n-222 -673\n-221 -670\n-220 -667\n-219 -664\n-218 -661\n-217 -658\n-216 -655\n-215 -652\n-214 -649\n-213 -646\n-212 -643\n-211 -640\n-210 -637\n-209 -634\n-208 -631\n-207 -628\n-206 -625\n-205 -622\n-204 -619\n-203 -616\n-202 -613\n-201 -610\n-200 -607\n-199 -604\n-198 -601\n-197 -598\n-196 -595\n-195 -592\n-194 -589\n-193 -586\n-192 -583\n-191 -580\n-190 -577\n-189 -574\n-188 -571\n-187 -568\n-186 -565\n-185 -562\n-184 -559\n-183 -556\n-182 -553\n-181 -550\n-180 -547\n-179 -544\n-178 -541\n-177 -538\n-176 -535\n-175 -532\n-174 -529\n-173 -526\n-172 -523\n-171 -520\n-170 -517\n-169 -514\n-168 -511\n-167 -508\n-166 -505\n-165 -502\n-164 -499\n-163 -496\n-162 -493\n-161 -490\n-160 -487\n-159 -484\n-158 -481\n-157 -478\n-156 -475\n-155 -472\n-154 -469\n-153 -466\n-152 -463\n-151 -460\n-150 -457\n-149 -454\n-148 -451\n-147 -448\n-146 -445\n-145 -442\n-144 -439\n-143 -436\n-142 -433\n-141 -430\n-140 -427\n-139 -424\n-138 -421\n-137 -418\n-136 -415\n-135 -412\n-134 -409\n-133 -406\n-132 -403\n-131 -400\n-130 -397\n-129 -394\n-128 -391\n-127 -388\n-126 -385\n-125 -382\n-124 -379\n-123 -376\n-122 -373\n-121 -370\n-120 -367\n-119 -364\n-118 -361\n-117 -358\n-116 -355\n-115 -352\n-114 -349\n-113 -346\n-112 -343\n-111 -340\n-110 -337\n-109 -334\n-108 -331\n-107 -328\n-106 -325\n-105 -322\n-104 -319\n-103 -316\n-102 -313\n-101 -310\n-100 -307\n-99 -304\n-98 -301\n-97 -298\n-96 -295\n-95 -292\n-94 -289\n-93 -286\n-92 -283\n-91 -280\n-90 -277\n-89 -274\n-88 -271\n-87 -268\n-86 -265\n-85 -262\n-84 -259\n-83 -256\n-82 -253\n-81 -250\n-80 -247\n-79 -244\n-78 -241\n-77 -238\n-76 -235\n-75 -232\n-74 -229\n-73 -226\n-72 -223\n-71 -220\n-70 -217\n-69 -214\n-68 -211\n-67 -208\n-66 -205\n-65 -202\n-64 -199\n-63 -196\n-62 -193\n-61 -190\n-60 -187\n-59 -184\n-58 -181\n-57 -178\n-56 -175\n-55 -172\n-54 -169\n-53 -166\n-52 -163\n-51 -160\n-50 -157\n-49 -154\n-48 -151\n-47 -148\n-46 -145\n-45 -142\n-44 -139\n-43 -136\n-42 -133\n-41 -130\n-40 -127\n-39 -124\n-38 -121\n-37 -118\n-36 -115\n-35 -112\n-34 -109\n-33 -106\n-32 -103\n-31 -100\n-30 -97\n-29 -94\n-28 -91\n-27 -88\n-26 -85\n-25 -82\n-24 -79\n-23 -76\n-22 -73\n-21 -70\n-20 -67\n-19 -64\n-18 -61\n-17 -58\n-16 -55\n-15 -52\n-14 -49\n-13 -46\n-12 -43\n-11 -40\n-10 -37\n-9 -34\n-8 -31\n-7 -28\n-6 -25\n-5 -22\n-4 -19\n-3 -16\n-2 -13\n-1 -10\n0 -7\n1 -4\n2 -1\n3 2\n4 5\n5 8\n6 11\n7 14\n8 17\n9 20\n10 23\n11 26\n12 29\n13 32\n14 35\n15 38\n16 41\n17 44\n18 47\n19 50\n20 53\n21 56\n22 59\n23 62\n24 65\n25 68\n26 71\n27 74\n28 77\n29 80\n30 83\n31 86\n32 89\n33 92\n34 95\n35 98\n36 101\n37 104\n38 107\n39 110\n40 113\n41 116\n42 119\n43 122\n44 125\n45 128\n46 131\n47 134\n48 137\n49 140\n50 143\n51 146\n52 149\n53 152\n54 155\n55 158\n56 161\n57 164\n58 167\n59 170\n60 173\n61 176\n62 179\n63 182\n64 185\n65 188\n66 191\n67 194\n68 197\n69 200\n70 203\n71 206\n72 209\n73 212\n74 215\n75 218\n76 221\n77 224\n78 227\n79 230\n80 233\n81 236\n82 239\n83 242\n84 245\n85 248\n86 251\n87 254\n88 257\n89 260\n90 263\n91 266\n92 269\n93 272\n94 275\n95 278\n96 281\n97 284\n98 287\n99 290\n100 293\n101 296\n102 299\n103 302\n104 305\n105 308\n106 311\n107 314\n108 317\n109 320\n110 323\n111 326\n112 329\n113 332\n114 335\n115 338\n116 341\n117 344\n118 347\n119 350\n120 353\n121 356\n122 359\n123 362\n124 365\n125 368\n126 371\n127 374\n128 377\n129 380\n130 383\n131 386\n132 389\n133 392\n134 395\n135 398\n136 401\n137 404\n138 407\n139 410\n140 413\n141 416\n142 419\n143 422\n144 425\n145 428\n146 431\n147 434\n148 437\n149 440\n150 443\n151 446\n152 449\n153 452\n154 455\n155 458\n156 461\n157 464\n158 467\n159 470\n160 473\n161 476\n162 479\n163 482\n164 485\n165 488\n166 491\n167 494\n168 497\n169 500\n170 503\n171 506\n172 509\n173 512\n174 515\n175 518\n176 521\n177 524\n178 527\n179 530\n180 533\n181 536\n182 539\n183 542\n184 545\n185 548\n186 551\n187 554\n188 557\n189 560\n190 563\n191 566\n192 569\n193 572\n194 575\n195 578\n196 581\n197 584\n198 587\n199 590\n200 593\n201 596\n202 599\n203 602\n204 605\n205 608\n206 611\n207 614\n208 617\n209 620\n210 623\n211 626\n212 629\n213 632\n214 635\n215 638\n216 641\n217 644\n218 647\n219 650\n220 653\n221 656\n222 659\n223 662\n224 665\n225 668\n226 671\n227 674\n228 677\n229 680\n230 683\n231 686\n232 689\n233 692\n234 695\n235 698\n236 701\n237 704\n238 707\n239 710\n240 713\n241 716\n242 719\n243 722\n244 725\n245 728\n246 731\n247 734\n248 737\n249 740\n250 743\n251 746\n252 749\n253 752\n254 755\n255 758\n256 761\n257 764\n258 767\n259 770\n260 773\n261 776\n262 779\n263 782\n264 785\n265 788\n266 791\n267 794\n268 797\n269 800\n270 803\n271 806\n272 809\n273 812\n274 815\n275 818\n276 821\n277 824\n278 827\n279 830\n280 833\n281 836\n282 839\n283 842\n284 845\n285 848\n286 851\n287 854\n288 857\n289 860\n290 863\n291 866\n292 869\n293 872\n294 875\n295 878\n296 881\n297 884\n298 887\n299 890\n300 893\n301 896\n302 899\n303 902\n304 905\n305 908\n306 911\n307 914\n308 917\n309 920\n310 923\n311 926\n312 929\n313 932\n314 935\n315 938\n316 941\n317 944\n318 947\n319 950\n320 953\n321 956\n322 959\n323 962\n324 965\n325 968\n326 971\n327 974\n328 977\n329 980\n330 983\n331 986\n332 989\n333 992\n334 995\n335 998\n336 1001\n337 1004\n338 1007\n339 1010\n340 1013\n341 1016\n342 1019\n343 1022\n344 1025\n345 1028\n346 1031\n347 1034\n348 1037\n349 1040\n350 1043\n351 1046\n352 1049\n353 1052\n354 1055\n355 1058\n356 1061\n357 1064\n358 1067\n359 1070\n360 1073\n361 1076\n362 1079\n363 1082\n364 1085\n365 1088\n366 1091\n367 1094\n368 1097\n369 1100\n370 1103\n371 1106\n372 1109\n373 1112\n374 1115\n375 1118\n376 1121\n377 1124\n378 1127\n379 1130\n380 1133\n381 1136\n382 1139\n383 1142\n384 1145\n385 1148\n386 1151\n387 1154\n388 1157\n389 1160\n390 1163\n391 1166\n392 1169\n393 1172\n394 1175\n395 1178\n396 1181\n397 1184\n398 1187\n399 1190\n400 1193\n401 1196\n402 1199\n403 1202\n404 1205\n405 1208\n406 1211\n407 1214\n408 1217\n409 1220\n410 1223\n411 1226\n412 1229\n413 1232\n414 1235\n415 1238\n416 1241\n417 1244\n418 1247\n419 1250\n420 1253\n421 1256\n422 1259\n423 1262\n424 1265\n425 1268\n426 1271\n427 1274\n428 1277\n429 1280\n430 1283\n431 1286\n432 1289\n433 1292\n434 1295\n435 1298\n436 1301\n437 1304\n438 1307\n439 1310\n440 1313\n441 1316\n442 1319\n443 1322\n444 1325\n445 1328\n446 1331\n447 1334\n448 1337\n449 1340\n450 1343\n451 1346\n452 1349\n453 1352\n454 1355\n455 1358\n456 1361\n457 1364\n458 1367\n459 1370\n460 1373\n461 1376\n462 1379\n463 1382\n464 1385\n465 1388\n466 1391\n467 1394\n468 1397\n469 1400\n470 1403\n471 1406\n472 1409\n473 1412\n474 1415\n475 1418\n476 1421\n477 1424\n478 1427\n479 1430\n480 1433\n481 1436\n482 1439\n483 1442\n484 1445\n485 1448\n486 1451\n487 1454\n488 1457\n489 1460\n490 1463\n491 1466\n492 1469\n493 1472\n494 1475\n495 1478\n496 1481\n497 1484\n498 1487\n499 1490\n", stdout="CO\n"),
                dict(stdin="1000\n-500 -1507\n-499 -1504\n-498 -1501\n-497 -1498\n-496 -1495\n-495 -1492\n-494 -1489\n-493 -1486\n-492 -1483\n-491 -1480\n-490 -1477\n-489 -1474\n-488 -1471\n-487 -1468\n-486 -1465\n-485 -1462\n-484 -1459\n-483 -1456\n-482 -1453\n-481 -1450\n-480 -1447\n-479 -1444\n-478 -1441\n-477 -1438\n-476 -1435\n-475 -1432\n-474 -1429\n-473 -1426\n-472 -1423\n-471 -1420\n-470 -1417\n-469 -1414\n-468 -1411\n-467 -1408\n-466 -1405\n-465 -1402\n-464 -1399\n-463 -1396\n-462 -1393\n-461 -1390\n-460 -1387\n-459 -1384\n-458 -1381\n-457 -1378\n-456 -1375\n-455 -1372\n-454 -1369\n-453 -1366\n-452 -1363\n-451 -1360\n-450 -1357\n-449 -1354\n-448 -1351\n-447 -1348\n-446 -1345\n-445 -1342\n-444 -1339\n-443 -1336\n-442 -1333\n-441 -1330\n-440 -1327\n-439 -1324\n-438 -1321\n-437 -1318\n-436 -1315\n-435 -1312\n-434 -1309\n-433 -1306\n-432 -1303\n-431 -1300\n-430 -1297\n-429 -1294\n-428 -1291\n-427 -1288\n-426 -1285\n-425 -1282\n-424 -1279\n-423 -1276\n-422 -1273\n-421 -1270\n-420 -1267\n-419 -1264\n-418 -1261\n-417 -1258\n-416 -1255\n-415 -1252\n-414 -1249\n-413 -1246\n-412 -1243\n-411 -1240\n-410 -1237\n-409 -1234\n-408 -1231\n-407 -1228\n-406 -1225\n-405 -1222\n-404 -1219\n-403 -1216\n-402 -1213\n-401 -1210\n-400 -1207\n-399 -1204\n-398 -1201\n-397 -1198\n-396 -1195\n-395 -1192\n-394 -1189\n-393 -1186\n-392 -1183\n-391 -1180\n-390 -1177\n-389 -1174\n-388 -1171\n-387 -1168\n-386 -1165\n-385 -1162\n-384 -1159\n-383 -1156\n-382 -1153\n-381 -1150\n-380 -1147\n-379 -1144\n-378 -1141\n-377 -1138\n-376 -1135\n-375 -1132\n-374 -1129\n-373 -1126\n-372 -1123\n-371 -1120\n-370 -1117\n-369 -1114\n-368 -1111\n-367 -1108\n-366 -1105\n-365 -1102\n-364 -1099\n-363 -1096\n-362 -1093\n-361 -1090\n-360 -1087\n-359 -1084\n-358 -1081\n-357 -1078\n-356 -1075\n-355 -1072\n-354 -1069\n-353 -1066\n-352 -1063\n-351 -1060\n-350 -1057\n-349 -1054\n-348 -1051\n-347 -1048\n-346 -1045\n-345 -1042\n-344 -1039\n-343 -1036\n-342 -1033\n-341 -1030\n-340 -1027\n-339 -1024\n-338 -1021\n-337 -1018\n-336 -1015\n-335 -1012\n-334 -1009\n-333 -1006\n-332 -1003\n-331 -1000\n-330 -997\n-329 -994\n-328 -991\n-327 -988\n-326 -985\n-325 -982\n-324 -979\n-323 -976\n-322 -973\n-321 -970\n-320 -967\n-319 -964\n-318 -961\n-317 -958\n-316 -955\n-315 -952\n-314 -949\n-313 -946\n-312 -943\n-311 -940\n-310 -937\n-309 -934\n-308 -931\n-307 -928\n-306 -925\n-305 -922\n-304 -919\n-303 -916\n-302 -913\n-301 -910\n-300 -907\n-299 -904\n-298 -901\n-297 -898\n-296 -895\n-295 -892\n-294 -889\n-293 -886\n-292 -883\n-291 -880\n-290 -877\n-289 -874\n-288 -871\n-287 -868\n-286 -865\n-285 -862\n-284 -859\n-283 -856\n-282 -853\n-281 -850\n-280 -847\n-279 -844\n-278 -841\n-277 -838\n-276 -835\n-275 -832\n-274 -829\n-273 -826\n-272 -823\n-271 -820\n-270 -817\n-269 -814\n-268 -811\n-267 -808\n-266 -805\n-265 -802\n-264 -799\n-263 -796\n-262 -793\n-261 -790\n-260 -787\n-259 -784\n-258 -781\n-257 -778\n-256 -775\n-255 -772\n-254 -769\n-253 -766\n-252 -763\n-251 -760\n-250 -757\n-249 -754\n-248 -751\n-247 -748\n-246 -745\n-245 -742\n-244 -739\n-243 -736\n-242 -733\n-241 -730\n-240 -727\n-239 -724\n-238 -721\n-237 -718\n-236 -715\n-235 -712\n-234 -709\n-233 -706\n-232 -703\n-231 -700\n-230 -697\n-229 -694\n-228 -691\n-227 -688\n-226 -685\n-225 -682\n-224 -679\n-223 -676\n-222 -673\n-221 -670\n-220 -667\n-219 -664\n-218 -661\n-217 -658\n-216 -655\n-215 -652\n-214 -649\n-213 -646\n-212 -643\n-211 -640\n-210 -637\n-209 -634\n-208 -631\n-207 -628\n-206 -625\n-205 -622\n-204 -619\n-203 -616\n-202 -613\n-201 -610\n-200 -607\n-199 -604\n-198 -601\n-197 -598\n-196 -595\n-195 -592\n-194 -589\n-193 -586\n-192 -583\n-191 -580\n-190 -577\n-189 -574\n-188 -571\n-187 -568\n-186 -565\n-185 -562\n-184 -559\n-183 -556\n-182 -553\n-181 -550\n-180 -547\n-179 -544\n-178 -541\n-177 -538\n-176 -535\n-175 -532\n-174 -529\n-173 -526\n-172 -523\n-171 -520\n-170 -517\n-169 -514\n-168 -511\n-167 -508\n-166 -505\n-165 -502\n-164 -499\n-163 -496\n-162 -493\n-161 -490\n-160 -487\n-159 -484\n-158 -481\n-157 -478\n-156 -475\n-155 -472\n-154 -469\n-153 -466\n-152 -463\n-151 -460\n-150 -457\n-149 -454\n-148 -451\n-147 -448\n-146 -445\n-145 -442\n-144 -439\n-143 -436\n-142 -433\n-141 -430\n-140 -427\n-139 -424\n-138 -421\n-137 -418\n-136 -415\n-135 -412\n-134 -409\n-133 -406\n-132 -403\n-131 -400\n-130 -397\n-129 -394\n-128 -391\n-127 -388\n-126 -385\n-125 -382\n-124 -379\n-123 -376\n-122 -373\n-121 -370\n-120 -367\n-119 -364\n-118 -361\n-117 -358\n-116 -355\n-115 -352\n-114 -349\n-113 -346\n-112 -343\n-111 -340\n-110 -337\n-109 -334\n-108 -331\n-107 -328\n-106 -325\n-105 -322\n-104 -319\n-103 -316\n-102 -313\n-101 -310\n-100 -307\n-99 -304\n-98 -301\n-97 -298\n-96 -295\n-95 -292\n-94 -289\n-93 -286\n-92 -283\n-91 -280\n-90 -277\n-89 -274\n-88 -271\n-87 -268\n-86 -265\n-85 -262\n-84 -259\n-83 -256\n-82 -253\n-81 -250\n-80 -247\n-79 -244\n-78 -241\n-77 -238\n-76 -235\n-75 -232\n-74 -229\n-73 -226\n-72 -223\n-71 -220\n-70 -217\n-69 -214\n-68 -211\n-67 -208\n-66 -205\n-65 -202\n-64 -199\n-63 -196\n-62 -193\n-61 -190\n-60 -187\n-59 -184\n-58 -181\n-57 -178\n-56 -175\n-55 -172\n-54 -169\n-53 -166\n-52 -163\n-51 -160\n-50 -157\n-49 -154\n-48 -151\n-47 -148\n-46 -145\n-45 -142\n-44 -139\n-43 -136\n-42 -133\n-41 -130\n-40 -127\n-39 -124\n-38 -121\n-37 -118\n-36 -115\n-35 -112\n-34 -109\n-33 -106\n-32 -103\n-31 -100\n-30 -97\n-29 -94\n-28 -91\n-27 -88\n-26 -85\n-25 -82\n-24 -79\n-23 -76\n-22 -73\n-21 -70\n-20 -67\n-19 -64\n-18 -61\n-17 -58\n-16 -55\n-15 -52\n-14 -49\n-13 -46\n-12 -43\n-11 -40\n-10 -37\n-9 -34\n-8 -31\n-7 -28\n-6 -25\n-5 -22\n-4 -19\n-3 -16\n-2 -13\n-1 -10\n0 -7\n1 -4\n2 -1\n3 2\n4 5\n5 8\n6 11\n7 14\n8 17\n9 20\n10 23\n11 26\n12 29\n13 32\n14 35\n15 38\n16 41\n17 44\n18 47\n19 50\n20 53\n21 56\n22 59\n23 62\n24 65\n25 68\n26 71\n27 74\n28 77\n29 80\n30 83\n31 86\n32 89\n33 92\n34 95\n35 98\n36 101\n37 104\n38 107\n39 110\n40 113\n41 116\n42 119\n43 122\n44 125\n45 128\n46 131\n47 134\n48 137\n49 140\n50 143\n51 146\n52 149\n53 152\n54 155\n55 158\n56 161\n57 164\n58 167\n59 170\n60 173\n61 176\n62 179\n63 182\n64 185\n65 188\n66 191\n67 194\n68 197\n69 200\n70 203\n71 206\n72 209\n73 212\n74 215\n75 218\n76 221\n77 224\n78 227\n79 230\n80 233\n81 236\n82 239\n83 242\n84 245\n85 248\n86 251\n87 254\n88 257\n89 260\n90 263\n91 266\n92 269\n93 272\n94 275\n95 278\n96 281\n97 284\n98 287\n99 290\n100 293\n101 296\n102 299\n103 302\n104 305\n105 308\n106 311\n107 314\n108 317\n109 320\n110 323\n111 326\n112 329\n113 332\n114 335\n115 338\n116 341\n117 344\n118 347\n119 350\n120 353\n121 356\n122 359\n123 362\n124 365\n125 368\n126 371\n127 374\n128 377\n129 380\n130 383\n131 386\n132 389\n133 392\n134 395\n135 398\n136 401\n137 404\n138 407\n139 410\n140 413\n141 416\n142 419\n143 422\n144 425\n145 428\n146 431\n147 434\n148 437\n149 440\n150 443\n151 446\n152 449\n153 452\n154 455\n155 458\n156 461\n157 464\n158 467\n159 470\n160 473\n161 476\n162 479\n163 482\n164 485\n165 488\n166 491\n167 494\n168 497\n169 500\n170 503\n171 506\n172 509\n173 512\n174 515\n175 518\n176 521\n177 524\n178 527\n179 530\n180 533\n181 536\n182 539\n183 542\n184 545\n185 548\n186 551\n187 554\n188 557\n189 560\n190 563\n191 566\n192 569\n193 572\n194 575\n195 578\n196 581\n197 584\n198 587\n199 590\n200 593\n201 596\n202 599\n203 602\n204 605\n205 608\n206 611\n207 614\n208 617\n209 620\n210 623\n211 626\n212 629\n213 632\n214 635\n215 638\n216 641\n217 644\n218 647\n219 650\n220 653\n221 656\n222 659\n223 662\n224 665\n225 668\n226 671\n227 674\n228 677\n229 680\n230 683\n231 686\n232 689\n233 692\n234 695\n235 698\n236 701\n237 704\n238 707\n239 710\n240 713\n241 716\n242 719\n243 722\n244 725\n245 728\n246 731\n247 734\n248 737\n249 740\n250 743\n251 746\n252 749\n253 752\n254 755\n255 758\n256 761\n257 764\n258 767\n259 770\n260 773\n261 776\n262 779\n263 782\n264 785\n265 788\n266 791\n267 794\n268 797\n269 800\n270 803\n271 806\n272 809\n273 812\n274 815\n275 818\n276 821\n277 824\n278 827\n279 830\n280 833\n281 836\n282 839\n283 842\n284 845\n285 848\n286 851\n287 854\n288 857\n289 860\n290 863\n291 866\n292 869\n293 872\n294 875\n295 878\n296 881\n297 884\n298 887\n299 890\n300 893\n301 896\n302 899\n303 902\n304 905\n305 908\n306 911\n307 914\n308 917\n309 920\n310 923\n311 926\n312 929\n313 932\n314 935\n315 938\n316 941\n317 944\n318 947\n319 950\n320 953\n321 956\n322 959\n323 962\n324 965\n325 968\n326 971\n327 974\n328 977\n329 980\n330 983\n331 986\n332 989\n333 992\n334 995\n335 998\n336 1001\n337 1004\n338 1007\n339 1010\n340 1013\n341 1016\n342 1019\n343 1022\n344 1025\n345 1028\n346 1031\n347 1034\n348 1037\n349 1040\n350 1043\n351 1046\n352 1049\n353 1052\n354 1055\n355 1058\n356 1061\n357 1064\n358 1067\n359 1070\n360 1073\n361 1076\n362 1079\n363 1082\n364 1085\n365 1088\n366 1091\n367 1094\n368 1097\n369 1100\n370 1103\n371 1106\n372 1109\n373 1112\n374 1115\n375 1118\n376 1121\n377 1124\n378 1127\n379 1130\n380 1133\n381 1136\n382 1139\n383 1142\n384 1145\n385 1148\n386 1151\n387 1154\n388 1157\n389 1160\n390 1163\n391 1166\n392 1169\n393 1172\n394 1175\n395 1178\n396 1181\n397 1184\n398 1187\n399 1190\n400 1193\n401 1196\n402 1199\n403 1202\n404 1205\n405 1208\n406 1211\n407 1214\n408 1217\n409 1220\n410 1223\n411 1226\n412 1229\n413 1232\n414 1235\n415 1238\n416 1241\n417 1244\n418 1247\n419 1250\n420 1253\n421 1256\n422 1259\n423 1262\n424 1265\n425 1268\n426 1271\n427 1274\n428 1277\n429 1280\n430 1283\n431 1286\n432 1289\n433 1292\n434 1295\n435 1298\n436 1301\n437 1304\n438 1307\n439 1310\n440 1313\n441 1316\n442 1319\n443 1322\n444 1325\n445 1328\n446 1331\n447 1334\n448 1337\n449 1340\n450 1343\n451 1346\n452 1349\n453 1352\n454 1355\n455 1358\n456 1361\n457 1364\n458 1367\n459 1370\n460 1373\n461 1376\n462 1379\n463 1382\n464 1385\n465 1388\n466 1391\n467 1394\n468 1397\n469 1400\n470 1403\n471 1406\n472 1409\n473 1412\n474 1415\n475 1418\n476 1421\n477 1424\n478 1427\n479 1430\n480 1433\n481 1436\n482 1439\n483 1442\n484 1445\n485 1448\n486 1451\n487 1454\n488 1457\n489 1460\n490 1463\n491 1466\n492 1469\n493 1472\n494 1475\n495 1478\n496 1481\n497 1484\n498 1487\n499 1491\n", stdout="KHONG\n")]),

    dict(id="lr-405", num=405, part="VII", topic="loop", level=2, mode="stdin",
         title="Đường thẳng #4",
         statement=r'''
Cho đường thẳng (d): y = ax + b và hai số nguyên `q`, `r`. Hãy tìm các điểm A(x, y) thuộc (d) sao cho
x, y nguyên, **0 ≤ x < q** và y đồng dư với r theo modulo q (tức y − r chia hết cho q).

**Input:** 4 số nguyên a, b, q, r (|a|, |b|, |r| ≤ 1000000; 1 ≤ q ≤ 1000000).

**Output:** dòng đầu in số điểm thỏa mãn. Mỗi dòng tiếp theo in tọa độ `x y` của một điểm, các điểm xếp
tăng dần theo x.

Trong ví dụ, y = 2x + 13, q = 9, r = 6: chỉ có x = 1 cho y = 15 chia 9 dư 6.
''',
         samples=1,
         starter=r'''
# Duyệt x từ 0 đến q - 1, tính y = a * x + b
# Giữ các điểm có (y - r) chia hết cho q, rồi in số lượng và các điểm
''',
         solution=r'''
a, b, q, r = map(int, input().split())
diem = []
for x in range(q):              # 0 <= x < q, x tăng dần nên các điểm đã được sắp xếp
    y = a * x + b
    if (y - r) % q == 0:        # y đồng dư với r theo modulo q
        diem.append((x, y))
print(len(diem))
for x, y in diem:
    print(x, y)
''',
         hints=["Với y = 2x + 13, q = 9, r = 6: x = 0 cho y = 13 (chia 9 dư 4), x = 1 cho y = 15 (dư 6, thỏa), x = 2 cho y = 17 (dư 8), ... chỉ có điểm (1, 15).",
                "Nếu x thỏa thì x + q cũng thỏa (y tăng thêm a·q, chia hết cho q), nên nếu không giới hạn x thì có vô số điểm. Vì vậy chỉ xét 0 ≤ x < q.",
                "Duyệt x từ 0 tới q − 1 (tối đa 10^6 bước), kiểm tra `(y - r) % q == 0`. Cách này đúng cả khi y hoặc r âm. Duyệt tăng dần theo x nên không cần sắp xếp lại."],
         explain=r'''
Đề trong sách không giới hạn x, khi đó các điểm thỏa mãn lặp lại tuần hoàn với chu kỳ q và có vô số điểm;
ví dụ của sách chỉ có một điểm (1, 15), phù hợp với việc chỉ xét 0 ≤ x < q, nên đề được bổ sung điều kiện
này. Kiểm tra `(y - r) % q == 0` đúng với mọi dấu của y và r; trong C, toán tử `%` với số âm cho kết quả
âm, nên so sánh `y % q == r` dễ sai, còn trong Python `%` luôn trả về số trong [0, q). Với mỗi x có đúng
một y nên các điểm đã tăng dần theo x.
''',
         tests=[dict(stdin="2 13 9 6\n", stdout="1\n1 15\n"),
                dict(stdin="0 5 3 2\n", stdout="3\n0 5\n1 5\n2 5\n"),
                dict(stdin="2 0 4 1\n", stdout="0\n"),
                dict(stdin="1 0 5 -1\n", stdout="1\n4 4\n"),
                dict(stdin="-3 7 6 1\n", stdout="3\n0 7\n2 1\n4 -5\n"),
                dict(stdin="5 5 1 0\n", stdout="1\n0 5\n"),
                dict(stdin="6 1 1000000 7\n", stdout="2\n1 7\n500001 3000007\n"),
                dict(stdin="-1000000 -1000000 7 1000000\n", stdout="1\n5 -6000000\n")]),

    dict(id="lr-406", num=406, part="VII", topic="expr", level=1, mode="stdin",
         title="Đường thẳng #5",
         statement=r'''
Cho đường thẳng (d): y = ax + b và điểm A(x0, y0). Hãy tính khoảng cách từ A đến (d).

**Input:** 4 số nguyên a, b, x0, y0, mỗi số nằm trong đoạn [−100, 100].

**Output:** một số thực là khoảng cách từ A đến (d), làm tròn đúng 2 chữ số sau dấu thập phân.
''',
         samples=1,
         starter=r'''
# Viết (d) dưới dạng a*x - y + b = 0 rồi dùng công thức khoảng cách từ điểm đến đường thẳng
''',
         solution=r'''
import math

a, b, x0, y0 = map(int, input().split())
# (d): a*x - y + b = 0, khoảng cách = |a*x0 - y0 + b| / sqrt(a^2 + 1)
kc = abs(a * x0 - y0 + b) / math.sqrt(a * a + 1)
print(f"{kc:.2f}")
''',
         hints=["Với a = 0, b = 1: đường thẳng y = 1 đi qua A(1, 1), nên khoảng cách là 0.00.",
                "Viết đường thẳng dưới dạng tổng quát A·x + B·y + C = 0: ở đây là a·x − y + b = 0 (A = a, B = −1, C = b).",
                "Khoảng cách từ (x0, y0) tới đường thẳng là |A·x0 + B·y0 + C| / √(A² + B²) = |a·x0 − y0 + b| / √(a² + 1). In bằng `f\"{kc:.2f}\"`."],
         explain=r'''
Công thức khoảng cách |A·x0 + B·y0 + C| / √(A² + B²) áp dụng cho dạng a·x − y + b = 0. Mẫu số √(a² + 1) luôn
≥ 1 nên không bao giờ chia cho 0. Lỗi hay gặp: quên dấu giá trị tuyệt đối (khoảng cách âm) hoặc viết
√(a² + b²) do nhầm b là hệ số của y. Khi điểm nằm trên đường thẳng, tử số bằng 0 và kết quả là 0.00.
''',
         tests=[dict(stdin="0 1 1 1\n", stdout="0.00\n"),
                dict(stdin="1 0 0 1\n", stdout="0.71\n"),
                dict(stdin="0 0 5 -3\n", stdout="3.00\n"),
                dict(stdin="2 3 -1 4\n", stdout="1.34\n"),
                dict(stdin="3 -2 4 10\n", stdout="0.00\n"),
                dict(stdin="-100 100 100 -100\n", stdout="98.00\n"),
                dict(stdin="100 -100 -100 100\n", stdout="101.99\n")]),

    dict(id="lr-407", num=407, part="VII", topic="expr", level=3, mode="stdin",
         title="Đồng xu",
         statement=r'''
Trên mỗi ô của một bảng `2n × 2n` có một đồng xu. Mỗi thao tác, ta chọn một **đường chéo** (dãy các ô nằm
trên một đường thẳng song song với một trong hai đường chéo chính của bảng) đang chứa **số chẵn** đồng xu
(khác 0), rồi lấy đi một đồng xu bất kỳ trên đường chéo đó. Hỏi lấy đi được nhiều nhất bao nhiêu đồng xu?

**Input:** một số nguyên `n` (1 ≤ n ≤ 10^9).

**Output:** số đồng xu lớn nhất có thể lấy đi.
''',
         samples=1,
         starter=r'''
# Thử tay với n = 1, 2 để đoán công thức theo n
''',
         solution=r'''
n = int(input())
# Luôn còn lại ít nhất 2n đồng xu và có cách để còn lại đúng 2n đồng xu
print(4 * n * n - 2 * n)
''',
         hints=["Với n = 1 (bảng 2 × 2): hai đường chéo chính mỗi đường có 2 đồng xu, lấy ở mỗi đường một đồng là được 2; sau đó mọi đường chéo chỉ còn 1 đồng nên phải dừng.",
                "Đếm các đường chéo có số lẻ đồng xu. Khi lấy một đồng trên đường chéo chẵn, đường đó thành lẻ (+1), còn đường chéo kia qua đồng xu đó đổi tính chẵn lẻ (±1): số đường chéo lẻ **không bao giờ giảm**.",
                "Ban đầu mỗi hướng có 2n đường chéo độ dài lẻ (độ dài 1, 3, ..., 2n − 1 ở hai bên), tổng 4n. Lúc dừng, mỗi đường chéo lẻ còn ít nhất 1 đồng, mỗi đồng nằm trên đúng 2 đường chéo, nên còn ít nhất 2n đồng. Người ta chứng minh được luôn đạt đúng 2n, nên đáp án là 4n² − 2n."],
         explain=r'''
Chặn trên: số đường chéo chứa lẻ đồng xu không giảm, ban đầu bằng 4n, nên lúc kết thúc còn ít nhất 4n/2 = 2n
đồng xu, tức lấy được nhiều nhất 4n² − 2n. Có cách lấy đạt đúng con số này (đã kiểm chứng bằng chương trình
duyệt với n ≤ 5: n = 1, 2, 3 cho 2, 12, 30). Với n = 10^9 kết quả khoảng 4·10^18, vẫn vừa `long long` của C;
Python không lo tràn số. Sách ghi giới hạn "1 ≤ N ≤ 109", ở đây hiểu là 10^9 (số mũ bị mất khi in).
''',
         tests=[dict(stdin="1\n", stdout="2\n"),
                dict(stdin="2\n", stdout="12\n"),
                dict(stdin="3\n", stdout="30\n"),
                dict(stdin="10\n", stdout="380\n"),
                dict(stdin="12345\n", stdout="609571410\n"),
                dict(stdin="1000000000\n", stdout="3999999998000000000\n")]),

    dict(id="lr-408", num=408, part="VII", topic="while", level=2, mode="stdin",
         title="Tổ hợp",
         statement=r'''
Một giải đấu loại trực tiếp có `n` người tham gia: mỗi trận đấu giữa hai người, người thua bị loại. Một trận
chỉ được xếp khi số trận thắng (tính tới lúc đó) của hai người chênh nhau không quá 1. Hỏi người vô địch
có thể đã thi đấu **nhiều nhất** bao nhiêu trận?

**Input:** một số nguyên `n` (1 ≤ n ≤ 10^5).

**Output:** số trận nhiều nhất của nhà vô địch.
''',
         samples=1,
         starter=r'''
# Gọi f(k) là số người ít nhất cần có để nhà vô địch đánh k trận; tìm công thức truy hồi của f
# Tìm k lớn nhất với f(k) <= n
''',
         solution=r'''
n = int(input())
# f(k) = số người ít nhất để nhà vô địch đánh được k trận:
# f(0) = 1, f(1) = 2, f(k) = f(k - 1) + f(k - 2)  (giống dãy Fibonacci)
truoc, hien = 1, 2          # f(0), f(1)
k = 0
while hien <= n:            # còn đủ người để đánh thêm một trận
    k += 1
    truoc, hien = hien, truoc + hien
print(k)
''',
         hints=["Với n = 5: nhà vô địch V thắng A (V có 1 trận thắng), rồi thắng B (B có 0, chênh 1 nên được phép; V có 2); C thắng D (C có 1); cuối cùng V (2 trận thắng) gặp C (1 trận thắng). V đánh 3 trận; muốn đánh 4 trận thì 5 người là không đủ.",
                "Gọi f(k) là số người ít nhất để nhà vô địch đánh k trận. Trước trận thứ k, nhà vô địch đã thắng k − 1 trận (cần f(k − 1) người), đối thủ đã thắng ít nhất k − 2 trận (cần f(k − 2) người khác).",
                "Vậy f(k) = f(k − 1) + f(k − 2) với f(0) = 1, f(1) = 2: dãy 1, 2, 3, 5, 8, 13, ... Đáp án là k lớn nhất có f(k) ≤ n; dùng vòng `while` sinh dãy cho tới khi vượt n."],
         explain=r'''
Để nhà vô địch đánh k trận, nhánh của nó trước trận cuối cần f(k − 1) người, còn đối thủ ở trận cuối phải có
ít nhất k − 2 trận thắng nên nhánh đối thủ cần f(k − 2) người; ghép hai nhánh cho f(k) = f(k − 1) + f(k − 2).
Dãy này tăng như Fibonacci nên vòng lặp chỉ chạy khoảng 25 lần với n = 10^5 (và khoảng 85 lần nếu n tới
10^18). Sách ghi "1 ≤ N ≤ 105", ở đây hiểu là 10^5. Kiểm tra: n = 1 thì không có trận nào (0), n = 2, 3, 4
cho 1, 2, 2.
''',
         tests=[dict(stdin="5\n", stdout="3\n"),
                dict(stdin="1\n", stdout="0\n"),
                dict(stdin="2\n", stdout="1\n"),
                dict(stdin="3\n", stdout="2\n"),
                dict(stdin="4\n", stdout="2\n"),
                dict(stdin="10\n", stdout="4\n"),
                dict(stdin="100000\n", stdout="23\n")]),
]

PROBLEMS += [
    dict(id="lr-409", num=409, part="VII", topic="cond", level=3, mode="stdin",
         title="Đa giác",
         statement=r'''
Trong một đa giác lồi `n` đỉnh, người ta vẽ một số đường chéo (các đường chéo có thể cắt nhau) sao cho
không có ba đường chéo nào cùng đi qua một điểm bên trong đa giác. Nếu các đường chéo này chia đa giác
thành **toàn các hình tam giác** thì số tam giác nhiều nhất có thể là bao nhiêu?

**Input:** một số nguyên `n` (3 ≤ n ≤ 10^9).

**Output:** số tam giác lớn nhất có thể tạo thành.
''',
         samples=2,
         starter=r'''
# Thử vẽ với n = 4, 5, 6 để tìm quy luật theo n chẵn và n lẻ
''',
         solution=r'''
n = int(input())
# Số tam giác T = n - 2 + 2 * (số giao điểm bên trong); nhiều nhất n // 2 - 1 giao điểm
if n % 2 == 0:
    print(2 * n - 4)
else:
    print(2 * n - 5)
''',
         hints=["Tứ giác: vẽ cả hai đường chéo được 4 tam giác. Ngũ giác: kết quả là 5 (ví dụ), còn bát giác là 12.",
                "Đếm theo tổng các góc: mỗi tam giác có tổng góc 180°. Các góc tại đỉnh đa giác cộng lại được (n − 2)·180°, mỗi giao điểm của hai đường chéo bên trong góp thêm 360°. Vậy số tam giác T = n − 2 + 2·I, với I là số giao điểm.",
                "Cần nhiều giao điểm nhất mà mọi miền vẫn là tam giác. Cách xếp tốt: chia đa giác thành một dãy tứ giác nối tiếp nhau và vẽ cả hai đường chéo trong mỗi tứ giác (mỗi tứ giác cho 4 tam giác); n lẻ thì thừa ra một tam giác. Kết quả: 2n − 4 nếu n chẵn, 2n − 5 nếu n lẻ."],
         explain=r'''
Công thức T = n − 2 + 2I có được bằng cách tính tổng góc của mọi tam giác theo hai cách. Dãy tứ giác nối tiếp
(mỗi tứ giác vẽ hai đường chéo cắt nhau) cho I = n // 2 − 1 giao điểm, tức 2n − 4 tam giác khi n chẵn và
2n − 5 khi n lẻ; đây cũng là giá trị lớn nhất (một kết quả quen thuộc của toán olympic, khớp với cả hai ví
dụ 5 → 5 và 8 → 12). Sách ghi giới hạn "1 ≤ N ≤ 109"; đa giác cần ít nhất 3 đỉnh và số mũ bị mất khi in,
nên ở đây dùng 3 ≤ n ≤ 10^9. Với n = 3 không vẽ được đường chéo nào, đáp án là 1.
''',
         tests=[dict(stdin="5\n", stdout="5\n"),
                dict(stdin="8\n", stdout="12\n"),
                dict(stdin="3\n", stdout="1\n"),
                dict(stdin="4\n", stdout="4\n"),
                dict(stdin="6\n", stdout="8\n"),
                dict(stdin="7\n", stdout="9\n"),
                dict(stdin="999999999\n", stdout="1999999993\n"),
                dict(stdin="1000000000\n", stdout="1999999996\n")]),

    dict(id="lr-410", num=410, part="VII", topic="expr", level=2, mode="stdin",
         title="Bàn cờ",
         statement=r'''
Cho bàn cờ `n × n`. Đặt các quân cờ đen hoặc trắng lên bàn cờ (mỗi ô nhiều nhất một quân, có thể để trống)
sao cho trên mỗi hàng và trên mỗi cột, số quân đen gấp đôi số quân trắng. Hỏi đặt được nhiều nhất bao nhiêu
quân cờ?

**Input:** một số nguyên `n` (1 ≤ n ≤ 10^8).

**Output:** số quân cờ lớn nhất có thể đặt lên bàn cờ.
''',
         samples=1,
         starter=r'''
# Mỗi hàng có w quân trắng và 2w quân đen, tức 3w quân, và 3w <= n
# Suy ra số quân lớn nhất trên mỗi hàng, rồi trên cả bàn cờ
''',
         solution=r'''
n = int(input())
moi_hang = 3 * (n // 3)     # w trắng + 2w đen = 3w quân, 3w <= n
print(n * moi_hang)
''',
         hints=["Với n = 4: mỗi hàng có w quân trắng và 2w quân đen, 3w ≤ 4 nên w ≤ 1, tức mỗi hàng tối đa 3 quân; 4 hàng được 12 quân.",
                "Mỗi hàng chứa 3w quân với w = số quân trắng của hàng, và 3w ≤ n nên mỗi hàng có tối đa 3·(n // 3) quân. Cả bàn cờ có tối đa n · 3 · (n // 3) quân.",
                "Con số này đạt được: với w = n // 3, đặt ở ô (i, j) quân trắng nếu (j − i) mod n < w, quân đen nếu w ≤ (j − i) mod n < 3w, còn lại để trống. Mỗi hàng và mỗi cột khi đó có đúng w quân trắng và 2w quân đen."],
         explain=r'''
Chặn trên: mỗi hàng có số quân là bội của 3 và không quá n, nên tối đa 3·(n // 3), nhân với n hàng. Cách đặt
theo đường chéo vòng (j − i) mod n cho mỗi hàng và mỗi cột lần lượt đi qua mọi số dư 0..n − 1 đúng một lần, nên
có đúng w quân trắng và 2w quân đen, đạt chặn trên. n = 1 và n = 2 không đặt được quân nào (0). Với
n = 10^8 kết quả cỡ 10^16, cần `long long` trong C.
''',
         tests=[dict(stdin="4\n", stdout="12\n"),
                dict(stdin="1\n", stdout="0\n"),
                dict(stdin="2\n", stdout="0\n"),
                dict(stdin="3\n", stdout="9\n"),
                dict(stdin="6\n", stdout="36\n"),
                dict(stdin="7\n", stdout="42\n"),
                dict(stdin="100000000\n", stdout="9999999900000000\n")]),

    dict(id="lr-411", num=411, part="VII", topic="cond", level=3, mode="stdin",
         title="Giai thừa",
         statement=r'''
Cho số nguyên dương `n`, đặt S = 1! + 2! + 3! + ... + n!. Hãy kiểm tra (n + 1)! có chia hết cho S hay không.

**Input:** một số nguyên `n` (1 ≤ n ≤ 10^10).

**Output:** `Yes` nếu (n + 1)! chia hết cho S, ngược lại in `No`.
''',
         samples=1,
         starter=r'''
# Tính thử với n nhỏ (1, 2, 3, 4, 5) để tìm quy luật
# n tới 10^10 nên không thể tính giai thừa trực tiếp
''',
         solution=r'''
n = int(input())
# n = 1: S = 1 chia hết 2! ; n = 2: S = 3 chia hết 3! = 6
# n >= 3: n - 1 < (n + 1)! / S < n nên thương không thể là số nguyên
if n <= 2:
    print("Yes")
else:
    print("No")
''',
         hints=["Tính thử: n = 1: S = 1, 2! = 2 chia hết cho 1 (Yes). n = 2: S = 3, 3! = 6 (Yes). n = 3: S = 9, 4! = 24 (No). n = 5: S = 153, 6! = 720 (No).",
                "n tới 10^10 nên không thể tính giai thừa. Hãy so sánh S với (n + 1)!: S lớn hơn n! một chút, nên thương (n + 1)!/S chỉ hơi nhỏ hơn n + 1.",
                "Với n ≥ 3: S > n! + (n − 1)! = (n + 1)!/n nên thương < n; và S < (n + 1)!/(n − 1) nên thương > n − 1. Thương nằm giữa hai số nguyên liên tiếp nên không nguyên. Vậy chỉ n = 1, 2 cho Yes."],
         explain=r'''
Đặt q = (n + 1)!/S. Với n ≥ 3, S = n! + (n − 1)! + (số dương) > (n + 1)·(n − 1)! = (n + 1)!/n nên q < n. Mặt khác
S = (n − 2)!·(n² − 1) + (1! + ... + (n − 2)!) và 1! + ... + (n − 2)! ≤ (n − 2)·(n − 2)! < (n + 1)·(n − 2)!, nên
S < (n − 2)!·(n² + n) = (n + 1)!/(n − 1), tức q > n − 1. Vì n − 1 < q < n nên q không nguyên: đáp án là `No`
với mọi n ≥ 3. Tính trực tiếp giai thừa chỉ làm được với n nhỏ, nên đây là bài phải lập luận toán học.
''',
         tests=[dict(stdin="5\n", stdout="No\n"),
                dict(stdin="1\n", stdout="Yes\n"),
                dict(stdin="2\n", stdout="Yes\n"),
                dict(stdin="3\n", stdout="No\n"),
                dict(stdin="4\n", stdout="No\n"),
                dict(stdin="100\n", stdout="No\n"),
                dict(stdin="10000000000\n", stdout="No\n")]),

    dict(id="lr-412", num=412, part="VII", topic="cond", level=1, mode="stdin",
         title="Cấp số #1",
         statement=r'''
Cho ba số nguyên dương a, b, c (theo thứ tự đó). Hãy cho biết đó là cấp số cộng hay cấp số nhân: nếu là cấp
số cộng thì in dấu `+`, nếu là cấp số nhân thì in dấu `*`. Dữ liệu bảo đảm ba số luôn là một trong hai loại;
nếu là cả hai (khi a = b = c) thì in `+`.

**Input:** ba số nguyên a, b, c trên một dòng (1 ≤ a, b, c ≤ 10^9).

**Output:** dấu `+` hoặc `*`.
''',
         samples=2,
         starter=r'''
# Cấp số cộng: b - a == c - b. Cấp số nhân: b * b == a * c
''',
         solution=r'''
a, b, c = map(int, input().split())
if b - a == c - b:          # cùng công sai
    print("+")
elif b * b == a * c:        # b / a == c / b, viết bằng phép nhân để tránh số thực
    print("*")
''',
         hints=["1 3 5 có hiệu liên tiếp đều bằng 2 nên là cấp số cộng (+); 2 6 18 có tỉ số liên tiếp đều bằng 3 nên là cấp số nhân (*).",
                "a, b, c là cấp số cộng khi b − a = c − b; là cấp số nhân khi b/a = c/b, tương đương b² = a·c (các số đều dương).",
                "Kiểm tra cấp số cộng trước để trường hợp a = b = c in `+`. Dùng b * b == a * c thay cho phép chia, vì công bội có thể không nguyên (ví dụ 4 6 9 có công bội 1.5)."],
         explain=r'''
So sánh bằng số nguyên `b * b == a * c` chính xác tuyệt đối, còn so sánh `b / a == c / b` bằng số thực có
thể sai vì làm tròn. Thứ tự kiểm tra quyết định đáp án khi ba số bằng nhau (vừa là cấp số cộng công sai 0
vừa là cấp số nhân công bội 1); sách không nói trường hợp này nên đề quy ước in `+`. Sách ghi phần input là
"số n (1 ≤ N ≤ 10^9)", ở đây hiểu là ba số a, b, c trong phạm vi đó.
''',
         tests=[dict(stdin="1 3 5\n", stdout="+\n"),
                dict(stdin="2 6 18\n", stdout="*\n"),
                dict(stdin="7 7 7\n", stdout="+\n"),
                dict(stdin="4 6 9\n", stdout="*\n"),
                dict(stdin="10 7 4\n", stdout="+\n"),
                dict(stdin="1000000000 1000000 1000\n", stdout="*\n"),
                dict(stdin="1 500000000 999999999\n", stdout="+\n")]),

    dict(id="lr-413", num=413, part="VII", topic="cond", level=1, mode="stdin",
         title="Cấp số #2",
         statement=r'''
Cho ba số nguyên dương a, b, c tạo thành một cấp số cộng hoặc một cấp số nhân. Hãy tìm số tiếp theo của cấp
số đó. Dữ liệu bảo đảm nếu là cấp số nhân thì số tiếp theo là số nguyên.

**Input:** ba số nguyên a, b, c trên một dòng (1 ≤ a, b, c ≤ 10^9).

**Output:** số tiếp theo của cấp số (có thể âm).
''',
         samples=2,
         starter=r'''
# Nếu là cấp số cộng: số tiếp theo = c + công sai
# Nếu là cấp số nhân: số tiếp theo = c * công bội
''',
         solution=r'''
a, b, c = map(int, input().split())
if b - a == c - b:              # cấp số cộng, công sai d = c - b
    print(c + (c - b))
else:                           # cấp số nhân, công bội c / b nên số tiếp theo là c * c / b
    print(c * c // b)
''',
         hints=["1 3 5 là cấp số cộng công sai 2 nên số tiếp theo là 7; 2 6 18 là cấp số nhân công bội 3 nên số tiếp theo là 54.",
                "Xác định loại cấp số như bài trước: b − a = c − b thì là cấp số cộng, ngược lại là cấp số nhân.",
                "Cấp số cộng: số tiếp theo là c + (c − b). Cấp số nhân: số tiếp theo là c · (c / b) = c² / b; tính bằng `c * c // b` để được số nguyên (công bội có thể không nguyên, ví dụ 8 12 18 → 27)."],
         explain=r'''
Với cấp số nhân, viết số tiếp theo là c²/b thay vì c · (c // b): công bội 12/8 = 1.5 không nguyên nên `c // b`
cho 1 và kết quả sai, còn `c * c // b` = 324 // 12 = 27 đúng (đề bảo đảm phép chia này hết). Khi a = b = c, cả
hai công thức đều cho c. Cấp số cộng giảm có thể cho số tiếp theo âm, ví dụ 9 5 1 → −3. Sách không ghi giới
hạn; ở đây chọn 1 ≤ a, b, c ≤ 10^9.
''',
         tests=[dict(stdin="1 3 5\n", stdout="7\n"),
                dict(stdin="2 6 18\n", stdout="54\n"),
                dict(stdin="5 5 5\n", stdout="5\n"),
                dict(stdin="10 7 4\n", stdout="1\n"),
                dict(stdin="8 12 18\n", stdout="27\n"),
                dict(stdin="9 5 1\n", stdout="-3\n"),
                dict(stdin="1 1000 1000000\n", stdout="1000000000\n")]),

    dict(id="lr-414", num=414, part="VII", topic="while", level=2, mode="stdin",
         title="Số Lucas",
         statement=r'''
Dãy Lucas (đặt theo tên nhà toán học François Édouard Anatole Lucas) được định nghĩa: L0 = 2, L1 = 1,
Lk = Lk−1 + Lk−2 với k ≥ 2, tức 2, 1, 3, 4, 7, 11, 18, 29, ... Một **số nguyên tố Lucas** là số vừa thuộc
dãy Lucas vừa là số nguyên tố; các số nguyên tố Lucas đầu tiên là 2, 3, 7, 11, 29. Hãy tìm số nguyên tố
Lucas thứ `n`.

**Input:** một số nguyên `n` (1 ≤ n ≤ 15).

**Output:** số nguyên tố Lucas thứ `n`.
''',
         samples=1,
         starter=r'''
# Viết hàm kiểm tra số nguyên tố
# Sinh lần lượt các số Lucas, đếm các số nguyên tố, dừng khi đếm đủ n
''',
         solution=r'''
def la_nguyen_to(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:           # chỉ cần thử ước tới căn x
        if x % i == 0:
            return False
        i += 1
    return True

n = int(input())
a, b = 2, 1                     # L0, L1
dem = 0
while True:
    if la_nguyen_to(a):
        dem += 1
        if dem == n:
            print(a)
            break
    a, b = b, a + b             # sang số Lucas tiếp theo
''',
         hints=["Dãy Lucas: 2, 1, 3, 4, 7, 11, 18, 29, ... Các số nguyên tố trong dãy theo thứ tự là 2, 3, 7, 11, 29, nên với n = 3 đáp án là 7.",
                "Sinh dãy Lucas bằng hai biến như dãy Fibonacci (`a, b = b, a + b`), bắt đầu từ a = 2, b = 1. Mỗi số sinh ra, kiểm tra nguyên tố và tăng biến đếm.",
                "Viết hàm `la_nguyen_to(x)` thử chia từ 2 tới √x (nhớ x < 2 không nguyên tố, nên L1 = 1 bị bỏ qua). Không biết trước cần sinh bao nhiêu số, nên dùng `while True` và `break` khi đếm đủ n."],
         explain=r'''
Bài kết hợp hai mẫu quen thuộc: sinh dãy truy hồi bằng hai biến và kiểm tra nguyên tố bằng cách thử ước tới √x.
Số nguyên tố Lucas thưa dần: số thứ 15 là L47 = 6643838879 (khoảng 6,6·10^9), cần thử ước tới khoảng 81500, vẫn
nhanh. Nếu n lớn hơn, các số tăng theo cấp số nhân và phép thử chia trở nên quá chậm, nên đề giới hạn n ≤ 15
(sách không ghi giới hạn). Trong C, từ L45 = 2537720636 trở đi đã vượt `int`, cần `long long`. Lỗi hay gặp: bắt đầu dãy từ
1, 3 và bỏ sót số 2 = L0.
''',
         tests=[dict(stdin="3\n", stdout="7\n"),
                dict(stdin="1\n", stdout="2\n"),
                dict(stdin="2\n", stdout="3\n"),
                dict(stdin="5\n", stdout="29\n"),
                dict(stdin="8\n", stdout="521\n"),
                dict(stdin="10\n", stdout="3571\n"),
                dict(stdin="12\n", stdout="3010349\n"),
                dict(stdin="15\n", stdout="6643838879\n")]),

    dict(id="lr-415", num=415, part="VII", topic="loop", level=2, mode="stdin",
         title="Số Catalan",
         statement=r'''
Dãy số Catalan là một dãy quan trọng trong tổ hợp, xuất hiện trong nhiều bài toán đếm:
C0 = 1, C1 = 1, C2 = 2, C3 = 5, C4 = 14, C5 = 42, C6 = 132, ... với công thức Cn = (2n)! / ((n + 1)!·n!).
Hãy tìm số Catalan Cn.

**Input:** một số nguyên `n` (0 ≤ n ≤ 100).

**Output:** số Catalan Cn.
''',
         samples=1,
         starter=r'''
# Dùng công thức truy hồi C(i + 1) = C(i) * 2 * (2i + 1) / (i + 2), bắt đầu từ C0 = 1
''',
         solution=r'''
n = int(input())
c = 1                           # C0
for i in range(n):
    # C(i + 1) = C(i) * 2 * (2i + 1) / (i + 2); phép chia luôn hết
    c = c * 2 * (2 * i + 1) // (i + 2)
print(c)
''',
         hints=["Dãy bắt đầu 1, 1, 2, 5, 14, 42, 132; với n = 1 đáp án là C1 = 1, với n = 3 là 5.",
                "Từ công thức Cn = (2n)! / ((n + 1)!·n!) suy ra C(i + 1) / C(i) = 2(2i + 1)/(i + 2). Nhờ vậy tính dần từ C0 = 1 bằng một vòng lặp.",
                "Nhân trước rồi mới chia: `c = c * 2 * (2 * i + 1) // (i + 2)`. Tích luôn chia hết cho i + 2 (vì kết quả là số nguyên C(i + 1)); nếu chia trước sẽ bị mất phần lẻ."],
         explain=r'''
Công thức truy hồi C(i + 1) = C(i)·2(2i + 1)/(i + 2) cho phép tính Cn trong n bước; phải nhân trước khi chia nguyên,
vì riêng C(i) chưa chắc chia hết cho i + 2. Cách khác: `math.comb(2 * n, n) // (n + 1)`, hoặc dùng truy hồi
C(n + 1) = C0·Cn + C1·Cn−1 + ... + Cn·C0 (O(n²), vẫn nhanh với n ≤ 100). Số Catalan tăng rất nhanh: C35 còn vừa
`long long` của C nhưng C36 thì không; Python tính được C100 (57 chữ số). Sách không ghi giới hạn và cách đánh số;
ở đây dùng cách đánh số chuẩn bắt đầu từ C0 = 1, khớp với ví dụ n = 1 → 1.
''',
         tests=[dict(stdin="1\n", stdout="1\n"),
                dict(stdin="0\n", stdout="1\n"),
                dict(stdin="2\n", stdout="2\n"),
                dict(stdin="3\n", stdout="5\n"),
                dict(stdin="6\n", stdout="132\n"),
                dict(stdin="10\n", stdout="16796\n"),
                dict(stdin="35\n", stdout="3116285494907301262\n"),
                dict(stdin="100\n", stdout="896519947090131496687170070074100632420837521538745909320\n")]),

    dict(id="lr-416", num=416, part="VII", topic="expr", level=1, mode="stdin",
         title="Số Fermat",
         statement=r'''
Số Fermat (mang tên nhà toán học Pháp Pierre de Fermat) là số nguyên dương có dạng
Fn = 2^(2^n) + 1, với n là số nguyên không âm. Ví dụ F0 = 3, F1 = 5, F2 = 17. Hãy tìm số Fermat Fn.

**Input:** một số nguyên `n` (0 ≤ n ≤ 10).

**Output:** số Fermat Fn.
''',
         samples=1,
         starter=r'''
# Tính 2 mũ (2 mũ n) rồi cộng 1
''',
         solution=r'''
n = int(input())
print(2 ** (2 ** n) + 1)        # số mũ là 2^n, không phải 2n
''',
         hints=["F1 = 2^(2^1) + 1 = 2^2 + 1 = 5; F2 = 2^4 + 1 = 17; F3 = 2^8 + 1 = 257.",
                "Số mũ của 2 là 2^n (lũy thừa tầng), không phải 2·n: F3 = 2^8 + 1 chứ không phải 2^6 + 1.",
                "Python có số nguyên không giới hạn nên viết thẳng `2 ** (2 ** n) + 1`; nhớ đặt ngoặc cho số mũ."],
         explain=r'''
Phép `**` của Python tính trực tiếp lũy thừa với số nguyên lớn tùy ý: F10 = 2^1024 + 1 có 309 chữ số. Trong C,
F5 = 2^32 + 1 đã vượt `int`, F6 = 2^64 + 1 vượt cả `unsigned long long`, nên bài này trong C chỉ làm được với n
nhỏ. Lưu ý thứ tự tính: `2 ** 2 ** n` trong Python cũng được hiểu là `2 ** (2 ** n)` (lũy thừa kết hợp từ phải
sang), nhưng viết ngoặc rõ ràng dễ đọc hơn. Công thức in trong sách trông như 2^(2n) do lỗi trình bày số mũ;
số Fermat đúng là 2^(2^n) + 1. Sách không ghi giới hạn; ở đây chọn n ≤ 10.
''',
         tests=[dict(stdin="1\n", stdout="5\n"),
                dict(stdin="0\n", stdout="3\n"),
                dict(stdin="2\n", stdout="17\n"),
                dict(stdin="3\n", stdout="257\n"),
                dict(stdin="5\n", stdout="4294967297\n"),
                dict(stdin="6\n", stdout="18446744073709551617\n"),
                dict(stdin="10\n", stdout="179769313486231590772930519078902473361797697894230657273430081157732675805500963132708477322407536021120113879871393357658789768814416622492847430639474124377767893424865485276302219601246094119453082952085005768838150682342462881473913110540827237163350510684586298239947245938479716304835356329624224137217\n")]),
]
