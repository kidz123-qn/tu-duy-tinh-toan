from genlib import run, options

BANK = dict(
    topic="loop",
    recap=r'''
**Vòng lặp for.** `for <biến> in <dãy>:` lần lượt gán từng phần tử của dãy cho **biến vòng lặp**
rồi chạy **thân vòng lặp** (các lệnh thụt lề bên dưới). Dãy có n phần tử thì phép kiểm tra
"còn phần tử?" diễn ra n + 1 lần, còn thân chạy n lần. Chuỗi, list, tuple, `range` đều là dãy;
số nguyên thì không, nên `for i in 5` gây `TypeError`.

**range.** Một `range` là dãy số: hỗ trợ lặp, `len()`, chỉ số, `list(...)`.

| Cách viết | Sinh ra | Ví dụ |
|---|---|---|
| `range(n)` | 0, 1, …, n − 1 | `range(3)` → 0, 1, 2 |
| `range(a, b)` | a, a + 1, …, b − 1 | `range(2, 5)` → 2, 3, 4 |
| `range(a, b, s)` | a, a + s, … (dừng **trước** b) | `range(10, 0, -4)` → 10, 6, 2 |

`range(a, b)` với a ≥ b là dãy rỗng: thân vòng lặp không chạy lần nào.

**Mẫu tích luỹ (accumulator pattern).** Khởi tạo biến tích luỹ **ngoài** vòng lặp, cập nhật nó
**trong** vòng lặp, dùng kết quả **sau** vòng lặp. Giá trị ban đầu: tổng và đếm là `0`, tích là `1`,
chuỗi là `""`, list là `[]`, lớn nhất/nhỏ nhất là phần tử đầu tiên. `return` đặt trong thân vòng
lặp sẽ kết thúc cả hàm ngay ở lượt đầu tiên chạy tới nó.

**Theo phần tử hay theo chỉ số.** `for x in lst` đơn giản, dùng khi chỉ cần đọc; gán `x = …` chỉ đổi
biến vòng lặp, **không** đổi list. Cần sửa tại chỗ hoặc cần biết vị trí thì dùng
`for i in range(len(lst))` và gán `lst[i] = …`, hoặc `enumerate(lst, start=0)` để có cặp (chỉ số, phần tử).

**Danh sách lồng nhau và bảng 2D.** `tab[i][j]` là phần tử hàng i, cột j; `len(tab)` là số hàng,
`len(tab[i])` là số phần tử của hàng i. Bảng **hình chữ nhật** khi mọi hàng dài bằng nhau, ngược lại
là **răng cưa**. Bảng có thể lưu dạng hàng (mỗi list con là một hàng) hoặc dạng cột. Duyệt bảng
dùng vòng lặp lồng nhau; chuyển vị biến dạng hàng thành dạng cột. Slicing `tab[:k]` chỉ sao chép
**cấp trên cùng**: list ngoài là mới, nhưng các list con vẫn dùng chung.

```python
tong = 0
for i in range(1, 10, 3):     # 1, 4, 7
    tong += i
print(tong)                   # 12

tab = [[1, 2], [3, 4, 5]]
for hang in tab:
    for x in hang:
        print(x, end=" ")     # 1 2 3 4 5
```
''',
    examples=[
        dict(title="Truy vết range bước âm trên chuỗi", md=r'''
**Đề:** đoạn code sau in ra gì?

```python
s = "PYTHON"
kq = ""
for i in range(len(s) - 1, -1, -2):
    kq += s[i]
print(kq)
```

**Cách làm:** tính dãy mà `range` sinh ra trước, rồi lập bảng truy vết.

1. `len(s)` là 6, nên `range(5, -1, -2)` sinh 5, 3, 1 (dừng trước −1).
2. Truy vết biến tích luỹ:

| Lượt | `i` | `s[i]` | `kq` sau lượt |
|---|---|---|---|
| 1 | 5 | `N` | `"N"` |
| 2 | 3 | `H` | `"NH"` |
| 3 | 1 | `Y` | `"NHY"` |

**Đáp án:** `NHY`. Lỗi hay gặp là cho rằng `range` dừng **tại** −1 và lấy thêm chỉ số −1 (ký tự `N`).
'''),
        dict(title="Sửa list: theo phần tử hay theo chỉ số?", md=r'''
**Đề:** đoạn code sau in ra hai dòng gì?

```python
diem = [6, 9, 4]
for d in diem:
    d = d + 1
print(diem)
for i in range(len(diem)):
    diem[i] = diem[i] + 1
print(diem)
```

**Cách làm:**

1. Vòng lặp thứ nhất: mỗi lượt `d` nhận một **giá trị** của list, rồi `d = d + 1` chỉ cho tên `d`
   trỏ sang số mới. Không có lệnh nào gán vào `diem[...]`, nên list giữ nguyên: `[6, 9, 4]`.
2. Vòng lặp thứ hai: `i` chạy 0, 1, 2 và lệnh `diem[i] = ...` gán thẳng vào từng vị trí của list,
   nên list đổi thành `[7, 10, 5]`.

**Đáp án:** dòng 1 là `[6, 9, 4]`, dòng 2 là `[7, 10, 5]`. Muốn sửa tại chỗ thì phải gán vào `lst[i]`.
'''),
        dict(title="Vòng lặp lồng trên bảng răng cưa", md=r'''
**Đề:** đoạn code sau in ra gì?

```python
tab = [[3, 1], [4], [1, 5, 9]]
dem = 0
lon = tab[0][0]
for hang in tab:
    for x in hang:
        dem += 1
        if x > lon:
            lon = x
print(len(tab), dem, lon)
```

**Cách làm:**

1. `len(tab)` là số **hàng**: 3 (không phải số phần tử).
2. Vòng lặp trong chạy theo độ dài từng hàng: 2 + 1 + 3 = 6 lần, nên `dem` là 6.
3. `lon` bắt đầu bằng `tab[0][0]` = 3, lần lượt gặp 3, 1, 4, 1, 5, 9 và được cập nhật thành 4, 5, rồi 9.

**Đáp án:** `3 6 9`. Bảng răng cưa vẫn duyệt đúng bằng `for hang in tab: for x in hang:` vì vòng
lặp trong tự đi theo độ dài của từng hàng.
'''),
        dict(title="Slicing chỉ sao chép cấp trên cùng", md=r'''
**Đề:** đoạn code sau in ra gì?

```python
b = [[1, 2], [3, 4]]
x = b[:]
x.append([5])
x[1][0] = 30
print(len(b), b)
```

**Cách làm:** vẽ hai tầng của bộ nhớ.

1. `x = b[:]` tạo một **list ngoài mới**, nhưng hai phần tử của nó vẫn là **chính** hai list con
   `[1, 2]` và `[3, 4]` của `b`.
2. `x.append([5])` chỉ thêm vào list ngoài của `x`, nên `b` vẫn có 2 phần tử.
3. `x[1][0] = 30` sửa list con `[3, 4]`, mà list con này dùng chung với `b`.

**Đáp án:** `2 [[1, 2], [30, 4]]`.
'''),
    ],
    questions=[
        # ---------------- Mức 1: cơ bản ----------------
        dict(id="bk-loop-001", topic="loop", type="concept", level=1,
             q="Trong cú pháp `for <biến> in <dãy>:`, các câu lệnh thụt lề ngay bên dưới được gọi là gì?",
             options=["Thân vòng lặp", "Biến vòng lặp", "Dãy để lặp", "Biến tích luỹ"], answer=0,
             explain=r'''Slide gọi `<biến>` là biến vòng lặp, `<dãy>` là dãy để lặp, còn các lệnh thụt lề sau dấu hai chấm là **thân vòng lặp**. Biến tích luỹ là biến do người viết tự đặt để cộng dồn.'''),
        dict(id="bk-loop-002", topic="loop", type="concept", level=1,
             q="Vì sao viết được `for ch in \"UET\":` để duyệt từng ký tự?",
             options=["Vì chuỗi là một dãy (sequence): mỗi ký tự là một phần tử",
                      "Vì Python tự đổi chuỗi thành list các mã số trước khi lặp",
                      "Vì chuỗi này có đúng 3 ký tự nên được coi như `range(3)`",
                      "Không viết được: vòng lặp `for` chỉ chạy trên list"], answer=0,
             check=r'''
kq = []
for ch in "UET":
    kq.append(ch)
if kq == ["U", "E", "T"]:
    print("Vì chuỗi là một dãy (sequence): mỗi ký tự là một phần tử")
''',
             explain=r'''Slide nhấn mạnh: các ký tự trong chuỗi được xem là các phần tử của một dãy, nên `ch` lần lượt nhận `"U"`, `"E"`, `"T"`. `for` chạy được trên mọi dãy, không riêng list.'''),
        dict(id="bk-loop-003", topic="loop", type="concept", level=1,
             q="Với hai số nguyên `a < b`, `range(a, b)` sinh ra những số nào?",
             options=["Các số nguyên từ `a` đến `b - 1`", "Các số nguyên từ `a` đến `b`",
                      "Các số nguyên từ `a + 1` đến `b`", "Các số nguyên từ `0` đến `b - 1`"], answer=0,
             check=r'''
if list(range(2, 6)) == [2, 3, 4, 5]:
    print("Các số nguyên từ `a` đến `b - 1`")
''',
             explain=r'''`range` gồm biên trái nhưng **không gồm** biên phải: `range(2, 6)` là 2, 3, 4, 5. Muốn có cả `b` phải viết `range(a, b + 1)`.'''),
        dict(id="bk-loop-004", topic="loop", type="concept", level=1,
             q="Trong mẫu tích luỹ, biến tích luỹ (ví dụ `tong = 0`) phải được khởi tạo ở đâu?",
             options=["Trước vòng lặp, bên ngoài thân vòng lặp",
                      "Ở dòng đầu tiên bên trong thân vòng lặp",
                      "Sau vòng lặp, ngay trước lệnh `return`",
                      "Không cần khởi tạo vì Python tự gán giá trị 0"], answer=0,
             explain=r'''Nếu khởi tạo trong thân vòng lặp, mỗi lượt lặp biến bị đặt lại về giá trị ban đầu và mất phần đã cộng dồn. Python không tự gán 0: dùng biến chưa gán sẽ gây `NameError`.'''),
        dict(id="bk-loop-005", topic="loop", type="concept", level=1,
             q="Muốn tính **tích** các phần tử của một list bằng mẫu tích luỹ, giá trị ban đầu của biến tích luỹ nên là gì?",
             options=["1", "0", "None", "Số phần tử của list"], answer=0,
             check=r'''
tich = 1
for x in [2, 3, 4]:
    tich = tich * x
if tich == 24:
    print("1")
''',
             explain=r'''1 là phần tử trung hoà của phép nhân. Bắt đầu từ 0 thì nhân với gì cũng ra 0; bắt đầu từ `None` thì phép nhân đầu tiên gây `TypeError`.'''),
        dict(id="bk-loop-006", topic="loop", type="concept", level=1,
             q="Hàm `enumerate(lst)` sinh ra những gì?",
             options=["Các bộ (chỉ số, phần tử), chỉ số mặc định bắt đầu từ 0",
                      "Các bộ (phần tử, chỉ số), chỉ số mặc định bắt đầu từ 1",
                      "Chỉ các chỉ số 0, 1, 2, … mà không kèm phần tử",
                      "Một số nguyên bằng số phần tử của `lst`"], answer=0,
             check=r'''
if list(enumerate(["x", "y"])) == [(0, "x"), (1, "y")]:
    print("Các bộ (chỉ số, phần tử), chỉ số mặc định bắt đầu từ 0")
''',
             explain=r'''`enumerate` trả về các cặp `(index, item)`, chỉ số đứng trước. Muốn đếm từ 1 thì viết `enumerate(lst, start=1)`.'''),
        dict(id="bk-loop-007", topic="loop", type="concept", level=1,
             q="Theo slide, **danh sách lồng nhau** (nested list) là gì?",
             options=["Một danh sách có phần tử là các danh sách khác",
                      "Một danh sách đã được sắp xếp tăng dần",
                      "Một danh sách được tạo bên trong một hàm",
                      "Một danh sách chỉ chứa các chuỗi"], answer=0,
             explain=r'''Phần tử của list có thể là bất kỳ đối tượng nào, và bản thân list cũng là đối tượng, nên list có thể chứa list khác. Dàn ý, bảng tính, bài thơ chia dòng đều biểu diễn được bằng list lồng nhau.'''),
        dict(id="bk-loop-008", topic="loop", type="concept", level=1,
             q="Một danh sách 2D được gọi là **hình chữ nhật** khi nào?",
             options=["Khi mọi danh sách con có cùng độ dài",
                      "Khi số hàng bằng số cột",
                      "Khi mọi phần tử đều là số",
                      "Khi có đúng hai danh sách con"], answer=0,
             explain=r'''Hình chữ nhật nghĩa là mọi hàng dài bằng nhau; số hàng không cần bằng số cột (bảng 2 × 3 vẫn là hình chữ nhật). Bảng có hàng dài ngắn khác nhau gọi là răng cưa.'''),
        dict(id="bk-loop-009", topic="loop", type="concept", level=1,
             q="Theo slide, vì sao **không** nên in mọi phần tử của một list bằng cách viết lần lượt `print(lst[0])`, `print(lst[1])`, …?",
             options=["Vì không biết trước phải dừng ở chỉ số nào khi chưa biết kích thước list",
                      "Vì `print` chỉ được gọi một lần trong mỗi chương trình",
                      "Vì list không cho phép truy cập phần tử bằng chỉ số",
                      "Vì `lst[0]` luôn gây lỗi `IndexError`"], answer=0,
             explain=r'''Đây là vấn đề slide nêu ra để dẫn tới vòng lặp: số lần lặp phải phụ thuộc vào dữ liệu vào. `for item in lst` tự dừng khi hết phần tử, dù list dài bao nhiêu.'''),
        dict(id="bk-loop-010", topic="loop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
for ch in "UET":
    print(ch)
''',
             options=["U\nE\nT", "UET", "U E T", "T\nE\nU"], answer=0, verify="stdout",
             explain=r'''Mỗi lượt `ch` nhận một ký tự và `print` in ký tự đó trên một dòng riêng, theo thứ tự từ trái sang phải.'''),
        dict(id="bk-loop-011", topic="loop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
for i in range(1, 6, 2):
    print(i, end=" ")
''',
             options=["1 3 5", "1 2 3 4 5", "1 3 5 7", "2 4 6"], answer=0, verify="stdout",
             explain=r'''`range(1, 6, 2)` bắt đầu từ 1, mỗi bước cộng 2 và dừng trước 6: 1, 3, 5. `end=" "` thay dấu xuống dòng bằng dấu cách nên ba số nằm trên một dòng.'''),
        dict(id="bk-loop-012", topic="loop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
dem = 0
for x in [4, 7, 1, 8, 3]:
    if x > 3:
        dem += 1
print(dem)
''',
             options=["3", "2", "4", "5"], answer=0, verify="stdout",
             explain=r'''Các số lớn hơn hẳn 3 là 4, 7, 8, nên `dem` là 3. Số 3 không được tính vì điều kiện là `>` chứ không phải `>=`.'''),
        dict(id="bk-loop-013", topic="loop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
ten = ["An", "Binh", "Chi"]
for i in range(len(ten)):
    print(i, ten[i])
''',
             options=["0 An\n1 Binh\n2 Chi", "1 An\n2 Binh\n3 Chi", "0\n1\n2", "An\nBinh\nChi"], answer=0,
             verify="stdout",
             explain=r'''`range(len(ten))` là `range(3)` nên `i` chạy 0, 1, 2; mỗi lượt in chỉ số và phần tử tại chỉ số đó. Chỉ số trong Python bắt đầu từ 0.'''),
        dict(id="bk-loop-014", topic="loop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
lst = [[1, 2], [3, 4, 5]]
print(len(lst), len(lst[1]), lst[1][2])
''',
             options=["2 3 5", "5 3 5", "2 2 4", "2 3 4"], answer=0, verify="stdout",
             explain=r'''`len(lst)` đếm số phần tử của list ngoài (2 list con), không đếm tổng số phần tử. `lst[1]` là `[3, 4, 5]` nên dài 3, và `lst[1][2]` là phần tử thứ ba của nó: 5.'''),
        dict(id="bk-loop-015", topic="loop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
for i in range(2):
    print(i)
    print("-")
''',
             options=["0\n-\n1\n-", "0\n1\n-", "1\n-\n2\n-", "0\n1\n-\n-"], answer=0, verify="stdout",
             explain=r'''Cả hai lệnh `print` đều thụt lề nên đều thuộc thân vòng lặp và chạy ở **mỗi** lượt. Nếu `print("-")` không thụt lề thì nó chỉ chạy một lần sau vòng lặp.'''),
        dict(id="bk-loop-016", topic="loop", type="bug", level=1,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
for i in range(3)
    print(i)
''',
             options=["Lỗi SyntaxError", "In ra 0, 1, 2 trên ba dòng",
                      "In ra 0, 1, 2 rồi mới báo thiếu dấu hai chấm", "Lỗi TypeError"], answer=0,
             verify="error:SyntaxError",
             explain=r'''Dòng `for` phải kết thúc bằng dấu hai chấm. Lỗi cú pháp được phát hiện **trước** khi chương trình chạy, nên không có dòng nào được in ra.'''),
        # ---------------- Mức 2: vận dụng ----------------
        dict(id="bk-loop-017", topic="loop", type="concept", level=2,
             q="Phát biểu nào **sai** về `range`?",
             options=["`range(10, 0)` sinh các số từ 10 giảm dần về 1",
                      "`range` hỗ trợ `len()` và truy cập phần tử bằng chỉ số",
                      "`list(range(3))` cho kết quả `[0, 1, 2]`",
                      "Có thể dùng một `range` làm dãy trong vòng lặp `for`"], answer=0,
             check=r'''
ok = len(range(5)) == 5 and range(5)[2] == 2 and list(range(3)) == [0, 1, 2]
if ok and list(range(10, 0)) == []:
    print("`range(10, 0)` sinh các số từ 10 giảm dần về 1")
''',
             explain=r'''Bước mặc định là +1, nên `range(10, 0)` là dãy **rỗng**: đi lên từ 10 thì không bao giờ tới 0. Muốn đếm lùi phải ghi bước âm: `range(10, 0, -1)`.'''),
        dict(id="bk-loop-018", topic="loop", type="concept", level=2,
             q="Trường hợp nào chỉ cần lặp **theo phần tử** (`for item in lst`), không cần lặp theo chỉ số?",
             options=["Khi chỉ cần đọc từng giá trị, không cần biết vị trí và không gán lại vào list",
                      "Khi cần đổi giá trị các phần tử ngay trong list đang có",
                      "Khi cần so sánh mỗi phần tử với phần tử đứng ngay sau nó",
                      "Khi cần ghi vị trí của phần tử lớn nhất vào kết quả"], answer=0,
             explain=r'''Slide khuyên ưu tiên duyệt theo phần tử vì mã đơn giản. Ba trường hợp còn lại đều cần biết **vị trí** (để gán `lst[i]`, để lấy `lst[i + 1]`, để ghi lại `i`), nên phải lặp theo chỉ số hoặc dùng `enumerate`.'''),
        dict(id="bk-loop-019", topic="loop", type="concept", level=2,
             q="Vì sao `for n in nums: n = n + 1` **không** làm thay đổi list `nums`?",
             options=["Vì lệnh gán chỉ cho biến vòng lặp `n` trỏ sang giá trị mới, không gán vào vị trí nào của list",
                      "Vì list là kiểu bất biến (immutable) nên không sửa được",
                      "Vì `n + 1` gây lỗi nhưng Python bỏ qua lỗi trong vòng lặp",
                      "Vì vòng `for` luôn chạy trên một bản sao đã sắp xếp của list"], answer=0,
             explain=r'''List là kiểu **khả biến**, sửa được bằng `nums[i] = ...`. Vấn đề là đoạn code chỉ gán lại tên `n`; sơ đồ thực thi trong slide cho thấy list vẫn nguyên, chỉ biến vòng lặp đổi giá trị.'''),
        dict(id="bk-loop-020", topic="loop", type="concept", level=2,
             q="Slide nói slicing `b[:2]` của một danh sách lồng nhau chỉ sao chép **cấp trên cùng**. Điều đó nghĩa là gì?",
             options=["List ngoài là list mới, nhưng các list con bên trong vẫn dùng chung với `b`",
                      "Chỉ hàng đầu tiên của `b` được sao chép, các hàng khác bị bỏ",
                      "Mọi list con cũng được sao chép thành list mới, độc lập với `b`",
                      "Kết quả là bản sao chỉ đọc, không thể sửa phần tử nào"], answer=0,
             check=r'''
b = [[9, 6], [4, 5], [7, 7]]
x = b[:2]
x.append([0])
x[0][0] = 100
if len(b) == 3 and b[0][0] == 100:
    print("List ngoài là list mới, nhưng các list con bên trong vẫn dùng chung với `b`")
''',
             explain=r'''Thêm/bớt phần tử của `x` không ảnh hưởng `b` vì list ngoài là mới. Nhưng sửa **bên trong** một list con (như `x[0][0] = 100`) thì `b` cũng thấy, vì hai bên trỏ tới cùng list con.'''),
        dict(id="bk-loop-021", topic="loop", type="concept", level=2,
             q="Bảng `tab` có 3 hàng, 4 cột, lưu ở **dạng hàng** (mỗi list con là một hàng). Biểu thức nào cho số **cột**?",
             options=["`len(tab[0])`", "`len(tab)`", "`len(tab[0][0])`", "`len(tab) * len(tab[0])`"], answer=0,
             check=r'''
tab = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
if len(tab[0]) == 4 and len(tab) == 3:
    print("`len(tab[0])`")
''',
             explain=r'''`len(tab)` đếm list ngoài, tức số hàng (3). Một hàng như `tab[0]` có 4 phần tử, đúng bằng số cột. `tab[0][0]` là một số nên không dùng `len` được; tích hai độ dài là tổng số ô.'''),
        dict(id="bk-loop-022", topic="loop", type="concept", level=2,
             q="Chuyển vị (transpose) một bảng hình chữ nhật `r` hàng, `c` cột thì kết quả có dạng nào?",
             options=["`c` hàng, mỗi hàng có `r` phần tử", "`r` hàng, mỗi hàng có `c` phần tử",
                      "`r × c` hàng, mỗi hàng có 1 phần tử", "1 hàng gồm `r × c` phần tử"], answer=0,
             check=r'''
tab = [[1, 2, 3], [4, 5, 6]]
out = []
for c in range(len(tab[0])):
    hang = []
    for r in range(len(tab)):
        hang.append(tab[r][c])
    out.append(hang)
if len(out) == 3 and len(out[0]) == 2:
    print("`c` hàng, mỗi hàng có `r` phần tử")
''',
             explain=r'''Chuyển vị biến cột thành hàng: bảng 2 × 3 thành bảng 3 × 2. Đây cũng là cách chuyển giữa dạng hàng và dạng cột của cùng một bảng dữ liệu.'''),
        dict(id="bk-loop-023", topic="loop", type="concept", level=2,
             q="Slide viết hàm `avg(lst)` theo cách \"làm dần\" (iteratively). Thứ tự các bước đó là gì?",
             options=["Viết giả mã bằng chú thích → làm trước phần chắc chắn, phần chưa rõ đặt biến tạm → hoàn thiện từng phần",
                      "Viết toàn bộ code một lần → chạy thử → mới thêm chú thích giải thích",
                      "Hoàn thiện phần khó nhất trước → bỏ qua giả mã → thêm phần dễ ở cuối",
                      "Chép một hàm có sẵn → đổi tên biến → xoá các chú thích thừa"], answer=0,
             explain=r'''Slide đi từ giả mã (`# 1. Gán num bằng tổng…`), làm phần chắc chắn trước (`den = len(lst)`), đặt tạm `num = 0  # TODO`, rồi mới tập trung viết vòng lặp tính tổng.'''),
        dict(id="bk-loop-024", topic="loop", type="concept", level=2,
             q="Vòng lặp `for x in seq:` chạy với `seq` là dãy **rỗng**. Điều gì xảy ra?",
             options=["Phép kiểm tra \"còn phần tử?\" chạy 1 lần, thân vòng lặp không chạy lần nào",
                      "Thân vòng lặp chạy đúng một lần với `x` là `None`",
                      "Python báo lỗi vì không lặp được trên dãy rỗng",
                      "Vòng lặp chạy mãi vì không bao giờ gặp phần tử cuối"], answer=0,
             check=r'''
dem = 0
for x in []:
    dem += 1
if dem == 0:
    print("Phép kiểm tra \"còn phần tử?\" chạy 1 lần, thân vòng lặp không chạy lần nào")
''',
             explain=r'''Với n phần tử, phép kiểm tra chạy n + 1 lần; n = 0 thì kiểm tra 1 lần, thấy hết phần tử và thoát ngay. Không có lỗi nào, chương trình chạy tiếp sau vòng lặp.'''),
        dict(id="bk-loop-025", topic="loop", type="concept", level=2,
             q="Slide đưa ra ba cách rút gọn hàm `count(n)` kèm lưu ý \"Rút gọn số dòng không phải mục tiêu\". Theo slide, người mới học nên ưu tiên cách viết nào?",
             options=["Cách dễ đọc nhất, kể cả khi dài hơn vài dòng",
                      "Cách ngắn nhất, càng ít dòng càng tốt",
                      "Cách dùng nhiều hàm phụ lồng nhau nhất",
                      "Cách không dùng `range` để tránh lỗi biên"], answer=0,
             explain=r'''Ba cách đều đúng, nhưng slide nhấn mạnh mục tiêu là mã dễ đọc với người mới học, không phải số dòng ít nhất.'''),
        dict(id="bk-loop-026", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
kq = ""
for ch in "abc":
    kq = ch + kq
print(kq)
''',
             options=["cba", "abc", "c", "a"], answer=0, verify="stdout",
             explain=r'''Mỗi ký tự mới được ghép vào **đầu** chuỗi: `"a"` → `"ba"` → `"cba"`. Nếu viết `kq = kq + ch` thì mới ra `"abc"`.'''),
        dict(id="bk-loop-027", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
for i in range(8, 0, -3):
    print(i, end=" ")
''',
             options=["8 5 2", "8 5 2 -1", "8 5", "5 2"], answer=0, verify="stdout",
             explain=r'''Bắt đầu từ 8, mỗi bước trừ 3: 8, 5, 2. Số kế tiếp là −1, không còn lớn hơn biên 0 nên dừng.'''),
        dict(id="bk-loop-028", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
nums = [3, 9, 2, 9, 5]
vt = 0
for i in range(len(nums)):
    if nums[i] > nums[vt]:
        vt = i
print(vt)
''',
             options=["1", "3", "9", "4"], answer=0, verify="stdout",
             explain=r'''`vt` giữ **vị trí** của phần tử lớn nhất. Gặp 9 ở vị trí 1 thì `vt = 1`; số 9 ở vị trí 3 không lớn **hơn hẳn** `nums[1]` nên `vt` giữ nguyên. Đáp án 9 là giá trị chứ không phải vị trí.'''),
        dict(id="bk-loop-029", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
dem = 0
for i in range(4):
    for j in range(i):
        dem += 1
print(dem)
''',
             options=["6", "16", "10", "12"], answer=0, verify="stdout",
             explain=r'''Vòng trong chạy `i` lần: với `i` = 0, 1, 2, 3 lần lượt là 0, 1, 2, 3 lần, tổng 6. Đáp án 16 là khi tưởng vòng trong luôn chạy 4 lần.'''),
        dict(id="bk-loop-030", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
for i, ch in enumerate("xyz", start=5):
    if i % 2 == 0:
        print(ch)
''',
             options=["y", "x\nz", "x", "z"], answer=0, verify="stdout",
             explain=r'''Với `start=5`, các cặp là (5, x), (6, y), (7, z). Chỉ chỉ số 6 là số chẵn nên in `y`. Đáp án `x` và `z` là khi quên `start` và đếm từ 0.'''),
        dict(id="bk-loop-031", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
tab = [[1, 2], [3, 4], [5, 6]]
print(tab[2][0] + tab[0][1], tab[-1])
''',
             options=["7 [5, 6]", "6 [5, 6]", "7 [6]", "7 [[5, 6]]"], answer=0, verify="stdout",
             explain=r'''`tab[2][0]` là 5 và `tab[0][1]` là 2, tổng 7. `tab[-1]` là hàng cuối, tức list `[5, 6]`.'''),
        dict(id="bk-loop-032", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
tab = [[2, 4], [1, 1, 1], [5]]
kq = []
for hang in tab:
    s = 0
    for x in hang:
        s += x
    kq.append(s)
print(kq)
''',
             options=["[6, 3, 5]", "[6, 9, 14]", "[14]", "[8, 5, 1]"], answer=0, verify="stdout",
             explain=r'''`s = 0` nằm trong vòng ngoài nên được đặt lại cho từng hàng: tổng hàng là 6, 3, 5. Nếu `s = 0` đặt ngoài cả hai vòng lặp thì sẽ cộng dồn thành `[6, 9, 14]`.'''),
        dict(id="bk-loop-033", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def tong(lst):
    s = 0
    for x in lst:
        s += x
        return s

print(tong([4, 5, 6]))
''',
             options=["4", "15", "6", "None"], answer=0, verify="stdout",
             explain=r'''`return s` thụt lề nằm **trong** vòng lặp, nên ngay lượt đầu (sau khi cộng 4) hàm đã kết thúc và trả về 4. Muốn ra 15 thì `return` phải thẳng hàng với `for`.'''),
        dict(id="bk-loop-034", topic="loop", type="bug", level=2,
             q="Đoạn code sau định in mọi phần tử của `lst`. Chạy thì điều gì xảy ra?",
             code=r'''
lst = [1, 2, 3]
for i in range(1, len(lst) + 1):
    print(lst[i])
''',
             options=["In ra 2 và 3, rồi Lỗi IndexError", "In ra 1, 2 và 3",
                      "In ra 2 và 3 rồi kết thúc bình thường", "Lỗi IndexError ngay, chưa in gì"], answer=0,
             verify="error:IndexError",
             explain=r'''`i` chạy 1, 2, 3 (đếm như người, bắt đầu từ 1). `lst[1]` và `lst[2]` in được 2 và 3, nhưng `lst[3]` vượt quá chỉ số cuối là 2 nên gây `IndexError`. Đúng phải là `range(len(lst))`.'''),
        dict(id="bk-loop-035", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
kq = []
for i in range(3):
    hang = []
    for j in range(3):
        hang.append(i * j)
    kq.append(hang)
print(kq[2])
''',
             options=["[0, 2, 4]", "[0, 1, 2]", "[2, 2, 2]", "[0, 3, 6]"], answer=0, verify="stdout",
             explain=r'''`kq[2]` là hàng tạo ra khi `i = 2`: các phần tử là `2 * j` với `j` = 0, 1, 2, tức `[0, 2, 4]`.'''),
        dict(id="bk-loop-036", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
for i in range(1, 4):
    s = 0
    for j in range(1, i + 1):
        s += j
    print(s, end=" ")
''',
             options=["1 3 6", "1 2 3", "6", "1 3 6 10"], answer=0, verify="stdout",
             explain=r'''Với mỗi `i`, vòng trong tính 1 + … + i: được 1, 3, 6. `print` nằm trong vòng ngoài nên in ba lần; `range(1, 4)` dừng ở 3 nên không có 10.'''),
        dict(id="bk-loop-037", topic="loop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
r = range(20, 1, -6)
print(len(r), r[-1])
''',
             options=["4 2", "3 8", "4 -4", "3 2"], answer=0, verify="stdout",
             explain=r'''Dãy là 20, 14, 8, 2 (số kế tiếp −4 không còn lớn hơn 1). Vậy có 4 số và phần tử cuối là 2.'''),
        dict(id="bk-loop-038", topic="loop", type="fill", level=2,
             q="Điền vào chỗ `____` để hàm chuyển vị bảng hình chữ nhật `tab` (giống slide).",
             code=r'''
def transpose(tab):
    rows = len(tab)
    cols = len(tab[0])
    out = []
    for c in range(cols):
        row_new = []
        for r in range(rows):
            row_new.append(____)
        out.append(row_new)
    return out
''',
             options=["`tab[r][c]`", "`tab[c][r]`", "`tab[r][r]`", "`tab[c][c]`"], answer=0,
             check=r'''
def transpose(tab):
    out = []
    for c in range(len(tab[0])):
        row_new = []
        for r in range(len(tab)):
            row_new.append(tab[r][c])
        out.append(row_new)
    return out

if transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]:
    print("`tab[r][c]`")
''',
             explain=r'''Hàng mới thứ `c` gồm các phần tử ở **cột** `c` của mọi hàng cũ, tức `tab[r][c]` với `r` chạy qua các hàng. Viết `tab[c][r]` sẽ lỗi `IndexError` khi bảng không vuông.'''),
        # ---------------- Mức 3: nâng cao ----------------
        dict(id="bk-loop-039", topic="loop", type="concept", level=3,
             q="Hàm `avg_tab(tab)` của slide tính trung bình một bảng 2D bằng hai biến tích luỹ `sum` và `count`. Vì sao không dùng `len(tab)` làm mẫu số?",
             options=["Vì `len(tab)` là số hàng, không phải tổng số phần tử, nhất là khi bảng răng cưa",
                      "Vì hàm `len` không dùng được với danh sách lồng nhau",
                      "Vì `len(tab)` luôn bằng 0 khi các phần tử là list",
                      "Vì đếm bằng biến tích luỹ chạy nhanh hơn gọi `len`"], answer=0,
             check=r'''
tab = [[1, 2, 3], [4, 5], [6]]
s = 0
dem = 0
for hang in tab:
    for x in hang:
        s += x
        dem += 1
if len(tab) == 3 and dem == 6:
    print("Vì `len(tab)` là số hàng, không phải tổng số phần tử, nhất là khi bảng răng cưa")
''',
             explain=r'''Với `[[1, 2, 3], [4, 5], [6]]`, `len(tab)` là 3 nhưng có 6 số. Biến `count` tăng 1 cho mỗi số trong vòng lặp trong nên luôn đếm đúng, kể cả với bảng răng cưa.'''),
        dict(id="bk-loop-040", topic="loop", type="concept", level=3,
             q="Phát biểu nào **đúng** về hàm `transpose(tab)` trong slide?",
             options=["Nó yêu cầu `tab` hình chữ nhật vì lấy `len(tab[0])` làm số cột cho mọi hàng",
                      "Nó sửa trực tiếp `tab` và trả về `None`",
                      "Nó chạy đúng với mọi bảng răng cưa",
                      "Nó chỉ cần một vòng lặp vì bảng có hai chiều"], answer=0,
             explain=r'''Đặc tả ghi rõ điều kiện "tab hình chữ nhật". Nếu hàng đầu dài hơn một hàng khác, `tab[r][c]` sẽ vượt chỉ số. Hàm tạo list `out` mới và trả về nó, dùng hai vòng lặp lồng nhau.'''),
        dict(id="bk-loop-041", topic="loop", type="concept", level=3,
             q="So sánh (1) `for i in range(len(lst)): print(lst[i])` và (2) `for x in lst: print(x)`. Phát biểu nào đúng?",
             options=["Hai cách in giống hệt nhau; khi không cần sửa tại chỗ, slide khuyên dùng cách (2) vì đơn giản hơn",
                      "Cách (1) in theo thứ tự ngược lại so với cách (2)",
                      "Cách (2) bỏ sót phần tử khi list có giá trị trùng nhau",
                      "Cách (1) chạy được khi `lst` rỗng, còn cách (2) thì gây lỗi"], answer=0,
             check=r'''
lst = [5, 5, 2]
a = []
for i in range(len(lst)):
    a.append(lst[i])
b = []
for x in lst:
    b.append(x)
if a == b == lst:
    print("Hai cách in giống hệt nhau; khi không cần sửa tại chỗ, slide khuyên dùng cách (2) vì đơn giản hơn")
''',
             explain=r'''Cả hai cách đi từ đầu tới cuối và gặp đủ mọi phần tử, kể cả phần tử trùng; với list rỗng cả hai đều không in gì. Slide xếp lặp theo phần tử là "mã đơn giản", lặp theo chỉ số là "mạnh hơn" khi cần vị trí.'''),
        dict(id="bk-loop-042", topic="loop", type="concept", level=3,
             q="Bảng `tab` có `m` hàng, hàng thứ `i` có `k_i` phần tử. Trong `for hang in tab: for x in hang: dem += 1`, lệnh `dem += 1` chạy bao nhiêu lần?",
             options=["k_1 + k_2 + … + k_m lần", "m × (số phần tử của hàng dài nhất) lần",
                      "m lần", "m + k_1 lần"], answer=0,
             explain=r'''Vòng ngoài chạy m lần; ở mỗi lượt, vòng trong chạy đúng bằng độ dài hàng đang xét. Vì vậy tổng số lần là tổng độ dài các hàng, tức tổng số phần tử. Chỉ với bảng hình chữ nhật m × k thì mới bằng m × k.'''),
        dict(id="bk-loop-043", topic="loop", type="concept", level=3,
             q="Với `a = [1, 2, 3]`, đoạn nào tạo ra **list mới** `[2, 4, 6]` mà `a` vẫn giữ nguyên?",
             options=["`kq = []` rồi `for x in a: kq.append(x * 2)`",
                      "`for x in a: x = x * 2`",
                      "`for i in range(len(a)): a[i] = a[i] * 2`",
                      "`kq = a` rồi `for i in range(len(kq)): kq[i] = kq[i] * 2`"], answer=0,
             check=r'''
a = [1, 2, 3]
kq = []
for x in a:
    kq.append(x * 2)
if kq == [2, 4, 6] and a == [1, 2, 3]:
    print("`kq = []` rồi `for x in a: kq.append(x * 2)`")
''',
             explain=r'''Mẫu tích luỹ với list rỗng `kq` tạo list mới. Cách 2 không tạo gì; cách 3 sửa chính `a`; cách 4 tưởng là bản sao nhưng `kq = a` chỉ đặt thêm một tên cho cùng list, nên `a` cũng bị nhân đôi.'''),
        dict(id="bk-loop-044", topic="loop", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [[0, 0], [0, 0]]
b = a[:]
b[0] = [1, 1]
b[1][0] = 2
print(a)
''',
             options=["[[0, 0], [2, 0]]", "[[1, 1], [2, 0]]", "[[0, 0], [0, 0]]", "[[1, 1], [0, 0]]"], answer=0,
             verify="stdout",
             explain=r'''`b` là list ngoài mới nên `b[0] = [1, 1]` chỉ thay phần tử của `b`. Nhưng `b[1]` vẫn là **chính** list con `a[1]`, nên `b[1][0] = 2` làm `a` đổi theo.'''),
        dict(id="bk-loop-045", topic="loop", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
nums = [5, 1, 4, 2, 3]
kq = []
for i in range(1, len(nums)):
    if nums[i] < nums[i - 1]:
        kq.append(i)
print(kq)
''',
             options=["[1, 3]", "[1, 2]", "[0, 2]", "[2, 4]"], answer=0, verify="stdout",
             explain=r'''So từng phần tử với phần tử ngay trước nó: 1 < 5 (i = 1) và 2 < 4 (i = 3) thoả. Code ghi **chỉ số** `i`, không ghi giá trị (`[1, 2]`) hay chỉ số đứng trước (`[0, 2]`).'''),
        dict(id="bk-loop-046", topic="loop", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
for i in range(3, 0, -1):
    print("*" * i + "-" * (3 - i))
''',
             options=["***\n**-\n*--", "*--\n**-\n***", "***\n**\n*", "---\n*--\n**-"], answer=0,
             verify="stdout",
             explain=r'''`i` chạy 3, 2, 1. Mỗi dòng có `i` dấu sao và `3 - i` dấu gạch, tổng luôn là 3 ký tự: `***`, `**-`, `*--`.'''),
        dict(id="bk-loop-047", topic="loop", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
tab = [[1, 2, 3], [4, 5, 6]]
s = 0
for i in range(len(tab)):
    s += tab[i][i]
print(s)
''',
             options=["6", "15", "5", "Lỗi IndexError"], answer=0, verify="stdout",
             explain=r'''`len(tab)` là 2 (số hàng) nên `i` chỉ chạy 0, 1: cộng `tab[0][0]` = 1 và `tab[1][1]` = 5. Không có `tab[2][2]` nên không lỗi.'''),
        dict(id="bk-loop-048", topic="loop", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def tim(tab, x):
    for r in range(len(tab)):
        for c in range(len(tab[r])):
            if tab[r][c] == x:
                return r, c
    return -1, -1

print(tim([[4, 7], [7, 1]], 7), tim([[1]], 5))
''',
             options=["(0, 1) (-1, -1)", "(1, 0) (-1, -1)", "(0, 1) None", "[(0, 1), (1, 0)] (-1, -1)"], answer=0,
             verify="stdout",
             explain=r'''Hàng 0 được duyệt trước, gặp 7 ở cột 1 thì `return` ngay, thoát cả hai vòng lặp. Không tìm thấy thì chạy tới `return -1, -1` sau vòng lặp, chứ không trả về `None`.'''),
        dict(id="bk-loop-049", topic="loop", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def f(tab):
    for hang in tab:
        hang.append(0)
        hang = [9]

t = [[1], [2, 3]]
f(t)
print(t)
''',
             options=["[[1, 0], [2, 3, 0]]", "[[9], [9]]", "[[1], [2, 3]]", "[[9, 0], [9, 0]]"], answer=0,
             verify="stdout",
             explain=r'''`hang.append(0)` **sửa** chính list con đang có nên `t` thấy thay đổi. Còn `hang = [9]` chỉ cho biến vòng lặp trỏ sang list mới, không đụng tới `t`.'''),
        dict(id="bk-loop-050", topic="loop", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "abcdef"
kq = ""
for i in range(0, len(s), 2):
    kq += s[i + 1] + s[i]
print(kq)
''',
             options=["badcfe", "abcdef", "bdf", "fedcba"], answer=0, verify="stdout",
             explain=r'''`i` chạy 0, 2, 4. Mỗi lượt ghép ký tự thứ `i + 1` rồi ký tự thứ `i`: `"ba"`, `"dc"`, `"fe"`. Kết quả là từng cặp ký tự bị đổi chỗ.'''),
    ],
    exercises=[
        dict(id="bk-loop-e01", topic="loop", level=1, mode="function",
             title="Đếm số phần tử lớn hơn ngưỡng",
             recap=r'''
**Mẫu tích luỹ để đếm:** khởi tạo `dem = 0` **trước** vòng lặp, duyệt `for x in lst:`, gặp phần tử
thoả điều kiện thì `dem += 1`, và chỉ `return dem` **sau** khi vòng lặp chạy xong.

> ⚠️ `return` đặt trong thân vòng lặp sẽ kết thúc hàm ngay ở lượt đầu tiên.
''',
             example=r'''
Đếm số phần tử âm trong list:

```python
def dem_am(lst):
    dem = 0                 # khởi tạo ngoài vòng lặp
    for x in lst:
        if x < 0:
            dem += 1        # cập nhật trong vòng lặp
    return dem              # dùng sau vòng lặp

print(dem_am([3, -1, 0, -7]))   # 2
```

Bài dưới đây dùng đúng khung này, chỉ đổi điều kiện trong `if`.
''',
             statement=r'''
Viết hàm `dem_lon_hon(lst, nguong)` trả về số phần tử của `lst` **lớn hơn hẳn** `nguong`.

Ví dụ: `dem_lon_hon([5, 8, 2, 8], 5)` trả về `2` (hai số 8). List rỗng thì trả về `0`.
''',
             starter=r'''
def dem_lon_hon(lst, nguong):
    """Trả về số phần tử của lst lớn hơn hẳn nguong.

    Tham số:
        lst (list): danh sách số.
        nguong (int | float): ngưỡng so sánh.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def dem_lon_hon(lst, nguong):
    """Trả về số phần tử của lst lớn hơn hẳn nguong."""
    dem = 0
    for x in lst:
        if x > nguong:
            dem += 1
    return dem
''',
             hints=["Khởi tạo biến đếm bằng 0 ở ngoài vòng lặp.",
                    "Điều kiện là `x > nguong` (lớn hơn **hẳn**, không lấy dấu bằng).",
                    "Đặt `return dem` thẳng hàng với `for`, không thụt vào trong vòng lặp."],
             tests=[dict(call="dem_lon_hon([5, 8, 2, 8], 5)", expect="2"),
                    dict(call="dem_lon_hon([], 3)", expect="0"),
                    dict(call="dem_lon_hon([1, 2, 3], 0)", expect="3"),
                    dict(call="dem_lon_hon([4, 4, 4], 4)", expect="0"),
                    dict(call="dem_lon_hon([-2, -5, 1], -3)", expect="2"),
                    dict(call="dem_lon_hon([2.5, 3.5], 3)", expect="1")]),
        dict(id="bk-loop-e02", topic="loop", level=2, mode="function",
             title="Tổng đan dấu",
             recap=r'''
Khi xử lý một phần tử cần biết **vị trí** của nó, hãy lặp theo chỉ số
(`for i in range(len(lst))`) hoặc dùng `enumerate(lst)` để có cặp `(i, x)`.

Vị trí chẵn/lẻ kiểm tra bằng `i % 2 == 0`. Nhớ rằng chỉ số bắt đầu từ 0, nên phần tử đầu tiên
nằm ở vị trí **chẵn**.
''',
             example=r'''
Tổng các phần tử nằm ở vị trí chẵn (0, 2, 4, …):

```python
def tong_vi_tri_chan(lst):
    tong = 0
    for i in range(len(lst)):
        if i % 2 == 0:
            tong += lst[i]
    return tong

print(tong_vi_tri_chan([4, 9, 1, 7, 2]))   # 4 + 1 + 2 = 7
```

Bài dưới đây vẫn phân biệt vị trí chẵn/lẻ, nhưng phần tử ở vị trí lẻ thì bị **trừ** đi.
''',
             statement=r'''
Viết hàm `tong_dan_dau(lst)` trả về `lst[0] - lst[1] + lst[2] - lst[3] + …` (cộng phần tử ở vị trí
chẵn, trừ phần tử ở vị trí lẻ). List rỗng trả về `0`.

Ví dụ: `tong_dan_dau([10, 3, 4, 1])` trả về `10` vì 10 − 3 + 4 − 1 = 10.
''',
             starter=r'''
def tong_dan_dau(lst):
    """Trả về lst[0] - lst[1] + lst[2] - lst[3] + ...

    Tham số:
        lst (list): danh sách số, có thể rỗng.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def tong_dan_dau(lst):
    """Trả về lst[0] - lst[1] + lst[2] - lst[3] + ..."""
    tong = 0
    for i, x in enumerate(lst):
        if i % 2 == 0:
            tong += x
        else:
            tong -= x
    return tong
''',
             hints=["Bạn cần biết vị trí của từng phần tử: dùng `for i in range(len(lst))` hoặc `for i, x in enumerate(lst)`.",
                    "Vị trí chẵn (`i % 2 == 0`) thì cộng, vị trí lẻ thì trừ.",
                    "Khởi tạo `tong = 0` để list rỗng tự cho kết quả 0."],
             tests=[dict(call="tong_dan_dau([10, 3, 4, 1])", expect="10"),
                    dict(call="tong_dan_dau([])", expect="0"),
                    dict(call="tong_dan_dau([7])", expect="7"),
                    dict(call="tong_dan_dau([1, 2])", expect="-1"),
                    dict(call="tong_dan_dau([5, 5, 5, 5, 5])", expect="5"),
                    dict(call="tong_dan_dau([-3, 4, -2])", expect="-9")]),
        dict(id="bk-loop-e03", topic="loop", level=3, mode="stdin",
             title="Hai đường chéo của bảng vuông",
             recap=r'''
Đọc một bảng `n` hàng từ bàn phím: lặp `n` lần, mỗi lần đọc một dòng, tách bằng `split()`, đổi
từng phần tử sang `int` rồi `append` hàng đó vào bảng.

Với bảng vuông `n × n`: đường chéo chính gồm các ô `tab[i][i]`, đường chéo phụ gồm các ô
`tab[i][n - 1 - i]`. Bảng **đối xứng** khi `tab[i][j] == tab[j][i]` với mọi `i`, `j`: cần hai vòng
lặp lồng nhau để xét mọi cặp.
''',
             example=r'''
Đọc bảng `r` hàng, `c` cột rồi in tổng mọi ô:

```python
r, c = input().split()
r = int(r)
tong = 0
for _ in range(r):
    hang = [int(x) for x in input().split()]
    for x in hang:
        tong += x
print(tong)
```

Với input `2 3`, `1 2 3`, `4 5 6` chương trình in `21`. Bài dưới đây cũng đọc bảng như vậy, nhưng
phải lưu cả bảng lại để truy cập theo chỉ số `tab[i][j]`.
''',
             statement=r'''
**Input:** dòng đầu là số nguyên `n` (1 ≤ n ≤ 10). `n` dòng tiếp theo, mỗi dòng có `n` số nguyên
cách nhau bởi dấu cách.

**Output:** đúng 3 dòng:

1. Tổng các số trên đường chéo chính (từ góc trên trái xuống góc dưới phải).
2. Tổng các số trên đường chéo phụ (từ góc trên phải xuống góc dưới trái).
3. `co` nếu bảng đối xứng qua đường chéo chính (`tab[i][j] == tab[j][i]` với mọi `i`, `j`),
   ngược lại `khong`.

Ví dụ, với input

```text
3
1 2 3
2 5 6
3 6 9
```

chương trình in ra

```text
15
11
co
```

Đọc dữ liệu bằng `input()` **không kèm lời nhắc**.
''',
             starter=r'''
n = int(input())

# Đọc n dòng tiếp theo thành bảng tab, rồi tính và in kết quả
''',
             solution=r'''
n = int(input())
tab = []
for _ in range(n):
    hang = [int(x) for x in input().split()]
    tab.append(hang)

cheo_chinh = 0
cheo_phu = 0
for i in range(n):
    cheo_chinh += tab[i][i]
    cheo_phu += tab[i][n - 1 - i]

doi_xung = True
for i in range(n):
    for j in range(n):
        if tab[i][j] != tab[j][i]:
            doi_xung = False

print(cheo_chinh)
print(cheo_phu)
if doi_xung:
    print("co")
else:
    print("khong")
''',
             hints=["Đọc từng dòng bằng `[int(x) for x in input().split()]` rồi `append` vào list `tab`.",
                    "Ô trên đường chéo phụ ở hàng `i` là `tab[i][n - 1 - i]`.",
                    "Đặt `doi_xung = True` trước, dùng hai vòng lặp lồng để tìm một cặp `tab[i][j] != tab[j][i]` thì đổi thành `False`."],
             tests=[dict(stdin="3\n1 2 3\n2 5 6\n3 6 9\n", stdout="15\n11\nco\n"),
                    dict(stdin="1\n7\n", stdout="7\n7\nco\n"),
                    dict(stdin="2\n1 2\n3 4\n", stdout="5\n5\nkhong\n"),
                    dict(stdin="3\n1 0 0\n0 1 0\n0 0 1\n", stdout="3\n1\nco\n"),
                    dict(stdin="4\n2 -1 0 3\n-1 4 5 0\n0 5 -6 1\n3 0 1 8\n", stdout="8\n16\nco\n"),
                    dict(stdin="3\n1 2 3\n4 5 6\n7 8 9\n", stdout="15\n15\nkhong\n")]),
    ],
)


def gen_tong_range(rng):
    """Tổng hoặc số lần lặp trên một range có bước dương hoặc âm."""
    if rng.random() < 0.6:
        a = rng.randint(0, 5)
        s = rng.randint(1, 3)
        b = a + s * rng.randint(3, 5) + rng.randint(0, s - 1)
    else:
        a = rng.randint(8, 15)
        s = -rng.randint(2, 4)
        b = rng.randint(-1, 2)
    day = list(range(a, b, s))
    r = f"range({a}, {b})" if s == 1 else f"range({a}, {b}, {s})"
    if rng.random() < 0.3:
        code = f"dem = 0\nfor i in {r}:\n    dem += 1\nprint(dem)"
        sai = [len(day) + 1, len(day) - 1, abs(b - a), sum(day), abs(b - a) // abs(s) + 1]
        explain = (f"`{r}` sinh {', '.join(map(str, day))} (dừng **trước** {b}), "
                   f"tức {len(day)} số, nên thân vòng lặp chạy {len(day)} lần.")
    else:
        code = f"tong = 0\nfor i in {r}:\n    tong += i\nprint(tong)"
        bo_buoc = sum(range(a, b)) if s > 0 else sum(range(a, b, -1))
        sai = [sum(day) + b, sum(day) - a, len(day), bo_buoc, day[-1], sum(day) - day[-1], sum(day) + s]
        explain = f"`{r}` sinh {', '.join(map(str, day))} (không gồm {b}), tổng là {sum(day)}."
    opts, ans = options(run(code), sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans,
                level=1 if s == 1 else 2, explain=explain)


def gen_dem_lap_long(rng):
    """Số lần thân vòng lặp trong cùng được chạy, với vòng trong cố định hoặc phụ thuộc i."""
    a = rng.randint(2, 5)
    b = rng.randint(2, 5)
    kieu = rng.choice(["co_dinh", "theo_i", "tu_i", "den_i"])
    if kieu == "co_dinh":
        inner = f"range({b})"
        cach = f"vòng trong luôn chạy {b} lần, nên tổng là {a} × {b}"
    elif kieu == "theo_i":
        inner = "range(i)"
        cach = f"vòng trong chạy `i` lần với `i` = 0, 1, …, {a - 1}, nên tổng là 0 + 1 + … + {a - 1}"
    elif kieu == "tu_i":
        inner = f"range(i, {b})"
        cach = f"vòng trong chạy `max(0, {b} - i)` lần với `i` = 0, …, {a - 1}, cộng lại"
    else:
        inner = "range(i + 1)"
        cach = f"vòng trong chạy `i + 1` lần với `i` = 0, …, {a - 1}, nên tổng là 1 + 2 + … + {a}"
    code = f"dem = 0\nfor i in range({a}):\n    for j in {inner}:\n        dem += 1\nprint(dem)"
    dung = run(code)
    sai = [a * b, a + b, a * a, sum(range(a)), sum(range(a + 1)), a * (a + 1), int(dung) + 1]
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2,
                explain=f"Vòng ngoài chạy {a} lần; {cach} = {dung}.")


TU = ["python", "uet", "vonglap", "hanoi", "tichluy", "laptrinh", "dayso", "bangso", "chuoi", "dulieu"]


def gen_chuoi_tich_luy(rng):
    """Mẫu tích luỹ trên chuỗi: đảo chuỗi, đếm nguyên âm, lấy ký tự theo bước."""
    w = rng.choice(TU)
    kieu = rng.randint(0, 2)
    if kieu == 0:
        code = f'kq = ""\nfor ch in "{w}":\n    kq = ch + kq\nprint(kq)'
        sai = [w, w[0], w[-1], w[::-1][1:], w[1:] + w[0], w.upper()]
        explain = f"Mỗi ký tự mới được ghép vào **đầu** `kq`, nên chuỗi `{w}` bị đảo ngược thành `{w[::-1]}`."
        level = 2
    elif kieu == 1:
        nguyen_am = sum(1 for ch in w if ch in "aeiou")
        code = f'dem = 0\nfor ch in "{w}":\n    if ch in "aeiou":\n        dem += 1\nprint(dem)'
        sai = [len(w), len(w) - nguyen_am, nguyen_am + 1, nguyen_am - 1, 5]
        explain = (f"Chuỗi `{w}` có {len(w)} ký tự, trong đó {nguyen_am} ký tự thuộc `\"aeiou\"`, "
                   f"nên `dem` là {nguyen_am}.")
        level = 1
    else:
        buoc = rng.choice([2, 3])
        code = f'w = "{w}"\nkq = ""\nfor i in range(0, len(w), {buoc}):\n    kq += w[i]\nprint(kq)'
        sai = [w[1::buoc], w, w[::-1][::buoc], w[:len(w) // buoc], w[::buoc][:-1], w[::buoc] + w[-1]]
        chi_so = list(range(0, len(w), buoc))
        explain = (f"`range(0, {len(w)}, {buoc})` cho các chỉ số {', '.join(map(str, chi_so))}; "
                   f"ghép các ký tự ở đó được `{w[::buoc]}`.")
        level = 2
    opts, ans = options(run(code), sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=level, explain=explain)


def gen_sua_tai_cho(rng):
    """Gán biến vòng lặp (không đổi list) so với gán theo chỉ số (đổi list)."""
    lst = [rng.randint(1, 9) for _ in range(rng.randint(3, 4))]
    k = rng.randint(2, 5)
    op = rng.choice(["+", "*"])
    moi = [x + k if op == "+" else x * k for x in lst]
    if rng.random() < 0.5:
        body = f"for i in range(len(a)):\n    a[i] = a[i] {op} {k}"
        explain = f"Lệnh `a[i] = ...` gán thẳng vào từng vị trí của list nên `a` đổi thành `{moi}`."
    else:
        body = f"for x in a:\n    x = x {op} {k}"
        explain = (f"Lệnh `x = x {op} {k}` chỉ cho biến vòng lặp `x` trỏ sang số mới, không gán vào vị trí "
                   f"nào của list, nên `a` vẫn là `{lst}`.")
    code = f"a = {lst}\n{body}\nprint(a)"
    sai = [moi, lst, [moi[0]] + lst[1:], lst[:-1] + [moi[-1]], "None", moi[:-1]]
    opts, ans = options(run(code), sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2, explain=explain)


def gen_bang_2d(rng):
    """Truy cập bảng 2D (có thể răng cưa): số hàng, độ dài một hàng, một phần tử, tổng một hàng."""
    so_hang = rng.randint(2, 4)
    tab = [[rng.randint(1, 9) for _ in range(rng.randint(1, 4))] for _ in range(so_hang)]
    if max(len(h) for h in tab) < 2:
        tab[0].append(rng.randint(1, 9))
    i = rng.randrange(so_hang)
    while len(tab[i]) < 2:
        i = (i + 1) % so_hang
    j = rng.randrange(len(tab[i]))
    tong_o = sum(len(h) for h in tab)
    if rng.random() < 0.6:
        code = f"tab = {tab}\nprint(len(tab), len(tab[{i}]), tab[{i}][{j}])"
        j2 = j - 1 if j > 0 else j + 1
        sai = [f"{tong_o} {len(tab[i])} {tab[i][j]}",
               f"{so_hang} {len(tab[i])} {tab[i][j2]}",
               f"{so_hang} {len(tab[(i + 1) % so_hang])} {tab[i][j]}",
               f"{so_hang} {len(tab[i])} {tab[i]}",
               f"{so_hang - 1} {len(tab[i])} {tab[i][j]}",
               f"{so_hang} {len(tab[i]) - 1} {tab[i][j]}"]
        explain = (f"`len(tab)` là số hàng ({so_hang}), không phải tổng số phần tử ({tong_o}). "
                   f"Hàng `tab[{i}]` là `{tab[i]}`: dài {len(tab[i])}, phần tử ở chỉ số {j} là {tab[i][j]}.")
        level = 1
    else:
        code = f"tab = {tab}\ns = 0\nfor x in tab[{i}]:\n    s += x\nprint(s)"
        tong_tat_ca = sum(sum(h) for h in tab)
        sai = [tong_tat_ca, len(tab[i]), sum(tab[(i + 1) % so_hang]), sum(tab[i]) - tab[i][-1],
               sum(h[0] for h in tab), tab[i][-1], sum(tab[i]) + 1]
        explain = f"Vòng lặp chỉ duyệt hàng `tab[{i}]` = `{tab[i]}`, nên `s` là tổng của hàng này: {sum(tab[i])}."
        level = 2
    opts, ans = options(run(code), sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=level, explain=explain)


def gen_return_trong_vong(rng):
    """return đặt trong hay ngoài vòng lặp."""
    lst = [rng.randint(1, 9) for _ in range(4)]
    kieu = rng.randint(0, 2)
    if kieu == 0:
        code = (f"def tong(lst):\n    s = 0\n    for x in lst:\n        s += x\n        return s\n\n"
                f"print(tong({lst}))")
        sai = [sum(lst), lst[-1], "None", sum(lst[:2]), sum(lst) - lst[-1], lst[0] + 1]
        explain = (f"`return s` nằm **trong** vòng lặp nên hàm kết thúc ngay ở lượt đầu, khi `s` mới là "
                   f"{lst[0]}.")
        level = 2
    elif kieu == 1:
        code = (f"def tong(lst):\n    s = 0\n    for x in lst:\n        s += x\n    return s\n\n"
                f"print(tong({lst}))")
        sai = [lst[0], lst[-1], "None", sum(lst) - lst[-1], sum(lst) + lst[-1], sum(lst) + 1]
        explain = (f"`return s` thẳng hàng với `for` nên chỉ chạy sau khi cộng hết: "
                   f"{' + '.join(map(str, lst))} = {sum(lst)}.")
        level = 1
    else:
        k = rng.randint(2, 8)
        dau_lon = rng.random() < 0.4
        if dau_lon:
            lst[0] = rng.randint(k + 1, 9)            # phần tử đầu vượt ngưỡng
            lst[1:] = [rng.randint(1, k) for _ in range(3)]
        else:
            lst[0] = rng.randint(1, k)                # phần tử đầu không vượt ngưỡng
            lst[rng.randint(1, 3)] = rng.randint(k + 1, 9)
        code = (f"def co_lon_hon(lst, k):\n    for x in lst:\n        if x > k:\n            return True\n"
                f"        else:\n            return False\n\nprint(co_lon_hon({lst}, {k}))")
        sai = ["False" if dau_lon else "True", "None", "True False", "False True", "Lỗi TypeError"]
        if dau_lon:
            explain = (f"Cả hai nhánh đều `return` ngay ở lượt đầu, nên hàm chỉ xét phần tử đầu tiên {lst[0]}: "
                       f"{lst[0]} > {k} đúng nên trả về `True`. Lần này kết quả trùng ý định, nhưng chỉ là may mắn.")
        else:
            explain = (f"Cả hai nhánh đều `return` ngay ở lượt đầu, nên hàm chỉ xét phần tử đầu tiên {lst[0]}: "
                       f"{lst[0]} > {k} sai nên trả về `False`, dù list có phần tử lớn hơn {k}.")
        level = 3
    opts, ans = options(run(code), sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=level, explain=explain)


GENERATORS = [gen_tong_range, gen_dem_lap_long, gen_chuoi_tich_luy, gen_sua_tai_cho, gen_bang_2d,
              gen_return_trong_vong]
