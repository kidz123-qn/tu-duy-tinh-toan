SECTIONS = [
    dict(h="Chia để trị (divide and conquer)", gen=[], ask=[
        dict(id="d17-t1-01", topic="algo", type="concept", level=1,
             q="Nguyên lý **chia để trị** giải một bài toán như thế nào?",
             options=["Chia thành các bài toán con nhỏ hơn cùng dạng, giải từng bài con bằng chính cách đó, rồi ghép kết quả",
                      "Chia đôi dãy rồi chỉ giữ lại nửa có thể chứa đáp án, bỏ hẳn nửa kia",
                      "Lặp lại việc hoán đổi các cặp kề nhau cho đến khi không còn cặp sai thứ tự",
                      "Thử mọi cách sắp xếp có thể rồi chọn cách đúng"],
             answer=0,
             explain=r'''Chia để trị giải **mọi** phần con rồi kết hợp lại, như Merge Sort sắp xếp cả hai nửa rồi trộn. Chỉ giữ một nửa và bỏ nửa kia là ý tưởng của tìm kiếm nhị phân.'''),
        dict(id="d17-t1-02", topic="algo", type="concept", level=2,
             q="Merge Sort và Quick Sort cùng chia để trị. Phần việc chính (so sánh, sắp lại phần tử) của mỗi thuật toán nằm ở bước nào?",
             options=["Merge Sort ở bước trộn; Quick Sort ở bước chia (phân hoạch quanh pivot)",
                      "Merge Sort ở bước chia; Quick Sort ở bước trộn",
                      "Cả hai đều ở bước chia",
                      "Cả hai đều ở bước trộn"],
             answer=0,
             explain=r'''Merge Sort chia rất đơn giản (cắt đôi theo vị trí) và dồn việc vào bước trộn. Quick Sort làm việc khó ngay ở bước chia: đưa phần tử `<= pivot` sang trái, `> pivot` sang phải, nên sau đó không cần trộn.'''),
        dict(id="d17-t1-03", topic="algo", type="concept", level=1,
             q="Bước **Divide** của Merge Sort chia tiếp cho đến khi nào?",
             options=["Khi mỗi dãy con chỉ còn 0 hoặc 1 phần tử",
                      "Khi mỗi dãy con còn đúng 2 phần tử",
                      "Khi chia được đúng hai nửa bằng nhau",
                      "Khi dãy con đã có thứ tự tăng dần"],
             answer=0,
             explain=r'''Dãy 0 hoặc 1 phần tử thì đã sắp xếp sẵn và không chia nhỏ được nữa, đó là điểm dừng. Dãy 2 phần tử vẫn phải chia tiếp thành hai dãy 1 phần tử rồi trộn.'''),
        dict(id="d17-t1-04", topic="algo", type="concept", level=1,
             q="Ở bước **Conquer**, Merge Sort sắp xếp mỗi nửa bằng cách nào, và hàm như vậy gọi là gì?",
             options=["Gọi lại chính `merge_sort` trên nửa đó; đó là hàm đệ quy",
                      "Dùng Bubble Sort cho mỗi nửa; đó là thuật toán lai",
                      "Gọi `merge` trên nửa đó; đó là hàm trộn",
                      "Không sắp xếp gì, chỉ cắt đôi; đó là hàm lồng nhau"],
             answer=0,
             explain=r'''Theo slide, mỗi nửa được sắp xếp bằng **chính** Merge Sort, tức hàm tự gọi lại chính nó: hàm đệ quy. `merge` chỉ trộn hai dãy đã sắp xếp, không tự sắp xếp một dãy.'''),
        dict(id="d17-t1-05", topic="algo", type="output", level=3,
             q="Hàm `chia` in ra mọi dãy con nó nhận được khi chia đôi liên tục. Đoạn code in ra gì?",
             code=r'''
def chia(arr):
    print(arr)
    if len(arr) <= 1:
        return
    mid = len(arr) // 2
    chia(arr[:mid])
    chia(arr[mid:])

chia([5, 2, 8, 1])
''',
             options=["[5, 2, 8, 1]\n[5, 2]\n[5]\n[2]\n[8, 1]\n[8]\n[1]",
                      "[5, 2, 8, 1]\n[5, 2]\n[8, 1]\n[5]\n[2]\n[8]\n[1]",
                      "[5, 2, 8, 1]\n[5, 2]\n[8, 1]",
                      "[5]\n[2]\n[8]\n[1]"],
             answer=0, verify="stdout",
             explain=r'''Lời gọi `chia([5, 2])` phải chạy **xong**, kể cả hai lời gọi con của nó, rồi mới tới `chia([8, 1])`. Vì vậy nửa trái được chia tới tận dãy 1 phần tử trước, chứ không in hết một tầng rồi mới sang tầng sau.'''),
        dict(id="d17-t1-06", topic="algo", type="concept", level=1,
             q="Ở bước chia, Quick Sort tách các phần tử theo tiêu chí nào?",
             options=["Theo giá trị so với pivot: `<= pivot` sang trái, `> pivot` sang phải",
                      "Theo vị trí: nửa đầu và nửa sau của mảng",
                      "Theo chỉ số chẵn và chỉ số lẻ",
                      "Theo thứ tự xuất hiện: phần tử đầu tiên sang trái, còn lại sang phải"],
             answer=0,
             explain=r'''Quick Sort chọn một pivot rồi phân hoạch theo **giá trị**. Cắt theo vị trí thành hai nửa là cách chia của Merge Sort.'''),
    ]),
    dict(h="Trộn hai dãy đã sắp xếp: merge", gen=["algo.gen_tron_so_sanh"], ask=[
        dict(id="d17-t2-01", topic="algo", type="output", level=2,
             q="Đoạn code chạy vòng `while` của `merge` nhưng **chưa** nối phần còn lại. Nó in ra gì?",
             code=r'''
left, right = [3, 8], [1, 5, 9]
res, i, j = [], 0, 0
while i < len(left) and j < len(right):
    if left[i] < right[j]:
        res.append(left[i])
        i += 1
    else:
        res.append(right[j])
        j += 1
print(res, right[j:])
''',
             options=["[1, 3, 5, 8] [9]", "[1, 3, 5, 8, 9] []", "[1, 3, 5, 8] []", "[1, 3, 5] [8, 9]"], answer=0, verify="stdout",
             explain=r'''Lần lượt lấy 1, 3, 5, 8; lúc đó `left` đã hết nên vòng `while` dừng, số 9 vẫn nằm trong `right[j:]`. Đây chính là phần mà `res.extend(right[j:])` phải nối vào cuối.'''),
        dict(id="d17-t2-02", topic="algo", type="concept", level=1,
             q="Vì sao `merge` cần hai lệnh `res.extend(left[i:])` và `res.extend(right[j:])` sau vòng `while`?",
             options=["Vì vòng lặp dừng ngay khi một dãy hết, dãy kia có thể còn phần tử chưa lấy",
                      "Để sắp xếp lại `res` sau khi trộn",
                      "Để sao chép hai dãy gốc trước khi trộn",
                      "Vì vòng `while` luôn bỏ sót phần tử cuối của cả hai dãy"],
             answer=0,
             explain=r'''Điều kiện `i < len(left) and j < len(right)` sai ngay khi một dãy hết. Phần còn lại của dãy kia đã có thứ tự và không nhỏ hơn phần tử nào trong `res`, nên chỉ việc nối nguyên đoạn vào cuối.'''),
        dict(id="d17-t2-03", topic="algo", type="concept", level=1,
             q="Hàm `merge(left, right)` chỉ cho kết quả đã sắp xếp khi nào?",
             options=["Khi cả `left` và `right` đều đã được sắp xếp tăng dần",
                      "Khi `left` và `right` dài bằng nhau",
                      "Khi `left` và `right` không có phần tử chung",
                      "Khi `left` đã sắp xếp, còn `right` có thứ tự tùy ý"],
             answer=0,
             explain=r'''`merge` chỉ so sánh hai phần tử **đầu** chưa lấy của mỗi dãy, nên nó giả định mỗi dãy đã có thứ tự. Hai dãy lệch độ dài hay có phần tử trùng nhau vẫn được trộn đúng.'''),
        dict(id="d17-t2-04", topic="algo", type="concept", level=2,
             q="Ngay sau vòng `while` của `merge`, có thể **cả hai** `left[i:]` và `right[j:]` cùng khác rỗng không?",
             options=["Không, vì vòng lặp chỉ dừng khi ít nhất một dãy đã lấy hết",
                      "Có, khi hai dãy dài bằng nhau",
                      "Có, khi hai dãy có phần tử bằng nhau",
                      "Luôn luôn, vì vậy mới cần cả hai lệnh `extend`"],
             answer=0,
             explain=r'''Vòng lặp chạy khi **cả hai** dãy còn phần tử, nên lúc dừng thì ít nhất một dãy đã hết. Viết hai lệnh `extend` chỉ vì không biết trước dãy nào còn dư; một trong hai lệnh nối vào list rỗng.'''),
        dict(id="d17-t2-05", topic="algo", type="bug", level=2,
             q="Một bạn viết điều kiện vòng lặp của `merge` bằng `or` thay vì `and`. Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
left, right = [2, 6], [3]
res, i, j = [], 0, 0
while i < len(left) or j < len(right):
    if left[i] < right[j]:
        res.append(left[i])
        i += 1
    else:
        res.append(right[j])
        j += 1
print(res)
''',
             options=["Lỗi IndexError", "In ra [2, 3, 6]", "In ra [2, 3]", "Vòng lặp chạy vô hạn"], answer=0, verify="error:IndexError",
             explain=r'''Sau khi lấy 2 và 3, `right` đã hết (`j = 1`) nhưng `i < len(left)` vẫn đúng nên vòng lặp chạy tiếp và đọc `right[1]`: `IndexError`. Phải dùng `and` để dừng khi một dãy hết, rồi `extend` phần còn lại.'''),
        dict(id="d17-t2-06", topic="algo", type="concept", level=2,
             q="Trộn một dãy `m` phần tử với một dãy `n` phần tử (cả hai đã sắp xếp). `res` có bao nhiêu phần tử, và việc trộn tốn cỡ bao nhiêu bước?",
             options=["m + n phần tử, cỡ O(m + n) bước",
                      "m × n phần tử, cỡ O(m × n) bước",
                      "max(m, n) phần tử, cỡ O(max(m, n)) bước",
                      "m + n phần tử, cỡ O((m + n)²) bước"],
             answer=0,
             explain=r'''Mỗi bước đưa một phần tử vào `res` và không phần tử nào bị xét lại, nên tốn cỡ m + n bước. Đó là lý do mỗi tầng của Merge Sort trộn tổng cộng n phần tử trong O(n).'''),
    ]),
    dict(h="Merge Sort", gen=[], ask=[
        dict(id="d17-t3-01", topic="algo", type="concept", level=1,
             q="Trường hợp dừng `if len(arr) <= 1: return arr` của `merge_sort` dựa trên ý nào?",
             options=["Dãy 0 hoặc 1 phần tử đã được sắp xếp sẵn nên trả về luôn",
                      "Dãy 1 phần tử không trộn được nên phải bỏ khỏi kết quả",
                      "Để hàm trả về `None` khi gặp dãy rỗng",
                      "Để chỉ sắp xếp những dãy có độ dài chẵn"],
             answer=0,
             explain=r'''Đây là điểm dừng của đệ quy: dãy không thể chia nhỏ hơn và đã có thứ tự, nên trả lại chính nó. Thiếu dòng này thì hàm chia mãi và gây `RecursionError`.'''),
        dict(id="d17-t3-02", topic="algo", type="output", level=1,
             q="Bước chia của `merge_sort` dùng slicing. Đoạn code sau in ra gì?",
             code=r'''
arr = [5, 3, 8, 1]
mid = len(arr) // 2
left = arr[:mid]
left[0] = 0
print(arr, left)
''',
             options=["[5, 3, 8, 1] [0, 3]", "[0, 3, 8, 1] [0, 3]", "[5, 3, 8, 1] [0, 3, 8, 1]", "[0, 3, 8, 1] [5, 3]"], answer=0, verify="stdout",
             explain=r'''`arr[:mid]` tạo một list **mới**, nên sửa `left` không đụng tới `arr`. Đó là lý do `merge_sort` không sửa list gốc và phải trả kết quả về.'''),
        dict(id="d17-t3-03", topic="algo", type="bug", level=2,
             q="Một bạn bỏ bước trộn, chỉ nối hai nửa bằng `+`. Đoạn code in ra gì?",
             code=r'''
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    return merge_sort(arr[:mid]) + merge_sort(arr[mid:])

print(merge_sort([3, 1, 2]))
''',
             options=["[3, 1, 2]", "[1, 2, 3]", "Lỗi RecursionError", "[1, 3, 2]"], answer=0, verify="stdout",
             explain=r'''Chia đôi rồi nối lại theo đúng thứ tự cũ thì không phần tử nào đổi chỗ, nên kết quả giống hệt đầu vào. Mọi phép so sánh của Merge Sort nằm trong `merge`; hàm vẫn có trường hợp dừng nên không gây `RecursionError`.'''),
        dict(id="d17-t3-04", topic="algo", type="concept", level=2,
             q="Khi chạy `merge_sort([6, 2, 7, 1, 5])` của slide, lần gọi `merge` **cuối cùng** nhận hai đối số nào?",
             options=["[2, 6] và [1, 5, 7]", "[6, 2] và [7, 1, 5]", "[2, 6, 7] và [1, 5]", "[1, 2] và [5, 6, 7]"], answer=0,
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

log = []

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    sorted_left = merge_sort(arr[:mid])
    sorted_right = merge_sort(arr[mid:])
    log.append((sorted_left, sorted_right))
    return merge(sorted_left, sorted_right)

merge_sort([6, 2, 7, 1, 5])
a, b = log[-1]
print(str(a) + " và " + str(b))
''',
             explain=r'''`mid = 5 // 2 = 2` nên hai nửa là `[6, 2]` và `[7, 1, 5]`; mỗi nửa được sắp xếp xong (thành `[2, 6]` và `[1, 5, 7]`) rồi mới trộn lần cuối. Chọn `[6, 2]` và `[7, 1, 5]` là quên rằng hai nửa phải được sắp xếp trước khi trộn.'''),
        dict(id="d17-t3-05", topic="algo", type="concept", level=1,
             q="Vì sao Merge Sort có độ phức tạp O(n log n)?",
             options=["Có khoảng log₂(n) tầng chia đôi, mỗi tầng trộn tổng cộng n phần tử",
                      "Mỗi phần tử được so sánh với mọi phần tử khác đúng một lần",
                      "Mỗi lần chia chỉ giữ lại một nửa, giống tìm kiếm nhị phân",
                      "Mỗi lần gọi `merge` chỉ tốn log n bước"],
             answer=0,
             explain=r'''Chia đôi liên tục thì sau khoảng log₂(n) tầng mới còn các dãy 1 phần tử; ở mỗi tầng, các lần trộn cộng lại xử lý đủ n phần tử. So sánh mọi cặp là O(n²), còn chỉ giữ một nửa là O(log n) của tìm kiếm nhị phân.'''),
        dict(id="d17-t3-06", topic="algo", type="concept", level=1,
             q="Phát biểu nào đúng về `merge_sort` của slide?",
             options=["Trả về list mới đã sắp xếp; list truyền vào không bị thay đổi",
                      "Sắp xếp tại chỗ và trả về `None`",
                      "Sắp xếp tại chỗ và trả về chính list đó",
                      "Chỉ đúng khi số phần tử là lũy thừa của 2"],
             answer=0,
             explain=r'''Slicing và `merge` đều tạo list mới, nên muốn dùng kết quả phải viết `a = merge_sort(a)`. Sắp xếp tại chỗ và trả về `None` là Quick Sort; số phần tử lẻ vẫn chia được, một nửa chỉ nhiều hơn nửa kia một phần tử.'''),
    ]),
    dict(h="Quick Sort và hàm partition", gen=["algo.gen_partition"], ask=[
        dict(id="d17-t4-01", topic="algo", type="concept", level=1,
             q="Sau khi `p = partition(arr, low, high)` chạy xong, điều gì **chắc chắn** đúng?",
             options=["`arr[p]` là pivot và đã ở đúng vị trí cuối cùng; bên trái đều `<=` pivot, bên phải đều `>` pivot",
                      "Cả đoạn `arr[low..high]` đã được sắp xếp",
                      "Hai phía của pivot đều đã được sắp xếp",
                      "`p` luôn là chỉ số chính giữa của đoạn"],
             answer=0,
             explain=r'''`partition` chỉ đặt **một** phần tử (pivot) vào đúng chỗ và chia phần còn lại thành hai phía; hai phía chưa sắp xếp nên còn phải gọi đệ quy. Vị trí `p` phụ thuộc số phần tử `<= pivot`, không phải luôn ở giữa.'''),
        dict(id="d17-t4-02", topic="algo", type="concept", level=2,
             q="Trong `partition`, vì sao `i` bắt đầu từ `low - 1`?",
             options=["Vì lúc đầu vùng `<= pivot` chưa có phần tử nào; gặp phần tử `<= pivot` thì tăng `i` trước rồi mới hoán đổi",
                      "Để bỏ qua phần tử đầu tiên của đoạn",
                      "Vì chỉ số `-1` trỏ tới pivot ở cuối mảng",
                      "Để vòng `for j` chạy thêm một lần"],
             answer=0,
             explain=r'''`i` là chỉ số cuối của vùng `<= pivot`; vùng đang rỗng nên `i` nằm ngay trước `low`. Mỗi phần tử `<= pivot` làm vùng nới thêm một ô (`i += 1`) rồi được đổi vào đúng ô đó.'''),
        dict(id="d17-t4-03", topic="algo", type="output", level=2,
             q="Đoạn code thực hiện `partition` trên cả mảng (pivot là phần tử cuối). Nó in ra gì?",
             code=r'''
arr = [7, 3, 8, 1, 9, 4]
pivot = arr[5]
i = -1
for j in range(5):
    if arr[j] <= pivot:
        i += 1
        arr[i], arr[j] = arr[j], arr[i]
arr[i + 1], arr[5] = arr[5], arr[i + 1]
print(i + 1, arr)
''',
             options=["2 [3, 1, 4, 7, 9, 8]", "2 [1, 3, 4, 7, 8, 9]", "2 [3, 1, 8, 7, 9, 4]", "1 [3, 1, 4, 7, 9, 8]"], answer=0, verify="stdout",
             explain=r'''Chỉ 3 và 1 là `<= 4`, chúng được đổi lần lượt về chỉ số 0 và 1; cuối cùng pivot đổi vào chỉ số 2. Bên phải pivot là `7, 9, 8`: đều lớn hơn 4 nhưng chưa được sắp xếp.'''),
        dict(id="d17-t4-04", topic="algo", type="output", level=3,
             q="Đoạn code chạy `partition` trên mảng có nhiều phần tử **bằng pivot**. Nó in ra gì?",
             code=r'''
arr = [5, 2, 5, 7, 5]
pivot = arr[4]
i = -1
for j in range(4):
    if arr[j] <= pivot:
        i += 1
        arr[i], arr[j] = arr[j], arr[i]
arr[i + 1], arr[4] = arr[4], arr[i + 1]
print(i + 1, arr)
''',
             options=["3 [5, 2, 5, 5, 7]", "1 [2, 5, 5, 7, 5]", "3 [2, 5, 5, 5, 7]", "4 [5, 2, 5, 7, 5]"], answer=0, verify="stdout",
             explain=r'''Điều kiện là `<=`, nên cả 5, 2, 5 ở đầu đều thuộc vùng trái (`i` tăng tới 2), chỉ có 7 lớn hơn pivot. Pivot đổi chỗ với 7 và nằm ở chỉ số 3; `1 [2, 5, 5, 7, 5]` là kết quả nếu nhầm điều kiện thành `<`.'''),
        dict(id="d17-t4-05", topic="algo", type="bug", level=2,
             q="Hàm `partition` dưới đây **thiếu** lệnh hoán đổi cuối cùng của slide. Hậu quả là gì?",
             code=r'''
def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    return i + 1
''',
             options=["Pivot vẫn nằm ở cuối đoạn, nên `arr[i + 1]` không phải pivot và chỉ số trả về chia sai hai phía",
                      "Không ảnh hưởng gì, vì pivot đã ở đúng chỗ ngay từ đầu",
                      "Lỗi IndexError vì `i + 1` vượt khỏi đoạn",
                      "Đoạn bị sắp xếp theo thứ tự giảm dần"],
             answer=0,
             explain=r'''Vòng `for j` chỉ dồn các phần tử `<= pivot` về đầu đoạn, còn pivot vẫn đứng ở `arr[high]`. Lệnh hoán đổi cuối mới đưa pivot vào giữa hai vùng, đúng tại chỉ số `i + 1` mà hàm trả về.'''),
        dict(id="d17-t4-06", topic="algo", type="concept", level=1,
             q="Hàm `partition(arr, low, high)` của slide trả về gì?",
             options=["Chỉ số cuối cùng của pivot sau khi phân hoạch", "Giá trị của pivot",
                      "Một list mới đã được phân hoạch", "Số phần tử lớn hơn pivot"],
             answer=0,
             explain=r'''Hàm sửa đoạn tại chỗ rồi `return i + 1`, là vị trí pivot vừa được đặt vào. `quickSort` dùng chỉ số này để gọi đệ quy cho hai phía `low..pi - 1` và `pi + 1..high`.'''),
    ]),
    dict(h="quickSort đệ quy và trường hợp tệ nhất", gen=[], ask=[
        dict(id="d17-t5-01", topic="algo", type="concept", level=1,
             q="Vì sao thân `quickSort` được đặt trong `if low < high:`?",
             options=["Đoạn từ 2 phần tử trở lên mới cần phân hoạch; đoạn 0 hoặc 1 phần tử đã sắp xếp nên đệ quy dừng",
                      "Để pivot không bao giờ bằng 0",
                      "Vì `low` luôn nhỏ hơn `high` nên điều kiện này luôn đúng",
                      "Để chỉ sắp xếp phía bên trái của pivot"],
             answer=0,
             explain=r'''`low < high` sai khi đoạn rỗng (`low > high`) hoặc chỉ có một phần tử (`low == high`): đó là trường hợp dừng của đệ quy. Các lời gọi `(low, pi - 1)` và `(pi + 1, high)` thường tạo ra những đoạn như vậy.'''),
        dict(id="d17-t5-02", topic="algo", type="output", level=3,
             q="Hàm `qs` giữ đúng khung lời gọi của `quickSort`, nhưng giả sử mảng đã sắp xếp nên pivot luôn nằm yên ở cuối đoạn. Đoạn code in ra gì?",
             code=r'''
def qs(low, high):
    print(low, high)
    if low < high:
        pi = high          # mảng đã sắp xếp: partition trả về high
        qs(low, pi - 1)
        qs(pi + 1, high)

qs(0, 2)
''',
             options=["0 2\n0 1\n0 0\n2 1\n3 2", "0 2\n0 1\n0 0", "0 2\n0 0\n2 2", "0 2\n0 1\n0 0\n1 1\n2 2"], answer=0, verify="stdout",
             explain=r'''Mỗi lần chỉ tách được đúng pivot: phía trái còn cả đoạn trừ một phần tử, phía phải rỗng (`2 1` và `3 2` được in rồi dừng ngay). Đoạn n phần tử vì thế cần khoảng n tầng thay vì log n, tức trường hợp tệ nhất O(n²).'''),
        dict(id="d17-t5-03", topic="algo", type="concept", level=2,
             q="Quick Sort của slide chạy trên mảng **đã sắp xếp** `[1, 2, 3, 4, 5]`. Tổng cộng có bao nhiêu phép so sánh `arr[j] <= pivot`?",
             options=["10", "4", "0", "25"], answer=0,
             check=r'''
dem = 0

def partition(arr, low, high):
    global dem
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        dem += 1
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

quickSort([1, 2, 3, 4, 5], 0, 4)
print(dem)
''',
             explain=r'''Mỗi lần `partition` chỉ tách được pivot (phần tử lớn nhất): các đoạn dài 5, 4, 3, 2 tốn 4 + 3 + 2 + 1 = 10 phép so sánh, cỡ n²/2. Mảng đã có thứ tự không làm Quick Sort dừng sớm; ngược lại, đây là trường hợp tệ nhất.'''),
        dict(id="d17-t5-04", topic="algo", type="bug", level=2,
             q="Với `partition` của slide, một bạn viết lời gọi đệ quy thứ nhất là `quickSort(arr, low, pi)`. Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
def quickSort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quickSort(arr, low, pi)
        quickSort(arr, pi + 1, high)

a = [1, 2, 3]
quickSort(a, 0, len(a) - 1)
''',
             options=["Lỗi RecursionError", "Chạy bình thường, `a` vẫn là [1, 2, 3]", "Lỗi IndexError",
                      "Chạy bình thường nhưng `a` thành [3, 2, 1]"],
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
        quickSort(arr, low, pi)
        quickSort(arr, pi + 1, high)

a = [1, 2, 3]
try:
    quickSort(a, 0, len(a) - 1)
    print("Chạy bình thường")
except RecursionError:
    print("Lỗi RecursionError")
''',
             explain=r'''Pivot `3` là lớn nhất nên `pi = 2 = high`, và lời gọi `quickSort(arr, 0, 2)` lặp lại y hệt lời gọi ban đầu: đoạn không bao giờ nhỏ đi. Hai lời gọi đệ quy phải bỏ `pi` ra: `(low, pi - 1)` và `(pi + 1, high)`.'''),
        dict(id="d17-t5-05", topic="algo", type="concept", level=1,
             q="Độ phức tạp của Quick Sort trong trường hợp **trung bình** và **tệ nhất** lần lượt là gì?",
             options=["O(n log n) và O(n²)", "O(n²) và O(n²)", "O(n log n) và O(n log n)", "O(n) và O(n log n)"], answer=0,
             explain=r'''Khi pivot chia đoạn thành hai phần gần bằng nhau thì O(n log n); khi pivot luôn là lớn nhất hoặc nhỏ nhất của đoạn thì O(n²). Luôn O(n log n) là Merge Sort.'''),
        dict(id="d17-t5-06", topic="algo", type="concept", level=2,
             q="Với pivot là phần tử cuối, Quick Sort chạy trên mảng xếp **giảm dần** `[9, 7, 5, 3, 1]` thì rơi vào trường hợp nào?",
             options=["Tệ nhất O(n²), vì pivot luôn là phần tử lớn nhất hoặc nhỏ nhất của đoạn",
                      "Tốt nhất O(n), vì chỉ cần đảo ngược mảng",
                      "Trung bình O(n log n), vì chỉ mảng tăng dần mới là trường hợp xấu",
                      "Lỗi, vì pivot nhỏ nhất làm `partition` trả về -1"],
             answer=0,
             check=r'''
lech = []

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    lech.append(i + 1 in (low, high))
    return i + 1

def quickSort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quickSort(arr, low, pi - 1)
        quickSort(arr, pi + 1, high)

quickSort([9, 7, 5, 3, 1], 0, 4)
if all(lech) and len(lech) == 4:
    print("Tệ nhất O(n²), vì pivot luôn là phần tử lớn nhất hoặc nhỏ nhất của đoạn")
''',
             explain=r'''Phần tử cuối của mảng giảm dần là nhỏ nhất, nên lần phân hoạch đầu chỉ tách được nó ra; các đoạn sau cũng luôn có pivot là phần tử cực trị. Slide nói rõ: mảng đã sắp xếp sẵn **tăng hoặc giảm dần** đều là trường hợp tệ nhất.'''),
    ]),
    dict(h="Bảng so sánh năm thuật toán sắp xếp", gen=[], ask=[
        dict(id="d17-t6-01", topic="algo", type="concept", level=1,
             q="Trong năm thuật toán của bảng, những thuật toán nào có trường hợp tốt nhất O(n)?",
             options=["Bubble Sort (có cờ) và Insertion Sort", "Selection Sort và Insertion Sort",
                      "Merge Sort và Quick Sort", "Bubble Sort và Selection Sort"],
             answer=0,
             explain=r'''Với mảng đã sắp xếp, Bubble có cờ dừng sau một lượt và Insertion không phải dịch phần tử nào: O(n). Selection luôn O(n²); Merge luôn, còn Quick tốt nhất, là O(n log n).'''),
        dict(id="d17-t6-02", topic="algo", type="concept", level=2,
             q="Một bạn khẳng định: \"Quick Sort luôn nhanh hơn Merge Sort, vì cả hai đều O(n log n) mà Quick Sort không cần bộ nhớ phụ.\" Chỗ sai của khẳng định là gì?",
             options=["Quick Sort không phải luôn O(n log n): trường hợp tệ nhất là O(n²)",
                      "Quick Sort cần nhiều bộ nhớ phụ hơn Merge Sort",
                      "Merge Sort có trường hợp tệ nhất là O(n²)",
                      "Không có chỗ sai, Quick Sort luôn nhanh hơn"],
             answer=0,
             explain=r'''Bảng ghi Quick Sort tốt nhất và trung bình O(n log n) nhưng tệ nhất O(n²), tùy cách chọn pivot. Merge Sort mới là thuật toán luôn O(n log n), đổi lại cần bộ nhớ phụ cho bước trộn.'''),
        dict(id="d17-t6-03", topic="algo", type="concept", level=1,
             q="Thông điệp cuối của slide về việc chọn thuật toán sắp xếp là gì?",
             options=["Chọn theo bối cảnh, cân bằng giữa sự đơn giản và hiệu năng",
                      "Luôn dùng Quick Sort vì nhanh nhất trong thực tế",
                      "Luôn dùng Merge Sort vì luôn O(n log n)",
                      "Luôn dùng Bubble Sort vì dễ cài đặt nhất"],
             answer=0,
             explain=r'''Bubble, Selection, Insertion dễ hiểu, hợp để học và cho dữ liệu nhỏ; Merge và Quick hiệu quả với dữ liệu lớn. Không có thuật toán nào tốt nhất trong mọi tình huống.'''),
        dict(id="d17-t6-04", topic="algo", type="concept", level=2,
             q="Đối chiếu với bảng năm thuật toán, phát biểu nào dưới đây **sai**?",
             options=["Merge Sort sắp xếp tại chỗ nên không cần thêm bộ nhớ",
                      "Quick Sort có tính ổn định tùy cách cài đặt",
                      "Selection Sort tốn O(n²) trong mọi trường hợp",
                      "Bubble Sort là thuật toán ổn định"],
             answer=0,
             explain=r'''Bước trộn của Merge Sort tạo list mới (`res`), nên nó cần bộ nhớ phụ; đây là điểm trừ chính của nó trong bảng. Ba phát biểu còn lại đúng như bảng ghi.'''),
        dict(id="d17-t6-05", topic="algo", type="concept", level=1,
             q="Ngoài danh sách nhỏ hoặc gần sắp xếp, bảng còn ghi Insertion Sort được dùng ở đâu?",
             options=["Làm bước con trong thuật toán lai (như IntroSort)",
                      "Làm bước trộn trong Merge Sort",
                      "Làm hàm chọn pivot cho Quick Sort",
                      "Sắp xếp dữ liệu rất lớn thay cho Merge Sort"],
             answer=0,
             explain=r'''IntroSort = Quick + Heap + Insertion: khi đoạn con đã nhỏ, Insertion Sort chạy rất nhanh. Bước trộn của Merge Sort là hàm `merge`, không phải Insertion Sort.'''),
        dict(id="d17-t6-06", topic="algo", type="output", level=2,
             q="Đoạn code ước lượng số bước cỡ O(n²) và O(n log n) với `n = 16`. Nó in ra gì?",
             code=r'''
n = 16
log_n = 0
m = n
while m > 1:
    m = m // 2
    log_n += 1
print(n * n, n * log_n)
''',
             options=["256 64", "256 4", "32 64", "256 16"], answer=0, verify="stdout",
             explain=r'''Chia đôi 16 → 8 → 4 → 2 → 1 mất 4 lần nên `log_n = 4`; n² = 256 còn n log n = 64. Khoảng cách này càng lớn khi n tăng, vì vậy Merge và Quick Sort hợp với dữ liệu lớn.'''),
    ]),
]
