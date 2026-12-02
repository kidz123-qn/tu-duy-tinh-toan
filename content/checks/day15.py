SECTIONS = [
    dict(h="Tìm kiếm và hai câu hỏi trước khi chọn thuật toán", gen=[], ask=[
        dict(id="d15-t1-01", topic="algo", type="concept", level=1,
             q="Theo slide, thuật toán tìm kiếm dùng để làm gì?",
             options=["Kiểm tra một phần tử có tồn tại hay không, hoặc lấy ra vị trí của nó",
                      "Sắp xếp dãy theo thứ tự tăng dần",
                      "Tính tổng các phần tử của dãy",
                      "Xoá các phần tử trùng nhau"],
             answer=0,
             explain=r'''Tìm kiếm trả lời câu hỏi "có không?" hoặc "ở đâu?". Sắp xếp là một bài toán khác, dù tìm kiếm nhị phân cần dãy đã được sắp xếp.'''),
        dict(id="d15-t1-02", topic="algo", type="concept", level=1,
             q="Trước khi chọn thuật toán tìm kiếm, slide yêu cầu trả lời hai câu hỏi nào?",
             options=["Danh sách đã sắp xếp hay chưa? Các phần tử là duy nhất hay có trùng lặp?",
                      "Danh sách có bao nhiêu phần tử? Phần tử là số hay chuỗi?",
                      "Dùng list hay tuple? Có cần vòng lặp không?",
                      "Phần tử lớn nhất là bao nhiêu? Phần tử nhỏ nhất là bao nhiêu?"],
             answer=0,
             explain=r'''Đã sắp xếp hay chưa quyết định có dùng được nhị phân không. Có trùng hay không quyết định cần vị trí đầu tiên, một vị trí bất kỳ hay tất cả các vị trí.'''),
        dict(id="d15-t1-03", topic="algo", type="concept", level=1,
             q="Theo slide, tìm kiếm **theo khoảng** hoạt động thế nào?",
             options=["Chia dãy thành các khoảng để thu hẹp dần vùng tìm kiếm",
                      "Duyệt lần lượt từng phần tử từ đầu đến cuối",
                      "Chọn ngẫu nhiên một vị trí để kiểm tra",
                      "Kiểm tra cách quãng, cứ hai phần tử xét một"],
             answer=0,
             explain=r'''Tìm kiếm theo khoảng (ví dụ nhị phân) loại bỏ dần những khoảng không thể chứa giá trị cần tìm. Duyệt lần lượt từng phần tử là tìm kiếm tuần tự.'''),
        dict(id="d15-t1-04", topic="algo", type="concept", level=2,
             q="Dãy `[42, 7, 19, 3, 25]` chưa sắp xếp. Cần biết `19` có trong dãy không và **không** được sắp xếp lại. Dùng thuật toán nào?",
             options=["Tìm kiếm tuyến tính, vì nó không cần dãy đã sắp xếp",
                      "Tìm kiếm nhị phân, vì nó nhanh hơn",
                      "Tìm kiếm nhị phân, vì dãy có số phần tử lẻ",
                      "Không tìm được, vì dãy chưa sắp xếp"],
             answer=0,
             explain=r'''Câu hỏi đầu tiên: dãy đã sắp xếp chưa? Chưa thì chỉ tìm kiếm tuyến tính cho kết quả đúng; nhị phân trên dãy chưa sắp xếp có thể trả về sai mà không báo lỗi.'''),
        dict(id="d15-t1-05", topic="algo", type="concept", level=2,
             q="Vì sao cần hỏi \"các phần tử là duy nhất hay có trùng lặp?\" trước khi tìm kiếm?",
             options=["Vì khi có trùng, phải quyết định cần vị trí đầu tiên, một vị trí bất kỳ hay tất cả các vị trí",
                      "Vì tìm kiếm tuyến tính không chạy được khi có phần tử trùng",
                      "Vì dãy có phần tử trùng thì không sắp xếp được",
                      "Vì phần tử trùng làm `len()` tính sai"],
             answer=0,
             explain=r'''Với dãy có trùng, "vị trí của x" có nhiều đáp án. Cả hai thuật toán vẫn chạy được, nhưng mỗi cách cài đặt cho một kiểu kết quả khác nhau.'''),
        dict(id="d15-t1-06", topic="algo", type="concept", level=1,
             q="Bài nào chỉ cần câu trả lời **có/không** (kiểm tra tồn tại), không cần vị trí?",
             options=["Kiểm tra mã `S123` có trong danh sách lớp hay không",
                      "Cho biết bạn An đứng thứ mấy trong danh sách",
                      "Tìm vị trí của số 0 đầu tiên để thay nó bằng số khác",
                      "Lấy chỉ số của phần tử cần xoá"],
             answer=0,
             explain=r'''Ba bài còn lại đều phải biết phần tử nằm **ở đâu** mới làm tiếp được. Chỉ bài đầu dừng ở câu trả lời "có" hay "không".'''),
    ]),
    dict(h="Tìm kiếm tuyến tính (Linear Search)", gen=[], ask=[
        dict(id="d15-t2-01", topic="algo", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def linear_search(arr, value):
    for i in range(len(arr)):
        if arr[i] == value:
            return i
    return -1

ten = ["Lan", "Minh", "Hà", "Minh"]
print(linear_search(ten, "Minh"), linear_search(ten, "minh"))
''',
             options=["1 -1", "3 -1", "1 3", "2 -1"], answer=0, verify="stdout",
             explain=r'''Hàm dừng ở lần khớp **đầu tiên** (chỉ số 1, đếm từ 0). `"minh"` viết thường khác `"Minh"`, không khớp phần tử nào nên hàm trả về `-1`.'''),
        dict(id="d15-t2-02", topic="algo", type="output", level=2,
             q="Hàm `tim` đặt `return -1` vào nhánh `else`. Đoạn code sau in ra gì?",
             code=r'''
def tim(arr, value):
    for i in range(len(arr)):
        if arr[i] == value:
            return i
        else:
            return -1

print(tim([5, 7, 9], 9))
''',
             options=["-1", "2", "None", "Lỗi IndexError"], answer=0, verify="stdout",
             explain=r'''Ở lượt đầu, `5 != 9` nên nhánh `else` chạy `return -1` và hàm kết thúc ngay, chưa kịp xem `7` và `9`. `return -1` phải nằm **ngoài** vòng lặp.'''),
        dict(id="d15-t2-03", topic="algo", type="concept", level=1,
             q="Trong `linear_search`, vì sao `return -1` phải đặt **sau** vòng lặp?",
             options=["Để chỉ kết luận \"không có\" sau khi đã so sánh hết mọi phần tử",
                      "Để hàm chạy nhanh hơn",
                      "Vì Python không cho viết `return` bên trong vòng lặp",
                      "Để hàm trả về vị trí xuất hiện cuối cùng"],
             answer=0,
             explain=r'''Một phần tử không khớp chưa đủ để kết luận; chỉ khi duyệt hết mà không thấy mới trả về `-1`. `return i` thì được đặt trong vòng lặp để dừng ngay khi tìm thấy.'''),
        dict(id="d15-t2-04", topic="algo", type="concept", level=1,
             q="Phát biểu nào **đúng** về tìm kiếm tuyến tính như trong slide?",
             options=["Chạy được trên dãy chưa sắp xếp và trả về vị trí xuất hiện đầu tiên",
                      "Chỉ dùng được khi dãy đã sắp xếp",
                      "Luôn duyệt hết cả dãy, kể cả khi đã tìm thấy",
                      "Trả về vị trí xuất hiện cuối cùng khi có phần tử trùng"],
             answer=0,
             explain=r'''So sánh lần lượt từng phần tử nên không cần sắp xếp; `return i` trong vòng lặp làm hàm dừng ngay ở lần khớp đầu tiên.'''),
        dict(id="d15-t2-05", topic="algo", type="output", level=2,
             q="Hàm đếm số phép so sánh của tìm kiếm tuyến tính. Đoạn code sau in ra gì?",
             code=r'''
def dem_so_sanh(arr, value):
    dem = 0
    for x in arr:
        dem += 1
        if x == value:
            return dem
    return dem

print(dem_so_sanh([12, 5, 9, 5], 5), dem_so_sanh([12, 5, 9, 5], 7))
''',
             options=["2 4", "1 4", "4 4", "2 -1"], answer=0, verify="stdout",
             explain=r'''Tìm `5` cần 2 phép so sánh (`12`, rồi `5`) và dừng luôn. `7` không có nên phải so sánh cả 4 phần tử: đó là trường hợp tệ nhất. `1` là chỉ số của `5`, không phải số phép so sánh.'''),
        dict(id="d15-t2-06", topic="algo", type="output", level=3,
             q="Kết quả tìm kiếm được dùng làm chỉ số mà không kiểm tra trước. Đoạn code sau in ra gì?",
             code=r'''
def linear_search(arr, value):
    for i in range(len(arr)):
        if arr[i] == value:
            return i
    return -1

gia = [15, 20, 35]
vt = linear_search(gia, 50)
print(gia[vt])
''',
             options=["35", "Lỗi IndexError", "-1", "None"], answer=0, verify="stdout",
             explain=r'''`50` không có nên `vt = -1`, mà `gia[-1]` hợp lệ trong Python và là phần tử cuối. Chương trình không báo lỗi mà âm thầm chạy sai; phải kiểm tra `vt != -1` trước khi dùng.'''),
    ]),
    dict(h="Khi có nhiều lần xuất hiện", gen=[], ask=[
        dict(id="d15-t3-01", topic="algo", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def linear_search_all(arr, value):
    indices = []
    for i in range(len(arr)):
        if arr[i] == value:
            indices.append(i)
    return indices

print(linear_search_all([2, 4, 2, 2], 2))
''',
             options=["[0, 2, 3]", "[2, 2, 2]", "0", "[1, 3, 4]"], answer=0, verify="stdout",
             explain=r'''Hàm gom mọi **chỉ số** khớp (đếm từ 0), không gom giá trị. Vì không `return` sớm nên nó duyệt hết dãy thay vì dừng ở chỉ số 0.'''),
        dict(id="d15-t3-02", topic="algo", type="concept", level=1,
             q="Phiên bản tìm **tất cả** vị trí (`linear_search_all`) báo \"không tìm thấy\" bằng cách nào?",
             options=["Trả về list rỗng `[]`", "Trả về `-1`", "Trả về `None`", "Gây lỗi `ValueError`"], answer=0,
             explain=r'''List kết quả chỉ được `append` khi có phần tử khớp; không khớp lần nào thì nó vẫn rỗng. `-1` là cách báo của bản chỉ tìm một vị trí.'''),
        dict(id="d15-t3-03", topic="algo", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def tim_tat_ca(arr, value):
    kq = []
    for i in range(len(arr)):
        if arr[i] == value:
            kq.append(i)
            return kq
    return kq

print(tim_tat_ca([3, 1, 3, 3], 3))
''',
             options=["[0]", "[0, 2, 3]", "0", "[]"], answer=0, verify="stdout",
             explain=r'''`return kq` nằm ngay sau `append` nên hàm kết thúc ở lần khớp đầu tiên, list chỉ có `[0]`. Bản tìm tất cả không được `return` bên trong vòng lặp.'''),
        dict(id="d15-t3-04", topic="algo", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def tim_tat_ca(arr, value):
    for i in range(len(arr)):
        kq = []
        if arr[i] == value:
            kq.append(i)
    return kq

print(tim_tat_ca([6, 2, 6, 6], 6), tim_tat_ca([6, 2, 6, 1], 6))
''',
             options=["[3] []", "[0, 2, 3] [0, 2]", "[0] [0]", "[3] [2]"], answer=0, verify="stdout",
             explain=r'''`kq = []` nằm trong vòng lặp nên bị làm rỗng lại ở mỗi lượt; cuối cùng chỉ còn kết quả của lượt cuối (`i = 3`). Biến tích luỹ phải khởi tạo **trước** vòng lặp.'''),
        dict(id="d15-t3-05", topic="algo", type="concept", level=2,
             q="Muốn biết `value` xuất hiện **bao nhiêu lần** trong `arr`, dùng kết quả của `linear_search_all` thế nào?",
             options=["`len(linear_search_all(arr, value))`",
                      "`linear_search_all(arr, value)[-1]`",
                      "`max(linear_search_all(arr, value))`",
                      "`linear_search_all(arr, value)[0]`"],
             answer=0,
             explain=r'''Mỗi lần xuất hiện đóng góp đúng một chỉ số vào list, nên độ dài list là số lần xuất hiện. `[-1]` hay `max` cho vị trí xuất hiện cuối cùng, không phải số lần.'''),
        dict(id="d15-t3-06", topic="algo", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def linear_search_all(arr, value):
    indices = []
    for i in range(len(arr)):
        if arr[i] == value:
            indices.append(i)
    return indices

kq = linear_search_all([1, 2, 3], 9)
print(kq == -1, kq == [], len(kq))
''',
             options=["False True 0", "True False 0", "True True 0", "False True -1"], answer=0, verify="stdout",
             explain=r'''Bản tìm tất cả trả về list rỗng khi không thấy, nên phải kiểm tra `kq == []` (hoặc `len(kq) == 0`) chứ không so với `-1`. So sánh với `-1` theo thói quen của bản một vị trí sẽ luôn ra `False`.'''),
    ]),
    dict(h="Tìm kiếm nhị phân (Binary Search)", gen=[], ask=[
        dict(id="d15-t4-01", topic="algo", type="concept", level=1,
             q="Ở mỗi bước, tìm kiếm nhị phân so sánh giá trị cần tìm với phần tử nào?",
             options=["Phần tử ở giữa đoạn đang xét, `arr[mid]`",
                      "Phần tử đầu tiên của đoạn đang xét",
                      "Phần tử cuối cùng của dãy",
                      "Lần lượt mọi phần tử trong đoạn"],
             answer=0,
             explain=r'''So với phần tử giữa thì dù lớn hơn hay nhỏ hơn, một nửa đoạn đều bị loại. So lần lượt từng phần tử là cách của tìm kiếm tuyến tính.'''),
        dict(id="d15-t4-02", topic="algo", type="output", level=1,
             q="Đoạn đang xét là `left = 4`, `right = 9`. Đoạn code sau in ra gì?",
             code=r'''
arr = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
left, right = 4, 9
mid = (left + right) // 2
print(mid, arr[mid])
''',
             options=["6 13", "7 15", "2 5", "6 11"], answer=0, verify="stdout",
             explain=r'''`(4 + 9) // 2 = 13 // 2 = 6`: phép `//` làm tròn **xuống**. `7 15` là làm tròn lên; `2 5` là nhầm công thức thành `(right - left) // 2`.'''),
        dict(id="d15-t4-03", topic="algo", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
arr = [2, 4, 6, 8]
left, right = 0, len(arr) - 1
mid = (left + right) / 2
print(arr[mid])
''',
             options=["Lỗi TypeError", "4", "6", "Lỗi IndexError"], answer=0, verify="error:TypeError",
             explain=r'''Phép `/` luôn cho `float` (ở đây `1.5`), mà chỉ số của list phải là số nguyên nên gây `TypeError`. Vì vậy `mid` phải tính bằng `//`.'''),
        dict(id="d15-t4-04", topic="algo", type="concept", level=2,
             q="Viết `while left < right` thay cho `while left <= right` trong tìm kiếm nhị phân thì sao?",
             options=["Có thể bỏ sót phần tử khi đoạn tìm kiếm chỉ còn một phần tử (`left == right`)",
                      "Vòng lặp luôn chạy vô hạn",
                      "Gây `IndexError` vì `mid` vượt quá `right`",
                      "Không ảnh hưởng gì, kết quả vẫn luôn đúng"],
             answer=0,
             explain=r'''Khi `left == right`, đoạn vẫn còn một phần tử chưa xét, nhưng `left < right` đã sai nên vòng lặp dừng. Ví dụ tìm `9` trong `[4, 9]` sẽ ra `-1`.'''),
        dict(id="d15-t4-05", topic="algo", type="concept", level=1,
             q="Trong tìm kiếm nhị phân, nếu `arr[mid] > value` thì cập nhật nào đúng?",
             options=["`right = mid - 1`, vì giá trị chỉ có thể nằm ở nửa trái",
                      "`left = mid + 1`",
                      "`right = mid`",
                      "`right = mid + 1`"],
             answer=0,
             explain=r'''Dãy tăng dần nên mọi phần tử từ `mid` trở về phải đều lớn hơn `value`; bỏ cả `mid` bằng `right = mid - 1`. Viết `right = mid` thì đoạn có thể không thu hẹp nữa.'''),
        dict(id="d15-t4-06", topic="algo", type="concept", level=3,
             q="Dãy `[50, 40, 30, 20, 10]` đã sắp xếp **giảm dần**. Dùng nguyên hàm `binary_search` của slide để tìm `40` thì kết quả là gì?",
             options=["Trả về -1, vì hàm giả định dãy tăng dần nên bỏ nhầm nửa chứa 40",
                      "Trả về 1",
                      "Lỗi TypeError",
                      "Vòng lặp chạy vô hạn"],
             answer=0,
             check=r'''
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

print("Trả về -1, vì hàm giả định dãy tăng dần nên bỏ nhầm nửa chứa 40" if binary_search([50, 40, 30, 20, 10], 40) == -1 else "sai")
''',
             explain=r'''`mid = 2`, `30 < 40` nên hàm cho rằng `40` ở nửa phải và đặt `left = 3`, trong khi `40` nằm ở nửa trái. Các bước sau tiếp tục đi sang phải rồi dừng với `-1`, không báo lỗi gì.'''),
    ]),
    dict(h="Truy vết left, right, mid từng bước", gen=["algo.gen_nhi_phan"], ask=[
        dict(id="d15-t5-01", topic="algo", type="output", level=1,
             q="Đoạn code chạy **bước đầu tiên** của tìm kiếm nhị phân cho giá trị `7`. Nó in ra gì?",
             code=r'''
arr = [2, 6, 10, 14, 18, 22, 26]
left, right = 0, len(arr) - 1
mid = (left + right) // 2
if arr[mid] < 7:
    left = mid + 1
else:
    right = mid - 1
print(mid, left, right)
''',
             options=["3 0 2", "3 4 6", "3 0 3", "1 0 2"], answer=0, verify="stdout",
             explain=r'''`mid = (0 + 6) // 2 = 3`, `arr[3] = 14 > 7` nên bỏ nửa phải: `right = 2`, `left` giữ nguyên 0. `3 4 6` là đi nhầm sang nửa phải, `3 0 3` là quên trừ 1.'''),
        dict(id="d15-t5-02", topic="algo", type="output", level=2,
             q="Giá trị `65` không có trong dãy, nên đoạn code chỉ cần hai nhánh. Nó in ra gì?",
             code=r'''
arr = [10, 20, 30, 40, 50, 60, 70]
left, right = 0, len(arr) - 1
while left <= right:
    mid = (left + right) // 2
    print(arr[mid], end=" ")
    if arr[mid] < 65:
        left = mid + 1
    else:
        right = mid - 1
''',
             options=["40 60 70", "3 5 6", "40 60", "40 50 60 70"], answer=0, verify="stdout",
             explain=r'''`mid` lần lượt là 3, 5, 6 (in ra **giá trị** 40, 60, 70). Sau bước 3, `70 > 65` nên `right = 5 < left = 6` và vòng lặp dừng. `3 5 6` là các chỉ số chứ không phải giá trị.'''),
        dict(id="d15-t5-03", topic="algo", type="concept", level=2,
             q="Tìm `50` trong `arr = [4, 8, 15, 16, 23, 42, 50, 61, 77]` (chỉ số 0 đến 8) bằng tìm kiếm nhị phân. Ở **bước 2**, `left`, `right`, `mid` là bao nhiêu?",
             options=["left = 5, right = 8, mid = 6",
                      "left = 4, right = 8, mid = 6",
                      "left = 5, right = 8, mid = 7",
                      "left = 0, right = 3, mid = 1"],
             answer=0,
             check=r'''
arr = [4, 8, 15, 16, 23, 42, 50, 61, 77]
left, right, buoc = 0, len(arr) - 1, 0
while left <= right:
    buoc += 1
    mid = (left + right) // 2
    if buoc == 2:
        print(f"left = {left}, right = {right}, mid = {mid}")
    if arr[mid] == 50:
        break
    elif arr[mid] < 50:
        left = mid + 1
    else:
        right = mid - 1
''',
             explain=r'''Bước 1: `mid = 4`, `23 < 50` nên `left = 5`. Bước 2: `mid = (5 + 8) // 2 = 6` và `arr[6] = 50`, tìm thấy. `left = 4` là quên cộng 1, `mid = 7` là làm tròn lên.'''),
        dict(id="d15-t5-04", topic="algo", type="concept", level=1,
             q="Khi truy vết, dấu hiệu nào cho biết tìm kiếm nhị phân kết thúc mà **không** tìm thấy?",
             options=["`left` vượt qua `right` (`left > right`)",
                      "`left` bằng `right`",
                      "`mid` bằng 0",
                      "`arr[mid]` lớn hơn giá trị cần tìm"],
             answer=0,
             explain=r'''Khi `left > right`, đoạn tìm kiếm rỗng nên điều kiện `left <= right` sai và hàm trả về `-1`. Lúc `left == right` vẫn còn một phần tử phải xét.'''),
        dict(id="d15-t5-05", topic="algo", type="output", level=2,
             q="Giá trị `60` lớn hơn mọi phần tử của dãy. Đoạn code sau in ra gì?",
             code=r'''
arr = [8, 13, 21, 34, 55]
left, right = 0, len(arr) - 1
while left <= right:
    mid = (left + right) // 2
    if arr[mid] < 60:
        left = mid + 1
    else:
        right = mid - 1
print(left, right)
''',
             options=["5 4", "4 4", "5 5", "4 3"], answer=0, verify="stdout",
             explain=r'''Mọi `arr[mid]` đều nhỏ hơn 60 nên chỉ có `left` tăng: 3, 4, rồi 5. `right` giữ nguyên 4, và vòng lặp dừng khi `left = 5 > right = 4`.'''),
        dict(id="d15-t5-06", topic="algo", type="concept", level=2,
             q="Tìm `11` trong `arr = [11, 22, 33, 44, 55, 66, 77]` bằng tìm kiếm nhị phân như slide. Cần bao nhiêu lần lặp (bao nhiêu lần tính `mid`)?",
             options=["3", "1", "2", "7"], answer=0,
             check=r'''
arr = [11, 22, 33, 44, 55, 66, 77]
left, right, lan = 0, len(arr) - 1, 0
while left <= right:
    lan += 1
    mid = (left + right) // 2
    if arr[mid] == 11:
        break
    elif arr[mid] < 11:
        left = mid + 1
    else:
        right = mid - 1
print(lan)
''',
             explain=r'''Nhị phân bắt đầu từ giữa chứ không từ đầu: `mid` lần lượt là 3, 1, 0, tức 3 lần. Chọn `1` là nghĩ theo tìm kiếm tuyến tính, vốn thấy phần tử đầu ngay lần đầu.'''),
    ]),
    dict(h="So sánh và độ phức tạp", gen=[], ask=[
        dict(id="d15-t6-01", topic="algo", type="concept", level=2,
             q="Một dãy đã sắp xếp có **4000** phần tử. Tìm kiếm nhị phân cần **nhiều nhất** bao nhiêu lần lặp?",
             options=["12", "4000", "2000", "63"], answer=0,
             check=r'''
def so_lan(arr, value):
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

arr = list(range(0, 8000, 2))
print(max(so_lan(arr, v) for v in range(-1, 8001)))
''',
             explain=r'''Mỗi lần lặp bỏ một nửa: 4000 → 2000 → 1000 → … nên số lần cỡ log₂(4000) ≈ 12 (vì 2¹² = 4096). `4000` là trường hợp tệ nhất của tìm kiếm tuyến tính.'''),
        dict(id="d15-t6-02", topic="algo", type="concept", level=1,
             q="Theo bảng so sánh, **nhược điểm** của tìm kiếm nhị phân là gì?",
             options=["Phải trả giá cho bước sắp xếp dữ liệu ban đầu",
                      "Chậm với danh sách dài",
                      "Không tìm được phần tử nằm ở cuối dãy",
                      "Có độ phức tạp O(n)"],
             answer=0,
             explain=r'''Nhị phân chỉ đúng trên dãy đã sắp xếp, nên chi phí sắp xếp là cái giá phải trả. "Chậm với danh sách dài" là nhược điểm của tìm kiếm tuyến tính.'''),
        dict(id="d15-t6-03", topic="algo", type="concept", level=2,
             q="So sánh tìm kiếm tuyến tính và nhị phân, phát biểu nào **sai**?",
             options=["Với dữ liệu lớn đã sắp xếp, tìm kiếm tuyến tính nhanh hơn nhị phân",
                      "Mỗi bước nhị phân loại bỏ một nửa số phần tử còn lại",
                      "Tìm kiếm tuyến tính, trường hợp tệ nhất, kiểm tra cả `n` phần tử",
                      "Tìm kiếm nhị phân có độ phức tạp O(log n)"],
             answer=0,
             explain=r'''Với dữ liệu lớn đã sắp xếp, O(log n) nhanh hơn rất nhiều so với O(n): 1 triệu phần tử chỉ cần khoảng 20 bước thay vì 1 triệu bước.'''),
        dict(id="d15-t6-04", topic="algo", type="concept", level=2,
             q="Số phần tử của một dãy đã sắp xếp tăng gấp đôi (từ `n` lên `2n`). Số lần lặp tệ nhất của tìm kiếm nhị phân thay đổi thế nào?",
             options=["Tăng thêm khoảng 1 lần", "Tăng gấp đôi", "Không đổi", "Tăng gấp bốn"], answer=0,
             explain=r'''Thêm một bước chia đôi là đưa `2n` về `n`, nên chỉ tốn thêm khoảng một lần lặp: đó là ý nghĩa của O(log n). "Tăng gấp đôi" là cách tăng của tìm kiếm tuyến tính O(n).'''),
        dict(id="d15-t6-05", topic="algo", type="output", level=2,
             q="Đoạn code đếm số lần chia đôi `64` cho tới khi còn 1, giống cách nhị phân thu hẹp đoạn tìm kiếm. Nó in ra gì?",
             code=r'''
n = 64
buoc = 0
while n > 1:
    n = n // 2
    buoc += 1
print(buoc)
''',
             options=["6", "32", "7", "64"], answer=0, verify="stdout",
             explain=r'''64 → 32 → 16 → 8 → 4 → 2 → 1 là 6 lần chia đôi, vì 2⁶ = 64, tức log₂(64) = 6. `32` là số lần nếu mỗi bước chỉ bớt đi 2 phần tử.'''),
        dict(id="d15-t6-06", topic="algo", type="concept", level=3,
             q="Cần tìm **một lần duy nhất** một giá trị trong list 10 000 phần tử **chưa sắp xếp**. Cách nào hợp lý nhất?",
             options=["Tìm kiếm tuyến tính trực tiếp, vì riêng việc sắp xếp đã phải động tới mọi phần tử",
                      "Sắp xếp trước rồi tìm nhị phân, vì nhị phân luôn nhanh hơn",
                      "Tìm nhị phân luôn, không cần sắp xếp",
                      "Không tìm được, vì dãy chưa sắp xếp"],
             answer=0,
             explain=r'''Sắp xếp là "cái giá" của nhị phân, chỉ đáng trả khi phải tìm nhiều lần trên cùng một dãy. Tìm một lần thì duyệt tuyến tính O(n) đã đủ; nhị phân trên dãy chưa sắp xếp có thể trả về sai.'''),
    ]),
]
