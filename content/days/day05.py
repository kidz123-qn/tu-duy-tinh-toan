DAY = dict(
    day=5,
    theory=[
        dict(h="Lặp theo phần tử không sửa được list", md=r'''
Hôm qua ta lặp qua list để **đọc** từng phần tử. Hôm nay thử **sửa**: tăng mỗi phần tử của một list
thêm 1 bằng vòng lặp theo phần tử.

```python
def tang_1_sai(nums):
    for n in nums:
        n = n + 1        # chỉ gán lại biến vòng lặp n

lst = [6, 0, 7]
tang_1_sai(lst)
print(lst)               # [6, 0, 7]  -> không đổi
```

List không đổi. Lý do nằm ở cách vòng `for` làm việc: mỗi lượt, Python **gán** phần tử kế tiếp cho
biến vòng lặp, giống như chạy ngầm `n = nums[0]`, rồi `n = nums[1]`, rồi `n = nums[2]`. Biến `n`
chỉ là một **cái tên tạm** cho giá trị của phần tử; nó không phải là một ô của list.

| Lượt | `n` đầu lượt | `n` sau `n = n + 1` | `nums` |
|---|---|---|---|
| 1 | 6 | 7 | `[6, 0, 7]` |
| 2 | 0 | 1 | `[6, 0, 7]` |
| 3 | 7 | 8 | `[6, 0, 7]` |

Lệnh `n = n + 1` tính ra một số mới rồi cho **tên `n`** trỏ sang số đó. **Không có lệnh nào gán vào
một vị trí của `nums`**, nên list giữ nguyên. Sang lượt sau, `n` lại được gán phần tử kế tiếp và số
vừa tính bị bỏ đi.

> Giống như chép một con số từ bảng ra giấy nháp rồi sửa trên giấy nháp: con số trên bảng vẫn thế.

Muốn list thay đổi, phải gán vào `nums[i]`, tức là cần biết **chỉ số** `i` của vị trí muốn sửa.
'''),
        dict(h="Lặp theo chỉ số với range(len(lst))", md=r'''
Để sửa được list, vòng lặp phải đi qua các **chỉ số** thay vì các phần tử. `len(nums)` là số phần
tử, nên `range(len(nums))` sinh ra đúng các chỉ số hợp lệ: `0, 1, ..., len(nums) - 1`.

```python
def tang_1(nums):
    for i in range(len(nums)):      # i = 0, 1, ..., len(nums) - 1
        nums[i] = nums[i] + 1       # gán vào vị trí i của list

lst = [6, 0, 7]
tang_1(lst)
print(lst)                          # [7, 1, 8]
```

Ở đây `len(nums)` là 3 nên `i` lần lượt là 0, 1, 2:

| Lượt | `i` | Lệnh thực hiện | `nums` sau lượt |
|---|---|---|---|
| 1 | 0 | `nums[0] = 6 + 1` | `[7, 0, 7]` |
| 2 | 1 | `nums[1] = 0 + 1` | `[7, 1, 7]` |
| 3 | 2 | `nums[2] = 7 + 1` | `[7, 1, 8]` |

Khác với mục trước, vế trái của phép gán giờ là `nums[i]`, một **vị trí trong list**, chứ không phải
một cái tên tạm. Biến vòng lặp `i` chỉ là số thứ tự; muốn lấy phần tử thì viết `nums[i]`.

Hai mẫu lặp qua danh sách:

| | Lặp theo phần tử | Lặp theo chỉ số |
|---|---|---|
| Cú pháp | `for item in lst:` | `for i in range(len(lst)):` |
| Đặc điểm | Mã đơn giản, sức mạnh hạn chế | Phức tạp hơn một chút, mạnh hơn |
| Dùng khi | Chỉ cần **đọc** từng phần tử | Cần **sửa tại chỗ** hoặc cần biết vị trí |

Quy tắc của slide: ưu tiên duyệt theo phần tử vì dễ đọc và ít sai; chỉ dùng chỉ số khi cần sửa tại
chỗ hay cần vị trí, ví dụ khi phải nhìn sang phần tử đứng ngay sau, `nums[i + 1]`.
'''),
        dict(h="enumerate: lấy cả chỉ số lẫn phần tử", md=r'''
Nhiều khi cần **cả chỉ số lẫn phần tử**, ví dụ in một danh sách có đánh số. Viết bằng
`range(len(a))` thì phải lấy phần tử qua `a[i]`. `enumerate` làm gọn việc đó: nó đi qua dãy và mỗi
lượt đưa ra một **cặp** `(chỉ số, phần tử)`.

```python
a = ["I", "am", "UET"]

for i, tu in enumerate(a):
    print(i, tu)                 # 0 I / 1 am / 2 UET

for i, tu in enumerate(a, start=1):
    print(f"{i}) {tu}")          # 1) I / 2) am / 3) UET

print(list(enumerate(a)))        # [(0, 'I'), (1, 'am'), (2, 'UET')]
```

Lệnh `print` cuối cho thấy thứ `enumerate` sinh ra: các cặp `(0, 'I')`, `(1, 'am')`, `(2, 'UET')`.
Câu `for i, tu in ...` có **hai** biến vòng lặp, nên mỗi lượt Python tách cặp đó ra: số đứng trước
vào `i`, phần tử đứng sau vào `tu`, giống phép gán nhiều biến `m, n = 1, 2.5` ở ngày 1.

Dạng đầy đủ là `enumerate(iterable, start=0)`. Iterable là bất cứ thứ gì lặp qua được bằng `for`:
list, chuỗi, `range`... Tham số `start` chỉ đổi **số bắt đầu đếm**, không bỏ qua phần tử nào.

> ⚠️ Khi dùng `start=1`, `i` không còn là chỉ số thật: phần tử đầu tiên có `i` là 1 nhưng vẫn nằm ở
> `a[0]`. Lúc này viết `a[i]` sẽ lệch một vị trí, và ở lượt cuối thì gây `IndexError`.
'''),
        dict(h="Danh sách lồng nhau và vòng lặp lồng nhau", md=r'''
Phần tử của list có thể là bất kỳ đối tượng nào, kể cả một list khác. List chứa list gọi là
**danh sách lồng nhau** (nested list), hay danh sách 2D. Nhiều dữ liệu có cấu trúc phân cấp như vậy:
sách gồm chương, chương gồm câu; bảng tính gồm hàng, hàng gồm ô.

```python
h = [["The", "light", "of", "a", "candle"],
     ["Is", "transferred", "to", "another", "candle"],
     ["spring", "twilight"]]

print(len(h))        # 3  -> số danh sách con (số dòng)
print(len(h[0]))     # 5  -> độ dài danh sách con đầu tiên
print(h[2][0])       # spring -> hàng 2, cột 0
h[2][1] = "dawning"  # gán phần tử hàng 2, cột 1
```

`h` chỉ có **3** phần tử, mỗi phần tử là một list các từ. Biểu thức `h[2][0]` được tính từ trái sang
phải, mỗi cặp ngoặc vuông đi sâu thêm một tầng:

1. `h[2]` lấy danh sách con ở chỉ số 2: `["spring", "twilight"]`.
2. `[0]` lấy phần tử ở chỉ số 0 của danh sách con đó: `"spring"`.

Để đi qua mọi phần tử, dùng vòng lặp trong vòng lặp:

```python
for line in h:           # vòng ngoài: biến line, dãy h
    for word in line:    # vòng trong: biến word, dãy line
        print(word)
```

Vòng ngoài lấy ra từng danh sách con (`line`); vòng trong đi qua từng từ của **chính danh sách con
đó**. Với mỗi giá trị của biến vòng ngoài, vòng trong chạy **trọn vẹn** một lượt, rồi vòng ngoài
mới sang giá trị kế tiếp:

| `line` (vòng ngoài) | `word` lần lượt là (vòng trong) |
|---|---|
| `h[0]` | The, light, of, a, candle |
| `h[1]` | Is, transferred, to, another, candle |
| `h[2]` | spring, dawning |

Tổng cộng `print` chạy 5 + 5 + 2 = 12 lần. Nếu vòng ngoài có `m` lượt và vòng trong luôn có `n` lượt
thì thân vòng trong chạy `m × n` lần.

Danh sách 2D mà mọi danh sách con dài bằng nhau gọi là **hình chữ nhật**; ngược lại (như `h`) là
**răng cưa**.
'''),
        dict(h="Slicing chỉ sao chép cấp trên cùng", md=r'''
Cắt lát như `b[:2]` tạo ra một list **mới**. Với list các số, list mới hoàn toàn độc lập với list
cũ. Với danh sách lồng nhau thì có một điều dễ gây bất ngờ: list ngoài không chứa trực tiếp các
danh sách con, mỗi ô của nó chỉ **trỏ tới** một danh sách con. Cắt lát chép các ô đó sang list mới,
chứ **không chép bản thân các danh sách con**. Kết quả là hai list ngoài khác nhau, nhưng các danh
sách con bên trong vẫn là **chính các đối tượng cũ**, được dùng chung.

```python
b = [[9, 6], [4, 5], [7, 7]]
x = b[:2]            # list mới gồm 2 phần tử đầu

x[0][0] = 100        # sửa BÊN TRONG danh sách con dùng chung
print(b)             # [[100, 6], [4, 5], [7, 7]]  -> b cũng đổi

x.append([1, 1])     # sửa CẤP TRÊN CÙNG của x
print(len(b))        # 3  -> b không bị ảnh hưởng
```

Sau dòng `x = b[:2]`:

| | Là gì | Có dùng chung với `b` không? |
|---|---|---|
| `x` (list ngoài) | Một list mới có 2 ô | Không |
| `x[0]`, `x[1]` (danh sách con) | Chính là `b[0]`, `b[1]` | Có |

- `x[0][0] = 100` đi **vào trong** danh sách con `[9, 6]`. Danh sách con này cũng chính là `b[0]`,
  nên in `b` thấy `100`.
- `x.append([1, 1])` thêm một ô vào **list ngoài của `x`**. List ngoài của `b` là list khác nên vẫn
  dài 3.

> Hình dung `b` là tờ danh sách ghi tên ba bạn, và `x = b[:2]` là chép tên hai bạn đầu sang tờ khác.
> Ghi thêm tên vào tờ mới không làm tờ cũ đổi. Nhưng nếu một bạn đổi kiểu tóc thì cả hai tờ đều đang
> nói về chính bạn đó.

Cách phân biệt: thao tác trên chính `x` (thêm, bớt, gán `x[i] = ...`) không ảnh hưởng `b`; thao tác
đi **vào trong** một danh sách con (`x[i][j] = ...`, `x[i].append(...)`) thì cả hai cùng thấy.
'''),
        dict(h="Dữ liệu bảng: dạng hàng, dạng cột", md=r'''
Bảng là dữ liệu 2D hay gặp nhất. Lấy bảng điểm của 2 sinh viên, mỗi người 3 bài:

| | Bài 1 | Bài 2 | Bài 3 |
|---|---|---|---|
| Sinh viên 1 | 100 | 95 | 97 |
| Sinh viên 2 | 100 | 80 | 92 |

Có hai cách lưu bảng này thành danh sách lồng nhau:

- **Dạng hàng**: mỗi danh sách con là một **hàng**, `[[100, 95, 97], [100, 80, 92]]`. Phần tử ở
  hàng `r`, cột `c` là `tab[r][c]`.
- **Dạng cột**: mỗi danh sách con là một **cột**, `[[100, 100], [95, 80], [97, 92]]`.

Cả hai đều hợp lý; chuyển qua lại gọi là **chuyển vị** (transpose).

```python
tab = [[100, 95, 97],     # dạng hàng: tab[r][c]
       [100, 80, 92]]

# Tích luỹ trên cả bảng: vòng ngoài theo hàng, vòng trong theo phần tử
tong = 0
dem = 0
for hang in tab:
    for so in hang:
        tong = tong + so
        dem = dem + 1
print(tong / dem)         # 94.0

# Sửa tại chỗ: lặp theo chỉ số hàng và chỉ số cột
for r in range(len(tab)):
    for c in range(len(tab[r])):
        tab[r][c] = tab[r][c] + 1
```

Hai đoạn này ghép những gì đã học ở các mục trên:

- Tính trung bình chỉ cần **đọc** nên lặp theo phần tử. Hai biến tích luỹ `tong` và `dem` được khởi
  tạo **trước cả hai vòng** vì ta tính trên cả bảng.
- Tăng điểm là **sửa tại chỗ** nên lặp theo chỉ số: `len(tab)` là số hàng, `len(tab[r])` là số cột
  của hàng `r`.

> ⚠️ Muốn tính tổng **từng hàng** thì phải đặt `tong = 0` **bên trong vòng ngoài**, ở đầu mỗi hàng.
> Để nó ở trước cả hai vòng thì tổng của hàng sau bị cộng dồn cả các hàng trước.

Trong bảng dạng hàng, một hàng có sẵn là `tab[r]`, còn một **cột** thì không nằm sẵn ở đâu cả. Để
lấy cột `c`, phải đi qua mọi hàng `r` và lấy `tab[r][c]`; ví dụ cột 1 (Bài 2) gồm `tab[0][1]` và
`tab[1][1]`. Đây cũng là lõi của hàm `transpose`: vòng ngoài theo cột, vòng trong theo hàng.
'''),
    ],
    pitfalls=[
        r'''`for n in nums: n = n + 1` không sửa list. Muốn sửa tại chỗ phải gán vào `nums[i]` trong `for i in range(len(nums))`.''',
        r'''`range(len(lst))` chạy từ `0` đến `len(lst) - 1`. Truy cập `lst[len(lst)]` gây `IndexError`.''',
        r'''Với bảng, chỉ số viết theo thứ tự **hàng trước, cột sau**: `tab[r][c]`. `len(tab)` là số hàng, `len(tab[0])` là số cột.''',
        r'''Slicing `b[:2]` chỉ sao chép cấp trên cùng: sửa vào trong danh sách con qua bản sao thì list gốc cũng đổi.''',
        r'''Biến tích luỹ cho **từng hàng** phải khởi tạo bên trong vòng ngoài (trước vòng trong); khởi tạo ngoài cùng thì thành tổng cả bảng.''',
        r'''Với danh sách răng cưa, vòng trong phải dùng `len(tab[r])` của chính hàng đó, không dùng `len(tab[0])`.''',
        r'''`enumerate(a, start=1)` chỉ đổi số đếm; khi đó `i` lệch 1 so với chỉ số thật, dùng `a[i]` sẽ sai.''',
    ],
    quiz=[
        dict(id="d05-q01", topic="loop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def tang_1(nums):
    for n in nums:
        n = n + 1

lst = [6, 0, 7]
tang_1(lst)
print(lst)
''',
             options=["[6, 0, 7]", "[7, 1, 8]", "[7, 0, 7]", "None"], answer=0, verify="stdout",
             explain=r'''Lệnh `n = n + 1` chỉ gán lại biến vòng lặp `n`, không gán vào vị trí nào của list, nên `lst` không đổi. Muốn ra `[7, 1, 8]` phải lặp theo chỉ số và gán `nums[i]`.'''),
        dict(id="d05-q02", topic="loop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
lst = [4, 1, 5]
for i in range(len(lst)):
    lst[i] = lst[i] * 2
print(lst)
''',
             options=["[8, 2, 10]", "[4, 1, 5]", "[0, 2, 4]", "[8, 1, 5]"], answer=0, verify="stdout",
             explain=r'''`i` lần lượt là 0, 1, 2 và mỗi vòng gán giá trị mới vào `lst[i]`, nên chính đối tượng list thay đổi. `[0, 2, 4]` là do nhầm nhân đôi chỉ số thay vì phần tử.'''),
        dict(id="d05-q03", topic="loop", type="concept",
             q="Khi nào **nên** lặp theo chỉ số (`for i in range(len(lst))`) thay vì lặp theo phần tử (`for item in lst`)?",
             options=["Khi cần gán giá trị mới vào các vị trí của list (sửa tại chỗ)",
                      "Khi list có nhiều hơn 100 phần tử",
                      "Khi các phần tử của list là chuỗi",
                      "Khi chỉ cần in ra từng phần tử"],
             answer=0,
             explain=r'''Lặp theo phần tử đơn giản hơn nhưng không sửa được list. Chỉ khi cần cập nhật tại chỗ hoặc cần biết vị trí thì mới dùng chỉ số. Độ dài hay kiểu phần tử không liên quan.'''),
        dict(id="d05-q04", topic="loop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
a = ["I", "am", "UET"]
for i, tu in enumerate(a, start=1):
    print(i, tu)
''',
             options=["1 I\n2 am\n3 UET", "0 I\n1 am\n2 UET", "1 am\n2 UET", "(1, 'I')\n(2, 'am')\n(3, 'UET')"],
             answer=0, verify="stdout",
             explain=r'''`start=1` chỉ đổi số bắt đầu đếm, mọi phần tử vẫn được duyệt từ đầu. Mỗi bộ `(chỉ số, phần tử)` được tách ra hai biến `i` và `tu`.'''),
        dict(id="d05-q05", topic="loop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
print(list(enumerate("ab")))
''',
             options=["[(0, 'a'), (1, 'b')]", "[(1, 'a'), (2, 'b')]", "[0, 'a', 1, 'b']", "[('a', 0), ('b', 1)]"],
             answer=0, verify="stdout",
             explain=r'''`enumerate` sinh các bộ `(chỉ số, phần tử)`, mặc định đếm từ 0 và chỉ số đứng trước. Nó dùng được với chuỗi vì chuỗi cũng là dãy.'''),
        dict(id="d05-q06", topic="loop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
h = [["The", "light", "of", "a", "candle"],
     ["Is", "transferred", "to", "another", "candle"],
     ["spring", "twilight"]]
print(len(h), len(h[2]), h[1][2], h[2][0])
''',
             options=["3 2 to spring", "12 2 to spring", "3 2 transferred spring", "3 2 to twilight"],
             answer=0, verify="stdout",
             explain=r'''`len(h)` đếm số danh sách con (3), không đếm tổng số từ. `h[1][2]` là hàng 1, cột 2: `to`. `h[2][0]` là phần tử đầu của hàng cuối: `spring`.'''),
        dict(id="d05-q07", topic="loop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
b = [[1, 2], [3, 4], [5, 6]]
x = b[1:]
x[0].append(9)
print(b)
''',
             options=["[[1, 2], [3, 4, 9], [5, 6]]", "[[1, 2], [3, 4], [5, 6]]",
                      "[[1, 2, 9], [3, 4], [5, 6]]", "[[3, 4, 9], [5, 6]]"],
             answer=0, verify="stdout",
             explain=r'''Slicing chỉ sao chép cấp trên cùng: `x[0]` và `b[1]` là **cùng một** danh sách con `[3, 4]`. `append` đi vào trong danh sách con đó nên `b` cũng thấy thay đổi.'''),
        dict(id="d05-q08", topic="loop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
b = [[1, 2], [3, 4]]
x = b[:]
x.append([5, 6])
x[0][0] = 100
print(b)
''',
             options=["[[100, 2], [3, 4]]", "[[1, 2], [3, 4]]", "[[100, 2], [3, 4], [5, 6]]",
                      "[[1, 2], [3, 4], [5, 6]]"],
             answer=0, verify="stdout",
             explain=r'''`x.append(...)` sửa cấp trên cùng của `x`, là list mới nên `b` không dài thêm. Còn `x[0][0] = 100` sửa vào trong danh sách con dùng chung nên `b[0]` cũng đổi.'''),
        dict(id="d05-q09", topic="loop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
dem = 0
for i in range(3):
    for j in range(4):
        dem += 1
print(dem)
''',
             options=["12", "7", "4", "3"], answer=0, verify="stdout",
             explain=r'''Với mỗi giá trị của `i` (3 giá trị), vòng trong chạy trọn 4 lần, nên thân vòng trong chạy `3 * 4 = 12` lần. Kết quả 7 là do cộng thay vì nhân.'''),
        dict(id="d05-q10", topic="loop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
for i in range(1, 4):
    dong = ""
    for j in range(i):
        dong += "*"
    print(dong)
''',
             options=["*\n**\n***", "***\n***\n***", "**\n***\n****", "*\n*\n*"], answer=0, verify="stdout",
             explain=r'''Vòng trong chạy `i` lần nên dòng thứ `i` có `i` dấu sao. Biến `dong` được khởi tạo lại ở đầu mỗi vòng ngoài nên các dòng không bị dồn vào nhau.'''),
        dict(id="d05-q11", topic="loop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
tab = [[1, 2, 3], [4, 5], [6]]
tong = 0
dem = 0
for hang in tab:
    for so in hang:
        tong += so
        dem += 1
print(tong, dem, tong / dem)
''',
             options=["21 6 3.5", "21 3 7.0", "21 6 3", "6 3 2.0"], answer=0, verify="stdout",
             explain=r'''Hai vòng lặp lồng nhau đi qua cả 6 số, tổng là 21. `dem` đếm số **phần tử** (6), không phải số hàng (3). Phép `/` luôn cho `float`: `3.5`.'''),
        dict(id="d05-q12", topic="loop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
tab = [[1, 2, 3],
       [4, 5, 6]]
out = []
for c in range(len(tab[0])):
    cot = []
    for r in range(len(tab)):
        cot.append(tab[r][c])
    out.append(cot)
print(out)
''',
             options=["[[1, 4], [2, 5], [3, 6]]", "[[1, 2, 3], [4, 5, 6]]", "[[4, 5, 6], [1, 2, 3]]",
                      "[[1, 2], [3, 4], [5, 6]]"],
             answer=0, verify="stdout",
             explain=r'''Đây là chuyển vị: vòng ngoài đi theo cột `c`, vòng trong gom `tab[r][c]` của mọi hàng. Bảng 2 hàng 3 cột trở thành 3 hàng 2 cột.'''),
        dict(id="d05-q13", topic="loop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
tab = [[1, 2], [3, 4]]
for r in range(len(tab)):
    for c in range(len(tab[r])):
        tab[r][c] = tab[r][c] * 10
print(tab[1][0], tab)
''',
             options=["30 [[10, 20], [30, 40]]", "3 [[1, 2], [3, 4]]", "20 [[10, 20], [30, 40]]",
                      "30 [[1, 2], [30, 4]]"],
             answer=0, verify="stdout",
             explain=r'''Lặp theo chỉ số hàng và cột rồi gán vào `tab[r][c]` nên bảng được sửa tại chỗ. `tab[1][0]` là hàng 1, cột 0, tức `30` (không phải `20`, là `tab[0][1]`).'''),
        dict(id="d05-q14", topic="loop", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
lst = [3, 8, 2]
for i in range(len(lst) + 1):
    print(lst[i])
''',
             options=["In 3, 8, 2 rồi Lỗi IndexError", "In 3, 8, 2 rồi kết thúc bình thường",
                      "Lỗi IndexError ngay, không in gì", "In 3, 8, 2 rồi in None"],
             answer=0, verify="error:IndexError",
             explain=r'''`range(len(lst) + 1)` sinh 0, 1, 2, 3. Ba vòng đầu in bình thường; ở vòng cuối `lst[3]` không tồn tại nên Python ném `IndexError`. Chỉ số hợp lệ lớn nhất là `len(lst) - 1`.'''),
        dict(id="d05-q15", topic="loop", type="concept",
             q="Danh sách 2D nào sau đây là dạng **răng cưa** (không phải hình chữ nhật)?",
             options=["[[1, 2], [3], [4, 5, 6]]", "[[1, 2], [3, 4], [5, 6]]", "[[1], [2], [3]]",
                      "[[1, 2, 3], [4, 5, 6]]"],
             answer=0,
             explain=r'''Hình chữ nhật là khi mọi danh sách con có cùng độ dài. Chỉ `[[1, 2], [3], [4, 5, 6]]` có các danh sách con dài khác nhau (2, 1, 3) nên là răng cưa.'''),
        dict(id="d05-q16", topic="loop", type="concept",
             q="Bảng điểm có các cột `NetID`, `A1`, `A2` và hai sinh viên: `abc1` (100, 95), `def2` (90, 80). Cách biểu diễn nào là **dạng hàng** (mỗi hàng của bảng là một danh sách con)?",
             options=["[['NetID', 'A1', 'A2'], ['abc1', 100, 95], ['def2', 90, 80]]",
                      "[['NetID', 'abc1', 'def2'], ['A1', 100, 90], ['A2', 95, 80]]",
                      "['NetID', 'A1', 'A2', 'abc1', 100, 95, 'def2', 90, 80]",
                      "[['abc1', 'def2'], [100, 90], [95, 80]]"],
             answer=0,
             explain=r'''Ở dạng hàng, mỗi danh sách con chứa dữ liệu của một sinh viên. Phương án có `['A1', 100, 90]` là dạng cột: mỗi danh sách con chứa một cột của bảng.'''),
    ],
    exercises=[
        dict(id="d05-e01", topic="loop", level=1, mode="function",
             title="Nhân đôi tại chỗ",
             recap=r'''
Có hai mẫu lặp qua danh sách. **Lặp theo phần tử** (`for x in nums`) mỗi vòng gán phần tử kế tiếp
cho biến vòng lặp `x`; gán lại `x` chỉ đổi biến vòng lặp, danh sách không đổi. **Lặp theo chỉ số**
(`for i in range(len(nums))`) cho phép gán vào `nums[i]`, tức là sửa **tại chỗ**.

Hàm sửa trực tiếp danh sách được truyền vào thì không cần `return`; lời gọi hàm trả về `None`.
''',
             example=r'''
Ví dụ của slide, tăng mỗi phần tử thêm 1:

```python
def tang_1(nums):
    for i in range(len(nums)):      # i = 0, 1, ..., len(nums) - 1
        nums[i] = nums[i] + 1       # gán vào vị trí i của danh sách

a = [6, 0, 7]
tang_1(a)
print(a)                            # [7, 1, 8]
```

Bài dưới đây chỉ khác phép tính ở vế phải.
''',
             statement=r'''
Viết hàm `nhan_doi(nums)` nhân đôi **mọi phần tử** của danh sách số `nums`. Hàm phải **sửa trực
tiếp** danh sách được truyền vào và không trả về gì (tức là trả về `None`).

Ví dụ:

```python
a = [6, 0, 7]
nhan_doi(a)
print(a)        # [12, 0, 14]
```

Gợi ý lớn nhất nằm ở phần lý thuyết: lặp theo phần tử sẽ không sửa được list.
''',
             starter=r'''
def nhan_doi(nums):
    """Nhân đôi mọi phần tử của nums (sửa trực tiếp nums, không trả về gì).

    Tham số:
        nums (list): danh sách các số.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def nhan_doi(nums):
    """Nhân đôi mọi phần tử của nums (sửa trực tiếp nums, không trả về gì)."""
    for i in range(len(nums)):      # lặp theo chỉ số để gán được vào nums[i]
        nums[i] = nums[i] * 2
''',
             hints=["Viết `for n in nums: n = n * 2` thì list không đổi, vì chỉ biến vòng lặp bị gán lại.",
                    "Lặp theo chỉ số: `for i in range(len(nums)):`.",
                    "Trong thân vòng lặp, gán vào đúng vị trí: `nums[i] = nums[i] * 2`. Không cần `return`."],
             tests=[dict(setup="a = [6, 0, 7]", call="nhan_doi(a)", after="a", expect="[12, 0, 14]"),
                    dict(setup="a = []", call="nhan_doi(a)", after="a", expect="[]"),
                    dict(setup="a = [5]", call="nhan_doi(a)", after="a", expect="[10]"),
                    dict(setup="a = [-1, -2, 3]", call="nhan_doi(a)", after="a", expect="[-2, -4, 6]"),
                    dict(setup="a = [1.5, 2]", call="nhan_doi(a)", after="a", expect="[3.0, 4]"),
                    dict(setup="a = [1, 2]", call="nhan_doi(a)", expect="None",
                         label="a = [1, 2]\nnhan_doi(a) phải trả về None")]),
        dict(id="d05-e02", topic="loop", level=2, mode="function",
             title="Tổng của từng hàng",
             recap=r'''
Danh sách 2D là danh sách của các danh sách. **Vòng lặp lồng nhau**: vòng ngoài lấy từng hàng
(danh sách con), vòng trong lấy từng phần tử của hàng đó.

Khi cần một kết quả **riêng cho mỗi hàng**, biến tích luỹ của hàng phải được khởi tạo lại **bên
trong vòng ngoài**, trước vòng trong. Biến tích luỹ cho cả bảng thì khởi tạo trước cả hai vòng.
''',
             example=r'''
Tính tổng của **cả bảng** (một biến tích luỹ duy nhất):

```python
def tong_bang(bang):
    tong = 0                    # cho cả bảng: khởi tạo ngoài cả hai vòng
    for hang in bang:           # từng hàng
        for so in hang:         # từng số trong hàng
            tong = tong + so
    return tong

print(tong_bang([[1, 2, 3], [4, 5], [6]]))    # 21
```

Bài dưới đây cần một tổng cho **từng hàng**, nên vị trí khởi tạo biến tổng sẽ khác, và kết quả
được gom vào một list.
''',
             statement=r'''
Cho `bang` là một danh sách 2D các số (có thể là dạng **răng cưa**: các hàng dài khác nhau).

Viết hàm `tong_tung_hang(bang)` trả về một **list mới**, trong đó phần tử thứ `i` là tổng các số
ở hàng thứ `i` của bảng. Hàng rỗng có tổng bằng `0`.

Ví dụ: `tong_tung_hang([[1, 2, 3], [4, 5], [6]])` trả về `[6, 9, 6]`.

Hãy dùng hai vòng lặp lồng nhau và mẫu tích luỹ, không dùng hàm `sum`.
''',
             starter=r'''
def tong_tung_hang(bang):
    """Trả về list gồm tổng của từng hàng trong bang.

    Tham số:
        bang (list): danh sách các danh sách số.
    Trả về:
        list: phần tử thứ i là tổng các số ở hàng i.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def tong_tung_hang(bang):
    """Trả về list gồm tổng của từng hàng trong bang."""
    ket_qua = []                    # tích luỹ kết quả cho cả bảng
    for hang in bang:
        tong = 0                    # tích luỹ cho MỘT hàng: khởi tạo lại ở mỗi hàng
        for so in hang:
            tong = tong + so
        ket_qua.append(tong)
    return ket_qua
''',
             hints=["Có hai biến tích luỹ: list `ket_qua` cho cả bảng và số `tong` cho từng hàng.",
                    "`tong = 0` phải nằm **trong** vòng ngoài (trước vòng trong), nếu không tổng các hàng bị cộng dồn vào nhau.",
                    "Sau khi vòng trong kết thúc, thêm `tong` vào `ket_qua` bằng `append`."],
             tests=[dict(call="tong_tung_hang([[1, 2, 3], [4, 5], [6]])", expect="[6, 9, 6]"),
                    dict(call="tong_tung_hang([])", expect="[]"),
                    dict(call="tong_tung_hang([[]])", expect="[0]"),
                    dict(call="tong_tung_hang([[100, 95, 97], [100, 80, 92]])", expect="[292, 272]"),
                    dict(call="tong_tung_hang([[-1, 1], [0], [5, -5, 5]])", expect="[0, 0, 5]"),
                    dict(call="tong_tung_hang([[2.5, 2.5]])", expect="[5.0]")]),
        dict(id="d05-e03", topic="loop", level=3, mode="stdin",
             title="Chuyển vị bảng số",
             recap=r'''
Đọc bảng `r` hàng: lặp `r` lần, mỗi lần đọc một dòng thành một danh sách số rồi `append` vào bảng.
Phần tử ở hàng `i`, cột `j` là `bang[i][j]`.

Duyệt **theo cột** thì đảo thứ tự hai vòng lặp: vòng ngoài chạy theo chỉ số cột, vòng trong chạy
theo chỉ số hàng. `" ".join(ds)` ghép các **chuỗi** trong `ds` bằng dấu cách, nên số phải đổi sang
`str` trước.
''',
             example=r'''
Đọc bảng `r` × `c` rồi in **cột đầu tiên**, mỗi số một dòng:

```python
r, c = [int(x) for x in input().split()]     # ví dụ: 2 3
bang = []
for i in range(r):
    hang = [int(x) for x in input().split()]
    bang.append(hang)

for i in range(r):          # đi dọc theo các hàng
    print(bang[i][0])       # giữ nguyên cột 0
```

Với hai dòng `1 2 3` và `4 5 6`, chương trình in `1` rồi `4`. Bài dưới đây làm việc đó cho **mọi**
cột, và in mỗi cột trên một dòng.
''',
             statement=r'''
Đọc một bảng số nguyên từ bàn phím và in ra bảng **chuyển vị** của nó: hàng thành cột, cột thành hàng.

**Input:**

- Dòng 1: hai số nguyên `r c` là số hàng và số cột (`r`, `c` ≥ 1).
- `r` dòng tiếp theo, mỗi dòng gồm `c` số nguyên cách nhau bởi dấu cách.

**Output:** `c` dòng, mỗi dòng gồm `r` số cách nhau bởi một dấu cách.

Ví dụ, với input

```text
2 3
1 2 3
4 5 6
```

chương trình in ra

```text
1 4
2 5
3 6
```

Bài này kết hợp cách đọc dữ liệu của Ngày 2 với vòng lặp lồng nhau trên bảng 2D.
''',
             starter=r'''
r, c = [int(x) for x in input().split()]

# Viết code của bạn ở đây:
# 1. Đọc r dòng, lưu thành danh sách 2D (dạng hàng)
# 2. Với mỗi cột j, in các phần tử bang[0][j], bang[1][j], ... trên một dòng
''',
             solution=r'''
r, c = [int(x) for x in input().split()]

# 1. Đọc r dòng, lưu thành danh sách 2D (dạng hàng)
bang = []
for i in range(r):
    hang = [int(x) for x in input().split()]
    bang.append(hang)

# 2. Vòng ngoài theo cột, vòng trong theo hàng
for j in range(c):
    dong = []
    for i in range(r):
        dong.append(str(bang[i][j]))
    print(" ".join(dong))
''',
             hints=["Đọc bảng: lặp `r` lần, mỗi lần đọc một dòng thành list số nguyên rồi `append` vào `bang`.",
                    "Để in theo cột: vòng ngoài `for j in range(c)`, vòng trong `for i in range(r)`, lấy `bang[i][j]`.",
                    "Gom các số của một dòng vào list chuỗi rồi `print(\" \".join(dong))`, hoặc dùng `print(x, end=\" \")` và một lệnh `print()` để xuống dòng."],
             tests=[dict(stdin="2 3\n1 2 3\n4 5 6\n", stdout="1 4\n2 5\n3 6\n"),
                    dict(stdin="1 1\n7\n", stdout="7\n"),
                    dict(stdin="3 1\n1\n2\n3\n", stdout="1 2 3\n"),
                    dict(stdin="1 4\n9 8 7 6\n", stdout="9\n8\n7\n6\n"),
                    dict(stdin="2 2\n1 2\n3 4\n", stdout="1 3\n2 4\n"),
                    dict(stdin="3 2\n-1 0\n5 5\n10 20\n", stdout="-1 5 10\n0 5 20\n")]),
    ],
)
