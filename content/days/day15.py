DAY = dict(
    day=15,
    theory=[
        dict(h="Tìm kiếm và hai câu hỏi trước khi chọn thuật toán", md=r'''
Tìm một tên trong danh sách lớp, tìm một từ trong từ điển: tìm kiếm là việc máy tính phải làm liên
tục. **Thuật toán tìm kiếm** dùng để **kiểm tra một phần tử có tồn tại hay không**, hoặc **lấy ra
vị trí** của nó trong nguồn dữ liệu. Trước khi chọn thuật toán, slide yêu cầu trả lời hai câu hỏi
về dữ liệu:

- Danh sách **đã sắp xếp hay chưa**? Đã sắp xếp thì có cách tìm nhanh hơn nhiều; chưa sắp xếp thì
  chỉ còn cách xem từng phần tử.
- Các phần tử là **duy nhất hay có trùng lặp**? Nếu có trùng thì phải rõ mình cần vị trí **đầu
  tiên** hay **tất cả** các vị trí.

| Loại | Mô tả | Ví dụ |
|---|---|---|
| Tuần tự | Duyệt lần lượt từng phần tử | Tìm kiếm tuyến tính (Linear Search) |
| Theo khoảng | Chia dãy thành các khoảng để thu hẹp vùng tìm kiếm | Tìm kiếm nhị phân (Binary Search), chỉ trên dãy đã sắp xếp |

> Tra một từ trong từ điển, bạn không lật từng trang (tuần tự) mà mở ra giữa rồi quyết định lật về
> trước hay về sau (theo khoảng). Làm được vậy là nhờ từ điển đã xếp theo thứ tự chữ cái.
'''),
        dict(h="Tìm kiếm tuyến tính (Linear Search)", md=r'''
Đây là cách tìm tự nhiên nhất: bắt đầu từ phần tử đầu tiên, so sánh lần lượt với giá trị cần tìm.
Dừng khi tìm thấy, hoặc khi đã duyệt hết danh sách. Dữ liệu **không cần sắp xếp**.

```python
# Độ phức tạp O(n)
def linear_search(arr, value):
    for i in range(len(arr)):
        if arr[i] == value:   # tìm thấy
            return i
    return -1                 # duyệt hết mà không thấy

diem = [7, 9, 5, 9, 6]
print(linear_search(diem, 9))    # 1  (lần xuất hiện ĐẦU TIÊN)
print(linear_search(diem, 10))   # -1
```

Hàm trả về **chỉ số** của phần tử tìm thấy. Lời gọi `linear_search(diem, 9)` chạy như sau:

| `i` | `arr[i]` | `arr[i] == 9`? | Việc xảy ra |
|---|---|---|---|
| 0 | 7 | Sai | Lặp tiếp |
| 1 | 9 | Đúng | `return 1`, hàm kết thúc ngay |

Số 9 thứ hai ở chỉ số 3 không bao giờ được xét tới.

- `return i` nằm trong vòng lặp nên hàm dừng ngay ở lần khớp đầu tiên.
- `return -1` nằm **ngoài** vòng lặp: chỉ chạy khi không phần tử nào khớp. Đặt nó vào nhánh `else`
  trong vòng lặp thì hàm bỏ cuộc ngay khi phần tử **đầu tiên** không khớp (bẫy `return` trong vòng
  lặp ở ngày 4).
- Tệ nhất phải kiểm tra cả `n` phần tử (giá trị nằm cuối hoặc không có). Số bước tăng tỉ lệ với số
  phần tử `n`; ký hiệu **O(n)** nói đúng điều đó.

> ⚠️ `-1` chỉ là quy ước báo "không có". Phải kiểm tra kết quả trước khi dùng nó làm chỉ số, vì
> trong Python `arr[-1]` lại là phần tử cuối.
'''),
        dict(h="Khi có nhiều lần xuất hiện", md=r'''
`linear_search` dừng ở lần khớp đầu tiên, nên với `diem = [7, 9, 5, 9, 6]` nó không cho biết còn
một số 9 nữa ở chỉ số 3. Nếu cần **tất cả** vị trí chứa giá trị, ta đổi hai chỗ: gặp phần tử khớp
thì không `return` ngay mà **ghi lại** chỉ số vào một list (mẫu tích luỹ), và chỉ `return` sau khi
đã duyệt hết.

```python
# Độ phức tạp O(n)
def linear_search_all(arr, value):
    indices = []
    for i in range(len(arr)):
        if arr[i] == value:
            indices.append(i)
    return indices

diem = [7, 9, 5, 9, 6]
print(linear_search_all(diem, 9))    # [1, 3]
print(linear_search_all(diem, 10))   # []  -> list rỗng, không phải -1
```

| | `linear_search` | `linear_search_all` |
|---|---|---|
| Gặp phần tử khớp | `return i`, dừng ngay | `indices.append(i)`, lặp tiếp |
| Số phần tử phải xét | Tới lần khớp đầu tiên | Luôn đủ cả `n` phần tử |
| Trả về | Một số nguyên | Một list các chỉ số |
| Không tìm thấy | `-1` | `[]` (list rỗng) |

Hai phiên bản báo "không tìm thấy" theo hai cách khác nhau, nên nơi gọi cũng phải kiểm tra theo hai
cách. Kết quả là list nên dùng tiếp được ngay: `len(...)` của nó là số lần giá trị xuất hiện.

Như mọi mẫu tích luỹ, `indices = []` đặt **trước** vòng lặp và `return indices` đặt **sau** vòng lặp.
'''),
        dict(h="Tìm kiếm nhị phân (Binary Search)", md=r'''
Tìm kiếm tuyến tính không tận dụng được gì khi dữ liệu đã có thứ tự. **Tìm kiếm nhị phân** thì có,
và nó chỉ dùng được trên dãy **đã sắp xếp** (ở đây là tăng dần). Ý tưởng: luôn so sánh với phần tử
**ở giữa** đoạn đang xét, rồi bỏ đi một nửa không thể chứa giá trị cần tìm.

> Giống trò đoán số từ 1 đến 100: đoán 50, nghe "lớn hơn" thì bỏ hẳn các số từ 1 đến 50.

Vì dãy tăng dần nên nếu phần tử giữa **nhỏ hơn** giá trị cần tìm thì mọi phần tử bên trái nó cũng
nhỏ hơn: bỏ được cả nửa trái mà không cần xem. Ngược lại thì bỏ nửa phải. Với dãy chưa sắp xếp, suy
luận này sai nên kết quả không tin được.

```python
# Độ phức tạp O(log n)
def binary_search(arr, value):
    left, right = 0, len(arr) - 1
    while left <= right:            # còn đoạn hợp lệ để tìm
        mid = (left + right) // 2
        if arr[mid] == value:
            return mid
        elif arr[mid] < value:
            left = mid + 1          # giá trị nằm ở nửa phải
        else:
            right = mid - 1         # giá trị nằm ở nửa trái
    return -1
```

`left` và `right` là chỉ số đầu và cuối của **đoạn còn phải tìm**, ban đầu là cả dãy. Vòng `while`
lặp chừng nào điều kiện còn đúng (học kỹ ở Ngày 22). Mỗi lượt lặp so `arr[mid]` với `value` rồi
hoặc trả về `mid`, hoặc dời một trong hai đầu để đoạn co lại còn một nửa. Khi `left > right` thì
đoạn đã rỗng: giá trị không có trong dãy, hàm trả về `-1`.

Ba chi tiết phải thuộc, kèm lý do:

| Chi tiết | Vì sao |
|---|---|
| `mid = (left + right) // 2` | Chỉ số phải là số nguyên; dùng `/` sẽ ra số thực và gây `TypeError` |
| `while left <= right` | Khi `left == right` đoạn vẫn còn **một** phần tử chưa xét; viết `<` sẽ bỏ sót nó |
| `mid + 1` và `mid - 1` | `arr[mid]` đã so rồi nên loại nó khỏi đoạn; giữ lại thì đoạn có thể không co và lặp mãi |
'''),
        dict(h="Truy vết left, right, mid từng bước", md=r'''
Cách chắc nhất để hiểu tìm kiếm nhị phân là kẻ bảng: mỗi dòng là một lượt lặp, ghi `left`, `right`
rồi tính `mid` và so sánh. Với `arr = [5, 9, 14, 20, 26, 31, 38, 45, 60, 72]` (chỉ số 0 đến 9), tìm `38`:

| Bước | left | right | mid | arr[mid] | Quyết định |
|---|---|---|---|---|---|
| 1 | 0 | 9 | 4 | 26 | 26 < 38 nên `left = 5` |
| 2 | 5 | 9 | 7 | 45 | 45 > 38 nên `right = 6` |
| 3 | 5 | 6 | 5 | 31 | 31 < 38 nên `left = 6` |
| 4 | 6 | 6 | 6 | 38 | khớp, trả về 6 |

Cách đọc dòng 1: `mid = (0 + 9) // 2 = 4` và `arr[4]` là 26. Vì 26 < 38 nên 38 chỉ có thể nằm bên
phải, `left` thành `mid + 1 = 5`; `right` giữ nguyên và được chép xuống dòng 2. Ở mỗi dòng chỉ
**một** trong hai biến `left`, `right` thay đổi. Đoạn còn phải tìm co lại qua từng bước: 10 phần
tử, rồi 5, 2, 1.

Tìm `10` (không có trong dãy):

| Bước | left | right | mid | arr[mid] | Quyết định |
|---|---|---|---|---|---|
| 1 | 0 | 9 | 4 | 26 | 26 > 10 nên `right = 3` |
| 2 | 0 | 3 | 1 | 9 | 9 < 10 nên `left = 2` |
| 3 | 2 | 3 | 2 | 14 | 14 > 10 nên `right = 1` |

Lúc này `left = 2 > right = 1`, điều kiện `left <= right` sai nên vòng lặp dừng và hàm trả về `-1`.
Hai đầu vượt qua nhau là dấu hiệu đoạn tìm kiếm đã rỗng. Khi làm bài trên giấy, hãy kẻ đúng bảng này.
'''),
        dict(h="So sánh và độ phức tạp", md=r'''
**Độ phức tạp** cho biết số bước của thuật toán tăng thế nào khi số phần tử `n` tăng. Nó không tính
bằng giây mà bằng số bước trong **trường hợp tệ nhất**.

- **O(n)**: số bước tỉ lệ với `n`. Dữ liệu dài gấp đôi thì số bước gấp đôi.
- **O(log n)**: số bước xấp xỉ số lần chia đôi `n` cho tới khi còn 1. Dữ liệu dài gấp đôi thì chỉ
  thêm **một** bước.

| | Linear Search | Binary Search |
|---|---|---|
| Dữ liệu phải sắp xếp? | Không cần | Bắt buộc |
| Ý tưởng | Duyệt từng phần tử từ đầu đến cuối | Liên tục chia đôi khoảng tìm kiếm |
| Độ phức tạp | O(n) | O(log n) |
| Ưu điểm | Đơn giản, dễ cài đặt | Rất nhanh với dữ liệu lớn đã sắp xếp |
| Nhược điểm | Chậm với danh sách dài | Phải trả giá cho bước sắp xếp ban đầu |

Mỗi bước nhị phân loại bỏ một nửa số phần tử, nên số bước tối đa xấp xỉ log₂(n): dãy 1000 phần tử
cần nhiều nhất 10 bước (vì `2 ** 10` là 1024), dãy 1 triệu phần tử cần nhiều nhất 20 bước. Tìm kiếm
tuyến tính trong trường hợp tệ nhất cần 1000 và 1 triệu bước.

Nhị phân không phải lúc nào cũng là lựa chọn đúng, vì dãy chưa sắp xếp thì phải sắp xếp trước, và
việc đó còn tốn hơn một lần tìm tuyến tính. Chỉ tìm một lần trên dữ liệu chưa sắp xếp thì dùng
tuyến tính. Tìm rất nhiều lần trên cùng một dãy thì đáng sắp xếp một lần rồi dùng nhị phân.
'''),
    ],
    pitfalls=[
        r'''Dùng tìm kiếm nhị phân trên dãy **chưa sắp xếp**: Python không báo lỗi, hàm chỉ âm thầm trả về kết quả sai (thường là `-1` dù phần tử có trong dãy).''',
        r'''Viết `while left < right` (thiếu dấu bằng): bỏ sót trường hợp đoạn tìm kiếm còn đúng một phần tử, ví dụ tìm `5` trong `[5]` sẽ ra `-1`.''',
        r'''Viết `left = mid` hoặc `right = mid` thay cho `mid + 1`, `mid - 1`: đoạn tìm kiếm có thể không thu hẹp nữa và vòng lặp chạy vô hạn.''',
        r'''Tính `mid = (left + right) / 2` ra `float`, không dùng làm chỉ số được (`TypeError`). Phải dùng `//`.''',
        r'''Đặt `return -1` vào trong vòng lặp (nhánh `else` của `if`): hàm kết luận "không có" ngay sau khi xem phần tử đầu tiên.''',
        r'''`linear_search` chỉ trả về vị trí **đầu tiên**; khi dãy có phần tử trùng, `binary_search` trả về một vị trí khớp nào đó, không chắc là vị trí đầu tiên.''',
        r'''Kết quả `-1` phải được kiểm tra trước khi dùng làm chỉ số: `arr[-1]` hợp lệ trong Python và là phần tử cuối, nên chương trình không báo lỗi mà chạy sai.''',
    ],
    quiz=[
        dict(id="d15-q01", topic="algo", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def linear_search(arr, value):
    for i in range(len(arr)):
        if arr[i] == value:
            return i
    return -1

a = [30, 10, 40, 20, 40]
print(linear_search(a, 40), linear_search(a, 50))
''',
             options=["2 -1", "4 -1", "2 None", "3 -1"], answer=0, verify="stdout",
             explain=r'''Hàm `return` ngay ở lần khớp đầu tiên nên với `40` kết quả là chỉ số `2`, không phải `4`. `50` không có trong list nên vòng lặp chạy hết và hàm trả về `-1`.'''),
        dict(id="d15-q02", topic="algo", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def linear_search_all(arr, value):
    indices = []
    for i in range(len(arr)):
        if arr[i] == value:
            indices.append(i)
    return indices

a = [7, 3, 7, 9, 7]
print(linear_search_all(a, 7), linear_search_all(a, 5))
''',
             options=["[0, 2, 4] []", "[0, 2, 4] -1", "0 -1", "[7, 7, 7] []"], answer=0, verify="stdout",
             explain=r'''Bản "nhiều vị trí" gom mọi **chỉ số** khớp vào list: `[0, 2, 4]`. Khi không có phần tử nào khớp, list vẫn rỗng nên hàm trả về `[]` chứ không phải `-1`.'''),
        dict(id="d15-q03", topic="algo", type="concept",
             q="Một list có `n` phần tử. Trong trường hợp **tệ nhất**, tìm kiếm tuyến tính phải so sánh bao nhiêu phần tử?",
             options=["n", "n / 2", "log₂(n)", "1"], answer=0,
             explain=r'''Tệ nhất là khi giá trị nằm ở cuối hoặc không có trong list: phải kiểm tra cả `n` phần tử, vì vậy độ phức tạp là O(n). `n / 2` chỉ là số lần trung bình.'''),
        dict(id="d15-q04", topic="algo", type="output",
             q="Đoạn code sau in ra các giá trị `mid` nào?",
             code=r'''
arr = [3, 8, 12, 17, 21, 25, 30, 42, 57]
left, right = 0, len(arr) - 1
while left <= right:
    mid = (left + right) // 2
    print(mid, end=" ")
    if arr[mid] == 42:
        break
    elif arr[mid] < 42:
        left = mid + 1
    else:
        right = mid - 1
''',
             options=["4 6 7", "4 7", "4 6 8 7", "0 1 2 3 4 5 6 7"], answer=0, verify="stdout",
             explain=r'''Bước 1: `mid = (0 + 8) // 2 = 4`, `21 < 42` nên `left = 5`. Bước 2: `mid = (5 + 8) // 2 = 6`, `30 < 42` nên `left = 7`. Bước 3: `mid = (7 + 8) // 2 = 7`, `arr[7] == 42`. Dãy `0 1 2 ... 7` là cách đi của tìm kiếm tuyến tính.'''),
        dict(id="d15-q05", topic="algo", type="output",
             q="Giá trị `6` không có trong dãy. Đoạn code sau in ra gì?",
             code=r'''
arr = [2, 5, 8, 11, 14, 17, 20]
left, right, count = 0, len(arr) - 1, 0
while left <= right:
    count += 1
    mid = (left + right) // 2
    if arr[mid] == 6:
        break
    elif arr[mid] < 6:
        left = mid + 1
    else:
        right = mid - 1
print(count, left, right)
''',
             options=["3 2 1", "3 1 2", "2 2 2", "7 7 6"], answer=0, verify="stdout",
             explain=r'''Bước 1: `mid = 3`, `11 > 6` nên `right = 2`. Bước 2: `mid = 1`, `5 < 6` nên `left = 2`. Bước 3: `mid = 2`, `8 > 6` nên `right = 1`. Lúc này `left = 2 > right = 1` nên vòng lặp dừng sau 3 lần. Khi không tìm thấy, `left` luôn vượt qua `right`.'''),
        dict(id="d15-q06", topic="algo", type="concept",
             q="Điều kiện **bắt buộc** để dùng được tìm kiếm nhị phân là gì?",
             options=["Dãy đã được sắp xếp", "Dãy không có phần tử trùng nhau",
                      "Dãy có số phần tử lẻ", "Dãy chỉ chứa số nguyên"], answer=0,
             explain=r'''Nhị phân bỏ đi một nửa dãy dựa trên phép so sánh với phần tử giữa, điều này chỉ đúng khi dãy đã sắp xếp. Dãy có phần tử trùng, có số phần tử chẵn, hay chứa chuỗi đều vẫn dùng được.'''),
        dict(id="d15-q07", topic="algo", type="output",
             q="Gọi `binary_search` trên một dãy **chưa sắp xếp**. Đoạn code sau in ra gì?",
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

print(binary_search([9, 4, 7, 1, 8], 9))
''',
             options=["-1", "0", "4", "Lỗi IndexError"], answer=0, verify="stdout",
             explain=r'''`mid = 2`: `7 < 9` nên `left = 3`. `mid = 3`: `1 < 9` nên `left = 4`. `mid = 4`: `8 < 9` nên `left = 5 > right`. Hàm trả về `-1` dù `9` nằm ngay ở chỉ số 0. Python không báo lỗi; thuật toán chỉ cho kết quả sai vì giả định "đã sắp xếp" bị vi phạm.'''),
        dict(id="d15-q08", topic="algo", type="concept",
             q="Độ phức tạp của tìm kiếm tuyến tính và tìm kiếm nhị phân lần lượt là gì?",
             options=["O(n) và O(log n)", "O(log n) và O(n)", "O(n) và O(n²)", "O(n²) và O(n log n)"], answer=0,
             explain=r'''Tuyến tính duyệt từng phần tử nên là O(n). Nhị phân mỗi bước loại một nửa số phần tử nên là O(log n).'''),
        dict(id="d15-q09", topic="algo", type="concept",
             q="Một dãy đã sắp xếp có **1000** phần tử. Hàm `binary_search` của slide cần **nhiều nhất** bao nhiêu lần lặp để kết thúc?",
             options=["10", "500", "1000", "100"], answer=0,
             check=r'''
def steps(arr, value):
    left, right, c = 0, len(arr) - 1, 0
    while left <= right:
        c += 1
        mid = (left + right) // 2
        if arr[mid] == value:
            return c
        elif arr[mid] < value:
            left = mid + 1
        else:
            right = mid - 1
    return c

arr = list(range(0, 2000, 2))
print(max(steps(arr, v) for v in range(-1, 2001)))
''',
             explain=r'''Mỗi lần lặp loại một nửa: 1000 → 500 → 250 → ... nên sau khoảng log₂(1000) ≈ 10 lần là hết (2¹⁰ = 1024). `1000` là số bước tệ nhất của tìm kiếm tuyến tính.'''),
        dict(id="d15-q10", topic="algo", type="bug",
             q="Một bạn viết nhầm `left = mid` thay cho `left = mid + 1`. Gọi hàm với `arr = [1, 3]`, `value = 3` thì điều gì xảy ra?",
             code=r'''
def binary_search(arr, value):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == value:
            return mid
        elif arr[mid] < value:
            left = mid          # lỗi ở đây
        else:
            right = mid - 1
    return -1
''',
             options=["Vòng lặp chạy vô hạn", "Hàm trả về -1", "Hàm trả về 1", "Lỗi IndexError"], answer=0,
             explain=r'''`left = 0`, `right = 1` nên `mid = 0`; `arr[0] = 1 < 3` nên `left = mid = 0`. Trạng thái không đổi, bước sau lại y hệt: đoạn tìm kiếm không thu hẹp và vòng lặp không bao giờ dừng. Vì vậy phải viết `mid + 1`.'''),
        dict(id="d15-q11", topic="algo", type="output",
             q="Dãy có phần tử trùng nhau. Đoạn code sau in ra gì?",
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

print(binary_search([1, 3, 3, 3, 5, 7], 3))
''',
             options=["2", "1", "3", "[1, 2, 3]"], answer=0, verify="stdout",
             explain=r'''Ngay bước đầu `mid = (0 + 5) // 2 = 2` và `arr[2] == 3` nên hàm trả về `2`. Đây không phải lần xuất hiện đầu tiên (chỉ số 1): với phần tử trùng, nhị phân chỉ đảm bảo trả về **một** vị trí khớp.'''),
        dict(id="d15-q12", topic="algo", type="fill",
             q="Điền điều kiện lặp đúng vào chỗ `____` của hàm tìm kiếm nhị phân.",
             code=r'''
def binary_search(arr, value):
    left, right = 0, len(arr) - 1
    while ____:
        mid = (left + right) // 2
        if arr[mid] == value:
            return mid
        elif arr[mid] < value:
            left = mid + 1
        else:
            right = mid - 1
    return -1
''',
             options=["left <= right", "left < right", "left != right", "mid <= right"], answer=0,
             explain=r'''Đoạn `[left, right]` còn hợp lệ khi `left <= right`, kể cả lúc chỉ còn một phần tử (`left == right`). Với `left < right`, tìm `5` trong `[5]` sẽ không vào vòng lặp và trả về `-1`.'''),
        dict(id="d15-q13", topic="algo", type="concept",
             q="Dãy đã sắp xếp gồm 16 phần tử, giá trị cần tìm nằm ở **vị trí cuối cùng** (chỉ số 15). Tìm kiếm tuyến tính và tìm kiếm nhị phân (cài đặt như slide) lần lượt cần bao nhiêu lần lặp?",
             options=["16 5", "16 4", "15 4", "16 8"], answer=0,
             check=r'''
arr = list(range(0, 32, 2))
value = 30
lin = 0
for x in arr:
    lin += 1
    if x == value:
        break
left, right, binary = 0, len(arr) - 1, 0
while left <= right:
    binary += 1
    mid = (left + right) // 2
    if arr[mid] == value:
        break
    elif arr[mid] < value:
        left = mid + 1
    else:
        right = mid - 1
print(lin, binary)
''',
             explain=r'''Tuyến tính phải đi qua cả 16 phần tử. Nhị phân: `mid` lần lượt là 7, 11, 13, 14, 15, tức 5 lần lặp. Số lần tối đa là log₂(16) + 1 = 5 vì lần cuối đoạn tìm kiếm chỉ còn một phần tử vẫn phải kiểm tra.'''),
        dict(id="d15-q14", topic="algo", type="output",
             q="Đoạn code chạy đúng **2 bước đầu** của tìm kiếm nhị phân cho giá trị `41`. Nó in ra gì?",
             code=r'''
arr = [4, 9, 15, 22, 28, 35, 41, 50]
left, right = 0, len(arr) - 1
for step in range(2):
    mid = (left + right) // 2
    if arr[mid] < 41:
        left = mid + 1
    else:
        right = mid - 1
print(left, right)
''',
             options=["6 7", "4 7", "5 7", "6 8"], answer=0, verify="stdout",
             explain=r'''Bước 1: `mid = (0 + 7) // 2 = 3`, `22 < 41` nên `left = 4`. Bước 2: `mid = (4 + 7) // 2 = 5`, `35 < 41` nên `left = 6`. `right` vẫn là 7. Bước tiếp theo `mid = 6` sẽ gặp đúng `41`.'''),
        dict(id="d15-q15", topic="algo", type="concept",
             q="Theo cách phân loại của slide, tìm kiếm nhị phân thuộc loại nào?",
             options=["Tìm kiếm theo khoảng", "Tìm kiếm tuần tự", "Tìm kiếm ngẫu nhiên", "Tìm kiếm không dựa trên so sánh"],
             answer=0,
             explain=r'''Slide chia hai loại: **tuần tự** (duyệt lần lượt từng phần tử, ví dụ Linear Search) và **theo khoảng** (chia dãy thành các khoảng để thu hẹp vùng tìm kiếm, ví dụ Binary Search trên dãy đã sắp xếp).'''),
    ],
    exercises=[
        dict(id="d15-e01", topic="algo", level=1, mode="function",
             title="Vị trí xuất hiện cuối cùng",
             recap=r'''
**Tìm kiếm tuyến tính** (linear search) duyệt lần lượt từng phần tử từ đầu dãy, không cần dãy đã
sắp xếp. Tệ nhất phải xem cả `n` phần tử: độ phức tạp O(n).

Quy ước của slide: tìm thấy thì trả về **chỉ số**, không thấy thì trả về `-1`. Lệnh `return` đặt
trong vòng lặp làm hàm dừng ngay ở lần khớp **đầu tiên**.
''',
             example=r'''
Tìm chỉ số của phần tử **đầu tiên lớn hơn** `x`:

```python
def dau_tien_lon_hon(arr, x):
    for i in range(len(arr)):
        if arr[i] > x:
            return i          # dừng ngay ở lần khớp đầu tiên
    return -1                 # duyệt hết mà không có

print(dau_tien_lon_hon([3, 9, 4, 12], 5))    # 1
print(dau_tien_lon_hon([3, 9, 4, 12], 20))   # -1
```

Vì `return` nằm trong vòng lặp nên hàm luôn cho lần khớp đầu tiên. Muốn lần khớp **cuối cùng** thì
không được dừng sớm như vậy.
''',
             statement=r'''
Hàm `linear_search` của slide trả về vị trí xuất hiện **đầu tiên**. Hãy viết hàm
`tim_cuoi(arr, value)` trả về chỉ số của lần xuất hiện **cuối cùng** của `value` trong list `arr`,
hoặc `-1` nếu `value` không có trong `arr`.

Ví dụ: `tim_cuoi([30, 10, 40, 20, 40], 40)` trả về `4`; `tim_cuoi([1, 2, 3], 5)` trả về `-1`.

Tự cài đặt bằng vòng lặp, không dùng phương thức `index` hay `reverse`.
''',
             starter=r'''
def tim_cuoi(arr, value):
    """Trả về chỉ số lần xuất hiện cuối cùng của value trong arr, hoặc -1 nếu không có.

    Tham số:
        arr (list): danh sách bất kỳ, có thể rỗng.
        value: giá trị cần tìm.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def tim_cuoi(arr, value):
    """Trả về chỉ số lần xuất hiện cuối cùng của value trong arr, hoặc -1 nếu không có."""
    vi_tri = -1                     # chưa thấy
    for i in range(len(arr)):
        if arr[i] == value:
            vi_tri = i              # ghi đè: lần khớp sau cùng sẽ được giữ lại
    return vi_tri
''',
             hints=["Khác với `linear_search`, đừng `return` ngay khi thấy phần tử khớp.",
                    "Dùng một biến `vi_tri` khởi tạo bằng `-1`; mỗi lần `arr[i] == value` thì gán `vi_tri = i`.",
                    "Cách khác: duyệt ngược bằng `range(len(arr) - 1, -1, -1)` và `return i` ở lần khớp đầu tiên."],
             tests=[dict(call="tim_cuoi([30, 10, 40, 20, 40], 40)", expect="4"),
                    dict(call="tim_cuoi([1, 2, 3], 5)", expect="-1"),
                    dict(call="tim_cuoi([], 1)", expect="-1"),
                    dict(call="tim_cuoi([7], 7)", expect="0"),
                    dict(call="tim_cuoi([5, 5, 5], 5)", expect="2"),
                    dict(call="tim_cuoi(['an', 'binh', 'an', 'chi'], 'an')", expect="2"),
                    dict(call="tim_cuoi([9, 1, 2], 9)", expect="0")]),
        dict(id="d15-e02", topic="algo", level=2, mode="function",
             title="Tìm kiếm nhị phân và đếm số bước",
             recap=r'''
**Tìm kiếm nhị phân** (binary search) chỉ dùng được trên dãy **đã sắp xếp**. Mỗi bước so giá trị
cần tìm với phần tử **ở giữa** đoạn đang xét rồi bỏ đi một nửa: độ phức tạp O(log n).

- Đoạn đang xét là `left..right`; còn hợp lệ khi `left <= right`.
- `mid = (left + right) // 2` (chia lấy nguyên, vì chỉ số phải là `int`).
- Ba trường hợp: bằng thì xong; phần tử giữa nhỏ hơn thì `left = mid + 1`; lớn hơn thì `right = mid - 1`.
''',
             example=r'''
Trò chơi đoán số dùng đúng ý tưởng "bỏ đi một nửa", nhưng trên một khoảng số chứ chưa phải list:

```python
def so_lan_doan(bi_mat, thap, cao):
    """Số lần đoán để tìm ra bi_mat trong đoạn thap..cao, mỗi lần đoán số ở giữa."""
    lan = 0
    while thap <= cao:
        lan += 1
        giua = (thap + cao) // 2
        if giua == bi_mat:
            return lan
        elif giua < bi_mat:
            thap = giua + 1        # số bí mật nằm ở nửa trên
        else:
            cao = giua - 1         # số bí mật nằm ở nửa dưới
    return lan

print(so_lan_doan(37, 1, 100))     # 3: lần lượt đoán 50, 25, 37
```

Với list đã sắp xếp, `thap` và `cao` trở thành hai **chỉ số**, và thứ đem ra so sánh là `arr[mid]`.
''',
             statement=r'''
Không nhìn slide, hãy viết lại tìm kiếm nhị phân trên list `arr` **đã sắp xếp tăng dần**:

- `tim_nhi_phan(arr, value)`: trả về chỉ số của `value`, hoặc `-1` nếu không có.
- `so_buoc(arr, value)`: trả về **số lần lặp** (số lần tính `mid`) mà thuật toán thực hiện cho tới
  khi kết thúc, dù tìm thấy hay không.

Cài đặt đúng như slide: `left = 0`, `right = len(arr) - 1`, lặp khi `left <= right`,
`mid = (left + right) // 2`.

Ví dụ với `arr = [3, 8, 12, 17, 21, 25, 30, 42, 57]`:

- `tim_nhi_phan(arr, 42)` trả về `7`, `so_buoc(arr, 42)` trả về `3` (các `mid` là 4, 6, 7).
- `tim_nhi_phan(arr, 20)` trả về `-1`, `so_buoc(arr, 20)` trả về `4`.
''',
             starter=r'''
def tim_nhi_phan(arr, value):
    """Trả về chỉ số của value trong arr (đã sắp xếp tăng dần), hoặc -1 nếu không có."""
    # Viết code của bạn ở đây
    pass


def so_buoc(arr, value):
    """Trả về số lần lặp (số lần tính mid) của tìm kiếm nhị phân khi tìm value trong arr."""
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def tim_nhi_phan(arr, value):
    """Trả về chỉ số của value trong arr (đã sắp xếp tăng dần), hoặc -1 nếu không có."""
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


def so_buoc(arr, value):
    """Trả về số lần lặp (số lần tính mid) của tìm kiếm nhị phân khi tìm value trong arr."""
    left, right = 0, len(arr) - 1
    dem = 0
    while left <= right:
        dem += 1
        mid = (left + right) // 2
        if arr[mid] == value:
            return dem
        elif arr[mid] < value:
            left = mid + 1
        else:
            right = mid - 1
    return dem
''',
             hints=["Ba chi tiết cần nhớ: `while left <= right`, `mid = (left + right) // 2`, cập nhật `left = mid + 1` hoặc `right = mid - 1`.",
                    "`so_buoc` là cùng thuật toán, thêm một biến đếm tăng lên 1 ở đầu mỗi lần lặp.",
                    "Trong `so_buoc`, khi tìm thấy thì `return dem`; khi vòng lặp kết thúc mà không thấy cũng `return dem`."],
             tests=[dict(setup="arr = [3, 8, 12, 17, 21, 25, 30, 42, 57]", call="tim_nhi_phan(arr, 42)", expect="7"),
                    dict(setup="arr = [3, 8, 12, 17, 21, 25, 30, 42, 57]", call="so_buoc(arr, 42)", expect="3"),
                    dict(setup="arr = [3, 8, 12, 17, 21, 25, 30, 42, 57]", call="tim_nhi_phan(arr, 3)", expect="0"),
                    dict(setup="arr = [3, 8, 12, 17, 21, 25, 30, 42, 57]", call="so_buoc(arr, 21)", expect="1"),
                    dict(setup="arr = [3, 8, 12, 17, 21, 25, 30, 42, 57]", call="tim_nhi_phan(arr, 20)", expect="-1"),
                    dict(setup="arr = [3, 8, 12, 17, 21, 25, 30, 42, 57]", call="so_buoc(arr, 20)", expect="4"),
                    dict(call="tim_nhi_phan([], 5)", expect="-1"),
                    dict(call="so_buoc([], 5)", expect="0"),
                    dict(call="tim_nhi_phan([5], 5)", expect="0"),
                    dict(call="tim_nhi_phan(['an', 'binh', 'chi', 'dung'], 'chi')", expect="2")]),
        dict(id="d15-e03", topic="algo", level=3, mode="function",
             title="Căn bậc hai nguyên bằng tìm kiếm nhị phân",
             recap=r'''
Tìm kiếm nhị phân dùng được ở mọi nơi mà câu trả lời "đạt / không đạt" **đổi chiều đúng một lần**
khi giá trị thử tăng dần: mọi số nhỏ đều đạt, mọi số lớn đều không (hoặc ngược lại).

Khung chung: giữ đoạn `left..right` chứa đáp án; thử `mid`; nếu `mid` đạt thì **ghi nhớ** nó làm
ứng viên rồi tìm tiếp ở phía có thể còn đáp án tốt hơn; nếu không đạt thì bỏ phía đó.
Mỗi bước bỏ một nửa nên với `n` tới 10¹⁸ cũng chỉ cần khoảng 60 bước.
''',
             example=r'''
Ngày thứ `k` bạn bỏ ống `k` nghìn đồng. Cần **ít nhất** bao nhiêu ngày để có đủ `muc_tieu` nghìn?
(Sau `d` ngày có `d * (d + 1) // 2` nghìn.)

```python
def so_ngay_it_nhat(muc_tieu):
    left, right = 0, muc_tieu
    ket_qua = muc_tieu
    while left <= right:
        mid = (left + right) // 2
        if mid * (mid + 1) // 2 >= muc_tieu:
            ket_qua = mid          # mid ngày là đủ: ghi nhớ, rồi thử ít ngày hơn
            right = mid - 1
        else:
            left = mid + 1         # chưa đủ: phải nhiều ngày hơn
    return ket_qua

print(so_ngay_it_nhat(10))         # 4, vì 1 + 2 + 3 + 4 = 10
```

Ví dụ này tìm số **nhỏ nhất** đạt điều kiện. Bài dưới đây tìm số **lớn nhất** đạt điều kiện, nên
hướng thu hẹp sẽ ngược lại.
''',
             statement=r'''
Tìm kiếm nhị phân không chỉ dùng trên list: nó dùng được ở mọi nơi có thể "bỏ đi một nửa".

Viết hàm `can_nguyen(n)` trả về **số nguyên `r` lớn nhất sao cho `r * r <= n`** (phần nguyên của
căn bậc hai), với `n` là số nguyên không âm.

Ví dụ: `can_nguyen(16)` trả về `4`, `can_nguyen(17)` trả về `4`, `can_nguyen(15)` trả về `3`.

Yêu cầu:

- Không dùng `** 0.5`, `math.sqrt` hay số thực (với số lớn chúng cho kết quả sai).
- Hàm phải chạy nhanh với `n` tới 10¹⁸, nên không thể thử lần lượt `r = 0, 1, 2, ...`.

Gợi ý hướng làm: đáp án nằm trong đoạn từ `0` đến `n`. Thử số ở giữa `mid`: nếu `mid * mid <= n`
thì `mid` là một ứng viên và đáp án nằm ở nửa phải; ngược lại đáp án nằm ở nửa trái.
''',
             starter=r'''
def can_nguyen(n):
    """Trả về số nguyên r lớn nhất sao cho r * r <= n.

    Tham số:
        n (int): số nguyên, n >= 0.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def can_nguyen(n):
    """Trả về số nguyên r lớn nhất sao cho r * r <= n."""
    left, right = 0, n
    ket_qua = 0
    while left <= right:
        mid = (left + right) // 2
        if mid * mid <= n:
            ket_qua = mid           # mid thỏa mãn, thử tìm số lớn hơn
            left = mid + 1
        else:
            right = mid - 1         # mid quá lớn
    return ket_qua
''',
             hints=["Khung vòng lặp giống hệt `binary_search`: `left = 0`, `right = n`, lặp khi `left <= right`.",
                    "Thay phép so sánh `arr[mid]` với `value` bằng điều kiện `mid * mid <= n`.",
                    "Khi `mid * mid <= n`: lưu `mid` vào biến kết quả rồi `left = mid + 1`. Ngược lại `right = mid - 1`. Hết vòng lặp thì trả về biến kết quả."],
             tests=[dict(call="can_nguyen(16)", expect="4"),
                    dict(call="can_nguyen(17)", expect="4"),
                    dict(call="can_nguyen(15)", expect="3"),
                    dict(call="can_nguyen(0)", expect="0"),
                    dict(call="can_nguyen(1)", expect="1"),
                    dict(call="can_nguyen(2)", expect="1"),
                    dict(call="can_nguyen(10 ** 12)", expect="1000000"),
                    dict(call="can_nguyen(10 ** 18)", expect="1000000000"),
                    dict(call="can_nguyen(10 ** 18 - 1)", expect="999999999")]),
    ],
)
