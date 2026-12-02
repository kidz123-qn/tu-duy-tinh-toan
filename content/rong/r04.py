# Bí kíp luyện rồng: bài 133–174 (Phần II. Điều kiện, đầu Phần III. Vòng lặp), viết lại cho Python.
# Định dạng: content/FORMAT.md, mục "Bí kíp luyện rồng".

PROBLEMS = []

PROBLEMS += [
    dict(id="lr-133", num=133, part="II", topic="loop", level=1, mode="stdin",
         title="Hogwarts",
         statement=r'''
George và Fred muốn ở chung một phòng trong ký túc xá. Ký túc xá có `n` phòng; phòng thứ `i`
hiện có `p_i` người ở và chứa được tối đa `q_i` người. Hãy đếm xem có bao nhiêu phòng
**còn đủ chỗ cho cả hai người** (tức là còn ít nhất 2 chỗ trống).

**Input:** dòng đầu là số phòng `n` (1 ≤ n ≤ 100). `n` dòng tiếp theo, mỗi dòng gồm hai số
nguyên `p_i` và `q_i` (0 ≤ p_i ≤ q_i ≤ 100).

**Output:** một số nguyên là số phòng đếm được.
''',
         samples=2,
         starter=r'''
# Đọc n, rồi lặp n lần: đọc p, q của từng phòng
# Đếm các phòng còn ít nhất 2 chỗ trống, cuối cùng in số đếm được
''',
         solution=r'''
n = int(input())
dem = 0
for _ in range(n):
    p, q = map(int, input().split())
    if q - p >= 2:          # còn ít nhất 2 chỗ: đủ cho George và Fred
        dem += 1
print(dem)
''',
         hints=["Ở ví dụ 2: phòng (1, 10) còn 9 chỗ, phòng (0, 10) còn 10 chỗ, phòng (10, 10) đã đầy, nên có 2 phòng hợp lệ.",
                "Số chỗ trống của một phòng là `q - p`. Phòng hợp lệ khi số chỗ trống **ít nhất là 2**.",
                "Khởi tạo `dem = 0` trước vòng lặp, mỗi lần đọc một dòng thì kiểm tra `q - p >= 2` để tăng `dem`. "
                "Bẫy: viết `q - p > 2` sẽ bỏ sót phòng còn đúng 2 chỗ."],
         explain=r'''
Mỗi phòng chỉ cần một phép so sánh `q - p >= 2`, nên vòng lặp đọc từng dòng và đếm là đủ.
Lỗi hay gặp nhất là dùng `>` thay cho `>=`: phòng còn đúng 2 chỗ vẫn nhận được cả hai anh em.
Lưu ý mỗi dòng có hai số nên phải tách bằng `input().split()`; đọc `int(input())` cho cả dòng sẽ gây lỗi.
Sách in ràng buộc `q_i ≤ p_i`, ngược với ý nghĩa của đề và ví dụ (phòng `1 10`); ở đây dùng `p_i ≤ q_i`.
''',
         tests=[dict(stdin="3\n1 1\n2 2\n3 3\n", stdout="0\n"),
                dict(stdin="3\n1 10\n0 10\n10 10\n", stdout="2\n"),
                dict(stdin="1\n0 2\n", stdout="1\n"),
                dict(stdin="1\n0 1\n", stdout="0\n"),
                dict(stdin="4\n0 0\n5 7\n99 100\n0 100\n", stdout="2\n"),
                dict(stdin="5\n98 100\n97 100\n100 100\n0 3\n50 51\n", stdout="3\n")]),

    dict(id="lr-134", num=134, part="II", topic="cond", level=1, mode="stdin",
         title="12",
         statement=r'''
Cho số nguyên `n`. In `yes` nếu `n` chia hết cho 12, ngược lại in `no`.

**Input:** một số nguyên `n` (0 ≤ n ≤ 10 000 000).

**Output:** `yes` hoặc `no` (chữ thường).
''',
         samples=1,
         starter=r'''
# Đọc n, kiểm tra n % 12 rồi in yes hoặc no
''',
         solution=r'''
n = int(input())
if n % 12 == 0:
    print("yes")
else:
    print("no")
''',
         hints=["Ví dụ: 14 chia 12 dư 2 nên in `no`; 24 chia 12 dư 0 nên in `yes`.",
                "`n` chia hết cho 12 khi và chỉ khi `n % 12 == 0`.",
                "Chú ý in đúng chữ thường `yes`/`no`; số 0 cũng chia hết cho 12."],
         explain=r'''
Phép `%` cho số dư; dư bằng 0 nghĩa là chia hết. Trường hợp biên `n = 0` cho `0 % 12 == 0` nên in `yes`
(0 chia hết cho mọi số khác 0). Máy chấm so sánh từng ký tự, vì vậy in `Yes` hay `YES` đều bị tính sai.
''',
         tests=[dict(stdin="14\n", stdout="no\n"),
                dict(stdin="24\n", stdout="yes\n"),
                dict(stdin="0\n", stdout="yes\n"),
                dict(stdin="6\n", stdout="no\n"),
                dict(stdin="9999996\n", stdout="yes\n"),
                dict(stdin="10000000\n", stdout="no\n")]),

    dict(id="lr-135", num=135, part="II", topic="cond", level=1, mode="stdin",
         title="Tam giác vuông",
         statement=r'''
Cho ba số nguyên dương `a`, `b`, `c` (không theo thứ tự nào). Kiểm tra xem chúng có phải là độ dài ba cạnh
của một tam giác vuông không.

**Input:** một dòng gồm ba số nguyên `a`, `b`, `c` (0 < a, b, c ≤ 1000).

**Output:** `yes` nếu là ba cạnh của tam giác vuông, ngược lại in `no`.
''',
         samples=1,
         starter=r'''
# Đọc a, b, c; cạnh huyền là cạnh dài nhất
# Kiểm tra định lý Pytago rồi in yes/no
''',
         solution=r'''
a, b, c = sorted(map(int, input().split()))   # sau khi sắp xếp, c là cạnh dài nhất
if a * a + b * b == c * c:
    print("yes")
else:
    print("no")
''',
         hints=["3, 4, 5 là tam giác vuông vì 3² + 4² = 9 + 16 = 25 = 5².",
                "Ba số có thể cho theo thứ tự bất kỳ (ví dụ `5 3 4`). Cạnh huyền luôn là cạnh **dài nhất**.",
                "Sắp xếp ba số (`sorted`) để cạnh dài nhất đứng cuối, rồi kiểm tra `a*a + b*b == c*c`. "
                "Nếu không sắp xếp thì phải thử cả ba trường hợp với `or`."],
         explain=r'''
Theo định lý Pytago đảo, ba cạnh dương là tam giác vuông khi bình phương cạnh dài nhất bằng tổng bình phương
hai cạnh kia; khi đẳng thức này đúng thì bất đẳng thức tam giác cũng tự thỏa. Lỗi hay gặp là chỉ kiểm tra
`a*a + b*b == c*c` mà quên rằng cạnh huyền có thể nằm ở vị trí `a` hoặc `b`. Cách khác không cần sắp xếp:
`a*a + b*b == c*c or a*a + c*c == b*b or b*b + c*c == a*a`.
''',
         tests=[dict(stdin="3 4 5\n", stdout="yes\n"),
                dict(stdin="5 3 4\n", stdout="yes\n"),
                dict(stdin="13 5 12\n", stdout="yes\n"),
                dict(stdin="1 1 1\n", stdout="no\n"),
                dict(stdin="2 3 4\n", stdout="no\n"),
                dict(stdin="600 1000 800\n", stdout="yes\n"),
                dict(stdin="1000 1000 1000\n", stdout="no\n")]),

    dict(id="lr-136", num=136, part="II", topic="cond", level=1, mode="stdin",
         title="Số chính phương",
         statement=r'''
Kiểm tra số nguyên `n` có phải là số chính phương (bình phương của một số nguyên) hay không.

**Input:** một số nguyên `n` (0 ≤ n ≤ 100 000).

**Output:** `1` nếu `n` là số chính phương, ngược lại `0`.
''',
         samples=2,
         starter=r'''
# Tìm phần nguyên căn bậc hai k của n
# n là số chính phương khi k * k == n
''',
         solution=r'''
import math

n = int(input())
k = math.isqrt(n)        # phần nguyên của căn bậc hai, tính chính xác trên số nguyên
if k * k == n:
    print(1)
else:
    print(0)
''',
         hints=["36 = 6 · 6 nên là số chính phương; 5 nằm giữa 2² = 4 và 3² = 9 nên không phải.",
                "Lấy phần nguyên `k` của căn bậc hai của `n`. Nếu `n` là số chính phương thì `k * k` phải bằng đúng `n`.",
                "Dùng `math.isqrt(n)` (hoặc `int(n ** 0.5)` với n nhỏ). Đừng quên 0 = 0² và 1 = 1² cũng là số chính phương."],
         explain=r'''
`math.isqrt(n)` trả về số nguyên lớn nhất có bình phương không vượt quá `n`, nên chỉ cần so `k * k` với `n`.
Không nên so sánh `n ** 0.5 == int(n ** 0.5)` vì số thực có sai số làm tròn (với số rất lớn có thể sai);
so sánh bằng phép nhân số nguyên thì luôn chính xác. Trường hợp biên: `n = 0` cho kết quả 1.
''',
         tests=[dict(stdin="5\n", stdout="0\n"),
                dict(stdin="36\n", stdout="1\n"),
                dict(stdin="0\n", stdout="1\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="0\n"),
                dict(stdin="99856\n", stdout="1\n"),
                dict(stdin="100000\n", stdout="0\n")]),

    dict(id="lr-137", num=137, part="II", topic="cond", level=1, mode="stdin",
         title="Minmax",
         statement=r'''
Cho 5 số nguyên `a`, `b`, `c`, `d`, `e`. Tìm số lớn nhất trong 5 số đó.

**Input:** một dòng gồm 5 số nguyên (0 ≤ a, b, c, d, e ≤ 10 000 000).

**Output:** số lớn nhất.
''',
         samples=2,
         starter=r'''
# Đọc 5 số, giữ một biến "lớn nhất hiện tại"
# So sánh lần lượt từng số với biến đó rồi in kết quả
''',
         solution=r'''
so = list(map(int, input().split()))
lon_nhat = so[0]
for x in so:
    if x > lon_nhat:        # gặp số lớn hơn thì cập nhật
        lon_nhat = x
print(lon_nhat)
''',
         hints=["Với `1 4 2 3 1`, số lớn nhất là 4.",
                "Giả sử số đầu tiên là lớn nhất, rồi lần lượt so sánh với các số còn lại; số nào lớn hơn thì thay vào.",
                "Đọc cả dòng bằng `list(map(int, input().split()))`. Hàm có sẵn `max(so)` cũng cho kết quả, "
                "nhưng nên tự viết một lần để hiểu cách làm."],
         explain=r'''
Biến `lon_nhat` luôn giữ số lớn nhất trong các số đã xét; sau khi xét hết 5 số thì nó là đáp án.
Khởi tạo bằng `so[0]` an toàn hơn khởi tạo bằng 0 (nếu đề cho số âm, khởi tạo 0 sẽ sai).
Trong Python có thể viết gọn `print(max(map(int, input().split())))`.
''',
         tests=[dict(stdin="1 4 2 3 1\n", stdout="4\n"),
                dict(stdin="21322 234434 21323 342347 11111\n", stdout="342347\n"),
                dict(stdin="7 7 7 7 7\n", stdout="7\n"),
                dict(stdin="0 0 0 0 0\n", stdout="0\n"),
                dict(stdin="10000000 1 2 3 4\n", stdout="10000000\n"),
                dict(stdin="1 2 3 4 5\n", stdout="5\n")]),

    dict(id="lr-138", num=138, part="II", topic="list", level=2, mode="stdin",
         title="Smart animals",
         statement=r'''
Từ 6 cây gậy, hai chú gấu muốn ghép thành một con vật:

- **4 cây làm chân** phải dài bằng nhau.
- 2 cây còn lại làm **đầu** và **thân**: nếu hai cây này dài khác nhau thì ghép được con **gấu**
  (đầu ngắn hơn thân); nếu dài bằng nhau thì ghép được con **voi**.
- Không có ràng buộc gì giữa độ dài chân với độ dài đầu, thân.

Cho độ dài 6 cây gậy, hãy cho biết ghép được con gì.

**Input:** một dòng gồm 6 số nguyên `l_i` (1 ≤ l_i ≤ 9).

**Output:** `Bear` nếu ghép được gấu, `Elephant` nếu ghép được voi, `Alien` nếu không có 4 cây dài bằng nhau.
''',
         samples=3,
         starter=r'''
# Tìm độ dài xuất hiện ít nhất 4 lần (làm chân); không có thì là Alien
# Bỏ 4 cây chân, so sánh 2 cây còn lại để chọn Bear hay Elephant
''',
         solution=r'''
gay = list(map(int, input().split()))
chan = -1
for x in gay:
    if gay.count(x) >= 4:   # độ dài này đủ làm 4 chân
        chan = x
if chan == -1:
    print("Alien")
else:
    for _ in range(4):      # bỏ đúng 4 cây làm chân
        gay.remove(chan)
    if gay[0] == gay[1]:
        print("Elephant")
    else:
        print("Bear")
''',
         hints=["Ví dụ `4 2 5 4 4 4`: bốn cây dài 4 làm chân, còn lại 2 và 5 khác nhau nên là gấu.",
                "Bước 1: tìm độ dài xuất hiện **ít nhất** 4 lần (có thể là 5 hoặc 6 lần). Không có thì in `Alien`.",
                "Bước 2: bỏ đúng 4 cây độ dài đó (`list.remove` bốn lần), hai cây còn lại bằng nhau là voi, khác nhau là gấu. "
                "Bẫy: với `5 5 5 5 5 1`, sau khi bỏ 4 chân còn lại 5 và 1, phải ra `Bear`."],
         explain=r'''
Chỉ có tối đa một độ dài xuất hiện từ 4 lần trở lên (6 cây không đủ cho hai nhóm 4), nên cách chọn chân là duy nhất
và đáp án không mơ hồ. Lỗi hay gặp là điều kiện `count == 4`: khi có 5 hoặc 6 cây bằng nhau thì vẫn làm được chân.
Sau khi bỏ 4 cây chân, hai cây còn lại có thể trùng độ dài với chân (ví dụ `9 9 9 9 9 9` ra `Elephant`).
Cách khác: sắp xếp 6 số rồi xét ba vị trí có thể của nhóm 4 cây liên tiếp.
''',
         tests=[dict(stdin="4 2 5 4 4 4\n", stdout="Bear\n"),
                dict(stdin="4 4 5 4 4 5\n", stdout="Elephant\n"),
                dict(stdin="1 2 3 4 5 6\n", stdout="Alien\n"),
                dict(stdin="9 9 9 9 9 9\n", stdout="Elephant\n"),
                dict(stdin="5 5 5 5 5 1\n", stdout="Bear\n"),
                dict(stdin="1 1 1 2 2 2\n", stdout="Alien\n"),
                dict(stdin="2 7 2 2 7 2\n", stdout="Elephant\n"),
                dict(stdin="3 1 3 3 2 3\n", stdout="Bear\n")]),

    dict(id="lr-139", num=139, part="II", topic="expr", level=2, mode="stdin",
         title="Phim viễn tưởng",
         statement=r'''
Để dựng bề mặt cho một bộ phim, người ta bắt đầu từ 4 điểm là 4 đỉnh của một hình vuông rồi lặp lại thao tác:
với **mỗi** hình vuông hiện có, thêm một điểm ở trung điểm mỗi cạnh và một điểm ở tâm, chia nó thành 4 hình vuông nhỏ.
Ban đầu có 4 điểm, sau 1 lần lặp có 9 điểm, sau 2 lần lặp có 25 điểm. Một điểm thuộc nhiều hình vuông chỉ được
lưu một lần. Hỏi sau `N` lần lặp cần lưu bao nhiêu điểm?

**Input:** một số nguyên dương `N` (1 ≤ N ≤ 15).

**Output:** số điểm cần lưu sau `N` lần lặp.
''',
         samples=3,
         starter=r'''
# Đếm số điểm trên một cạnh sau N lần lặp
# Các điểm tạo thành lưới vuông, nhân hai số đó với nhau
''',
         solution=r'''
n = int(input())
tren_canh = 2 ** n + 1          # mỗi lần lặp, số đoạn trên một cạnh tăng gấp đôi
print(tren_canh * tren_canh)
''',
         hints=["Vẽ ra: ban đầu mỗi cạnh có 2 điểm (lưới 2 × 2 = 4), sau 1 lần có 3 điểm (3 × 3 = 9), sau 2 lần có 5 điểm (5 × 5 = 25).",
                "Mỗi lần lặp, mỗi đoạn trên cạnh bị chia đôi, nên số đoạn trên cạnh là 2^N và số điểm trên cạnh là `2^N + 1`.",
                "Các điểm tạo thành lưới vuông nên đáp án là `(2**N + 1) ** 2`. Không cần mô phỏng từng lần lặp."],
         explain=r'''
Sau `N` lần lặp, cạnh hình vuông ban đầu bị chia thành `2^N` đoạn bằng nhau, các điểm là mọi giao điểm của lưới
`(2^N + 1) × (2^N + 1)`. Kiểm tra với ví dụ: N = 5 cho 33² = 1089. Với N = 15 đáp án là 32769² = 1 073 807 361,
vượt quá `int` 32 bit trong C khi tính toán trung gian nhưng Python xử lý số nguyên lớn tự động.
''',
         tests=[dict(stdin="1\n", stdout="9\n"),
                dict(stdin="2\n", stdout="25\n"),
                dict(stdin="5\n", stdout="1089\n"),
                dict(stdin="3\n", stdout="81\n"),
                dict(stdin="4\n", stdout="289\n"),
                dict(stdin="10\n", stdout="1050625\n"),
                dict(stdin="15\n", stdout="1073807361\n")]),
]

PROBLEMS += [
    dict(id="lr-140", num=140, part="II", topic="cond", level=1, mode="stdin",
         title="Chẵn lẻ",
         statement=r'''
Cho số nguyên `n`. In `1` nếu `n` chẵn, in `0` nếu `n` lẻ.

**Input:** một số nguyên `n` (0 ≤ n ≤ 10 000 000).

**Output:** `1` hoặc `0`.
''',
         samples=2,
         starter=r'''
# Đọc n, xét số dư khi chia cho 2 rồi in 1 hoặc 0
''',
         solution=r'''
n = int(input())
if n % 2 == 0:
    print(1)
else:
    print(0)
''',
         hints=["2 chia 2 dư 0 nên là số chẵn (in 1); 3 chia 2 dư 1 nên là số lẻ (in 0).",
                "Số chẵn là số chia hết cho 2: điều kiện `n % 2 == 0`.",
                "Chú ý đề yêu cầu chẵn in 1, lẻ in 0 (dễ in ngược). Số 0 là số chẵn."],
         explain=r'''
Chỉ cần xét `n % 2`. Có thể viết gọn `print(1 - n % 2)` vì `n % 2` bằng 0 với số chẵn và 1 với số lẻ.
Lỗi hay gặp là in ngược (chẵn in 0) theo thói quen "dư 0 thì in 0". Với số âm, `%` của Python vẫn cho 0 hoặc 1,
còn trong C `-3 % 2` bằng `-1`, nên điều kiện `n % 2 == 0` an toàn hơn `n % 2 == 1`.
''',
         tests=[dict(stdin="2\n", stdout="1\n"),
                dict(stdin="3\n", stdout="0\n"),
                dict(stdin="0\n", stdout="1\n"),
                dict(stdin="1\n", stdout="0\n"),
                dict(stdin="10000000\n", stdout="1\n"),
                dict(stdin="9999999\n", stdout="0\n")]),

    dict(id="lr-141", num=141, part="II", topic="cond", level=1, mode="stdin",
         title="Tam giác vuông (2)",
         statement=r'''
Cho ba số nguyên `a`, `b`, `c` (có thể âm hoặc bằng 0). In `1` nếu ba số này là độ dài ba cạnh của một
tam giác vuông, ngược lại in `0`. Độ dài cạnh phải là số **dương**; ba số có thể cho theo thứ tự bất kỳ.

**Input:** một dòng gồm ba số nguyên `a`, `b`, `c`, mỗi số nằm trong phạm vi `int` 32 bit
(từ −2 147 483 648 đến 2 147 483 647).

**Output:** `1` hoặc `0`.
''',
         samples=1,
         starter=r'''
# Kiểm tra ba số đều dương
# Sắp xếp rồi kiểm tra định lý Pytago, in 1 hoặc 0
''',
         solution=r'''
a, b, c = sorted(map(int, input().split()))   # c là số lớn nhất
if a > 0 and a * a + b * b == c * c:          # số nhỏ nhất dương thì cả ba đều dương
    print(1)
else:
    print(0)
''',
         hints=["`3 4 5` cho 3² + 4² = 5² nên in 1. Còn `0 5 5` cũng có 0² + 5² = 5² nhưng cạnh dài 0 không tồn tại, nên in 0.",
                "Hai điều kiện: cả ba số dương, và bình phương số lớn nhất bằng tổng bình phương hai số còn lại.",
                "Sắp xếp ba số; khi đó chỉ cần kiểm tra số nhỏ nhất `> 0` và `a*a + b*b == c*c`."],
         explain=r'''
Khác bài 135, ở đây số có thể âm hoặc bằng 0, nên phải kiểm tra dương trước (ví dụ `-3 -4 -5` vẫn thỏa đẳng thức
bình phương nhưng không phải tam giác). Trong C, `a * a` với `a` khoảng 2·10^9 bị **tràn** kiểu `int` và cho kết quả sai;
Python dùng số nguyên không giới hạn nên `1200000000 1600000000 2000000000` được tính đúng là tam giác vuông.
''',
         tests=[dict(stdin="3 4 5\n", stdout="1\n"),
                dict(stdin="5 4 3\n", stdout="1\n"),
                dict(stdin="0 5 5\n", stdout="0\n"),
                dict(stdin="-3 -4 -5\n", stdout="0\n"),
                dict(stdin="0 0 0\n", stdout="0\n"),
                dict(stdin="1200000000 1600000000 2000000000\n", stdout="1\n"),
                dict(stdin="2147483647 1 2147483647\n", stdout="0\n")]),

    dict(id="lr-142", num=142, part="II", topic="cond", level=1, mode="stdin",
         title="Lớn nhất và bé nhất",
         statement=r'''
Cho 5 số nguyên. In ra số bé nhất và số lớn nhất trong 5 số đó.

**Input:** một dòng gồm 5 số nguyên, mỗi số nằm trong phạm vi `int` 32 bit.

**Output:** trên một dòng, in **số bé nhất trước**, rồi đến số lớn nhất, cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Đọc 5 số, dùng hai biến lưu số bé nhất và lớn nhất
# In số bé nhất rồi đến số lớn nhất
''',
         solution=r'''
so = list(map(int, input().split()))
be, lon = so[0], so[0]
for x in so:
    if x < be:
        be = x
    if x > lon:
        lon = x
print(be, lon)
''',
         hints=["Với `1 2 4 4 100000`: bé nhất là 1, lớn nhất là 100000, in `1 100000`.",
                "Giữ hai biến `be` và `lon`, cùng khởi tạo bằng số đầu tiên; duyệt các số và cập nhật từng biến.",
                "Dùng hai lệnh `if` riêng (không dùng `elif`) để một số vừa có thể cập nhật `be` vừa có thể cập nhật `lon`. "
                "Nhớ in số bé trước."],
         explain=r'''
Khởi tạo cả hai biến bằng phần tử đầu tiên giúp đúng với mọi dữ liệu, kể cả số âm (khởi tạo `lon = 0` sẽ sai nếu
mọi số đều âm). Có thể viết gọn `print(min(so), max(so))`. Đề gốc ghi "in ra số lớn nhất và số bé nhất" nhưng phần
OUTPUT và ví dụ đều in số bé nhất trước, nên ta theo thứ tự đó.
''',
         tests=[dict(stdin="1 2 4 4 100000\n", stdout="1 100000\n"),
                dict(stdin="5 5 5 5 5\n", stdout="5 5\n"),
                dict(stdin="9 8 7 6 5\n", stdout="5 9\n"),
                dict(stdin="-1 -2147483648 0 2147483647 3\n", stdout="-2147483648 2147483647\n"),
                dict(stdin="-5 -3 -9 -1 -7\n", stdout="-9 -1\n")]),

    dict(id="lr-143", num=143, part="II", topic="cond", level=2, mode="stdin",
         title="Bốn lần xuất hiện",
         statement=r'''
Cho 5 số nguyên. In `1` nếu có **đúng 4** số cùng tính chẵn lẻ (4 số chẵn và 1 số lẻ, hoặc 4 số lẻ và 1 số chẵn),
ngược lại in `0`.

**Input:** một dòng gồm 5 số nguyên, mỗi số nằm trong phạm vi `int` 32 bit (có thể âm).

**Output:** `1` hoặc `0`.
''',
         samples=1,
         starter=r'''
# Đếm số lượng số chẵn trong 5 số
# Đúng 4 số cùng tính chẵn lẻ khi số chẵn bằng 4 hoặc bằng 1
''',
         solution=r'''
so = list(map(int, input().split()))
chan = 0
for x in so:
    if x % 2 == 0:
        chan += 1
le = 5 - chan
if chan == 4 or le == 4:
    print(1)
else:
    print(0)
''',
         hints=["`1 1 1 1 2` có 4 số lẻ và 1 số chẵn nên in 1. `2 4 6 8 10` có 5 số chẵn, không phải **đúng** 4, nên in 0.",
                "Chỉ cần đếm số chẵn; số lẻ là `5 - chan`. Kết quả là 1 khi một trong hai số đếm bằng đúng 4.",
                "Kiểm tra chẵn bằng `x % 2 == 0`; cách này đúng cả với số âm."],
         explain=r'''
Đếm số chẵn rồi suy ra số lẻ giúp tránh viết nhiều điều kiện. Chữ "đúng" quan trọng: 5 số cùng tính chẵn lẻ thì in 0.
Với số âm, Python cho `-3 % 2 == 1`, còn C cho `-3 % 2 == -1`; vì vậy trong C kiểm tra lẻ bằng `x % 2 == 1` sẽ sai,
còn kiểm tra chẵn bằng `x % 2 == 0` thì đúng ở cả hai ngôn ngữ. Lưu ý: phần OUTPUT của sách viết "có 4 số giống nhau",
mâu thuẫn với đề ("đúng 4 số có cùng tính chẵn lẻ"); ta theo đề, ví dụ của sách đúng với cả hai cách hiểu.
''',
         tests=[dict(stdin="1 1 1 1 2\n", stdout="1\n"),
                dict(stdin="2 4 6 8 10\n", stdout="0\n"),
                dict(stdin="1 3 5 7 9\n", stdout="0\n"),
                dict(stdin="2 4 6 8 1\n", stdout="1\n"),
                dict(stdin="-1 -3 5 7 2\n", stdout="1\n"),
                dict(stdin="1 2 3 4 5\n", stdout="0\n"),
                dict(stdin="0 -2 -4 7 6\n", stdout="1\n")]),

    dict(id="lr-144", num=144, part="II", topic="cond", level=1, mode="stdin",
         title="Số bé nhì",
         statement=r'''
Cho 5 số nguyên đôi một khác nhau. Tìm số bé thứ hai (số nhỏ nhất sau số bé nhất).

**Input:** một dòng gồm 5 số nguyên khác nhau, mỗi số nằm trong phạm vi `int` 32 bit.

**Output:** số bé thứ hai.
''',
         samples=1,
         starter=r'''
# Sắp xếp 5 số tăng dần
# Số bé nhì đứng ở vị trí thứ hai
''',
         solution=r'''
so = sorted(map(int, input().split()))   # sắp xếp tăng dần
print(so[1])                             # chỉ số 1 là phần tử thứ hai
''',
         hints=["Với `1 2 3 4 5`, số bé nhất là 1, số bé nhì là 2.",
                "Sau khi sắp xếp tăng dần, số bé nhì nằm ở vị trí thứ hai.",
                "Dùng `sorted(...)` rồi lấy phần tử có chỉ số `1` (chỉ số bắt đầu từ 0). Không phải `so[2]` hay `so[-2]`."],
         explain=r'''
Vì 5 số khác nhau nên sau khi sắp xếp, `so[1]` chính là số bé nhì. Cách không sắp xếp: giữ hai biến `be1 < be2`;
gặp `x < be1` thì `be2 = be1; be1 = x`, còn nếu `be1 < x < be2` thì `be2 = x`. Lỗi hay gặp là lấy `so[2]`
do quên chỉ số bắt đầu từ 0.
''',
         tests=[dict(stdin="1 2 3 4 5\n", stdout="2\n"),
                dict(stdin="5 4 3 2 1\n", stdout="2\n"),
                dict(stdin="10 -5 3 0 7\n", stdout="0\n"),
                dict(stdin="-2147483648 2147483647 0 1 -1\n", stdout="-1\n"),
                dict(stdin="100 1 50 2 60\n", stdout="2\n")]),

    dict(id="lr-145", num=145, part="II", topic="cond", level=2, mode="stdin",
         title="Chia",
         statement=r'''
Cho ba số nguyên `a`, `b`, `c`. In `/` nếu `a / b = c` hoặc `b / c = a` hoặc `c / a = b`, ngược lại in `0`.

Ở đây `x / y = z` hiểu là phép chia **đúng** (không làm tròn): số chia `y ≠ 0` và `x = y · z`.
Ví dụ `6 / 3 = 2` đúng, còn `5 / 2 = 2` sai.

**Input:** một dòng gồm ba số nguyên `a`, `b`, `c` (|a|, |b|, |c| ≤ 10^9).

**Output:** `/` hoặc `0`.
''',
         samples=1,
         starter=r'''
# Với từng đẳng thức x / y = z: kiểm tra y khác 0 và x == y * z
# Một trong ba đẳng thức đúng thì in "/", không thì in 0
''',
         solution=r'''
a, b, c = map(int, input().split())
# x / y = z (chia đúng) <=> y != 0 và x == y * z
if (b != 0 and a == b * c) or (c != 0 and b == c * a) or (a != 0 and c == a * b):
    print("/")
else:
    print(0)
''',
         hints=["Với `1 2 2`: `b / c = 2 / 2 = 1 = a` nên in `/`.",
                "Thay phép chia bằng phép nhân để tránh làm tròn: `x / y = z` tương đương `y != 0` và `x == y * z`.",
                "Viết ba điều kiện nối bằng `or`, mỗi điều kiện kiểm tra số chia khác 0 **trước** (nhờ `and` dừng sớm). "
                "Bẫy: `a // b == c` cho `5 // 2 == 2` là đúng, nhưng 5 / 2 = 2.5."],
         explain=r'''
So sánh bằng phép nhân số nguyên vừa chính xác vừa tránh lỗi chia cho 0. Nếu dùng `a // b == c` thì phép chia
làm tròn sẽ nhận nhầm `5 2 2`; trong C, `a / b` với số nguyên cũng cắt phần thập phân nên mắc đúng lỗi này.
Trường hợp `0 0 0` in `0` vì mọi phép chia đều có số chia bằng 0, còn `0 5 0` in `/` vì `0 / 5 = 0`.
Ba đẳng thức theo vòng `a, b, c` đã bao hết mọi cách chọn "hai số chia nhau bằng số còn lại".
''',
         tests=[dict(stdin="1 2 2\n", stdout="/\n"),
                dict(stdin="6 3 2\n", stdout="/\n"),
                dict(stdin="2 6 3\n", stdout="/\n"),
                dict(stdin="5 2 2\n", stdout="0\n"),
                dict(stdin="0 0 0\n", stdout="0\n"),
                dict(stdin="0 5 0\n", stdout="/\n"),
                dict(stdin="7 0 3\n", stdout="0\n"),
                dict(stdin="-6 2 -3\n", stdout="/\n"),
                dict(stdin="3 3 3\n", stdout="0\n")]),

    dict(id="lr-146", num=146, part="II", topic="cond", level=1, mode="stdin",
         title="Nhân",
         statement=r'''
Cho ba số nguyên `a`, `b`, `c`. In `*` nếu `a · b = c` hoặc `b · c = a` hoặc `c · a = b`
(tức là có hai số mà tích bằng số còn lại), ngược lại in `0`.

**Input:** một dòng gồm ba số nguyên `a`, `b`, `c`, mỗi số nằm trong phạm vi `int` 32 bit.

**Output:** `*` hoặc `0`.
''',
         samples=1,
         starter=r'''
# Kiểm tra ba đẳng thức a*b == c, b*c == a, c*a == b
# In "*" nếu có ít nhất một đẳng thức đúng, không thì in 0
''',
         solution=r'''
a, b, c = map(int, input().split())
if a * b == c or b * c == a or c * a == b:
    print("*")
else:
    print(0)
''',
         hints=["Với `1 2 2`: `a · b = 1 · 2 = 2 = c` nên in `*`.",
                "Có ba cách chọn \"hai số nhân với nhau\", mỗi cách so với số còn lại; nối ba điều kiện bằng `or`.",
                "Chú ý in ký tự `*` trong dấu nháy: `print(\"*\")`, còn trường hợp sai in số 0."],
         explain=r'''
Phép nhân giao hoán nên ba đẳng thức `a·b = c`, `b·c = a`, `c·a = b` đã đủ mọi trường hợp.
Python tính tích chính xác với số lớn: `100000 100000 1410065408` in `0` vì 100000 · 100000 = 10^10.
Trong C, tích này **tràn** `int` và bị quấn thành đúng 1410065408, nên chương trình C viết vội sẽ in nhầm `*`.
''',
         tests=[dict(stdin="1 2 2\n", stdout="*\n"),
                dict(stdin="2 3 6\n", stdout="*\n"),
                dict(stdin="6 2 3\n", stdout="*\n"),
                dict(stdin="2 2 5\n", stdout="0\n"),
                dict(stdin="0 0 0\n", stdout="*\n"),
                dict(stdin="0 5 7\n", stdout="0\n"),
                dict(stdin="-2 3 -6\n", stdout="*\n"),
                dict(stdin="100000 100000 1410065408\n", stdout="0\n")]),
]

PROBLEMS += [
    dict(id="lr-147", num=147, part="II", topic="cond", level=1, mode="stdin",
         title="Trừ",
         statement=r'''
Cho ba số nguyên `a`, `b`, `c`. In `-` nếu `a − b = c` hoặc `b − c = a` hoặc `c − a = b`
(tức là có hai số mà hiệu bằng số còn lại), ngược lại in `0`.

**Input:** một dòng gồm ba số nguyên `a`, `b`, `c`, mỗi số nằm trong phạm vi `int` 32 bit.

**Output:** `-` hoặc `0`.
''',
         samples=1,
         starter=r'''
# Kiểm tra ba đẳng thức a - b == c, b - c == a, c - a == b
# In "-" nếu có ít nhất một đẳng thức đúng, không thì in 0
''',
         solution=r'''
a, b, c = map(int, input().split())
if a - b == c or b - c == a or c - a == b:
    print("-")
else:
    print(0)
''',
         hints=["Với `1 2 3`: `c − a = 3 − 1 = 2 = b` nên in `-`.",
                "Viết đúng ba đẳng thức của đề rồi nối bằng `or`.",
                "`x − y = z` tương đương `x = y + z`, nên ba đẳng thức trên nghĩa là: có một số bằng tổng hai số còn lại."],
         explain=r'''
Ba đẳng thức `a − b = c`, `b − c = a`, `c − a = b` lần lượt tương đương `a = b + c`, `b = a + c`, `c = a + b`,
nên chúng đã bao hết mọi cách chọn "hai số có hiệu bằng số còn lại" (ví dụ `b − a = c` cũng chính là `b = a + c`).
Trường hợp `0 0 0` in `-` vì 0 − 0 = 0. Nhớ in ký tự `-` trong dấu nháy, nếu viết `print(-)` sẽ lỗi cú pháp.
''',
         tests=[dict(stdin="1 2 3\n", stdout="-\n"),
                dict(stdin="5 3 2\n", stdout="-\n"),
                dict(stdin="1 1 1\n", stdout="0\n"),
                dict(stdin="0 0 0\n", stdout="-\n"),
                dict(stdin="4 4 0\n", stdout="-\n"),
                dict(stdin="-1 2 3\n", stdout="-\n"),
                dict(stdin="10 20 40\n", stdout="0\n")]),

    dict(id="lr-148", num=148, part="II", topic="cond", level=1, mode="stdin",
         title="Dư",
         statement=r'''
Cho hai số nguyên dương `a` và `b`. In `%` nếu `a` chia hết cho `b`, ngược lại in `0`.

**Input:** một dòng gồm hai số nguyên dương `a`, `b` (không vượt quá 2 147 483 647).

**Output:** `%` hoặc `0`.
''',
         samples=1,
         starter=r'''
# Đọc a, b; a chia hết cho b khi số dư bằng 0
''',
         solution=r'''
a, b = map(int, input().split())
if a % b == 0:
    print("%")
else:
    print(0)
''',
         hints=["Với `2 1`: 2 chia 1 dư 0, nên in `%`. Với `2 4`: 2 chia 4 dư 2, nên in `0`.",
                "`a` chia hết cho `b` khi `a % b == 0` (chú ý thứ tự: `a` là số bị chia).",
                "In ký tự `%` dưới dạng chuỗi `\"%\"`."],
         explain=r'''
Phép `a % b` cho số dư của `a` khi chia cho `b`; bằng 0 nghĩa là chia hết. Lỗi hay gặp là đảo thứ tự thành `b % a`.
Khi `a < b` (ví dụ `2 4`) thì `a % b == a ≠ 0` nên không chia hết. Đề bảo đảm `b > 0` nên không lo chia cho 0.
''',
         tests=[dict(stdin="2 1\n", stdout="%\n"),
                dict(stdin="7 2\n", stdout="0\n"),
                dict(stdin="2 4\n", stdout="0\n"),
                dict(stdin="100 10\n", stdout="%\n"),
                dict(stdin="1 1\n", stdout="%\n"),
                dict(stdin="2147483647 1\n", stdout="%\n"),
                dict(stdin="999999999 333333333\n", stdout="%\n")]),

    dict(id="lr-149", num=149, part="II", topic="cond", level=1, mode="stdin",
         title="Cộng",
         statement=r'''
Cho ba số nguyên `a`, `b`, `c`. In `+` nếu `a + b = c` hoặc `b + c = a` hoặc `c + a = b`
(tức là có hai số mà tổng bằng số còn lại), ngược lại in `0`.

**Input:** một dòng gồm ba số nguyên `a`, `b`, `c`, mỗi số nằm trong phạm vi `int` 32 bit.

**Output:** `+` hoặc `0`.
''',
         samples=1,
         starter=r'''
# Kiểm tra ba đẳng thức a + b == c, b + c == a, c + a == b
''',
         solution=r'''
a, b, c = map(int, input().split())
if a + b == c or b + c == a or c + a == b:
    print("+")
else:
    print(0)
''',
         hints=["Với `1 2 3`: `a + b = 3 = c` nên in `+`.",
                "Có ba cách chọn hai số để cộng, mỗi cách so với số còn lại; nối bằng `or`.",
                "Chú ý số âm: `-1 1 0` có `a + b = 0 = c` nên in `+`."],
         explain=r'''
Ba đẳng thức đã bao mọi cách chọn vì phép cộng giao hoán. Python cộng chính xác với số lớn:
`2147483647 1 -2147483648` in `0` vì 2147483647 + 1 = 2147483648. Trong C, phép cộng này tràn `int`
(hành vi không xác định, thường quấn thành −2147483648), nên chương trình C có thể in nhầm `+`.
''',
         tests=[dict(stdin="1 2 3\n", stdout="+\n"),
                dict(stdin="3 1 2\n", stdout="+\n"),
                dict(stdin="5 5 5\n", stdout="0\n"),
                dict(stdin="0 0 0\n", stdout="+\n"),
                dict(stdin="-1 1 0\n", stdout="+\n"),
                dict(stdin="10 4 7\n", stdout="0\n"),
                dict(stdin="2147483647 1 -2147483648\n", stdout="0\n")]),

    dict(id="lr-150", num=150, part="II", topic="cond", level=1, mode="stdin",
         title="Hai anh em",
         statement=r'''
Cho ngày sinh của hai anh em. In `1` nếu người thứ nhất là anh (sinh trước), in `2` nếu người thứ hai là anh.
Dữ liệu bảo đảm hai ngày sinh khác nhau và hợp lệ.

**Input:** hai dòng, mỗi dòng gồm ba số nguyên `a b c`: ngày `a`, tháng `b`, năm `c`.

**Output:** `1` hoặc `2`.
''',
         samples=1,
         starter=r'''
# Đọc ngày, tháng, năm của hai người
# So sánh năm trước, rồi đến tháng, rồi đến ngày
''',
         solution=r'''
d1, m1, y1 = map(int, input().split())
d2, m2, y2 = map(int, input().split())
# Gộp thành một số dạng năm-tháng-ngày: số nhỏ hơn là sinh trước
k1 = y1 * 10000 + m1 * 100 + d1
k2 = y2 * 10000 + m2 * 100 + d2
if k1 < k2:
    print(1)
else:
    print(2)
''',
         hints=["27/2/1971 và 30/3/1971 cùng năm, tháng 2 sớm hơn tháng 3, nên người 1 là anh.",
                "So sánh theo thứ tự ưu tiên: năm trước; nếu cùng năm thì so tháng; cùng tháng thì so ngày.",
                "Mẹo: đổi ngày sinh thành số `năm * 10000 + tháng * 100 + ngày` rồi so sánh hai số. "
                "Bẫy: so ngày trước (27 < 30) chỉ đúng khi cùng tháng, cùng năm."],
         explain=r'''
Số `năm·10000 + tháng·100 + ngày` giữ đúng thứ tự thời gian vì tháng ≤ 12 và ngày ≤ 31 không "tràn" sang hàng năm.
Cách khác trong Python là so sánh bộ: `(y1, m1, d1) < (y2, m2, d2)`, Python so phần tử đầu trước rồi mới đến phần tử sau.
Lỗi hay gặp là nhầm "anh" là người sinh **sau** (số lớn hơn); người sinh trước mới là anh.
''',
         tests=[dict(stdin="27 2 1971\n30 3 1971\n", stdout="1\n"),
                dict(stdin="1 1 2000\n31 12 1999\n", stdout="2\n"),
                dict(stdin="15 6 1990\n14 6 1990\n", stdout="2\n"),
                dict(stdin="15 6 1990\n15 7 1990\n", stdout="1\n"),
                dict(stdin="31 12 1980\n1 1 1981\n", stdout="1\n"),
                dict(stdin="5 5 2005\n5 5 2004\n", stdout="2\n")]),

    dict(id="lr-151", num=151, part="II", topic="cond", level=2, mode="stdin",
         title="Số nghiệm",
         statement=r'''
Cho phương trình `a·x² + b·x + c = 0` với hệ số nguyên (hệ số `a` có thể bằng 0). Hãy cho biết phương trình có
bao nhiêu nghiệm thực; nếu có vô số nghiệm thì in `inf`.

**Input:** một dòng gồm ba số nguyên `a`, `b`, `c`, mỗi số nằm trong phạm vi `int` 32 bit.

**Output:** số nghiệm thực (`0`, `1` hoặc `2`), hoặc `inf`.
''',
         samples=1,
         starter=r'''
# Xét a == 0 (phương trình bậc nhất, kể cả trường hợp b == 0) riêng
# Khi a != 0 thì dựa vào dấu của delta = b*b - 4*a*c
''',
         solution=r'''
a, b, c = map(int, input().split())
if a == 0:                      # phương trình bậc nhất b*x + c = 0
    if b != 0:
        print(1)
    elif c == 0:                # 0 = 0: mọi x đều là nghiệm
        print("inf")
    else:                       # c = 0 vô lý
        print(0)
else:
    delta = b * b - 4 * a * c
    if delta > 0:
        print(2)
    elif delta == 0:
        print(1)
    else:
        print(0)
''',
         hints=["`1 -2 1`: delta = 4 − 4 = 0 nên có 1 nghiệm (x = 1).",
                "Tách hai trường hợp lớn: `a == 0` (không còn là bậc hai) và `a != 0` (xét delta = b² − 4ac).",
                "Khi `a == 0`: nếu `b != 0` có 1 nghiệm; nếu `b == 0` thì còn `c = 0`: đúng với mọi x khi `c == 0` (in `inf`), "
                "vô nghiệm khi `c != 0`. Bẫy: quên trường hợp `a == 0` thì công thức delta cho kết quả sai."],
         explain=r'''
Khi `a ≠ 0`, dấu của delta quyết định số nghiệm: dương 2 nghiệm, bằng 0 một nghiệm kép, âm vô nghiệm thực.
Khi `a = 0` phương trình suy biến thành bậc nhất hoặc hằng đẳng, phải xử lý riêng (ví dụ `0 0 0` là vô số nghiệm,
`0 0 5` vô nghiệm, `0 3 -6` có 1 nghiệm). Python tính `b*b - 4*a*c` chính xác với hệ số cỡ 2·10^9;
trong C phép tính này tràn `int`, cần dùng `long long` hoặc `double`.
''',
         tests=[dict(stdin="1 -2 1\n", stdout="1\n"),
                dict(stdin="1 0 -1\n", stdout="2\n"),
                dict(stdin="1 0 1\n", stdout="0\n"),
                dict(stdin="0 0 0\n", stdout="inf\n"),
                dict(stdin="0 0 5\n", stdout="0\n"),
                dict(stdin="0 3 -6\n", stdout="1\n"),
                dict(stdin="-1 2 -1\n", stdout="1\n"),
                dict(stdin="2147483647 2147483647 2147483647\n", stdout="0\n"),
                dict(stdin="-2147483648 0 2147483647\n", stdout="2\n")]),

    dict(id="lr-152", num=152, part="II", topic="list", level=2, mode="stdin",
         title="Năm số",
         statement=r'''
Cho 5 số nguyên. In ra số xuất hiện nhiều lần nhất; nếu có nhiều số cùng xuất hiện nhiều nhất thì in số **lớn nhất**
trong các số đó.

**Input:** một dòng gồm 5 số nguyên, mỗi số nằm trong phạm vi `int` 32 bit.

**Output:** số tìm được.
''',
         samples=1,
         starter=r'''
# Với mỗi số, đếm số lần xuất hiện của nó
# Chọn số có số lần lớn nhất; bằng nhau thì chọn số lớn hơn
''',
         solution=r'''
so = list(map(int, input().split()))
tot = so[0]
for x in so:
    # x tốt hơn nếu xuất hiện nhiều hơn, hoặc xuất hiện bằng nhưng lớn hơn
    if so.count(x) > so.count(tot) or (so.count(x) == so.count(tot) and x > tot):
        tot = x
print(tot)
''',
         hints=["`1 3 3 4 4`: số 3 và số 4 cùng xuất hiện 2 lần, chọn số lớn hơn là 4.",
                "Với mỗi số `x`, `so.count(x)` cho biết `x` xuất hiện mấy lần. Cần tìm \"số tốt nhất\" theo hai tiêu chí.",
                "Giữ biến `tot` là đáp án tạm thời; thay `tot = x` khi `x` xuất hiện nhiều hơn, **hoặc** xuất hiện bằng nhưng lớn hơn. "
                "Bẫy: `1 2 3 4 5` mỗi số xuất hiện 1 lần, đáp án là 5."],
         explain=r'''
Tiêu chí so sánh là cặp (số lần xuất hiện, giá trị): ưu tiên số lần, hòa thì xét giá trị. Điều kiện trong `if`
diễn đạt đúng thứ tự ưu tiên đó. Có thể viết gọn bằng `max(so, key=lambda x: (so.count(x), x))`.
Lỗi hay gặp là quên luật hòa và in số xuất hiện nhiều nhất đầu tiên gặp được (ở ví dụ sẽ in 3 thay vì 4).
''',
         tests=[dict(stdin="1 3 3 4 4\n", stdout="4\n"),
                dict(stdin="1 2 3 4 5\n", stdout="5\n"),
                dict(stdin="7 7 7 1 1\n", stdout="7\n"),
                dict(stdin="-1 -1 -2 -2 -3\n", stdout="-1\n"),
                dict(stdin="5 5 5 5 5\n", stdout="5\n"),
                dict(stdin="2 9 2 9 1\n", stdout="9\n"),
                dict(stdin="8 3 8 3 3\n", stdout="3\n")]),

    dict(id="lr-153", num=153, part="II", topic="cond", level=2, mode="stdin",
         title="Ngữ pháp",
         statement=r'''
Chính tả tiếng Việt có quy tắc viết âm đầu: trước `e`, `ê`, `i` viết `ngh`, `gh`, `k`; trước các âm khác viết
`ng`, `g`, `c`. Cho một từ gồm đúng 3 chữ cái Latinh không dấu (có thể có chữ hoa). Không phân biệt hoa thường,
hãy kiểm tra từ đó có vi phạm quy tắc nào trong bảng sau không:

| Từ bắt đầu bằng | Chữ cái đứng ngay sau phần đầu đó |
|---|---|
| `ngh` | phải là `e` hoặc `i` |
| `ng` (chữ thứ ba không phải `h`) | không được là `e`, `i` |
| `gh` | phải là `e` hoặc `i` |
| `g` (chữ thứ hai không phải `h`) | không được là `e` |
| `k` (chữ thứ hai không phải `h`) | phải là `e`, `i` hoặc `y` |
| `c` (chữ thứ hai không phải `h`) | không được là `e`, `i`, `y` |

Nếu sau phần đầu không còn chữ cái nào (từ `ngh`) thì coi là sai. Từ bắt đầu bằng chữ cái khác luôn được coi là đúng.

**Input:** một dòng chứa từ gồm 3 chữ cái.

**Output:** `1` nếu từ đúng chính tả theo bảng trên, ngược lại `0`.
''',
         samples=1,
         starter=r'''
# Đổi từ về chữ thường, xác định phần đầu (ngh, ng, gh, g, k, c)
# Lấy chữ cái ngay sau phần đầu và kiểm tra theo bảng
''',
         solution=r'''
w = input().strip().lower()
dung = True
if w.startswith("ngh"):
    dung = w[3:4] in ("e", "i")      # từ 3 chữ: w[3:4] là chuỗi rỗng, nên luôn sai
elif w.startswith("ng"):
    dung = w[2] not in ("e", "i")
elif w.startswith("gh"):
    dung = w[2] in ("e", "i")
elif w[0] == "g":
    dung = w[1] != "e"
elif w[0] == "k" and w[1] != "h":
    dung = w[1] in ("e", "i", "y")
elif w[0] == "c" and w[1] != "h":
    dung = w[1] not in ("e", "i", "y")
if dung:
    print(1)
else:
    print(0)
''',
         hints=["`Ngi` bắt đầu bằng `ng`, ngay sau là `i`: phải viết `nghi`, nên in 0. Còn `nga`, `ghe`, `kem` đều đúng.",
                "Đổi về chữ thường bằng `.lower()`. Xét phần đầu **dài trước, ngắn sau**: `ngh` trước `ng`, `gh` trước `g`, "
                "vì `elif` dừng ở nhánh đúng đầu tiên.",
                "Mỗi nhánh lấy chữ cái ngay sau phần đầu (`w[2]` sau `ng`/`gh`, `w[1]` sau `g`/`k`/`c`) rồi so với bảng. "
                "Bẫy: `\"\" in \"ei\"` là `True` (chuỗi rỗng nằm trong mọi chuỗi), nên hãy so bằng bộ `(\"e\", \"i\")`."],
         explain=r'''
Đề gốc chỉ ghi "đúng ngữ pháp tiếng Việt" mà không nêu luật, nên ta cố định các quy tắc ng/ngh, g/gh, c/k ở bảng trên
(đúng với ví dụ `Ngi` → 0). Thứ tự các nhánh rất quan trọng: nếu xét `g` trước `gh` thì `ghe` bị xử lý nhầm.
Các từ `kh…`, `ch…` là âm đầu khác nên không bị kiểm tra (`khi`, `cho` đều đúng). Dùng `w[3:4]` thay cho `w[3]`
để không bị lỗi `IndexError` khi từ chỉ có 3 chữ.
''',
         tests=[dict(stdin="Ngi\n", stdout="0\n"),
                dict(stdin="nga\n", stdout="1\n"),
                dict(stdin="Nge\n", stdout="0\n"),
                dict(stdin="ngh\n", stdout="0\n"),
                dict(stdin="ghe\n", stdout="1\n"),
                dict(stdin="Gha\n", stdout="0\n"),
                dict(stdin="gio\n", stdout="1\n"),
                dict(stdin="gen\n", stdout="0\n"),
                dict(stdin="kem\n", stdout="1\n"),
                dict(stdin="Kao\n", stdout="0\n"),
                dict(stdin="khi\n", stdout="1\n"),
                dict(stdin="cam\n", stdout="1\n"),
                dict(stdin="cia\n", stdout="0\n"),
                dict(stdin="cho\n", stdout="1\n"),
                dict(stdin="Tao\n", stdout="1\n")]),
]

PROBLEMS += [
    dict(id="lr-154", num=154, part="II", topic="dict", level=1, mode="stdin",
         title="World Cup",
         statement=r'''
Cho một năm `n`. Nếu năm đó có FIFA World Cup thì in tên đội vô địch, ngược lại in `Vietnam`.
Dùng bảng đội vô địch sau (các năm 1954, 1974, 1990 đội Tây Đức vô địch, ghi là `Germany`):

| Năm | Vô địch | Năm | Vô địch |
|---|---|---|---|
| 1930 | Uruguay | 1974 | Germany |
| 1934 | Italy | 1978 | Argentina |
| 1938 | Italy | 1982 | Italy |
| 1950 | Uruguay | 1986 | Argentina |
| 1954 | Germany | 1990 | Germany |
| 1958 | Brazil | 1994 | Brazil |
| 1962 | Brazil | 1998 | France |
| 1966 | England | 2002 | Brazil |
| 1970 | Brazil | 2006 | Italy |
| | | 2010 | Spain |
| | | 2014 | Germany |

**Input:** một số nguyên `n` (0 ≤ n ≤ 2015).

**Output:** tên đội vô địch năm `n` (viết đúng như bảng), hoặc `Vietnam` nếu năm đó không có World Cup.
''',
         samples=1,
         starter=r'''
# Lưu bảng năm -> đội vô địch
# Tra năm n trong bảng; không có thì in Vietnam
''',
         solution=r'''
vo_dich = {
    1930: "Uruguay", 1934: "Italy", 1938: "Italy", 1950: "Uruguay",
    1954: "Germany", 1958: "Brazil", 1962: "Brazil", 1966: "England",
    1970: "Brazil", 1974: "Germany", 1978: "Argentina", 1982: "Italy",
    1986: "Argentina", 1990: "Germany", 1994: "Brazil", 1998: "France",
    2002: "Brazil", 2006: "Italy", 2010: "Spain", 2014: "Germany",
}
n = int(input())
print(vo_dich.get(n, "Vietnam"))   # không có khóa n thì lấy giá trị mặc định
''',
         hints=["Năm 2014 có World Cup, Germany vô địch. Năm 1942 không tổ chức (chiến tranh), nên in `Vietnam`.",
                "Không có công thức nào cho đội vô địch: cần lưu cả bảng trong chương trình rồi tra cứu.",
                "Dùng dict `{năm: đội}` và `vo_dich.get(n, \"Vietnam\")`. Đừng suy luận \"năm chia hết cho 4\": 1942, 1946 không có giải."],
         explain=r'''
Đây là bài tra bảng: dict cho phép tra năm trực tiếp, còn phương thức `get` trả về giá trị mặc định `"Vietnam"`
khi năm không có trong bảng. Cách dùng `if/elif` với 20 nhánh cũng đúng nhưng dài và dễ gõ sai.
Bẫy thường gặp là cho rằng mọi năm chia hết cho 4 từ 1930 đều có World Cup; thực tế giải bị hoãn năm 1942 và 1946.
Tên đội phải viết đúng từng ký tự như bảng (`Germany`, không phải `West Germany`).
''',
         tests=[dict(stdin="2014\n", stdout="Germany\n"),
                dict(stdin="1930\n", stdout="Uruguay\n"),
                dict(stdin="1942\n", stdout="Vietnam\n"),
                dict(stdin="1954\n", stdout="Germany\n"),
                dict(stdin="1966\n", stdout="England\n"),
                dict(stdin="2010\n", stdout="Spain\n"),
                dict(stdin="2015\n", stdout="Vietnam\n"),
                dict(stdin="0\n", stdout="Vietnam\n"),
                dict(stdin="1998\n", stdout="France\n"),
                dict(stdin="1986\n", stdout="Argentina\n")]),

    dict(id="lr-155", num=155, part="II", topic="cond", level=1, mode="stdin",
         title="Thời đại",
         statement=r'''
Cho một năm `n`. Cho biết năm đó dòng họ nào cai trị nước ta, theo bảng niên đại đơn giản sau
(mỗi khoảng tính cả năm đầu và năm cuối):

| Từ năm | Đến năm | In ra | Ghi chú |
|---|---|---|---|
| 939 | 965 | `Ngo` | nhà Ngô |
| 968 | 979 | `Dinh` | nhà Đinh |
| 980 | 1008 | `Le` | nhà Tiền Lê |
| 1009 | 1224 | `Ly` | nhà Lý |
| 1225 | 1399 | `Tran` | nhà Trần |
| 1400 | 1406 | `Ho` | nhà Hồ |
| 1428 | 1526 | `Le` | nhà Hậu Lê (Lê sơ) |
| 1527 | 1591 | `Mac` | nhà Mạc |
| 1592 | 1788 | `Le` | Lê trung hưng |
| 1789 | 1945 | `Nguyen` | Tây Sơn rồi nhà Nguyễn (đều họ Nguyễn) |

Các năm không thuộc khoảng nào thì in `Khong`.

**Input:** một số nguyên `n` (0 ≤ n ≤ 2015).

**Output:** tên dòng họ (không dấu, chữ cái đầu viết hoa) hoặc `Khong`.
''',
         samples=1,
         starter=r'''
# Dùng chuỗi if/elif, mỗi nhánh kiểm tra n nằm trong một khoảng năm của bảng
# Không khớp khoảng nào thì in Khong
''',
         solution=r'''
n = int(input())
if 939 <= n <= 965:
    print("Ngo")
elif 968 <= n <= 979:
    print("Dinh")
elif 980 <= n <= 1008:
    print("Le")
elif 1009 <= n <= 1224:
    print("Ly")
elif 1225 <= n <= 1399:
    print("Tran")
elif 1400 <= n <= 1406:
    print("Ho")
elif 1428 <= n <= 1526:
    print("Le")
elif 1527 <= n <= 1591:
    print("Mac")
elif 1592 <= n <= 1788:
    print("Le")
elif 1789 <= n <= 1945:
    print("Nguyen")
else:
    print("Khong")
''',
         hints=["Năm 1010 (dời đô về Thăng Long) nằm trong khoảng 1009–1224 nên in `Ly`.",
                "Mỗi dòng của bảng là một điều kiện dạng `dau <= n <= cuoi`; nối các điều kiện bằng `elif`.",
                "Đừng quên các khoảng trống (ví dụ 966–967, 1407–1427, sau 1945) phải in `Khong`: đặt ở nhánh `else` cuối cùng."],
         explain=r'''
Python cho phép so sánh nối tiếp `939 <= n <= 965`, gọn hơn `n >= 939 and n <= 965`. Các khoảng trong bảng không giao
nhau nên thứ tự các nhánh không ảnh hưởng kết quả, nhưng sắp theo thời gian giúp dễ kiểm tra. Những năm biên như 1009
(Lý Công Uẩn lên ngôi) hay 1945 phải nằm đúng khoảng; hãy thử các năm đầu và cuối mỗi khoảng.
Sách không cho bảng niên đại cụ thể, nên bài này dùng bảng đơn giản ở trên để đáp án là duy nhất.
''',
         tests=[dict(stdin="1010\n", stdout="Ly\n"),
                dict(stdin="939\n", stdout="Ngo\n"),
                dict(stdin="966\n", stdout="Khong\n"),
                dict(stdin="1008\n", stdout="Le\n"),
                dict(stdin="1009\n", stdout="Ly\n"),
                dict(stdin="1225\n", stdout="Tran\n"),
                dict(stdin="1400\n", stdout="Ho\n"),
                dict(stdin="1420\n", stdout="Khong\n"),
                dict(stdin="1500\n", stdout="Le\n"),
                dict(stdin="1527\n", stdout="Mac\n"),
                dict(stdin="1700\n", stdout="Le\n"),
                dict(stdin="1789\n", stdout="Nguyen\n"),
                dict(stdin="1945\n", stdout="Nguyen\n"),
                dict(stdin="2015\n", stdout="Khong\n"),
                dict(stdin="0\n", stdout="Khong\n")]),

    dict(id="lr-156", num=156, part="II", topic="list", level=1, mode="stdin",
         title="Khác nhau 1",
         statement=r'''
Cho 5 số nguyên. Kiểm tra xem 5 số này có đôi một khác nhau hay không.

**Input:** một dòng gồm 5 số nguyên `a`, `b`, `c`, `d`, `e`, mỗi số thuộc đoạn [1, 1000].

**Output:** `YES` nếu cả 5 số đều khác nhau, ngược lại `NO`.
''',
         samples=2,
         starter=r'''
# So sánh từng cặp số (i < j); có cặp bằng nhau thì trả lời NO
''',
         solution=r'''
so = list(map(int, input().split()))
khac_nhau = True
for i in range(5):
    for j in range(i + 1, 5):       # mỗi cặp (i, j) chỉ xét một lần
        if so[i] == so[j]:
            khac_nhau = False
if khac_nhau:
    print("YES")
else:
    print("NO")
''',
         hints=["`1 2 3 4 6` không có hai số nào bằng nhau nên `YES`; `1 2 1 3 5` có hai số 1 nên `NO`.",
                "Chỉ cần tìm xem có **một cặp** số bằng nhau hay không. 5 số có 10 cặp.",
                "Hai vòng lặp lồng nhau với `j` chạy từ `i + 1` để không so một số với chính nó. "
                "Cách gọn: tập hợp `set(so)` bỏ các số trùng, nên 5 số khác nhau khi `len(set(so)) == 5`."],
         explain=r'''
Biến cờ `khac_nhau` ban đầu là `True` và chuyển thành `False` khi gặp cặp bằng nhau; chỉ cần một cặp là đủ kết luận `NO`.
Cho `j` chạy từ `i + 1` vừa tránh so `so[i]` với chính nó (luôn bằng), vừa không xét lại cặp đã xét.
Trong Python, `len(set(so)) == 5` cho cùng kết quả trong một dòng.
''',
         tests=[dict(stdin="1 2 3 4 6\n", stdout="YES\n"),
                dict(stdin="1 2 1 3 5\n", stdout="NO\n"),
                dict(stdin="5 4 3 2 1\n", stdout="YES\n"),
                dict(stdin="1 1 1 1 1\n", stdout="NO\n"),
                dict(stdin="1 2 3 4 1\n", stdout="NO\n"),
                dict(stdin="1000 999 998 997 1\n", stdout="YES\n"),
                dict(stdin="7 8 9 10 10\n", stdout="NO\n")]),

    dict(id="lr-157", num=157, part="II", topic="list", level=2, mode="stdin",
         title="Khác nhau 2",
         statement=r'''
Cho 5 số nguyên. Kiểm tra xem trong 5 số này có **đúng 3 số giống nhau** hay không, tức là có một giá trị xuất hiện
đúng 3 lần (hai số còn lại khác giá trị đó; chúng bằng nhau hay khác nhau đều được).

**Input:** một dòng gồm 5 số nguyên, mỗi số thuộc đoạn [1, 1000].

**Output:** `YES` hoặc `NO`.
''',
         samples=3,
         starter=r'''
# Đếm số lần xuất hiện của từng giá trị khác nhau
# YES khi có giá trị xuất hiện đúng 3 lần
''',
         solution=r'''
so = list(map(int, input().split()))
so_lan = []                 # số lần xuất hiện của từng giá trị khác nhau
for x in set(so):
    so_lan.append(so.count(x))
if 3 in so_lan:
    print("YES")
else:
    print("NO")
''',
         hints=["`1 2 1 4 1` có số 1 xuất hiện 3 lần nên `YES`. `1 1 2 1 1` có số 1 xuất hiện 4 lần, không phải đúng 3, nên `NO`.",
                "Lập \"bảng tần số\": với mỗi giá trị khác nhau, đếm số lần nó xuất hiện (`so.count(x)`).",
                "Duyệt `set(so)` để mỗi giá trị chỉ đếm một lần, gom các số lần vào một list rồi kiểm tra `3 in so_lan`. "
                "Bẫy: điều kiện `so.count(x) >= 3` sẽ nhận nhầm trường hợp 4 hoặc 5 số giống nhau."],
         explain=r'''
Bảng tần số mô tả đầy đủ "hình dạng" của 5 số: ví dụ `[1, 1, 3]` (một giá trị lặp 3 lần) hoặc `[2, 3]` (3 số giống nhau
và 2 số giống nhau khác). Cả hai trường hợp đều có đúng 3 số giống nhau nên in `YES`. Trường hợp `[1, 4]` hay `[5]`
có nhiều hơn 3 số giống nhau nên in `NO`. Cùng ý tưởng này giải được cả loạt bài "Khác nhau".
''',
         tests=[dict(stdin="1 2 1 4 1\n", stdout="YES\n"),
                dict(stdin="1 2 1 3 5\n", stdout="NO\n"),
                dict(stdin="1 1 2 1 1\n", stdout="NO\n"),
                dict(stdin="1 1 1 2 2\n", stdout="YES\n"),
                dict(stdin="5 5 5 5 5\n", stdout="NO\n"),
                dict(stdin="3 4 3 5 3\n", stdout="YES\n"),
                dict(stdin="2 2 3 3 4\n", stdout="NO\n"),
                dict(stdin="1 2 3 4 5\n", stdout="NO\n")]),

    dict(id="lr-158", num=158, part="II", topic="list", level=1, mode="stdin",
         title="Khác nhau 3",
         statement=r'''
Cho 5 số nguyên. Kiểm tra xem trong 5 số này có **đúng 4 số giống nhau** hay không (số còn lại khác giá trị đó).

**Input:** một dòng gồm 5 số nguyên, mỗi số thuộc đoạn [1, 1000].

**Output:** `YES` hoặc `NO`.
''',
         samples=3,
         starter=r'''
# Đếm số lần xuất hiện của từng giá trị
# YES khi có giá trị xuất hiện đúng 4 lần
''',
         solution=r'''
so = list(map(int, input().split()))
co = False
for x in so:
    if so.count(x) == 4:    # đúng 4 lần, không tính trường hợp 5 số bằng nhau
        co = True
if co:
    print("YES")
else:
    print("NO")
''',
         hints=["`1 1 1 4 1` có bốn số 1 nên `YES`; `1 1 1 1 1` có năm số 1, không phải đúng 4, nên `NO`.",
                "Với mỗi số `x`, đếm `so.count(x)`; chỉ cần một số có số lần bằng đúng 4.",
                "Dùng điều kiện `== 4` chứ không phải `>= 4`."],
         explain=r'''
Nếu có giá trị xuất hiện đúng 4 lần thì số còn lại chắc chắn khác giá trị đó, đúng yêu cầu đề.
Điều kiện `>= 4` sẽ nhận nhầm `1 1 1 1 1`. Theo cách bảng tần số ở bài trước, trường hợp `YES` ứng với bảng `[1, 4]`.
''',
         tests=[dict(stdin="1 1 1 4 1\n", stdout="YES\n"),
                dict(stdin="1 2 1 3 5\n", stdout="NO\n"),
                dict(stdin="1 1 1 1 1\n", stdout="NO\n"),
                dict(stdin="2 1 1 1 1\n", stdout="YES\n"),
                dict(stdin="3 3 3 4 4\n", stdout="NO\n"),
                dict(stdin="1000 1000 5 1000 1000\n", stdout="YES\n"),
                dict(stdin="1 2 3 4 5\n", stdout="NO\n")]),

    dict(id="lr-159", num=159, part="II", topic="list", level=2, mode="stdin",
         title="Khác nhau 5",
         statement=r'''
Cho 5 số nguyên. Kiểm tra xem 5 số này có gồm **đúng 2 cặp số giống nhau** hay không: 5 số phải có dạng
`(a, a)`, `(b, b)`, `c` (theo thứ tự bất kỳ) với `a`, `b`, `c` đôi một khác nhau.

**Input:** một dòng gồm 5 số nguyên, mỗi số thuộc đoạn [1, 1000].

**Output:** `YES` hoặc `NO`.
''',
         samples=3,
         starter=r'''
# Lập bảng số lần xuất hiện của các giá trị khác nhau, sắp xếp tăng dần
# Đúng 2 cặp khi bảng đó là [1, 2, 2]
''',
         solution=r'''
so = list(map(int, input().split()))
so_lan = []
for x in set(so):
    so_lan.append(so.count(x))
so_lan.sort()
if so_lan == [1, 2, 2]:     # hai giá trị lặp 2 lần, một giá trị xuất hiện 1 lần
    print("YES")
else:
    print("NO")
''',
         hints=["`1 1 4 4 2`: cặp (1, 1), cặp (4, 4) và số 2 nên `YES`. `1 2 1 2 2` có ba số 2, không phải dạng 2 cặp, nên `NO`.",
                "Đếm số lần xuất hiện của từng giá trị khác nhau, ta được một danh sách như `[2, 2, 1]` hay `[2, 3]`.",
                "Sắp xếp danh sách số lần rồi so với `[1, 2, 2]`. Bẫy: chỉ đếm \"có 2 giá trị lặp lại\" sẽ nhận nhầm `1 2 1 2 2`."],
         explain=r'''
Dạng `(a, a), (b, b), c` với `a, b, c` khác nhau tương đương đúng với bảng tần số `[1, 2, 2]` sau khi sắp xếp.
Sắp xếp giúp không phụ thuộc thứ tự duyệt của `set`. Các trường hợp `[2, 3]` (ví dụ `1 2 1 2 2`), `[1, 4]` (`1 2 2 2 2`)
hay `[1, 1, 1, 2]` (chỉ một cặp) đều phải in `NO`.
''',
         tests=[dict(stdin="1 1 4 4 2\n", stdout="YES\n"),
                dict(stdin="1 2 1 2 2\n", stdout="NO\n"),
                dict(stdin="1 2 2 2 2\n", stdout="NO\n"),
                dict(stdin="3 1 2 1 2\n", stdout="YES\n"),
                dict(stdin="1 1 2 3 4\n", stdout="NO\n"),
                dict(stdin="5 6 7 8 9\n", stdout="NO\n"),
                dict(stdin="1000 1 1000 500 1\n", stdout="YES\n"),
                dict(stdin="7 7 7 7 7\n", stdout="NO\n")]),

    dict(id="lr-160", num=160, part="II", topic="list", level=2, mode="stdin",
         title="Khác nhau 6",
         statement=r'''
Cho 5 số nguyên. Kiểm tra xem trong 5 số có đúng **một cặp** 2 số bằng nhau, và **3 số còn lại cũng bằng nhau**
nhưng khác giá trị của cặp kia hay không.

**Input:** một dòng gồm 5 số nguyên, mỗi số thuộc đoạn [1, 1000].

**Output:** `YES` hoặc `NO`.
''',
         samples=3,
         starter=r'''
# Lập bảng số lần xuất hiện của các giá trị khác nhau, sắp xếp tăng dần
# Thỏa mãn khi bảng đó là [2, 3]
''',
         solution=r'''
so = list(map(int, input().split()))
so_lan = []
for x in set(so):
    so_lan.append(so.count(x))
so_lan.sort()
if so_lan == [2, 3]:        # một giá trị lặp 2 lần, giá trị kia lặp 3 lần
    print("YES")
else:
    print("NO")
''',
         hints=["`1 1 4 4 1`: ba số 1 và hai số 4 nên `YES`. `2 2 2 2 2`: không có giá trị thứ hai nên `NO`.",
                "5 số chỉ gồm đúng **hai** giá trị khác nhau, một giá trị xuất hiện 2 lần và giá trị kia 3 lần.",
                "Bảng tần số sau khi sắp xếp phải là `[2, 3]`. Bẫy: chỉ kiểm tra \"có đúng 2 giá trị khác nhau\" sẽ nhận nhầm `3 3 3 3 4`."],
         explain=r'''
Yêu cầu "một cặp bằng nhau và ba số còn lại bằng nhau, khác cặp kia" tương đương bảng tần số `[2, 3]`.
Kiểm tra `len(set(so)) == 2` là chưa đủ vì còn trường hợp `[1, 4]`. Cách khác: sắp xếp 5 số thành `s` rồi kiểm tra
`(s[0] == s[1] == s[2] and s[3] == s[4] and s[2] != s[3]) or (s[0] == s[1] and s[2] == s[3] == s[4] and s[1] != s[2])`.
''',
         tests=[dict(stdin="1 1 4 4 1\n", stdout="YES\n"),
                dict(stdin="1 2 3 2 2\n", stdout="NO\n"),
                dict(stdin="2 2 2 2 2\n", stdout="NO\n"),
                dict(stdin="5 7 5 7 7\n", stdout="YES\n"),
                dict(stdin="1 1 2 2 3\n", stdout="NO\n"),
                dict(stdin="3 3 3 3 4\n", stdout="NO\n"),
                dict(stdin="1000 1 1 1000 1000\n", stdout="YES\n"),
                dict(stdin="1 2 3 4 5\n", stdout="NO\n")]),
]

PROBLEMS += [
    dict(id="lr-161", num=161, part="III", topic="list", level=2, mode="stdin",
         title="Minibignum",
         statement=r'''
Cho hai số nguyên không âm rất lớn `A` (có `m` chữ số) và `B` (có `n` chữ số), mỗi số được cho dưới dạng dãy chữ số
cách nhau bởi dấu cách. Hãy tính tổng `A + B`. Dữ liệu bảo đảm các số không có chữ số 0 vô nghĩa ở đầu.

**Input:** dòng 1 gồm hai số `m`, `n` (1 ≤ m, n < 1000). Dòng 2 gồm `m` chữ số của `A`, dòng 3 gồm `n` chữ số của `B`
(từ chữ số hàng cao nhất đến hàng đơn vị, cách nhau bởi dấu cách).

**Output:** các chữ số của tổng viết liền nhau. Nếu tổng có nhiều hơn 50 chữ số thì in thành nhiều dòng,
mỗi dòng 50 chữ số (dòng cuối có thể ít hơn).
''',
         samples=2,
         starter=r'''
# Đọc hai dãy chữ số; cộng từ hàng đơn vị (cuối dãy) lên, nhớ phần "nhớ"
# Ghép kết quả thành chuỗi rồi in từng đoạn 50 chữ số
''',
         solution=r'''
m, n = map(int, input().split())
a = input().split()
b = input().split()
i, j = m - 1, n - 1         # bắt đầu từ hàng đơn vị của mỗi số
nho = 0
ket_qua = []                # các chữ số của tổng, từ hàng đơn vị trở lên
while i >= 0 or j >= 0 or nho > 0:
    s = nho
    if i >= 0:
        s += int(a[i])
        i -= 1
    if j >= 0:
        s += int(b[j])
        j -= 1
    ket_qua.append(str(s % 10))
    nho = s // 10
tong = "".join(reversed(ket_qua))
for k in range(0, len(tong), 50):
    print(tong[k:k + 50])
''',
         hints=["Ví dụ 2: A = 4, B = 4, tổng là 8. Với `999 + 1` ta được `1000`: số chữ số của tổng có thể nhiều hơn cả hai số hạng.",
                "Làm như phép cộng đặt tính ở tiểu học: cộng từng hàng từ phải sang trái, viết `s % 10`, nhớ `s // 10` sang hàng kế tiếp.",
                "Dùng hai chỉ số chạy lùi `i`, `j`; vòng `while` tiếp tục khi còn chữ số ở một trong hai số **hoặc** còn nhớ. "
                "Cuối cùng đảo ngược kết quả và in từng đoạn `tong[k:k + 50]`."],
         explain=r'''
Vòng lặp mô phỏng đúng phép cộng đặt tính, nên xử lý được hai số dài khác nhau và số nhớ ở hàng cao nhất (`999 + 1`).
Cắt chuỗi theo bước 50 (`range(0, len(tong), 50)`) cho đúng định dạng nhiều dòng; tổng đúng 50 chữ số chỉ in một dòng.
Python có số nguyên không giới hạn nên cũng có thể viết `str(int("".join(a)) + int("".join(b)))`, nhưng tự cộng
từng chữ số là kỹ năng cần cho C, nơi không có kiểu số đủ lớn.
**Lưu ý:** ví dụ 1 của sách ghi `10 + 11` ra `22`, mâu thuẫn với đề; ở đây dùng đáp án đúng `21`.
''',
         tests=[dict(stdin="2 2\n1 0\n1 1\n", stdout="21\n"),
                dict(stdin="1 1\n4\n4\n", stdout="8\n"),
                dict(stdin="1 1\n9\n9\n", stdout="18\n"),
                dict(stdin="3 1\n9 9 9\n1\n", stdout="1000\n"),
                dict(stdin="1 1\n0\n0\n", stdout="0\n"),
                dict(stdin="1 3\n0\n1 2 3\n", stdout="123\n"),
                dict(stdin="50 1\n" + " ".join("1" * 50) + "\n1\n", stdout="11111111111111111111111111111111111111111111111112\n"),
                dict(stdin="60 30\n" + " ".join("1234567890" * 6) + "\n" + " ".join("9876543210" * 3) + "\n", stdout="12345678901234567890123456789111111111011111111101\n1111111100\n"),
                dict(stdin="999 1\n" + " ".join("9" * 999) + "\n1\n",
                     stdout="1" + "0" * 49 + "\n" + ("0" * 50 + "\n") * 19)]),

    dict(id="lr-162", num=162, part="III", topic="loop", level=2, mode="stdin",
         title="Vô số nghiệm",
         statement=r'''
Cho phương trình `a·x + b·y + c·z = t` với ẩn `x`, `y`, `z` là các số nguyên **không âm**. Đếm số bộ nghiệm `(x, y, z)`
của phương trình; hai bộ khác thứ tự như `(1, 2, 3)` và `(3, 2, 1)` được tính là hai bộ khác nhau.
Nếu phương trình có **vô số** nghiệm thì in `0`.

**Input:** một dòng gồm 4 số nguyên `a`, `b`, `c`, `t` (0 ≤ a, b, c, t ≤ 100).

**Output:** số bộ nghiệm (hoặc `0` nếu vô số nghiệm).
''',
         samples=1,
         starter=r'''
# Thử mọi x, y từ 0 đến t, kiểm tra phần còn lại có chia hết cho c không
# Nếu có nghiệm mà một hệ số bằng 0 thì có vô số nghiệm
''',
         solution=r'''
a, b, c, t = map(int, input().split())
dem = 0
for x in range(t + 1):
    for y in range(t + 1):
        con_lai = t - a * x - b * y     # phần còn lại phải bằng c * z
        if c == 0:
            if con_lai == 0:
                dem += 1
        elif con_lai >= 0 and con_lai % c == 0:
            dem += 1
if dem > 0 and (a == 0 or b == 0 or c == 0):
    print(0)        # ẩn có hệ số 0 nhận giá trị tùy ý: vô số nghiệm
else:
    print(dem)
''',
         hints=["`2 2 2 1`: vế trái luôn chẵn, vế phải lẻ, nên không có nghiệm nào: in 0. Còn `1 1 1 2` có 6 nghiệm "
                "(0,0,2), (0,2,0), (2,0,0), (0,1,1), (1,0,1), (1,1,0).",
                "Khi cả ba hệ số dương thì mỗi ẩn không vượt quá `t`, nên có thể thử mọi `x`, `y` trong `0..t` và tính `z` từ phần còn lại.",
                "Phần còn lại `t - a*x - b*y` phải không âm và chia hết cho `c`. Nếu có một hệ số bằng 0 và phương trình có nghiệm "
                "thì ẩn đó lấy giá trị tùy ý, tức là vô số nghiệm. Cẩn thận phép `% c` khi `c == 0`."],
         explain=r'''
Duyệt `x`, `y` và suy ra `z` giúp giảm từ ba vòng lặp xuống hai (tối đa 101 · 101 lần thử). Khi `a = 0` (hoặc `b`, `c`),
nếu tồn tại một nghiệm thì đổi giá trị ẩn tương ứng vẫn được nghiệm, nên có vô số nghiệm và in `0`; khi không có nghiệm
nào thì đáp án cũng là `0`. Trường hợp `c == 0` phải xét riêng để tránh lỗi chia cho 0 (`ZeroDivisionError`).
Lỗi hay gặp: quên kiểm tra `con_lai >= 0`, vì trong Python `-4 % 2 == 0` nên sẽ đếm cả nghiệm âm.
''',
         tests=[dict(stdin="2 2 2 1\n", stdout="0\n"),
                dict(stdin="1 1 1 2\n", stdout="6\n"),
                dict(stdin="1 2 3 10\n", stdout="14\n"),
                dict(stdin="0 1 1 5\n", stdout="0\n"),
                dict(stdin="0 0 0 0\n", stdout="0\n"),
                dict(stdin="0 0 0 5\n", stdout="0\n"),
                dict(stdin="0 2 2 3\n", stdout="0\n"),
                dict(stdin="100 100 100 100\n", stdout="3\n"),
                dict(stdin="1 1 1 100\n", stdout="5151\n"),
                dict(stdin="3 5 7 100\n", stdout="55\n")]),

    dict(id="lr-163", num=163, part="III", topic="algo", level=2, mode="stdin",
         title="Findnum",
         statement=r'''
Cho một dãy số nguyên đôi một khác nhau, đã sắp xếp **tăng dần**. Xác định xem số `x` có nằm trong dãy hay không.

**Input:** dòng 1 là số phần tử `n` (1 ≤ n < 1 000 000). Dòng 2 gồm `n` số nguyên phân biệt, tăng dần, cách nhau bởi
dấu cách, mỗi số `a` thỏa 1 ≤ a ≤ 10^9. Dòng 3 là số `x`.

**Output:** `1` nếu `x` có trong dãy, ngược lại `0`.
''',
         samples=1,
         starter=r'''
# Đọc dãy và x
# Tìm x trong dãy (dãy đã sắp xếp nên có thể tìm kiếm nhị phân)
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
x = int(input())
trai, phai = 0, n - 1
tim_thay = 0
while trai <= phai:             # tìm kiếm nhị phân trên đoạn a[trai..phai]
    giua = (trai + phai) // 2
    if a[giua] == x:
        tim_thay = 1
        break
    elif a[giua] < x:
        trai = giua + 1         # x chỉ có thể nằm bên phải
    else:
        phai = giua - 1         # x chỉ có thể nằm bên trái
print(tim_thay)
''',
         hints=["Dãy `1 2 3 4 5` không chứa 6 nên in 0.",
                "Cách đơn giản: duyệt từng phần tử và so với `x`. Vì dãy đã tăng dần, có cách nhanh hơn: so `x` với phần tử ở giữa "
                "để loại một nửa dãy mỗi lần (tìm kiếm nhị phân).",
                "Giữ hai đầu `trai`, `phai`; lặp `while trai <= phai`: `giua = (trai + phai) // 2`, nếu `a[giua] < x` thì "
                "`trai = giua + 1`, nếu lớn hơn thì `phai = giua - 1`. Bẫy: viết `trai = giua` có thể gây lặp vô hạn."],
         explain=r'''
Mỗi bước tìm kiếm nhị phân loại được một nửa đoạn còn lại, nên với 10^6 phần tử chỉ cần khoảng 20 lần so sánh.
Duyệt tuần tự (hoặc viết `x in a`) cũng đúng nhưng phải so tới `n` lần. Điều kiện dừng `trai <= phai` bảo đảm xét cả
đoạn chỉ còn một phần tử; khi `trai > phai` thì chắc chắn `x` không có trong dãy. Phần lớn thời gian chạy với dãy dài
là để đọc dữ liệu, nên dùng `list(map(int, input().split()))` một lần thay vì đọc từng số.
''',
         tests=[dict(stdin="5\n1 2 3 4 5\n6\n", stdout="0\n"),
                dict(stdin="5\n1 2 3 4 5\n3\n", stdout="1\n"),
                dict(stdin="1\n7\n7\n", stdout="1\n"),
                dict(stdin="1\n7\n8\n", stdout="0\n"),
                dict(stdin="4\n2 4 6 8\n5\n", stdout="0\n"),
                dict(stdin="4\n2 4 6 8\n1\n", stdout="0\n"),
                dict(stdin="4\n2 4 6 8\n2\n", stdout="1\n"),
                dict(stdin="5000\n" + " ".join(str(2 * i + 1) for i in range(5000)) + "\n9999\n", stdout="1\n"),
                dict(stdin="5000\n" + " ".join(str(5000 * i + 7) for i in range(5000)) + "\n1000000000\n", stdout="0\n")]),

    dict(id="lr-164", num=164, part="III", topic="loop", level=2, mode="stdin",
         title="Smaller",
         statement=r'''
Cho số nguyên `x`. In ra tất cả các số nguyên tố **nhỏ hơn** `x`.

**Input:** một số nguyên `x` (1 ≤ x < 1000).

**Output:** các số nguyên tố nhỏ hơn `x` theo thứ tự tăng dần, cách nhau một dấu cách, trên một dòng
(nếu không có số nào thì in một dòng trống).
''',
         samples=1,
         starter=r'''
# Duyệt k từ 2 đến x - 1, kiểm tra k có ước nào trong khoảng 2..căn(k) không
# Gom các số nguyên tố vào list rồi in ra
''',
         solution=r'''
x = int(input())
nguyen_to = []
for k in range(2, x):
    la_nguyen_to = True
    for d in range(2, int(k ** 0.5) + 1):   # chỉ cần thử ước đến căn bậc hai của k
        if k % d == 0:
            la_nguyen_to = False
            break
    if la_nguyen_to:
        nguyen_to.append(k)
print(*nguyen_to)
''',
         hints=["Với `x = 4`: các số nhỏ hơn 4 là 1, 2, 3; số nguyên tố là 2 và 3 (1 không phải số nguyên tố).",
                "Duyệt từng số `k` từ 2 đến `x - 1`; `k` là số nguyên tố khi không chia hết cho số nào từ 2 đến `√k`.",
                "Dùng vòng lặp lồng nhau và biến cờ `la_nguyen_to`. Gom kết quả vào list và in bằng `print(*ds)`. "
                "Bẫy: `range(2, x)` đã loại `x` (đề yêu cầu nhỏ hơn hẳn `x`)."],
         explain=r'''
Một số `k ≥ 2` là hợp số thì có ước `d` với `2 ≤ d ≤ √k`, nên chỉ cần thử đến `int(k ** 0.5)`; lệnh `break` dừng
ngay khi tìm thấy ước. `print(*nguyen_to)` in các phần tử cách nhau một dấu cách và tự xuống dòng; với list rỗng
(`x ≤ 2`) nó in một dòng trống. Cách khác cho nhiều số liên tiếp là sàng Eratosthenes.
''',
         tests=[dict(stdin="4\n", stdout="2 3\n"),
                dict(stdin="2\n", stdout="\n"),
                dict(stdin="3\n", stdout="2\n"),
                dict(stdin="1\n", stdout="\n"),
                dict(stdin="11\n", stdout="2 3 5 7\n"),
                dict(stdin="30\n", stdout="2 3 5 7 11 13 17 19 23 29\n"),
                dict(stdin="999\n", stdout="2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97 101 103 107 109 113 127 131 137 139 149 151 157 163 167 173 179 181 191 193 197 199 211 223 227 229 233 239 241 251 257 263 269 271 277 281 283 293 307 311 313 317 331 337 347 349 353 359 367 373 379 383 389 397 401 409 419 421 431 433 439 443 449 457 461 463 467 479 487 491 499 503 509 521 523 541 547 557 563 569 571 577 587 593 599 601 607 613 617 619 631 641 643 647 653 659 661 673 677 683 691 701 709 719 727 733 739 743 751 757 761 769 773 787 797 809 811 821 823 827 829 839 853 857 859 863 877 881 883 887 907 911 919 929 937 941 947 953 967 971 977 983 991 997\n")]),

    dict(id="lr-165", num=165, part="III", topic="loop", level=1, mode="stdin",
         title="Divider",
         statement=r'''
Cho số nguyên dương `x`. In ra tất cả các ước dương của `x`.

**Input:** một số nguyên `x` (1 ≤ x < 10 000).

**Output:** các ước của `x` theo thứ tự từ nhỏ đến lớn, cách nhau một dấu cách, trên một dòng.
''',
         samples=1,
         starter=r'''
# Duyệt d từ 1 đến x, giữ lại những d mà x chia hết cho d
''',
         solution=r'''
x = int(input())
uoc = []
for d in range(1, x + 1):
    if x % d == 0:
        uoc.append(d)
print(*uoc)
''',
         hints=["Các ước của 12 là 1, 2, 3, 4, 6, 12 (12 chia hết cho từng số này).",
                "Duyệt `d` từ 1 đến `x` (tính cả `x`), giữ lại `d` khi `x % d == 0`.",
                "Gom vào list rồi `print(*uoc)` để in cách nhau dấu cách. Bẫy: `range(1, x)` sẽ thiếu chính `x`."],
         explain=r'''
Với x < 10 000, duyệt hết `1..x` là đủ nhanh. Có thể tăng tốc bằng cách chỉ duyệt `d` đến `√x` và lấy cả cặp `d`, `x // d`,
nhưng khi đó phải sắp xếp lại và tránh in trùng khi `x` là số chính phương. Trường hợp `x = 1` chỉ có một ước là 1.
''',
         tests=[dict(stdin="12\n", stdout="1 2 3 4 6 12\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="7\n", stdout="1 7\n"),
                dict(stdin="36\n", stdout="1 2 3 4 6 9 12 18 36\n"),
                dict(stdin="1024\n", stdout="1 2 4 8 16 32 64 128 256 512 1024\n"),
                dict(stdin="9999\n", stdout="1 3 9 11 33 99 101 303 909 1111 3333 9999\n")]),

    dict(id="lr-166", num=166, part="III", topic="loop", level=1, mode="stdin",
         title="Prime",
         statement=r'''
Kiểm tra số nguyên `x` có phải là số nguyên tố hay không.

**Input:** một số nguyên `x` (0 ≤ x < 10 000).

**Output:** `1` nếu `x` là số nguyên tố, ngược lại `0`.
''',
         samples=2,
         starter=r'''
# Số nhỏ hơn 2 không phải số nguyên tố
# Thử chia x cho các số từ 2 đến căn bậc hai của x
''',
         solution=r'''
x = int(input())
la_nguyen_to = x >= 2           # 0 và 1 không phải số nguyên tố
d = 2
while d * d <= x:
    if x % d == 0:
        la_nguyen_to = False
        break
    d += 1
if la_nguyen_to:
    print(1)
else:
    print(0)
''',
         hints=["3 chỉ chia hết cho 1 và 3 nên là số nguyên tố; 4 chia hết cho 2 nên không phải.",
                "Số nguyên tố là số ≥ 2 chỉ có hai ước 1 và chính nó. Chỉ cần thử các ước `d` với `d * d <= x`.",
                "Xử lý riêng `x < 2` (in 0). Gặp ước đầu tiên thì kết luận ngay và `break`."],
         explain=r'''
Nếu `x` là hợp số thì có ước `d` với `d·d ≤ x`, nên điều kiện lặp `d * d <= x` là đủ và nhanh hơn thử đến `x - 1`.
Hai trường hợp biên hay bị quên là 0 và 1 (không phải số nguyên tố) và 2 (số nguyên tố chẵn duy nhất: vòng lặp
không chạy lần nào nên giữ nguyên `True`). Viết `d * d <= x` thay cho `d <= x ** 0.5` để chỉ dùng số nguyên.
''',
         tests=[dict(stdin="3\n", stdout="1\n"),
                dict(stdin="4\n", stdout="0\n"),
                dict(stdin="0\n", stdout="0\n"),
                dict(stdin="1\n", stdout="0\n"),
                dict(stdin="2\n", stdout="1\n"),
                dict(stdin="25\n", stdout="0\n"),
                dict(stdin="9973\n", stdout="1\n"),
                dict(stdin="9801\n", stdout="0\n"),
                dict(stdin="9999\n", stdout="0\n")]),

    dict(id="lr-167", num=167, part="III", topic="list", level=1, mode="stdin",
         title="Second",
         statement=r'''
Cho `n` số nguyên dương đôi một khác nhau. In ra số lớn thứ hai và số nhỏ thứ hai trong dãy.

**Input:** dòng 1 là số `n` (4 ≤ n ≤ 10 000). Dòng 2 gồm `n` số phân biệt cách nhau bởi dấu cách, mỗi số `a` thỏa
1 ≤ a ≤ 10 000.

**Output:** số lớn thứ hai và số nhỏ thứ hai, cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Đọc dãy, sắp xếp tăng dần
# Lấy phần tử áp chót (lớn nhì) và phần tử thứ hai (nhỏ nhì)
''',
         solution=r'''
n = int(input())
a = sorted(map(int, input().split()))   # tăng dần
print(a[-2], a[1])                      # lớn thứ hai, nhỏ thứ hai
''',
         hints=["Dãy `1 2 3 4 5`: lớn thứ hai là 4, nhỏ thứ hai là 2, in `4 2` (số lớn trước).",
                "Sau khi sắp xếp tăng dần, số nhỏ thứ hai ở vị trí thứ hai, số lớn thứ hai ở vị trí áp chót.",
                "Dùng `sorted(...)`, rồi in `a[-2]` và `a[1]`. Chú ý thứ tự in: số lớn thứ hai trước."],
         explain=r'''
Vì các số phân biệt và `n ≥ 4`, sau khi sắp xếp `a[1]` là số nhỏ thứ hai và `a[-2]` là số lớn thứ hai (chỉ số âm đếm từ cuối).
Sắp xếp tốn khoảng `n log n` bước, rất nhanh với 10 000 số. Cách không sắp xếp: một vòng lặp giữ bốn biến
(lớn nhất, lớn nhì, nhỏ nhất, nhỏ nhì). Lỗi hay gặp là in ngược thứ tự hai số.
''',
         tests=[dict(stdin="5\n1 2 3 4 5\n", stdout="4 2\n"),
                dict(stdin="4\n10 40 20 30\n", stdout="30 20\n"),
                dict(stdin="4\n1 2 3 4\n", stdout="3 2\n"),
                dict(stdin="6\n9 1 8 2 7 3\n", stdout="8 2\n"),
                dict(stdin="5\n10000 1 5000 9999 2\n", stdout="9999 2\n"),
                dict(stdin="10000\n" + " ".join(str(i) for i in range(10000, 0, -1)) + "\n", stdout="9999 2\n")]),
]

PROBLEMS += [
    dict(id="lr-168", num=168, part="III", topic="list", level=1, mode="stdin",
         title="Count",
         statement=r'''
Cho `n` số nguyên dương và một số `x`. Đếm số lần `x` xuất hiện trong dãy.

**Input:** dòng 1 là số `n` (1 ≤ n ≤ 10 000). Dòng 2 gồm `n` số nguyên cách nhau bởi dấu cách, mỗi số `a` thỏa
1 ≤ a ≤ 10 000. Dòng 3 là số `x`.

**Output:** số lần xuất hiện của `x`.
''',
         samples=1,
         starter=r'''
# Đọc dãy và x; duyệt dãy, gặp phần tử bằng x thì tăng biến đếm
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
x = int(input())
dem = 0
for v in a:
    if v == x:
        dem += 1
print(dem)
''',
         hints=["Dãy `1 2 3 4 5` có đúng một số 4, nên in 1.",
                "Mẫu đếm: khởi tạo `dem = 0`, duyệt từng phần tử, bằng `x` thì `dem += 1`.",
                "Đọc dãy bằng `list(map(int, input().split()))`. Nếu `x` không có trong dãy thì đáp án là 0. "
                "Python có sẵn `a.count(x)` cho cùng kết quả."],
         explain=r'''
Vòng lặp xét mỗi phần tử đúng một lần nên chạy nhanh với 10 000 số. Trường hợp `x` không xuất hiện cho kết quả 0
mà không cần xử lý riêng. Lỗi hay gặp là so sánh chuỗi với số: nếu đọc dãy bằng `input().split()` mà không đổi sang `int`
thì `"4" == 4` là `False` và luôn đếm được 0.
''',
         tests=[dict(stdin="5\n1 2 3 4 5\n4\n", stdout="1\n"),
                dict(stdin="6\n2 2 2 3 2 1\n2\n", stdout="4\n"),
                dict(stdin="3\n1 1 1\n5\n", stdout="0\n"),
                dict(stdin="1\n7\n7\n", stdout="1\n"),
                dict(stdin="4\n10000 1 10000 9999\n10000\n", stdout="2\n"),
                dict(stdin="10000\n" + "1 " * 9999 + "1\n1\n", stdout="10000\n")]),

    dict(id="lr-169", num=169, part="III", topic="algo", level=1, mode="stdin",
         title="Sort",
         statement=r'''
Cho một dãy `n` số nguyên dương đôi một khác nhau và một số `x` thuộc dãy. Nếu sắp xếp dãy theo thứ tự từ nhỏ đến lớn
thì `x` đứng ở vị trí thứ mấy (vị trí đánh số từ 1)?

**Input:** dòng 1 là số `n` (1 ≤ n ≤ 10 000). Dòng 2 gồm `n` số phân biệt cách nhau bởi dấu cách, mỗi số `a` thỏa
1 ≤ a ≤ 10 000. Dòng 3 là số `x` (bảo đảm `x` có trong dãy).

**Output:** vị trí của `x` trong dãy sau khi sắp xếp tăng dần.
''',
         samples=1,
         starter=r'''
# Vị trí của x sau khi sắp xếp = (số phần tử nhỏ hơn x) + 1
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
x = int(input())
nho_hon = 0
for v in a:
    if v < x:               # các số nhỏ hơn x sẽ đứng trước x
        nho_hon += 1
print(nho_hon + 1)
''',
         hints=["Dãy `3 1 2 4 5` sắp xếp thành `1 2 3 4 5`, số 3 đứng ở vị trí thứ 3.",
                "Cách trực tiếp: sắp xếp rồi tìm chỉ số của `x` (`sorted(a).index(x) + 1`, nhớ cộng 1 vì chỉ số bắt đầu từ 0).",
                "Cách không cần sắp xếp: sau khi sắp xếp, đứng trước `x` chính là các số nhỏ hơn `x`. "
                "Vậy vị trí = số phần tử nhỏ hơn `x` cộng 1."],
         explain=r'''
Vì các số khác nhau, trong dãy đã sắp xếp `x` đứng ngay sau đúng những số nhỏ hơn nó, nên đếm số phần tử `< x` rồi cộng 1
là đủ; cách này chỉ cần một vòng lặp, không phải sắp xếp. Cách `sorted(a).index(x) + 1` cũng đúng và ngắn gọn.
Lỗi hay gặp là quên cộng 1 (in chỉ số bắt đầu từ 0 thay vì vị trí bắt đầu từ 1).
''',
         tests=[dict(stdin="5\n3 1 2 4 5\n3\n", stdout="3\n"),
                dict(stdin="1\n42\n42\n", stdout="1\n"),
                dict(stdin="4\n40 30 20 10\n40\n", stdout="4\n"),
                dict(stdin="4\n40 30 20 10\n10\n", stdout="1\n"),
                dict(stdin="6\n5 100 3 77 1 9\n9\n", stdout="4\n"),
                dict(stdin="10000\n" + " ".join(str(i) for i in range(10000, 0, -1)) + "\n2024\n", stdout="2024\n")]),

    dict(id="lr-170", num=170, part="III", topic="while", level=1, mode="stdin",
         title="AA",
         statement=r'''
Kiểm tra số nguyên dương `x` có phải là số chính phương hay không.

**Input:** một số nguyên `x` (1 ≤ x ≤ 10 000).

**Output:** `1` nếu `x` là số chính phương, ngược lại `0`.
''',
         samples=2,
         starter=r'''
# Tăng dần i từ 1 khi i * i còn nhỏ hơn x
# Dừng lại thì so sánh i * i với x
''',
         solution=r'''
x = int(input())
i = 1
while i * i < x:            # tìm số i nhỏ nhất có i * i >= x
    i += 1
if i * i == x:
    print(1)
else:
    print(0)
''',
         hints=["4 = 2 · 2 là số chính phương; 5 nằm giữa 2² = 4 và 3² = 9 nên không phải.",
                "Tìm số nguyên `i` nhỏ nhất sao cho `i * i >= x` bằng vòng lặp `while`.",
                "Khi vòng lặp dừng, `x` là số chính phương khi và chỉ khi `i * i == x`. Đừng quên `x = 1` (1 = 1²)."],
         explain=r'''
Vòng `while` tăng `i` cho tới khi `i·i` vừa chạm hoặc vượt `x`; tối đa khoảng 100 lần lặp với x ≤ 10 000.
Nếu `i·i` đúng bằng `x` thì `x` là số chính phương, nếu vượt qua thì không. Cách khác là dùng `math.isqrt(x)`
như bài 136. Cách so `x ** 0.5 == int(x ** 0.5)` dùng số thực, dễ sai với số lớn nên không khuyến khích.
''',
         tests=[dict(stdin="4\n", stdout="1\n"),
                dict(stdin="5\n", stdout="0\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="0\n"),
                dict(stdin="9801\n", stdout="1\n"),
                dict(stdin="9999\n", stdout="0\n"),
                dict(stdin="10000\n", stdout="1\n")]),

    dict(id="lr-171", num=171, part="III", topic="list", level=2, mode="stdin",
         title="Even",
         statement=r'''
Cho một dãy số và số `x`. In ra tất cả các số đứng **trước số chẵn thứ `x`** của dãy (không in số chẵn đó).
Nếu dãy có ít hơn `x` số chẵn thì in cả dãy.

**Input:** dòng 1 là số phần tử `n` (1 ≤ n ≤ 10 000). Dòng 2 gồm `n` số cách nhau bởi dấu cách, mỗi số thuộc đoạn
[1, 10 000]. Dòng 3 là số nguyên dương `x` (`x` có thể lớn hơn số lượng số chẵn trong dãy).

**Output:** các số tìm được trên một dòng, cách nhau một dấu cách (nếu không có số nào thì in một dòng trống).
''',
         samples=1,
         starter=r'''
# Duyệt dãy, đếm số chẵn đã gặp; gặp số chẵn thứ x thì dừng
# Các số đã đi qua trước đó được in ra
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
x = int(input())
ket_qua = []
so_chan = 0
for v in a:
    if v % 2 == 0:
        so_chan += 1
        if so_chan == x:    # gặp số chẵn thứ x thì dừng, không lấy số này
            break
    ket_qua.append(v)
print(*ket_qua)
''',
         hints=["Dãy `1 2 3 4`, x = 1: số chẵn thứ nhất là 2, đứng trước nó chỉ có số 1, nên in `1`.",
                "Duyệt từ đầu dãy, đếm số chẵn đã gặp. Khi gặp số chẵn thứ `x` thì dừng; mọi số đi qua trước đó đều được in.",
                "Kiểm tra điều kiện dừng **trước** khi thêm số vào kết quả, để không in chính số chẵn thứ `x`. "
                "Nếu vòng lặp chạy hết mà chưa đủ `x` số chẵn thì kết quả là cả dãy."],
         explain=r'''
Lệnh `break` dừng vòng lặp ngay tại số chẵn thứ `x`, và vì nó đứng trước `ket_qua.append(v)` nên số đó không bị thêm vào.
Khi dãy có ít hơn `x` số chẵn, vòng lặp chạy hết và `ket_qua` là toàn bộ dãy, đúng yêu cầu. Nếu số đầu tiên đã là số chẵn
thứ `x` (ví dụ `2 4 6` với x = 1) thì danh sách rỗng và `print(*ket_qua)` in một dòng trống.
''',
         tests=[dict(stdin="4\n1 2 3 4\n1\n", stdout="1\n"),
                dict(stdin="4\n1 2 3 4\n2\n", stdout="1 2 3\n"),
                dict(stdin="4\n1 2 3 4\n3\n", stdout="1 2 3 4\n"),
                dict(stdin="3\n2 4 6\n1\n", stdout="\n"),
                dict(stdin="5\n1 3 5 7 9\n1\n", stdout="1 3 5 7 9\n"),
                dict(stdin="6\n2 2 1 2 5 8\n3\n", stdout="2 2 1\n"),
                dict(stdin="1\n7\n100\n", stdout="7\n")]),

    dict(id="lr-172", num=172, part="III", topic="loop", level=1, mode="stdin",
         title="Sum",
         statement=r'''
Cho số `n`. Tạo dãy mới gồm `n` phần tử, trong đó phần tử thứ `i` là tổng các số từ 1 đến `i`. In dãy đó.

**Input:** một số nguyên `n` (1 ≤ n ≤ 10 000).

**Output:** `n` dòng, dòng thứ `i` là tổng `1 + 2 + … + i`.
''',
         samples=1,
         starter=r'''
# Dùng một biến tổng; mỗi bước cộng thêm i rồi in tổng hiện tại
''',
         solution=r'''
n = int(input())
tong = 0
for i in range(1, n + 1):
    tong += i               # tổng 1 + 2 + ... + i
    print(tong)
''',
         hints=["Với n = 4: 1, 1 + 2 = 3, 1 + 2 + 3 = 6, 1 + 2 + 3 + 4 = 10.",
                "Tổng đến `i` bằng tổng đến `i - 1` cộng thêm `i`, nên không cần tính lại từ đầu mỗi dòng.",
                "Giữ biến `tong` khởi tạo 0 trước vòng lặp; trong vòng lặp `tong += i` rồi `print(tong)`."],
         explain=r'''
Mỗi phần tử được tính từ phần tử trước chỉ bằng một phép cộng (tổng tích lũy), nên cả chương trình chỉ có một vòng lặp.
Cách tính lại `sum(range(1, i + 1))` cho mỗi dòng vẫn đúng nhưng chậm hơn nhiều (khoảng n²/2 phép cộng).
Cũng có thể dùng công thức `i * (i + 1) // 2`. Lỗi hay gặp là đặt `tong = 0` bên trong vòng lặp.
''',
         tests=[dict(stdin="4\n", stdout="1\n3\n6\n10\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="1\n3\n"),
                dict(stdin="10\n", stdout="1\n3\n6\n10\n15\n21\n28\n36\n45\n55\n"),
                dict(stdin="1500\n", stdout="".join(str(i * (i + 1) // 2) + "\n" for i in range(1, 1501)))]),

    dict(id="lr-173", num=173, part="III", topic="loop", level=2, mode="stdin",
         title="Diamond",
         statement=r'''
Hình kim cương bậc `n` gồm `2n + 1` dòng các dấu `*` được căn giữa: dòng giữa có `2n + 1` dấu `*`, càng lên trên
hoặc xuống dưới mỗi dòng bớt 2 dấu `*`, dòng trên cùng và dưới cùng có 1 dấu `*`. Ví dụ hình bậc 2:

```
  *
 ***
*****
 ***
  *
```

Hãy in hình kim cương bậc `n`.

**Input:** một số nguyên `n` (1 ≤ n ≤ 10).

**Output:** hình kim cương bậc `n`; mỗi dòng bắt đầu bằng các dấu cách để căn giữa, **không** có dấu cách thừa ở cuối dòng.
''',
         samples=1,
         starter=r'''
# Dòng có 2k + 1 dấu * thì đứng sau n - k dấu cách
# In nửa trên (k = 0..n) rồi nửa dưới (k = n-1..0)
''',
         solution=r'''
n = int(input())
for k in range(n + 1):              # nửa trên, kể cả dòng giữa
    print(" " * (n - k) + "*" * (2 * k + 1))
for k in range(n - 1, -1, -1):      # nửa dưới
    print(" " * (n - k) + "*" * (2 * k + 1))
''',
         hints=["Hình bậc 1 có 3 dòng: ` *`, `***`, ` *` (dòng 1 và 3 có một dấu cách đứng trước).",
                "Đánh số dòng nửa trên bằng `k = 0, 1, …, n`: dòng `k` có `2k + 1` dấu `*` và `n - k` dấu cách ở đầu.",
                "Python nhân được chuỗi với số: `\" \" * (n - k) + \"*\" * (2 * k + 1)`. Nửa dưới giống nửa trên nhưng `k` chạy lùi "
                "từ `n - 1` về 0 (`range(n - 1, -1, -1)`)."],
         explain=r'''
Chìa khóa là tìm công thức số dấu cách và số dấu `*` theo chỉ số dòng: `n - k` và `2k + 1`; tổng của chúng luôn là `n + k + 1`,
nên các dấu `*` thẳng hàng quanh cột giữa. Nửa dưới không lặp lại dòng giữa nên bắt đầu từ `k = n - 1`.
Phép nhân chuỗi giúp không cần vòng lặp lồng nhau; trong C phải dùng hai vòng lặp in từng ký tự.
''',
         tests=[dict(stdin="1\n", stdout=" *\n***\n *\n"),
                dict(stdin="2\n", stdout="  *\n ***\n*****\n ***\n  *\n"),
                dict(stdin="3\n", stdout="   *\n  ***\n *****\n*******\n *****\n  ***\n   *\n"),
                dict(stdin="5\n", stdout="     *\n    ***\n   *****\n  *******\n *********\n***********\n *********\n  *******\n   *****\n    ***\n     *\n"),
                dict(stdin="10\n", stdout="          *\n         ***\n        *****\n       *******\n      *********\n     ***********\n    *************\n   ***************\n  *****************\n *******************\n*********************\n *******************\n  *****************\n   ***************\n    *************\n     ***********\n      *********\n       *******\n        *****\n         ***\n          *\n")]),

    dict(id="lr-174", num=174, part="III", topic="loop", level=2, mode="stdin",
         title="Captain America",
         statement=r'''
Năm người chạy quanh một đường tròn, xuất phát cùng lúc tại cùng một điểm. Người thứ `i` chạy hết một vòng mất đúng
`v_i` đơn vị thời gian và luôn giữ nhịp độ đó (năm số `v_i` khác nhau). Hỏi sau ít nhất bao lâu (thời gian dương) cả năm
người lại cùng có mặt ở điểm xuất phát?

**Input:** một dòng gồm 5 số nguyên `v_i` khác nhau (1 ≤ v_i ≤ 100).

**Output:** thời điểm gặp nhau đầu tiên (tính từ thời điểm 0). Dữ liệu bảo đảm kết quả nhỏ hơn 10^9.
''',
         samples=1,
         starter=r'''
# Thời điểm cần tìm là bội chung nhỏ nhất của 5 số
# BCNN(a, b) = a * b // ƯCLN(a, b); ghép dần từng số
''',
         solution=r'''
import math

v = list(map(int, input().split()))
bcnn = 1
for x in v:
    bcnn = bcnn * x // math.gcd(bcnn, x)    # BCNN của các số đã xét với x
print(bcnn)
''',
         hints=["Với `1 2 3 4 5`: người thứ i có mặt ở điểm xuất phát tại các thời điểm là bội của `v_i`. "
                "Thời điểm chung nhỏ nhất là 60.",
                "Cần số dương nhỏ nhất chia hết cho cả 5 số, tức là **bội chung nhỏ nhất** (BCNN).",
                "Dùng `BCNN(a, b) = a * b // math.gcd(a, b)` rồi gộp dần: `bcnn = BCNN(bcnn, x)` với từng `x`. "
                "Thử từng thời điểm t = 1, 2, 3… cũng đúng nhưng có thể phải thử tới gần 10^9 lần."],
         explain=r'''
Người thứ `i` ở điểm xuất phát đúng tại các thời điểm `v_i, 2v_i, 3v_i, …`, nên cả năm người cùng có mặt khi thời điểm
là bội chung của năm số; nhỏ nhất là BCNN. BCNN của nhiều số tính bằng cách gộp lần lượt, vì
`BCNN(a, b, c) = BCNN(BCNN(a, b), c)`. Chia trước khi nhân (`bcnn // gcd * x`) giúp số trung gian nhỏ hơn, điều quan trọng
trong C để tránh tràn số. Sách gọi `v_i` là "vận tốc", nhưng ví dụ (`1 2 3 4 5` → 60) cho thấy đáp án là BCNN,
nên ở đây `v_i` được hiểu là thời gian chạy một vòng.
''',
         tests=[dict(stdin="1 2 3 4 5\n", stdout="60\n"),
                dict(stdin="2 4 8 16 32\n", stdout="32\n"),
                dict(stdin="6 10 15 20 30\n", stdout="60\n"),
                dict(stdin="7 11 13 17 19\n", stdout="323323\n"),
                dict(stdin="100 99 98 97 1\n", stdout="47054700\n"),
                dict(stdin="5 4 3 2 1\n", stdout="60\n")]),
]
