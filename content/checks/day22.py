SECTIONS = [
    dict(h="Vì sao cần while", gen=[], ask=[
        dict(id="d22-t1-01", topic="while", type="concept", level=1,
             q="Khi nào nên dùng vòng lặp `while` thay vì `for`?",
             options=["Khi không biết trước số lần lặp, ví dụ cho đoán tới khi đúng",
                      "Khi cần duyệt từng phần tử của một list có sẵn",
                      "Khi cần lặp đúng 10 lần",
                      "Khi muốn vòng lặp chạy nhanh hơn"],
             answer=0,
             explain=r'''`for` hợp khi đã biết trước dãy cần duyệt (một list, một `range`). Khi việc lặp phụ thuộc vào điều xảy ra trong lúc chạy, như người chơi đoán đúng lúc nào, thì dùng `while`.'''),
        dict(id="d22-t1-02", topic="while", type="concept", level=1,
             q="Trong vòng lặp `while x > 0:`, biểu thức `x > 0` được gọi là gì?",
             options=["Điều kiện lặp (loop condition, còn gọi là guard)",
                      "Thân vòng lặp (loop body)",
                      "Biến cờ (flag)",
                      "Biến tích luỹ"],
             answer=0,
             explain=r'''Biểu thức ngay sau `while` là điều kiện lặp, được kiểm tra trước mỗi lượt. Thân vòng lặp là các câu lệnh thụt lề bên dưới.'''),
        dict(id="d22-t1-03", topic="while", type="output", level=1,
             q="Người chơi lần lượt nhập 3, 9, 7 (mỗi số một dòng). Đoạn code sau in ra gì?",
             code=r'''
bi_mat = 7
doan = int(input())
while doan != bi_mat:
    print("Sai")
    doan = int(input())
print("Đúng")
''',
             stdin="3\n9\n7\n",
             options=["Sai\nSai\nĐúng", "Sai\nSai\nSai\nĐúng", "Sai\nĐúng", "Đúng"], answer=0, verify="stdout",
             explain=r'''Hai lần đoán đầu khác 7 nên in `Sai` hai lần; lần thứ ba nhập 7 thì điều kiện `doan != bi_mat` sai, vòng lặp dừng và in `Đúng`. Lần đoán đúng không in `Sai`.'''),
        dict(id="d22-t1-04", topic="while", type="output", level=2,
             q="Dữ liệu nhập lần lượt là 4, 2, 0, 5 (mỗi số một dòng). Đoạn code sau in ra gì?",
             code=r'''
con_choi = True
lan = 0
while con_choi:
    lan += 1
    x = int(input())
    if x == 0:
        con_choi = False
print(lan)
''',
             stdin="4\n2\n0\n5\n",
             options=["3", "2", "4", "1"], answer=0, verify="stdout",
             explain=r'''`lan` tăng trước khi đọc số, nên lượt đọc được 0 cũng được đếm: 3 lượt. Sau đó `con_choi` thành `False`, vòng lặp dừng và số 5 không bao giờ được đọc.'''),
        dict(id="d22-t1-05", topic="while", type="concept", level=2,
             q="Trò đoán số viết bằng `for i in range(5)` khác gì bản dùng `while` trong slide?",
             options=["Bản `for` chỉ cho đoán tối đa 5 lượt; bản `while` cho đoán tới khi đúng",
                      "Bản `for` cho đoán không giới hạn số lượt",
                      "Bản `while` chỉ cho đoán đúng một lượt",
                      "Hai bản hoạt động giống hệt nhau"],
             answer=0,
             explain=r'''`range(5)` cố định số lượt từ trước, và còn phải thêm biến cờ để bỏ qua các lượt thừa sau khi đoán đúng. Chỉ đoán một lượt là bản dùng `if`.'''),
        dict(id="d22-t1-06", topic="while", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
n = 1
while n < 20:
    n = n * 3
print(n)
''',
             options=["27", "9", "20", "81"], answer=0, verify="stdout",
             explain=r'''`n` lần lượt là 1, 3, 9, 27. Khi `n = 27` thì `n < 20` sai nên dừng. Chọn 9 là nghĩ vòng lặp dừng ở giá trị cuối cùng còn nhỏ hơn 20.'''),
    ]),
    dict(h="Luồng thực thi và vòng lặp vô hạn", gen=["while.gen_dem_luot", "while.gen_tru_dan"], ask=[
        dict(id="d22-t2-01", topic="while", type="concept", level=1,
             q="Điều kiện lặp của `while` được kiểm tra vào lúc nào?",
             options=["Trước mỗi lượt, kể cả lượt đầu tiên",
                      "Sau mỗi lượt, nên thân luôn chạy ít nhất một lần",
                      "Chỉ một lần, trước lượt đầu tiên",
                      "Liên tục trong lúc chạy thân; điều kiện vừa sai là dừng ngay"],
             answer=0,
             explain=r'''Python kiểm tra điều kiện, nếu đúng thì chạy **hết** thân rồi quay lại kiểm tra. Vì kiểm tra trước nên thân có thể chạy 0 lần; và điều kiện không được kiểm tra giữa thân.'''),
        dict(id="d22-t2-02", topic="while", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
i = 0
while i < 3:
    i += 1
    print(i)
''',
             options=["1\n2\n3", "0\n1\n2", "1\n2", "1\n2\n3\n4"], answer=0, verify="stdout",
             explain=r'''`i` tăng trước khi in nên các số in ra là 1, 2, 3. Khi `i` vừa thành 3, lệnh `print` vẫn chạy vì điều kiện chỉ được kiểm tra lại ở đầu lượt sau.'''),
        dict(id="d22-t2-03", topic="while", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = 17
b = 5
q = 0
while a >= b:
    a = a - b
    q += 1
print(q, a)
''',
             options=["3 2", "4 -3", "3 7", "2 7"], answer=0, verify="stdout",
             explain=r'''`a` lần lượt là 17, 12, 7, 2; khi `a = 2` thì `2 >= 5` sai nên dừng sau 3 lượt. Đây là phép chia lấy nguyên và lấy dư bằng phép trừ: 17 = 3 × 5 + 2.'''),
        dict(id="d22-t2-04", topic="while", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
n = 10
while n != 0:
    n = n - 3
print("xong")
''',
             options=["Lặp vô hạn: `n` đi qua 10, 7, 4, 1, -2, … và không bao giờ bằng 0",
                      "In `xong` sau 4 lượt lặp",
                      "In `xong` ngay vì điều kiện sai từ đầu",
                      "Lỗi khi `n` trở thành số âm"],
             answer=0,
             explain=r'''Mỗi lượt trừ 3 nên `n` nhảy qua số 0 mà không dừng ở đó; điều kiện `n != 0` mãi đúng. Dùng `while n > 0:` thì vòng lặp dừng khi `n` vừa âm.'''),
        dict(id="d22-t2-05", topic="while", type="concept", level=1,
             q="Theo slide, mục tiêu khi thiết kế một vòng lặp `while` là gì?",
             options=["Mỗi lượt lặp phải đưa điều kiện lặp tiến dần về `False`",
                      "Điều kiện lặp phải luôn đúng",
                      "Thân vòng lặp phải có ít nhất một lệnh `print`",
                      "Điều kiện lặp chỉ được chứa biến cờ"],
             answer=0,
             explain=r'''Nếu không lượt nào làm điều kiện tiến về `False` (ví dụ quên cập nhật biến trong điều kiện) thì vòng lặp chạy mãi. Điều kiện luôn đúng chính là vòng lặp vô hạn.'''),
        dict(id="d22-t2-06", topic="while", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 1
y = 20
while x < y:
    x = x * 2
    y = y - 3
print(x, y)
''',
             options=["16 8", "8 11", "16 11", "32 5"], answer=0, verify="stdout",
             explain=r'''Cặp `(x, y)` đi qua (1, 20) → (2, 17) → (4, 14) → (8, 11) → (16, 8); tới đây `16 < 8` sai nên dừng. Chọn `16 11` là quên rằng cả hai lệnh trong thân đều chạy ở lượt cuối.'''),
    ]),
    dict(h="Bốn câu hỏi thiết kế vòng lặp", gen=[], ask=[
        dict(id="d22-t3-01", topic="while", type="concept", level=1,
             q="Câu hỏi **Q1. Bắt đầu đúng chưa?** kiểm tra điều gì?",
             options=["Các biến được khởi tạo đúng giá trị trước khi vào vòng lặp",
                      "Mỗi lượt lặp có tiến tới điều kiện dừng không",
                      "Khi vòng lặp dừng thì mục tiêu đã đạt chưa",
                      "Quan hệ giữa các biến có được giữ đúng sau mỗi lượt không"],
             answer=0,
             explain=r'''Q1 lo việc khởi tạo, ví dụ `lst = []` và `x = start` trong `syr`. Ba phương án còn lại lần lượt là Q3, Q4 và Q2.'''),
        dict(id="d22-t3-02", topic="while", type="concept", level=2,
             q="Trong hàm `syr`, lệnh `lst.append(x)` đặt **sau** vòng lặp trả lời cho câu hỏi thiết kế nào?",
             options=["Q4. Dừng đúng chưa?", "Q1. Bắt đầu đúng chưa?",
                      "Q2. Có giữ đúng quan hệ giữa các biến không?", "Q3. Có tiến bộ không?"],
             answer=0,
             explain=r'''Vòng lặp dừng khi `x == 1` mà chưa kịp thêm số 1. Lệnh sau vòng lặp thêm nốt số 1 để khi dừng, `lst` đúng là cả dãy: mục tiêu đã đạt.'''),
        dict(id="d22-t3-03", topic="while", type="bug", level=2,
             q="Hàm muốn trả về dãy chia đôi **kết thúc bằng 1**, ví dụ 8, 4, 2, 1. Đoạn code in ra gì?",
             code=r'''
def chia_doi(x):
    lst = []
    while x != 1:
        lst.append(x)
        x = x // 2
    return lst

print(chia_doi(8))
''',
             options=["[8, 4, 2]", "[8, 4, 2, 1]", "[4, 2, 1]", "[8, 4, 2, 1, 0]"], answer=0, verify="stdout",
             explain=r'''Khi `x` thành 1 thì điều kiện sai, vòng lặp dừng trước khi số 1 được thêm. Hàm vi phạm Q4; cần thêm `lst.append(x)` sau vòng lặp như hàm `syr`.'''),
        dict(id="d22-t3-04", topic="while", type="output", level=2,
             q="Đoạn code muốn tính tổng **cả** list. Nó in ra gì?",
             code=r'''
ds = [4, 7, 1, 9]
i = 1
tong = 0
while i < len(ds):
    tong += ds[i]
    i += 1
print(tong)
''',
             options=["17", "21", "12", "Lỗi IndexError"], answer=0, verify="stdout",
             explain=r'''`i` bắt đầu từ 1 nên `ds[0] = 4` bị bỏ qua: `7 + 1 + 9 = 17`. Lỗi nằm ở Q1 (khởi tạo); điều kiện `i < len(ds)` vẫn đúng nên không có `IndexError`.'''),
        dict(id="d22-t3-05", topic="while", type="concept", level=3,
             q="Quan hệ nào luôn đúng ở **đầu** mỗi lượt lặp (loop invariant) của đoạn code sau?",
             code=r'''
tong = 0
i = 0
while i < len(ds):
    tong += ds[i]
    i += 1
''',
             options=["`tong` bằng tổng các phần tử `ds[0]`, …, `ds[i-1]`",
                      "`tong` bằng tổng của cả list `ds`",
                      "`i` bằng `len(ds)`",
                      "`tong` bằng `ds[i]`"],
             answer=0,
             explain=r'''Ban đầu `i = 0`, `tong = 0` (tổng của 0 phần tử); mỗi lượt cộng `ds[i]` rồi tăng `i` nên quan hệ được giữ. Khi dừng `i == len(ds)`, quan hệ này cho biết `tong` là tổng cả list.'''),
        dict(id="d22-t3-06", topic="while", type="bug", level=1,
             q="Vòng lặp sau có dừng không? Nếu không, câu hỏi thiết kế nào bị vi phạm?",
             code=r'''
x = 10
while x > 0:
    print(x)
    x = x + 1
''',
             options=["Không dừng; vi phạm Q3 vì `x` tăng nên `x > 0` luôn đúng",
                      "Dừng sau 10 lượt",
                      "Không dừng; vi phạm Q1 vì khởi tạo `x = 10` là sai",
                      "Dừng ngay vì điều kiện sai từ đầu"],
             answer=0,
             explain=r'''Để `x > 0` thành sai thì `x` phải giảm, nhưng thân lại tăng `x`: không có tiến bộ (Q3). Sửa thành `x = x - 1` thì vòng lặp in 10, 9, …, 1 rồi dừng.'''),
    ]),
    dict(h="Biến cờ và biến tích luỹ trong while", gen=["while.gen_chu_so", "while.gen_cong_nguong"], ask=[
        dict(id="d22-t4-01", topic="while", type="concept", level=1,
             q="Khi nào cần dùng **biến cờ** để điều khiển vòng lặp `while`?",
             options=["Khi điều kiện dừng được phát hiện ở giữa thân vòng lặp",
                      "Khi biết trước số lượt lặp",
                      "Khi điều kiện dừng kiểm tra được trực tiếp trên biến tích luỹ",
                      "Khi vòng lặp không có thân"],
             answer=0,
             explain=r'''Trong `snake_eyes`, chỉ sau khi tung hai xúc xắc mới biết có dừng không, nên ta bật cờ. Khi điều kiện kiểm tra được ngay trên biến tích luỹ, như `amount < 2*initial`, thì không cần cờ.'''),
        dict(id="d22-t4-02", topic="while", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
tim_thay = True
dem = 0
while not tim_thay:
    dem += 1
    if dem == 3:
        tim_thay = True
print(dem)
''',
             options=["0", "3", "1", "4"], answer=0, verify="stdout",
             explain=r'''Cờ được khởi tạo là `True` nên `not tim_thay` sai ngay từ đầu, thân chạy 0 lần. Muốn lặp "cho tới khi tìm thấy" thì phải khởi tạo `tim_thay = False`.'''),
        dict(id="d22-t4-03", topic="while", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
tien = 1000
nam = 0
while tien < 1500:
    tien = tien + tien // 10
    nam += 1
print(nam, tien)
''',
             options=["5 1610", "4 1464", "5 1500", "6 1771"], answer=0, verify="stdout",
             explain=r'''Số tiền đi qua 1100, 1210, 1331, 1464, 1610. Sau năm thứ 4 vẫn dưới 1500 nên lặp thêm một lượt; vòng lặp dừng ở giá trị đầu tiên không còn nhỏ hơn 1500, không phải đúng 1500.'''),
        dict(id="d22-t4-04", topic="while", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
ds = [2, 4, 7, 8, 9]
i = 0
co_le = False
while i < len(ds) and not co_le:
    if ds[i] % 2 == 1:
        co_le = True
    i += 1
print(i, co_le)
''',
             options=["3 True", "2 True", "5 True", "3 False"], answer=0, verify="stdout",
             explain=r'''Gặp số 7 ở chỉ số 2 thì cờ bật, nhưng lệnh `i += 1` vẫn chạy trong cùng lượt đó nên `i = 3`. Lượt sau điều kiện `not co_le` sai nên dừng, không xét tới số 9.'''),
        dict(id="d22-t4-05", topic="while", type="concept", level=2,
             q="Trong hàm `double_investment` của slide, vì sao **không cần** biến cờ?",
             options=["Vì điều kiện dừng kiểm tra được trực tiếp trên biến tích luỹ `amount`",
                      "Vì vòng lặp chỉ chạy đúng một lần",
                      "Vì `period` đã đóng vai trò biến cờ",
                      "Vì `while` không dùng được với biến kiểu `bool`"],
             answer=0,
             explain=r'''`while amount < 2*initial:` so sánh thẳng trên số tiền đang tích luỹ. `period` là biến tích luỹ thứ hai dùng để đếm số kỳ, không phải biến cờ.'''),
        dict(id="d22-t4-06", topic="while", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
tich = 1
k = 0
while tich <= 100:
    k += 1
    tich = tich * k
print(k, tich)
''',
             options=["5 120", "4 24", "5 100", "6 720"], answer=0, verify="stdout",
             explain=r'''`tich` lần lượt là 1, 2, 6, 24, 120; khi `k = 5` thì `tich = 120 > 100` nên dừng. Chọn `4 24` là nghĩ vòng lặp dừng trước khi vượt 100.'''),
    ]),
    dict(h="Lệnh break", gen=["while.gen_break_true"], ask=[
        dict(id="d22-t5-01", topic="while", type="concept", level=1,
             q="Lệnh `break` trong thân vòng lặp làm gì?",
             options=["Dừng ngay vòng lặp đang chứa nó, rồi chạy tiếp lệnh sau vòng lặp",
                      "Bỏ qua phần còn lại của lượt hiện tại rồi sang lượt tiếp theo",
                      "Dừng toàn bộ chương trình",
                      "Dừng mọi vòng lặp đang chạy, kể cả vòng lặp ngoài"],
             answer=0,
             explain=r'''`break` thoát hẳn vòng lặp trong cùng đang chứa nó, chương trình vẫn chạy tiếp. Nó không "sang lượt sau", và không thoát vòng lặp ngoài.'''),
        dict(id="d22-t5-02", topic="while", type="output", level=1,
             q="Dữ liệu nhập lần lượt là 3, 5, -1, 4 (mỗi số một dòng). Đoạn code sau in ra gì?",
             code=r'''
tong = 0
while True:
    x = int(input())
    if x < 0:
        break
    tong += x
print(tong)
''',
             stdin="3\n5\n-1\n4\n",
             options=["8", "7", "11", "12"], answer=0, verify="stdout",
             explain=r'''Gặp -1 thì `break` chạy **trước** lệnh cộng, nên -1 không được cộng và số 4 phía sau không bao giờ được đọc: `3 + 5 = 8`. Chọn 7 là cộng cả -1.'''),
        dict(id="d22-t5-03", topic="while", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
i = 0
while i < 10:
    i += 1
    if i == 4:
        break
    print(i, end=" ")
print("|", i)
''',
             options=["1 2 3 | 4", "1 2 3 4 | 4", "1 2 3 | 3", "1 2 3 5 6 7 8 9 10 | 10"], answer=0, verify="stdout",
             explain=r'''Khi `i` thành 4, `break` dừng vòng lặp ngay nên số 4 không được in trong vòng lặp, nhưng `i` đã là 4. Phương án in tiếp 5, …, 10 là nhầm `break` với việc chỉ bỏ qua một lượt.'''),
        dict(id="d22-t5-04", topic="while", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
for i in range(1, 4):
    j = 0
    while True:
        j += 1
        if j == i:
            break
    print(i, j)
''',
             options=["1 1\n2 2\n3 3", "1 1", "1 1\n2 1\n3 1", "3 3"], answer=0, verify="stdout",
             explain=r'''`break` chỉ thoát vòng `while True` bên trong; vòng `for` bên ngoài vẫn chạy đủ `i` = 1, 2, 3. Chọn `1 1` là nghĩ `break` dừng cả hai vòng.'''),
        dict(id="d22-t5-05", topic="while", type="concept", level=2,
             q="Theo slide, cần lưu ý gì khi dùng `break`?",
             options=["`break` dễ bị lạm dụng; chỉ dùng khi nó giúp mã rõ ràng hơn",
                      "Nên luôn dùng `break` thay cho biến cờ",
                      "`break` chỉ dùng được bên trong `while True`",
                      "`break` dừng cả vòng lặp ngoài khi các vòng lặp lồng nhau"],
             answer=0,
             explain=r'''Bản dùng biến cờ và bản dùng `break` có hành vi như nhau, nên chọn bản nào dễ đọc hơn. `break` dùng được trong mọi vòng lặp `for`/`while`, và chỉ dừng vòng lặp trong cùng.'''),
        dict(id="d22-t5-06", topic="while", type="bug", level=3,
             q="Đoạn code muốn tìm vị trí của số 8 trong list. Nó in ra gì?",
             code=r'''
ds = [5, 3, 8, 1]
i = 0
while i < len(ds):
    if ds[i] == 8:
        print("Tìm thấy ở", i)
    break
    i += 1
''',
             options=["(không in gì)", "Tìm thấy ở 2", "Tìm thấy ở 3", "Tìm thấy ở 2\nTìm thấy ở 3"], answer=0, verify="stdout",
             explain=r'''`break` thụt lề ngang với `if` chứ không nằm trong `if`, nên nó chạy ngay ở lượt đầu tiên (khi `ds[0] = 5`). Muốn dừng khi tìm thấy thì phải thụt `break` vào trong `if`.'''),
    ]),
    dict(h="for, while và đệ quy: ai mạnh hơn?", gen=[], ask=[
        dict(id="d22-t6-01", topic="while", type="concept", level=1,
             q="Về \"sức mạnh\" của `for`, `while` và đệ quy, phát biểu nào **sai**?",
             options=["`for` là thừa, vì mọi việc của nó `while` đều làm được",
                      "Mọi vòng `for` đều viết lại được bằng `while`",
                      "Đệ quy tương đương với `while` về sức mạnh",
                      "Đệ quy mạnh hơn lặp bằng `for`"],
             answer=0,
             explain=r'''`while` tổng quát hơn `for`, nhưng slide nhấn mạnh `for` vẫn rất hữu ích vì ngắn gọn và dễ đọc. Ba phát biểu còn lại đúng như slide.'''),
        dict(id="d22-t6-02", topic="while", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "abc"
i = 0
while i < len(s):
    print(s[i] * (i + 1), end=" ")
    i += 1
''',
             options=["a bb ccc", "a b c", "a bb", "aa bbb cccc"], answer=0, verify="stdout",
             explain=r'''Đây là cách viết `for i in range(len(s))` bằng `while`: `i` chạy 0, 1, 2 và ký tự thứ `i` được lặp `i + 1` lần. Chọn `aa bbb cccc` là nghĩ `i` bắt đầu từ 1.'''),
        dict(id="d22-t6-03", topic="while", type="concept", level=1,
             q="Đoạn `while` nào có cùng hành vi với `for i in range(3): print(i)`?",
             options=["Khởi tạo `i = 0`; lặp `while i < 3:`; trong thân `print(i)` rồi `i += 1`",
                      "Khởi tạo `i = 0`; lặp `while i <= 3:`; trong thân `print(i)` rồi `i += 1`",
                      "Khởi tạo `i = 1`; lặp `while i < 3:`; trong thân `print(i)` rồi `i += 1`",
                      "Khởi tạo `i = 0`; lặp `while i < 3:`; trong thân `i += 1` rồi `print(i)`"],
             answer=0,
             explain=r'''`range(3)` cho 0, 1, 2: bắt đầu từ 0, dừng khi `i` chạm 3, và in trước khi tăng. Ba phương án còn lại in 0..3, in 1..2, và in 1..3.'''),
        dict(id="d22-t6-04", topic="while", type="concept", level=2,
             q="Vì sao đệ quy được xem là **mạnh hơn** lặp bằng `for`?",
             options=["`for` dựa vào một dãy hữu hạn, còn đệ quy biểu diễn được việc lặp không bị chặn trước số lần",
                      "Vì đệ quy luôn chạy nhanh hơn",
                      "Vì đệ quy không bao giờ gây lỗi",
                      "Vì đệ quy dùng ít bộ nhớ hơn"],
             answer=0,
             explain=r'''Vòng `for` chỉ lặp trên một dãy đã có, còn đệ quy (giống `while`) lặp tới khi một điều kiện thoả. Đệ quy không nhanh hơn hay ít tốn bộ nhớ hơn: mỗi lời gọi còn tốn một khung trên call stack.'''),
        dict(id="d22-t6-05", topic="while", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
it = iter([4, 5, 6])
print(next(it), next(it))
''',
             options=["4 5", "4 4", "5 6", "[4, 5, 6]"], answer=0, verify="stdout",
             explain=r'''Mỗi lần gọi `next(it)`, iterator trả về phần tử kế tiếp rồi tiến lên một bước, nên lần đầu được 4, lần sau được 5. Vòng `for` cũng lấy phần tử theo đúng cách này.'''),
        dict(id="d22-t6-06", topic="while", type="output", level=1,
             q="Hàm đệ quy sau làm cùng việc với một vòng lặp. Đoạn code in ra gì?",
             code=r'''
def lap(i):
    if i >= 3:
        return
    print(i)
    lap(i + 1)

lap(0)
''',
             options=["0\n1\n2", "0\n1\n2\n3", "2\n1\n0", "1\n2\n3"], answer=0, verify="stdout",
             explain=r'''Hàm tương đương `i = 0` và `while i < 3: print(i); i += 1`: base case `i >= 3` đóng vai trò điều kiện dừng, lời gọi `lap(i + 1)` đóng vai trò cập nhật biến.'''),
    ]),
]
