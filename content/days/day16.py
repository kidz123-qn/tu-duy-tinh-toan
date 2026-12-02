DAY = dict(
    day=16,
    theory=[
        dict(h="Bài toán sắp xếp và các nhóm thuật toán", md=r'''
**Sắp xếp** (sorting) là đưa các phần tử của một mảng (list) về một thứ tự xác định, thường là tăng
dần: `[5, 1, 4]` thành `[1, 4, 5]`. Dữ liệu có thứ tự thì tra cứu nhanh hơn nhiều; tìm kiếm nhị phân
ở ngày 15 chỉ chạy được trên mảng đã sắp xếp.

Slide chia các thuật toán sắp xếp thành ba nhóm:

- **Dựa trên so sánh** (comparison-based): quyết định thứ tự bằng cách so hai phần tử với nhau.
  Bubble, Selection, Insertion, Merge, Quick thuộc nhóm này.
- **Không dựa trên so sánh** (non-comparison): Counting Sort, Radix Sort...
- **Thuật toán lai**: ghép nhiều thuật toán, ví dụ IntroSort = Quick + Heap + Insertion.

Ba thuật toán hôm nay đều sắp xếp **tại chỗ** (in place): chúng sửa trực tiếp list được truyền vào
chứ không tạo list mới, và không `return` gì nên giá trị trả về là `None`. Vì vậy gọi
`bubble_sort(a)` rồi dùng tiếp `a`; viết `a = bubble_sort(a)` thì `a` thành `None`.

Thao tác cơ bản của cả ba là **hoán đổi** (swap) hai phần tử:

```python
arr = [5, 1, 4]
arr[0], arr[1] = arr[1], arr[0]   # hoán đổi bằng gán tuple
print(arr)                        # [1, 5, 4]
```

Python tính xong **cả vế phải** (ra `1, 5`) rồi mới gán vào vế trái, nên không giá trị nào bị mất.

> ⚠️ Tách thành hai lệnh `arr[0] = arr[1]` rồi `arr[1] = arr[0]` thì sai: lệnh đầu đã ghi đè mất giá
> trị cũ của `arr[0]`, nên cuối cùng hai ô chứa cùng một số.

Một thuật toán **ổn định** (stable) nếu các phần tử **bằng nhau** giữ nguyên thứ tự trước sau như
ban đầu. Xếp `("bút", 5), ("vở", 3), ("thước", 5)` theo giá tăng dần: thuật toán ổn định luôn cho
`vở, bút, thước`; thuật toán không ổn định có thể đưa thước lên trước bút.
'''),
        dict(h="Bubble Sort: nổi bọt", md=r'''
Ý tưởng: đi dọc mảng, so từng **cặp kề nhau**, cặp nào sai thứ tự (số trước lớn hơn số sau) thì hoán
đổi. Đi hết mảng một lần gọi là một **lượt** (pass). Trong một lượt, số lớn cứ bị đẩy dần sang phải,
và hết lượt thì phần tử lớn nhất của phần chưa sắp xếp đã "nổi" về cuối, như bọt khí nổi lên mặt nước.

```python
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:      # cả lượt không hoán đổi -> xong
            break
```

Lượt 1 trên `[5, 1, 4, 2, 8]`, xét từng cặp:

| `j` | Cặp so sánh | Sai thứ tự? | Mảng sau bước |
|---|---|---|---|
| 0 | 5 và 1 | Có, hoán đổi | `[1, 5, 4, 2, 8]` |
| 1 | 5 và 4 | Có, hoán đổi | `[1, 4, 5, 2, 8]` |
| 2 | 5 và 2 | Có, hoán đổi | `[1, 4, 2, 5, 8]` |
| 3 | 5 và 8 | Không | `[1, 4, 2, 5, 8]` |

Cả quá trình:

| Lượt | Mảng sau lượt | Ghi chú |
|---|---|---|
| 1 | `[1, 4, 2, 5, 8]` | 5 bị đẩy dần sang phải, 3 lần hoán đổi |
| 2 | `[1, 2, 4, 5, 8]` | 1 lần hoán đổi (4 và 2) |
| 3 | `[1, 2, 4, 5, 8]` | không hoán đổi nên `break` |

Hai chi tiết trong code:

- **Vòng trong là `range(0, n - i - 1)`**: sau `i` lượt, `i` phần tử lớn nhất đã nằm đúng chỗ ở cuối
  nên không cần so lại. Còn `- 1` là vì mỗi bước so `arr[j]` với `arr[j + 1]`, nên `j` chỉ được tới
  ô áp chót.
- **Cờ `swapped`** ghi lại lượt hiện tại có hoán đổi nào không, nên được đặt lại `False` ở **đầu mỗi
  lượt**. Một lượt không có hoán đổi nghĩa là mọi cặp kề nhau đã đúng thứ tự, tức mảng đã sắp xếp
  xong; `break` giúp bỏ qua các lượt thừa.
'''),
        dict(h="Selection Sort: chọn nhỏ nhất", md=r'''
Ý tưởng: coi mảng gồm hai phần, bên trái **đã sắp xếp** (ban đầu rỗng) và bên phải **chưa sắp xếp**.
Mỗi lượt **tìm phần tử nhỏ nhất** của phần chưa sắp xếp rồi hoán đổi nó với phần tử đứng đầu phần
đó. Sau lượt `i`, vị trí `i` đã chứa đúng phần tử cuối cùng của nó.

```python
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j              # cập nhật vị trí nhỏ nhất
        arr[i], arr[min_idx] = arr[min_idx], arr[i]   # mỗi lượt đúng 1 lần hoán đổi
```

Vòng trong là mẫu "tìm nhỏ nhất" quen thuộc, chỉ khác ở chỗ nó nhớ **vị trí** `min_idx` chứ không
nhớ giá trị: muốn hoán đổi thì phải biết phần tử nhỏ nhất đang nằm ở ô nào.

Lượt đầu (`i = 0`) trên `[64, 25, 12, 22, 11]`:

1. `min_idx` bắt đầu là 0 (giá trị 64). Gặp 25 thì thành 1, gặp 12 thì thành 2, gặp 22 thì giữ
   nguyên, gặp 11 thì thành 4.
2. Hết vòng trong mới hoán đổi `arr[0]` với `arr[4]`: mảng thành `[11, 25, 12, 22, 64]`.

| Lượt (i) | Nhỏ nhất của phần còn lại | Mảng sau lượt |
|---|---|---|
| 0 | 11 | `[11, 25, 12, 22, 64]` |
| 1 | 12 | `[11, 12, 25, 22, 64]` |
| 2 | 22 | `[11, 12, 22, 25, 64]` |
| 3, 4 | 25, 64 | không đổi |

Mỗi lượt có **đúng một lần** hoán đổi (ở lượt 3 và 4, phần tử nhỏ nhất đã đứng sẵn ở đầu nên nó
hoán đổi với chính nó), ít hơn Bubble nhiều. Đổi lại, Selection Sort không có cách dừng sớm: lượt
nào cũng **quét hết** phần chưa sắp xếp, kể cả khi mảng đã có thứ tự.
'''),
        dict(h="Insertion Sort: chèn vào đoạn đã sắp xếp", md=r'''
> Giống cách xếp bài trên tay: các lá đang cầm đã có thứ tự, bốc thêm một lá thì đẩy các lá lớn hơn
> sang phải rồi chèn lá mới vào đúng chỗ.

Xem phần đầu mảng là **đoạn đã sắp xếp**, ban đầu chỉ gồm phần tử đầu tiên (một phần tử thì hiển
nhiên có thứ tự, nên vòng ngoài bắt đầu từ `i = 1`). Lần lượt lấy phần tử kế tiếp làm `key`, **dịch
sang phải** các phần tử lớn hơn `key`, rồi đặt `key` vào chỗ trống.

```python
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]                 # phần tử đang cần chèn
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]      # dịch phần tử lớn hơn key sang phải
            j -= 1
        arr[j + 1] = key             # đặt key vào đúng vị trí
```

Vòng `while` lặp lại chừng nào điều kiện còn đúng. Ở đây `j` đi lùi từ `i - 1` và dừng khi gặp phần
tử **không lớn hơn** `key`, hoặc khi đã lùi quá đầu mảng (`j` thành -1).

Bước `i = 3` (`key = 5`) trên `[11, 12, 13, 5, 6]`:

| `j` | `arr[j] > key`? | Việc làm | Mảng |
|---|---|---|---|
| 2 | 13 > 5: đúng | chép 13 sang ô 3 | `[11, 12, 13, 13, 6]` |
| 1 | 12 > 5: đúng | chép 12 sang ô 2 | `[11, 12, 12, 13, 6]` |
| 0 | 11 > 5: đúng | chép 11 sang ô 1 | `[11, 11, 12, 13, 6]` |
| -1 | dừng vì `j >= 0` sai | đặt `key` vào ô `j + 1`, tức ô 0 | `[5, 11, 12, 13, 6]` |

Lệnh dịch **chép đè** lên ô bên phải, và ô bị đè đầu tiên chính là `arr[i]`. Vì thế phải cất
`key = arr[i]` từ trước, nếu không giá trị cần chèn sẽ mất.

Cả quá trình với `[12, 11, 13, 5, 6]`:

| i | key | Mảng sau bước |
|---|---|---|
| 1 | 11 | `[11, 12, 13, 5, 6]` |
| 2 | 13 | `[11, 12, 13, 5, 6]` (không dịch gì) |
| 3 | 5 | `[5, 11, 12, 13, 6]` |
| 4 | 6 | `[5, 6, 11, 12, 13]` |

Khi mảng gần như đã sắp xếp, vòng `while` hầu như không chạy, nên Insertion Sort rất nhanh.
'''),
        dict(h="So sánh ba thuật toán", md=r'''
Cả ba đều có hai vòng lặp lồng nhau, mỗi vòng chạy cỡ `n` lần, nên số phép so sánh cỡ n × n: độ
phức tạp **O(n²)**. Chúng khác nhau khi mảng đã sắp xếp sẵn (trường hợp tốt nhất): Bubble dừng sau
một lượt nhờ cờ `swapped`, Insertion không phải dịch gì, nên cả hai chỉ tốn O(n); Selection không có
cách dừng sớm nên vẫn O(n²).

| Thuật toán | Độ phức tạp | Ổn định? | Đặc điểm chính | Khi nên dùng |
|---|---|---|---|---|
| Bubble | Tốt nhất O(n); trung bình và tệ nhất O(n²) | Có | Đơn giản; rất nhiều phép so sánh và hoán đổi | Ví dụ học thuật, dữ liệu rất nhỏ |
| Selection | Tốt nhất, trung bình, tệ nhất đều O(n²) | Không | Ít hoán đổi hơn Bubble; luôn quét hết phần chưa sắp xếp | Khi chi phí hoán đổi cao nhưng n nhỏ |
| Insertion | Tốt nhất O(n); trung bình và tệ nhất O(n²) | Có | Hiệu quả khi dữ liệu gần như đã sắp xếp | Danh sách nhỏ hoặc gần sắp xếp; bước con trong thuật toán lai |

Selection không ổn định vì phép hoán đổi có thể đưa một phần tử nhảy qua phần tử bằng nó: với
`[4a, 4b, 1]` (hai số 4 đánh dấu a, b để phân biệt), lượt đầu đổi `4a` với `1` thành `[1, 4b, 4a]`.

Cách phân biệt nhanh trạng thái mảng sau `k` lượt:

- **Bubble**: `k` phần tử **lớn nhất** đã nằm đúng chỗ ở **cuối**.
- **Selection**: `k` phần tử **nhỏ nhất** đã nằm đúng chỗ ở **đầu**.
- **Insertion**: `k + 1` phần tử **đầu tiên** đã có thứ tự với nhau, nhưng chưa chắc ở vị trí cuối cùng.

Cùng một mảng `[4, 3, 5, 1, 2]` sau **một** lượt của từng thuật toán:

| Thuật toán | Mảng sau 1 lượt | Dấu hiệu |
|---|---|---|
| Bubble | `[3, 4, 1, 2, 5]` | số lớn nhất (5) đã về cuối |
| Selection | `[1, 3, 5, 4, 2]` | số nhỏ nhất (1) đã về đầu, chỉ hai ô đổi chỗ |
| Insertion | `[3, 4, 5, 1, 2]` | hai ô đầu có thứ tự, phần sau y nguyên |
'''),
    ],
    pitfalls=[
        r'''Vòng trong của Bubble Sort phải là `range(0, n - i - 1)`. Viết `range(0, n - i)` thì `arr[j + 1]` vượt khỏi mảng và gây `IndexError`.''',
        r'''Bỏ cờ `swapped` thì Bubble Sort vẫn đúng nhưng mất trường hợp tốt nhất O(n): mảng đã sắp xếp vẫn bị quét đủ mọi lượt.''',
        r'''Trong Selection Sort, lệnh hoán đổi nằm **ngoài** vòng lặp trong (mỗi lượt một lần). Đưa nó vào trong vòng `for j` là sai thuật toán.''',
        r'''Điều kiện của Insertion Sort là `j >= 0 and arr[j] > key`, kiểm tra `j >= 0` **trước**. Đổi `>` thành `>=` thì các phần tử bằng nhau bị đảo chỗ, thuật toán mất tính ổn định.''',
        r'''Ba hàm sắp xếp tại chỗ và trả về `None`. Viết `arr = bubble_sort(arr)` sẽ làm `arr` thành `None`.''',
        r'''Selection Sort **không** có trường hợp tốt nhất O(n): mảng đã sắp xếp vẫn tốn O(n²) phép so sánh. Chỉ Bubble (có cờ) và Insertion mới đạt O(n).''',
        r'''Đừng nhầm trạng thái sau một lượt: Bubble đưa phần tử **lớn nhất về cuối**, Selection đưa phần tử **nhỏ nhất về đầu**.''',
    ],
    quiz=[
        dict(id="d16-q01", topic="algo", type="output",
             q="Đoạn code thực hiện **lượt đầu tiên** của Bubble Sort. Nó in ra gì?",
             code=r'''
arr = [6, 3, 8, 2, 5]
n = len(arr)
for j in range(0, n - 1):
    if arr[j] > arr[j + 1]:
        arr[j], arr[j + 1] = arr[j + 1], arr[j]
print(arr)
''',
             options=["[3, 6, 2, 5, 8]", "[2, 3, 8, 6, 5]", "[2, 3, 5, 6, 8]", "[3, 6, 8, 2, 5]"],
             answer=0, verify="stdout",
             explain=r'''So sánh từng cặp kề nhau: (6, 3) đổi, (6, 8) giữ, (8, 2) đổi, (8, 5) đổi. Kết quả `[3, 6, 2, 5, 8]`: phần tử lớn nhất `8` đã về cuối. `[2, 3, 8, 6, 5]` là kết quả một lượt của Selection Sort.'''),
        dict(id="d16-q02", topic="algo", type="output",
             q="Đoạn code chạy **2 lượt đầu** của Selection Sort. Nó in ra gì?",
             code=r'''
arr = [29, 10, 14, 37, 13]
n = len(arr)
for i in range(2):
    min_idx = i
    for j in range(i + 1, n):
        if arr[j] < arr[min_idx]:
            min_idx = j
    arr[i], arr[min_idx] = arr[min_idx], arr[i]
print(arr)
''',
             options=["[10, 13, 14, 37, 29]", "[10, 29, 14, 37, 13]", "[10, 13, 14, 29, 37]", "[10, 14, 29, 13, 37]"],
             answer=0, verify="stdout",
             explain=r'''Lượt 0: nhỏ nhất là `10`, đổi với `29` thành `[10, 29, 14, 37, 13]`. Lượt 1: nhỏ nhất của phần còn lại là `13`, đổi với `29` thành `[10, 13, 14, 37, 29]`. Hai phần tử nhỏ nhất đã nằm đúng chỗ ở đầu.'''),
        dict(id="d16-q03", topic="algo", type="output",
             q="Đoạn code chạy Insertion Sort nhưng **dừng trước phần tử cuối**. Nó in ra gì?",
             code=r'''
arr = [9, 4, 7, 1, 6]
for i in range(1, 4):
    key = arr[i]
    j = i - 1
    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        j -= 1
    arr[j + 1] = key
print(arr)
''',
             options=["[1, 4, 7, 9, 6]", "[1, 4, 6, 7, 9]", "[4, 7, 9, 1, 6]", "[1, 4, 7, 6, 9]"],
             answer=0, verify="stdout",
             explain=r'''`i = 1`: chèn 4 thành `[4, 9, 7, 1, 6]`. `i = 2`: chèn 7 thành `[4, 7, 9, 1, 6]`. `i = 3`: chèn 1 về đầu thành `[1, 4, 7, 9, 6]`. Bốn phần tử đầu đã có thứ tự, phần tử `6` chưa được xét.'''),
        dict(id="d16-q04", topic="algo", type="output",
             q="Hàm dưới đây là Bubble Sort của slide, thêm biến đếm số lượt. Đoạn code in ra gì?",
             code=r'''
def bubble_sort(arr):
    n = len(arr)
    luot = 0
    for i in range(n):
        luot += 1
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return luot

print(bubble_sort([1, 2, 3, 4, 5]), bubble_sort([2, 1, 3, 4, 5]))
''',
             options=["1 2", "5 5", "0 1", "1 1"], answer=0, verify="stdout",
             explain=r'''Mảng đã sắp xếp: lượt đầu không có hoán đổi nên `break` ngay, chỉ 1 lượt (trường hợp tốt nhất O(n)). Mảng `[2, 1, 3, 4, 5]`: lượt 1 có hoán đổi, lượt 2 không có nên dừng, tổng 2 lượt.'''),
        dict(id="d16-q05", topic="algo", type="output",
             q="Bubble Sort thực hiện bao nhiêu lần hoán đổi trên mảng xếp ngược? Đoạn code in ra gì?",
             code=r'''
arr = [4, 3, 2, 1]
n = len(arr)
dem = 0
for i in range(n):
    for j in range(0, n - i - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
            dem += 1
print(dem)
''',
             options=["6", "3", "4", "12"], answer=0, verify="stdout",
             explain=r'''Mảng xếp ngược là trường hợp tệ nhất: lượt 1 đổi 3 lần, lượt 2 đổi 2 lần, lượt 3 đổi 1 lần, tổng 3 + 2 + 1 = 6. Đây là lý do slide nói Bubble Sort có "rất nhiều phép so sánh và hoán đổi".'''),
        dict(id="d16-q06", topic="algo", type="concept",
             q="Mảng `[1, 2, 3, 4, 5]` đã sắp xếp. `selection_sort` của slide thực hiện bao nhiêu phép so sánh `arr[j] < arr[min_idx]`?",
             options=["10", "4", "0", "25"], answer=0,
             check=r'''
arr = [1, 2, 3, 4, 5]
n = len(arr)
dem = 0
for i in range(n):
    min_idx = i
    for j in range(i + 1, n):
        dem += 1
        if arr[j] < arr[min_idx]:
            min_idx = j
    arr[i], arr[min_idx] = arr[min_idx], arr[i]
print(dem)
''',
             explain=r'''Selection Sort luôn quét hết phần chưa sắp xếp: 4 + 3 + 2 + 1 + 0 = 10 phép so sánh, dù mảng đã có thứ tự. Vì thế cả ba trường hợp tốt nhất, trung bình, tệ nhất đều là O(n²). Con số 4 là của Bubble Sort có cờ `swapped`.'''),
        dict(id="d16-q07", topic="algo", type="concept",
             q="Với một mảng **gần như đã sắp xếp**, thuật toán nào trong các thuật toán sau chạy hiệu quả nhất?",
             options=["Insertion Sort", "Selection Sort", "Bubble Sort không có cờ swapped",
                      "Cả ba đều tốn số bước như nhau"], answer=0,
             explain=r'''Bảng so sánh của slide ghi Insertion Sort "hiệu quả khi dữ liệu gần như đã sắp xếp": vòng `while` dịch phần tử hầu như không phải chạy, gần với trường hợp tốt nhất O(n). Selection Sort vẫn luôn O(n²).'''),
        dict(id="d16-q08", topic="algo", type="concept",
             q="Theo bảng so sánh của slide, thuật toán nào **không** ổn định (không giữ thứ tự của các phần tử bằng nhau)?",
             options=["Selection Sort", "Bubble Sort", "Insertion Sort", "Merge Sort"], answer=0,
             explain=r'''Selection Sort hoán đổi phần tử nhỏ nhất với phần tử đầu đoạn, cú "nhảy xa" này có thể đưa một phần tử vượt qua phần tử bằng nó. Bubble, Insertion và Merge được slide ghi là ổn định.'''),
        dict(id="d16-q09", topic="algo", type="output",
             q="Sắp xếp danh sách sinh viên theo điểm bằng Selection Sort. Đoạn code in ra gì?",
             code=r'''
ds = [("An", 8), ("Binh", 8), ("Chi", 5)]
n = len(ds)
for i in range(n):
    min_idx = i
    for j in range(i + 1, n):
        if ds[j][1] < ds[min_idx][1]:
            min_idx = j
    ds[i], ds[min_idx] = ds[min_idx], ds[i]
print([ten for ten, diem in ds])
''',
             options=["['Chi', 'Binh', 'An']", "['Chi', 'An', 'Binh']", "['An', 'Binh', 'Chi']", "['Binh', 'An', 'Chi']"],
             answer=0, verify="stdout",
             explain=r'''Lượt 0 đổi `Chi` (điểm 5) với `An`, thành `Chi, Binh, An`. Hai lượt sau không đổi gì thêm. `An` và `Binh` cùng 8 điểm nhưng thứ tự ban đầu đã bị đảo: đây chính là minh họa Selection Sort **không ổn định**.'''),
        dict(id="d16-q10", topic="algo", type="bug",
             q="Một bạn viết vòng trong của Bubble Sort là `range(0, n - i)`. Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
arr = [3, 1, 2]
n = len(arr)
for i in range(n):
    for j in range(0, n - i):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
print(arr)
''',
             options=["Lỗi IndexError", "In ra [1, 2, 3]", "In ra [3, 1, 2]", "Vòng lặp chạy vô hạn"], answer=0,
             verify="error:IndexError",
             explain=r'''Ở lượt đầu, `j` chạy tới `n - 1 = 2` nên `arr[j + 1]` là `arr[3]`, vượt khỏi mảng 3 phần tử và gây `IndexError`. Vòng trong đúng là `range(0, n - i - 1)`.'''),
        dict(id="d16-q11", topic="algo", type="concept",
             q="Sau `k` lượt của **Bubble Sort** (sắp xếp tăng dần), điều gì chắc chắn đúng?",
             options=["k phần tử lớn nhất đã nằm đúng vị trí ở cuối mảng",
                      "k phần tử nhỏ nhất đã nằm đúng vị trí ở đầu mảng",
                      "k phần tử đầu tiên đã có thứ tự với nhau nhưng chưa chắc ở vị trí cuối cùng",
                      "Mảng đã được chia thành hai nửa đã sắp xếp"], answer=0,
             explain=r'''Mỗi lượt Bubble Sort làm phần tử lớn nhất của phần chưa sắp xếp "nổi" về cuối. Phương án "k nhỏ nhất ở đầu" là đặc điểm của Selection Sort, còn "k phần tử đầu có thứ tự với nhau" là của Insertion Sort.'''),
        dict(id="d16-q12", topic="algo", type="concept",
             q="Theo slide, Counting Sort và Radix Sort thuộc nhóm thuật toán sắp xếp nào?",
             options=["Không dựa trên so sánh (non-comparison)", "Dựa trên so sánh (comparison-based)",
                      "Thuật toán lai", "Sắp xếp bằng cách chèn"], answer=0,
             explain=r'''Slide chia ba nhóm: dựa trên so sánh (Bubble, Selection, Insertion, Merge, Quick), không dựa trên so sánh (Counting Sort, Radix Sort), và thuật toán lai (IntroSort = Quick + Heap + Insertion).'''),
        dict(id="d16-q13", topic="algo", type="fill",
             q="Điền vào chỗ `____` để hoàn thành Insertion Sort của slide.",
             code=r'''
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and ____:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
''',
             options=["arr[j] > key", "arr[j] < key", "arr[j + 1] > key", "arr[i] > key"], answer=0,
             explain=r'''Ta dịch sang phải mọi phần tử **lớn hơn** `key` trong đoạn đã sắp xếp, nên điều kiện là `arr[j] > key`. Không dùng `arr[i]` vì ô đó có thể đã bị ghi đè khi dịch; đó là lý do phải lưu `key` từ trước.'''),
        dict(id="d16-q14", topic="algo", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

a = [3, 1, 2]
b = bubble_sort(a)
print(a, b)
''',
             options=["[1, 2, 3] None", "[3, 1, 2] [1, 2, 3]", "[1, 2, 3] [1, 2, 3]", "[3, 1, 2] None"],
             answer=0, verify="stdout",
             explain=r'''Hàm sắp xếp **tại chỗ**: list `a` bị thay đổi trực tiếp thành `[1, 2, 3]`. Hàm không có `return` nên `b` là `None`.'''),
        dict(id="d16-q15", topic="algo", type="concept",
             q="Độ phức tạp **tốt nhất** và **tệ nhất** của Bubble Sort (có cờ `swapped`) lần lượt là gì?",
             options=["O(n) và O(n²)", "O(n²) và O(n²)", "O(n log n) và O(n²)", "O(1) và O(n)"], answer=0,
             explain=r'''Tốt nhất là mảng đã sắp xếp: một lượt không có hoán đổi rồi `break`, tức O(n). Tệ nhất (mảng xếp ngược) là O(n²). "O(n²) và O(n²)" là của Selection Sort.'''),
        dict(id="d16-q16", topic="algo", type="output",
             q="Đoạn code đếm số lần **dịch phần tử** của Insertion Sort. Nó in ra gì?",
             code=r'''
arr = [2, 3, 4, 1]
dich = 0
for i in range(1, len(arr)):
    key = arr[i]
    j = i - 1
    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        j -= 1
        dich += 1
    arr[j + 1] = key
print(dich, arr)
''',
             options=["3 [1, 2, 3, 4]", "1 [1, 2, 3, 4]", "6 [1, 2, 3, 4]", "3 [2, 3, 4, 1]"],
             answer=0, verify="stdout",
             explain=r'''Với `i = 1` và `i = 2`, `key` đã lớn hơn phần tử đứng trước nên không dịch gì. Với `i = 3`, `key = 1` nhỏ hơn cả ba phần tử `4, 3, 2` nên dịch 3 lần rồi đặt `1` vào đầu.'''),
    ],
    exercises=[
        dict(id="d16-e01", topic="algo", level=1, mode="function",
             title="Một lượt nổi bọt",
             recap=r'''
**Bubble Sort** lặp lại nhiều **lượt**. Mỗi lượt duyệt từ trái sang phải, so sánh từng **cặp kề
nhau** `arr[j]` và `arr[j + 1]`, sai thứ tự thì hoán đổi. Sau một lượt, phần tử lớn nhất đã "nổi"
về cuối.

Với `n` phần tử chỉ có `n - 1` cặp kề nhau, nên `j` chạy trong `range(n - 1)`; cho `j` chạy tới
`n - 1` sẽ gây `IndexError` ở `arr[j + 1]`. Hoán đổi trong Python: `a[i], a[j] = a[j], a[i]`.
''',
             example=r'''
Đếm xem một list có bao nhiêu cặp kề nhau **sai thứ tự** (phần tử trước lớn hơn phần tử sau):

```python
def dem_cap_sai(arr):
    dem = 0
    for j in range(len(arr) - 1):      # các cặp (0,1), (1,2), ..., (n-2, n-1)
        if arr[j] > arr[j + 1]:
            dem += 1
    return dem

print(dem_cap_sai([4, 1, 3, 2]))       # 2: cặp (4,1) và (3,2)
```

Bài dưới đây duyệt đúng các cặp như vậy, nhưng thay vì đếm thì **hoán đổi** cặp sai thứ tự và
dùng một biến cờ để nhớ "đã có hoán đổi hay chưa".
''',
             statement=r'''
Viết hàm `mot_luot_noi_bot(arr)` thực hiện **đúng một lượt** của Bubble Sort trên toàn bộ list
`arr`: duyệt từ trái sang phải, so sánh từng cặp phần tử kề nhau và hoán đổi nếu phần tử trước
lớn hơn phần tử sau.

- Hàm sửa `arr` **tại chỗ**.
- Hàm trả về `True` nếu trong lượt này có ít nhất một lần hoán đổi, ngược lại trả về `False`
  (đây chính là cờ `swapped` của slide).

Ví dụ: với `a = [6, 3, 8, 2, 5]`, lời gọi `mot_luot_noi_bot(a)` trả về `True` và `a` trở thành
`[3, 6, 2, 5, 8]`. Với `[1, 2, 3]`, hàm trả về `False` và list không đổi.
''',
             starter=r'''
def mot_luot_noi_bot(arr):
    """Thực hiện một lượt Bubble Sort trên arr (sửa tại chỗ).

    Trả về:
        bool: True nếu có ít nhất một lần hoán đổi, ngược lại False.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def mot_luot_noi_bot(arr):
    """Thực hiện một lượt Bubble Sort trên arr (sửa tại chỗ)."""
    swapped = False
    for j in range(len(arr) - 1):          # cặp (j, j + 1) nên dừng ở len - 2
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
            swapped = True
    return swapped
''',
             hints=["Một lượt là một vòng `for j` duy nhất, so sánh `arr[j]` với `arr[j + 1]`.",
                    "Để `arr[j + 1]` không vượt khỏi list, cho `j` chạy trong `range(len(arr) - 1)`.",
                    "Khởi tạo `swapped = False` trước vòng lặp, gán `True` mỗi khi hoán đổi, cuối hàm `return swapped`."],
             tests=[dict(setup="a = [6, 3, 8, 2, 5]", call="mot_luot_noi_bot(a)", after="a", expect="[3, 6, 2, 5, 8]"),
                    dict(call="mot_luot_noi_bot([6, 3, 8, 2, 5])", expect="True"),
                    dict(call="mot_luot_noi_bot([1, 2, 3])", expect="False"),
                    dict(setup="a = [5, 4, 3, 2, 1]", call="mot_luot_noi_bot(a)", after="a", expect="[4, 3, 2, 1, 5]"),
                    dict(setup="a = [2, 1]", call="mot_luot_noi_bot(a)", after="a", expect="[1, 2]"),
                    dict(call="mot_luot_noi_bot([])", expect="False"),
                    dict(call="mot_luot_noi_bot([7])", expect="False"),
                    dict(setup="a = [1, 3, 2, 3]", call="mot_luot_noi_bot(a)", after="a", expect="[1, 2, 3, 3]")]),
        dict(id="d16-e02", topic="algo", level=2, mode="function",
             title="Selection Sort giảm dần",
             recap=r'''
**Selection Sort**: ở lượt `i`, tìm **vị trí** của phần tử nhỏ nhất trong đoạn chưa sắp xếp
`arr[i:]` (biến `min_idx`), rồi hoán đổi nó với `arr[i]`. Mỗi lượt đặt thêm một phần tử vào đúng
vị trí cuối cùng của nó.

Hai vòng lặp lồng nhau: vòng ngoài `for i in range(n)`, vòng trong `for j in range(i + 1, n)`.
Lệnh hoán đổi nằm **sau** vòng trong. Độ phức tạp luôn là O(n²) và thuật toán không ổn định.
''',
             example=r'''
Tìm **vị trí** của phần tử nhỏ nhất trong đoạn từ chỉ số `i` đến cuối list, đúng như vòng trong
của Selection Sort:

```python
def vi_tri_nho_nhat(arr, i):
    min_idx = i                      # giả sử phần tử đầu đoạn là nhỏ nhất
    for j in range(i + 1, len(arr)):
        if arr[j] < arr[min_idx]:    # gặp phần tử nhỏ hơn thì nhớ lại vị trí
            min_idx = j
    return min_idx

print(vi_tri_nho_nhat([29, 10, 14, 37, 13], 2))   # 4 (giá trị 13)
```

Cần nhớ **vị trí** chứ không chỉ giá trị, vì bước sau phải hoán đổi theo vị trí. Bài dưới đây
ghép bước này vào vòng ngoài và đổi chiều so sánh để sắp giảm dần.
''',
             statement=r'''
Slide cài đặt Selection Sort theo thứ tự tăng dần. Hãy viết hàm `sap_xep_chon_giam(arr)` sắp xếp
list `arr` theo thứ tự **giảm dần**, cũng bằng ý tưởng Selection Sort: mỗi lượt tìm phần tử **lớn
nhất** của phần chưa sắp xếp và hoán đổi nó với phần tử đầu của phần đó.

- Hàm sửa `arr` **tại chỗ** và không trả về gì (tức trả về `None`).
- Không dùng `sort`, `sorted`, `max`, `min`, `reverse`.

Ví dụ: với `a = [29, 10, 14, 37, 13]`, sau khi gọi `sap_xep_chon_giam(a)` thì `a` là
`[37, 29, 14, 13, 10]`.
''',
             starter=r'''
def sap_xep_chon_giam(arr):
    """Sắp xếp arr giảm dần tại chỗ bằng Selection Sort. Không trả về gì."""
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def sap_xep_chon_giam(arr):
    """Sắp xếp arr giảm dần tại chỗ bằng Selection Sort. Không trả về gì."""
    n = len(arr)
    for i in range(n):
        max_idx = i
        for j in range(i + 1, n):
            if arr[j] > arr[max_idx]:      # tìm phần tử LỚN nhất của phần còn lại
                max_idx = j
        arr[i], arr[max_idx] = arr[max_idx], arr[i]
''',
             hints=["Viết lại `selection_sort` của slide trước, rồi mới sửa.",
                    "Chỉ cần đổi chiều một phép so sánh: tìm vị trí phần tử lớn nhất (`arr[j] > arr[max_idx]`) thay vì nhỏ nhất.",
                    "Lệnh hoán đổi `arr[i], arr[max_idx] = arr[max_idx], arr[i]` nằm ngoài vòng `for j`, trong vòng `for i`."],
             tests=[dict(setup="a = [29, 10, 14, 37, 13]", call="sap_xep_chon_giam(a)", after="a", expect="[37, 29, 14, 13, 10]"),
                    dict(setup="a = [1, 2, 3]", call="sap_xep_chon_giam(a)", after="a", expect="[3, 2, 1]"),
                    dict(setup="a = [3, 1, 3, 2]", call="sap_xep_chon_giam(a)", after="a", expect="[3, 3, 2, 1]"),
                    dict(setup="a = []", call="sap_xep_chon_giam(a)", after="a", expect="[]"),
                    dict(setup="a = [5]", call="sap_xep_chon_giam(a)", after="a", expect="[5]"),
                    dict(setup="a = ['binh', 'an', 'chi']", call="sap_xep_chon_giam(a)", after="a", expect="['chi', 'binh', 'an']"),
                    dict(setup="a = [-2, 7, 0, -9, 7.5]", call="sap_xep_chon_giam(a)", after="a", expect="[7.5, 7, 0, -2, -9]"),
                    dict(call="sap_xep_chon_giam([2, 1, 3])", expect="None")]),
        dict(id="d16-e03", topic="algo", level=3, mode="function",
             title="Xếp hạng bảng điểm, giữ thứ tự khi bằng điểm",
             recap=r'''
**Insertion Sort**: coi đoạn đầu là đã sắp xếp; lấy phần tử tiếp theo làm `key`, **dịch** các
phần tử lớn hơn `key` sang phải một ô, rồi đặt `key` vào chỗ trống (`arr[j + 1] = key`).

Một thuật toán sắp xếp là **ổn định** nếu các phần tử bằng nhau giữ nguyên thứ tự ban đầu.
Insertion Sort ổn định khi chỉ dịch phần tử **lớn hơn hẳn** `key` (dùng `>`, không dùng `>=`).

Muốn không sửa list gốc thì sao chép trước: `kq = ds[:]`.
''',
             example=r'''
Insertion Sort **tăng dần** theo độ dài chuỗi, trên một bản sao:

```python
def xep_theo_do_dai(ds):
    kq = ds[:]                               # bản sao, không đụng tới ds
    for i in range(1, len(kq)):
        key = kq[i]
        j = i - 1
        while j >= 0 and len(kq[j]) > len(key):   # chỉ dịch khi DÀI HƠN HẲN
            kq[j + 1] = kq[j]
            j -= 1
        kq[j + 1] = key
    return kq

print(xep_theo_do_dai(["chi", "an", "binh", "ha"]))   # ['an', 'ha', 'chi', 'binh']
```

`"an"` và `"ha"` cùng dài 2 và vẫn giữ thứ tự cũ nhờ dùng `>`. Bài dưới đây so sánh theo điểm
(phần tử thứ hai của tuple) và sắp **giảm dần**, nên chiều so sánh phải đổi lại.
''',
             statement=r'''
Bảng điểm là một list các tuple `(ten, diem)`. Viết hàm `xep_hang(ds)` trả về một **list mới** chứa
các tuple đó, sắp xếp theo `diem` **giảm dần**.

Yêu cầu:

- **Ổn định**: hai sinh viên bằng điểm phải giữ đúng thứ tự như trong `ds`.
- **Không sửa** list `ds` ban đầu.
- Tự cài đặt bằng ý tưởng **Insertion Sort**; không dùng `sort` hay `sorted`.

Ví dụ:

```python
ds = [("An", 8.0), ("Binh", 9.5), ("Chi", 8.0), ("Dung", 7.0)]
xep_hang(ds)
# [("Binh", 9.5), ("An", 8.0), ("Chi", 8.0), ("Dung", 7.0)]
```

`An` đứng trước `Chi` vì trong danh sách gốc `An` đứng trước.
''',
             starter=r'''
def xep_hang(ds):
    """Trả về list mới gồm các tuple (ten, diem) của ds, xếp theo diem giảm dần, ổn định.

    Tham số:
        ds (list): danh sách các tuple (ten, diem). Không được sửa ds.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def xep_hang(ds):
    """Trả về list mới gồm các tuple (ten, diem) của ds, xếp theo diem giảm dần, ổn định."""
    kq = ds[:]                              # sao chép để không sửa list gốc
    for i in range(1, len(kq)):
        key = kq[i]
        j = i - 1
        # Chỉ dịch khi điểm NHỎ HƠN HẲN điểm của key -> phần tử bằng điểm không bị vượt qua
        while j >= 0 and kq[j][1] < key[1]:
            kq[j + 1] = kq[j]
            j -= 1
        kq[j + 1] = key
    return kq
''',
             hints=["Sao chép trước: `kq = ds[:]`, rồi chạy Insertion Sort trên `kq` và `return kq`.",
                    "Điểm của một tuple là phần tử chỉ số 1: so sánh `kq[j][1]` với `key[1]`. Sắp giảm dần nên dịch các phần tử có điểm **nhỏ hơn** `key`.",
                    "Để ổn định, điều kiện dịch phải là nhỏ hơn hẳn (`<`), không phải `<=`: phần tử bằng điểm đứng trước thì vẫn đứng trước."],
             tests=[dict(call='xep_hang([("An", 8.0), ("Binh", 9.5), ("Chi", 8.0), ("Dung", 7.0)])',
                         expect='[("Binh", 9.5), ("An", 8.0), ("Chi", 8.0), ("Dung", 7.0)]'),
                    dict(call="xep_hang([])", expect="[]"),
                    dict(call='xep_hang([("An", 5)])', expect='[("An", 5)]'),
                    dict(call='xep_hang([("A", 7), ("B", 7), ("C", 7)])', expect='[("A", 7), ("B", 7), ("C", 7)]'),
                    dict(call='xep_hang([("A", 1), ("B", 2), ("C", 3)])', expect='[("C", 3), ("B", 2), ("A", 1)]'),
                    dict(call='xep_hang([("X", 6), ("Y", 9), ("Z", 6), ("T", 9), ("U", 6)])',
                         expect='[("Y", 9), ("T", 9), ("X", 6), ("Z", 6), ("U", 6)]'),
                    dict(setup='ds = [("An", 3), ("Binh", 9)]', call="xep_hang(ds)", after="ds",
                         expect='[("An", 3), ("Binh", 9)]')]),
    ],
)
