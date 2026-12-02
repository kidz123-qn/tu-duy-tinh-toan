SECTIONS = [
    dict(h="Sequence, iterable, iterator", gen=[], ask=[
        dict(id="d11-t1-01", topic="dict", type="concept", level=1,
             q="Kiểu nào sau đây là iterable nhưng **không** phải sequence?",
             options=["`dict`", "`list`", "`str`", "`range`"], answer=0,
             explain=r'''Sequence có `len()` và chỉ số số nguyên; `list`, `str`, `range` đều có. `dict` lặp được bằng `for` nhưng không có chỉ số: `d[0]` là tìm key `0`.'''),
        dict(id="d11-t1-02", topic="dict", type="concept", level=1,
             q="Một **iterator** hỗ trợ thao tác nào?",
             options=["`next()`: mỗi lần trả về phần tử kế tiếp",
                      "Truy cập phần tử bất kỳ bằng chỉ số, ví dụ `it[2]`",
                      "`len(it)` để biết trước số phần tử",
                      "Quay lại phần tử vừa lấy trước đó"],
             answer=0,
             explain=r'''Iterator chỉ biết đưa ra phần tử kế tiếp bằng `next()`. Nó không biết trước kích thước, không "nhảy cóc" và không quay lui được.'''),
        dict(id="d11-t1-03", topic="dict", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"x": 1, "y": 2}
for k in d:
    print(k, end="")
print(len(d))
''',
             options=["xy2", "Lỗi TypeError", "xy4", "122"], answer=0, verify="stdout",
             explain=r'''Dict không phải sequence nhưng là iterable, nên `for` vẫn chạy và lần lượt cho các key `x`, `y`. `len(d)` đếm số cặp (2); `end=""` làm mọi thứ in liền trên một dòng.'''),
        dict(id="d11-t1-04", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
it = iter([4, 5, 6])
print(len(it))
''',
             options=["Lỗi TypeError", "3", "0", "Lỗi StopIteration"], answer=0, verify="error:TypeError",
             explain=r'''Iterator không biết trước có bao nhiêu phần tử nên không hỗ trợ `len()`, gây `TypeError`. Chỉ sequence (như list gốc) mới có `len`.'''),
        dict(id="d11-t1-05", topic="dict", type="concept", level=2,
             q="Vì sao vòng `for` chạy được trên dict dù dict không có chỉ số số nguyên?",
             options=["Vì `for` làm việc với mọi iterable: chỉ cần lấy được một iterator bằng `iter()`",
                      "Vì Python tự đổi dict thành list có chỉ số 0, 1, 2, …",
                      "Vì dict cũng là một sequence",
                      "Vì `for` chỉ duyệt các key kiểu số nguyên"],
             answer=0,
             explain=r'''`for` không cần chỉ số; nó chỉ cần một iterator để gọi `next()` liên tục. Dict là iterable nhưng không phải sequence.'''),
        dict(id="d11-t1-06", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
r = range(2, 9)
print(r[3], len(r))
''',
             options=["5 7", "3 7", "5 8", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''`range` là sequence: có chỉ số và `len()`. `range(2, 9)` gồm 2, 3, …, 8 (7 số), phần tử chỉ số 3 là `5`. `5 8` là tính nhầm cả số 9.'''),
    ]),
    dict(h="iter(), next() và cách vòng for thực sự chạy", gen=[], ask=[
        dict(id="d11-t2-01", topic="dict", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
it = iter([7, 8, 9])
next(it)
print(next(it))
''',
             options=["8", "7", "9", "[8, 9]"], answer=0, verify="stdout",
             explain=r'''Lần `next` đầu lấy `7` (không in), iterator tiến một bước; lần thứ hai lấy `8`. Mỗi lần `next` chỉ trả về **một** phần tử.'''),
        dict(id="d11-t2-02", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
it = iter("abc")
print(list(it), list(it))
''',
             options=["['a', 'b', 'c'] []", "['a', 'b', 'c'] ['a', 'b', 'c']", "Lỗi StopIteration", "['a', 'b', 'c']"], answer=0, verify="stdout",
             explain=r'''Iterator chỉ dùng được một lần: `list(it)` đầu tiên lấy hết phần tử, nên lần thứ hai không còn gì và cho list rỗng. `list()` tự dừng ở `StopIteration`, không báo lỗi.'''),
        dict(id="d11-t2-03", topic="dict", type="concept", level=1,
             q="Vòng `for x in ds:` biết lúc nào thì dừng?",
             options=["Khi `next()` báo `StopIteration`; vòng lặp bắt tín hiệu đó và kết thúc êm thấm",
                      "Khi `x` bằng `len(ds)`",
                      "Khi chỉ số vượt quá `len(ds) - 1` và gây `IndexError`",
                      "Khi gặp một phần tử có giá trị `None`"],
             answer=0,
             explain=r'''Bên trong, `for` gọi `next()` liên tục; hết phần tử thì iterator ném `StopIteration`, và `for` hiểu đó là tín hiệu dừng chứ không báo lỗi ra ngoài.'''),
        dict(id="d11-t2-04", topic="dict", type="concept", level=2,
             q="Mô tả nào đúng với cách vòng `for x in ds:` thực sự chạy?",
             options=["Gọi `iter(ds)` một lần, rồi gọi `next()` lặp lại, mỗi lần gán kết quả cho `x` và chạy thân vòng lặp",
                      "Gọi `iter(ds)` ở đầu mỗi lượt lặp",
                      "Gọi thẳng `next(ds)` trên list, không cần `iter`",
                      "Tính `len(ds)` rồi lấy `ds[i]` với `i` chạy từ 0"],
             answer=0,
             explain=r'''Chỉ có **một** iterator được tạo ở đầu vòng lặp; nếu gọi `iter` mỗi lượt thì sẽ lấy mãi phần tử đầu. Cách này chạy được cả với dict, set, vốn không có chỉ số.'''),
        dict(id="d11-t2-05", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
ds = [5, 6]
print(next(ds))
''',
             options=["Lỗi TypeError", "5", "Lỗi StopIteration", "6"], answer=0, verify="error:TypeError",
             explain=r'''List là iterable nhưng **không** phải iterator, nên không gọi `next` trực tiếp được (`TypeError`). Phải xin iterator trước: `next(iter(ds))`.'''),
        dict(id="d11-t2-06", topic="dict", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "xyz"
a = iter(s)
b = iter(s)
next(a)
print(next(a), next(b))
''',
             options=["y x", "y z", "z x", "x y"], answer=0, verify="stdout",
             explain=r'''Mỗi lần gọi `iter(s)` tạo một iterator **mới**, có vị trí riêng. `a` đã đi một bước nên lần này cho `y`; `b` chưa đi bước nào nên cho `x`.'''),
    ]),
    dict(h="Dictionary là iterable: keys, values, items", gen=[], ask=[
        dict(id="d11-t3-01", topic="dict", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"z": 26, "a": 1}
print(list(d.values()), list(d)[0])
''',
             options=["[26, 1] z", "[1, 26] a", "[26, 1] 26", "['z', 'a'] z"], answer=0, verify="stdout",
             explain=r'''Các value đi theo thứ tự chèn: `26` rồi `1`, không tự sắp xếp. `list(d)` là list các **key**, nên phần tử đầu là `z`.'''),
        dict(id="d11-t3-02", topic="dict", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"x": 5, "y": 7}
print(list(d.items())[1])
''',
             options=["('y', 7)", "['y', 7]", "7", "y"], answer=0, verify="stdout",
             explain=r'''`items()` cho các **tuple** `(key, value)`; bọc bằng `list(...)` rồi mới dùng chỉ số được. Phần tử chỉ số 1 là cặp thứ hai `('y', 7)`.'''),
        dict(id="d11-t3-03", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"An": 8, "Chi": 9}
it = iter(d.items())
k, v = next(it)
print(k, v + 1)
''',
             options=["An 9", "Chi 10", "An 8", "('An', 8) 9"], answer=0, verify="stdout",
             explain=r'''`d.items()` là iterable nên lấy được iterator; `next` cho tuple đầu tiên `('An', 8)`, được tách thành `k = 'An'` và `v = 8`. Vì vậy in `An 9`.'''),
        dict(id="d11-t3-04", topic="dict", type="concept", level=1,
             q="`d.keys()`, `d.values()`, `d.items()` trả về gì?",
             options=["Các iterable (không phải list): duyệt bằng `for` được, muốn dùng chỉ số phải bọc `list(...)`",
                      "Các list, dùng chỉ số được ngay",
                      "Các tuple cố định",
                      "Một chuỗi chứa các phần tử cách nhau bởi dấu phẩy"],
             answer=0,
             explain=r'''Ba phương thức này cho iterable để duyệt, không phải list; vì vậy `d.values()[0]` gây `TypeError`. Cần list thì viết `list(d.values())`.'''),
        dict(id="d11-t3-05", topic="dict", type="concept", level=1,
             q="Muốn duyệt **cả key lẫn value** của dict `d` trong cùng một vòng lặp, viết thế nào?",
             options=["`for k, v in d.items():`",
                      "`for k, v in d:`",
                      "`for k, v in d.keys():`",
                      "`for k, v in d.values():`"],
             answer=0,
             explain=r'''Chỉ `items()` cho từng tuple `(key, value)` để tách thành hai biến. Lặp trực tiếp trên `d` hay trên `d.keys()` chỉ cho key, nên không tách đúng thành cặp.'''),
        dict(id="d11-t3-06", topic="dict", type="output", level=3,
             q="Đoạn code sau in ra gì? (Để ý: thiếu `.items()`.)",
             code=r'''
d = {"ab": 1, "cd": 2}
for k, v in d:
    print(k, v)
''',
             options=["a b\nc d", "ab 1\ncd 2", "Lỗi ValueError", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''Lặp trên dict chỉ cho **key**. Mỗi key ở đây là chuỗi đúng 2 ký tự nên tình cờ tách được thành `k`, `v`: `"ab"` thành `a` và `b`. Muốn có value phải viết `d.items()`.'''),
    ]),
    dict(h="Set: tập hợp không thứ tự, không trùng", gen=["dict.gen_set"], ask=[
        dict(id="d11-t4-01", topic="dict", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = {4, 2, 4, 2, 4}
print(len(s))
''',
             options=["2", "5", "3", "4"], answer=0, verify="stdout",
             explain=r'''Set không giữ phần tử trùng: viết `4` ba lần hay `2` hai lần thì set vẫn chỉ có `2` và `4`. `5` là số phần tử đã viết trong ngoặc.'''),
        dict(id="d11-t4-02", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = {"An", "Bình"}
s.remove("Chi")
print(len(s))
''',
             options=["Lỗi KeyError", "2", "Lỗi ValueError", "Lỗi IndexError"], answer=0, verify="error:KeyError",
             explain=r'''`s.remove(x)` với `x` không có trong set gây `KeyError`. Đừng nhầm với `list.remove`, vốn báo `ValueError` trong trường hợp tương tự.'''),
        dict(id="d11-t4-03", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = {}
s.add(3)
print(s)
''',
             options=["Lỗi AttributeError", "{3}", "{}", "Lỗi KeyError"], answer=0, verify="error:AttributeError",
             explain=r'''`{}` là **dict** rỗng chứ không phải set rỗng, và dict không có phương thức `add` nên gây `AttributeError`. Set rỗng phải tạo bằng `set()`.'''),
        dict(id="d11-t4-04", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
da_gap = set()
for ten in ["Lan", "Minh", "lan", "Lan"]:
    da_gap.add(ten)
print(len(da_gap), "lan" in da_gap)
''',
             options=["3 True", "2 True", "4 True", "3 False"], answer=0, verify="stdout",
             explain=r'''Lần thêm `"Lan"` thứ hai bị bỏ qua, nhưng `"lan"` (chữ thường) là chuỗi khác `"Lan"` nên vẫn được thêm. Set còn 3 phần tử và có `"lan"`.'''),
        dict(id="d11-t4-05", topic="dict", type="concept", level=1,
             q="Phát biểu nào **đúng** về set?",
             options=["Mỗi phần tử chỉ có một lần, và thứ tự khi in hay khi lặp không được bảo đảm",
                      "Set giữ thứ tự chèn giống dict",
                      "Truy cập được phần tử bằng chỉ số, ví dụ `s[0]`",
                      "Thêm một phần tử đã có sẽ gây lỗi"],
             answer=0,
             explain=r'''Set không có vị trí nên không có chỉ số (`s[0]` gây `TypeError`) và không bảo đảm thứ tự. Thêm phần tử trùng chỉ bị bỏ qua, không lỗi.'''),
        dict(id="d11-t4-06", topic="dict", type="concept", level=2,
             q="Cần in các phần tử của set `s` theo một thứ tự **ổn định**. Cách nào đúng?",
             options=["`print(sorted(s))`: kết quả là một list tăng dần",
                      "`s.sort()` rồi `print(s)`",
                      "`print(s[0], s[1], s[2])`",
                      "`print(s)`, vì set luôn in theo thứ tự tăng dần"],
             answer=0,
             explain=r'''`sorted` nhận mọi iterable và trả về list mới đã sắp xếp. Set không có `sort()` và không có chỉ số; `print(s)` có thể ra thứ tự bất kỳ.'''),
    ]),
    dict(h="Phép toán tập hợp (mở rộng ngoài slide)", gen=[], ask=[
        dict(id="d11-t5-01", topic="dict", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = {1, 2, 3}
b = {2, 3, 4}
print(sorted(a & b))
''',
             options=["[2, 3]", "[1, 2, 3, 4]", "[1]", "[1, 4]"], answer=0, verify="stdout",
             explain=r'''`&` là phép **giao**: giữ phần tử có ở cả hai set. `[1, 2, 3, 4]` là phép hợp `|`, còn `[1]` là hiệu `a - b`.'''),
        dict(id="d11-t5-02", topic="dict", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = {"An", "Bình", "Chi"}
b = {"Chi", "Dũng"}
print(sorted(a - b), len(a | b))
''',
             options=["['An', 'Bình'] 4", "['Dũng'] 4", "['An', 'Bình'] 5", "['An', 'Bình', 'Dũng'] 4"], answer=0, verify="stdout",
             explain=r'''`a - b` giữ phần tử có ở `a` nhưng không có ở `b`. Hợp `a | b` có 4 tên vì `"Chi"` có ở cả hai nhưng chỉ tính một lần; `5` là cộng thẳng `3 + 2`.'''),
        dict(id="d11-t5-03", topic="dict", type="concept", level=1,
             q="Phép toán nào cho các phần tử có ở **cả hai** set `a` và `b`?",
             options=["`a & b` (giao)", "`a | b` (hợp)", "`a - b` (hiệu)", "`a + b`"], answer=0,
             explain=r'''Giao `&` giữ phần tử chung. Hợp `|` lấy phần tử có ở ít nhất một set; còn set không hỗ trợ `+` (gây `TypeError`).'''),
        dict(id="d11-t5-04", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
ma = ["A1", "B2", "A1", "C3", "B2"]
print(len(set(ma)), len(set(ma)) == len(ma))
''',
             options=["3 False", "5 False", "3 True", "2 False"], answer=0, verify="stdout",
             explain=r'''`len(set(ma))` là số giá trị phân biệt: `A1`, `B2`, `C3`. Khác với `len(ma) = 5`, nên so sánh cho `False`, tức là list có phần tử trùng. `2` là số giá trị bị lặp, không phải số giá trị phân biệt.'''),
        dict(id="d11-t5-05", topic="dict", type="concept", level=2,
             q="Cho `a = {1, 2, 3}` và `b = {3, 4}`. Phát biểu nào **sai**?",
             options=["`a - b` và `b - a` cho cùng một kết quả",
                      "`a | b` có 4 phần tử",
                      "`a & b` là `{3}`",
                      "`a & b` và `b & a` cho cùng một kết quả"],
             answer=0,
             check=r'''
a = {1, 2, 3}
b = {3, 4}
print("`a - b` và `b - a` cho cùng một kết quả" if a - b != b - a and len(a | b) == 4 and a & b == {3} == b & a else "sai")
''',
             explain=r'''Hiệu không đổi chỗ được: `a - b` là `{1, 2}`, còn `b - a` là `{4}`. Hợp và giao thì đổi chỗ hai set vẫn cho cùng kết quả.'''),
        dict(id="d11-t5-06", topic="dict", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = {2, 4, 6, 8}
b = {6, 8, 10}
print(len(a | b) - len(a & b), sorted((a - b) | (b - a)))
''',
             options=["3 [2, 4, 10]", "3 [2, 4]", "7 [2, 4, 10]", "3 [6, 8]"], answer=0, verify="stdout",
             explain=r'''Hợp có 5 phần tử, giao có 2 (`6`, `8`), hiệu số là 3. `(a - b) | (b - a)` gom phần tử chỉ thuộc **một** trong hai set: `2, 4` (chỉ ở `a`) và `10` (chỉ ở `b`).'''),
    ]),
    dict(h="Chọn cấu trúc dữ liệu nào?", gen=[], ask=[
        dict(id="d11-t6-01", topic="dict", type="concept", level=1,
             q="Cần lưu toạ độ (vĩ độ, kinh độ) của một địa điểm: một gói hai giá trị cố định, không muốn bị sửa nhầm. Dùng cấu trúc nào?",
             options=["Tuple", "List", "Set", "Dictionary"], answer=0,
             explain=r'''Bảng so sánh: tuple dùng cho bản ghi cố định vì không thay đổi được sau khi tạo. List sửa được, còn set thì mất thứ tự giữa vĩ độ và kinh độ.'''),
        dict(id="d11-t6-02", topic="dict", type="concept", level=1,
             q="Cần đếm có bao nhiêu **loại** bánh khác nhau trong danh sách đơn hàng (không cần số lượng từng loại). Cách nào phù hợp nhất?",
             options=["Đưa các tên bánh vào một set rồi lấy `len`",
                      "Lấy `len` của list đơn hàng",
                      "Đưa các tên bánh vào một tuple rồi lấy `len`",
                      "Dict với key là số thứ tự 0, 1, 2, …"],
             answer=0,
             explain=r'''Set tự loại trùng nên `len(set(ds))` là số loại khác nhau. `len` của list hay tuple đếm cả đơn trùng loại.'''),
        dict(id="d11-t6-03", topic="dict", type="concept", level=2,
             q="Theo bảng so sánh, cấu trúc nào **không** truy cập được bằng chỉ số hay key, mà chỉ kiểm tra được \"có thuộc hay không\" bằng `in`?",
             options=["Set", "Tuple", "List", "Dictionary"], answer=0,
             explain=r'''List và tuple truy cập bằng chỉ số, dict truy cập bằng key. Set không có thứ tự nên chỉ hỏi được `x in s`.'''),
        dict(id="d11-t6-04", topic="dict", type="concept", level=2,
             q="Theo bảng so sánh list, tuple, dictionary và set, phát biểu nào **sai**?",
             options=["Tuple thay đổi được sau khi tạo, giống list",
                      "Set không cho phép phần tử trùng",
                      "Key của dict phải duy nhất",
                      "List giữ thứ tự và cho phép phần tử trùng"],
             answer=0,
             explain=r'''Tuple **bất biến**: không gán, không thêm, không xoá phần tử được. Đó là lý do dùng tuple cho bản ghi cố định.'''),
        dict(id="d11-t6-05", topic="dict", type="output", level=2,
             q="Đoạn code phối hợp set và list. Nó in ra gì?",
             code=r'''
ds = ["c", "a", "c", "b", "a"]
da_gap = set()
kq = []
for x in ds:
    if x not in da_gap:
        da_gap.add(x)
        kq.append(x)
print(kq)
''',
             options=["['c', 'a', 'b']", "['a', 'b', 'c']", "['c', 'a', 'c', 'b', 'a']", "['b']"], answer=0, verify="stdout",
             explain=r'''Set lo việc "đã gặp chưa", list lo việc giữ thứ tự xuất hiện lần đầu: `c`, `a`, `b`. `['a', 'b', 'c']` là kết quả của `sorted(set(ds))`, vốn làm mất thứ tự xuất hiện.'''),
        dict(id="d11-t6-06", topic="dict", type="concept", level=2,
             q="Đề yêu cầu in các từ khác nhau trong câu **theo thứ tự xuất hiện lần đầu**. Vì sao chỉ dùng `set(cau.split())` là chưa đủ?",
             options=["Set loại được từ trùng nhưng không giữ thứ tự xuất hiện; cần thêm một list",
                      "Set không chứa được chuỗi",
                      "Set vẫn giữ lại các từ trùng",
                      "`split()` không dùng chung với set được"],
             answer=0,
             explain=r'''Đổi sang set sẽ mất thứ tự. Cách đúng là duyệt từng từ, dùng set để kiểm tra "đã gặp chưa" và `append` từ mới vào một list.'''),
    ]),
]
