from genlib import run, options

BANK = dict(
    topic="algo",
    recap=r'''
**Tìm kiếm.** Hai yếu tố khi chọn thuật toán: danh sách **đã sắp xếp chưa**, phần tử **duy nhất
hay trùng lặp**.

| | Tìm kiếm tuyến tính | Tìm kiếm nhị phân |
|---|---|---|
| Loại | Tuần tự: duyệt từng phần tử | Theo khoảng: chia đôi đoạn đang xét |
| Điều kiện | Không cần sắp xếp | **Bắt buộc** đã sắp xếp |
| Độ phức tạp | O(n) | O(log n) |
| Không tìm thấy | Trả về `-1` | Trả về `-1` |

Tìm kiếm nhị phân: `left, right = 0, len(arr) - 1`; lặp `while left <= right`; `mid = (left + right) // 2`;
bằng thì trả về `mid`, nhỏ hơn thì `left = mid + 1`, lớn hơn thì `right = mid - 1`.

**Sắp xếp.** Nhóm dựa trên so sánh (Bubble, Selection, Insertion, Merge, Quick), nhóm không so
sánh (Counting, Radix), thuật toán lai (IntroSort = Quick + Heap + Insertion).

| Thuật toán | Ý tưởng | Tốt nhất | Tệ nhất | Ổn định |
|---|---|---|---|---|
| Bubble | Hoán đổi cặp kề nhau sai thứ tự; lớn nhất nổi về cuối; có cờ `swapped` | O(n) | O(n²) | Có |
| Selection | Chọn nhỏ nhất của phần chưa sắp, đưa lên đầu phần đó | O(n²) | O(n²) | Không |
| Insertion | Chèn từng phần tử vào đoạn đầu đã sắp xếp | O(n) | O(n²) | Có |
| Merge | Chia đôi, sắp từng nửa, trộn; cần bộ nhớ phụ | O(n log n) | O(n log n) | Có |
| Quick | Chọn pivot (slide: phần tử cuối), phân hoạch, đệ quy hai phía | O(n log n) | O(n²) | Tùy cài đặt |

**Ổn định** nghĩa là các phần tử bằng nhau giữ nguyên thứ tự ban đầu. Bubble, Selection, Insertion
dễ hiểu, hợp để học và dữ liệu nhỏ; Merge, Quick dùng cho dữ liệu lớn. Insertion hiệu quả khi mảng
gần như đã sắp xếp. Quick Sort pivot cuối rơi vào O(n²) khi mảng đã sắp xếp sẵn.
''',
    examples=[
        dict(title="Truy vết tìm kiếm nhị phân khi không tìm thấy", md=r'''
**Đề:** Tìm `value = 10` trong `arr = [3, 8, 12, 17, 21, 25, 30]` bằng `binary_search` của slide.
Những giá trị `mid` nào được xét, và vòng lặp dừng khi `left`, `right` bằng bao nhiêu?

**Cách làm:** mỗi dòng của bảng là một lần lặp; tính `mid = (left + right) // 2` rồi so `arr[mid]` với 10.

| `left` | `right` | `mid` | `arr[mid]` | So với 10 | Cập nhật |
|---|---|---|---|---|---|
| 0 | 6 | 3 | 17 | lớn hơn | `right = 2` |
| 0 | 2 | 1 | 8 | nhỏ hơn | `left = 2` |
| 2 | 2 | 2 | 12 | lớn hơn | `right = 1` |

Lúc này `left = 2 > right = 1` nên điều kiện `left <= right` sai, vòng lặp dừng và hàm trả về `-1`.

**Đáp án:** các `mid` là 3, 1, 2; dừng khi `left = 2`, `right = 1`. Để ý dòng thứ ba: đoạn chỉ còn
**một** phần tử (`left == right`) vẫn được xét, đó là lý do điều kiện là `<=` chứ không phải `<`.
'''),
        dict(title="Phân biệt ba thuật toán qua lượt đầu tiên", md=r'''
**Đề:** Với `arr = [5, 2, 4, 1]`, mảng trông thế nào sau **lượt đầu tiên** của Bubble Sort,
Selection Sort và Insertion Sort?

**Bubble Sort**: duyệt các cặp kề nhau, sai thứ tự thì đổi.

| Cặp xét | Đổi? | Mảng |
|---|---|---|
| (5, 2) | có | `[2, 5, 4, 1]` |
| (5, 4) | có | `[2, 4, 5, 1]` |
| (5, 1) | có | `[2, 4, 1, 5]` |

**Selection Sort**: tìm phần tử nhỏ nhất của cả mảng là `1` (chỉ số 3), đổi chỗ với `arr[0]`
→ `[1, 2, 4, 5]`.

**Insertion Sort**: lượt đầu chỉ chèn `key = arr[1] = 2` vào đoạn `[5]`: dịch `5` sang phải rồi đặt
`2` → `[2, 5, 4, 1]`.

**Nhận xét:** sau một lượt, Bubble đưa phần tử **lớn nhất** về **cuối**, Selection đưa phần tử
**nhỏ nhất** về **đầu**, còn Insertion chỉ làm cho **hai phần tử đầu** có thứ tự với nhau.
'''),
        dict(title="Truy vết hàm partition của Quick Sort", md=r'''
**Đề:** Gọi `partition(arr, 0, 4)` với `arr = [7, 2, 9, 4, 5]`. Hàm trả về gì và `arr` thành gì?

**Cách làm:** `pivot = arr[4] = 5`, `i = -1`. Duyệt `j` từ 0 đến 3; gặp `arr[j] <= 5` thì tăng `i`
rồi đổi `arr[i]` với `arr[j]`.

| `j` | `arr[j]` | `<= 5`? | `i` | Mảng sau bước |
|---|---|---|---|---|
| 0 | 7 | không | -1 | `[7, 2, 9, 4, 5]` |
| 1 | 2 | có | 0 | `[2, 7, 9, 4, 5]` |
| 2 | 9 | không | 0 | `[2, 7, 9, 4, 5]` |
| 3 | 4 | có | 1 | `[2, 4, 9, 7, 5]` |

Cuối cùng đổi `arr[i + 1]` (vị trí 2) với `arr[4]` để đưa pivot vào giữa: `[2, 4, 5, 7, 9]`.

**Đáp án:** trả về `2`; mảng là `[2, 4, 5, 7, 9]`. Bên trái pivot đều `<= 5`, bên phải đều `> 5`.
Ở ví dụ này mảng tình cờ đã có thứ tự, nhưng nói chung hai phía của pivot **chưa** được sắp xếp.
'''),
    ],
    questions=[
        dict(id="bk-algo-001", topic="algo", type="concept", level=1,
             q="Theo slide, tìm kiếm tuyến tính **dừng lại** khi nào?",
             options=["Khi tìm thấy phần tử phù hợp hoặc khi đã duyệt hết danh sách",
                      "Khi đã xét đúng một nửa danh sách",
                      "Khi gặp một phần tử lớn hơn giá trị cần tìm",
                      "Chỉ khi đã duyệt hết danh sách, kể cả khi tìm thấy sớm"], answer=0,
             explain=r'''Tìm kiếm tuyến tính so sánh lần lượt từ phần tử đầu; dừng ngay khi tìm thấy, hoặc khi hết danh sách mà không thấy. "Gặp phần tử lớn hơn thì dừng" chỉ đúng khi danh sách đã sắp xếp, mà thuật toán này không đòi hỏi điều đó.'''),
        dict(id="bk-algo-002", topic="algo", type="concept", level=1,
             q="Khi phần tử cần tìm **không có** trong danh sách, hàm `linear_search` của slide trả về giá trị nào để báo thất bại?",
             options=["`-1`", "`None`", "`0`", "`False`"], answer=0,
             check=r'''
def linear_search(arr, value):
    for i in range(len(arr)):
        if arr[i] == value:
            return i
    return -1

if linear_search([10, 20, 30], 50) == -1:
    print("`-1`")
''',
             explain=r'''Slide dùng `-1` vì nó không thể là một chỉ số hợp lệ tính từ đầu list. Trả về `0` sẽ nhầm với "tìm thấy ở vị trí đầu tiên".'''),
        dict(id="bk-algo-003", topic="algo", type="concept", level=1,
             q="Theo slide, **hai yếu tố** quan trọng khi chọn thuật toán tìm kiếm là gì?",
             options=["Danh sách đã sắp xếp hay chưa, và các phần tử là duy nhất hay có trùng lặp",
                      "Danh sách chứa số hay chứa chuỗi, và có bao nhiêu chữ số",
                      "Máy tính nhanh hay chậm, và bộ nhớ còn bao nhiêu",
                      "Danh sách là list hay tuple, và có chỉ số âm hay không"], answer=0,
             explain=r'''Sắp xếp hay chưa quyết định có dùng được tìm kiếm nhị phân không; có trùng lặp hay không quyết định cần trả về một vị trí hay tất cả vị trí (`linear_search_all`).'''),
        dict(id="bk-algo-004", topic="algo", type="concept", level=1,
             q="Ý tưởng chính của **tìm kiếm nhị phân** là gì?",
             options=["Luôn so sánh với phần tử ở giữa đoạn đang xét rồi bỏ đi một nửa không chứa giá trị cần tìm",
                      "So sánh lần lượt từ đầu đến cuối danh sách",
                      "Chia danh sách thành hai nửa rồi tìm tuần tự trên cả hai nửa",
                      "Sắp xếp danh sách rồi trả về phần tử ở giữa"], answer=0,
             explain=r'''Mỗi lần so sánh với `arr[mid]` loại được một nửa đoạn tìm kiếm, nên số bước chỉ khoảng log₂(n). Tìm tuần tự trên cả hai nửa thì vẫn là O(n).'''),
        dict(id="bk-algo-005", topic="algo", type="concept", level=1,
             q="Ý tưởng của **Bubble Sort** là gì?",
             options=["Liên tục so sánh và hoán đổi các cặp phần tử kề nhau nếu sai thứ tự; phần tử lớn nhất nổi dần về cuối",
                      "Mỗi lượt chọn phần tử nhỏ nhất rồi đưa lên đầu phần chưa sắp xếp",
                      "Chèn từng phần tử vào đúng vị trí trong đoạn đầu đã sắp xếp",
                      "Chia mảng làm hai nửa, sắp xếp từng nửa rồi trộn lại"], answer=0,
             explain=r'''Ba phương án còn lại lần lượt là Selection Sort, Insertion Sort và Merge Sort.'''),
        dict(id="bk-algo-006", topic="algo", type="concept", level=1,
             q="Ý tưởng của **Selection Sort** là gì?",
             options=["Mỗi lượt chọn phần tử nhỏ nhất trong phần chưa sắp xếp và hoán đổi nó với phần tử đầu của phần đó",
                      "Mỗi lượt hoán đổi mọi cặp kề nhau bị sai thứ tự",
                      "Chọn một pivot rồi chia mảng thành hai phía",
                      "Chọn phần tử ở giữa mảng rồi so sánh với giá trị cần tìm"], answer=0,
             explain=r'''Selection Sort "chọn" phần tử nhỏ nhất (biến `min_idx`) rồi đổi chỗ một lần mỗi lượt; mỗi lượt đặt thêm một phần tử vào đúng vị trí cuối cùng của nó.'''),
        dict(id="bk-algo-007", topic="algo", type="concept", level=1,
             q="Ý tưởng của **Insertion Sort** là gì?",
             options=["Coi đầu mảng là đoạn đã sắp xếp, lần lượt chèn từng phần tử tiếp theo vào đúng vị trí trong đoạn đó",
                      "Lần lượt chọn phần tử lớn nhất và đưa về cuối mảng",
                      "Chia mảng thành từng phần tử đơn lẻ rồi trộn dần lại",
                      "So sánh mỗi phần tử với mọi phần tử khác rồi đếm số phần tử nhỏ hơn nó"], answer=0,
             explain=r'''Giống cách xếp bài trên tay: cầm từng lá mới (`key`), dịch các lá lớn hơn sang phải rồi đặt lá mới vào chỗ trống.'''),
        dict(id="bk-algo-008", topic="algo", type="concept", level=1,
             q="Merge Sort và Quick Sort đều dựa trên nguyên lý nào?",
             options=["Chia để trị (divide and conquer)", "Tìm kiếm tuần tự",
                      "Mẫu tích luỹ (accumulator pattern)", "Không dựa trên so sánh (non-comparison)"], answer=0,
             explain=r'''Cả hai chia bài toán thành phần nhỏ hơn, giải từng phần bằng đệ quy rồi kết hợp. Hai thuật toán đều so sánh các phần tử nên thuộc nhóm dựa trên so sánh.'''),
        dict(id="bk-algo-009", topic="algo", type="concept", level=1,
             q="Trong cài đặt Quick Sort của slide, **pivot** được chọn là phần tử nào?",
             options=["Phần tử cuối của đoạn đang xét, `arr[high]`", "Phần tử đầu của đoạn, `arr[low]`",
                      "Phần tử ở giữa đoạn, `arr[(low + high) // 2]`", "Phần tử nhỏ nhất của đoạn"], answer=0,
             explain=r'''Hàm `partition` của slide bắt đầu bằng `pivot = arr[high]`. Cách chọn pivot khác (như trung vị) là nội dung của bài tập "Median Matters".'''),
        dict(id="bk-algo-010", topic="algo", type="concept", level=1,
             q="Theo slide, **IntroSort** thuộc nhóm thuật toán sắp xếp nào?",
             options=["Thuật toán lai: kết hợp Quick Sort, Heap Sort và Insertion Sort",
                      "Không dựa trên so sánh, giống Counting Sort",
                      "Tìm kiếm theo khoảng, giống tìm kiếm nhị phân",
                      "Dựa trên so sánh, là tên khác của Bubble Sort"], answer=0,
             explain=r'''Slide chia ba nhóm: dựa trên so sánh (Bubble, Selection, Insertion, Merge, Quick), không so sánh (Counting, Radix), và thuật toán lai (IntroSort = Quick + Heap + Insert).'''),
        dict(id="bk-algo-011", topic="algo", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def linear_search(arr, value):
    for i in range(len(arr)):
        if arr[i] == value:
            return i
    return -1

arr = [7, 3, 7, 1]
print(linear_search(arr, 7), linear_search(arr, 1))
''',
             options=["0 3", "2 3", "1 4", "0 -1"], answer=0, verify="stdout",
             explain=r'''Hàm trả về ngay ở lần xuất hiện **đầu tiên** của 7, tức chỉ số 0. Số 1 ở chỉ số 3. "2 3" là lần xuất hiện cuối; "1 4" là đếm từ 1.'''),
        dict(id="bk-algo-012", topic="algo", type="output", level=1,
             q="Các thuật toán sắp xếp dùng lệnh hoán đổi như dưới đây. Đoạn code in ra gì?",
             code=r'''
arr = [12, 5, 9]
arr[0], arr[2] = arr[2], arr[0]
print(arr)
''',
             options=["[9, 5, 12]", "[12, 5, 9]", "[9, 5, 9]", "[12, 5, 12]"], answer=0, verify="stdout",
             explain=r'''Vế phải `arr[2], arr[0]` được tính xong thành `(9, 12)` **trước**, rồi mới gán lần lượt vào `arr[0]` và `arr[2]`. Vì thế không cần biến tạm. `[9, 5, 9]` là kết quả nếu gán tuần tự từng dòng.'''),
        dict(id="bk-algo-013", topic="algo", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
left, right = 3, 10
mid = (left + right) // 2
print(mid, (left + right) / 2)
''',
             options=["6 6.5", "6.5 6.5", "7 6.5", "6 6"], answer=0, verify="stdout",
             explain=r'''`//` lấy phần nguyên nên `13 // 2` là `6`; `/` cho `6.5`. Chỉ số của list phải là số nguyên, vì vậy tìm kiếm nhị phân dùng `//`; dùng `/` rồi `arr[mid]` sẽ gây `TypeError`.'''),
        dict(id="bk-algo-014", topic="algo", type="concept", level=1,
             q="Một thuật toán sắp xếp được gọi là **ổn định** (stable) khi nào?",
             options=["Khi các phần tử bằng nhau giữ nguyên thứ tự tương đối như trong dãy ban đầu",
                      "Khi thời gian chạy luôn như nhau với mọi dữ liệu",
                      "Khi không bao giờ gây lỗi với dãy rỗng",
                      "Khi không cần dùng thêm bộ nhớ phụ"], answer=0,
             explain=r'''Ví dụ: sắp xếp sinh viên theo điểm, hai bạn cùng 8 điểm vẫn giữ thứ tự như danh sách gốc. Thời gian chạy và bộ nhớ là những tiêu chí khác trong bảng so sánh.'''),
        dict(id="bk-algo-015", topic="algo", type="concept", level=1,
             q="Theo slide, Bubble Sort, Selection Sort và Insertion Sort phù hợp nhất cho trường hợp nào?",
             options=["Dạy học, minh họa và sắp xếp dữ liệu nhỏ",
                      "Sắp xếp dữ liệu rất lớn trong thực tế",
                      "Sắp xếp khi cần thời gian chạy O(n log n) được bảo đảm",
                      "Sắp xếp số nguyên mà không cần so sánh"], answer=0,
             explain=r'''Tổng kết của slide: ba thuật toán này dễ hiểu, phù hợp dạy và demo; Merge và Quick hiệu quả cho dữ liệu lớn, thường dùng trong thực tế.'''),
        dict(id="bk-algo-016", topic="algo", type="output", level=1,
             q="Hàm dưới đây đếm số lần so sánh của tìm kiếm tuyến tính. Đoạn code in ra gì?",
             code=r'''
def dem_so_sanh(arr, value):
    dem = 0
    for i in range(len(arr)):
        dem += 1
        if arr[i] == value:
            return dem
    return dem

arr = [4, 8, 15, 16, 23, 42]
print(dem_so_sanh(arr, 16), dem_so_sanh(arr, 5))
''',
             options=["4 6", "3 6", "4 -1", "3 5"], answer=0, verify="stdout",
             explain=r'''16 ở chỉ số 3, nên phải so sánh 4 phần tử (chỉ số 0 đến 3). Số 5 không có nên phải so sánh cả 6 phần tử: đó là trường hợp tệ nhất O(n).'''),
        dict(id="bk-algo-017", topic="algo", type="output", level=2,
             q="Giá trị `18` không có trong dãy. Sau khi vòng lặp tìm kiếm nhị phân kết thúc, `left` và `right` bằng bao nhiêu?",
             code=r'''
arr = [1, 4, 6, 9, 13, 17, 20, 25]
value = 18
left, right = 0, len(arr) - 1
while left <= right:
    mid = (left + right) // 2
    if arr[mid] == value:
        break
    elif arr[mid] < value:
        left = mid + 1
    else:
        right = mid - 1
print(left, right)
''',
             options=["6 5", "5 6", "6 6", "0 7"], answer=0, verify="stdout",
             explain=r'''Các `mid` lần lượt là 3 (9 < 18, `left = 4`), 5 (17 < 18, `left = 6`), 6 (20 > 18, `right = 5`). Vòng lặp dừng vì `left = 6 > right = 5`. Khi không tìm thấy, vòng lặp luôn dừng với `left = right + 1`, và `left` chính là vị trí có thể chèn 18 vào để dãy vẫn tăng.'''),
        dict(id="bk-algo-018", topic="algo", type="output", level=2,
             q="Đoạn code chạy Selection Sort và in `min_idx` của từng lượt. Nó in ra gì?",
             code=r'''
arr = [5, 2, 8, 1, 9]
n = len(arr)
for i in range(n):
    min_idx = i
    for j in range(i + 1, n):
        if arr[j] < arr[min_idx]:
            min_idx = j
    print(min_idx, end=" ")
    arr[i], arr[min_idx] = arr[min_idx], arr[i]
''',
             options=["3 1 3 3 4", "3 1 2 3 4", "3 3 3 3 4", "1 3 3 3 4"], answer=0, verify="stdout",
             explain=r'''Lượt 0: nhỏ nhất là 1 ở chỉ số 3, đổi thành `[1, 2, 8, 5, 9]`. Lượt 1: 2 đã ở chỉ số 1. Lượt 2: trong `[8, 5, 9]` nhỏ nhất là 5 ở chỉ số 3, đổi thành `[1, 2, 5, 8, 9]`. Lượt 3: 8 ở chỉ số 3. Lượt 4: chỉ số 4. Phải truy vết trên mảng **sau** mỗi lần hoán đổi, không phải mảng ban đầu.'''),
        dict(id="bk-algo-019", topic="algo", type="output", level=2,
             q="Đoạn code chạy Insertion Sort và in mảng sau mỗi lượt. Nó in ra gì?",
             code=r'''
arr = [5, 1, 4]
for i in range(1, len(arr)):
    key = arr[i]
    j = i - 1
    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        j -= 1
    arr[j + 1] = key
    print(arr)
''',
             options=["[1, 5, 4]\n[1, 4, 5]", "[1, 4, 5]\n[1, 4, 5]", "[1, 5, 4]\n[1, 5, 4]", "[5, 1, 4]\n[1, 4, 5]"],
             answer=0, verify="stdout",
             explain=r'''Lượt `i = 1`: chèn 1 vào trước 5 → `[1, 5, 4]`. Lượt `i = 2`: chèn 4 vào giữa 1 và 5 → `[1, 4, 5]`. Vòng `for` chỉ chạy 2 lượt nên in 2 dòng.'''),
        dict(id="bk-algo-020", topic="algo", type="output", level=2,
             q="Bubble Sort của slide (có cờ `swapped`) chạy trên một mảng gần như đã sắp xếp. Biến `so_sanh` đếm số lần so sánh. Đoạn code in ra gì?",
             code=r'''
arr = [1, 2, 4, 3, 5]
n = len(arr)
so_sanh = 0
for i in range(n):
    swapped = False
    for j in range(0, n - i - 1):
        so_sanh += 1
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
            swapped = True
    if not swapped:
        break
print(so_sanh)
''',
             options=["7", "4", "10", "1"], answer=0, verify="stdout",
             explain=r'''Lượt 1 xét 4 cặp và đổi (4, 3). Lượt 2 xét 3 cặp, không đổi gì nên `break`. Tổng 4 + 3 = 7. Không có cờ `swapped` thì sẽ là 4 + 3 + 2 + 1 = 10.'''),
        dict(id="bk-algo-021", topic="algo", type="output", level=2,
             q="Hàm `merge` của slide có thêm biến đếm số lần so sánh. Đoạn code in ra gì?",
             code=r'''
left, right = [1, 4, 7], [2, 3, 9, 10]
res = []
i = j = 0
so_sanh = 0
while i < len(left) and j < len(right):
    so_sanh += 1
    if left[i] < right[j]:
        res.append(left[i])
        i += 1
    else:
        res.append(right[j])
        j += 1
res.extend(left[i:])
res.extend(right[j:])
print(so_sanh, res)
''',
             options=["5 [1, 2, 3, 4, 7, 9, 10]", "7 [1, 2, 3, 4, 7, 9, 10]", "5 [1, 2, 3, 4, 7]", "6 [1, 2, 3, 4, 7, 9, 10]"],
             answer=0, verify="stdout",
             explain=r'''So sánh lần lượt: 1–2, 4–2, 4–3, 4–9, 7–9. Lúc này `left` đã hết nên vòng lặp dừng sau 5 lần; phần còn lại `[9, 10]` được nối bằng `extend` mà không cần so sánh.'''),
        dict(id="bk-algo-022", topic="algo", type="output", level=2,
             q="Gọi `partition` của slide trên **một đoạn** của mảng. Đoạn code in ra gì?",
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

a = [9, 4, 7, 2, 6, 1]
p = partition(a, 1, 4)
print(p, a)
''',
             options=["3 [9, 4, 2, 6, 7, 1]", "2 [9, 4, 2, 6, 7, 1]", "3 [1, 2, 4, 6, 7, 9]", "3 [4, 2, 6, 7, 9, 1]"],
             answer=0, verify="stdout",
             explain=r'''Chỉ đoạn chỉ số 1..4 (`[4, 7, 2, 6]`) được phân hoạch với `pivot = 6`; phần tử 9 và 1 ở ngoài đoạn giữ nguyên. Hai phần tử 4, 2 nhỏ hơn 6 dồn về đầu đoạn, 6 được đưa vào chỉ số 3, 7 sang phải.'''),
        dict(id="bk-algo-023", topic="algo", type="concept", level=2,
             q="Theo bảng so sánh của slide, nhược điểm của tìm kiếm nhị phân là gì?",
             options=["Phải trả giá cho bước sắp xếp dữ liệu từ trước",
                      "Chậm hơn tìm kiếm tuyến tính khi danh sách rất dài",
                      "Chỉ dùng được với danh sách các số nguyên",
                      "Không trả về được vị trí của phần tử tìm thấy"], answer=0,
             explain=r'''Tìm kiếm nhị phân rất nhanh (O(log n)) nhưng chỉ đúng trên dãy đã sắp xếp. Nếu dữ liệu chưa sắp xếp thì phải tốn thêm chi phí sắp xếp trước. Nó dùng được với mọi kiểu so sánh được, kể cả chuỗi.'''),
        dict(id="bk-algo-024", topic="algo", type="concept", level=2,
             q="Trong tìm kiếm nhị phân, khi `value < arr[mid]` thì cập nhật thế nào, và vì sao?",
             options=["`right = mid - 1`, vì giá trị cần tìm chỉ có thể nằm ở nửa trái, và `arr[mid]` đã được xét",
                      "`left = mid + 1`, vì giá trị cần tìm nằm ở nửa phải",
                      "`right = mid`, vì phải giữ lại `mid` để xét thêm lần nữa",
                      "`mid = mid - 1`, vì chỉ cần lùi một bước"], answer=0,
             explain=r'''Dãy tăng dần nên mọi phần tử từ `mid` trở về sau đều lớn hơn `value`. Bỏ cả `mid` (dùng `mid - 1`) bảo đảm đoạn tìm kiếm luôn thu nhỏ; giữ lại `mid` có thể khiến vòng lặp không bao giờ dừng.'''),
        dict(id="bk-algo-025", topic="algo", type="concept", level=2,
             q="Vì sao điều kiện lặp của tìm kiếm nhị phân là `left <= right` chứ không phải `left < right`?",
             options=["Để vẫn xét được đoạn chỉ còn một phần tử (khi `left == right`)",
                      "Để vòng lặp chạy nhanh hơn một bước",
                      "Vì `<` không dùng được với số nguyên trong Python",
                      "Để tránh lỗi `IndexError` khi danh sách rỗng"], answer=0,
             check=r'''
def tim(arr, value, dung_bang):
    left, right = 0, len(arr) - 1
    while (left <= right) if dung_bang else (left < right):
        mid = (left + right) // 2
        if arr[mid] == value:
            return mid
        elif arr[mid] < value:
            left = mid + 1
        else:
            right = mid - 1
    return -1

if tim([5], 5, True) == 0 and tim([5], 5, False) == -1:
    print("Để vẫn xét được đoạn chỉ còn một phần tử (khi `left == right`)")
''',
             explain=r'''Với `arr = [5]` và tìm 5: lúc đầu `left = right = 0`. Dùng `<` thì vòng lặp không chạy lần nào và trả về `-1`, dù 5 có trong dãy.'''),
        dict(id="bk-algo-026", topic="algo", type="concept", level=2,
             q="Theo bảng so sánh của slide, Selection Sort hợp lý khi nào?",
             options=["Khi chi phí hoán đổi cao nhưng số phần tử vẫn nhỏ, vì mỗi lượt chỉ hoán đổi nhiều nhất một lần",
                      "Khi dữ liệu rất lớn và cần thời gian chạy ổn định",
                      "Khi mảng gần như đã sắp xếp, vì nó dừng sớm",
                      "Khi cần giữ nguyên thứ tự của các phần tử bằng nhau"], answer=0,
             explain=r'''Selection Sort ít hoán đổi hơn Bubble Sort nhưng luôn quét hết phần chưa sắp xếp, nên luôn O(n²) và không dừng sớm. Nó cũng không ổn định.'''),
        dict(id="bk-algo-027", topic="algo", type="concept", level=2,
             q="Trong hàm `partition` của slide, biến `i` đóng vai trò gì?",
             options=["Đánh dấu vị trí cuối cùng của vùng các phần tử `<= pivot` đã gom được",
                      "Đếm số phần tử lớn hơn pivot",
                      "Lưu giá trị của pivot",
                      "Chỉ số của phần tử đang được duyệt"], answer=0,
             explain=r'''`i` bắt đầu từ `low - 1` (vùng rỗng). Mỗi khi gặp `arr[j] <= pivot`, vùng được nới thêm một ô (`i += 1`) và phần tử đó được đổi vào. Phần tử đang được duyệt là `j`; giá trị pivot nằm ở `pivot`.'''),
        dict(id="bk-algo-028", topic="algo", type="concept", level=2,
             q="Insertion Sort đạt trường hợp **tốt nhất** O(n) khi nào?",
             options=["Khi mảng đã được sắp xếp sẵn: mỗi phần tử chỉ so sánh một lần và không phải dịch",
                      "Khi mảng được sắp xếp theo thứ tự ngược lại",
                      "Khi mọi phần tử của mảng đều khác nhau",
                      "Khi số phần tử của mảng là số chẵn"], answer=0,
             explain=r'''Với mảng đã sắp xếp, `arr[j] > key` sai ngay lần đầu nên vòng `while` không chạy. Mảng xếp ngược là trường hợp tệ nhất vì mỗi phần tử phải dịch qua tất cả phần tử đứng trước.'''),
        dict(id="bk-algo-029", topic="algo", type="concept", level=2,
             q="Sau lượt `i` của Selection Sort (đếm từ `i = 0`), điều gì **chắc chắn** đúng?",
             options=["`i + 1` phần tử nhỏ nhất đã nằm đúng vị trí cuối cùng ở đầu mảng",
                      "`i + 1` phần tử lớn nhất đã nằm đúng vị trí ở cuối mảng",
                      "`i + 1` phần tử đầu tiên có thứ tự với nhau nhưng có thể chưa phải các phần tử nhỏ nhất",
                      "Mảng đã được sắp xếp xong một nửa"], answer=0,
             explain=r'''Mỗi lượt Selection Sort đặt phần tử nhỏ nhất còn lại vào vị trí `i`, và vị trí đó không đổi nữa. Phương án thứ hai mô tả Bubble Sort; phương án thứ ba mô tả Insertion Sort.'''),
        dict(id="bk-algo-030", topic="algo", type="concept", level=2,
             q="Sau `k` lượt của Insertion Sort, điều gì **chắc chắn** đúng?",
             options=["`k + 1` phần tử đầu mảng đã có thứ tự với nhau, nhưng chưa chắc là các phần tử nhỏ nhất",
                      "`k` phần tử nhỏ nhất đã nằm đúng vị trí cuối cùng",
                      "`k` phần tử lớn nhất đã nằm ở cuối mảng",
                      "Mảng không thay đổi cho tới lượt cuối cùng"], answer=0,
             explain=r'''Insertion Sort chỉ sắp xếp đoạn đầu gồm các phần tử đã xét; một phần tử rất nhỏ ở cuối mảng vẫn chưa được chèn vào. Ví dụ `[5, 6, 1]` sau 1 lượt vẫn là `[5, 6, 1]`.'''),
        dict(id="bk-algo-031", topic="algo", type="bug", level=2,
             q="Một bạn viết điều kiện vòng `while` của Insertion Sort là `j > 0` thay vì `j >= 0`. Đoạn code in ra gì?",
             code=r'''
arr = [3, 1, 2]
for i in range(1, len(arr)):
    key = arr[i]
    j = i - 1
    while j > 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        j -= 1
    arr[j + 1] = key
print(arr)
''',
             options=["[3, 1, 2]", "[1, 2, 3]", "[1, 3, 2]", "Lỗi IndexError"], answer=0, verify="stdout",
             explain=r'''Với `j > 0`, phần tử ở chỉ số 0 không bao giờ được so sánh hay dịch đi. Lượt 1: `j = 0` nên không vào `while`, mảng giữ nguyên. Lượt 2: so 2 với `arr[1] = 1`, không dịch. Kết quả vẫn là `[3, 1, 2]`.'''),
        dict(id="bk-algo-032", topic="algo", type="concept", level=2,
             q="Danh sách 5000 sinh viên **chưa sắp xếp**, bạn chỉ cần tìm tên mình **một lần**. Nên dùng cách nào?",
             options=["Tìm kiếm tuyến tính, vì sắp xếp trước để dùng nhị phân còn tốn hơn một lần duyệt",
                      "Tìm kiếm nhị phân ngay trên danh sách đó",
                      "Sắp xếp bằng Bubble Sort rồi dùng tìm kiếm nhị phân",
                      "Sắp xếp bằng Merge Sort rồi dùng tìm kiếm tuyến tính"], answer=0,
             explain=r'''Tìm kiếm tuyến tính tốn O(n). Sắp xếp tốn ít nhất O(n log n) nên chỉ đáng khi phải tìm **nhiều lần**. Dùng nhị phân trên dãy chưa sắp xếp có thể cho kết quả sai.'''),
        dict(id="bk-algo-033", topic="algo", type="output", level=3,
             q="Với hàm `partition` của slide (không chép lại ở đây), `quickSort` dưới đây in chỉ số pivot sau mỗi lần phân hoạch. Đoạn code in ra gì?",
             code=r'''
def quickSort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        print(pi, end=" ")
        quickSort(arr, low, pi - 1)
        quickSort(arr, pi + 1, high)

a = [3, 8, 2, 5, 1, 4]
quickSort(a, 0, len(a) - 1)
''',
             options=["3 0 2 4", "3 4 0 2", "3 1 2 4", "3 0 2 4 5"], answer=0,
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
        print(pi, end=" ")
        quickSort(arr, low, pi - 1)
        quickSort(arr, pi + 1, high)

a = [3, 8, 2, 5, 1, 4]
quickSort(a, 0, len(a) - 1)
''',
             explain=r'''Lần 1: pivot 4, mảng thành `[3, 2, 1, 4, 8, 5]`, in 3. Gọi trái `(0, 2)`: pivot 1 về chỉ số 0, in 0; phía trái rỗng, phía phải `(1, 2)`: pivot 3 ở chỉ số 2, in 2. Cuối cùng gọi phải `(4, 5)`: pivot 5 về chỉ số 4, in 4. Phía trái luôn được xử lý **xong hết** trước khi sang phía phải.'''),
        dict(id="bk-algo-034", topic="algo", type="output", level=3,
             q="Với hàm `merge` của slide (không chép lại ở đây), đoạn code sau đếm số lần `merge_sort` được gọi, kể cả lần gọi đầu tiên. Nó in ra gì?",
             code=r'''
dem = 0

def merge_sort(arr):
    global dem
    dem += 1
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    return merge(merge_sort(arr[:mid]), merge_sort(arr[mid:]))

kq = merge_sort([5, 3, 8, 1, 4])
print(kq, dem)
''',
             options=["[1, 3, 4, 5, 8] 9", "[1, 3, 4, 5, 8] 5", "[1, 3, 4, 5, 8] 4", "[5, 3, 8, 1, 4] 9"], answer=0,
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

dem = 0

def merge_sort(arr):
    global dem
    dem += 1
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    return merge(merge_sort(arr[:mid]), merge_sort(arr[mid:]))

kq = merge_sort([5, 3, 8, 1, 4])
print(kq, dem)
''',
             explain=r'''Cây lời gọi: `[5,3,8,1,4]` → `[5,3]` và `[8,1,4]` → `[5]`, `[3]`, `[8]`, `[1,4]` → `[1]`, `[4]`. Tổng 1 + 2 + 4 + 2 = 9 lần gọi. Với n phần tử, Merge Sort luôn có n lời gọi ở "lá" (mảng 1 phần tử) và n − 1 lời gọi chia đôi, tức 2n − 1.'''),
        dict(id="bk-algo-035", topic="algo", type="bug", level=3,
             q="Một bạn sắp xếp tăng dần theo điểm bằng Insertion Sort nhưng viết điều kiện dịch là `>=` thay vì `>`. Đoạn code in ra gì?",
             code=r'''
ds = [("An", 7), ("Binh", 5), ("Chi", 7)]
for i in range(1, len(ds)):
    key = ds[i]
    j = i - 1
    while j >= 0 and ds[j][1] >= key[1]:
        ds[j + 1] = ds[j]
        j -= 1
    ds[j + 1] = key
print([t[0] for t in ds])
''',
             options=["['Binh', 'Chi', 'An']", "['Binh', 'An', 'Chi']", "['Chi', 'An', 'Binh']", "['An', 'Chi', 'Binh']"],
             answer=0, verify="stdout",
             explain=r'''Điểm vẫn được xếp tăng dần, nhưng ở lượt cuối `Chi` (7) vượt qua `An` (7) vì điều kiện `>=` cũng dịch phần tử **bằng** điểm. Thứ tự gốc An trước Chi bị đảo, tức thuật toán mất tính ổn định. Dùng `>` sẽ cho `['Binh', 'An', 'Chi']`.'''),
        dict(id="bk-algo-036", topic="algo", type="concept", level=3,
             q="Hàm `merge` của slide so sánh `if left[i] < right[j]`. Khi `left[i]` **bằng** `right[j]`, phần tử nào vào kết quả trước, và điều đó ảnh hưởng gì?",
             options=["Phần tử của dãy phải vào trước, nên các phần tử bằng nhau bị đảo thứ tự; đổi thành `<=` thì Merge Sort mới ổn định",
                      "Phần tử của dãy trái vào trước, nên Merge Sort của slide luôn ổn định",
                      "Python báo lỗi vì không xác định được phần tử nào nhỏ hơn",
                      "Không ảnh hưởng gì, vì các phần tử bằng nhau thì vị trí nào cũng như nhau"], answer=0,
             check=r'''
# Mỗi phần tử là (điểm, tên); chỉ so sánh theo điểm như các thuật toán sắp xếp theo khoá.
left = [(1, "a"), (3, "b")]
right = [(3, "c"), (5, "d")]
res = []
i = j = 0
while i < len(left) and j < len(right):
    if left[i][0] < right[j][0]:
        res.append(left[i])
        i += 1
    else:
        res.append(right[j])
        j += 1
res.extend(left[i:])
res.extend(right[j:])
if [t[1] for t in res] == ["a", "c", "b", "d"]:
    print("Phần tử của dãy phải vào trước, nên các phần tử bằng nhau bị đảo thứ tự; đổi thành `<=` thì Merge Sort mới ổn định")
''',
             explain=r'''Khi bằng nhau, điều kiện `<` sai nên nhánh `else` lấy `right[j]`. Với số thuần thì không nhìn ra khác biệt, nhưng khi sắp các bản ghi theo khoá (như sinh viên theo điểm) thì thứ tự gốc bị đảo. Bảng của slide ghi Merge Sort ổn định, đúng với cách cài dùng `<=`.'''),
        dict(id="bk-algo-037", topic="algo", type="concept", level=3,
             q="Theo bảng so sánh của slide, phát biểu nào **sai**?",
             options=["Insertion Sort luôn tốn O(n²), kể cả khi mảng đã được sắp xếp",
                      "Selection Sort tốn O(n²) ở cả trường hợp tốt nhất lẫn tệ nhất",
                      "Merge Sort cần bộ nhớ phụ cho bước trộn",
                      "Quick Sort trung bình O(n log n) nhưng tệ nhất O(n²)"], answer=0,
             explain=r'''Insertion Sort có trường hợp tốt nhất O(n) khi mảng đã sắp xếp, nên slide khuyên dùng nó cho dữ liệu gần như đã sắp xếp. Selection Sort thì luôn quét hết phần chưa sắp xếp nên luôn O(n²).'''),
        dict(id="bk-algo-038", topic="algo", type="concept", level=3,
             q="Kích thước một dãy đã sắp xếp tăng **gấp đôi**. Số bước tệ nhất của tìm kiếm nhị phân thay đổi thế nào?",
             options=["Chỉ tăng thêm khoảng 1 bước, trong khi tìm kiếm tuyến tính tăng gấp đôi",
                      "Tăng gấp đôi, giống tìm kiếm tuyến tính",
                      "Tăng gấp bốn lần",
                      "Không thay đổi"], answer=0,
             check=r'''
def buoc_te_nhat(n):
    buoc = 0
    while n > 0:          # mỗi bước loại bỏ một nửa (kể cả phần tử mid)
        buoc += 1
        n = n // 2
    return buoc

if buoc_te_nhat(2000) - buoc_te_nhat(1000) == 1:
    print("Chỉ tăng thêm khoảng 1 bước, trong khi tìm kiếm tuyến tính tăng gấp đôi")
''',
             explain=r'''Mỗi bước loại một nửa, nên dãy gấp đôi chỉ cần thêm một lần chia đôi: 1000 phần tử cần tối đa 10 bước, 2000 phần tử cần 11 bước. Đó là ý nghĩa của O(log n).'''),
        dict(id="bk-algo-039", topic="algo", type="concept", level=3,
             q="Gọi `partition(arr, 0, 4)` của slide với `arr = [5, 4, 3, 2, 1]` (pivot là phần tử cuối). Điều gì xảy ra?",
             options=["Pivot là phần tử nhỏ nhất nên trả về 0: một phía rỗng, phía kia còn 4 phần tử, phân hoạch lệch hẳn",
                      "Pivot chia mảng thành hai phía bằng nhau, mỗi phía 2 phần tử",
                      "Mảng được sắp xếp xong chỉ sau một lần gọi `partition`",
                      "Hàm gây `IndexError` vì không có phần tử nào nhỏ hơn pivot"], answer=0,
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

a = [5, 4, 3, 2, 1]
if partition(a, 0, 4) == 0 and a == [1, 4, 3, 2, 5]:
    print("Pivot là phần tử nhỏ nhất nên trả về 0: một phía rỗng, phía kia còn 4 phần tử, phân hoạch lệch hẳn")
''',
             explain=r'''Không có phần tử nào `<= 1` ngoài chính pivot nên `i` giữ nguyên -1, pivot được đổi về chỉ số 0, mảng thành `[1, 4, 3, 2, 5]` (chưa sắp xếp). Phân hoạch lệch như vậy lặp lại ở mọi tầng chính là trường hợp tệ nhất O(n²) của Quick Sort.'''),
        dict(id="bk-algo-040", topic="algo", type="concept", level=3,
             q="Bài tập \"Median Matters\" của slide hỏi: nếu chọn **trung vị** của đoạn làm pivot thì được lợi gì?",
             options=["Hai phía sau phân hoạch luôn gần bằng nhau, nên tránh được trường hợp tệ nhất O(n²)",
                      "Quick Sort trở thành ổn định",
                      "Không cần gọi đệ quy nữa",
                      "Không cần dùng hàm `partition` nữa"], answer=0,
             explain=r'''Trường hợp tệ nhất xảy ra khi pivot là phần tử nhỏ nhất hoặc lớn nhất, làm một phía rỗng. Trung vị chia đoạn thành hai nửa xấp xỉ bằng nhau nên độ sâu đệ quy chỉ khoảng log n. Vẫn cần phân hoạch và đệ quy như cũ.'''),
        dict(id="bk-algo-041", topic="algo", type="concept", level=3,
             q="Bài tập \"Sorting Race\" của slide cài nhiều thuật toán sắp xếp rồi đo thời gian chạy. Với 10000 số ngẫu nhiên, kết quả hợp lý nhất là gì?",
             options=["Merge Sort và Quick Sort xong nhanh hơn hẳn Bubble, Selection và Insertion Sort",
                      "Bubble Sort nhanh nhất vì cài đặt đơn giản nhất",
                      "Năm thuật toán chạy gần như bằng nhau vì cùng sắp xếp một mảng",
                      "Selection Sort nhanh nhất vì ít hoán đổi nhất"], answer=0,
             explain=r'''Với n = 10000, O(n²) là khoảng 100 triệu bước còn O(n log n) chỉ khoảng 130 nghìn bước. Ít hoán đổi không giúp Selection Sort nhanh hơn, vì số phép so sánh của nó vẫn là O(n²). Slide gợi ý đo bằng module `time`.'''),
        dict(id="bk-algo-042", topic="algo", type="output", level=3,
             q="`linear_search_all` của slide được gọi trên một **chuỗi**. Đoạn code in ra gì?",
             code=r'''
def linear_search_all(arr, value):
    indices = []
    for i in range(len(arr)):
        if arr[i] == value:
            indices.append(i)
    return indices

print(linear_search_all("banana", "a"), linear_search_all("banana", "an"))
''',
             options=["[1, 3, 5] []", "[1, 3, 5] [1, 3]", "[0, 2, 4] []", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''Chuỗi cũng là dãy nên `arr[i]` là từng ký tự; chữ `a` ở chỉ số 1, 3, 5. Không ký tự đơn nào bằng chuỗi hai ký tự `"an"`, nên kết quả thứ hai là list rỗng chứ không phải vị trí của chuỗi con.'''),
        dict(id="bk-algo-043", topic="algo", type="output", level=3,
             q="Tìm kiếm nhị phân trên một list **chuỗi** đã sắp xếp. Đoạn code in ra gì?",
             code=r'''
def binary_search(arr, value):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == value:
            return mid
        elif arr[mid] < value:
            left = mid + 1
        else:
            right = mid - 1
    return -1

names = ["an", "binh", "chi", "dung", "ha"]
print(binary_search(names, "chi"), binary_search(names, "Binh"))
''',
             options=["2 -1", "2 1", "3 -1", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''Chuỗi so sánh theo mã Unicode nên tìm kiếm nhị phân vẫn dùng được: `"chi"` ở chỉ số 2. `"Binh"` viết hoa không bằng `"binh"`, lại nhỏ hơn mọi tên viết thường, nên đoạn tìm kiếm co dần về bên trái và hàm trả về -1.'''),
        dict(id="bk-algo-044", topic="algo", type="output", level=3,
             q="Một lượt Bubble Sort nhưng điều kiện so sánh bị đổi chiều thành `<`. Đoạn code in ra gì?",
             code=r'''
arr = [3, 7, 1, 9]
for j in range(len(arr) - 1):
    if arr[j] < arr[j + 1]:
        arr[j], arr[j + 1] = arr[j + 1], arr[j]
print(arr)
''',
             options=["[7, 3, 9, 1]", "[9, 7, 3, 1]", "[3, 1, 7, 9]", "[7, 3, 1, 9]"], answer=0, verify="stdout",
             explain=r'''Đổi chiều thành `<` thì mỗi lượt đẩy phần tử **nhỏ nhất** về cuối (sắp giảm dần). Cặp (3, 7) đổi → `[7, 3, 1, 9]`; (3, 1) giữ; (1, 9) đổi → `[7, 3, 9, 1]`. Một lượt chưa đủ để sắp xếp xong.'''),
        dict(id="bk-algo-045", topic="algo", type="concept", level=3,
             q="Cần sắp xếp một mảng rất lớn trong bộ nhớ, **không được** tạo thêm list phụ cỡ bằng mảng, chấp nhận hiếm khi gặp trường hợp chậm. Theo bảng của slide, nên chọn thuật toán nào?",
             options=["Quick Sort", "Merge Sort", "Bubble Sort", "Insertion Sort"], answer=0,
             explain=r'''Quick Sort sắp xếp tại chỗ và rất nhanh trong thực tế, chỉ tệ khi chọn pivot xấu. Merge Sort ổn định hơn về thời gian nhưng cần bộ nhớ phụ cho bước trộn. Bubble và Insertion là O(n²), không hợp với dữ liệu rất lớn.'''),
        dict(id="bk-algo-046", topic="algo", type="concept", level=3,
             q="Với `n = 1024`, số bước cỡ O(n²) và O(n log n) lần lượt khoảng bao nhiêu (log lấy cơ số 2)?",
             options=["Khoảng 1 triệu và khoảng 10 nghìn", "Khoảng 2 nghìn và khoảng 1 nghìn",
                      "Khoảng 1 triệu và khoảng 1 triệu", "Khoảng 10 nghìn và khoảng 1 nghìn"], answer=0,
             check=r'''
n = 1024
if n * n == 1048576 and n * 10 == 10240 and 2 ** 10 == n:
    print("Khoảng 1 triệu và khoảng 10 nghìn")
''',
             explain=r'''1024² = 1 048 576, còn log₂(1024) = 10 nên n log n = 10 240. Chênh lệch khoảng 100 lần, và càng lớn khi n tăng: đó là lý do Merge và Quick Sort dùng cho dữ liệu lớn.'''),
        dict(id="bk-algo-047", topic="algo", type="output", level=3,
             q="Selection Sort của slide luôn chạy lệnh hoán đổi ở mỗi lượt. Đoạn code đếm số lượt mà hoán đổi **thật sự** đổi chỗ hai phần tử khác nhau (`min_idx != i`). Nó in ra gì?",
             code=r'''
arr = [2, 1, 3, 5, 4]
n = len(arr)
doi = 0
for i in range(n):
    min_idx = i
    for j in range(i + 1, n):
        if arr[j] < arr[min_idx]:
            min_idx = j
    if min_idx != i:
        doi += 1
    arr[i], arr[min_idx] = arr[min_idx], arr[i]
print(doi, arr)
''',
             options=["2 [1, 2, 3, 4, 5]", "5 [1, 2, 3, 4, 5]", "4 [1, 2, 3, 4, 5]", "1 [1, 2, 3, 4, 5]"], answer=0, verify="stdout",
             explain=r'''Lượt 0 đổi 2 với 1; lượt 3 đổi 5 với 4. Ở các lượt còn lại phần tử nhỏ nhất đã đứng đúng chỗ nên lệnh hoán đổi chỉ đổi một phần tử với chính nó. Lệnh hoán đổi chạy 5 lần nhưng chỉ 2 lần thật sự đổi chỗ.'''),
        dict(id="bk-algo-048", topic="algo", type="concept", level=3,
             q="Phát biểu nào về Merge Sort và Quick Sort là **sai**?",
             options=["Quick Sort cũng phải trộn hai nửa đã sắp xếp như Merge Sort, nên cũng cần bộ nhớ phụ",
                      "Hai thuật toán đều dựa trên chia để trị và đều gọi đệ quy",
                      "Merge Sort luôn O(n log n), không phụ thuộc dữ liệu ban đầu",
                      "Tốc độ của Quick Sort phụ thuộc vào cách chọn pivot"], answer=0,
             explain=r'''Quick Sort không có bước trộn: sau khi phân hoạch, pivot đã ở đúng chỗ và hai phía được sắp xếp tại chỗ, nên kết quả tự ghép lại. Bước trộn cần bộ nhớ phụ là đặc điểm riêng của Merge Sort.'''),
    ],
    exercises=[
        dict(id="bk-algo-e01", topic="algo", level=1, mode="function",
             title="Kiểm tra dãy đã sắp xếp",
             recap=r'''
Tìm kiếm nhị phân chỉ đúng trên dãy **đã sắp xếp tăng dần**. Một dãy tăng dần (cho phép bằng nhau)
khi mọi **cặp kề nhau** thỏa `arr[i] <= arr[i + 1]`.

Duyệt các cặp kề nhau bằng `for i in range(len(arr) - 1)`. Khi chỉ cần tìm **một** phản ví dụ, có
thể `return` ngay lúc gặp nó; nếu duyệt hết mà không gặp thì mới kết luận ngược lại.
''',
             example=r'''
Kiểm tra một list có **hai phần tử kề nhau bằng nhau** hay không:

```python
def co_cap_bang_nhau(arr):
    for i in range(len(arr) - 1):
        if arr[i] == arr[i + 1]:
            return True          # gặp một cặp là đủ kết luận
    return False                 # duyệt hết mà không gặp

print(co_cap_bang_nhau([4, 7, 7, 2]))   # True
print(co_cap_bang_nhau([4, 7, 2]))      # False
```

Bài dưới đây có cùng khung "duyệt cặp kề nhau, gặp phản ví dụ thì dừng", chỉ khác điều kiện.
''',
             statement=r'''
Viết hàm `la_tang_dan(arr)` trả về `True` nếu list `arr` được sắp xếp **tăng dần** (cho phép các
phần tử bằng nhau đứng cạnh nhau), ngược lại trả về `False`. List rỗng hoặc chỉ có một phần tử
được coi là đã sắp xếp.

Ví dụ: `la_tang_dan([1, 3, 3, 8])` trả về `True`; `la_tang_dan([2, 5, 4])` trả về `False`.

Không dùng `sort` hay `sorted`.
''',
             starter=r'''
def la_tang_dan(arr):
    """Trả về True nếu arr tăng dần (cho phép bằng nhau), ngược lại False."""
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def la_tang_dan(arr):
    """Trả về True nếu arr tăng dần (cho phép bằng nhau), ngược lại False."""
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:      # một cặp sai thứ tự là đủ kết luận
            return False
    return True
''',
             hints=["Chỉ cần xét các cặp kề nhau `arr[i]` và `arr[i + 1]`, với `i` chạy trong `range(len(arr) - 1)`.",
                    "Cặp nào có `arr[i] > arr[i + 1]` thì `return False` ngay.",
                    "`return True` đặt **sau** vòng lặp, không đặt trong `else` của `if`."],
             tests=[dict(call="la_tang_dan([1, 3, 3, 8])", expect="True"),
                    dict(call="la_tang_dan([2, 5, 4])", expect="False"),
                    dict(call="la_tang_dan([])", expect="True"),
                    dict(call="la_tang_dan([7])", expect="True"),
                    dict(call="la_tang_dan([5, 1, 2, 3])", expect="False"),
                    dict(call="la_tang_dan([1, 2, 3, 0])", expect="False"),
                    dict(call="la_tang_dan(['an', 'binh', 'chi'])", expect="True")]),
        dict(id="bk-algo-e02", topic="algo", level=2, mode="function",
             title="Bubble Sort đếm số lần hoán đổi",
             recap=r'''
**Bubble Sort** của slide: vòng ngoài `for i in range(n)` là các lượt; vòng trong
`for j in range(0, n - i - 1)` so sánh cặp kề nhau và hoán đổi nếu `arr[j] > arr[j + 1]`. Sau lượt
`i`, phần tử lớn thứ `i + 1` đã nằm đúng chỗ ở cuối nên vòng trong ngắn dần.

Cờ `swapped` ghi nhận lượt hiện tại có hoán đổi nào không; một lượt không hoán đổi gì nghĩa là mảng
đã sắp xếp, `break` để dừng sớm. Hàm sắp xếp **tại chỗ**, nên list truyền vào bị thay đổi.
''',
             example=r'''
Bubble Sort của slide, trả về **số lượt** đã chạy (đếm cả lượt cuối không hoán đổi):

```python
def bubble_dem_luot(arr):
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

a = [3, 1, 2]
print(bubble_dem_luot(a), a)     # 2 [1, 2, 3]
```

Bài dưới đây giữ nguyên khung này, nhưng biến đếm phải tăng ở **chỗ khác**.
''',
             statement=r'''
Viết hàm `bubble_dem_doi(arr)` sắp xếp `arr` **tăng dần, tại chỗ** bằng Bubble Sort (có cờ
`swapped` để dừng sớm) và trả về **tổng số lần hoán đổi** đã thực hiện.

Ví dụ: với `a = [3, 1, 2]`, `bubble_dem_doi(a)` trả về `2` (đổi (3, 1) rồi (3, 2)) và sau đó
`a == [1, 2, 3]`. Mảng đã sắp xếp thì trả về `0`.

Không dùng `sort` hay `sorted`.
''',
             starter=r'''
def bubble_dem_doi(arr):
    """Sắp xếp arr tăng dần tại chỗ bằng Bubble Sort; trả về số lần hoán đổi."""
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def bubble_dem_doi(arr):
    """Sắp xếp arr tăng dần tại chỗ bằng Bubble Sort; trả về số lần hoán đổi."""
    n = len(arr)
    doi = 0
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                doi += 1                 # đếm đúng lúc hoán đổi
                swapped = True
        if not swapped:
            break
    return doi
''',
             hints=["Chép lại Bubble Sort của slide trước, rồi thêm biến `doi = 0` ở đầu hàm.",
                    "Tăng `doi` ngay cạnh dòng hoán đổi, tức bên trong `if arr[j] > arr[j + 1]:`.",
                    "Đừng quên `return doi` ở cuối hàm, sau cả hai vòng lặp."],
             tests=[dict(setup="a = [3, 1, 2]", call="bubble_dem_doi(a)", expect="2"),
                    dict(setup="a = [3, 1, 2]", call="bubble_dem_doi(a)", after="a", expect="[1, 2, 3]"),
                    dict(call="bubble_dem_doi([1, 2, 3, 4])", expect="0"),
                    dict(call="bubble_dem_doi([4, 3, 2, 1])", expect="6"),
                    dict(call="bubble_dem_doi([])", expect="0"),
                    dict(call="bubble_dem_doi([2, 2, 1])", expect="2"),
                    dict(setup="a = [5, 1, 4, 2, 8]", call="bubble_dem_doi(a)", after="(a, bubble_dem_doi(a))",
                         expect="([1, 2, 4, 5, 8], 0)", label="Sắp xếp [5, 1, 4, 2, 8], rồi gọi lại lần hai trên mảng đã sắp"),
                    dict(setup="a = [5, 1, 4, 2, 8]", call="bubble_dem_doi(a)", expect="4")]),
        dict(id="bk-algo-e03", topic="algo", level=3, mode="function",
             title="Top k sinh viên điểm cao nhất",
             recap=r'''
Ý tưởng của **Selection Sort**: mỗi lượt **chọn** phần tử lớn nhất (hoặc nhỏ nhất) của phần còn lại.
Nếu chỉ cần `k` phần tử đầu của kết quả thì chỉ cần chạy `k` lượt, không phải sắp xếp cả danh sách.

Muốn giữ đúng thứ tự gốc khi hai phần tử bằng nhau (**ổn định**), khi tìm lớn nhất chỉ cập nhật
vị trí khi gặp phần tử **lớn hơn hẳn** (`>`), để lần xuất hiện đầu tiên được chọn trước. Muốn không
sửa list gốc thì làm trên bản sao `ds[:]`; `pop(i)` xoá và trả về phần tử ở vị trí `i`.
''',
             example=r'''
Lấy **2 số nhỏ nhất** theo thứ tự tăng dần mà không sắp xếp cả list và không sửa list gốc:

```python
def hai_so_nho_nhat(arr):
    con_lai = arr[:]                 # bản sao
    kq = []
    for lan in range(2):
        vt = 0
        for i in range(1, len(con_lai)):
            if con_lai[i] < con_lai[vt]:
                vt = i
        kq.append(con_lai.pop(vt))   # lấy ra và xoá khỏi bản sao
    return kq

print(hai_so_nho_nhat([7, 3, 9, 1, 4]))   # [1, 3]
```

Bài dưới đây làm tương tự với `k` lần chọn, chọn điểm **lớn nhất**, xử lý cả khi `k` lớn hơn số sinh
viên, và trả về tên thay vì cả bản ghi.
''',
             statement=r'''
Bảng điểm là list các tuple `(ten, diem)`. Viết hàm `top_k(ds, k)` trả về **list tên** của `k` sinh
viên có điểm cao nhất, xếp theo điểm **giảm dần**.

- Hai sinh viên bằng điểm: ai đứng trước trong `ds` thì đứng trước trong kết quả.
- Nếu `k` lớn hơn số sinh viên thì trả về tên của tất cả, theo đúng quy tắc trên. Nếu `k` là 0 thì trả về `[]`.
- **Không sửa** `ds`. Không dùng `sort`, `sorted`, `max`, `min`.

Ví dụ:

```python
ds = [("An", 7.5), ("Binh", 9.0), ("Chi", 7.5), ("Dung", 8.0)]
top_k(ds, 3)      # ['Binh', 'Dung', 'An']
```
''',
             starter=r'''
def top_k(ds, k):
    """Trả về list tên của k sinh viên điểm cao nhất, điểm giảm dần, ổn định.

    Tham số:
        ds (list): list các tuple (ten, diem). Không được sửa ds.
        k (int): số sinh viên cần lấy, k >= 0.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def top_k(ds, k):
    """Trả về list tên của k sinh viên điểm cao nhất, điểm giảm dần, ổn định."""
    con_lai = ds[:]                          # bản sao để không sửa ds
    kq = []
    for lan in range(min(k, len(ds))):
        vt = 0
        for i in range(1, len(con_lai)):
            if con_lai[i][1] > con_lai[vt][1]:   # lớn hơn HẲN: bằng điểm thì giữ người đứng trước
                vt = i
        kq.append(con_lai.pop(vt)[0])
    return kq
''',
             hints=["Làm trên bản sao `con_lai = ds[:]`. Mỗi lần lặp tìm vị trí người có điểm cao nhất trong `con_lai`, lấy tên rồi xoá người đó bằng `pop`.",
                    "Số lần lặp là `min(k, len(ds))` để không bị lỗi khi `k` lớn hơn số sinh viên.",
                    "Khi so điểm dùng `>` chứ không dùng `>=`: như vậy với hai người bằng điểm, người đứng trước được chọn trước."],
             tests=[dict(call='top_k([("An", 7.5), ("Binh", 9.0), ("Chi", 7.5), ("Dung", 8.0)], 3)',
                         expect="['Binh', 'Dung', 'An']"),
                    dict(call='top_k([("An", 7.5), ("Binh", 9.0), ("Chi", 7.5), ("Dung", 8.0)], 4)',
                         expect="['Binh', 'Dung', 'An', 'Chi']"),
                    dict(call='top_k([("An", 6), ("Binh", 8)], 5)', expect="['Binh', 'An']"),
                    dict(call='top_k([("An", 6), ("Binh", 8)], 0)', expect="[]"),
                    dict(call="top_k([], 2)", expect="[]"),
                    dict(call='top_k([("A", 5), ("B", 5), ("C", 5)], 2)', expect="['A', 'B']"),
                    dict(call='top_k([("A", 1), ("B", 2), ("C", 3)], 1)', expect="['C']"),
                    dict(setup='ds = [("An", 3), ("Binh", 9)]', call="top_k(ds, 2)", after="ds",
                         expect='[("An", 3), ("Binh", 9)]')]),
    ],
)


# ---- Hàm sinh câu hỏi -------------------------------------------------------
# Các hàm mô phỏng dưới đây chỉ dùng để tạo PHƯƠNG ÁN NHIỄU (kết quả của một hiểu lầm có thật).
# Đáp án đúng luôn lấy bằng cách chạy thật đoạn code hiển thị qua run().

def _ngau_nhien(rng, n, lo=1, hi=30):
    """n số nguyên khác nhau, chắc chắn chưa sắp xếp."""
    while True:
        a = rng.sample(range(lo, hi + 1), n)
        if a != sorted(a):
            return a


def _bubble(a, k, giam=False):
    a = a[:]
    n = len(a)
    for i in range(max(0, k)):
        for j in range(n - i - 1):
            if (a[j] < a[j + 1]) if giam else (a[j] > a[j + 1]):
                a[j], a[j + 1] = a[j + 1], a[j]
    return a


def _selection(a, k):
    a = a[:]
    for i in range(max(0, min(k, len(a)))):
        m = i
        for j in range(i + 1, len(a)):
            if a[j] < a[m]:
                m = j
        a[i], a[m] = a[m], a[i]
    return a


def _selection_doi_cho(a, k):
    """Hiểu lầm: lấy phần tử nhỏ nhất ra rồi chèn lên đầu (dời cả đoạn) thay vì hoán đổi."""
    a = a[:]
    for i in range(max(0, min(k, len(a)))):
        m = min(range(i, len(a)), key=lambda t: a[t])
        a.insert(i, a.pop(m))
    return a


def _insertion(a, k):
    a = a[:]
    for i in range(1, max(0, min(k, len(a) - 1)) + 1):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def _lay_phuong_an(rng, tao):
    """Gọi tao(rng) tới khi đủ 4 phương án khác nhau (dữ liệu ngẫu nhiên hiếm khi làm trùng hết)."""
    for _ in range(40):
        try:
            return tao(rng)
        except ValueError:
            continue
    raise ValueError("không tạo được đủ phương án nhiễu")


def gen_bubble_luot(rng):
    """Mảng sau 1 hoặc 2 lượt Bubble Sort."""
    def tao(rng):
        a = _ngau_nhien(rng, rng.randint(5, 6))
        k = rng.choice([1, 1, 2])
        if k == 1:
            code = (f"arr = {a}\nn = len(arr)\nfor j in range(n - 1):\n    if arr[j] > arr[j + 1]:\n"
                    f"        arr[j], arr[j + 1] = arr[j + 1], arr[j]\nprint(arr)")
            de = "Đoạn code chạy **lượt đầu tiên** của Bubble Sort. Nó in ra gì?"
        else:
            code = (f"arr = {a}\nn = len(arr)\nfor i in range(2):\n    for j in range(n - i - 1):\n"
                    f"        if arr[j] > arr[j + 1]:\n            arr[j], arr[j + 1] = arr[j + 1], arr[j]\nprint(arr)")
            de = "Đoạn code chạy **2 lượt đầu** của Bubble Sort. Nó in ra gì?"
        dung = run(code)
        sai = [_bubble(a, k + 1), _bubble(a, k - 1), sorted(a), _selection(a, k), _insertion(a, k),
               _bubble(a, k, giam=True), sorted(a, reverse=True)]
        opts, ans = options(dung, [str(x) for x in sai])
        lon = sorted(a)[-k:]
        explain = (f"Mỗi lượt so sánh các cặp kề nhau từ trái sang phải, phần tử trước lớn hơn thì đổi. "
                   f"Sau {k} lượt, {'phần tử lớn nhất ' + str(lon[0]) if k == 1 else 'hai phần tử lớn nhất ' + str(lon)} "
                   f"đã nằm đúng vị trí ở cuối, kết quả là `{dung}`.")
        if dung != str(sorted(a)):
            explain += f" Mảng chưa sắp xếp xong (`{sorted(a)}`) vì mới chạy {k} lượt."
        return dict(q=de, code=code, options=opts, answer=ans, level=2, explain=explain)
    return _lay_phuong_an(rng, tao)


def gen_selection_luot(rng):
    """Mảng sau k lượt Selection Sort."""
    def tao(rng):
        a = _ngau_nhien(rng, rng.randint(5, 6))
        k = rng.randint(1, 3)
        code = (f"arr = {a}\nn = len(arr)\nfor i in range({k}):\n    min_idx = i\n"
                f"    for j in range(i + 1, n):\n        if arr[j] < arr[min_idx]:\n            min_idx = j\n"
                f"    arr[i], arr[min_idx] = arr[min_idx], arr[i]\nprint(arr)")
        dung = run(code)
        sai = [_selection(a, k + 1), _selection(a, k - 1), _selection_doi_cho(a, k), sorted(a),
               _bubble(a, k), _insertion(a, k)]
        opts, ans = options(dung, [str(x) for x in sai])
        nho = sorted(a)[:k]
        explain = (f"Mỗi lượt tìm phần tử nhỏ nhất của phần chưa sắp xếp rồi **hoán đổi** với `arr[i]`. "
                   f"Sau {k} lượt, {k} phần tử nhỏ nhất {nho} đứng đầu mảng; các phần tử bị đổi chỗ thì nhảy tới "
                   f"vị trí cũ của phần tử nhỏ nhất. Kết quả: `{dung}`. Nếu dời cả đoạn thay vì hoán đổi sẽ ra "
                   f"`{_selection_doi_cho(a, k)}`, đó không phải Selection Sort của slide.")
        return dict(q=f"Đoạn code chạy **{k} lượt đầu** của Selection Sort. Nó in ra gì?",
                    code=code, options=opts, answer=ans, level=2, explain=explain)
    return _lay_phuong_an(rng, tao)


def gen_insertion_luot(rng):
    """Mảng sau k lượt Insertion Sort."""
    def tao(rng):
        a = _ngau_nhien(rng, rng.randint(5, 6))
        k = rng.randint(1, 3)
        code = (f"arr = {a}\nfor i in range(1, {k + 1}):\n    key = arr[i]\n    j = i - 1\n"
                f"    while j >= 0 and arr[j] > key:\n        arr[j + 1] = arr[j]\n        j -= 1\n"
                f"    arr[j + 1] = key\nprint(arr)")
        dung = run(code)
        sai = [_insertion(a, k + 1), _insertion(a, k - 1), sorted(a), _selection(a, k), _bubble(a, k),
               sorted(a[:k]) + a[k:]]
        opts, ans = options(dung, [str(x) for x in sai])
        explain = (f"Vòng `for` chạy {k} lượt (`i` từ 1 đến {k}), mỗi lượt chèn `arr[i]` vào đoạn đầu đã sắp xếp. "
                   f"Sau đó {k + 1} phần tử đầu `{a[:k + 1]}` đã có thứ tự với nhau thành `{sorted(a[:k + 1])}`, "
                   f"còn `{a[k + 1:]}` chưa được xét. Kết quả: `{dung}`.")
        return dict(q=f"Đoạn code chạy Insertion Sort nhưng chỉ **{k} lượt đầu**. Nó in ra gì?",
                    code=code, options=opts, answer=ans, level=2, explain=explain)
    return _lay_phuong_an(rng, tao)


def _nhi_phan(arr, value, tran=False):
    """Mô phỏng tìm kiếm nhị phân; tran=True là hiểu lầm làm tròn mid lên."""
    left, right = 0, len(arr) - 1
    mids, buoc = [], []
    while left <= right:
        mid = (left + right + (1 if tran else 0)) // 2
        mids.append(mid)
        if arr[mid] == value:
            buoc.append(f"`mid = {mid}`, `arr[{mid}] = {arr[mid]}` bằng {value} nên dừng")
            return mids, mid, left, buoc
        if arr[mid] < value:
            buoc.append(f"`mid = {mid}`, `arr[{mid}] = {arr[mid]}` < {value} nên `left = {mid + 1}`")
            left = mid + 1
        else:
            buoc.append(f"`mid = {mid}`, `arr[{mid}] = {arr[mid]}` > {value} nên `right = {mid - 1}`")
            right = mid - 1
    return mids, -1, left, buoc


def gen_nhi_phan(rng):
    """Dãy chỉ số mid và kết quả của tìm kiếm nhị phân."""
    def tao(rng):
        n = rng.randint(7, 11)
        arr = sorted(rng.sample(range(2, 60), n))
        if rng.random() < 0.55:
            value = rng.choice(arr)
        else:
            value = rng.choice([v for v in range(1, 62) if v not in arr])
        code = (f"arr = {arr}\nvalue = {value}\nleft, right = 0, len(arr) - 1\nmids = []\nkq = -1\n"
                f"while left <= right:\n    mid = (left + right) // 2\n    mids.append(mid)\n"
                f"    if arr[mid] == value:\n        kq = mid\n        break\n    elif arr[mid] < value:\n"
                f"        left = mid + 1\n    else:\n        right = mid - 1\nprint(mids, kq)")
        dung = run(code)
        mids, kq, left, buoc = _nhi_phan(arr, value)
        mids2, kq2, _l2, _b2 = _nhi_phan(arr, value, tran=True)
        sai = [f"{[arr[m] for m in mids]} {kq}", f"{mids2} {kq2}", f"{mids[:-1]} {kq}",
               f"{mids} {left if kq == -1 else kq + 1}", f"{mids} {kq - 1 if kq > 0 else len(mids)}",
               f"{mids + [mids[-1] + 1]} {kq}"]
        opts, ans = options(dung, sai)
        ket = (f"tìm thấy ở chỉ số {kq}" if kq != -1 else f"vòng lặp dừng khi `left > right`, `kq` giữ nguyên -1")
        explain = "Truy vết: " + "; ".join(buoc) + f". Vậy `mids = {mids}` và {ket}. Chú ý `mids` lưu **chỉ số**, không phải giá trị `arr[mid]`."
        return dict(q=f"Tìm kiếm nhị phân giá trị `{value}`, lưu mọi chỉ số `mid` đã xét. Đoạn code in ra gì?",
                    code=code, options=opts, answer=ans, level=2, explain=explain)
    return _lay_phuong_an(rng, tao)


def gen_tron_so_sanh(rng):
    """Số lần so sánh trong bước trộn của Merge Sort."""
    def tao(rng):
        vals = rng.sample(range(1, 40), rng.randint(5, 8))
        cut = rng.randint(2, len(vals) - 2)
        left, right = sorted(vals[:cut]), sorted(vals[cut:])
        code = (f"left = {left}\nright = {right}\nres = []\ni = j = 0\nso_sanh = 0\n"
                f"while i < len(left) and j < len(right):\n    so_sanh += 1\n    if left[i] < right[j]:\n"
                f"        res.append(left[i])\n        i += 1\n    else:\n        res.append(right[j])\n        j += 1\n"
                f"res.extend(left[i:])\nres.extend(right[j:])\nprint(so_sanh)")
        dung = run(code)
        c = int(dung)
        tong = len(left) + len(right)
        sai = [tong, tong - 1, min(len(left), len(right)), max(len(left), len(right)), c + 1, c - 1, c + 2]
        opts, ans = options(dung, sai)
        i = j = 0
        lan = []
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                lan.append(f"{left[i]}–{right[j]}")
                i += 1
            else:
                lan.append(f"{left[i]}–{right[j]}")
                j += 1
        het = "left" if i == len(left) else "right"
        con = right[j:] if het == "left" else left[i:]
        explain = (f"Các lần so sánh: {', '.join(lan)}. Lúc đó dãy `{het}` đã hết nên vòng lặp dừng sau {c} lần; "
                   f"phần còn lại `{con}` được nối bằng `extend` mà không cần so sánh. Số lần so sánh không phải lúc nào "
                   f"cũng bằng tổng số phần tử ({tong}).")
        return dict(q="Hàm trộn của Merge Sort có thêm biến đếm số lần so sánh. Đoạn code in ra gì?",
                    code=code, options=opts, answer=ans, level=2, explain=explain)
    return _lay_phuong_an(rng, tao)


def _partition_khong_doi_cuoi(a, low, high):
    """Hiểu lầm: quên bước cuối đưa pivot vào giữa."""
    a = a[:]
    pivot = a[high]
    i = low - 1
    for j in range(low, high):
        if a[j] <= pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    return i + 1, a


def gen_partition(rng):
    """Chỉ số trả về và mảng sau một lần partition (pivot là phần tử cuối)."""
    def tao(rng):
        a = rng.sample(range(1, 30), rng.randint(5, 7))
        if rng.random() < 0.7:
            low, high = 0, len(a) - 1
            goi = "partition(a, 0, len(a) - 1)"
        else:
            low, high = 1, len(a) - 1
            goi = f"partition(a, 1, {high})"
        code = (f"def partition(arr, low, high):\n    pivot = arr[high]\n    i = low - 1\n"
                f"    for j in range(low, high):\n        if arr[j] <= pivot:\n            i += 1\n"
                f"            arr[i], arr[j] = arr[j], arr[i]\n    arr[i + 1], arr[high] = arr[high], arr[i + 1]\n"
                f"    return i + 1\n\na = {a}\np = {goi}\nprint(p, a)")
        dung = run(code)
        p, kq = dung.split(" ", 1)
        p = int(p)
        p2, a2 = _partition_khong_doi_cuoi(a, low, high)
        sai = [f"{p - 1} {kq}", f"{p + 1} {kq}", f"{p} {sorted(a[:low]) + sorted(a[low:]) if low else sorted(a)}",
               f"{p2} {a2}", f"{p} {a}", f"{len(a) - 1 - p} {kq}"]
        opts, ans = options(dung, sai)
        pivot = a[high]
        nho = [x for x in a[low:high] if x <= pivot]
        explain = (f"`pivot = {pivot}`. Trong đoạn đang xét có {len(nho)} phần tử `<= {pivot}` "
                   f"({', '.join(map(str, nho)) if nho else 'không có'}), chúng được dồn về đầu đoạn theo thứ tự gặp; "
                   f"bước cuối đổi pivot vào chỉ số {p}. Kết quả `{kq}`: bên trái pivot đều `<= {pivot}`, bên phải đều lớn hơn, "
                   f"nhưng hai phía chưa chắc đã sắp xếp.")
        if low:
            explain += f" Phần tử `a[0] = {a[0]}` nằm ngoài đoạn nên giữ nguyên."
        return dict(q="Đoạn code gọi `partition` của slide. Nó in ra gì?", code=code, options=opts, answer=ans,
                    level=3, explain=explain)
    return _lay_phuong_an(rng, tao)


GENERATORS = [gen_bubble_luot, gen_selection_luot, gen_insertion_luot, gen_nhi_phan, gen_tron_so_sanh, gen_partition]
