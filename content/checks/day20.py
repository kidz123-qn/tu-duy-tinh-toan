SECTIONS = [
    dict(h="Đệ quy: lặp lại mà không cần vòng lặp", gen=[], ask=[
        dict(id="d20-t1-01", topic="rec", type="concept", level=1,
             q="Một hàm được gọi là **hàm đệ quy** khi nào?",
             options=["Thân hàm chứa ít nhất một lời gọi tới chính nó",
                      "Thân hàm có một vòng lặp `for`",
                      "Hàm gọi một hàm trợ giúp khác",
                      "Hàm được gọi nhiều lần trong chương trình"],
             answer=0,
             explain=r'''Hàm đệ quy là hàm có ít nhất một *lời gọi đệ quy*, tức lời gọi tới chính nó. Gọi một hàm trợ giúp khác hay chứa vòng lặp không làm hàm trở thành đệ quy.'''),
        dict(id="d20-t1-02", topic="rec", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
r = range(9, 0, -3)
print(list(r), r.step)
''',
             options=["[9, 6, 3] -3", "[9, 6, 3, 0] -3", "[9, 6, 3] 3", "[] -3"], answer=0, verify="stdout",
             explain=r'''Bước `-3` cho dãy đi lùi 9, 6, 3 và dừng trước khi chạm 0 (biên phải không được lấy). `step` giữ nguyên dấu nên là `-3`. Chọn `[]` là nghĩ `range` luôn cần `start < stop`.'''),
        dict(id="d20-t1-03", topic="rec", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def dem(n):
    if n <= 0:
        print("Xuất phát!")
    else:
        print(n)
        dem(n - 2)

dem(5)
''',
             options=["5\n3\n1\nXuất phát!", "5\n3\n1\n-1\nXuất phát!", "5\n4\n3\n2\n1\nXuất phát!", "5\n3\n1"],
             answer=0, verify="stdout",
             explain=r'''Mỗi lời gọi in `n` rồi tự gọi lại với `n - 2`: 5, 3, 1. Tới `dem(-1)` thì `n <= 0` đúng nên chỉ in `Xuất phát!`, không in số -1.'''),
        dict(id="d20-t1-04", topic="rec", type="concept", level=1,
             q="Phát biểu nào **đúng** về lặp (iteration) và đệ quy (recursion)?",
             options=["Cả hai đều là mẫu lập trình để lặp lại một công việc",
                      "Đệ quy chỉ dùng được khi trong hàm có vòng lặp `for`",
                      "Một hàm gọi chính nó luôn gây lỗi cú pháp",
                      "Đệ quy luôn cho kết quả khác với cách dùng vòng lặp"],
             answer=0,
             explain=r'''`blast_off_loop` và `blast_off_no_loop` in ra kết quả giống hệt nhau: một bản dùng vòng lặp, một bản dùng đệ quy. Python cho phép hàm gọi chính nó, và hàm đệ quy không cần vòng lặp.'''),
        dict(id="d20-t1-05", topic="rec", type="concept", level=2,
             q="Muốn vòng lặp `for i in ...` lần lượt cho `i` = 3, 2, 1, 0 thì dùng `range` nào?",
             options=["`range(3, -1, -1)`", "`range(3, 0, -1)`", "`range(0, 3)`", "`range(3, 0)`"],
             answer=0,
             check=r'''
print("`range(3, -1, -1)`" if list(range(3, -1, -1)) == [3, 2, 1, 0] else "sai")
''',
             explain=r'''Biên phải không được lấy, nên muốn dừng ở 0 thì biên phải phải là -1. `range(3, 0, -1)` dừng ở 1, còn `range(3, 0)` có bước mặc định +1 nên rỗng.'''),
        dict(id="d20-t1-06", topic="rec", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def lap(s, n):
    if n == 0:
        print("!")
    else:
        print(s, end="")
        lap(s, n - 1)

lap("ab", 3)
''',
             options=["ababab!", "ab\nab\nab\n!", "ababab", "abababab!"], answer=0, verify="stdout",
             explain=r'''Hàm tự gọi lại 3 lần, mỗi lần in `ab` với `end=""` nên không xuống dòng; khi `n == 0` thì in `!` nối ngay sau. Đây là lặp lại 3 lần mà không cần vòng lặp.'''),
    ]),
    dict(h="Base case và recursive case", gen=["rec.gen_cong_don"], ask=[
        dict(id="d20-t2-01", topic="rec", type="concept", level=1,
             q="Trong hàm sau, phần nào là **base case**?",
             code=r'''
def tong(n):
    if n == 1:
        return 1
    return n + tong(n - 1)
''',
             options=["`if n == 1: return 1`",
                      "`return n + tong(n - 1)`",
                      "Lời gọi `tong(n - 1)`",
                      "Hàm này không có base case"],
             answer=0,
             explain=r'''Base case là nhánh tự trả lời ngay mà không gọi đệ quy: khi `n == 1` thì trả về 1. Dòng `return n + tong(n - 1)` có lời gọi đệ quy nên là recursive case.'''),
        dict(id="d20-t2-02", topic="rec", type="concept", level=1,
             q="Phát biểu nào **sai** về recursive case?",
             options=["Recursive case trả lời ngay mà không cần gọi đệ quy",
                      "Recursive case có ít nhất một lời gọi đệ quy",
                      "Recursive case giải bài toán nhỏ hơn rồi kết hợp kết quả",
                      "Mỗi lần đi qua recursive case phải tiến gần hơn tới base case"],
             answer=0,
             explain=r'''"Trả lời ngay, không gọi đệ quy" là mô tả của **base case**. Recursive case nhờ chính hàm giải bài toán nhỏ hơn rồi kết hợp lại, ví dụ nhân với `n`.'''),
        dict(id="d20-t2-03", topic="rec", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def f(n):
    if n == 0:
        return 3
    return 2 * f(n - 1)

print(f(3))
''',
             options=["24", "8", "6", "48"], answer=0, verify="stdout",
             explain=r'''`f(3) = 2 * 2 * 2 * f(0)` và base case trả về 3, nên kết quả là `8 * 3 = 24`. Chọn 8 là quên rằng base case trả về 3 chứ không phải 1.'''),
        dict(id="d20-t2-04", topic="rec", type="bug", level=2,
             q="Hàm `tich` muốn tính `n!` nhưng có lỗi. Đoạn code in ra gì?",
             code=r'''
def tich(n):
    if n == 0:
        return 0
    return n * tich(n - 1)

print(tich(4))
''',
             options=["0", "24", "10", "Lỗi RecursionError"], answer=0, verify="stdout",
             explain=r'''Base case trả về 0, mà mọi tầng đều nhân với kết quả này nên `4 * 3 * 2 * 1 * 0 = 0`. Bài toán tích phải có base case trả về 1; hàm vẫn dừng bình thường nên không có `RecursionError`.'''),
        dict(id="d20-t2-05", topic="rec", type="concept", level=2,
             q="Vì sao định nghĩa `n! = n * (n - 1)!` không phải là một vòng luẩn quẩn?",
             options=["Vì có base case `0! = 1` và mỗi bước giảm `n`, tiến dần về base case",
                      "Vì Python tự phát hiện và bỏ qua các lời gọi lặp lại",
                      "Vì phép nhân có tính giao hoán",
                      "Vì `n` luôn nhỏ hơn 1000"],
             answer=0,
             explain=r'''Định nghĩa một thứ bằng chính nó vẫn hợp lệ nếu có base case và mỗi bước đều tiến về phía base case. Python không tự bỏ qua lời gọi nào; thiếu một trong hai điều kiện đó thì đệ quy vô hạn.'''),
        dict(id="d20-t2-06", topic="rec", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def g(a, b):
    if b == 0:
        return a
    return g(a + 1, b - 1)

print(g(4, 3))
''',
             options=["7", "4", "12", "3"], answer=0, verify="stdout",
             explain=r'''Mỗi lời gọi chuyển 1 từ `b` sang `a`: (4, 3) → (5, 2) → (6, 1) → (7, 0), lúc đó base case trả về `a = 7`. Chọn 4 là nghĩ base case trả về giá trị `a` ban đầu.'''),
    ]),
    dict(h="Hình dung bằng call stack", gen=["rec.gen_thu_tu_in"], ask=[
        dict(id="d20-t3-01", topic="rec", type="concept", level=1,
             q="Lời gọi `f(4)` tạo ra tổng cộng bao nhiêu khung gọi hàm `f` (kể cả khung đầu tiên)?",
             code=r'''
def f(n):
    if n == 1:
        return 1
    return n * f(n - 1)

f(4)
''',
             options=["4", "5", "24", "3"], answer=0,
             check=r'''
dem = 0

def f(n):
    global dem
    dem += 1
    if n == 1:
        return 1
    return n * f(n - 1)

f(4)
print(dem)
''',
             explain=r'''Base case là `n == 1`, nên có một khung cho mỗi giá trị `n = 4, 3, 2, 1`: 4 khung. Chọn 5 là đếm thêm khung `n = 0` như hàm của slide; 24 là giá trị trả về.'''),
        dict(id="d20-t3-02", topic="rec", type="concept", level=1,
             q="Khi chạy `factorial_rec(3)`, khung nào trên call stack trả về **đầu tiên**?",
             options=["Khung `n = 0` (base case)",
                      "Khung `n = 3` (lời gọi đầu tiên)",
                      "Khung `n = 1`",
                      "Mọi khung trả về cùng một lúc"],
             answer=0,
             explain=r'''Các khung `n = 3, 2, 1` đều đang chờ kết quả của lời gọi bên trong. Chỉ khung `n = 0` gặp base case và trả về ngay, sau đó kết quả được trả ngược lên các khung đang chờ.'''),
        dict(id="d20-t3-03", topic="rec", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def f(n):
    if n == 0:
        return
    f(n - 1)
    print("*" * n)

f(3)
''',
             options=["*\n**\n***", "***\n**\n*", "***", "***\n**\n*\n*\n**\n***"], answer=0, verify="stdout",
             explain=r'''Lệnh `print` đứng **sau** lời gọi đệ quy nên chỉ chạy khi các khung quay về: khung `n = 1` in trước, khung `n = 3` in sau cùng. Chọn `***` trước là nhầm với trường hợp in trước lời gọi đệ quy.'''),
        dict(id="d20-t3-04", topic="rec", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def f(n):
    if n == 0:
        return 0
    kq = f(n - 1) + n
    print(kq, end=" ")
    return kq

f(3)
''',
             options=["1 3 6", "6 3 1", "6", "0 1 3 6"], answer=0, verify="stdout",
             explain=r'''Mỗi khung chỉ in sau khi nhận kết quả từ khung bên dưới: `f(1)` in 1, `f(2)` in 3, `f(3)` in 6. Base case `f(0)` chỉ trả về 0 mà không in gì.'''),
        dict(id="d20-t3-05", topic="rec", type="concept", level=2,
             q="Trong một hàm đệ quy, lệnh đứng **sau** lời gọi đệ quy chạy vào lúc nào?",
             options=["Khi lời gọi đệ quy bên trong đã trả về, tức lúc các khung quay về",
                      "Trước khi lời gọi đệ quy bắt đầu",
                      "Không bao giờ chạy, vì hàm đã gọi đệ quy",
                      "Chỉ chạy ở khung của base case"],
             answer=0,
             explain=r'''Một khung phải chờ lời gọi bên trong xong mới chạy tiếp các lệnh phía sau. Vì vậy các lệnh này chạy trên đường quay về, theo thứ tự ngược với lúc đi xuống, chứ không bị bỏ qua.'''),
        dict(id="d20-t3-06", topic="rec", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def f(n):
    if n == 1:
        print(1)
        return 1
    x = f(n - 1) * 2
    print(x)
    return x

print(f(3) + 1)
''',
             options=["1\n2\n4\n5", "4\n2\n1\n5", "1\n2\n4", "2\n4\n5"], answer=0, verify="stdout",
             explain=r'''`f(3)` phải chờ `f(2)`, `f(2)` lại chờ `f(1)`; base case in 1 trước, rồi các khung quay về in 2 và 4. Lệnh `print` ngoài cùng chỉ chạy khi `f(3)` đã trả về 4, nên in 5 cuối cùng.'''),
    ]),
    dict(h="Đệ quy vô hạn và RecursionError", gen=[], ask=[
        dict(id="d20-t4-01", topic="rec", type="bug", level=1,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
def tong(n):
    return n + tong(n - 1)

print(tong(3))
''',
             options=["Lỗi RecursionError", "In ra 6", "In ra 0", "Lỗi TypeError"], answer=0,
             verify="error:RecursionError",
             explain=r'''Hàm không có base case nên gọi mãi `tong(2)`, `tong(1)`, `tong(0)`, `tong(-1)`, … cho tới khi vượt giới hạn call stack. Chọn 6 là ngầm nghĩ hàm sẽ tự dừng ở 0.'''),
        dict(id="d20-t4-02", topic="rec", type="concept", level=1,
             q="Vì sao một hàm đệ quy vô hạn kết thúc với `RecursionError: maximum recursion depth exceeded` chứ không chạy mãi?",
             options=["Số khung trên call stack là hữu hạn (mặc định khoảng 1000), vượt quá thì Python dừng chương trình",
                      "Python tự thêm base case khi thấy hàm gọi chính nó",
                      "Mỗi hàm chỉ được gọi tối đa 1000 lần trong cả chương trình",
                      "Python tự dừng mọi chương trình chạy quá một khoảng thời gian nhất định"],
             answer=0,
             explain=r'''Mỗi lời gọi chưa trả về chiếm một khung trên call stack. Khi số khung vượt giới hạn, Python ném `RecursionError`. Giới hạn này là về **độ sâu** (số khung cùng lúc), không phải tổng số lần gọi.'''),
        dict(id="d20-t4-03", topic="rec", type="bug", level=2,
             q="Tiền điều kiện của hàm là `n >= 0`. Gọi hàm với `n = -2` thì điều gì xảy ra?",
             code=r'''
def tong(n):
    if n == 0:
        return 0
    return n + tong(n - 1)

print(tong(-2))
''',
             options=["Lỗi RecursionError", "In ra -3", "In ra 0", "In ra -2"], answer=0,
             verify="error:RecursionError",
             explain=r'''Từ -2, mỗi lời gọi đi xa thêm khỏi 0: -3, -4, … nên không bao giờ gặp `n == 0`. Vi phạm tiền điều kiện cũng gây đệ quy vô hạn, dù hàm có base case.'''),
        dict(id="d20-t4-04", topic="rec", type="concept", level=3,
             q="Hàm `f` nào sau đây **chắc chắn dừng** khi gọi `f(5)`?",
             options=["`if n <= 0: return 0` rồi `return 1 + f(n - 2)`",
                      "`if n == 0: return 0` rồi `return 1 + f(n - 2)`",
                      "`if n == 0: return 0` rồi `return 1 + f(n)`",
                      "Chỉ có `return 1 + f(n - 1)`, không có `if`"],
             answer=0,
             explain=r'''Với bước `n - 2`, `n` đi qua 5, 3, 1, -1, … và bỏ qua số 0. Base case `n <= 0` vẫn bắt được -1, còn `n == 0` thì không bao giờ khớp. Hai phương án còn lại không tiến về base case hoặc không có base case.'''),
        dict(id="d20-t4-05", topic="rec", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def f(n):
    if n >= 10:
        return n
    return f(n + 3)

print(f(4))
''',
             options=["10", "Lỗi RecursionError", "13", "4"], answer=0, verify="stdout",
             explain=r'''Base case ở phía `n` lớn, nên lời gọi `f(n + 3)` vẫn tiến về base case: 4 → 7 → 10 rồi dừng. Chọn `RecursionError` là nghĩ cứ tăng `n` thì đệ quy vô hạn.'''),
        dict(id="d20-t4-06", topic="rec", type="bug", level=2,
             q="Hàm muốn đếm số ký tự của chuỗi. Chạy đoạn code sau thì điều gì xảy ra, vì sao?",
             code=r'''
def dem_ky_tu(s):
    if s == "":
        return 0
    return 1 + dem_ky_tu(s)

print(dem_ky_tu("abc"))
''',
             options=["Lỗi RecursionError, vì lời gọi đệ quy truyền lại nguyên `s` nên không tiến tới chuỗi rỗng",
                      "In ra 3",
                      "Lỗi RecursionError, vì hàm không có base case",
                      "Lỗi TypeError, vì cộng số 1 với chuỗi"],
             answer=0, verify="error:RecursionError",
             explain=r'''Hàm có base case `s == ""`, nhưng lời gọi đệ quy không làm chuỗi ngắn đi nên mỗi khung mới giống hệt khung cũ. Sửa thành `dem_ky_tu(s[1:])`.'''),
    ]),
    dict(h="Ba bước viết một hàm đệ quy", gen=["rec.gen_chuoi"], ask=[
        dict(id="d20-t5-01", topic="rec", type="concept", level=1,
             q="Theo ba bước viết hàm đệ quy, nên viết nhánh nào **đầu tiên** trong thân hàm?",
             options=["Base case", "Recursive case", "Bước kết hợp kết quả", "Lệnh in kết quả ra màn hình"],
             answer=0,
             explain=r'''Bước 2 nói rõ: base case viết **đầu tiên**. Nhờ vậy, mỗi lời gọi kiểm tra xem dữ liệu đã đủ nhỏ chưa trước khi gọi đệ quy tiếp.'''),
        dict(id="d20-t5-02", topic="rec", type="concept", level=1,
             q="Hàm đệ quy tính **tích** các phần tử của list `ds`, base case là `ds == []`. Base case nên trả về gì?",
             options=["1", "0", "None", "[]"],
             answer=0,
             check=r'''
def tich(ds):
    if ds == []:
        return 1
    return ds[0] * tich(ds[1:])

print(1 if tich([2, 3, 4]) == 24 else 0)
''',
             explain=r'''Giá trị ở base case phải hợp với phép kết hợp: bài toán tích trả về 1 vì nhân với 1 không đổi kết quả. Trả về 0 thì mọi tích đều thành 0; trả về `None` thì gặp `TypeError` khi nhân.'''),
        dict(id="d20-t5-03", topic="rec", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
def dem_chu_so(n):
    if n < 10:
        return 1
    return 1 + dem_chu_so(n // 10)

print(dem_chu_so(40721))
''',
             options=["5", "4", "14", "6"], answer=0, verify="stdout",
             explain=r'''Mỗi lời gọi bỏ đi chữ số cuối bằng `n // 10` và cộng 1; base case (còn một chữ số) cũng đóng góp 1. Có 5 chữ số nên kết quả là 5; 14 là tổng các chữ số.'''),
        dict(id="d20-t5-04", topic="rec", type="bug", level=3,
             q="Hàm muốn tính tổng các chữ số nhưng có lỗi. Đoạn code in ra gì?",
             code=r'''
def tong_chu_so(n):
    if n < 10:
        return n
    n % 10 + tong_chu_so(n // 10)

print(tong_chu_so(34))
''',
             options=["None", "7", "Lỗi TypeError", "3"], answer=0, verify="stdout",
             explain=r'''Nhánh đệ quy tính được `4 + 3 = 7` nhưng không `return`, nên `tong_chu_so(34)` trả về `None`. Với số nhiều chữ số hơn, tầng trên sẽ cộng một số với `None` và gặp `TypeError`.'''),
        dict(id="d20-t5-05", topic="rec", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def gach(s):
    if s == "":
        return ""
    return s[0] + "-" + gach(s[1:])

print(gach("abc"))
''',
             options=["a-b-c-", "a-b-c", "c-b-a-", "-a-b-c"], answer=0, verify="stdout",
             explain=r'''Mỗi lời gọi ghép ký tự đầu và dấu `-` vào **trước** kết quả của phần còn lại, nên ký tự cuối cũng có `-` theo sau. Base case trả về chuỗi rỗng `""`, không bỏ được dấu `-` đó.'''),
        dict(id="d20-t5-06", topic="rec", type="concept", level=2,
             q="Muốn viết hàm đệ quy `f(ds)` trả về tổng các phần tử của list `ds`, lựa chọn nào đúng?",
             options=["Base case `ds == []` trả về 0; recursive case `return ds[0] + f(ds[1:])`",
                      "Base case `ds == []` trả về 1; recursive case `return ds[0] + f(ds[1:])`",
                      "Base case `ds == []` trả về 0; recursive case `return ds[0] + f(ds)`",
                      "Không cần base case; recursive case `return ds[0] + f(ds[1:])`"],
             answer=0,
             explain=r'''Phân rã `ds` thành `ds[0]` và `ds[1:]`, base case của bài toán tổng trả về 0, rồi kết hợp bằng phép cộng. Gọi lại `f(ds)` không làm list ngắn đi; base case trả về 1 làm tổng lệch 1.'''),
    ]),
]
