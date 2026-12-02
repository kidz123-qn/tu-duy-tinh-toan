# Bí kíp luyện rồng: bài 217–249 (cuối Phần III. Vòng lặp và đầu Phần IV. Xâu).
# Định dạng: content/FORMAT.md, mục "Bí kíp luyện rồng".

PROBLEMS = []

# ---- Phần III. Vòng lặp (các bài cuối) --------------------------------------
PROBLEMS += [
    dict(id="lr-217", num=217, part="III", topic="list", level=2, mode="stdin",
         title="The inevitable of the ring",
         statement=r'''
Sauron trở lại, và lần này các con đại bàng sẽ chở Frodo bay thẳng tới Mordor. Có `n` đường bay song song,
mỗi đường gồm `m` đoạn liên tiếp; quân Orc đã chặn một số đoạn. Hãy tìm thời gian bay ngắn nhất tới Mordor.

Luật bay:

- Đại bàng xuất phát ở đầu đoạn thứ 1 của **bất kỳ** đường nào và phải bay hết đoạn thứ `m`.
- Bay qua một đoạn mất 1 đơn vị thời gian; không được bay qua đoạn bị chặn.
- Tại điểm nối giữa hai đoạn liên tiếp, đại bàng có thể chuyển sang **bất kỳ** đường nào khác,
  mỗi lần chuyển mất 1 đơn vị thời gian.

**Input:** dòng đầu gồm hai số `n` và `m` (1 ≤ n ≤ 100, 1 ≤ m ≤ 1000). `n` dòng tiếp theo, mỗi dòng là một
xâu `m` ký tự `0`/`1`: ký tự thứ j của dòng i là `0` nếu đoạn thứ j của đường i bay được, `1` nếu bị chặn.

**Output:** thời gian ngắn nhất để tới Mordor, hoặc `IMPOSSIBLE` nếu không thể tới được.

Ví dụ 1: bay 2 đoạn đầu trên đường 1, chuyển sang đường 2 rồi bay đoạn cuối, tổng cộng 2 + 1 + 1 = 4.
''',
         samples=2,
         starter=r'''
# Đọc n, m và n xâu; duyệt từng cột (đoạn) j, tính thời gian ít nhất để bay xong
# tới cột j mà đang ở trên mỗi đường; cuối cùng lấy giá trị nhỏ nhất
''',
         solution=r'''
n, m = map(int, input().split())
duong = [input().strip() for _ in range(n)]

VO_CUNG = 10 ** 9            # đánh dấu "không thể tới được"
# t[i] = thời gian ít nhất để bay xong các đoạn đã xét và đang ở trên đường i
t = [0] * n                  # lúc xuất phát: đứng ở đầu đường nào cũng được, mất 0
for j in range(m):
    tot_nhat = min(t)        # trạng thái tốt nhất ở điểm nối trước đoạn j
    moi = []
    for i in range(n):
        if duong[i][j] == "1":
            moi.append(VO_CUNG)                       # đoạn bị chặn
        else:
            # ở lại đường i, hoặc chuyển từ đường tốt nhất sang (thêm 1), rồi bay đoạn j (thêm 1)
            moi.append(min(t[i], tot_nhat + 1) + 1)
    t = moi

kq = min(t)
if kq >= VO_CUNG:
    print("IMPOSSIBLE")
else:
    print(kq)
''',
         hints=["Ví dụ 1: đường 1 là `001`, đường 2 là `100`. Bay đoạn 1, 2 trên đường 1 (mất 2), chuyển đường (mất 1), bay đoạn 3 trên đường 2 (mất 1): tổng 4. Ví dụ 2: đoạn 2 bị chặn trên cả hai đường nên không thể tới.",
                "Thời gian bay luôn là `m` (mỗi đoạn 1); chỉ số lần chuyển đường là thay đổi. Xét lần lượt từng đoạn j: muốn đứng trên đường i sau đoạn j thì đoạn j của đường i phải mở, và trước đó hoặc đã ở đường i, hoặc chuyển từ một đường khác sang.",
                "Giữ danh sách `t[i]` = thời gian ít nhất để bay xong tới đoạn hiện tại trên đường i (đoạn bị chặn thì gán một số rất lớn). Công thức chuyển: `t_moi[i] = min(t[i], min(t) + 1) + 1` nếu đoạn mở. Cuối cùng nếu `min(t)` vẫn là số rất lớn thì in `IMPOSSIBLE`."],
         explain=r'''
Lời giải là quy hoạch động theo từng đoạn: `t[i]` luôn là thời gian nhỏ nhất để bay hết các đoạn đã xét và
đứng trên đường i. Vì chuyển sang **bất kỳ** đường nào cũng chỉ mất 1, nên muốn chuyển thì chuyển từ đường
đang tốt nhất (`min(t)`), không cần thử từng cặp đường. Nếu có một đoạn j bị chặn trên mọi đường thì mọi
`t[i]` đều thành "vô cùng" và đáp án là `IMPOSSIBLE`.
Cách khác (tham lam): ở mỗi lần chọn đường, chọn đường còn mở **dài nhất** tính từ vị trí hiện tại; đáp án là
`m` cộng số lần chuyển. Lưu ý: sách không nói rõ chuyển giữa hai đường không kề nhau có tốn thêm hay không;
ở đây quy ước mọi lần chuyển đều mất đúng 1.
''',
         tests=[dict(stdin="2 3\n001\n100\n", stdout="4\n"),
                dict(stdin="2 3\n111\n010\n", stdout="IMPOSSIBLE\n"),
                dict(stdin="1 5\n00000\n", stdout="5\n"),
                dict(stdin="1 4\n0010\n", stdout="IMPOSSIBLE\n"),
                dict(stdin="3 4\n0011\n1111\n1100\n", stdout="5\n"),
                dict(stdin="3 6\n001100\n110011\n011111\n", stdout="8\n"),
                dict(stdin="3 7\n0001111\n0000011\n1111000\n", stdout="8\n"),
                dict(stdin="6 40\n1000110000000010100000110000011010000100\n0000100000100001111001000100000000010000\n0111000000100000001010000000011010001100\n1010000011000001100001000010001110110010\n1111000100100101010000100100001000011110\n0001010000100000000010001000111011010001\n", stdout="48\n")]),

    dict(id="lr-218", num=218, part="III", topic="loop", level=1, mode="stdin",
         title="Trăng tròn",
         statement=r'''
Người xưa dùng gương phản xạ ánh trăng để thắp sáng phòng. Ánh trăng có độ sáng `n`; mỗi lần phản xạ qua một
gương, độ sáng giảm đi `m` lần so với trước đó. Phòng đặt `k` chiếc gương, ánh trăng lần lượt phản xạ qua
từng gương. Độ sáng của phòng là tổng độ sáng của ánh trăng ban đầu và của ánh sáng sau mỗi lần phản xạ,
tức là `n + n/m + n/m² + ... + n/m^k`.

**Input:** một dòng gồm ba số tự nhiên `n`, `m`, `k` (1 ≤ n ≤ 1000, 1 ≤ m ≤ 100, 0 ≤ k ≤ 100).

**Output:** độ sáng của phòng, làm tròn đến 6 chữ số sau dấu thập phân.

Ví dụ: ánh trăng có độ sáng 1, sau lần phản xạ thứ nhất còn 0.5, sau lần thứ hai còn 0.25; tổng là 1.75.
''',
         samples=1,
         starter=r'''
# Đọc n, m, k; lặp k lần: chia độ sáng hiện tại cho m rồi cộng vào tổng
# In tổng với 6 chữ số thập phân
''',
         solution=r'''
n, m, k = map(int, input().split())
sang = n        # độ sáng của tia hiện tại
tong = n        # ánh trăng chiếu thẳng vào phòng
for _ in range(k):
    sang = sang / m      # sau mỗi lần phản xạ, độ sáng giảm m lần
    tong += sang
print(f"{tong:.6f}")
''',
         hints=["Với `1 2 2`: tia ban đầu sáng 1, sau gương 1 còn 1/2 = 0.5, sau gương 2 còn 0.25. Tổng 1 + 0.5 + 0.25 = 1.75.",
                "Mỗi tia sau bằng tia trước chia cho `m`. Dùng một biến giữ độ sáng tia hiện tại và một biến cộng dồn, lặp `k` lần.",
                "Phải dùng phép chia thực `/` (không dùng `//`), và in bằng `f\"{tong:.6f}\"`. Với k = 0 thì chỉ có ánh trăng ban đầu."],
         explain=r'''
Đây là tổng của cấp số nhân `n · (1 + 1/m + ... + 1/m^k)`. Vòng lặp cập nhật `sang = sang / m` rồi cộng
dồn, nên sau k lần ta có đúng k + 1 số hạng (kể cả ánh trăng ban đầu). Lỗi hay gặp: dùng `//` làm mất phần
thập phân (với m = 2, `1 // 2` bằng 0), hoặc quên cộng ánh trăng ban đầu. Có thể dùng công thức
`n * (1 - (1/m)**(k+1)) / (1 - 1/m)` nhưng phải xử lý riêng m = 1 (khi đó đáp án là `n * (k + 1)`).
''',
         tests=[dict(stdin="1 2 2\n", stdout="1.750000\n"),
                dict(stdin="5 1 3\n", stdout="20.000000\n"),
                dict(stdin="7 3 0\n", stdout="7.000000\n"),
                dict(stdin="10 3 5\n", stdout="14.979424\n"),
                dict(stdin="1000 100 100\n", stdout="1010.101010\n"),
                dict(stdin="1 2 100\n", stdout="2.000000\n"),
                dict(stdin="999 7 4\n", stdout="1165.430654\n")]),

    dict(id="lr-219", num=219, part="III", topic="list", level=2, mode="stdin",
         title="Nhà tiên tri",
         statement=r'''
Nhà tiên tri Nerif biết trước `n` sự việc và có thể thay đổi chúng. Thay đổi sự việc thứ i đem lại lợi ích
`a_i` (có thể âm, tức là có hại). Mỗi lần thay đổi, sức lực của Nerif giảm 1; ông có `m` sức lực nên thay đổi
được **nhiều nhất** `m` sự việc (cũng có thể không thay đổi gì). Hãy tính tổng lợi ích lớn nhất ông nhận được.

**Input:** dòng đầu gồm `n` và `m` (0 < n < 10000, 0 < m < 200). Dòng thứ hai gồm `n` số nguyên
`a_1, a_2, ..., a_n` cách nhau một dấu cách (-10000 < a_i < 10000).

**Output:** một số nguyên là tổng lợi ích lớn nhất.
''',
         samples=1,
         starter=r'''
# Đọc n, m và danh sách lợi ích; chọn tối đa m sự việc có lợi ích lớn nhất,
# chỉ chọn những lợi ích dương, rồi in tổng
''',
         solution=r'''
n, m = map(int, input().split())
a = list(map(int, input().split()))
a.sort(reverse=True)             # lợi ích lớn đứng trước
tong = 0
for i in range(min(m, n)):
    if a[i] <= 0:
        break                    # từ đây chỉ còn số không dương, chọn thêm không có lợi
    tong += a[i]
print(tong)
''',
         hints=["Với `5 2` và `1 2 -2 6 3`: được thay đổi tối đa 2 sự việc, chọn hai sự việc lợi nhất là 6 và 3, tổng 9.",
                "Muốn tổng lớn nhất thì chọn những lợi ích lớn nhất, nhưng chỉ chọn số **dương**: chọn một sự việc có lợi ích âm chỉ làm tổng giảm.",
                "Sắp xếp giảm dần bằng `a.sort(reverse=True)`, cộng lần lượt tối đa `m` phần tử đầu và dừng khi gặp số ≤ 0. Cẩn thận khi m lớn hơn n: dùng `min(m, n)` để không vượt chỉ số."],
         explain=r'''
Sau khi sắp xếp giảm dần, m phần tử đầu là m lợi ích lớn nhất; bỏ đi những số âm (hoặc bằng 0) trong đó thì
tổng chỉ tăng hoặc giữ nguyên, nên đó là đáp án tối ưu. Nếu mọi lợi ích đều âm, Nerif không thay đổi gì và
đáp án là 0, không phải số âm lớn nhất. Lỗi hay gặp: luôn cộng đủ m số (kể cả số âm), hoặc dùng `range(m)`
khi m > n gây `IndexError`. Không cần sắp xếp cũng được: lặp m lần, mỗi lần lấy ra số lớn nhất còn lại.
''',
         tests=[dict(stdin="5 2\n1 2 -2 6 3\n", stdout="9\n"),
                dict(stdin="3 2\n-1 -5 -3\n", stdout="0\n"),
                dict(stdin="3 10\n4 -1 5\n", stdout="9\n"),
                dict(stdin="4 3\n0 0 7 0\n", stdout="7\n"),
                dict(stdin="6 4\n-3 8 -1 2 -7 0\n", stdout="10\n"),
                dict(stdin="1 1\n9999\n", stdout="9999\n"),
                dict(stdin="40 7\n-6516 6602 275 -930 9272 -7905 -463 309 -4711 -1452 -1607 -7939 -9545 3489 -1577 3584 -9494 -8122 -6839 -2292 -9247 156 -5968 -6924 8389 8891 1479 322 4944 9899 -8754 3245 357 9916 -2934 9467 5161 3964 -6086 2261\n", stdout="62436\n")]),

    dict(id="lr-220", num=220, part="III", topic="list", level=3, mode="stdin",
         title="Đánh cá",
         statement=r'''
*(Tác giả: Nguyễn Văn Dũng)* Vùng biển đánh cá là hình chữ nhật gồm `n` hàng, `m` cột ô vuông 1×1; người ta
biết lượng cá trong từng ô. Mỗi lần giăng, lưới bắt hết cá trong một hình vuông `k`×`k` ô nằm trọn trong vùng
biển (cạnh song song với cạnh vùng biển). Hãy tính lượng cá lớn nhất bắt được trong một lần giăng lưới.

**Input:** dòng đầu gồm ba số `n`, `m`, `k` (n, m < 500, 1 ≤ k < n, k < m). `n` dòng tiếp theo, mỗi dòng
gồm `m` số tự nhiên (không quá 1000) là lượng cá trong các ô của hàng đó.

**Output:** một số nguyên là lượng cá lớn nhất.
''',
         samples=1,
         starter=r'''
# Đọc bảng n x m; với mỗi vị trí đặt hình vuông k x k, tính tổng cá bên trong
# và giữ lại tổng lớn nhất (dùng mảng tổng tiền tố để tính nhanh)
''',
         solution=r'''
n, m, k = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(n)]

# s[i][j] = tổng cá trong hình chữ nhật từ ô (0, 0) đến ô (i - 1, j - 1)
s = [[0] * (m + 1) for _ in range(n + 1)]
for i in range(n):
    for j in range(m):
        s[i + 1][j + 1] = s[i][j + 1] + s[i + 1][j] - s[i][j] + a[i][j]

best = 0
for i in range(k, n + 1):            # (i, j) là góc dưới phải (tính trong s) của hình vuông
    for j in range(k, m + 1):
        ca = s[i][j] - s[i - k][j] - s[i][j - k] + s[i - k][j - k]
        if ca > best:
            best = ca
print(best)
''',
         hints=["Ví dụ: bảng 3×4, lưới 2×2. Thử mọi hình vuông 2×2: hình ở hàng 1–2, cột 2–3 có 3 + 4 + 3 + 4 = 14, lớn nhất.",
                "Cách thẳng: duyệt mọi góc trên trái rồi cộng k×k ô. Nhưng với n, m gần 500 và k khoảng 250 thì phải cộng hàng tỉ lần, quá chậm.",
                "Dùng **tổng tiền tố 2 chiều**: `s[i][j]` là tổng hình chữ nhật từ góc (0, 0). Khi đó tổng hình vuông có góc dưới phải (i, j) là `s[i][j] - s[i-k][j] - s[i][j-k] + s[i-k][j-k]`, tính trong O(1)."],
         explain=r'''
Mảng `s` có thêm một hàng và một cột 0 ở đầu để không phải xét riêng biên. Công thức bao hàm – loại trừ:
lấy hình chữ nhật lớn, trừ dải phía trên và dải bên trái, rồi cộng lại phần góc bị trừ hai lần. Nhờ vậy cả
bài chỉ tốn khoảng `n·m` phép tính thay vì `n·m·k²`. Khởi tạo `best = 0` là an toàn vì lượng cá không âm.
Lỗi hay gặp: duyệt góc trên trái tới tận `n - 1` làm hình vuông tràn ra ngoài; đúng ra góc trên trái chỉ
chạy tới `n - k` (tương ứng góc dưới phải chạy từ `k` tới `n` trong mảng `s`).
''',
         tests=[dict(stdin="3 4 2\n2 3 4 1\n1 3 4 2\n4 1 1 2\n", stdout="14\n"),
                dict(stdin="2 2 1\n5 9\n7 3\n", stdout="9\n"),
                dict(stdin="3 3 2\n0 0 0\n0 0 0\n0 0 1\n", stdout="1\n"),
                dict(stdin="4 5 3\n1 1 1 1 1\n1 9 9 9 1\n1 9 9 9 1\n1 1 1 1 1\n", stdout="57\n"),
                dict(stdin="2 5 1\n0 0 0 0 0\n0 0 0 0 0\n", stdout="0\n"),
                dict(stdin="8 10 3\n64 87 32 49 37 45 7 94 91 55\n3 36 88 42 37 93 98 15 38 98\n53 40 74 2 69 43 25 71 7 92\n14 20 79 15 15 4 16 66 45 76\n82 83 38 3 54 74 16 45 53 49\n48 30 99 53 84 28 99 16 23 69\n3 84 91 69 87 71 50 32 18 29\n2 2 35 69 61 53 33 40 17 80\n", stdout="648\n")]),
]

# ---- Phần IV. Xâu -------------------------------------------------------------
PROBLEMS += [
    dict(id="lr-221", num=221, part="IV", topic="io", level=1, mode="stdin",
         title="Làm quen với xâu",
         statement=r'''
Đếm số ký tự của một xâu, tính cả dấu cách và dấu câu.

**Input:** một dòng là xâu `S` (0 < |S| < 225), có thể chứa dấu cách.

**Output:** số ký tự của `S`.
''',
         samples=1,
         starter=r'''
# Đọc cả dòng bằng input() (không strip, vì dấu cách cũng được đếm) rồi in độ dài
''',
         solution=r'''
s = input()          # input() đã bỏ ký tự xuống dòng ở cuối
print(len(s))
''',
         hints=["`informatics` có 11 chữ cái nên đáp án là 11. Với `Hello, World!` phải đếm cả dấu phẩy, dấu cách và dấu chấm than: 13.",
                "Hàm `len(s)` trả về số ký tự của xâu. Đọc cả dòng bằng `input()`.",
                "Đừng gọi `.strip()` hay `.split()`: chúng xóa dấu cách, làm đếm thiếu."],
         explain=r'''
`input()` trả về nguyên dòng (đã bỏ ký tự xuống dòng), nên `len` đếm đúng mọi ký tự, kể cả dấu cách ở đầu
hoặc cuối dòng. Trong C phải tự đếm tới ký tự kết thúc `'\0'` (hoặc dùng `strlen`) và cẩn thận vì `fgets`
giữ lại `'\n'`; Python không có rắc rối này. Lỗi hay gặp là dùng `input().strip()` theo thói quen.
''',
         tests=[dict(stdin="informatics\n", stdout="11\n"),
                dict(stdin="Hello, World!\n", stdout="13\n"),
                dict(stdin="a\n", stdout="1\n"),
                dict(stdin="  co dau cach  \n", stdout="15\n"),
                dict(stdin="Tu duy tinh toan - UET 2026.\n", stdout="28\n")]),

    dict(id="lr-222", num=222, part="IV", topic="list", level=1, mode="stdin",
         title="Số từ",
         statement=r'''
Đếm số từ trong một xâu. Từ là một dãy chữ cái liên tiếp; các từ cách nhau bởi một hoặc nhiều dấu cách,
đầu và cuối xâu cũng có thể có dấu cách.

**Input:** một dòng là xâu `S` chỉ gồm chữ thường, chữ hoa và dấu cách (0 < |S| < 225).

**Output:** số từ trong `S`.
''',
         samples=1,
         starter=r'''
# Tách xâu thành các từ rồi đếm số phần tử
''',
         solution=r'''
tu = input().split()     # split() không tham số bỏ qua mọi dấu cách thừa
print(len(tu))
''',
         hints=["`Who are you` có 3 từ. Nếu viết `  Hello   world  ` thì vẫn chỉ có 2 từ, dù có nhiều dấu cách.",
                "`s.split()` (không truyền tham số) tách theo các khoảng trắng và tự bỏ các dấu cách thừa, trả về list các từ.",
                "Đừng đếm số dấu cách rồi cộng 1: cách đó sai khi có dấu cách liên tiếp hoặc ở đầu, cuối xâu."],
         explain=r'''
`split()` không tham số coi một dãy dấu cách bất kỳ là một chỗ ngăn cách và bỏ khoảng trắng ở hai đầu, nên
`len` của kết quả đúng bằng số từ, kể cả khi xâu toàn dấu cách (kết quả 0). Chú ý `split(" ")` lại khác:
nó tạo ra các xâu rỗng giữa hai dấu cách liền nhau. Trong C, cách quen thuộc là đếm số vị trí mà ký tự là
chữ cái còn ký tự trước nó là dấu cách (hoặc là đầu xâu).
''',
         tests=[dict(stdin="Who are you\n", stdout="3\n"),
                dict(stdin="  Hello   world  \n", stdout="2\n"),
                dict(stdin="Python\n", stdout="1\n"),
                dict(stdin="a b c d e f g\n", stdout="7\n"),
                dict(stdin="   \n", stdout="0\n"),
                dict(stdin="Bi kip luyen rong cua codefun\n", stdout="6\n")]),

    dict(id="lr-223", num=223, part="IV", topic="loop", level=1, mode="stdin",
         title="Số ký tự",
         statement=r'''
Cho xâu `S` và `m` ký tự. Với mỗi ký tự `d`, đếm số lần `d` xuất hiện trong `S` (phân biệt chữ hoa, chữ thường).

**Input:** dòng đầu là xâu `S` (0 < |S| < 225). Dòng thứ hai là số nguyên `m` (0 < m < 100). `m` dòng sau,
mỗi dòng gồm đúng 1 ký tự `d` (có thể là dấu cách).

**Output:** với mỗi ký tự `d`, in trên một dòng số lần nó xuất hiện trong `S`.
''',
         samples=1,
         starter=r'''
# Đọc S và m; với mỗi ký tự d đọc vào, đếm số vị trí của S bằng d rồi in ra
''',
         solution=r'''
s = input()
m = int(input())
for _ in range(m):
    d = input()[0]          # lấy đúng một ký tự (kể cả khi đó là dấu cách)
    dem = 0
    for ch in s:
        if ch == d:
            dem += 1
    print(dem)
''',
         hints=["Với `Hello World`: `H` xuất hiện 1 lần, `l` xuất hiện 3 lần (He**ll**o Wor**l**d), `!` không xuất hiện nên in 0.",
                "Với mỗi ký tự cần hỏi, duyệt qua từng ký tự của `S` và đếm những ký tự bằng nó (mẫu đếm: khởi tạo 0 trước vòng lặp).",
                "Đọc ký tự bằng `input()[0]`, đừng dùng `input().strip()` vì ký tự cần đếm có thể là dấu cách. Python có sẵn `s.count(d)` làm đúng việc này."],
         explain=r'''
Với mỗi truy vấn ta duyệt cả xâu một lần, tổng cộng khoảng `m·|S|` phép so sánh, rất nhỏ. So sánh `ch == d`
phân biệt hoa thường nên `h` và `H` được đếm riêng. Bộ đếm `dem` phải đặt lại về 0 cho **mỗi** truy vấn;
khai báo nó ngoài vòng lặp `for _ in range(m)` là lỗi hay gặp. Viết gọn: `print(s.count(d))`.
''',
         tests=[dict(stdin="Hello World\n3\nH\nl\n!\n", stdout="1\n3\n0\n"),
                dict(stdin="Banana\n3\nb\nB\na\n", stdout="0\n1\n3\n"),
                dict(stdin="Hello World\n2\n \no\n", stdout="1\n2\n"),
                dict(stdin="2015-2016\n3\n1\n-\n7\n", stdout="2\n1\n0\n"),
                dict(stdin="aaaaaaaaaa\n1\na\n", stdout="10\n")]),

    dict(id="lr-224", num=224, part="IV", topic="loop", level=1, mode="stdin",
         title="Chó nâu",
         statement=r'''
Câu "The quick brown fox jumps over the lazy dog" thường dùng để thử phông chữ vì nó chứa đủ 26 chữ cái
tiếng Anh. Hãy kiểm tra một xâu có chứa đủ 26 chữ cái hay không (không phân biệt hoa thường).

**Input:** một dòng là xâu `S`, có thể có cả chữ hoa lẫn chữ thường (0 < |S| < 225).

**Output:** `YES` nếu `S` chứa đủ 26 chữ cái, ngược lại `NO`.
''',
         samples=1,
         starter=r'''
# Đưa xâu về chữ thường; kiểm tra từng chữ cái từ a đến z có nằm trong xâu không
''',
         solution=r'''
s = input().lower()          # không phân biệt hoa thường
du = True
for ch in "abcdefghijklmnopqrstuvwxyz":
    if ch not in s:
        du = False
        break
if du:
    print("YES")
else:
    print("NO")
''',
         hints=["Câu mẫu có đủ các chữ từ a đến z (chữ `T` hoa trong `The` cũng tính là `t`), nên in `YES`. Câu `Hello World` thiếu nhiều chữ nên in `NO`.",
                "Đổi xâu về chữ thường bằng `lower()`, rồi duyệt 26 chữ cái từ `a` đến `z`: chỉ cần thiếu một chữ là trả lời `NO`.",
                "Phép `ch in s` cho biết ký tự `ch` có xuất hiện trong `s` hay không. Dùng một biến cờ (`du = True`), gặp chữ thiếu thì đặt `False` và `break`."],
         explain=r'''
Ta kiểm tra đủ 26 chữ, mỗi chữ dùng `in` duyệt xâu một lần, nên chương trình rất nhanh. Phải đổi về chữ thường
trước, nếu không câu viết toàn chữ hoa sẽ bị trả lời sai. Dấu cách và dấu câu không ảnh hưởng vì ta chỉ hỏi
về chữ cái. Cách khác: tạo tập các chữ cái có trong xâu, `set(c for c in s if c.isalpha())`, rồi kiểm tra
tập đó có đủ 26 phần tử.
''',
         tests=[dict(stdin="The quick brown fox jumps over a lazy dog\n", stdout="YES\n"),
                dict(stdin="Hello World\n", stdout="NO\n"),
                dict(stdin="Pack my box with five dozen liquor jugs\n", stdout="YES\n"),
                dict(stdin="abcdefghijklmnopqrstuvwxy\n", stdout="NO\n"),
                dict(stdin="ABCDEFGHIJKLMNOPQRSTUVWXYZ\n", stdout="YES\n"),
                dict(stdin="The quick brown fox jumps over the lay dog\n", stdout="NO\n")]),
]

PROBLEMS += [
    dict(id="lr-225", num=225, part="IV", topic="io", level=1, mode="stdin",
         title="Dãy Palindrome",
         statement=r'''
Xâu palindrome là xâu đọc xuôi hay đọc ngược đều giống hệt nhau, ví dụ `level`, `abccba`, `a`.
Hãy kiểm tra một xâu có phải palindrome hay không. Để đơn giản, xâu không có chữ hoa và không có dấu cách.

**Input:** một dòng là xâu `S` (0 < |S| < 225).

**Output:** `YES` nếu `S` là palindrome, ngược lại `NO`.
''',
         samples=1,
         starter=r'''
# Đọc S, so sánh S với xâu đảo ngược của nó
''',
         solution=r'''
s = input()
if s == s[::-1]:         # s[::-1] là xâu s viết ngược
    print("YES")
else:
    print("NO")
''',
         hints=["`level` đọc ngược vẫn là `level` nên in `YES`; `abca` đọc ngược là `acba`, khác nên in `NO`.",
                "Xâu là palindrome khi và chỉ khi nó bằng chính xâu đảo ngược của nó. Trong Python, `s[::-1]` cho xâu đảo ngược.",
                "Cách không dùng lát cắt: so sánh `s[i]` với `s[len(s) - 1 - i]` cho i từ 0 tới giữa xâu; chỉ cần một cặp khác nhau là trả lời `NO`."],
         explain=r'''
So sánh `s == s[::-1]` kiểm tra đồng thời mọi cặp ký tự đối xứng, đúng cho cả xâu độ dài lẻ (ký tự giữa tự
đối xứng với chính nó) và xâu 1 ký tự. Cách dùng hai chỉ số `i`, `len(s) - 1 - i` chỉ cần duyệt nửa xâu và
là cách viết quen thuộc trong C. Lỗi hay gặp khi tự viết vòng lặp: in `YES`/`NO` ngay trong thân vòng lặp,
làm chương trình in ra nhiều dòng.
''',
         tests=[dict(stdin="level\n", stdout="YES\n"),
                dict(stdin="abccba\n", stdout="YES\n"),
                dict(stdin="a\n", stdout="YES\n"),
                dict(stdin="abca\n", stdout="NO\n"),
                dict(stdin="ab\n", stdout="NO\n"),
                dict(stdin="racecar\n", stdout="YES\n"),
                dict(stdin="abcdba\n", stdout="NO\n")]),

    dict(id="lr-226", num=226, part="IV", topic="cond", level=2, mode="stdin",
         title="Password",
         statement=r'''
Phân loại một xâu khi dùng làm mật khẩu:

- **Không hợp lệ** (`Invalid`): xâu chứa ký tự không phải chữ cái tiếng Anh hoặc chữ số (ví dụ dấu cách,
  dấu câu), hoặc có ít hơn 4 ký tự.
- **Mạnh** (`Strong`): xâu hợp lệ, có ít nhất một chữ thường, một chữ hoa, một chữ số và có ít nhất 8 ký tự.
- **Yếu** (`Weak`): xâu hợp lệ nhưng không mạnh.

**Input:** một dòng là xâu `S` (0 < |S| < 225), có thể chứa dấu cách.

**Output:** `Invalid`, `Weak` hoặc `Strong`.
''',
         samples=3,
         starter=r'''
# Duyệt từng ký tự, ghi nhận có chữ thường / chữ hoa / chữ số / ký tự lạ hay không
# Rồi xét: Invalid trước, sau đó Strong, còn lại là Weak
''',
         solution=r'''
s = input()
thuong = hoa = so = la = False
for ch in s:
    if "a" <= ch <= "z":
        thuong = True
    elif "A" <= ch <= "Z":
        hoa = True
    elif "0" <= ch <= "9":
        so = True
    else:
        la = True            # dấu cách, dấu câu, ký tự khác

if la or len(s) < 4:
    print("Invalid")
elif thuong and hoa and so and len(s) >= 8:
    print("Strong")
else:
    print("Weak")
''',
         hints=["`iPhone3GS` có chữ thường, chữ hoa, chữ số và 9 ký tự: `Strong`. `iphone3gs` thiếu chữ hoa: `Weak`. `Iphone 3gs` có dấu cách: `Invalid`.",
                "Duyệt xâu một lần và dùng 4 biến cờ: có chữ thường, có chữ hoa, có chữ số, có ký tự lạ. Sau vòng lặp mới kết luận.",
                "Xét theo thứ tự `Invalid` → `Strong` → `Weak`. Đọc cả dòng bằng `input()`, không `strip()` hay `split()`, nếu không sẽ mất dấu cách và kết luận sai."],
         explain=r'''
Các điều kiện được kiểm tra từ hẹp tới rộng: một xâu có ký tự lạ thì không hợp lệ dù đủ dài, nên phải xét
`Invalid` trước; trong số các xâu hợp lệ, chỉ xâu thỏa đủ 4 điều kiện mới là `Strong`. Dùng so sánh
`"a" <= ch <= "z"` thay cho `ch.islower()` để chỉ chấp nhận chữ cái tiếng Anh (`islower()` cũng đúng với
các chữ có dấu như `ă`). Trường hợp biên: đúng 8 ký tự vẫn có thể `Strong`, còn 7 ký tự thì chỉ `Weak`;
3 ký tự luôn `Invalid`.
''',
         tests=[dict(stdin="iPhone3GS\n", stdout="Strong\n"),
                dict(stdin="iphone3gs\n", stdout="Weak\n"),
                dict(stdin="Iphone 3gs\n", stdout="Invalid\n"),
                dict(stdin="Ab1\n", stdout="Invalid\n"),
                dict(stdin="Abcd\n", stdout="Weak\n"),
                dict(stdin="Abc1234\n", stdout="Weak\n"),
                dict(stdin="Abcd1234\n", stdout="Strong\n"),
                dict(stdin="Pass_word1\n", stdout="Invalid\n"),
                dict(stdin="ABCDEFGH1\n", stdout="Weak\n"),
                dict(stdin="aB3!xyzw\n", stdout="Invalid\n")]),

    dict(id="lr-227", num=227, part="IV", topic="loop", level=1, mode="stdin",
         title="Ăn ý",
         statement=r'''
Hai anh em sinh đôi Hoàng và Thành mỗi người viết một xâu ký tự. Để đo độ ăn ý, hãy đếm xem có bao nhiêu
**ký tự khác nhau** xuất hiện trong cả hai xâu (mỗi ký tự chỉ tính một lần dù xuất hiện nhiều lần;
phân biệt chữ hoa, chữ thường).

**Input:** hai dòng, mỗi dòng là một xâu không chứa dấu cách: `s1` rồi `s2` (0 < |s1|, |s2| < 225).

**Output:** số ký tự xuất hiện trong cả hai xâu.
''',
         samples=1,
         starter=r'''
# Duyệt các ký tự của s1 (mỗi ký tự xét một lần), đếm những ký tự cũng có trong s2
''',
         solution=r'''
s1 = input().strip()
s2 = input().strip()
da_xet = ""                  # các ký tự của s1 đã xét
dem = 0
for ch in s1:
    if ch not in da_xet:     # mỗi ký tự chỉ tính một lần
        da_xet += ch
        if ch in s2:
            dem += 1
print(dem)
''',
         hints=["`abcde23` và `dbcgh34` có chung các ký tự `b`, `c`, `d`, `3`, nên đáp án là 4.",
                "Duyệt từng ký tự của xâu thứ nhất và hỏi `ch in s2`. Nhưng một ký tự có thể lặp lại trong s1 (ví dụ `aaa`), cần tránh đếm nó nhiều lần.",
                "Giữ một xâu (hoặc list) `da_xet` chứa các ký tự đã xét; chỉ xét ký tự chưa có trong đó. Cách gọn hơn: `len(set(s1) & set(s2))`."],
         explain=r'''
Mỗi ký tự khác nhau của `s1` được xét đúng một lần nhờ `da_xet`, và được đếm khi nó cũng có trong `s2`, nên
kết quả là số ký tự chung. Lỗi hay gặp: không loại trùng, khi đó `aaa` và `aa` cho kết quả 3 thay vì 1.
Với tập hợp, `set(s1) & set(s2)` là giao của hai tập ký tự, viết một dòng là xong. Đề sách chỉ nói "số ký tự
xuất hiện trong cả hai xâu"; ví dụ của sách cho thấy mỗi ký tự được tính một lần.
''',
         tests=[dict(stdin="abcde23\ndbcgh34\n", stdout="4\n"),
                dict(stdin="aaa\naa\n", stdout="1\n"),
                dict(stdin="abc\nxyz\n", stdout="0\n"),
                dict(stdin="Aa\naA\n", stdout="2\n"),
                dict(stdin="hello\nworld\n", stdout="2\n"),
                dict(stdin="abcabc123\n321cba\n", stdout="6\n")]),

    dict(id="lr-228", num=228, part="IV", topic="loop", level=1, mode="stdin",
         title="Caps Lock",
         statement=r'''
Shaun gõ văn bản viết hoa bằng cách giữ phím Shift thay vì bật Caps Lock, nên có vài chữ cái bị sót thành
chữ thường. Hãy sửa giúp Shaun: mọi chữ cái thường phải đổi thành chữ hoa, các ký tự khác giữ nguyên.

**Input:** một dòng là câu văn `S` (0 < |S| < 225), có thể chứa dấu cách và dấu câu.

**Output:** dòng thứ nhất là số ký tự cần sửa (số chữ cái thường trong `S`). Dòng thứ hai là câu văn sau khi sửa.
''',
         samples=1,
         starter=r'''
# Đếm số chữ cái thường trong câu, in số đó rồi in câu sau khi đổi hết sang chữ hoa
''',
         solution=r'''
s = input()
dem = 0
for ch in s:
    if "a" <= ch <= "z":     # chữ cái thường là chữ cần sửa
        dem += 1
print(dem)
print(s.upper())             # upper() chỉ đổi chữ cái, giữ nguyên chữ số và dấu câu
''',
         hints=["Trong `HIGH SchOoL FOR GIfTED STudENTS.` các chữ thường là `c`, `h`, `o`, `f`, `u`, `d`: 6 chữ cần sửa.",
                "Đếm những ký tự là chữ cái thường (`\"a\" <= ch <= \"z\"` hoặc `ch.islower()`), rồi dùng `s.upper()` để có câu đã sửa.",
                "Đọc cả dòng bằng `input()`; dấu cách, chữ số và dấu câu không bị `upper()` thay đổi và không được đếm."],
         explain=r'''
Ký tự cần sửa chính là chữ cái thường, vì chữ hoa và các ký tự khác đã đúng. `upper()` tạo xâu mới với mọi
chữ cái thường đổi thành hoa, giữ nguyên phần còn lại. Ví dụ trong sách in đầu vào `HIGH ShcOoL FOR GIfTED
STudENTS.` và đáp án 7, nhưng xâu đó chỉ có 6 chữ thường và `ShcOoL` viết hoa thành `SHCOOL`, không phải
`SCHOOL`; ở đây dùng ví dụ đã sửa thành `SchOoL` với đáp án 6, đúng theo đề.
''',
         tests=[dict(stdin="HIGH SchOoL FOR GIfTED STudENTS.\n", stdout="6\nHIGH SCHOOL FOR GIFTED STUDENTS.\n"),
                dict(stdin="HELLO WORLD\n", stdout="0\nHELLO WORLD\n"),
                dict(stdin="hello\n", stdout="5\nHELLO\n"),
                dict(stdin="I'm 18 yEARS OLD!\n", stdout="2\nI'M 18 YEARS OLD!\n"),
                dict(stdin="a1b2c3\n", stdout="3\nA1B2C3\n")]),

    dict(id="lr-229", num=229, part="IV", topic="list", level=1, mode="stdin",
         title="Học tiếng Nhật",
         statement=r'''
Tiếng Nhật viết theo hàng dọc: mỗi từ nằm trên một dòng. Hãy trình bày một câu tiếng Anh theo kiểu đó.

- Từ viết tắt (`HUS`, `I'm`, ...) được coi là 1 từ và viết trên 1 dòng.
- Dấu câu viết liền với từ đứng cạnh nó thì nằm cùng dòng với từ đó.
- Các từ cách nhau bởi một hoặc nhiều dấu cách.

**Input:** một dòng là câu văn `S` (0 < |S| < 225).

**Output:** mỗi từ của câu trên một dòng, theo đúng thứ tự.
''',
         samples=1,
         starter=r'''
# Tách câu thành các từ, in mỗi từ trên một dòng
''',
         solution=r'''
for tu in input().split():
    print(tu)
''',
         hints=["Câu `HUS High School for Gifted Students.` có 6 từ, in ra 6 dòng; dấu chấm đi cùng từ `Students.`.",
                "`split()` tách câu thành list các từ theo dấu cách (bỏ dấu cách thừa), dấu câu dính liền với từ vẫn nằm trong từ đó.",
                "Duyệt list và `print` từng từ; hoặc viết gọn `print(\"\\n\".join(input().split()))`."],
         explain=r'''
Vì dấu câu viết liền với từ nên chúng thuộc cùng một phần tử khi `split()`, đúng yêu cầu "cùng dòng với từ
cạnh nó"; từ viết tắt như `I'm` cũng không bị tách. `split()` không tham số bỏ qua dấu cách thừa nên không
in ra dòng trống. Trong C, cách làm tương ứng là duyệt từng ký tự, gặp dấu cách thì xuống dòng (cẩn thận
với nhiều dấu cách liên tiếp).
''',
         tests=[dict(stdin="HUS High School for Gifted Students.\n", stdout="HUS\nHigh\nSchool\nfor\nGifted\nStudents.\n"),
                dict(stdin="I'm a student.\n", stdout="I'm\na\nstudent.\n"),
                dict(stdin="Hello\n", stdout="Hello\n"),
                dict(stdin="  many   spaces here \n", stdout="many\nspaces\nhere\n"),
                dict(stdin="Xin chao, the gioi!\n", stdout="Xin\nchao,\nthe\ngioi!\n")]),

    dict(id="lr-230", num=230, part="IV", topic="list", level=2, mode="stdin",
         title="English number",
         statement=r'''
Viết cách đọc một số tự nhiên nhỏ hơn 100 bằng tiếng Anh, toàn chữ thường. Với số có hai chữ số mà hàng đơn
vị khác 0 (từ 21 trở lên), nối hàng chục và hàng đơn vị bằng dấu gạch ngang, ví dụ `twenty-three`.

**Input:** một số tự nhiên `n` (0 ≤ n < 100).

**Output:** cách đọc của `n` bằng tiếng Anh.
''',
         samples=1,
         starter=r'''
# Chuẩn bị list tên các số 0..19 và tên các hàng chục 20, 30, ..., 90
# Xét n < 20, n chia hết cho 10, và trường hợp còn lại
''',
         solution=r'''
duoi_20 = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
           "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
           "seventeen", "eighteen", "nineteen"]
chuc = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]

n = int(input())
if n < 20:
    print(duoi_20[n])
elif n % 10 == 0:
    print(chuc[n // 10])
else:
    print(chuc[n // 10] + "-" + duoi_20[n % 10])
''',
         hints=["23 = 20 + 3 nên đọc là `twenty` + `-` + `three`. Các số từ 0 đến 19 có tên riêng (eleven, twelve, thirteen...) không ghép theo quy tắc.",
                "Lưu tên các số 0..19 trong một list và tên các hàng chục trong list khác, rồi tra theo chỉ số thay vì viết hàng chục câu `if`.",
                "Ba trường hợp: n < 20 tra trực tiếp; n chia hết cho 10 chỉ in hàng chục (không có `-zero`); còn lại ghép `chuc[n // 10]`, `\"-\"`, `duoi_20[n % 10]`. Chú ý chính tả: `forty` (không phải fourty), `fifteen`, `eighteen`."],
         explain=r'''
Tra bảng giúp chương trình ngắn và ít lỗi: `n // 10` là chữ số hàng chục, `n % 10` là chữ số hàng đơn vị.
Hai chỗ đặt bẫy là các số tròn chục (40 đọc là `forty`, không phải `forty-zero`) và nhóm 11–19 có tên riêng.
Lỗi chính tả hay gặp: `fourty`, `fiveteen`, `eightteen`, `ninty`. Số 0 đọc là `zero`.
''',
         tests=[dict(stdin="23\n", stdout="twenty-three\n"),
                dict(stdin="0\n", stdout="zero\n"),
                dict(stdin="7\n", stdout="seven\n"),
                dict(stdin="13\n", stdout="thirteen\n"),
                dict(stdin="15\n", stdout="fifteen\n"),
                dict(stdin="18\n", stdout="eighteen\n"),
                dict(stdin="40\n", stdout="forty\n"),
                dict(stdin="99\n", stdout="ninety-nine\n"),
                dict(stdin="81\n", stdout="eighty-one\n"),
                dict(stdin="50\n", stdout="fifty\n")]),

    dict(id="lr-231", num=231, part="IV", topic="list", level=1, mode="stdin",
         title="Học tiếng Việt",
         statement=r'''
Tên tiếng Anh viết theo thứ tự **Tên – Đệm – Họ**, còn tên tiếng Việt viết theo thứ tự **Họ – Đệm – Tên**.
Cho một tên viết kiểu tiếng Anh, hãy viết lại theo kiểu tiếng Việt.

**Input:** một dòng là họ tên đầy đủ viết kiểu tiếng Anh (0 < |S| < 225), gồm đúng 3 từ: tên, tên đệm, họ;
mỗi thành phần chỉ là 1 từ, các từ cách nhau bởi dấu cách.

**Output:** họ tên viết kiểu tiếng Việt, các từ cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Tách 3 từ: tên, đệm, họ; in lại theo thứ tự họ, đệm, tên
''',
         solution=r'''
ten, dem, ho = input().split()
print(ho, dem, ten)          # print tự chèn một dấu cách giữa các giá trị
''',
         hints=["`Son Thanh Vu`: tên là Son, đệm là Thanh, họ là Vu. Viết kiểu Việt: `Vu Thanh Son`.",
                "Tách xâu bằng `split()` thành 3 phần rồi gán vào ba biến `ten, dem, ho`.",
                "In theo thứ tự `ho, dem, ten`. Vì có đúng 3 từ nên việc này cũng chính là đảo ngược list từ: `\" \".join(input().split()[::-1])`."],
         explain=r'''
`split()` vừa tách từ vừa bỏ các dấu cách thừa, nên đầu ra luôn chỉ có một dấu cách giữa các từ. Gán
`ten, dem, ho = ...` yêu cầu đúng 3 phần tử, khớp với đề. Lưu ý: đảo ngược cả xâu bằng `s[::-1]` là sai,
vì nó đảo cả các chữ cái bên trong từ (`uV hnahT noS`).
''',
         tests=[dict(stdin="Son Thanh Vu\n", stdout="Vu Thanh Son\n"),
                dict(stdin="Anh Ngoc Le\n", stdout="Le Ngoc Anh\n"),
                dict(stdin="Phuong Dac Ho\n", stdout="Ho Dac Phuong\n"),
                dict(stdin="  Linh   Thuy   Nguyen \n", stdout="Nguyen Thuy Linh\n"),
                dict(stdin="A B C\n", stdout="C B A\n")]),

    dict(id="lr-232", num=232, part="IV", topic="dict", level=2, mode="stdin",
         title="Tìm kiếm",
         statement=r'''
Shaun học từ vựng bằng cách ghi mỗi từ lên một mảnh giấy kèm một mã số ID. Giờ cậu quên mất một số từ và chỉ
nhớ ID của chúng. Hãy giúp Shaun tìm lại các từ đó.

**Input:** dòng đầu gồm `n` và `m`: số từ Shaun đã ghi và số từ cần tìm (0 ≤ n, m ≤ 100). `n` dòng tiếp theo,
mỗi dòng gồm một số nguyên `d` và một từ `s` (không chứa dấu cách, 1 ≤ |s| ≤ 225): ID và từ tương ứng;
các ID khác nhau. `m` dòng tiếp theo, mỗi dòng gồm một số nguyên `D` là ID cần tìm (0 ≤ d, D ≤ 1000).

**Output:** với mỗi `D`, in trên một dòng từ có ID bằng `D`, hoặc `Not found` nếu không có từ nào như vậy.
''',
         samples=1,
         starter=r'''
# Lưu các cặp ID -> từ vào một dict; với mỗi ID cần tìm, tra dict
''',
         solution=r'''
n, m = map(int, input().split())
tu_dien = {}                     # ID -> từ
for _ in range(n):
    d, s = input().split()
    tu_dien[int(d)] = s
for _ in range(m):
    D = int(input())
    if D in tu_dien:
        print(tu_dien[D])
    else:
        print("Not found")
''',
         hints=["Ví dụ: có các từ với ID 2, 3, 4, 5. Hỏi ID 1 → `Not found`, ID 2 → `High`, ID 4 → `Gifted`, ID 6 và 7 → `Not found`.",
                "Cần tra nhanh \"ID → từ\": đó đúng là việc của `dict`. Khóa là ID (đổi sang `int`), giá trị là từ.",
                "Kiểm tra `D in tu_dien` trước khi lấy `tu_dien[D]`, nếu không sẽ gặp `KeyError`. Có thể viết gọn `print(tu_dien.get(D, \"Not found\"))`."],
         explain=r'''
Dict cho phép tra một khóa gần như tức thì, nên mỗi truy vấn chỉ tốn một phép tra. Nên đổi ID sang `int` ở cả
hai chỗ (lúc lưu và lúc tra) để hai cách viết cùng một số luôn khớp nhau; trộn lẫn khóa `str` và `int` là
lỗi hay gặp, khi đó mọi truy vấn đều ra `Not found`. Nếu chưa học dict, có thể lưu hai list song song (ID và
từ) rồi duyệt tìm, với n ≤ 100 vẫn đủ nhanh.
''',
         tests=[dict(stdin="4 5\n2 High\n3 School\n4 Gifted\n5 Students\n1\n2\n4\n6\n7\n", stdout="Not found\nHigh\nGifted\nNot found\nNot found\n"),
                dict(stdin="0 2\n5\n0\n", stdout="Not found\nNot found\n"),
                dict(stdin="3 4\n0 zero\n1000 thousand\n7 seven\n1000\n0\n7\n7\n", stdout="thousand\nzero\nseven\nseven\n"),
                dict(stdin="2 3\n10 apple\n20 banana\n20\n10\n15\n", stdout="banana\napple\nNot found\n"),
                dict(stdin="1 1\n42 answer\n42\n", stdout="answer\n")]),
]

PROBLEMS += [
    dict(id="lr-233", num=233, part="IV", topic="list", level=2, mode="stdin",
         title="Lớn nhất, bé nhất",
         statement=r'''
Cho số tự nhiên `n`. Sắp xếp lại **tất cả** các chữ số của `n` để được số lớn nhất và số bé nhất có thể.
Số tạo thành không được có chữ số 0 ở đầu (trừ khi đó chính là số 0).

**Input:** một số tự nhiên `n` (0 ≤ n < 10^50).

**Output:** dòng thứ nhất là số lớn nhất, dòng thứ hai là số bé nhất tạo được từ các chữ số của `n`.
''',
         samples=1,
         starter=r'''
# Đọc n dưới dạng xâu, sắp xếp các chữ số; số lớn nhất là dãy giảm dần,
# số bé nhất là dãy tăng dần nhưng phải đưa chữ số khác 0 nhỏ nhất lên đầu
''',
         solution=r'''
s = input().strip()              # n có thể tới 50 chữ số: xử lý như một xâu
chu_so = sorted(s)               # các chữ số theo thứ tự tăng dần
lon = "".join(chu_so[::-1])      # giảm dần cho số lớn nhất

be = chu_so[:]                   # bản sao để tạo số bé nhất
i = 0
while i < len(be) and be[i] == "0":
    i += 1                       # tìm chữ số khác 0 nhỏ nhất
if i < len(be):
    be[0], be[i] = be[i], be[0]  # đưa nó lên đầu, các số 0 đứng ngay sau
print(lon)
print("".join(be))
''',
         hints=["Với 2015: các chữ số là 2, 0, 1, 5. Số lớn nhất xếp giảm dần: 5210. Xếp tăng dần được 0125, nhưng không được có 0 ở đầu nên số bé nhất là 1025.",
                "Đọc `n` như một xâu (n có tới 50 chữ số) rồi `sorted(s)` để có list chữ số tăng dần. Đảo ngược list là được số lớn nhất.",
                "Số bé nhất: trong list tăng dần, tìm chữ số khác 0 đầu tiên và đổi chỗ nó với phần tử đầu. Nhớ trường hợp `n = 0` (không có chữ số khác 0) và các số như 1000."],
         explain=r'''
Số lớn nhất có chữ số lớn nhất ở hàng cao nhất, nên là dãy giảm dần. Số bé nhất phải có chữ số đầu nhỏ nhất
nhưng khác 0; phần còn lại xếp tăng dần. Sau khi đổi chỗ chữ số khác 0 nhỏ nhất với số 0 ở đầu, phần đuôi vẫn
tăng dần (các số 0, rồi các chữ số còn lại), nên kết quả đúng. Ví dụ 30200 → 32000 và 20003. Trong C phải
lưu n dạng xâu vì 10^50 vượt quá mọi kiểu số nguyên; trong Python cũng nên xử lý như xâu vì ta làm việc với
từng chữ số.
''',
         tests=[dict(stdin="2015\n", stdout="5210\n1025\n"),
                dict(stdin="0\n", stdout="0\n0\n"),
                dict(stdin="1000\n", stdout="1000\n1000\n"),
                dict(stdin="7\n", stdout="7\n7\n"),
                dict(stdin="30200\n", stdout="32000\n20003\n"),
                dict(stdin="9876543210\n", stdout="9876543210\n1023456789\n"),
                dict(stdin="112\n", stdout="211\n112\n"),
                dict(stdin="5555\n", stdout="5555\n5555\n"),
                dict(stdin="1234567890123456789012345678901234567890123456789\n", stdout="9999988888777776666655555444443333322222111110000\n1000011112222233333444445555566666777778888899999\n")]),

    dict(id="lr-234", num=234, part="IV", topic="list", level=1, mode="stdin",
         title="Sửa văn bản",
         statement=r'''
Bạn cùng nhóm nộp một văn bản có rất nhiều dấu cách thừa và quên viết hoa đầu câu. Hãy sửa lại: giữa hai từ
chỉ còn đúng một dấu cách, bỏ dấu cách ở đầu và cuối văn bản, và viết hoa chữ cái đầu tiên của văn bản.

**Input:** một dòng là văn bản `S` chỉ gồm chữ cái thường và dấu cách, có ít nhất một chữ cái (0 < |S| < 225).

**Output:** văn bản sau khi sửa.
''',
         samples=1,
         starter=r'''
# Tách các từ, nối lại bằng đúng một dấu cách, rồi viết hoa chữ cái đầu
''',
         solution=r'''
tu = input().split()             # tự bỏ mọi dấu cách thừa
van_ban = " ".join(tu)           # nối lại với đúng một dấu cách
print(van_ban[0].upper() + van_ban[1:])
''',
         hints=["`this is just  an example` có hai dấu cách giữa `just` và `an`; sau khi sửa: `This is just an example`.",
                "`split()` tách văn bản thành các từ và bỏ mọi dấu cách thừa; `\" \".join(...)` nối các từ lại với đúng một dấu cách.",
                "Xâu không sửa tại chỗ được, nên viết hoa chữ đầu bằng cách tạo xâu mới: `van_ban[0].upper() + van_ban[1:]`."],
         explain=r'''
Cặp `split()` / `" ".join()` là cách chuẩn để chuẩn hóa khoảng trắng: dấu cách thừa ở giữa, ở đầu hay ở cuối
đều biến mất. Gán `van_ban[0] = ...` sẽ báo lỗi vì xâu Python bất biến, nên phải ghép xâu mới. Có thể dùng
`van_ban.capitalize()` vì văn bản toàn chữ thường (lưu ý `capitalize()` đổi các chữ còn lại thành chữ thường).
Trong C, cách làm là duyệt từng ký tự và chỉ chép một dấu cách khi ký tự trước đó không phải dấu cách.
''',
         tests=[dict(stdin="this is just  an example\n", stdout="This is just an example\n"),
                dict(stdin="   hello   world   \n", stdout="Hello world\n"),
                dict(stdin="a\n", stdout="A\n"),
                dict(stdin="x  y  z\n", stdout="X y z\n"),
                dict(stdin="python\n", stdout="Python\n"),
                dict(stdin="  mot   hai ba    bon nam  \n", stdout="Mot hai ba bon nam\n")]),

    dict(id="lr-235", num=235, part="IV", topic="loop", level=1, mode="stdin",
         title="Mật mã I - A1Z26",
         statement=r'''
Mật mã A1Z26 (trong phim *Gravity Falls*) thay mỗi chữ cái bằng thứ tự của nó trong bảng chữ cái:
1 → `a`, 2 → `b`, ..., 26 → `z`. Ở đây dấu cách được mã hóa bằng số 27. Hãy giải mã một thông điệp.

**Input:** dòng đầu là số nguyên `n`, độ dài xâu `S` (0 < n < 225). Dòng thứ hai gồm `n` số nguyên trong
khoảng 1..27 cách nhau một dấu cách: xâu `S` đã được mã hóa.

**Output:** xâu `S` sau khi giải mã.
''',
         samples=1,
         starter=r'''
# Đọc n và dãy số; số 27 đổi thành dấu cách, số x khác đổi thành chữ cái thứ x
''',
         solution=r'''
n = int(input())
so = list(map(int, input().split()))
kq = ""
for x in so:
    if x == 27:
        kq += " "
    else:
        kq += chr(ord("a") + x - 1)    # 1 -> 'a', 2 -> 'b', ...
print(kq)
''',
         hints=["Trong ví dụ, `18 5 22 5 18 19 5` là r, e, v, e, r, s, e (`reverse`), số 27 là dấu cách.",
                "Mã của chữ cái liên tiếp nhau: `ord(\"a\")` là 97, `ord(\"b\")` là 98... Vậy chữ cái thứ x là `chr(ord(\"a\") + x - 1)`.",
                "Duyệt từng số, xét riêng số 27, ghép dần vào xâu kết quả rồi in một lần ở cuối. Nhớ trừ 1 vì `a` ứng với số 1 chứ không phải 0."],
         explain=r'''
Chữ cái thứ x của bảng chữ cái có mã `ord("a") + x - 1`, nên `chr` của giá trị đó cho đúng chữ cần tìm; số
27 được xử lý riêng thành dấu cách. Lỗi hay gặp: quên `- 1` (khi đó 1 thành `b`), hoặc `print` từng chữ
làm mỗi chữ nằm một dòng (có thể dùng `print(..., end="")` nhưng ghép xâu rồi in một lần rõ ràng hơn).
Trong C, đây là phép cộng trên kiểu `char`: `'a' + x - 1`.
''',
         tests=[dict(stdin="19\n18 5 22 5 18 19 5 27 20 8 5 27 3 9 16 8 5 18 19\n", stdout="reverse the ciphers\n"),
                dict(stdin="13\n7 18 1 22 9 20 25 27 6 1 12 12 19\n", stdout="gravity falls\n"),
                dict(stdin="11\n8 5 12 12 15 27 23 15 18 12 4\n", stdout="hello world\n"),
                dict(stdin="26\n1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26\n", stdout="abcdefghijklmnopqrstuvwxyz\n"),
                dict(stdin="1\n26\n", stdout="z\n")]),

    dict(id="lr-236", num=236, part="IV", topic="loop", level=1, mode="stdin",
         title="Mật mã II - Atbash",
         statement=r'''
Mật mã Atbash **đảo ngược** bảng chữ cái: `a` ↔ `z`, `b` ↔ `y`, `c` ↔ `x`, ..., tức là chữ cái thứ i tính từ
đầu đổi thành chữ cái thứ i tính từ cuối. Hãy giải mã một xâu; các ký tự không phải chữ cái giữ nguyên.

**Input:** một dòng là xâu `S` cần giải mã, gồm chữ cái thường, dấu cách và có thể có dấu câu (0 < |S| < 225).

**Output:** xâu `S` sau khi giải mã.
''',
         samples=1,
         starter=r'''
# Với mỗi chữ cái thường ch, chữ giải mã có mã ord('a') + ord('z') - ord(ch); ký tự khác giữ nguyên
''',
         solution=r'''
s = input()
kq = ""
for ch in s:
    if "a" <= ch <= "z":
        kq += chr(ord("a") + ord("z") - ord(ch))   # a <-> z, b <-> y, ...
    else:
        kq += ch                                     # dấu cách, dấu câu giữ nguyên
print(kq)
''',
         hints=["Trong ví dụ, `gsv` giải mã thành `the`: g ↔ t, s ↔ h, v ↔ e.",
                "Chữ cách `a` bao nhiêu bước thì chữ giải mã cách `z` bấy nhiêu bước: `ord(kq) - ord(\"a\") = ord(\"z\") - ord(ch)`.",
                "Suy ra `chr(ord(\"a\") + ord(\"z\") - ord(ch))`. Chỉ biến đổi chữ cái; dấu cách và dấu câu chép nguyên."],
         explain=r'''
Atbash là phép đối xứng của bảng chữ cái quanh điểm giữa, nên mã hóa và giải mã là **cùng một** phép biến
đổi (áp dụng hai lần sẽ ra lại xâu ban đầu). Công thức `ord("a") + ord("z") - ord(ch)` giữ kết quả luôn trong
khoảng `a`..`z`. Lỗi hay gặp: biến đổi cả dấu cách thành ký tự lạ vì quên kiểm tra `ch` có phải chữ cái.
Cách khác là tạo bảng tra `str.maketrans("abc...z", "zyx...a")` rồi dùng `s.translate(...)`.
''',
         tests=[dict(stdin="gsv rmerhryov draziw rh dzgxsrmt\n", stdout="the invisible wizard is watching\n"),
                dict(stdin="nbhgvib hszxp\n", stdout="mystery shack\n"),
                dict(stdin="abc xyz\n", stdout="zyx cba\n"),
                dict(stdin="wrkkvi krmvh\n", stdout="dipper pines\n"),
                dict(stdin="a\n", stdout="z\n"),
                dict(stdin="svool, dliow!\n", stdout="hello, world!\n")]),

    dict(id="lr-237", num=237, part="IV", topic="loop", level=1, mode="stdin",
         title="Mật mã III - Caesar",
         statement=r'''
Để giải mật mã Caesar, mỗi chữ cái được **lùi 3 vị trí** trong bảng chữ cái, vòng lại từ đầu khi cần:
`d` → `a`, `e` → `b`, ..., `a` → `x`, `b` → `y`, `c` → `z`. Các ký tự không phải chữ cái giữ nguyên.

**Input:** một dòng là xâu `S` cần giải mã, gồm chữ cái thường và dấu cách (0 < |S| < 225).

**Output:** xâu `S` sau khi giải mã.
''',
         samples=1,
         starter=r'''
# Với mỗi chữ cái: đổi về số thứ tự 0..25, trừ 3, lấy dư cho 26, đổi lại thành chữ
''',
         solution=r'''
s = input()
kq = ""
for ch in s:
    if "a" <= ch <= "z":
        vi_tri = (ord(ch) - ord("a") - 3) % 26     # % 26 giúp a, b, c vòng về x, y, z
        kq += chr(ord("a") + vi_tri)
    else:
        kq += ch
print(kq)
''',
         hints=["`eloo` lùi mỗi chữ 3 bước: e → b, l → i, o → l, o → l, được `bill`.",
                "Đổi chữ thành số thứ tự 0..25 bằng `ord(ch) - ord(\"a\")`, trừ 3, rồi đổi ngược lại bằng `chr`.",
                "Chữ `a`, `b`, `c` khi trừ 3 bị âm, cần vòng về cuối bảng: dùng `% 26`. Trong Python `-3 % 26` bằng 23 nên ra đúng `x`."],
         explain=r'''
Phép `% 26` đưa mọi số thứ tự về khoảng 0..25, tạo hiệu ứng vòng tròn của bảng chữ cái. Python và C khác nhau
ở đây: trong C, `(-3) % 26` bằng `-3`, nên phải viết `(x - 3 + 26) % 26`; trong Python `%` luôn cho số không
âm khi số chia dương, nên `(x - 3) % 26` là đủ. Lỗi hay gặp: chỉ trừ 3 vào mã ký tự mà không vòng, làm `a`
biến thành `^`.
''',
         tests=[dict(stdin="eloo lv zdwfklqj\n", stdout="bill is watching\n"),
                dict(stdin="vwdq slqhv\n", stdout="stan pines\n"),
                dict(stdin="abc\n", stdout="xyz\n"),
                dict(stdin="def\n", stdout="abc\n"),
                dict(stdin="wkh txlfn eurzq ira\n", stdout="the quick brown fox\n"),
                dict(stdin="zhqgb\n", stdout="wendy\n")]),

    dict(id="lr-238", num=238, part="IV", topic="loop", level=2, mode="stdin",
         title="Mật mã IV - Combined",
         statement=r'''
Mật mã kết hợp của *Gravity Falls* dùng lần lượt ba mật mã ở các bài trước. Để giải mã một số `x`:

1. Nếu `x = 27` thì đó là dấu cách.
2. Ngược lại, đổi `x` thành chữ cái theo A1Z26 (1 → `a`, ..., 26 → `z`),
3. giải mã chữ đó bằng Atbash (`a` ↔ `z`, `b` ↔ `y`, ...),
4. rồi giải mã tiếp bằng Caesar (lùi 3 vị trí, `a` → `x`, `b` → `y`, `c` → `z`).

**Input:** dòng đầu là số nguyên `n`, độ dài xâu `S` (0 < n < 225). Dòng thứ hai gồm `n` số nguyên trong
khoảng 1..27 cách nhau một dấu cách: xâu `S` đã mã hóa.

**Output:** xâu `S` sau khi giải mã.
''',
         samples=1,
         starter=r'''
# Với mỗi số: 27 là dấu cách; số khác đổi thành chữ (A1Z26), rồi Atbash, rồi lùi 3 (Caesar)
''',
         solution=r'''
n = int(input())
so = list(map(int, input().split()))
kq = ""
for x in so:
    if x == 27:
        kq += " "
    else:
        ch = chr(ord("a") + x - 1)                           # A1Z26
        ch = chr(ord("a") + ord("z") - ord(ch))              # Atbash
        ch = chr(ord("a") + (ord(ch) - ord("a") - 3) % 26)   # Caesar lùi 3
        kq += ch
print(kq)
''',
         hints=["Thử số đầu tiên của ví dụ là 5: A1Z26 cho `e`, Atbash đổi `e` thành `v`, lùi 3 được `s`, đúng chữ đầu của `search`.",
                "Mỗi số đi qua ba bước giải mã nối tiếp nhau; viết lại đúng công thức của ba bài trước, kết quả bước trước là đầu vào bước sau.",
                "Thứ tự rất quan trọng: Atbash **rồi mới** Caesar (đổi thứ tự sẽ ra chữ khác). Số 27 phải xét riêng trước khi đổi thành chữ."],
         explain=r'''
Chia việc giải mã thành ba bước nhỏ, mỗi bước đã làm ở một bài trước, giúp chương trình dễ kiểm tra: in thử kết
quả sau từng bước với số 5 là thấy ngay chỗ sai. Sách chỉ nói "tổng hợp công thức các mật mã trên"; thứ tự
A1Z26 → Atbash → Caesar được suy ra từ ví dụ (ví dụ giải mã ra `search for the blindeye`). Gộp lại, chữ cái
thứ x giải mã thành chữ cái thứ `(23 - x) % 26 + 1`, nhưng viết ba bước rõ ràng thì ít nhầm hơn.
''',
         tests=[dict(stdin="23\n5 19 23 6 21 16 27 18 9 6 27 4 16 19 27 22 12 15 10 20 19 25 19\n", stdout="search for the blindeye\n"),
                dict(stdin="6\n20 15 8 8 19 6\n", stdout="dipper\n"),
                dict(stdin="12\n4 6 3 5 4 27 10 9 27 9 10 19\n", stdout="trust no one\n"),
                dict(stdin="26\n23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 26 25 24\n", stdout="abcdefghijklmnopqrstuvwxyz\n"),
                dict(stdin="11\n22 15 12 12 27 21 15 8 16 19 6\n", stdout="bill cipher\n"),
                dict(stdin="1\n25\n", stdout="y\n")]),

    dict(id="lr-239", num=239, part="IV", topic="loop", level=2, mode="stdin",
         title="Lái xe",
         statement=r'''
Josh lái xe theo một lộ trình biết trước, ghi bằng xâu `A`. Lộ trình gồm `|A| + 1` đoạn đường thẳng, đi hết
mỗi đoạn mất `g` đơn vị thời gian. Cuối đoạn thứ i (1 ≤ i ≤ |A|) có một cột đèn giao thông, tại đó Josh làm
theo ký tự thứ i của `A`: `s` đi thẳng, `l` rẽ trái, `r` rẽ phải. Sau ký tự cuối, Josh đi thêm một đoạn nữa
là tới nơi. Thời gian rẽ coi như bằng 0.

- Mọi cột đèn chạy cùng nhịp: lúc Josh xuất phát (thời điểm 0) tất cả vừa bật đèn đỏ; đèn đỏ kéo dài `ta`,
  rồi xanh `tb`, rồi lại đỏ `ta`... Nói cách khác, tại thời điểm t đèn đang đỏ nếu `t % (ta + tb) < ta`.
- Rẽ phải (`r`) thì đi luôn, bất kể màu đèn. Đi thẳng hoặc rẽ trái mà gặp đèn đỏ thì phải chờ tới lúc đèn
  chuyển xanh.

Tính tổng thời gian lái xe.

**Input:** dòng đầu gồm ba số nguyên `ta`, `tb`, `g` (0 < ta, tb, g < 100). Dòng thứ hai là xâu `A`
(0 < |A| < 225) chỉ gồm các ký tự `s`, `l`, `r`.

**Output:** tổng thời gian lái xe.
''',
         samples=1,
         starter=r'''
# Biến t là thời điểm hiện tại; với mỗi ký tự: cộng g, nếu không rẽ phải và đèn đỏ thì chờ
# Cuối cùng cộng thêm g cho đoạn đường cuối
''',
         solution=r'''
ta, tb, g = map(int, input().split())
a = input().strip()
chu_ky = ta + tb
t = 0
for c in a:
    t += g                       # đi hết một đoạn, tới cột đèn
    if c != "r":
        du = t % chu_ky          # vị trí trong chu kỳ đỏ - xanh
        if du < ta:              # đang đỏ: chờ tới lúc chuyển xanh
            t += ta - du
t += g                           # đoạn đường cuối cùng
print(t)
''',
         hints=["Ví dụ `30 60 50`, `lrsl`: tới đèn 1 lúc 50 (xanh, vì 50 % 90 = 50 ≥ 30), đèn 2 lúc 100 (đỏ nhưng rẽ phải), đèn 3 lúc 150 (xanh), đèn 4 lúc 200 (đỏ, chờ tới 210), đi đoạn cuối tới 260.",
                "Dùng biến `t` là thời điểm hiện tại. Đèn lặp lại theo chu kỳ `ta + tb`, nên màu đèn lúc t chỉ phụ thuộc `t % (ta + tb)`: nhỏ hơn `ta` là đỏ.",
                "Nếu đang đỏ và phải dừng, thời gian chờ là `ta - t % (ta + tb)`. Đừng quên đoạn đường cuối cùng sau ký tự cuối của `A`."],
         explain=r'''
Vì mọi đèn cùng bật đỏ lúc 0 và lặp lại sau mỗi `ta + tb`, phần dư `t % (ta + tb)` cho biết đèn đang ở đâu
trong chu kỳ: nhỏ hơn `ta` là đỏ, khi đó cần chờ thêm `ta - du` để tới lúc xanh. Tới đúng lúc đèn vừa chuyển
xanh (`du == ta`) thì đi luôn, còn tới đúng lúc đèn vừa chuyển đỏ (`du == 0`) thì phải chờ trọn `ta`. Đề sách
không nói rõ số đoạn đường; ở đây quy ước có `|A| + 1` đoạn (mỗi đoạn kết thúc bằng một cột đèn, cộng đoạn
cuối tới đích), khớp với đáp án 260 của ví dụ. Lỗi hay gặp: bắt rẽ phải cũng phải chờ đèn, hoặc quên đoạn cuối.
''',
         tests=[dict(stdin="30 60 50\nlrsl\n", stdout="260\n"),
                dict(stdin="30 60 50\nrrrr\n", stdout="250\n"),
                dict(stdin="10 10 10\ns\n", stdout="20\n"),
                dict(stdin="10 10 5\ns\n", stdout="15\n"),
                dict(stdin="5 5 20\nssss\n", stdout="105\n"),
                dict(stdin="99 1 1\nlll\n", stdout="300\n"),
                dict(stdin="1 99 1\nslrsl\n", stdout="6\n"),
                dict(stdin="7 3 4\nlslrslrsslllrrsl\n", stdout="121\n")]),

    dict(id="lr-240", num=240, part="IV", topic="expr", level=1, mode="stdin",
         title="Fake LCS",
         statement=r'''
Bài "xâu con chung dài nhất" (Longest Common Substring) giữa xâu `A` độ dài `m` và xâu `B` độ dài `n` thường
được giải bằng quy hoạch động với độ phức tạp `O(m·n)`, tức là khoảng `m·n` lần thực hiện lệnh. Ở bài này ta
không giải LCS: cho `m` và `n`, hãy tính độ phức tạp `m·n` của chương trình.

**Input:** một dòng gồm hai số nguyên dương `m`, `n` (m, n < 10^100).

**Output:** giá trị `m·n`.
''',
         samples=1,
         starter=r'''
# Đọc m, n (có thể tới 100 chữ số) và in tích của chúng
''',
         solution=r'''
m, n = map(int, input().split())
print(m * n)          # số nguyên Python không giới hạn số chữ số
''',
         hints=["Với `2 5`: độ phức tạp là 2 · 5 = 10.",
                "Khó khăn duy nhất là m, n có thể có tới 100 chữ số, vượt xa kiểu `long long` của C (khoảng 19 chữ số).",
                "Số nguyên của Python không giới hạn độ lớn, nên chỉ cần `int(...)` rồi nhân. Muốn luyện thêm, hãy tự cài phép nhân hai xâu chữ số như cách nhân tay."],
         explain=r'''
Trong C, bài này là bài tập "số lớn": phải lưu m, n dạng xâu và tự cài phép nhân từng chữ số có nhớ, vì thế
nó nằm trong phần Xâu. Python tự động dùng số nguyên độ dài tùy ý, nên `m * n` cho kết quả chính xác tới hàng
trăm chữ số. Lưu ý không đọc bằng `float(...)`: số thực chỉ giữ khoảng 15–17 chữ số có nghĩa và sẽ in ra
dạng `1e+199`, sai so với đáp án.
''',
         tests=[dict(stdin="2 5\n", stdout="10\n"),
                dict(stdin="1 1\n", stdout="1\n"),
                dict(stdin="123456789 987654321\n", stdout="121932631112635269\n"),
                dict(stdin="1000000 1000000\n", stdout="1000000000000\n"),
                dict(stdin="99999999999999999999 3\n", stdout="299999999999999999997\n"),
                dict(stdin="9" * 100 + " " + "9" * 100 + "\n", stdout="9" * 99 + "8" + "0" * 99 + "1\n")]),
]

PROBLEMS += [
    dict(id="lr-241", num=241, part="IV", topic="while", level=3, mode="stdin",
         title="Game Zuma",
         statement=r'''
Trong trò chơi Zuma có một dãy bi gồm bốn màu: xanh (`X`), đỏ (`D`), tím (`T`), vàng (`V`). Chú ếch Zuma bắn
một viên bi (cũng thuộc một trong bốn màu) chèn vào dãy:

- Nếu viên bi mới nằm trong một đoạn liên tiếp **từ 3 viên cùng màu trở lên** thì Zuma ăn cả đoạn đó.
- Hai phần còn lại nối liền nhau. Nếu hai viên ở hai bên chỗ nối cùng màu và đoạn cùng màu chứa chỗ nối dài
  từ 3 viên trở lên thì Zuma ăn tiếp đoạn đó, rồi lại xét chỗ nối mới... cho tới khi không còn đoạn mới nào.
- Những đoạn từ 3 viên trở lên có sẵn trong dãy mà không chứa viên bi mới hay chỗ nối thì **không** bị ăn.

Hãy tính tổng số viên bi Zuma ăn được.

**Input:** dòng thứ nhất là số nguyên `n`, độ dài dãy bi ban đầu (1 ≤ n ≤ 100). Dòng thứ hai gồm `n` ký tự
`X`, `D`, `T`, `V` viết liền nhau, là màu các viên bi. Dòng thứ ba gồm số nguyên `k` và ký tự `b`
(1 ≤ k ≤ n + 1, `b` là một trong `X`, `D`, `T`, `V`): viên bi màu `b` được chèn vào để nó đứng ở vị trí thứ
`k` của dãy mới (k = n + 1 nghĩa là nối vào cuối dãy).

**Output:** tổng số viên bi Zuma ăn được.

Ví dụ: chèn `D` vào vị trí 4 được `TTXDDDXXXVVV`; ba viên `D` bị ăn, `X` nối với `XXX` thành 4 viên `X` và bị
ăn tiếp; còn lại `TTVVV`, chỗ nối `T`–`V` khác màu nên dừng. Tổng cộng 7 viên.
''',
         samples=1,
         starter=r'''
# Chèn viên bi vào vị trí k; tìm đoạn cùng màu chứa nó, nếu dài >= 3 thì xóa và cộng vào kết quả
# Lặp lại với đoạn cùng màu chứa chỗ nối cho tới khi không xóa được nữa
''',
         solution=r'''
def doan_cung_mau(day, i):
    """Trả về (l, r): đoạn liên tiếp cùng màu chứa vị trí i."""
    l = i
    while l > 0 and day[l - 1] == day[i]:
        l -= 1
    r = i
    while r < len(day) - 1 and day[r + 1] == day[i]:
        r += 1
    return l, r


n = int(input())
day = input().strip()
k, b = input().split()
k = int(k)
day = day[:k - 1] + b + day[k - 1:]      # viên bi mới đứng ở vị trí k (chỉ số k - 1)

an = 0
l, r = doan_cung_mau(day, k - 1)
while r - l + 1 >= 3:
    an += r - l + 1
    day = day[:l] + day[r + 1:]          # xóa đoạn bị ăn, hai phần nối nhau giữa l - 1 và l
    if l == 0 or l == len(day) or day[l - 1] != day[l]:
        break                            # chỗ nối ở mép dãy hoặc hai bên khác màu: dừng
    l, r = doan_cung_mau(day, l)
print(an)
''',
         hints=["Làm tay ví dụ: `TTXDDXXXVVV`, chèn `D` vào vị trí 4 → `TTX D DD XXXVVV`. Đoạn `DDD` bị ăn (3), `X` + `XXX` thành 4 viên bị ăn (4), còn `TTVVV`: tổng 7. Đoạn `VVV` có sẵn nên không bị ăn.",
                "Chỉ có **một chỗ** cần xét ở mỗi bước: đầu tiên là vị trí viên bi mới, sau đó là chỗ nối vừa tạo ra. Viết một hàm tìm đoạn cùng màu chứa một vị trí bằng cách loang sang trái và sang phải.",
                "Dùng vòng `while`: nếu đoạn dài ≥ 3 thì cộng độ dài, cắt bỏ bằng lát cắt `day[:l] + day[r + 1:]`; chỗ nối là giữa `l - 1` và `l`. Dừng khi chỗ nối nằm ở mép dãy hoặc hai viên hai bên khác màu."],
         explain=r'''
Sau mỗi lần ăn, chỉ chỗ nối mới có thể tạo ra đoạn mới, nên chương trình chỉ cần theo dõi một vị trí `l`.
Điều kiện `day[l - 1] != day[l]` rất quan trọng: nếu hai bên khác màu thì dù một bên có sẵn đoạn dài (như
`VVV` trong ví dụ) cũng không được ăn. Khi chèn vào sát một đoạn có sẵn cùng màu (ví dụ chèn `X` cạnh `XXX`)
thì cả 4 viên bị ăn. Hàm `doan_cung_mau` dùng hai vòng `while` loang sang hai phía, luôn dừng ở mép dãy.
Sách không nói rõ đoạn có sẵn có bị ăn không; ví dụ (đáp án 7, không tính `VVV`) cho thấy là không.
''',
         tests=[dict(stdin="11\nTTXDDXXXVVV\n4 D\n", stdout="7\n"),
                dict(stdin="3\nXDX\n2 D\n", stdout="0\n"),
                dict(stdin="2\nDD\n3 D\n", stdout="3\n"),
                dict(stdin="6\nXXDDXX\n3 D\n", stdout="7\n"),
                dict(stdin="6\nXXXDDT\n6 D\n", stdout="3\n"),
                dict(stdin="8\nXDDVVDXX\n4 V\n", stdout="9\n"),
                dict(stdin="11\nTTXDDXXXVVV\n12 V\n", stdout="4\n"),
                dict(stdin="1\nT\n1 V\n", stdout="0\n"),
                dict(stdin="4\nTDDT\n2 D\n", stdout="3\n"),
                dict(stdin="4\nVVTT\n3 T\n", stdout="3\n")]),

    dict(id="lr-242", num=242, part="IV", topic="loop", level=1, mode="stdin",
         title="Insert number",
         statement=r'''
Để Charles không đọc được suy nghĩ của mình, Erik chèn thêm các chữ số vào giữa những từ mình nghĩ. Hãy giải
mã: xóa hết các chữ số để chỉ còn lại chữ cái.

**Input:** một dòng là xâu `s` (không nhất thiết có nghĩa) gồm chữ cái thường và chữ số, độ dài không quá
10000, có ít nhất một chữ cái.

**Output:** xâu sau khi giải mã.
''',
         samples=1,
         starter=r'''
# Duyệt từng ký tự, chỉ giữ lại những ký tự không phải chữ số
''',
         solution=r'''
s = input()
kq = ""
for ch in s:
    if not ("0" <= ch <= "9"):     # bỏ qua chữ số
        kq += ch
print(kq)
''',
         hints=["`s14u021n999ny`: bỏ các chữ số 1, 4, 0, 2, 1, 9, 9, 9 thì còn `sunny`.",
                "Duyệt từng ký tự và ghép vào xâu kết quả những ký tự không phải chữ số (`\"0\" <= ch <= \"9\"` hoặc `ch.isdigit()`).",
                "Xâu không xóa tại chỗ được, nên tạo xâu mới. Cách gọn: `\"\".join(ch for ch in s if not ch.isdigit())`."],
         explain=r'''
Mỗi ký tự được xét đúng một lần nên chương trình chạy tức thì với xâu 10000 ký tự. Python không cho xóa ký tự
khỏi xâu tại chỗ; cách đúng là xây xâu mới chỉ chứa ký tự cần giữ. Trong C người ta thường dùng hai chỉ số
(một để đọc, một để ghi) trên cùng mảng ký tự. Lỗi hay gặp: dùng `s.replace` cho từng chữ số 0..9, đúng nhưng
dài dòng; hoặc gọi `s.remove(...)` (xâu không có phương thức này).
''',
         tests=[dict(stdin="s14u021n999ny\n", stdout="sunny\n"),
                dict(stdin="abc\n", stdout="abc\n"),
                dict(stdin="a1b2c3d4\n", stdout="abcd\n"),
                dict(stdin="9hello0\n", stdout="hello\n"),
                dict(stdin="x" + "1234567890" * 10 + "y\n", stdout="xy\n"),
                dict(stdin="a1" * 5000 + "\n", stdout="a" * 5000 + "\n")]),

    dict(id="lr-243", num=243, part="IV", topic="loop", level=1, mode="stdin",
         title="Trọng âm từ",
         statement=r'''
Người Andorxornot nói rất khó nghe vì họ nhấn mạnh các chữ cái theo cách riêng; những chữ được nhấn mạnh
được viết hoa. Hãy viết chương trình hiểu lời họ nói bằng cách xóa bỏ mọi chữ cái viết hoa.

**Input:** một dòng là xâu `s` (không nhất thiết có nghĩa) gồm chữ cái thường và chữ cái hoa, độ dài không quá
10000, có ít nhất một chữ cái thường.

**Output:** lời nói đúng sau khi xóa các chữ hoa.
''',
         samples=1,
         starter=r'''
# Duyệt từng ký tự, chỉ giữ lại chữ cái thường
''',
         solution=r'''
s = input()
kq = ""
for ch in s:
    if not ("A" <= ch <= "Z"):     # chữ hoa là trọng âm, bỏ đi
        kq += ch
print(kq)
''',
         hints=["`HhAappy`: bỏ các chữ hoa `H` và `A`, còn lại `happy`.",
                "Duyệt từng ký tự, chỉ ghép vào kết quả những ký tự không phải chữ hoa (`ch.isupper()` hoặc `\"A\" <= ch <= \"Z\"`).",
                "Đây là bài \"xóa\" chứ không phải đổi chữ hoa thành chữ thường: đừng dùng `lower()`."],
         explain=r'''
Chương trình giữ lại đúng những ký tự không phải chữ hoa, theo thứ tự ban đầu, nên kết quả là lời nói đã bỏ
trọng âm. Lỗi hay gặp là nhầm sang `s.lower()`: khi đó `HhAappy` thành `hhaappy`, sai. Có thể viết gọn
`"".join(ch for ch in s if not ch.isupper())`. So sánh với bài *Learn write* phía sau, nơi chữ hoa được giữ lại
nhưng đổi thành chữ thường.
''',
         tests=[dict(stdin="HhAappy\n", stdout="happy\n"),
                dict(stdin="hELLo\n", stdout="ho\n"),
                dict(stdin="abc\n", stdout="abc\n"),
                dict(stdin="XyZ\n", stdout="y\n"),
                dict(stdin="PpYTHONython\n", stdout="python\n"),
                dict(stdin="Hh" * 5000 + "\n", stdout="h" * 5000 + "\n")]),

    dict(id="lr-244", num=244, part="IV", topic="cond", level=1, mode="stdin",
         title="Long",
         statement=r'''
Tourist và I_love_Hoangyen chơi trò chơi: mỗi người nói ra một từ bất kỳ, ai nói từ có nhiều chữ cái hơn thì
thắng. Hãy viết chương trình in ra từ dài hơn.

**Input:** hai dòng, mỗi dòng là một từ (không nhất thiết có nghĩa) gồm chữ cái thường và hoa: từ `a` rồi từ
`b`. Độ dài hai từ khác nhau và không quá 10000.

**Output:** từ có độ dài lớn hơn.
''',
         samples=1,
         starter=r'''
# Đọc hai từ, so sánh độ dài của chúng và in từ dài hơn
''',
         solution=r'''
a = input().strip()
b = input().strip()
if len(a) > len(b):
    print(a)
else:
    print(b)
''',
         hints=["`long` có 4 chữ, `short` có 5 chữ nên in `short`.",
                "So sánh `len(a)` với `len(b)`, không so sánh trực tiếp `a > b`.",
                "`a > b` so sánh theo thứ tự từ điển (`\"long\" > \"short\"` là `False` vì `l` đứng trước `s`), không phải theo độ dài; với `\"zz\"` và `\"abc\"` nó cho kết quả sai."],
         explain=r'''
Đề bảo đảm hai độ dài khác nhau nên chỉ có hai trường hợp, một câu `if/else` là đủ. Lỗi hay gặp nhất là so
sánh xâu bằng `>`: Python so sánh xâu theo thứ tự từ điển, nên `"zz" > "abc"` dù `"zz"` ngắn hơn. Cách gọn:
`print(max(a, b, key=len))`.
''',
         tests=[dict(stdin="long\nshort\n", stdout="short\n"),
                dict(stdin="Tourist\nme\n", stdout="Tourist\n"),
                dict(stdin="zz\nabc\n", stdout="abc\n"),
                dict(stdin="Hoangyen\nCodeforces\n", stdout="Codeforces\n"),
                dict(stdin="abcdefghij\nabc\n", stdout="abcdefghij\n"),
                dict(stdin="x" * 10000 + "\n" + "y" * 9999 + "\n", stdout="x" * 10000 + "\n")]),

    dict(id="lr-245", num=245, part="IV", topic="io", level=1, mode="stdin",
         title="Learn write",
         statement=r'''
Người Andorxornot học viết để giao tiếp, nhưng chữ trên giấy của họ vẫn có trọng âm: chỗ nào nhấn mạnh thì họ
viết hoa. Hãy đổi mọi chữ cái viết hoa thành chữ thường.

**Input:** một dòng là xâu `s` (không nhất thiết có nghĩa) gồm chữ cái thường và chữ cái hoa, độ dài không quá 10000.

**Output:** xâu sau khi giải mã.
''',
         samples=1,
         starter=r'''
# Đổi mọi chữ hoa trong xâu thành chữ thường rồi in ra
''',
         solution=r'''
s = input()
print(s.lower())
''',
         hints=["`StriNg` đổi `S` và `N` thành chữ thường: `string`.",
                "Phương thức `lower()` trả về xâu mới với mọi chữ hoa đổi thành chữ thường.",
                "Nếu tự làm bằng vòng lặp: chữ hoa `ch` có chữ thường tương ứng là `chr(ord(ch) + 32)`, vì `ord(\"a\") - ord(\"A\")` bằng 32."],
         explain=r'''
`lower()` không sửa `s` mà trả về một xâu mới, nên phải in (hoặc gán) kết quả của nó; viết `s.lower()` một mình
trên một dòng rồi `print(s)` là lỗi hay gặp. Trong C phải duyệt từng ký tự và cộng 32 (hoặc dùng `tolower`)
cho các ký tự từ `'A'` đến `'Z'`.
''',
         tests=[dict(stdin="StriNg\n", stdout="string\n"),
                dict(stdin="HELLO\n", stdout="hello\n"),
                dict(stdin="abc\n", stdout="abc\n"),
                dict(stdin="aBcDeF\n", stdout="abcdef\n"),
                dict(stdin="PyThOn\n", stdout="python\n"),
                dict(stdin="AbC" * 3000 + "\n", stdout="abc" * 3000 + "\n")]),

    dict(id="lr-246", num=246, part="IV", topic="loop", level=1, mode="stdin",
         title="Compare",
         statement=r'''
Công ty Xtring giao cho bạn một công việc lương cao: cho hai xâu `a`, `b` và `N` câu hỏi, mỗi câu hỏi là một
vị trí `i`; hãy cho biết ký tự thứ `i` của hai xâu có giống nhau không (vị trí đánh số từ 1).

**Input:** dòng đầu gồm hai xâu `a` và `b` cách nhau một dấu cách, gồm chữ cái thường, độ dài không quá 10000.
Dòng thứ hai là số câu hỏi `N` (1 ≤ N ≤ 1000). `N` dòng tiếp theo, mỗi dòng là một số nguyên `i`
(1 ≤ i ≤ độ dài của xâu ngắn hơn).

**Output:** với mỗi câu hỏi, in `Yes` nếu ký tự thứ `i` của hai xâu giống nhau, ngược lại in `No`.
''',
         samples=1,
         starter=r'''
# Đọc a, b, N; với mỗi i, so sánh a[i - 1] và b[i - 1]
''',
         solution=r'''
a, b = input().split()
n = int(input())
for _ in range(n):
    i = int(input())
    if a[i - 1] == b[i - 1]:     # vị trí i (từ 1) ứng với chỉ số i - 1
        print("Yes")
    else:
        print("No")
''',
         hints=["`love` và `hate`: vị trí 1 là `l` và `h` (No), vị trí 4 là `e` và `e` (Yes), vị trí 2 là `o` và `a` (No).",
                "Đọc hai xâu trên cùng một dòng bằng `a, b = input().split()`, rồi trả lời từng câu hỏi trong vòng lặp.",
                "Vị trí trong đề đánh số từ 1 còn chỉ số Python từ 0: so sánh `a[i - 1]` với `b[i - 1]`."],
         explain=r'''
Mỗi câu hỏi chỉ cần một phép so sánh hai ký tự nên chương trình rất nhanh. Bẫy chính là lệch chỉ số: dùng
`a[i]` sẽ so sánh sai vị trí và có thể gây `IndexError` khi `i` bằng độ dài xâu. In đúng chữ hoa thường như
đề yêu cầu: `Yes`/`No`, không phải `YES`/`NO`.
''',
         tests=[dict(stdin="love hate\n3\n1\n4\n2\n", stdout="No\nYes\nNo\n"),
                dict(stdin="abc abd\n3\n1\n2\n3\n", stdout="Yes\nYes\nNo\n"),
                dict(stdin="a a\n1\n1\n", stdout="Yes\n"),
                dict(stdin="hello hi\n2\n1\n2\n", stdout="Yes\nNo\n"),
                dict(stdin="python pascal\n3\n1\n6\n2\n", stdout="Yes\nNo\nNo\n")]),

    dict(id="lr-247", num=247, part="IV", topic="list", level=1, mode="stdin",
         title="Swap",
         statement=r'''
Vua AUV cho quân lính xếp thành hàng, mỗi người cầm một chữ cái, tạo thành xâu `s`. Sau đó vua ra `N` lệnh,
mỗi lệnh đổi chỗ người lính thứ `i` và người lính thứ `j` (đánh số từ 1). Hỏi sau các lệnh, hàng lính tạo
thành xâu nào?

**Input:** dòng đầu là xâu `s` (gồm chữ cái, 1 ≤ |s| ≤ 1000). Dòng thứ hai là số lệnh `N` (0 ≤ N ≤ 1000).
`N` dòng tiếp theo, mỗi dòng gồm hai số nguyên `i`, `j` (1 ≤ i, j ≤ |s|): đổi chỗ ký tự thứ `i` và thứ `j`.

**Output:** xâu sau khi thực hiện mọi lệnh đổi chỗ.
''',
         samples=1,
         starter=r'''
# Đổi xâu thành list ký tự, thực hiện từng lệnh đổi chỗ, rồi nối lại thành xâu
''',
         solution=r'''
s = list(input().strip())        # xâu không sửa được, list thì được
n = int(input())
for _ in range(n):
    i, j = map(int, input().split())
    s[i - 1], s[j - 1] = s[j - 1], s[i - 1]
print("".join(s))
''',
         hints=["`opewr`: đổi chỗ 1 và 2 được `poewr`, đổi chỗ 3 và 4 được `power`.",
                "Xâu Python không cho gán `s[i] = ...`, nên đổi xâu thành list ký tự bằng `list(s)` trước khi đổi chỗ.",
                "Đổi chỗ trong Python: `s[i - 1], s[j - 1] = s[j - 1], s[i - 1]` (nhớ trừ 1 vì vị trí đánh số từ 1). Cuối cùng in `\"\".join(s)`."],
         explain=r'''
Chuyển xâu thành list là cách chuẩn khi cần sửa nhiều ký tự; mỗi lệnh đổi chỗ chỉ tốn một phép gán bộ đôi,
không cần biến tạm như trong C. Lệnh có `i = j` không làm thay đổi gì và vẫn đúng. Lỗi hay gặp: quên `- 1`,
hoặc in thẳng list (`['p', 'o', ...]`) thay vì nối lại bằng `"".join(s)`.
''',
         tests=[dict(stdin="opewr\n2\n1 2\n3 4\n", stdout="power\n"),
                dict(stdin="abc\n0\n", stdout="abc\n"),
                dict(stdin="abc\n1\n2 2\n", stdout="abc\n"),
                dict(stdin="hello\n2\n1 5\n1 5\n", stdout="hello\n"),
                dict(stdin="dlrow\n2\n1 5\n2 4\n", stdout="world\n"),
                dict(stdin="abcd\n3\n1 2\n2 3\n3 4\n", stdout="bcda\n")]),

    dict(id="lr-248", num=248, part="IV", topic="loop", level=1, mode="stdin",
         title="Count digit N",
         statement=r'''
Năm 3015, cư dân Sao Biển đánh giá độ quan trọng của một từ bằng số chữ `n` có trong từ đó. Hãy đếm số chữ
`n` trong một từ.

**Input:** một dòng là từ `s` gồm chữ cái thường (1 ≤ |s| ≤ 10000).

**Output:** số chữ `n` trong `s`.
''',
         samples=1,
         starter=r'''
# Duyệt từng ký tự của từ, đếm những ký tự bằng "n"
''',
         solution=r'''
s = input()
dem = 0
for ch in s:
    if ch == "n":
        dem += 1
print(dem)
''',
         hints=["`unbelievable` chỉ có một chữ `n` (u**n**believable) nên in 1.",
                "Mẫu đếm: khởi tạo `dem = 0`, duyệt từng ký tự, gặp `\"n\"` thì tăng `dem`.",
                "Python có sẵn `s.count(\"n\")`. Chú ý so sánh với xâu `\"n\"`, không phải biến `n`."],
         explain=r'''
Duyệt mỗi ký tự một lần và đếm, nên kết quả là số lần `n` xuất hiện. Lỗi hay gặp là viết `ch == n` (không có
dấu nháy): Python hiểu `n` là tên biến và báo `NameError`, hoặc so sánh với một biến khác nếu tình cờ có biến
tên `n`. Viết gọn `print(s.count("n"))`.
''',
         tests=[dict(stdin="unbelievable\n", stdout="1\n"),
                dict(stdin="banana\n", stdout="2\n"),
                dict(stdin="nnnn\n", stdout="4\n"),
                dict(stdin="hello\n", stdout="0\n"),
                dict(stdin="independence\n", stdout="3\n"),
                dict(stdin="an" * 5000 + "\n", stdout="5000\n")]),

    dict(id="lr-249", num=249, part="IV", topic="io", level=1, mode="stdin",
         title="BD",
         statement=r'''
Có một loại giấy kỳ lạ đổi chữ hoa thành chữ thường và chữ thường thành chữ hoa. Cho xâu `s` và hai vị trí
`i`, `j`; hãy cho biết từ mới thu được nếu đổi kiểu chữ (hoa ↔ thường) của các ký tự từ vị trí `i` đến vị
trí `j` (đánh số từ 1, tính cả hai đầu). Ký tự không phải chữ cái giữ nguyên.

**Input:** dòng đầu là xâu `s` (1 ≤ |s| ≤ 10000). Dòng thứ hai gồm hai số nguyên `i`, `j` (1 ≤ i ≤ j ≤ |s|).

**Output:** xâu sau khi biến đổi.
''',
         samples=1,
         starter=r'''
# Cắt xâu thành ba phần: trước i, từ i đến j, sau j; đổi kiểu chữ phần giữa rồi ghép lại
''',
         solution=r'''
s = input()
i, j = map(int, input().split())
giua = s[i - 1:j].swapcase()         # ký tự thứ i..j ứng với chỉ số i - 1 .. j - 1
print(s[:i - 1] + giua + s[j:])
''',
         hints=["`Smiles`, vị trí 1 đến 3: `S` → `s`, `m` → `M`, `i` → `I`, phần còn lại giữ nguyên: `sMIles`.",
                "Tách xâu thành ba lát cắt: `s[:i - 1]`, `s[i - 1:j]`, `s[j:]`. Chỉ biến đổi lát giữa.",
                "`swapcase()` đổi hoa ↔ thường cho mọi chữ cái và giữ nguyên ký tự khác. Nếu tự làm: chữ thường dùng `upper()`, chữ hoa dùng `lower()`."],
         explain=r'''
Lát cắt `s[i - 1:j]` lấy đúng các ký tự từ vị trí i đến j (đánh số từ 1) vì đầu cuối của lát cắt không được
tính. Ghép ba phần lại cho xâu mới; xâu gốc không bị sửa. Lỗi hay gặp: viết `s[i:j]` hoặc `s[i - 1:j - 1]`
làm lệch một ký tự. Cách làm kiểu C: duyệt chỉ số từ `i - 1` tới `j - 1`, ký tự nào là chữ thường thì đổi
thành hoa và ngược lại.
''',
         tests=[dict(stdin="Smiles\n1 3\n", stdout="sMIles\n"),
                dict(stdin="abc\n1 3\n", stdout="ABC\n"),
                dict(stdin="Hello World\n7 11\n", stdout="Hello wORLD\n"),
                dict(stdin="a\n1 1\n", stdout="A\n"),
                dict(stdin="Python3\n5 7\n", stdout="PythON3\n"),
                dict(stdin="MiXeD\n2 4\n", stdout="MIxED\n")]),
]
