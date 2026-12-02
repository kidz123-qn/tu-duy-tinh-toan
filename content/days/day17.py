DAY = dict(
    day=17,
    theory=[
        dict(h="Chia để trị (divide and conquer)", md=r'''
Ba thuật toán ở ngày 16 xử lý cả mảng bằng hai vòng lặp lồng nhau nên tốn O(n²). Merge Sort và
Quick Sort nhanh hơn nhờ nguyên lý **chia để trị** (divide and conquer): thay vì sắp xếp cả mảng một
lúc, ta chia nó thành các phần nhỏ hơn, sắp xếp từng phần, rồi ghép lại.

> Giống hai người cùng xếp một chồng bài thi theo điểm: chia đôi chồng bài, mỗi người xếp nửa của
> mình, rồi trộn hai nửa đã có thứ tự thành một chồng.

Điểm đặc biệt là mỗi phần nhỏ được sắp xếp bằng **chính thuật toán đó**. Hàm tự gọi lại chính nó
như vậy gọi là **hàm đệ quy** (recursive function, học kỹ ở Ngày 20). Việc này không kéo dài mãi vì
mỗi lần gọi nhận một dãy **ngắn hơn**; tới khi dãy chỉ còn 0 hoặc 1 phần tử thì nó hiển nhiên đã có
thứ tự, hàm trả về ngay mà không gọi tiếp.

Ba bước của Merge Sort theo slide:

1. **Divide**: chia dãy thành hai nửa, cho đến khi không thể chia nhỏ hơn.
2. **Conquer**: sắp xếp từng nửa bằng chính Merge Sort.
3. **Merge**: trộn hai nửa đã sắp xếp thành một dãy lớn đã sắp xếp.

Quick Sort cũng chia để trị nhưng làm việc khó ở bước chia: chọn một phần tử làm mốc, gọi là
**pivot**, đưa các phần tử `<= pivot` sang trái và `> pivot` sang phải, rồi gọi đệ quy trên hai phía.

| | Bước chia | Bước ghép |
|---|---|---|
| Merge Sort | Dễ: cắt đôi ở giữa | Việc chính: trộn hai nửa (`merge`) |
| Quick Sort | Việc chính: chia quanh pivot (`partition`) | Không phải làm gì |
'''),
        dict(h="Trộn hai dãy đã sắp xếp: merge", md=r'''
Bài toán con: có hai dãy **đã sắp xếp**, cần gộp thành một dãy đã sắp xếp. Nhận xét then chốt: phần
tử nhỏ nhất chưa lấy chắc chắn đang **đứng đầu** một trong hai dãy. Vậy chỉ cần so hai phần tử đứng
đầu, lấy cái nhỏ hơn cho vào kết quả, rồi lặp lại.

```python
def merge(left, right):
    res = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            res.append(left[i])
            i += 1
        else:
            res.append(right[j])
            j += 1
    res.extend(left[i:])     # phần còn lại của left (nếu có)
    res.extend(right[j:])    # phần còn lại của right (nếu có)
    return res
```

`i` và `j` là hai "con trỏ": chỉ số của phần tử nhỏ nhất chưa lấy trong `left` và trong `right`. Lấy
phần tử của dãy nào thì con trỏ của dãy đó tiến một bước. Với `merge([2, 7, 9], [3, 4, 10])`:

| So sánh | Lấy | res |
|---|---|---|
| 2 và 3 | 2 | `[2]` |
| 7 và 3 | 3 | `[2, 3]` |
| 7 và 4 | 4 | `[2, 3, 4]` |
| 7 và 10 | 7 | `[2, 3, 4, 7]` |
| 9 và 10 | 9 | `[2, 3, 4, 7, 9]` |

Lúc này `left` đã hết (`i` bằng 3) nên điều kiện của `while` sai và vòng lặp dừng. Vòng lặp dừng
ngay khi **một** dãy hết, nên dãy kia có thể còn thừa. Phần thừa đó đã có thứ tự và không nhỏ hơn
phần tử nào trong `res`, nên chỉ việc nối vào cuối: `right[2:]` là `[10]`, kết quả là
`[2, 3, 4, 7, 9, 10]`. Code gọi cả hai lệnh `extend` vì không biết trước dãy nào hết trước; nối một
list rỗng thì không đổi gì.

Mỗi phần tử được lấy đúng một lần, nên trộn hai dãy có tổng cộng n phần tử chỉ tốn cỡ n bước.

> ⚠️ `merge` không sắp xếp gì cả. Nó chỉ đúng khi **cả hai** dãy đầu vào đã được sắp xếp.
'''),
        dict(h="Merge Sort", md=r'''
Có `merge` rồi thì Merge Sort chỉ còn vài dòng:

```python
def merge_sort(arr):
    if len(arr) <= 1:        # dãy 0 hoặc 1 phần tử thì đã sắp xếp
        return arr
    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]
    sorted_left = merge_sort(left)
    sorted_right = merge_sort(right)
    return merge(sorted_left, sorted_right)
```

Đọc hàm theo ba câu hỏi:

1. **Khi nào dừng?** Dãy có 0 hoặc 1 phần tử thì đã có thứ tự, trả về luôn. Thiếu hai dòng đầu, hàm
   sẽ tự gọi mãi không dừng.
2. **Chia thế nào?** Cắt đôi tại `mid` bằng slicing.
3. **Ghép thế nào?** Gọi `merge_sort` cho từng nửa để có hai nửa đã sắp xếp, rồi `merge` chúng lại.

Khi đọc bước 3, cứ tin rằng `merge_sort(left)` trả về đúng `left` đã sắp xếp. Nó làm được vì `left`
ngắn hơn `arr`, và cứ ngắn dần thì sẽ chạm trường hợp dừng.

Với `[38, 27, 43, 3]`, việc chia đi xuống rồi việc trộn đi ngược lên:

```text
chia:   [38, 27, 43, 3]
        [38, 27]    [43, 3]
        [38] [27]   [43] [3]
trộn:   [27, 38]    [3, 43]
        [3, 27, 38, 43]
```

- Hàm **trả về list mới**, list gốc không đổi (slicing tạo bản sao). Phải viết `arr = merge_sort(arr)`.
- Bước trộn cần **bộ nhớ phụ** (list `res`).
- Độ phức tạp **O(n log n) trong mọi trường hợp**: mỗi lần chia làm độ dài còn một nửa nên có khoảng
  log₂(n) tầng chia (8 phần tử: 8 → 4 → 2 → 1 là 3 tầng), mỗi tầng trộn tổng cộng n phần tử.
'''),
        dict(h="Quick Sort và hàm partition", md=r'''
Việc chính của Quick Sort nằm ở hàm `partition`. Nhiệm vụ của nó: lấy một phần tử làm pivot rồi xếp
lại đoạn từ `low` đến `high` sao cho mọi phần tử `<= pivot` nằm bên trái pivot, mọi phần tử
`> pivot` nằm bên phải. Khi đó pivot đã đứng **đúng vị trí cuối cùng** của nó trong mảng đã sắp xếp.

```python
def partition(arr, low, high):
    pivot = arr[high]              # pivot là phần tử CUỐI của đoạn
    i = low - 1                    # ranh giới của vùng "<= pivot"
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]   # đặt pivot vào giữa
    return i + 1                   # vị trí cuối cùng của pivot
```

Hai biến chỉ số có vai trò khác nhau:

- `j` lần lượt duyệt mọi phần tử của đoạn, trừ pivot.
- `i` đánh dấu **ô cuối cùng của vùng "<= pivot"** nằm ở đầu đoạn. Ban đầu vùng này rỗng nên
  `i = low - 1`.

Gặp `arr[j] <= pivot` thì nới vùng thêm một ô (`i += 1`) rồi hoán đổi để đưa `arr[j]` vào ô đó. Gặp
phần tử lớn hơn pivot thì không làm gì.

Truy vết `partition(arr, 0, 5)` với `arr = [7, 2, 9, 4, 1, 5]`, `pivot = 5`, ban đầu `i = -1`:

| j | arr[j] | `<= 5`? | i | Mảng |
|---|---|---|---|---|
| 0 | 7 | không | -1 | `[7, 2, 9, 4, 1, 5]` |
| 1 | 2 | có | 0 | `[2, 7, 9, 4, 1, 5]` |
| 2 | 9 | không | 0 | `[2, 7, 9, 4, 1, 5]` |
| 3 | 4 | có | 1 | `[2, 4, 9, 7, 1, 5]` |
| 4 | 1 | có | 2 | `[2, 4, 1, 7, 9, 5]` |

Hết vòng lặp, vùng "<= pivot" là các ô 0 đến 2, còn ô `i + 1 = 3` là ô đầu tiên chứa phần tử lớn hơn
pivot. Hoán đổi `arr[3]` với pivot ở `arr[5]`: mảng thành `[2, 4, 1, 5, 9, 7]`. Hàm trả về `3`, là
**vị trí** (chỉ số) của pivot chứ không phải giá trị của nó.

Pivot `5` đã ở đúng vị trí cuối cùng; bên trái đều `<= 5`, bên phải đều `> 5`.

> ⚠️ `partition` chưa sắp xếp hai phía: `[2, 4, 1]` và `[9, 7]` vẫn lộn xộn. Việc đó dành cho các lời
> gọi đệ quy ở mục sau.
'''),
        dict(h="quickSort đệ quy và trường hợp tệ nhất", md=r'''
Sau `partition`, pivot đã đứng đúng chỗ và không phần tử nào cần vượt qua nó nữa. Việc còn lại là
sắp xếp phía trái và phía phải, mỗi phía bằng **chính cách đó**:

```python
def quickSort(arr, low, high):
    if low < high:                       # đoạn có từ 2 phần tử trở lên
        pi = partition(arr, low, high)
        quickSort(arr, low, pi - 1)      # phía trái pivot
        quickSort(arr, pi + 1, high)     # phía phải pivot

a = [7, 2, 9, 4, 1, 5]
quickSort(a, 0, len(a) - 1)
print(a)                                 # [1, 2, 4, 5, 7, 9]
```

- `pi` là vị trí của pivot. Hai lời gọi đệ quy nhận đoạn từ `low` đến `pi - 1` và từ `pi + 1` đến
  `high`: cả hai **không chứa ô `pi`**, vì pivot đã xong.
- `if low < high` nghĩa là đoạn có từ 2 phần tử trở lên. Đoạn có 0 hoặc 1 phần tử thì đã có thứ tự,
  hàm không làm gì: đó là chỗ đệ quy dừng.

Với mảng `a` ở trên, mỗi dòng dưới đây là một lần `partition`:

```text
[7, 2, 9, 4, 1, 5]   pivot 5   ->   [2, 4, 1]  5  [9, 7]
[2, 4, 1]            pivot 1   ->   1  [4, 2]
[4, 2]               pivot 2   ->   2  [4]
[9, 7]               pivot 7   ->   7  [9]
```

Quick Sort sắp xếp **tại chỗ** và trả về `None`: gọi `quickSort(a, 0, len(a) - 1)` rồi dùng tiếp `a`.

Tốc độ phụ thuộc vào việc pivot chia đoạn đều hay lệch:

- Tốt nhất và trung bình: **O(n log n)**, khi pivot chia mảng thành hai phần gần bằng nhau. Lúc đó
  cũng chỉ có khoảng log₂(n) tầng như Merge Sort.
- Tệ nhất: **O(n²)**, khi pivot luôn là phần tử lớn nhất hoặc nhỏ nhất của đoạn. Một phía rỗng, phía
  kia chỉ ngắn đi một phần tử, nên có gần n tầng thay vì log₂(n). Với pivot là phần tử cuối, điều
  này xảy ra khi mảng **đã sắp xếp sẵn** (tăng hoặc giảm dần): mỗi lần partition chỉ tách ra được
  đúng một phần tử.
'''),
        dict(h="Bảng so sánh năm thuật toán sắp xếp", md=r'''
Bảng dưới gộp ba thuật toán của ngày 16 với hai thuật toán hôm nay (TB là trung bình).

| Thuật toán | Độ phức tạp | Ổn định? | Đặc điểm chính | Khi nên dùng |
|---|---|---|---|---|
| Bubble | Tốt nhất O(n); TB, tệ nhất O(n²) | Có | Đơn giản; rất nhiều so sánh và hoán đổi | Ví dụ học thuật, dữ liệu rất nhỏ |
| Selection | Luôn O(n²) | Không | Ít hoán đổi hơn Bubble; luôn quét hết | Chi phí hoán đổi cao, n nhỏ |
| Insertion | Tốt nhất O(n); TB, tệ nhất O(n²) | Có | Hiệu quả khi dữ liệu gần sắp xếp | Danh sách nhỏ, gần sắp xếp; bước con trong thuật toán lai |
| Merge | Luôn O(n log n) | Có | Chia để trị; cần bộ nhớ phụ cho bước trộn | Cần hiệu năng ổn định, dữ liệu rất lớn |
| Quick | Tốt nhất, TB O(n log n); tệ nhất O(n²) | Tùy cài đặt | Rất nhanh trong thực tế; phụ thuộc cách chọn pivot | Sắp xếp trong bộ nhớ, hiệu năng cao cho đa số trường hợp |

Hai mức độ phức tạp cách nhau rất xa khi dữ liệu lớn: với n = 1000, n² là 1.000.000 còn n log₂ n
chỉ khoảng 10.000.

Không thuật toán nào thắng ở mọi mặt. Quick thường nhanh nhất trong thực tế và không cần bộ nhớ phụ
cho bước trộn, nhưng có trường hợp tệ nhất O(n²). Merge luôn O(n log n) nhưng tốn thêm bộ nhớ.

Thông điệp của slide: Bubble, Selection, Insertion dễ hiểu, hợp để học và minh họa; Merge và Quick
hiệu quả với dữ liệu lớn. Hãy **chọn thuật toán theo bối cảnh**, cân bằng giữa đơn giản và hiệu năng.
'''),
    ],
    pitfalls=[
        r'''`merge_sort` **trả về list mới** và không sửa list gốc; `quickSort` sửa **tại chỗ** và trả về `None`. Gọi `merge_sort(a)` mà không gán kết quả thì `a` vẫn như cũ.''',
        r'''Quên hai lệnh `res.extend(left[i:])` và `res.extend(right[j:])` ở cuối `merge`: phần còn lại của dãy dài hơn bị mất.''',
        r'''`merge` chỉ đúng khi hai dãy đầu vào đã sắp xếp. Trộn `[5, 1]` với `[2, 4]` cho `[2, 4, 5, 1]`, không phải dãy đã sắp xếp.''',
        r'''Trong `partition`, `i` bắt đầu từ `low - 1` (không phải `low`), vòng `for j` dừng **trước** `high`, và lần hoán đổi cuối là `arr[i + 1]` với `arr[high]`.''',
        r'''Hai lời gọi đệ quy của Quick Sort là `(low, pi - 1)` và `(pi + 1, high)`, **không** chứa `pi`. Nếu vẫn đưa `pi` vào, đoạn có thể không nhỏ đi và đệ quy không dừng.''',
        r'''Quick Sort không phải lúc nào cũng O(n log n): tệ nhất là O(n²). Thuật toán luôn O(n log n) là Merge Sort, đổi lại nó cần bộ nhớ phụ.''',
        r'''Thiếu trường hợp dừng `if len(arr) <= 1: return arr` trong `merge_sort` thì hàm gọi chính nó mãi và gây `RecursionError`.''',
    ],
    quiz=[
        dict(id="d17-q01", topic="algo", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def merge(left, right):
    res = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            res.append(left[i])
            i += 1
        else:
            res.append(right[j])
            j += 1
    res.extend(left[i:])
    res.extend(right[j:])
    return res

print(merge([1, 5, 8], [2, 3, 9, 10]))
''',
             options=["[1, 2, 3, 5, 8, 9, 10]", "[1, 5, 8, 2, 3, 9, 10]", "[1, 2, 3, 5, 8]", "[1, 2, 5, 3, 8, 9, 10]"],
             answer=0, verify="stdout",
             explain=r'''Mỗi bước lấy phần tử nhỏ hơn trong hai phần tử đầu: 1, 2, 3, 5, 8. Khi `left` hết, `extend` nối phần còn lại `[9, 10]` của `right`. Phương án `[1, 2, 3, 5, 8]` là kết quả nếu quên hai lệnh `extend`.'''),
        dict(id="d17-q02", topic="algo", type="output",
             q="Gọi `merge` với hai dãy **chưa sắp xếp**. Đoạn code sau in ra gì?",
             code=r'''
def merge(left, right):
    res = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            res.append(left[i])
            i += 1
        else:
            res.append(right[j])
            j += 1
    res.extend(left[i:])
    res.extend(right[j:])
    return res

print(merge([5, 1], [2, 4]))
''',
             options=["[2, 4, 5, 1]", "[1, 2, 4, 5]", "[5, 1, 2, 4]", "[2, 5, 1, 4]"],
             answer=0, verify="stdout",
             explain=r'''So sánh 5 với 2: lấy 2. So sánh 5 với 4: lấy 4. `right` hết nên nối phần còn lại của `left` là `[5, 1]`. `merge` không tự sắp xếp; nó giả định hai đầu vào đã có thứ tự.'''),
        dict(id="d17-q03", topic="algo", type="output",
             q="Đây là bước chia đầu tiên của Merge Sort. Đoạn code in ra gì?",
             code=r'''
arr = [38, 27, 43, 3, 9]
mid = len(arr) // 2
left = arr[:mid]
right = arr[mid:]
print(left, right)
''',
             options=["[38, 27] [43, 3, 9]", "[38, 27, 43] [3, 9]", "[38, 27] [3, 9]", "[27, 38] [3, 9, 43]"],
             answer=0, verify="stdout",
             explain=r'''`mid = 5 // 2 = 2`. `arr[:2]` là hai phần tử đầu, `arr[2:]` là ba phần tử còn lại. Bước chia chỉ cắt mảng, chưa sắp xếp gì; phần tử ở vị trí `mid` thuộc nửa phải.'''),
        dict(id="d17-q04", topic="algo", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

a = [8, 3, 6, 1, 5]
print(partition(a, 0, len(a) - 1), a)
''',
             options=["2 [3, 1, 5, 8, 6]", "2 [1, 3, 5, 6, 8]", "4 [8, 3, 6, 1, 5]", "3 [3, 1, 6, 5, 8]"],
             answer=0, verify="stdout",
             explain=r'''`pivot = 5`. `j = 1`: 3 `<=` 5 nên đổi với `a[0]` thành `[3, 8, 6, 1, 5]`. `j = 3`: 1 `<=` 5 nên đổi với `a[1]` thành `[3, 1, 6, 8, 5]`. Cuối cùng đổi `a[2]` với pivot: `[3, 1, 5, 8, 6]`, trả về 2. Hai phía của pivot chưa được sắp xếp.'''),
        dict(id="d17-q05", topic="algo", type="output",
             q="Gọi `partition` trên một mảng **đã sắp xếp**. Đoạn code sau in ra gì?",
             code=r'''
def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

a = [1, 2, 3, 4]
print(partition(a, 0, 3), a)
''',
             options=["3 [1, 2, 3, 4]", "0 [1, 2, 3, 4]", "2 [1, 2, 3, 4]", "3 [4, 1, 2, 3]"],
             answer=0, verify="stdout",
             explain=r'''Pivot `4` là phần tử lớn nhất nên mọi phần tử đều `<= pivot`, pivot giữ nguyên ở chỉ số 3. Phía trái có 3 phần tử, phía phải rỗng: đây là kiểu chia lệch dẫn đến trường hợp tệ nhất O(n²) của Quick Sort.'''),
        dict(id="d17-q06", topic="algo", type="concept",
             q="Với cách chọn pivot là **phần tử cuối** như slide, Quick Sort rơi vào trường hợp tệ nhất O(n²) khi nào?",
             options=["Mảng đã được sắp xếp sẵn", "Mảng có thứ tự ngẫu nhiên",
                      "Mảng có số phần tử là lũy thừa của 2", "Mảng có ít hơn 10 phần tử"], answer=0,
             explain=r'''Khi mảng đã sắp xếp, phần tử cuối luôn là lớn nhất (hoặc nhỏ nhất) của đoạn, nên mỗi lần `partition` chỉ tách ra được một phần tử. Số tầng đệ quy thành n thay vì log n, tổng công việc là O(n²).'''),
        dict(id="d17-q07", topic="algo", type="concept",
             q="Độ phức tạp thời gian của Merge Sort là gì?",
             options=["O(n log n) trong mọi trường hợp", "Tốt nhất O(n), tệ nhất O(n²)",
                      "Tốt nhất O(n log n), tệ nhất O(n²)", "O(n²) trong mọi trường hợp"], answer=0,
             explain=r'''Merge Sort luôn chia đôi rồi trộn, không phụ thuộc thứ tự dữ liệu, nên luôn là O(n log n). "Tốt nhất O(n log n), tệ nhất O(n²)" là Quick Sort; "tốt nhất O(n), tệ nhất O(n²)" là Bubble và Insertion.'''),
        dict(id="d17-q08", topic="algo", type="concept",
             q="Theo bảng so sánh của slide, điểm trừ chính của Merge Sort là gì?",
             options=["Cần bộ nhớ phụ cho bước trộn", "Không ổn định",
                      "Tệ nhất là O(n²)", "Phụ thuộc vào cách chọn pivot"], answer=0,
             explain=r'''Bước trộn phải tạo list mới (`res`), nên Merge Sort tốn thêm bộ nhớ. Slide ghi Merge Sort ổn định và luôn O(n log n). Phụ thuộc pivot là đặc điểm của Quick Sort.'''),
        dict(id="d17-q09", topic="algo", type="concept",
             q="Ba bước của Merge Sort theo đúng thứ tự là gì?",
             options=["Divide (chia) → Conquer (sắp xếp từng nửa) → Merge (trộn)",
                      "Merge (trộn) → Divide (chia) → Conquer (sắp xếp từng nửa)",
                      "Conquer (sắp xếp từng nửa) → Merge (trộn) → Divide (chia)",
                      "Divide (chia) → Merge (trộn) → Conquer (sắp xếp từng nửa)"], answer=0,
             explain=r'''Chia dãy thành hai nửa, sắp xếp từng nửa bằng chính Merge Sort, rồi trộn hai nửa đã sắp xếp. Phải sắp xếp xong hai nửa thì bước trộn mới cho kết quả đúng.'''),
        dict(id="d17-q10", topic="algo", type="output",
             q="Với `merge_sort` cài đặt như slide, đoạn code sau in ra gì?",
             code=r'''
a = [4, 1, 3]
b = merge_sort(a)
print(a, b)
''',
             options=["[4, 1, 3] [1, 3, 4]", "[1, 3, 4] [1, 3, 4]", "[1, 3, 4] None", "[4, 1, 3] None"],
             answer=0,
             check=r'''
def merge(left, right):
    res = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            res.append(left[i])
            i += 1
        else:
            res.append(right[j])
            j += 1
    res.extend(left[i:])
    res.extend(right[j:])
    return res

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]
    return merge(merge_sort(left), merge_sort(right))

a = [4, 1, 3]
b = merge_sort(a)
print(a, b)
''',
             explain=r'''`merge_sort` làm việc trên các bản sao tạo bởi slicing và **trả về list mới**; list gốc `a` không đổi. Muốn `a` được sắp xếp phải viết `a = merge_sort(a)`.'''),
        dict(id="d17-q11", topic="algo", type="output",
             q="Với `partition` và `quickSort` cài đặt như slide, đoạn code sau in ra gì?",
             code=r'''
a = [4, 1, 3]
b = quickSort(a, 0, len(a) - 1)
print(a, b)
''',
             options=["[1, 3, 4] None", "[4, 1, 3] [1, 3, 4]", "[1, 3, 4] [1, 3, 4]", "[4, 1, 3] None"],
             answer=0,
             check=r'''
def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def quickSort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quickSort(arr, low, pi - 1)
        quickSort(arr, pi + 1, high)

a = [4, 1, 3]
b = quickSort(a, 0, len(a) - 1)
print(a, b)
''',
             explain=r'''Ngược với Merge Sort, `quickSort` hoán đổi phần tử ngay trong list được truyền vào (sắp xếp tại chỗ) và không có `return`, nên `a` thành `[1, 3, 4]` còn `b` là `None`.'''),
        dict(id="d17-q12", topic="algo", type="concept",
             q="Merge Sort chia đôi một mảng **8 phần tử**. Cần bao nhiêu tầng chia để mọi mảng con chỉ còn 1 phần tử?",
             options=["3", "4", "8", "7"], answer=0,
             check=r'''
n, tang = 8, 0
while n > 1:
    n //= 2
    tang += 1
print(tang)
''',
             explain=r'''8 → 4 → 2 → 1: ba lần chia đôi, tức log₂(8) = 3 tầng. Mỗi tầng trộn tổng cộng n phần tử nên toàn bộ là O(n log n). Số 7 là tổng số lần gọi `merge`, không phải số tầng.'''),
        dict(id="d17-q13", topic="algo", type="fill",
             q="Điền hai chỗ `____` (theo thứ tự) để hoàn thành `quickSort` của slide.",
             code=r'''
def quickSort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quickSort(arr, low, ____)
        quickSort(arr, ____, high)
''',
             options=["pi - 1 rồi pi + 1", "pi rồi pi + 1", "pi - 1 rồi pi", "pi rồi pi"], answer=0,
             explain=r'''Sau `partition`, pivot đã nằm đúng vị trí `pi` nên không cần đưa vào lời gọi nào nữa: phía trái là `low..pi - 1`, phía phải là `pi + 1..high`. Nếu vẫn chứa `pi`, đoạn có thể không nhỏ đi và đệ quy không dừng.'''),
        dict(id="d17-q14", topic="algo", type="concept",
             q="Cần sắp xếp một tập dữ liệu **rất lớn** và muốn thời gian chạy **ổn định**, không có trường hợp xấu bất ngờ; chấp nhận tốn thêm bộ nhớ. Theo bảng so sánh, nên chọn thuật toán nào?",
             options=["Merge Sort", "Quick Sort", "Insertion Sort", "Selection Sort"], answer=0,
             explain=r'''Slide ghi Merge Sort dùng "khi cần hiệu năng ổn định, dữ liệu rất lớn": luôn O(n log n), đổi lại cần bộ nhớ phụ. Quick Sort thường rất nhanh nhưng có trường hợp tệ nhất O(n²).'''),
        dict(id="d17-q15", topic="algo", type="concept",
             q="Trong bảng so sánh của slide, thuật toán nào được ghi tính ổn định là **tùy cài đặt**?",
             options=["Quick Sort", "Merge Sort", "Bubble Sort", "Selection Sort"], answer=0,
             explain=r'''Bảng ghi: Bubble, Insertion, Merge ổn định; Selection không ổn định; Quick Sort tùy cài đặt (phụ thuộc cách phân hoạch).'''),
        dict(id="d17-q16", topic="algo", type="bug",
             q="Một bạn viết Merge Sort nhưng **quên trường hợp dừng**. Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
def merge_sort(arr):
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return left + right

print(merge_sort([3, 1, 2]))
''',
             options=["Lỗi RecursionError", "In ra [1, 2, 3]", "In ra [3, 1, 2]", "Lỗi IndexError"], answer=0,
             verify="error:RecursionError",
             explain=r'''Không có `if len(arr) <= 1: return arr` nên hàm tiếp tục gọi chính nó cả với list rỗng, không bao giờ dừng. Python chặn lại bằng `RecursionError: maximum recursion depth exceeded`.'''),
    ],
    exercises=[
        dict(id="d17-e01", topic="algo", level=1, mode="function",
             title="Trộn hai danh sách đã sắp xếp",
             recap=r'''
Bước **Merge** của Merge Sort trộn hai dãy **đã sắp xếp** thành một dãy sắp xếp: giữ hai chỉ số
`i` (cho dãy trái) và `j` (cho dãy phải), mỗi bước so sánh `left[i]` với `right[j]`, đưa phần tử
nhỏ hơn vào kết quả rồi tăng chỉ số của dãy đó.

Khi một dãy đã hết, dãy kia **còn dư** một đoạn đã sắp xếp: nối nguyên đoạn đó vào cuối bằng
`res.extend(left[i:])` và `res.extend(right[j:])`. Bước trộn cần thêm một list mới (bộ nhớ phụ).
''',
             example=r'''
Đếm số phần tử **chung** của hai list tăng dần, không trùng lặp, cũng bằng hai chỉ số:

```python
def dem_chung(a, b):
    i = j = dem = 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:        # cùng giá trị: đếm và tiến cả hai
            dem += 1
            i += 1
            j += 1
        elif a[i] < b[j]:       # bên nào nhỏ hơn thì tiến bên đó
            i += 1
        else:
            j += 1
    return dem

print(dem_chung([1, 3, 5, 8], [2, 3, 8, 9]))    # 2 (số 3 và số 8)
```

Bài dưới đây dùng đúng kiểu "hai chỉ số cùng tiến", nhưng thay vì đếm thì đưa phần tử nhỏ hơn vào
list kết quả, và đừng quên phần còn dư sau vòng lặp.
''',
             statement=r'''
Viết hàm `tron(a, b)` nhận hai list `a` và `b` **đã sắp xếp tăng dần**, trả về một **list mới** chứa
mọi phần tử của cả hai, cũng theo thứ tự tăng dần. Không sửa `a` và `b`.

Ví dụ: `tron([1, 5, 8], [2, 3, 9, 10])` trả về `[1, 2, 3, 5, 8, 9, 10]`.

Đây chính là bước *Merge* của Merge Sort. Hãy tự viết bằng hai chỉ số `i`, `j`; không dùng `sort`
hay `sorted`.
''',
             starter=r'''
def tron(a, b):
    """Trộn hai list đã sắp xếp tăng dần thành một list mới đã sắp xếp.

    Tham số:
        a, b (list): hai list đã sắp xếp tăng dần, có thể rỗng.
    Trả về:
        list: list mới gồm mọi phần tử của a và b, tăng dần.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def tron(a, b):
    """Trộn hai list đã sắp xếp tăng dần thành một list mới đã sắp xếp."""
    res = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            res.append(a[i])
            i += 1
        else:
            res.append(b[j])
            j += 1
    res.extend(a[i:])       # phần còn lại của a (nếu có)
    res.extend(b[j:])       # phần còn lại của b (nếu có)
    return res
''',
             hints=["Dùng hai chỉ số `i` cho `a`, `j` cho `b`, cùng bắt đầu từ 0, và một list kết quả rỗng.",
                    "Lặp `while i < len(a) and j < len(b)`: so sánh `a[i]` với `b[j]`, thêm phần tử nhỏ hơn vào kết quả rồi tăng chỉ số tương ứng.",
                    "Sau vòng lặp, một trong hai list còn dư: nối nốt bằng `res.extend(a[i:])` và `res.extend(b[j:])`."],
             tests=[dict(call="tron([1, 5, 8], [2, 3, 9, 10])", expect="[1, 2, 3, 5, 8, 9, 10]"),
                    dict(call="tron([], [1, 2])", expect="[1, 2]"),
                    dict(call="tron([1, 2], [])", expect="[1, 2]"),
                    dict(call="tron([], [])", expect="[]"),
                    dict(call="tron([1, 1, 2], [1, 3])", expect="[1, 1, 1, 2, 3]"),
                    dict(call="tron([5], [1])", expect="[1, 5]"),
                    dict(call="tron([7, 8, 9], [1, 2, 3])", expect="[1, 2, 3, 7, 8, 9]"),
                    dict(setup="a = [1, 3]\nb = [2]", call="tron(a, b)", after="(a, b)", expect="([1, 3], [2])")]),
        dict(id="d17-e02", topic="algo", level=2, mode="function",
             title="Merge Sort hoàn chỉnh",
             recap=r'''
**Merge Sort** dùng **chia để trị** với ba bước:

1. *Divide*: chia dãy thành hai nửa tại `mid = len(arr) // 2`.
2. *Conquer*: sắp xếp từng nửa bằng chính `merge_sort` (gọi đệ quy).
3. *Merge*: trộn hai nửa đã sắp xếp.

Trường hợp dừng: dãy có 0 hoặc 1 phần tử thì đã sắp xếp sẵn. Slicing `arr[:mid]` tạo list mới nên
list gốc không bị sửa. Độ phức tạp O(n log n) trong mọi trường hợp.
''',
             example=r'''
Tính tổng một list bằng cùng khung "chia đôi rồi kết hợp":

```python
def tong_chia_doi(arr):
    if len(arr) == 0:            # trường hợp dừng
        return 0
    if len(arr) == 1:
        return arr[0]
    mid = len(arr) // 2
    trai = tong_chia_doi(arr[:mid])     # giải nửa trái
    phai = tong_chia_doi(arr[mid:])     # giải nửa phải
    return trai + phai                  # kết hợp hai kết quả

print(tong_chia_doi([4, 1, 7, 2, 5]))   # 19
```

Merge Sort có đúng khung này; chỉ khác ở bước kết hợp: thay `trai + phai` bằng việc **trộn** hai
nửa đã sắp xếp.
''',
             statement=r'''
Viết hàm `merge_sort(arr)` trả về một **list mới** chứa các phần tử của `arr` theo thứ tự tăng dần,
bằng thuật toán Merge Sort:

1. Nếu `arr` có 0 hoặc 1 phần tử thì nó đã được sắp xếp.
2. Ngược lại, chia `arr` thành hai nửa tại `mid = len(arr) // 2`, gọi `merge_sort` trên từng nửa.
3. Trộn hai nửa đã sắp xếp bằng hàm `tron(a, b)` (chép lại từ bài 1).

List `arr` ban đầu **không được thay đổi**. Không dùng `sort` hay `sorted`.

Ví dụ: `merge_sort([38, 27, 43, 3, 9, 82, 10])` trả về `[3, 9, 10, 27, 38, 43, 82]`.
''',
             starter=r'''
def tron(a, b):
    """Trộn hai list đã sắp xếp tăng dần thành một list mới đã sắp xếp."""
    # Chép lại lời giải bài 1 của bạn vào đây
    pass


def merge_sort(arr):
    """Trả về list mới gồm các phần tử của arr theo thứ tự tăng dần. Không sửa arr."""
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def tron(a, b):
    """Trộn hai list đã sắp xếp tăng dần thành một list mới đã sắp xếp."""
    res = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            res.append(a[i])
            i += 1
        else:
            res.append(b[j])
            j += 1
    res.extend(a[i:])
    res.extend(b[j:])
    return res


def merge_sort(arr):
    """Trả về list mới gồm các phần tử của arr theo thứ tự tăng dần. Không sửa arr."""
    if len(arr) <= 1:               # trường hợp dừng
        return arr[:]
    mid = len(arr) // 2
    trai = merge_sort(arr[:mid])    # sắp xếp nửa trái
    phai = merge_sort(arr[mid:])    # sắp xếp nửa phải
    return tron(trai, phai)
''',
             hints=["Trường hợp dừng viết đầu tiên: `if len(arr) <= 1: return arr[:]`.",
                    "Chia bằng slicing: `arr[:mid]` và `arr[mid:]`. Slicing tạo list mới nên list gốc không bị sửa.",
                    "Thân hàm chỉ cần ba dòng sau trường hợp dừng: sắp xếp nửa trái, sắp xếp nửa phải (đều bằng `merge_sort`), rồi `return tron(trai, phai)`."],
             tests=[dict(call="merge_sort([38, 27, 43, 3, 9, 82, 10])", expect="[3, 9, 10, 27, 38, 43, 82]"),
                    dict(call="merge_sort([])", expect="[]"),
                    dict(call="merge_sort([5])", expect="[5]"),
                    dict(call="merge_sort([2, 1])", expect="[1, 2]"),
                    dict(call="merge_sort([3, 1, 3, 2, 1])", expect="[1, 1, 2, 3, 3]"),
                    dict(setup="a = [4, 1, 3]", call="merge_sort(a)", after="a", expect="[4, 1, 3]"),
                    dict(call="merge_sort(['chi', 'an', 'binh'])", expect="['an', 'binh', 'chi']"),
                    dict(call="merge_sort(list(range(500, 0, -1))) == list(range(1, 501))", expect="True",
                         label="merge_sort trên 500 số xếp ngược cho đúng 1..500")]),
        dict(id="d17-e03", topic="algo", level=3, mode="function",
             title="Quick Sort tại chỗ",
             recap=r'''
**Quick Sort** cũng chia để trị: chọn **pivot** (slide chọn phần tử cuối `arr[high]`), **phân
hoạch** đoạn sao cho phần tử `<= pivot` sang trái, phần tử `> pivot` sang phải, rồi gọi đệ quy
cho hai phía của pivot. Dừng khi đoạn còn 0 hoặc 1 phần tử (`low >= high`).

Trong `partition`, biến `i` đánh dấu **ranh giới** của vùng "`<= pivot`": bắt đầu từ `low - 1`,
mỗi lần gặp `arr[j] <= pivot` thì tăng `i` rồi hoán đổi. Cuối cùng pivot được đưa về vị trí
`i + 1`. Trung bình O(n log n), tệ nhất O(n²) (ví dụ dãy đã sắp xếp sẵn).
''',
             example=r'''
Gom tất cả số **âm** về đầu list, tại chỗ, bằng đúng kỹ thuật "ranh giới `i`" của `partition`:

```python
def don_so_am(arr):
    i = -1                              # vùng số âm hiện là rỗng
    for j in range(len(arr)):
        if arr[j] < 0:                  # gặp số âm: nới vùng ra một ô rồi hoán đổi vào
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    return i + 1                        # số lượng số âm

a = [3, -1, 4, -5, -2, 6]
print(don_so_am(a), a)                  # 3 [-1, -5, -2, 3, 4, 6]
```

`partition` của bài dưới đây làm y hệt, chỉ thay điều kiện bằng `arr[j] <= pivot`, duyệt trong
đoạn `low..high - 1`, và kết thúc bằng một lần hoán đổi đưa pivot vào giữa.
''',
             statement=r'''
Cài đặt Quick Sort theo đúng lược đồ của slide, gồm hai hàm:

**`partition(arr, low, high)`** phân hoạch đoạn `arr[low..high]` (tính cả hai đầu):

- Chọn `pivot = arr[high]`.
- Sắp lại đoạn sao cho các phần tử `<= pivot` nằm bên trái pivot, các phần tử `> pivot` nằm bên phải.
- Trả về chỉ số cuối cùng của pivot. Phần tử ngoài đoạn `low..high` không được đổi.

**`quick_sort(arr, low, high)`** sắp xếp tăng dần đoạn `arr[low..high]` **tại chỗ** bằng cách gọi
`partition` rồi gọi đệ quy cho hai phía của pivot. Hàm không trả về gì. Nếu `low >= high` thì
không làm gì.

Ví dụ:

```python
a = [8, 3, 6, 1, 5]
p = partition(a, 0, 4)      # p == 2, a[2] == 5, bên trái là 3 và 1, bên phải là 8 và 6
b = [10, 7, 8, 9, 1, 5]
quick_sort(b, 0, len(b) - 1)
print(b)                    # [1, 5, 7, 8, 9, 10]
```

Không dùng `sort` hay `sorted`.
''',
             starter=r'''
def partition(arr, low, high):
    """Phân hoạch arr[low..high] quanh pivot = arr[high]; trả về chỉ số cuối cùng của pivot."""
    # Viết code của bạn ở đây
    pass


def quick_sort(arr, low, high):
    """Sắp xếp tăng dần đoạn arr[low..high] tại chỗ. Không trả về gì."""
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def partition(arr, low, high):
    """Phân hoạch arr[low..high] quanh pivot = arr[high]; trả về chỉ số cuối cùng của pivot."""
    pivot = arr[high]
    i = low - 1                         # ranh giới của vùng "<= pivot"
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]   # đưa pivot vào giữa hai vùng
    return i + 1


def quick_sort(arr, low, high):
    """Sắp xếp tăng dần đoạn arr[low..high] tại chỗ. Không trả về gì."""
    if low < high:
        pi = partition(arr, low, high)
        quick_sort(arr, low, pi - 1)    # phía trái pivot
        quick_sort(arr, pi + 1, high)   # phía phải pivot
''',
             hints=["Trong `partition`: `pivot = arr[high]`, `i = low - 1`, rồi duyệt `j` từ `low` tới `high - 1`. Gặp `arr[j] <= pivot` thì tăng `i` và hoán đổi `arr[i]` với `arr[j]`.",
                    "Hết vòng lặp, hoán đổi `arr[i + 1]` với `arr[high]` để pivot nằm giữa hai vùng, rồi `return i + 1`.",
                    "`quick_sort`: chỉ làm việc khi `low < high`. Gọi `pi = partition(...)`, sau đó đệ quy trên `(low, pi - 1)` và `(pi + 1, high)`."],
             tests=[dict(setup="a = [8, 3, 6, 1, 5]\np = partition(a, 0, 4)",
                         after="(p, a[p], sorted(a[:p]), sorted(a[p + 1:]))", expect="(2, 5, [1, 3], [6, 8])",
                         label="partition([8, 3, 6, 1, 5], 0, 4): chỉ số trả về, pivot, hai phía của pivot"),
                    dict(setup="a = [9, 7, 2, 8, 4, 1]\np = partition(a, 1, 4)",
                         after="(p, a[p], a[0], a[5], sorted(a[1:p]), sorted(a[p + 1:5]))",
                         expect="(2, 4, 9, 1, [2], [7, 8])",
                         label="partition([9, 7, 2, 8, 4, 1], 1, 4): chỉ phân hoạch đoạn 1..4, không đụng a[0] và a[5]"),
                    dict(setup="a = [1, 2, 3, 4]\np = partition(a, 0, 3)", after="(p, a[p], sorted(a))",
                         expect="(3, 4, [1, 2, 3, 4])",
                         label="partition([1, 2, 3, 4], 0, 3): pivot là phần tử lớn nhất"),
                    dict(setup="a = [5, 9, 7, 2]\np = partition(a, 0, 3)", after="(p, a[p], sorted(a[p + 1:]))",
                         expect="(0, 2, [5, 7, 9])",
                         label="partition([5, 9, 7, 2], 0, 3): pivot là phần tử nhỏ nhất"),
                    dict(setup="a = [10, 7, 8, 9, 1, 5]", call="quick_sort(a, 0, len(a) - 1)", after="a",
                         expect="[1, 5, 7, 8, 9, 10]"),
                    dict(setup="a = [3, 1, 3, 2, 1]", call="quick_sort(a, 0, len(a) - 1)", after="a",
                         expect="[1, 1, 2, 3, 3]"),
                    dict(setup="a = []", call="quick_sort(a, 0, -1)", after="a", expect="[]"),
                    dict(setup="a = [5, 4, 3, 2, 1]", call="quick_sort(a, 1, 3)", after="a", expect="[5, 2, 3, 4, 1]"),
                    dict(setup="a = [(i * 37) % 101 for i in range(101)]", call="quick_sort(a, 0, 100)",
                         after="a == list(range(101))", expect="True",
                         label="quick_sort trên 101 số xáo trộn cho đúng 0..100"),
                    dict(call="quick_sort([2, 1], 0, 1)", expect="None")]),
    ],
)
