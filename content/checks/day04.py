SECTIONS = [
    dict(h="Vòng lặp for và các thuật ngữ", gen=[], ask=[
        dict(id="d04-t1-01", topic="loop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
for ch in "Hi!":
    print(ch, end="-")
''',
             options=["H-i-!-", "Hi!-", "H-i-!", "H\ni\n!"], answer=0, verify="stdout",
             explain=r'''Chuỗi là dãy nên `ch` lần lượt là `H`, `i`, `!` và thân chạy 3 lần. Mỗi lần in một ký tự kèm `end="-"`, kể cả lần cuối, nên chuỗi kết thúc bằng dấu gạch.'''),
        dict(id="d04-t1-02", topic="loop", type="concept", level=1,
             q="Trong vòng lặp `for ten in ds_lop:` với thân `print(\"Chào\", ten)`, `ds_lop` được gọi là gì?",
             options=["Dãy để lặp", "Biến vòng lặp", "Thân vòng lặp", "Biến tích luỹ"], answer=0,
             explain=r'''`ds_lop` là dãy cung cấp các phần tử; `ten` là biến vòng lặp, lần lượt được gán từng phần tử; `print("Chào", ten)` là thân vòng lặp.'''),
        dict(id="d04-t1-03", topic="loop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
diem = [7, 9, 4]
for d in diem:
    print(d * 2)
print("hết")
''',
             options=["14\n18\n8\nhết", "14\nhết\n18\nhết\n8\nhết", "14 18 8\nhết", "[14, 18, 8]\nhết"],
             answer=0, verify="stdout",
             explain=r'''Thân vòng lặp chỉ gồm lệnh thụt lề `print(d * 2)`, chạy 3 lần, mỗi lần một dòng. `print("hết")` không thụt lề nên nằm ngoài vòng lặp và chạy một lần ở cuối.'''),
        dict(id="d04-t1-04", topic="loop", type="concept", level=2,
             q="Với vòng lặp `for c in \"loop\":`, thân vòng lặp chạy bao nhiêu lần và phép kiểm tra \"còn phần tử?\" diễn ra bao nhiêu lần?",
             options=["Thân 4 lần, kiểm tra 5 lần", "Thân 4 lần, kiểm tra 4 lần",
                      "Thân 5 lần, kiểm tra 5 lần", "Thân 1 lần, kiểm tra 1 lần"],
             answer=0,
             explain=r'''Chuỗi `"loop"` có 4 ký tự nên thân chạy 4 lần. Phép kiểm tra diễn ra `n + 1` lần: 4 lần trả lời "còn" và một lần cuối trả lời "hết" để thoát.'''),
        dict(id="d04-t1-05", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
for x in [3, 8, 5]:
    y = x + 1
print(x, y)
''',
             options=["5 6", "3 4", "8 9", "Lỗi NameError"], answer=0, verify="stdout",
             explain=r'''Biến vòng lặp được gán lần lượt 3, 8, 5; sau vòng lặp nó vẫn tồn tại và giữ phần tử **cuối** là 5, còn `y` giữ giá trị gán ở lượt cuối. Chọn `8 9` là nhầm với giá trị lớn nhất.'''),
        dict(id="d04-t1-06", topic="loop", type="concept", level=1,
             q="Vòng lặp `for d in [8, 6, 9]:` được thực thi theo trình tự nào?",
             options=["Gán `d = 8` rồi chạy thân; gán `d = 6` rồi chạy thân; gán `d = 9` rồi chạy thân",
                      "Chạy thân đúng một lần với `d = [8, 6, 9]`",
                      "Gán lần lượt cả ba giá trị cho `d` rồi mới chạy thân một lần",
                      "Chạy thân 3 lần, lần nào `d` cũng bằng 8"],
             answer=0,
             explain=r'''Mỗi lượt lặp gồm hai việc: gán phần tử kế tiếp cho biến vòng lặp, rồi chạy toàn bộ thân. Cứ thế cho tới phần tử cuối.'''),
    ]),
    dict(h="Mẫu tích luỹ (accumulator pattern)", gen=[], ask=[
        dict(id="d04-t2-01", topic="loop", type="concept", level=1,
             q="Trong đoạn code sau, dòng nào là bước **cập nhật** của mẫu tích luỹ?",
             code=r'''
tong = 0             # (1)
for x in [3, 5]:     # (2)
    tong = tong + x  # (3)
print(tong)          # (4)
''',
             options=["(3)", "(1)", "(2)", "(4)"], answer=0,
             explain=r'''Mẫu tích luỹ có ba bước: khởi tạo ở ngoài (1), **cập nhật ở trong** thân vòng lặp (3), dùng kết quả ở sau (4). Dòng (2) chỉ là phần đầu của vòng lặp.'''),
        dict(id="d04-t2-02", topic="loop", type="output", level=1,
             q="Đoạn code muốn tính tích các phần tử. Nó in ra gì?",
             code=r'''
nums = [2, 3, 5]
tich = 0
for x in nums:
    tich = tich * x
print(tich)
''',
             options=["0", "30", "10", "1"], answer=0, verify="stdout",
             explain=r'''Bắt đầu từ 0 thì nhân với gì cũng vẫn là 0. Tính tích phải khởi tạo `tich = 1` mới ra 30; chọn 10 là nhầm sang phép cộng.'''),
        dict(id="d04-t2-03", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
diem = [8, 4, 6, 3]
tong = 0
dem = 0
for d in diem:
    if d >= 5:
        tong = tong + d
        dem += 1
print(tong, dem)
''',
             options=["14 2", "21 4", "14 4", "2 14"], answer=0, verify="stdout",
             explain=r'''Hai biến tích luỹ cùng được cập nhật trong `if`, nên chỉ tính các điểm 8 và 6: tổng 14, đếm 2. Chọn `21 4` là bỏ qua điều kiện `d >= 5`.'''),
        dict(id="d04-t2-04", topic="loop", type="concept", level=2,
             q="Muốn tìm số **nhỏ nhất** của list `nums` gồm toàn số dương, vì sao khởi tạo `nho = 0` là sai?",
             options=["Không số dương nào nhỏ hơn 0 nên `nho` giữ nguyên 0, mà 0 không phải phần tử của list",
                      "Vì phải khởi tạo `nho = 1` mới đúng",
                      "Vì Python không cho so sánh một số với 0",
                      "Vì biến tích luỹ phải khởi tạo bên trong vòng lặp"],
             answer=0,
             explain=r'''Điều kiện `x < nho` không bao giờ đúng nên kết quả luôn là 0. Khởi tạo bằng phần tử đầu tiên `nho = nums[0]` thì giá trị ban đầu chắc chắn thuộc list; `nho = 1` vẫn sai khi mọi số đều lớn hơn 1.'''),
        dict(id="d04-t2-05", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
ds = [5, -3, 8, -1]
duong = []
for x in ds:
    if x > 0:
        duong.append(x * 10)
print(duong)
''',
             options=["[50, 80]", "[5, 8]", "[50, -30, 80, -10]", "[80]"], answer=0, verify="stdout",
             explain=r'''Biến tích luỹ ở đây là list, bắt đầu từ `[]`. Chỉ các số dương được thêm vào, và thứ được thêm là `x * 10` chứ không phải `x`.'''),
        dict(id="d04-t2-06", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
tong = 0
for x in [2, 4, 6]:
    tong = tong + x
    print(tong)
''',
             options=["2\n6\n12", "12", "2\n4\n6", "12\n12\n12"], answer=0, verify="stdout",
             explain=r'''`print` nằm **trong** thân nên in giá trị tích luỹ sau mỗi lượt: 2, 6, 12. Muốn chỉ in kết quả cuối thì `print` phải đặt sau vòng lặp.'''),
    ]),
    dict(h="Từ giả mã đến code: làm dần từng bước", gen=[], ask=[
        dict(id="d04-t3-01", topic="loop", type="concept", level=1,
             q="Giả mã có 3 bước: (1) đếm số phần tử chẵn, (2) lấy số phần tử, (3) trả về tỉ lệ. Bạn chưa nghĩ ra cách viết bước (1). Theo slide, nên làm gì tiếp?",
             options=["Viết ngay bước (2) và (3), đặt tạm `chan = 0  # TODO` cho bước (1) rồi quay lại sau",
                      "Xoá bước (1) khỏi giả mã",
                      "Dừng lại, không viết gì cho tới khi nghĩ ra toàn bộ hàm",
                      "Viết bước (3) trước rồi xoá hết giả mã"],
             answer=0,
             explain=r'''Bước 2 của cách làm dần là viết ngay phần đã chắc, phần chưa rõ thì đặt giá trị tạm và đánh dấu `TODO`; bước 3 mới quay lại hoàn thiện từng `TODO`.'''),
        dict(id="d04-t3-02", topic="loop", type="concept", level=1,
             q="Trong cách làm dần của slide, mỗi dòng giả mã được viết dưới dạng gì?",
             options=["Một dòng chú thích `#`, mỗi dòng mô tả một việc",
                      "Một lệnh `print` mô tả việc cần làm",
                      "Một lệnh `return` cho mỗi bước",
                      "Một hàm riêng cho mỗi dòng"],
             answer=0,
             explain=r'''Giả mã được viết bằng chú thích ngay trong thân hàm, ví dụ `# 2. Gán den bằng số lượng phần tử của lst`. Chú thích không chạy nên hàm vẫn chạy được trong lúc viết dở.'''),
        dict(id="d04-t3-03", topic="loop", type="output", level=2,
             q="Hàm đang được viết dở theo giả mã. Đoạn code sau in ra gì?",
             code=r'''
def dem_chan(lst):
    # 1. Khởi tạo biến đếm
    dem = 0
    # 2. Duyệt lst, gặp số chẵn thì tăng dem
    # TODO: chưa viết
    return dem

print(dem_chan([2, 4, 5]))
''',
             options=["0", "2", "None", "Lỗi SyntaxError"], answer=0, verify="stdout",
             explain=r'''Các dòng `#` chỉ là chú thích nên hàm vẫn chạy, nhưng chưa có vòng lặp nào tăng `dem`: hàm trả về giá trị tạm 0. Đó là lý do phải quay lại hoàn thiện từng `TODO`.'''),
        dict(id="d04-t3-04", topic="loop", type="bug", level=2,
             q="Dòng code nào **không** làm đúng việc mà dòng giả mã phía trên nó mô tả?",
             code=r'''
def tong_binh_phuong(lst):
    # 1. Khởi tạo tổng bằng 0
    tong = 0
    # 2. Với mỗi x trong lst, cộng x * x vào tổng
    for x in lst:
        tong = tong + x * 2
    # 3. Trả về tổng
    return tong
''',
             options=["`tong = tong + x * 2`, phải là `x * x`",
                      "`tong = 0`, phải là `tong = 1`",
                      "`return tong`, phải đặt trong vòng lặp",
                      "`for x in lst:`, phải là `for x in tong:`"],
             answer=0,
             explain=r'''Giả mã nói cộng `x * x` (bình phương) nhưng code cộng `x * 2` (gấp đôi). Đối chiếu từng dòng code với dòng giả mã của nó là cách nhanh nhất để bắt lỗi kiểu này; tổng thì khởi tạo bằng 0 là đúng.'''),
        dict(id="d04-t3-05", topic="loop", type="concept", level=2,
             q="Hàm `avg(lst)` của slide gồm: (1) `num` là tổng các phần tử, (2) `den = len(lst)`, (3) `return num / den`. Docstring ghi điều kiện `lst` không rỗng. Nếu vẫn gọi `avg([])` thì sao?",
             options=["Bước (3) lỗi vì chia cho `den = 0`",
                      "Bước (1) lỗi vì không lặp được trên list rỗng",
                      "Bước (2) lỗi vì `len([])` không tính được",
                      "Không lỗi; hàm trả về 0"],
             answer=0,
             explain=r'''Lặp trên list rỗng chỉ là thân chạy 0 lần (`num` vẫn 0), và `len([])` là 0. Lỗi xảy ra ở phép chia `0 / 0`, đó là lý do đặc tả nêu điều kiện list không rỗng.'''),
        dict(id="d04-t3-06", topic="loop", type="output", level=1,
             q="Bạn vừa viết xong bước 1 và in thử để kiểm tra trước khi viết tiếp. Đoạn code sau in ra gì?",
             code=r'''
lst = [4, 1, 6]
# 1. Gán num bằng tổng các phần tử của lst
num = 0
for x in lst:
    num = num + x
print("num =", num)
# 2. TODO: gán den bằng số phần tử
''',
             options=["num = 11", "num = 6", "num = 0", "num = 4\nnum = 5\nnum = 11"], answer=0, verify="stdout",
             explain=r'''`print` nằm sau vòng lặp nên chỉ in một lần, khi tổng đã đủ: 4 + 1 + 6 = 11. Kiểm tra xong bước này rồi mới viết bước 2 là đúng tinh thần làm dần từng bước.'''),
    ]),
    dict(h="range: dãy số để lặp đếm", gen=["loop.gen_tong_range", "loop.gen_chuoi_tich_luy"], ask=[
        dict(id="d04-t4-01", topic="loop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
r = range(2, 11, 3)
print(list(r), len(r))
''',
             options=["[2, 5, 8] 3", "[2, 5, 8, 11] 4", "[2, 5, 8] 9", "[3, 6, 9] 3"], answer=0, verify="stdout",
             explain=r'''Bắt đầu từ 2, mỗi bước cộng 3: 2, 5, 8; số kế tiếp là 11 nhưng biên phải không nằm trong dãy. `len(r)` là số phần tử (3), không phải `11 - 2`.'''),
        dict(id="d04-t4-02", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = ""
for i in range(5, 1, -1):
    s = s + str(i)
print(s)
''',
             options=["5432", "54321", "4321", "2345"], answer=0, verify="stdout",
             explain=r'''Bước `-1` đếm lùi từ 5 và dừng **trước** biên 1, nên `i` là 5, 4, 3, 2. Chọn `54321` là tính cả biên phải.'''),
        dict(id="d04-t4-03", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(range(1, 4), list(range(1, 4)))
''',
             options=["range(1, 4) [1, 2, 3]", "[1, 2, 3] [1, 2, 3]", "range(1, 4) [1, 2, 3, 4]", "1 2 3 [1, 2, 3]"],
             answer=0, verify="stdout",
             explain=r'''In thẳng một `range` chỉ hiện dạng `range(1, 4)`, chưa liệt kê các số. Chuyển sang list mới thấy dãy 1, 2, 3 (không gồm 4).'''),
        dict(id="d04-t4-04", topic="loop", type="concept", level=2,
             q="Muốn biến vòng lặp `i` lần lượt là 10, 8, 6, 4, 2, viết thế nào?",
             options=["`range(10, 1, -2)`", "`range(10, 2, -2)`", "`range(2, 10, 2)`", "`range(10, 0, 2)`"], answer=0,
             explain=r'''Đếm lùi cần bước âm, và biên phải phải vượt qua 2 vì không nằm trong dãy. `range(10, 2, -2)` dừng ở 4; `range(2, 10, 2)` đếm xuôi; `range(10, 0, 2)` rỗng.'''),
        dict(id="d04-t4-05", topic="loop", type="concept", level=1,
             q="Lệnh nào gây lỗi `TypeError`?",
             options=["`for i in 5:`", "`for i in range(5):`", '`for ch in "5":`', "`for x in [5]:`"], answer=0,
             explain=r'''Số nguyên **không phải dãy** nên không lặp qua được. Chuỗi `"5"` và list `[5]` là dãy một phần tử, còn `range(5)` là dãy 0 đến 4.'''),
        dict(id="d04-t4-06", topic="loop", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
dem = 0
for i in range(2, 20, 5):
    dem += 1
print(dem, i)
''',
             options=["4 17", "3 12", "4 20", "5 22"], answer=0, verify="stdout",
             explain=r'''Dãy là 2, 7, 12, 17; số kế tiếp 22 đã vượt biên 20. Vậy thân chạy 4 lần và sau vòng lặp `i` giữ phần tử cuối là 17, không phải biên 20.'''),
    ]),
    dict(h="return bên trong vòng lặp", gen=["loop.gen_return_trong_vong"], ask=[
        dict(id="d04-t5-01", topic="loop", type="concept", level=1,
             q="Khi một lệnh `return` nằm trong thân vòng lặp được thực thi, điều gì xảy ra?",
             options=["Hàm kết thúc ngay, các lượt lặp còn lại không chạy nữa",
                      "Chỉ bỏ qua lượt hiện tại, vòng lặp tiếp tục với phần tử sau",
                      "Vòng lặp chạy hết rồi hàm mới trả về",
                      "Python báo lỗi vì không được `return` trong vòng lặp"],
             answer=0,
             explain=r'''`return` kết thúc **cả hàm** ngay lập tức, kể cả khi vòng lặp chưa chạy hết. Vì vậy mức thụt lề của `return` quyết định hàm đúng hay sai.'''),
        dict(id="d04-t5-02", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def tim_am(lst):
    for x in lst:
        if x < 0:
            return x
    return 0

print(tim_am([3, -2, 5, -7]), tim_am([1, 2]))
''',
             options=["-2 0", "-7 0", "0 0", "-2 None"], answer=0, verify="stdout",
             explain=r'''Gặp số âm **đầu tiên** (-2) là `return` ngay, không xét tới -7. Với `[1, 2]` vòng lặp chạy hết mà không thấy số âm nên tới `return 0` sau vòng lặp.'''),
        dict(id="d04-t5-03", topic="loop", type="output", level=2,
             q="Dòng `return False` bị thụt lề sai. Đoạn code sau in ra gì?",
             code=r'''
def co_so_chan(lst):
    for x in lst:
        if x % 2 == 0:
            return True
        return False

print(co_so_chan([3, 4]), co_so_chan([4, 3]))
''',
             options=["False True", "True True", "False False", "True False"], answer=0, verify="stdout",
             explain=r'''`return False` nằm trong thân vòng lặp nên hàm luôn kết thúc ở lượt đầu, chỉ xét phần tử đầu tiên. `[3, 4]` có số chẵn nhưng phần tử đầu là 3 nên bị trả về `False`.'''),
        dict(id="d04-t5-04", topic="loop", type="concept", level=2,
             q="Với hàm **viết đúng** sau, gọi `co_so_chan([1, 3, 5, 6])` thì dòng `if x % 2 == 0:` chạy bao nhiêu lần?",
             code=r'''
def co_so_chan(lst):
    for x in lst:
        if x % 2 == 0:
            return True
    return False
''',
             options=["4", "1", "3", "5"], answer=0,
             check=r'''
dem = 0
def co_so_chan(lst):
    global dem
    for x in lst:
        dem += 1
        if x % 2 == 0:
            return True
    return False
co_so_chan([1, 3, 5, 6])
print(dem)
''',
             explain=r'''Ba số lẻ đầu làm điều kiện sai nên vòng lặp đi tiếp; tới số 6 (lần kiểm tra thứ 4) thì `return True` và dừng. Chọn 1 là nhầm với bản sai có `return False` trong vòng lặp.'''),
        dict(id="d04-t5-05", topic="loop", type="bug", level=2,
             q="Hàm `tat_ca_duong(lst)` cần trả về `True` khi **mọi** phần tử đều dương. Lỗi nằm ở đâu?",
             code=r'''
def tat_ca_duong(lst):
    for x in lst:
        if x <= 0:
            return False
        else:
            return True
''',
             options=["`return True` nằm trong vòng lặp nên hàm chỉ xét phần tử đầu; phải bỏ `else` và đặt `return True` sau vòng lặp",
                      "Điều kiện phải là `x < 0`",
                      "Phải dùng `print` thay cho `return`",
                      "Phải khởi tạo `lst = []` trước vòng lặp"],
             answer=0,
             explain=r'''Cả hai nhánh đều `return` ở lượt đầu, nên `tat_ca_duong([1, -5])` trả về `True`. Chỉ sau khi vòng lặp chạy hết mà không gặp số nào `<= 0` mới kết luận được `True`.'''),
        dict(id="d04-t5-06", topic="loop", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def tong_den_am(lst):
    s = 0
    for x in lst:
        if x < 0:
            return s
        s += x
    return s

print(tong_den_am([4, 5, -1, 10]), tong_den_am([2, 3]))
''',
             options=["9 5", "18 5", "8 5", "9 None"], answer=0, verify="stdout",
             explain=r'''Hàm cộng dồn cho tới khi gặp số âm thì `return` ngay: 4 + 5 = 9, số 10 không được cộng. Với `[2, 3]` không có số âm nên chạy hết vòng lặp rồi trả về 5 ở `return` cuối.'''),
    ]),
]
