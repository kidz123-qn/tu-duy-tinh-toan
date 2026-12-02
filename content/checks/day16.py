SECTIONS = [
    dict(h="Bài toán sắp xếp và các nhóm thuật toán", gen=[], ask=[
        dict(id="d16-t1-01", topic="algo", type="concept", level=1,
             q="Một hàm sắp xếp **tại chỗ** (in place) có đặc điểm gì?",
             options=["Sửa trực tiếp list được truyền vào, không cần trả về list mới",
                      "Trả về một list mới đã sắp xếp, list gốc giữ nguyên",
                      "Chỉ sắp xếp được list có ít phần tử",
                      "Không dùng phép so sánh nào giữa các phần tử"],
             answer=0,
             explain=r'''Sắp xếp tại chỗ là hoán đổi ngay trong list được truyền vào, vì vậy ba hàm của slide không `return` gì (trả về `None`). Trả về list mới là một cách làm khác, không phải tại chỗ.'''),
        dict(id="d16-t1-02", topic="algo", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [3, 8, 1, 6]
a[1], a[3] = a[3], a[1]
print(a)
''',
             options=["[3, 6, 1, 8]", "[1, 8, 3, 6]", "[3, 6, 1, 6]", "[3, 8, 1, 6]"], answer=0, verify="stdout",
             explain=r'''Gán tuple tính vế phải `(a[3], a[1])` là `(6, 8)` trước rồi mới gán, nên hai phần tử ở chỉ số 1 và 3 đổi chỗ cho nhau. `[1, 8, 3, 6]` là kết quả nếu đếm vị trí từ 1.'''),
        dict(id="d16-t1-03", topic="algo", type="output", level=2,
             q="Một bạn hoán đổi hai phần tử bằng hai lệnh gán riêng. Đoạn code in ra gì?",
             code=r'''
a = [4, 9]
a[0] = a[1]
a[1] = a[0]
print(a)
''',
             options=["[9, 9]", "[9, 4]", "[4, 4]", "[4, 9]"], answer=0, verify="stdout",
             explain=r'''Lệnh đầu đã ghi đè `a[0]` thành 9, nên lệnh sau chép lại chính số 9 đó và giá trị 4 bị mất. Muốn hoán đổi phải viết `a[0], a[1] = a[1], a[0]`.'''),
        dict(id="d16-t1-04", topic="algo", type="output", level=2,
             q="Hàm `doi_dau_cuoi` sửa list tại chỗ. Đoạn code in ra gì?",
             code=r'''
def doi_dau_cuoi(arr):
    arr[0], arr[-1] = arr[-1], arr[0]

a = [5, 2, 7]
a = doi_dau_cuoi(a)
print(a)
''',
             options=["None", "[7, 2, 5]", "[5, 2, 7]", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''Hàm có sửa list, nhưng không `return` nên trả về `None`; lệnh `a = doi_dau_cuoi(a)` làm `a` trỏ tới `None`. Với hàm sắp xếp tại chỗ chỉ cần gọi `doi_dau_cuoi(a)`, không gán lại.'''),
        dict(id="d16-t1-05", topic="algo", type="concept", level=1,
             q="Theo cách chia nhóm của slide, thuật toán nào **không** dựa trên so sánh?",
             options=["Radix Sort", "Insertion Sort", "Merge Sort", "Quick Sort"], answer=0,
             explain=r'''Radix Sort và Counting Sort thuộc nhóm không dựa trên so sánh (non-comparison). Insertion, Merge, Quick đều quyết định thứ tự bằng cách so sánh từng cặp phần tử.'''),
        dict(id="d16-t1-06", topic="algo", type="concept", level=2,
             q="Sắp xếp `[('An', 7), ('Binh', 5), ('Chi', 7)]` tăng dần theo điểm bằng một thuật toán **ổn định**. Thứ tự tên sau khi sắp xếp là gì?",
             options=["Binh, An, Chi", "Binh, Chi, An", "An, Chi, Binh", "Chi, An, Binh"], answer=0,
             explain=r'''Ổn định nghĩa là các phần tử bằng nhau giữ thứ tự tương đối ban đầu: `An` và `Chi` cùng 7 điểm, `An` đứng trước nên vẫn đứng trước. `Binh, Chi, An` chỉ có thể là kết quả của một thuật toán không ổn định.'''),
    ]),
    dict(h="Bubble Sort: nổi bọt", gen=["algo.gen_bubble_luot"], ask=[
        dict(id="d16-t2-01", topic="algo", type="concept", level=1,
             q="Vì sao vòng trong của Bubble Sort là `range(0, n - i - 1)`?",
             options=["Sau `i` lượt, `i` phần tử cuối đã đúng chỗ; còn `- 1` để `arr[j + 1]` không vượt khỏi mảng",
                      "Sau `i` lượt, `i` phần tử **đầu** đã đúng chỗ nên được bỏ qua",
                      "Để không so sánh một phần tử với chính nó",
                      "Vì mỗi lượt đưa phần tử nhỏ nhất về đầu mảng"],
             answer=0,
             explain=r'''Mỗi lượt đẩy phần tử lớn nhất của phần chưa sắp xếp về cuối, nên lượt sau không cần xét lại `i` ô cuối. Đưa phần tử nhỏ nhất về đầu là đặc điểm của Selection Sort.'''),
        dict(id="d16-t2-02", topic="algo", type="concept", level=1,
             q="Trong Bubble Sort của slide, cờ `swapped` dùng để làm gì?",
             options=["Phát hiện một lượt không có hoán đổi nào để dừng sớm, vì khi đó mảng đã sắp xếp",
                      "Đếm tổng số lần hoán đổi",
                      "Ghi nhớ vị trí của phần tử lớn nhất",
                      "Bắt buộc phải có, thiếu nó thì mảng bị sắp xếp sai"],
             answer=0,
             explain=r'''Cả lượt không hoán đổi nghĩa là mọi cặp kề nhau đã đúng thứ tự, nên `break`. Bỏ cờ thì thuật toán vẫn đúng, chỉ mất trường hợp tốt nhất O(n).'''),
        dict(id="d16-t2-03", topic="algo", type="output", level=2,
             q="Đoạn code chạy **lượt đầu tiên** của Bubble Sort trên một mảng có phần tử nhỏ nhất nằm ở cuối. Nó in ra gì?",
             code=r'''
arr = [2, 3, 4, 5, 1]
n = len(arr)
for j in range(0, n - 1):
    if arr[j] > arr[j + 1]:
        arr[j], arr[j + 1] = arr[j + 1], arr[j]
print(arr)
''',
             options=["[2, 3, 4, 1, 5]", "[1, 2, 3, 4, 5]", "[1, 3, 4, 5, 2]", "[2, 3, 4, 5, 1]"], answer=0, verify="stdout",
             explain=r'''Chỉ cặp cuối `(5, 1)` sai thứ tự nên chỉ có một lần hoán đổi: số 1 lùi được đúng một ô, còn 5 về cuối. `[1, 3, 4, 5, 2]` là một lượt của Selection Sort (đổi phần tử nhỏ nhất lên đầu).'''),
        dict(id="d16-t2-04", topic="algo", type="output", level=2,
             q="Bubble Sort **không có cờ** `swapped` chạy trên mảng đã sắp xếp; biến `dem` đếm số phép so sánh. Đoạn code in ra gì?",
             code=r'''
arr = [1, 2, 3, 4]
n = len(arr)
dem = 0
for i in range(n):
    for j in range(0, n - i - 1):
        dem += 1
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
print(dem)
''',
             options=["6", "3", "16", "0"], answer=0, verify="stdout",
             explain=r'''Không có cờ thì không dừng sớm: các lượt vẫn so sánh 3 + 2 + 1 = 6 lần dù không hoán đổi gì. Có cờ `swapped` thì chỉ tốn 3 phép so sánh của lượt đầu rồi `break`.'''),
        dict(id="d16-t2-05", topic="algo", type="bug", level=3,
             q="Một bạn đặt `swapped = False` **trước** vòng `for i` thay vì ở đầu mỗi lượt. Hậu quả là gì?",
             code=r'''
def bubble_sort(arr):
    n = len(arr)
    swapped = False
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
''',
             options=["Vẫn sắp xếp đúng, nhưng sau lần hoán đổi đầu tiên cờ luôn là `True` nên không còn dừng sớm được",
                      "Mảng bị sắp xếp sai",
                      "Luôn dừng sau đúng một lượt",
                      "Lỗi NameError vì `swapped` nằm ngoài vòng lặp"],
             answer=0,
             explain=r'''Cờ phải được đặt lại `False` ở **đầu mỗi lượt** để kiểm tra riêng lượt đó. Đặt một lần ở ngoài thì khi đã thành `True` nó không quay về `False` nữa; các lượt vẫn chạy đủ nên kết quả đúng, chỉ chậm hơn.'''),
        dict(id="d16-t2-06", topic="algo", type="output", level=2,
             q="Đoạn code chỉ chạy **hai lượt** Bubble Sort. Nó in ra gì?",
             code=r'''
arr = [4, 2, 5, 1, 3]
n = len(arr)
for i in range(2):
    for j in range(0, n - i - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
print(arr)
''',
             options=["[2, 1, 3, 4, 5]", "[2, 4, 1, 3, 5]", "[1, 2, 3, 4, 5]", "[1, 2, 5, 4, 3]"], answer=0, verify="stdout",
             explain=r'''Lượt 1 đẩy 5 về cuối: `[2, 4, 1, 3, 5]`; lượt 2 đẩy 4 về đứng trước 5: `[2, 1, 3, 4, 5]`. Sau 2 lượt chỉ chắc chắn hai phần tử lớn nhất đúng chỗ; `[1, 2, 5, 4, 3]` là kết quả 2 lượt Selection Sort.'''),
    ]),
    dict(h="Selection Sort: chọn nhỏ nhất", gen=["algo.gen_selection_luot"], ask=[
        dict(id="d16-t3-01", topic="algo", type="concept", level=1,
             q="Theo cài đặt của slide, mỗi lượt Selection Sort chạy lệnh hoán đổi bao nhiêu lần?",
             options=["Đúng một lần, sau khi vòng trong tìm xong vị trí nhỏ nhất",
                      "Mỗi khi gặp một phần tử nhỏ hơn thì hoán đổi ngay",
                      "Mỗi cặp kề nhau sai thứ tự thì hoán đổi một lần",
                      "Không hoán đổi, chỉ dịch các phần tử lớn hơn sang phải"],
             answer=0,
             explain=r'''Vòng trong chỉ cập nhật `min_idx`; lệnh hoán đổi nằm sau vòng trong nên mỗi lượt chạy đúng một lần. Hoán đổi từng cặp kề nhau là Bubble Sort, dịch phần tử là Insertion Sort.'''),
        dict(id="d16-t3-02", topic="algo", type="concept", level=2,
             q="Vì sao vòng trong của Selection Sort lưu **vị trí** `min_idx` chứ không chỉ lưu giá trị nhỏ nhất?",
             options=["Vì bước hoán đổi sau vòng trong cần biết phần tử nhỏ nhất đang nằm ở đâu",
                      "Vì so sánh chỉ số nhanh hơn so sánh giá trị",
                      "Vì giá trị nhỏ nhất có thể xuất hiện nhiều lần nên không lưu được",
                      "Vì Python không cho gán giá trị phần tử vào biến trong vòng lặp"],
             answer=0,
             explain=r'''Lệnh `arr[i], arr[min_idx] = arr[min_idx], arr[i]` hoán đổi theo vị trí. Chỉ biết giá trị nhỏ nhất thì không biết phải đổi ô nào với `arr[i]`.'''),
        dict(id="d16-t3-03", topic="algo", type="output", level=1,
             q="Đoạn code là vòng trong của lượt đầu tiên (`i = 0`) trong Selection Sort. Nó in ra gì?",
             code=r'''
arr = [8, 5, 9, 2, 7]
min_idx = 0
for j in range(1, len(arr)):
    if arr[j] < arr[min_idx]:
        min_idx = j
print(min_idx, arr[min_idx])
''',
             options=["3 2", "1 5", "4 2", "0 8"], answer=0, verify="stdout",
             explain=r'''`min_idx` thành 1 khi gặp 5, rồi thành 3 khi gặp 2; số 7 không nhỏ hơn 2 nên giữ nguyên. `1 5` là dừng ở phần tử nhỏ hơn đầu tiên, nhưng vòng trong luôn quét tới hết mảng.'''),
        dict(id="d16-t3-04", topic="algo", type="bug", level=3,
             q="Lệnh hoán đổi bị thụt lề vào **trong** vòng `for j`. Đoạn code in ra gì?",
             code=r'''
arr = [3, 1, 2]
n = len(arr)
for i in range(n):
    min_idx = i
    for j in range(i + 1, n):
        if arr[j] < arr[min_idx]:
            min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
print(arr)
''',
             options=["[2, 1, 3]", "[1, 2, 3]", "[3, 1, 2]", "[1, 3, 2]"], answer=0, verify="stdout",
             explain=r'''Hoán đổi ngay giữa chừng làm ô `min_idx` không còn chứa phần tử nhỏ nhất (giá trị ở đó vừa bị đổi đi), nên các so sánh sau sai và kết quả là `[2, 1, 3]`. Lệnh hoán đổi phải nằm sau vòng trong, mỗi lượt một lần.'''),
        dict(id="d16-t3-05", topic="algo", type="concept", level=2,
             q="Phát biểu nào về Selection Sort là **sai**?",
             options=["Nếu mảng đã sắp xếp sẵn, nó dừng sớm ngay sau lượt đầu tiên",
                      "Sau lượt `i`, vị trí `i` đã chứa đúng phần tử cuối cùng của nó",
                      "Mỗi lượt có đúng một lệnh hoán đổi",
                      "Vòng trong luôn quét hết phần chưa sắp xếp"],
             answer=0,
             explain=r'''Selection Sort không có cờ dừng sớm: kể cả khi mảng đã sắp xếp, mọi lượt vẫn quét hết phần còn lại, nên luôn O(n²). Dừng sớm là đặc điểm của Bubble Sort có cờ `swapped`.'''),
        dict(id="d16-t3-06", topic="algo", type="output", level=2,
             q="Selection Sort chạy **hai lượt** trên một mảng xếp ngược. Đoạn code in ra gì?",
             code=r'''
arr = [9, 7, 5, 3, 1]
n = len(arr)
for i in range(2):
    min_idx = i
    for j in range(i + 1, n):
        if arr[j] < arr[min_idx]:
            min_idx = j
    arr[i], arr[min_idx] = arr[min_idx], arr[i]
print(arr)
''',
             options=["[1, 3, 5, 7, 9]", "[1, 7, 5, 3, 9]", "[1, 3, 9, 7, 5]", "[5, 3, 1, 7, 9]"], answer=0, verify="stdout",
             explain=r'''Lượt 0 đổi 9 với 1: `[1, 7, 5, 3, 9]`; lượt 1 đổi 7 với 3: `[1, 3, 5, 7, 9]`. Phần tử bị đổi nhảy thẳng tới vị trí cũ của phần tử nhỏ nhất, không dời cả đoạn; `[5, 3, 1, 7, 9]` là kết quả 2 lượt Bubble Sort.'''),
    ]),
    dict(h="Insertion Sort: chèn vào đoạn đã sắp xếp", gen=["algo.gen_insertion_luot"], ask=[
        dict(id="d16-t4-01", topic="algo", type="concept", level=1,
             q="Vì sao vòng ngoài của Insertion Sort bắt đầu từ `i = 1`?",
             options=["Vì đoạn chỉ gồm phần tử đầu tiên đã được coi là sắp xếp",
                      "Vì phần tử đầu tiên luôn là phần tử nhỏ nhất",
                      "Vì chỉ số 0 gây lỗi trong vòng `while`",
                      "Vì phần tử đầu tiên được xét ở lượt cuối cùng"],
             answer=0,
             explain=r'''Một đoạn chỉ có một phần tử thì luôn có thứ tự, nên việc chèn bắt đầu từ phần tử thứ hai. Phần tử đầu không nhất thiết nhỏ nhất; nó có thể bị dịch sang phải ở các lượt sau.'''),
        dict(id="d16-t4-02", topic="algo", type="concept", level=2,
             q="Vòng `while j >= 0 and arr[j] > key` của Insertion Sort dừng khi nào?",
             options=["Khi `j` đã lùi quá đầu mảng (`j < 0`) hoặc gặp phần tử `arr[j] <= key`",
                      "Khi gặp phần tử `arr[j] > key`",
                      "Chỉ khi `j < 0`, tức `key` luôn được chèn vào đầu mảng",
                      "Sau đúng một lần dịch phần tử"],
             answer=0,
             explain=r'''Vòng lặp dịch sang phải mọi phần tử lớn hơn `key`. Gặp một phần tử không lớn hơn `key`, hoặc đã hết đoạn bên trái, thì dừng và đặt `key` vào ô `j + 1`.'''),
        dict(id="d16-t4-03", topic="algo", type="output", level=1,
             q="Đoạn code thực hiện **một bước chèn** (với `i = 3`) của Insertion Sort. Nó in ra gì?",
             code=r'''
arr = [2, 5, 8, 4, 1]
key = arr[3]
j = 2
while j >= 0 and arr[j] > key:
    arr[j + 1] = arr[j]
    j -= 1
arr[j + 1] = key
print(arr)
''',
             options=["[2, 4, 5, 8, 1]", "[1, 2, 4, 5, 8]", "[2, 5, 4, 8, 1]", "[4, 2, 5, 8, 1]"], answer=0, verify="stdout",
             explain=r'''`key = 4`: dịch 8 rồi 5 sang phải, dừng ở 2 vì `2 > 4` sai, đặt 4 vào ô chỉ số 1. Một bước chỉ chèn một phần tử; số 1 ở cuối chưa được xét.'''),
        dict(id="d16-t4-04", topic="algo", type="output", level=2,
             q="Đoạn code dịch các phần tử nhưng **chưa** đặt `key` vào chỗ trống. Nó in ra gì?",
             code=r'''
arr = [3, 6, 9, 5]
key = arr[3]
j = 2
while j >= 0 and arr[j] > key:
    arr[j + 1] = arr[j]
    j -= 1
print(arr, j)
''',
             options=["[3, 6, 6, 9] 0", "[3, 5, 6, 9] 0", "[3, 6, 9, 9] 1", "[3, 6, 9, 5] 2"], answer=0, verify="stdout",
             explain=r'''Dịch 9 rồi 6 sang phải làm list tạm thời có hai số 6; giá trị 5 không mất vì đã lưu trong `key`. Vòng dừng ở `j = 0` (vì `3 > 5` sai), nên lệnh `arr[j + 1] = key` tiếp theo sẽ ghi 5 vào chỉ số 1.'''),
        dict(id="d16-t4-05", topic="algo", type="bug", level=2,
             q="Một bạn bỏ điều kiện `j >= 0` trong vòng `while`. Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
arr = [5, 1]
for i in range(1, len(arr)):
    key = arr[i]
    j = i - 1
    while arr[j] > key:
        arr[j + 1] = arr[j]
        j -= 1
    arr[j + 1] = key
print(arr)
''',
             options=["Lỗi IndexError", "In ra [1, 5]", "In ra [5, 1]", "Vòng lặp chạy vô hạn"], answer=0, verify="error:IndexError",
             explain=r'''Khi `key` nhỏ hơn mọi phần tử, `j` lùi qua 0. Chỉ số âm như `arr[-1]` vẫn hợp lệ nên vòng chưa dừng ngay, nhưng `j` giảm tiếp tới -3 thì vượt khỏi list 2 phần tử và gây `IndexError`.'''),
        dict(id="d16-t4-06", topic="algo", type="concept", level=1,
             q="Trong Insertion Sort, vì sao phải lưu `key = arr[i]` trước khi dịch phần tử?",
             options=["Vì lần dịch đầu tiên `arr[j + 1] = arr[j]` ghi đè lên chính ô `arr[i]`",
                      "Vì `key` giúp vòng lặp chạy nhanh hơn",
                      "Vì `arr[i]` bị xóa khỏi list khi bắt đầu vòng `while`",
                      "Vì Python không cho đọc `arr[i]` bên trong vòng `while`"],
             answer=0,
             explain=r'''Với `j = i - 1`, lệnh `arr[j + 1] = arr[j]` ghi vào đúng ô `arr[i]`. Không lưu trước vào `key` thì giá trị cần chèn bị mất.'''),
    ]),
    dict(h="So sánh ba thuật toán", gen=[], ask=[
        dict(id="d16-t5-01", topic="algo", type="concept", level=1,
             q="Trong Bubble (có cờ), Selection và Insertion, thuật toán nào vẫn tốn O(n²) **ngay cả** với mảng đã sắp xếp?",
             options=["Selection Sort", "Bubble Sort có cờ `swapped`", "Insertion Sort",
                      "Không thuật toán nào, cả ba đều O(n) với mảng đã sắp xếp"],
             answer=0,
             explain=r'''Selection Sort luôn quét hết phần chưa sắp xếp để tìm phần tử nhỏ nhất, nên tốt nhất cũng là O(n²). Bubble có cờ và Insertion chỉ tốn O(n) khi mảng đã sắp xếp.'''),
        dict(id="d16-t5-02", topic="algo", type="concept", level=2,
             q="Mảng `[6, 2, 8, 1, 5]` sau **một lượt** của một thuật toán trở thành `[1, 2, 8, 6, 5]`. Đó là thuật toán nào?",
             options=["Selection Sort", "Bubble Sort", "Insertion Sort", "Không thể là thuật toán nào trong ba"], answer=0,
             explain=r'''Phần tử nhỏ nhất `1` đã lên đầu bằng cách đổi chỗ với `6`: đúng một lượt Selection Sort. Một lượt Bubble cho `[2, 6, 1, 5, 8]` (lớn nhất về cuối), một lượt Insertion cho `[2, 6, 8, 1, 5]`.'''),
        dict(id="d16-t5-03", topic="algo", type="concept", level=2,
             q="Mảng `[5, 1, 4, 2, 3]` sau **hai lượt** của một thuật toán trở thành `[1, 4, 5, 2, 3]`. Đó là thuật toán nào?",
             options=["Insertion Sort", "Bubble Sort", "Selection Sort", "Không thể là thuật toán nào trong ba"], answer=0,
             explain=r'''Ba phần tử đầu `5, 1, 4` được xếp lại thành `1, 4, 5`, phần sau giữ nguyên: dấu hiệu của Insertion Sort sau 2 lượt. Selection sau 2 lượt cho `[1, 2, 4, 5, 3]`, còn Bubble cho `[1, 2, 3, 4, 5]`.'''),
        dict(id="d16-t5-04", topic="algo", type="concept", level=1,
             q="Mỗi lần đổi chỗ hai phần tử rất tốn kém, còn số phần tử thì nhỏ. Theo bảng so sánh, thuật toán nào hợp lý nhất?",
             options=["Selection Sort", "Bubble Sort", "Insertion Sort", "Ba thuật toán tốn số lần hoán đổi như nhau"], answer=0,
             explain=r'''Selection Sort chỉ hoán đổi một lần mỗi lượt, ít hơn hẳn Bubble Sort, nên bảng ghi nó hợp khi chi phí hoán đổi cao nhưng n nhỏ. Bubble Sort có thể hoán đổi ở gần như mọi phép so sánh.'''),
        dict(id="d16-t5-05", topic="algo", type="concept", level=2,
             q="Về trạng thái mảng sau `k` lượt, phát biểu nào **sai**?",
             options=["Sau `k` lượt Insertion Sort, `k` phần tử nhỏ nhất của mảng đã nằm đúng chỗ ở đầu",
                      "Sau `k` lượt Bubble Sort, `k` phần tử lớn nhất đã nằm đúng chỗ ở cuối",
                      "Sau `k` lượt Selection Sort, `k` phần tử nhỏ nhất đã nằm đúng chỗ ở đầu",
                      "Sau `k` lượt Insertion Sort, `k + 1` phần tử đầu tiên đã có thứ tự với nhau"],
             answer=0,
             explain=r'''Insertion Sort chỉ sắp lại `k + 1` phần tử **đầu tiên** với nhau; một phần tử nhỏ hơn ở phía sau vẫn có thể được chèn lên trước chúng ở lượt sau. "k phần tử nhỏ nhất ở đầu" là đặc điểm của Selection Sort.'''),
        dict(id="d16-t5-06", topic="algo", type="output", level=2,
             q="Đoạn code chạy **hai lượt** Insertion Sort rồi in phần tử đầu và ba phần tử đầu. Nó in ra gì?",
             code=r'''
a = [7, 3, 5, 1, 2]
for i in range(1, 3):
    key = a[i]
    j = i - 1
    while j >= 0 and a[j] > key:
        a[j + 1] = a[j]
        j -= 1
    a[j + 1] = key
print(a[0], a[:3])
''',
             options=["3 [3, 5, 7]", "1 [1, 2, 5]", "1 [1, 3, 5]", "3 [3, 7, 5]"], answer=0, verify="stdout",
             explain=r'''Hai lượt chỉ sắp lại ba phần tử đầu `7, 3, 5` thành `3, 5, 7`; số 1 và 2 chưa được xét nên `a[0]` là 3, chưa phải nhỏ nhất. `1 [1, 2, 5]` là kết quả 2 lượt Selection Sort.'''),
    ]),
]
