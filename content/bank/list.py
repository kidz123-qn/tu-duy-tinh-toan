from genlib import run, options

BANK = dict(
    topic="list",
    recap=r'''
**List** là tập hợp **có thứ tự**, viết trong `[ ]`, phần tử đánh chỉ số từ `0`; chỉ số âm đếm từ
cuối (`-1` là phần tử cuối). Phần tử có thể khác kiểu (nên đồng nhất) và có thể là list khác.

| Thao tác | Ý nghĩa | Sửa tại chỗ? |
|---|---|---|
| `ds[i] = x` | Gán phần tử ở chỉ số `i` | Có |
| `append(x)` / `extend(ds2)` | Thêm một phần tử / nhiều phần tử vào cuối | Có |
| `insert(i, x)` | Chèn `x` vào trước vị trí `i` | Có |
| `remove(x)` | Xoá lần xuất hiện **đầu tiên** của giá trị `x` | Có |
| `pop()` / `pop(i)` | Xoá và **trả về** phần tử cuối / ở chỉ số `i` | Có |
| `sort()` / `reverse()` | Sắp xếp / đảo ngược, trả về `None` | Có |
| `sorted(ds)`, `ds[a:b]`, `ds + ds2`, `ds * k` | Tạo **list mới** | Không |
| `len`, `min`, `max`, `sum`, `in`, `count`, `index` | Đọc thông tin | Không |

**Khả biến (mutable).** `b = a` không sao chép: `a` và `b` là hai tên của **cùng một** list
(alias), sửa qua tên này thì tên kia cũng thấy. Bản sao độc lập: `a[:]`, `list(a)`, `a.copy()`.
List truyền vào hàm cũng là cùng một list.

**Lỗi hay gặp.** Chỉ số vượt phạm vi → `IndexError`; `remove` giá trị không có → `ValueError`;
`ds = ds.sort()` làm `ds` thành `None`.

**Tuple** là dãy có thứ tự nhưng **bất biến**, viết trong `( )`: gán `t[0] = ...` gây `TypeError`.
Tuple một phần tử phải có dấu phẩy `(5,)`. Dùng cho dữ liệu cố định (toạ độ, màu RGB) và để hàm
trả về nhiều giá trị: `return a, b`. Mở gói: `x, y = (3, 4)`; hoán đổi: `a, b = b, a`.

**List comprehension**: `[biểu_thức for biến in dãy if điều_kiện]` tạo list mới, tương đương một
vòng `for` có `append`.

```python
a = [4, 9, 2]
a.insert(1, 5)        # [4, 5, 9, 2]
print(a[-1], a[1:3])  # 2 [5, 9]
print([x * x for x in a if x % 2 == 0])   # [16, 4]
```
''',
    examples=[
        dict(title="Truy vết một chuỗi thao tác trên list", md=r'''
**Đề:** đoạn code sau in ra gì?

```python
a = [4, 9, 2]
a.append(7)
a.insert(1, 5)
x = a.pop()
a.remove(9)
print(a, x)
```

**Cách làm:** viết lại list sau **từng** dòng, đừng nhẩm một lèo.

| Sau lệnh | `a` | Ghi chú |
|---|---|---|
| `a.append(7)` | `[4, 9, 2, 7]` | thêm vào cuối |
| `a.insert(1, 5)` | `[4, 5, 9, 2, 7]` | chèn vào **trước** vị trí 1 |
| `x = a.pop()` | `[4, 5, 9, 2]` | xoá phần tử cuối và trả về nó: `x = 7` |
| `a.remove(9)` | `[4, 5, 2]` | xoá theo **giá trị**, không theo chỉ số |

**Đáp án:** `[4, 5, 2] 7`.
'''),
        dict(title="Hai tên, một list: alias và bản sao", md=r'''
**Đề:** đoạn code sau in ra gì?

```python
a = [1, 2]
b = a
c = a[:]
b.append(3)
c[0] = 9
print(a, b, c)
```

**Cách làm:** vẽ xem mỗi tên đang trỏ tới list nào.

1. `b = a`: `b` là **tên thứ hai** của cùng list `[1, 2]`.
2. `c = a[:]`: lát cắt tạo **list mới** `[1, 2]`, độc lập với `a`.
3. `b.append(3)`: sửa list chung → cả `a` và `b` thấy `[1, 2, 3]`.
4. `c[0] = 9`: chỉ sửa bản sao → `c` là `[9, 2]`.

**Đáp án:** `[1, 2, 3] [1, 2, 3] [9, 2]`.
'''),
        dict(title="Đọc list comprehension bằng cách dịch sang vòng lặp", md=r'''
**Đề:** `kq = [x * x for x in range(1, 8) if x % 3 != 0]`. `kq` bằng gì?

**Cách làm:** dịch sang vòng lặp quen thuộc rồi truy vết.

```python
kq = []
for x in range(1, 8):        # x = 1, 2, ..., 7
    if x % 3 != 0:           # bỏ 3 và 6
        kq.append(x * x)
```

| `x` | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| giữ lại? | có | có | không | có | có | không | có |
| `x * x` | 1 | 4 | | 16 | 25 | | 49 |

**Đáp án:** `[1, 4, 16, 25, 49]`.
'''),
    ],
    questions=[
        # ---------------- Mức 1: cơ bản ----------------
        dict(id="bk-list-001", topic="list", type="concept", level=1,
             q="Theo slide, phát biểu nào mô tả đúng **list** trong Python?",
             options=["Tập hợp có thứ tự, viết trong `[ ]`, phần tử được đánh chỉ số từ 0",
                      "Tập hợp không có thứ tự, viết trong `{ }`, không chứa phần tử trùng",
                      "Dãy các cặp key: value, truy cập phần tử bằng key",
                      "Tập hợp có thứ tự, viết trong `( )`, không sửa được sau khi tạo"], answer=0,
             explain=r'''List có thứ tự, bao bởi `[ ]`, chỉ số bắt đầu từ 0. Phương án thứ hai mô tả set, thứ ba mô tả dict, thứ tư mô tả tuple.'''),
        dict(id="bk-list-002", topic="list", type="concept", level=1,
             q="List `ds` có `n` phần tử. Chỉ số của phần tử **đầu tiên** và **cuối cùng** lần lượt là gì?",
             options=["`0` và `n - 1`", "`1` và `n`", "`0` và `n`", "`1` và `n - 1`"], answer=0,
             check=r'''
ds = ["a", "b", "c", "d"]
n = len(ds)
if ds[0] == "a" and ds[n - 1] == "d":
    print("`0` và `n - 1`")
''',
             explain=r'''Chỉ số bắt đầu từ 0 nên phần tử cuối có chỉ số `n - 1` (cũng viết được là `-1`). Dùng chỉ số `n` sẽ gây `IndexError`.'''),
        dict(id="bk-list-003", topic="list", type="concept", level=1,
             q="Phương thức nào thêm **một** phần tử vào **cuối** list?",
             options=["`append`", "`insert`", "`extend`", "`add`"], answer=0,
             explain=r'''`append(x)` thêm `x` vào cuối. `insert(i, x)` chèn vào vị trí `i`, `extend(ds2)` thêm **nhiều** phần tử của `ds2`, còn `add` là phương thức của set, list không có.'''),
        dict(id="bk-list-004", topic="list", type="concept", level=1,
             q="Slide nói list là **mutable**. Điều đó có nghĩa là gì?",
             options=["Có thể thay đổi nội dung list sau khi đã tạo (gán, thêm, xoá phần tử)",
                      "List chỉ được chứa các phần tử cùng một kiểu",
                      "List tự động sắp xếp lại mỗi khi thêm phần tử mới",
                      "List không thể chứa hai phần tử bằng nhau"], answer=0,
             explain=r'''Mutable là "thay đổi được": gán `ds[0] = 5`, `append`, `remove`... đều sửa chính list đó. List vẫn chứa được phần tử khác kiểu và phần tử trùng, và không tự sắp xếp.'''),
        dict(id="bk-list-005", topic="list", type="concept", level=1,
             q="Bạn cần lưu ba giá trị màu RGB của logo trường, ví dụ `(255, 200, 0)`, và không muốn chúng bị sửa nhầm. Theo slide, nên dùng cấu trúc nào?",
             options=["Tuple", "List", "Dictionary", "Set"], answer=0,
             explain=r'''Slide dùng đúng ví dụ `rgb = (255, 200, 0)`: dữ liệu kích thước cố định, không muốn bị sửa thì dùng tuple. Set còn làm mất thứ tự và gộp các giá trị trùng.'''),
        dict(id="bk-list-006", topic="list", type="concept", level=1,
             q="Khuôn nào đúng cú pháp **list comprehension** có điều kiện lọc?",
             options=["`[biểu_thức for biến in dãy if điều_kiện]`",
                      "`[for biến in dãy: biểu_thức if điều_kiện]`",
                      "`[if điều_kiện for biến in dãy biểu_thức]`",
                      "`[biểu_thức if điều_kiện in dãy for biến]`"], answer=0,
             check=r'''
kq = [x * 10 for x in [1, 2, 3] if x != 2]
if kq == [10, 30]:
    print("`[biểu_thức for biến in dãy if điều_kiện]`")
''',
             explain=r'''Biểu thức đứng đầu, rồi tới `for ... in ...`, điều kiện lọc `if` đứng cuối. Ví dụ `[x * 10 for x in [1, 2, 3] if x != 2]` cho `[10, 30]`.'''),
        dict(id="bk-list-007", topic="list", type="concept", level=1,
             q="Cách viết nào tạo ra một **list rỗng**?",
             options=["`[]`", "`{}`", "`()`", "`set()`"], answer=0,
             check=r'''
if type([]) is list and type({}) is dict and type(()) is tuple:
    print("`[]`")
''',
             explain=r'''`[]` (hoặc `list()`) là list rỗng. `{}` là **dict** rỗng, `()` là tuple rỗng, `set()` là set rỗng.'''),
        dict(id="bk-list-008", topic="list", type="concept", level=1,
             q="Với `ds = [10, 20, 30]`, biểu thức `20 in ds` kiểm tra điều gì?",
             options=["List `ds` có phần tử nào bằng `20` hay không",
                      "Chỉ số `20` có hợp lệ trong `ds` hay không",
                      "Phần tử ở chỉ số 1 có bằng `20` hay không",
                      "List `ds` có đúng 20 phần tử hay không"], answer=0,
             check=r'''
ds = [10, 20, 30]
if (20 in ds) and not (1 in ds):
    print("List `ds` có phần tử nào bằng `20` hay không")
''',
             explain=r'''Toán tử thành viên `in` duyệt các **giá trị** của list. `1 in ds` là `False` dù chỉ số 1 tồn tại, vì không có phần tử nào bằng 1.'''),
        dict(id="bk-list-009", topic="list", type="concept", level=1,
             q="Theo các ví dụ đời thực trong slide, dữ liệu nào phù hợp nhất để lưu bằng **list**?",
             options=["Playlist bài hát, cần thêm, xoá và đổi thứ tự các bài",
                      "Toạ độ GPS (vĩ độ, kinh độ) của một địa điểm",
                      "Danh bạ cần tra số điện thoại theo tên",
                      "Ngày sinh (ngày, tháng, năm) của một người, không bao giờ đổi"], answer=0,
             explain=r'''Slide ví list như playlist hay hàng đợi công việc: có thứ tự, kích thước thay đổi. Toạ độ và ngày sinh là gói cố định (tuple), danh bạ tra theo tên là dict.'''),
        dict(id="bk-list-010", topic="list", type="concept", level=1,
             q="Hàm dựng sẵn nào trả về **số phần tử** của list `ds`?",
             options=["`len(ds)`", "`ds.count()`", "`ds.size()`", "`sum(ds)`"], answer=0,
             check=r'''
ds = [7, 7, 9]
if len(ds) == 3:
    print("`len(ds)`")
''',
             explain=r'''`len(ds)` là số phần tử. `ds.count(x)` đếm số lần **giá trị `x`** xuất hiện (bắt buộc có đối số), list không có `size()`, còn `sum` là tổng các phần tử.'''),
        dict(id="bk-list-011", topic="list", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [5, 10, 15, 20]
print(a[2], a[-2])
''',
             options=["15 15", "10 15", "15 10", "10 20"], answer=0, verify="stdout",
             explain=r'''`a[2]` là phần tử thứ ba (chỉ số bắt đầu từ 0): `15`. `a[-2]` là phần tử thứ hai tính từ cuối: cũng là `15`. Ra `10` là do đếm chỉ số từ 1.'''),
        dict(id="bk-list-012", topic="list", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [1, 2, 3]
a[0] = 9
print(a)
''',
             options=["[9, 2, 3]", "[1, 2, 3]", "[9, 1, 2, 3]", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''List là mutable nên gán `a[0] = 9` **thay** phần tử đầu, không chèn thêm. Lỗi `TypeError` chỉ xảy ra nếu `a` là tuple.'''),
        dict(id="bk-list-013", topic="list", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
ds = ["x", "y"]
ds.append("z")
print(len(ds), ds[-1])
''',
             options=["3 z", "2 y", "3 y", "2 z"], answer=0, verify="stdout",
             explain=r'''Sau `append`, list có 3 phần tử và `"z"` nằm ở cuối, nên `ds[-1]` là `z`.'''),
        dict(id="bk-list-014", topic="list", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
print([0] * 3, [1, 2] + [3])
''',
             options=["[0, 0, 0] [1, 2, 3]", "[0] [1, 2, 3]", "[0, 0, 0] [1, 2, [3]]", "Lỗi TypeError"],
             answer=0, verify="stdout",
             explain=r'''List nhân số nguyên là lặp list: `[0, 0, 0]`. List cộng list là nối hai list thành một list phẳng: `[1, 2, 3]`.'''),
        dict(id="bk-list-015", topic="list", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
t = (2, 4, 6)
print(t[-1] + t[0], len(t))
''',
             options=["8 3", "6 3", "10 3", "8 2"], answer=0, verify="stdout",
             explain=r'''Tuple cũng truy cập bằng chỉ số như list: `t[-1]` là `6`, `t[0]` là `2`, tổng `8`; tuple có 3 phần tử.'''),
        dict(id="bk-list-016", topic="list", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
print([x * 2 for x in [1, 2, 3]])
''',
             options=["[2, 4, 6]", "[1, 2, 3, 1, 2, 3]", "[1, 2, 3]", "12"], answer=0, verify="stdout",
             explain=r'''Comprehension áp dụng `x * 2` cho **từng phần tử**. `[1, 2, 3, 1, 2, 3]` là kết quả của `[1, 2, 3] * 2` (nhân cả list), khác hẳn.'''),
        dict(id="bk-list-017", topic="list", type="fill", level=1,
             q="Cần điền gì vào `___` để chương trình in ra `[4, 8, 12]`?",
             code=r'''
ds = [4, 8]
___
print(ds)
''',
             options=["ds.append(12)", "ds.add(12)", "ds = ds.append(12)", "ds.insert(12)"], answer=0,
             check=r'''
ds = [4, 8]
ds.append(12)
if ds == [4, 8, 12]:
    print("ds.append(12)")
''',
             explain=r'''`append` thêm vào cuối và sửa tại chỗ. `ds = ds.append(12)` làm `ds` thành `None` vì `append` trả về `None`; list không có `add`; `insert` cần hai đối số (vị trí, giá trị).'''),
        # ---------------- Mức 2: vận dụng ----------------
        dict(id="bk-list-018", topic="list", type="concept", level=2,
             q="Nhóm nào gồm **toàn** các thao tác sửa list **tại chỗ** (không tạo list mới)?",
             options=["`append`, `sort`, `reverse`",
                      "`sorted`, `append`, `len`",
                      "`ds + [1]`, `sorted(ds)`, `ds[1:3]`",
                      "`len`, `max`, `count`"], answer=0,
             check=r'''
ds = [3, 1, 2]
r1 = ds.append(0)
r2 = ds.sort()
r3 = ds.reverse()
if (r1, r2, r3) == (None, None, None) and ds == [3, 2, 1, 0]:
    print("`append`, `sort`, `reverse`")
''',
             explain=r'''`append`, `sort`, `reverse` sửa chính list và trả về `None`. `sorted`, phép `+` và lát cắt tạo list mới; `len`, `max`, `count` chỉ đọc thông tin.'''),
        dict(id="bk-list-019", topic="list", type="concept", level=2,
             q="Điểm khác nhau giữa `ds.remove(x)` và `ds.pop(i)` là gì?",
             options=["`remove` xoá theo **giá trị**, còn `pop` xoá theo **chỉ số** và trả về phần tử đã xoá",
                      "`remove` xoá theo chỉ số, còn `pop` xoá theo giá trị",
                      "`remove` xoá mọi lần xuất hiện của `x`, còn `pop` chỉ xoá một lần",
                      "`remove` tạo list mới, còn `pop` sửa list tại chỗ"], answer=0,
             check=r'''
ds = [5, 7, 5]
r = ds.remove(5)
p = ds.pop(0)
if r is None and p == 7 and ds == [5]:
    print("`remove` xoá theo **giá trị**, còn `pop` xoá theo **chỉ số** và trả về phần tử đã xoá")
''',
             explain=r'''`remove(5)` xoá lần xuất hiện **đầu tiên** của giá trị 5 và trả về `None`. `pop(0)` xoá phần tử ở chỉ số 0 và trả về nó. Cả hai đều sửa tại chỗ.'''),
        dict(id="bk-list-020", topic="list", type="concept", level=2,
             q="Sau lệnh `b = a` với `a` là một list, phát biểu nào đúng?",
             options=["`a` và `b` là hai tên cùng trỏ tới **một** list; sửa qua `b` thì `a` cũng thấy",
                      "`b` là một bản sao độc lập của `a`; sửa `b` không ảnh hưởng `a`",
                      "`b` chỉ sao chép phần tử đầu tiên của `a`",
                      "Python báo lỗi vì không được gán list cho một biến khác"], answer=0,
             check=r'''
a = [1]
b = a
b.append(2)
if a == [1, 2] and a is b:
    print("`a` và `b` là hai tên cùng trỏ tới **một** list; sửa qua `b` thì `a` cũng thấy")
''',
             explain=r'''Phép gán chỉ gắn thêm một tên cho cùng đối tượng (alias), không sao chép. Muốn bản sao độc lập phải dùng `a[:]`, `list(a)` hoặc `a.copy()`.'''),
        dict(id="bk-list-021", topic="list", type="concept", level=2,
             q="Cách nào **không** tạo ra một bản sao độc lập của list `a`?",
             options=["`b = a`", "`b = a[:]`", "`b = list(a)`", "`b = a.copy()`"], answer=0,
             check=r'''
a = [1, 2]
if a[:] is not a and list(a) is not a and a.copy() is not a:
    print("`b = a`")
''',
             explain=r'''Ba cách sau đều tạo list mới có cùng phần tử. Riêng `b = a` chỉ thêm tên `b` cho chính list `a`.'''),
        dict(id="bk-list-022", topic="list", type="concept", level=2,
             q="Theo slide, vì sao tuple thường được dùng làm giá trị trả về của hàm?",
             options=["Vì hàm có thể trả về nhiều giá trị cùng lúc dưới dạng một tuple, bên gọi mở gói ra từng biến",
                      "Vì Python chỉ cho phép hàm trả về giá trị kiểu tuple",
                      "Vì tuple được tự động sắp xếp trước khi trả về",
                      "Vì hàm trả về tuple luôn chạy nhanh gấp đôi hàm trả về list"], answer=0,
             explain=r'''Slide dùng ví dụ `stats(xs)` trả về `(total, avg)` rồi viết `s, a = stats(...)`. Hàm trả về được mọi kiểu; tuple chỉ là cách tự nhiên để gói nhiều giá trị.'''),
        dict(id="bk-list-023", topic="list", type="concept", level=2,
             q="Phát biểu nào **sai** về list?",
             options=["Mọi phần tử trong một list bắt buộc phải cùng kiểu dữ liệu",
                      "Một list có thể chứa list khác làm phần tử",
                      "List có thể chứa các phần tử trùng nhau",
                      "Phần tử của list có thể được thay bằng phép gán theo chỉ số"], answer=0,
             check=r'''
mixed = [1, "two", 3.0, [4]]
mixed[0] = 1
if len(mixed) == 4 and [5, 5].count(5) == 2:
    print("Mọi phần tử trong một list bắt buộc phải cùng kiểu dữ liệu")
''',
             explain=r'''Slide ghi rõ list có thể trộn kiểu như `[1, "two", 3.0]` (chỉ là **nên** đồng nhất). Ba phát biểu còn lại đều đúng.'''),
        dict(id="bk-list-024", topic="list", type="concept", level=2,
             q="So sánh `a.extend(b)` với `c = a + b` (`a`, `b` đều là list). Phát biểu nào đúng?",
             options=["`extend` sửa chính list `a`; còn `a + b` tạo list mới và để nguyên `a`",
                      "Hai cách giống hệt nhau: đều sửa `a` rồi gán kết quả cho `c`",
                      "`extend` tạo list mới; còn `a + b` sửa `a` tại chỗ",
                      "`extend` thêm cả list `b` thành **một** phần tử ở cuối `a`"], answer=0,
             check=r'''
a, b = [1], [2, 3]
c = a + b
ok1 = a == [1] and c == [1, 2, 3]
r = a.extend(b)
if ok1 and r is None and a == [1, 2, 3]:
    print("`extend` sửa chính list `a`; còn `a + b` tạo list mới và để nguyên `a`")
''',
             explain=r'''`extend` thêm **từng phần tử** của `b` vào cuối `a` và trả về `None`. Phép `+` không động vào `a`. Thêm cả `b` thành một phần tử là việc của `append(b)`.'''),
        dict(id="bk-list-025", topic="list", type="concept", level=2,
             q="Trong vòng lặp `for i, ten in enumerate(ds):`, mỗi lượt lặp `enumerate` cung cấp gì?",
             options=["Một tuple `(chỉ số, phần tử)`, được mở gói vào `i` và `ten`",
                      "Chỉ có chỉ số, còn `ten` luôn là `None`",
                      "Một list chứa toàn bộ phần tử của `ds`",
                      "Một dict ánh xạ phần tử sang chỉ số"], answer=0,
             check=r'''
if list(enumerate(["An", "Bình"]))[1] == (1, "Bình"):
    print("Một tuple `(chỉ số, phần tử)`, được mở gói vào `i` và `ten`")
''',
             explain=r'''`enumerate` sinh lần lượt các tuple `(0, ds[0])`, `(1, ds[1])`, ...; `for i, ten in ...` mở gói mỗi tuple thành hai biến.'''),
        dict(id="bk-list-026", topic="list", type="concept", level=2,
             q="Theo slide, đâu là một **lỗi thường gặp** khi dùng list, tuple và dictionary?",
             options=["Dùng list trong khi bài toán cần tra cứu theo từ khoá (nên dùng dict)",
                      "Dùng tuple để lưu toạ độ cố định của một thành phố",
                      "Dùng list để lưu danh sách điểm có thể thêm bớt",
                      "Dùng dict để lưu hồ sơ sinh viên có gắn nhãn từng trường"], answer=0,
             explain=r'''Slide liệt kê ba lỗi: nhầm mutable với immutable, dùng list khi cần tra cứu theo từ khoá, và lẫn lộn `( )` với `[ ]`. Ba phương án còn lại là cách dùng đúng.'''),
        dict(id="bk-list-027", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [8, 3, 5]
a.sort()
print(a[0], a[-1])
''',
             options=["3 8", "8 5", "8 3", "3 5"], answer=0, verify="stdout",
             explain=r'''`sort()` sắp xếp tăng dần **tại chỗ**: `a` thành `[3, 5, 8]`. Phần tử đầu `3`, cuối `8`. Ra `8 5` là quên rằng `a` đã bị đổi.'''),
        dict(id="bk-list-028", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [1, 2, 3, 4, 5]
print(a[1:-1], a[:2] + a[3:])
''',
             options=["[2, 3, 4] [1, 2, 4, 5]", "[2, 3, 4, 5] [1, 2, 4, 5]",
                      "[2, 3, 4] [1, 2, 3, 4, 5]", "[1, 2, 3, 4] [1, 2, 4, 5]"], answer=0, verify="stdout",
             explain=r'''`a[1:-1]` lấy từ chỉ số 1 tới **trước** phần tử cuối: `[2, 3, 4]`. `a[:2]` là `[1, 2]`, `a[3:]` là `[4, 5]`; nối lại thì phần tử ở chỉ số 2 (số `3`) bị bỏ qua.'''),
        dict(id="bk-list-029", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [4, 7, 4, 1]
a.remove(4)
print(a, a.index(4))
''',
             options=["[7, 4, 1] 1", "[4, 7, 1] 0", "[7, 4, 1] 2", "[4, 7, 4] 0"], answer=0, verify="stdout",
             explain=r'''`remove(4)` chỉ xoá lần xuất hiện **đầu tiên** của giá trị 4, còn lại `[7, 4, 1]`. Số 4 còn lại nằm ở chỉ số `1` (đếm từ 0).'''),
        dict(id="bk-list-030", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [10, 20, 30]
x = a.pop(1)
print(x, a)
''',
             options=["20 [10, 30]", "10 [20, 30]", "30 [10, 20]", "1 [10, 30]"], answer=0, verify="stdout",
             explain=r'''`pop(1)` xoá phần tử ở **chỉ số** 1 (là `20`) và trả về chính phần tử đó.'''),
        dict(id="bk-list-031", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
diem = (8, 6, 9)
cao, thap = max(diem), min(diem)
print(cao - thap, diem.index(cao))
''',
             options=["3 2", "3 3", "1 2", "3 9"], answer=0, verify="stdout",
             explain=r'''Vế phải tạo tuple `(9, 6)` rồi mở gói: `cao = 9`, `thap = 6`, hiệu là `3`. Giá trị `9` nằm ở chỉ số `2` của tuple.'''),
        dict(id="bk-list-032", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
nums = [5, 2, 8, 1]
print(sorted(nums)[-2], nums[-2])
''',
             options=["5 8", "8 8", "5 5", "2 8"], answer=0, verify="stdout",
             explain=r'''`sorted(nums)` là list mới `[1, 2, 5, 8]`, phần tử áp cuối là `5`. `nums` không bị đổi nên `nums[-2]` vẫn là `8`.'''),
        dict(id="bk-list-033", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
print([c for c in "banana" if c != "a"])
''',
             options=["['b', 'n', 'n']", "['b', 'n']", "bnn", "['a', 'a', 'a']"], answer=0, verify="stdout",
             explain=r'''Chuỗi là dãy ký tự nên comprehension duyệt từng ký tự và giữ lại những ký tự khác `"a"`. Kết quả là **list** (không phải chuỗi) và giữ cả hai chữ `n`.'''),
        dict(id="bk-list-034", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
diem = [6, 9, 7]
diem.insert(0, 10)
diem.reverse()
print(diem)
''',
             options=["[7, 9, 6, 10]", "[10, 7, 9, 6]", "[6, 10, 9, 7]", "[10, 9, 7, 6]"], answer=0, verify="stdout",
             explain=r'''`insert(0, 10)` chèn vào đầu: `[10, 6, 9, 7]`. `reverse()` đảo thứ tự (không sắp xếp): `[7, 9, 6, 10]`. `[10, 9, 7, 6]` là kết quả nếu nhầm `reverse` với sắp xếp giảm dần.'''),
        dict(id="bk-list-035", topic="list", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
ds = [[1, 2], [3, 4, 5]]
print(len(ds), len(ds[1]), ds[1][-1])
''',
             options=["2 3 5", "5 3 5", "2 2 4", "5 2 5"], answer=0, verify="stdout",
             explain=r'''List ngoài có 2 phần tử (hai list con). `ds[1]` là `[3, 4, 5]` có 3 phần tử, phần tử cuối là `5`. Ra `5` ở chỗ đầu là đếm nhầm tất cả số bên trong.'''),
        dict(id="bk-list-036", topic="list", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
a = []
print(a[-1])
''',
             options=["Lỗi IndexError", "In ra: None", "In ra: []", "Lỗi ValueError"], answer=0,
             verify="error:IndexError",
             explain=r'''List rỗng không có phần tử nào, kể cả "phần tử cuối", nên mọi chỉ số đều vượt phạm vi và gây `IndexError`. Python không tự trả về `None`.'''),
        # ---------------- Mức 3: nâng cao ----------------
        dict(id="bk-list-037", topic="list", type="concept", level=3,
             q="Cho `a = [[1, 2], [3, 4]]` và `b = a[:]`. Phát biểu nào đúng?",
             options=["`b` là list mới, nhưng hai list con bên trong vẫn được `a` và `b` dùng chung",
                      "`b` là bản sao hoàn toàn độc lập, kể cả các list con bên trong",
                      "`b` và `a` là cùng một list, giống hệt khi viết `b = a`",
                      "`b` chỉ chứa list con đầu tiên `[1, 2]`"], answer=0,
             check=r'''
a = [[1, 2], [3, 4]]
b = a[:]
if b is not a and b[0] is a[0] and len(b) == 2:
    print("`b` là list mới, nhưng hai list con bên trong vẫn được `a` và `b` dùng chung")
''',
             explain=r'''Slide nhấn mạnh: slicing **chỉ sao chép cấp trên cùng**. `b` là list mới, nhưng `b[0]` và `a[0]` vẫn là cùng một list con, nên `b[0].append(9)` thì `a` cũng thấy.'''),
        dict(id="bk-list-038", topic="list", type="concept", level=3,
             q="Một hàm nhận list `ds` làm tham số. Phát biểu nào đúng?",
             options=["Gọi `ds.append(x)` trong hàm thì list bên ngoài thay đổi; còn gán `ds = [...]` trong hàm thì list bên ngoài giữ nguyên",
                      "Mọi thay đổi với `ds` trong hàm đều không ảnh hưởng tới list bên ngoài",
                      "Gán `ds = [...]` trong hàm sẽ thay luôn list bên ngoài bằng list mới",
                      "Python tự sao chép list trước khi truyền vào hàm nên hàm không sửa được list bên ngoài"], answer=0,
             check=r'''
def sua(ds):
    ds.append(1)

def gan(ds):
    ds = [9]

x = []
sua(x)
gan(x)
if x == [1]:
    print("Gọi `ds.append(x)` trong hàm thì list bên ngoài thay đổi; còn gán `ds = [...]` trong hàm thì list bên ngoài giữ nguyên")
''',
             explain=r'''Tham số `ds` là thêm một tên cho cùng list. Phương thức sửa tại chỗ tác động lên list chung; còn phép gán chỉ cho tên **cục bộ** `ds` trỏ sang list khác, không đụng tới list bên ngoài.'''),
        dict(id="bk-list-039", topic="list", type="concept", level=3,
             q="Với `ds` là list số, sau lệnh `kq = [x for x in ds if x > 0]`, phát biểu nào đúng?",
             options=["`kq` là list mới chứa các số dương của `ds`; `ds` giữ nguyên",
                      "`ds` bị xoá các số không dương, và `kq` trỏ tới chính `ds`",
                      "`kq` là một số: số lượng phần tử dương trong `ds`",
                      "`kq` là `True` nếu mọi phần tử của `ds` đều dương"], answer=0,
             check=r'''
ds = [3, -1, 0, 5]
kq = [x for x in ds if x > 0]
if kq == [3, 5] and ds == [3, -1, 0, 5] and kq is not ds:
    print("`kq` là list mới chứa các số dương của `ds`; `ds` giữ nguyên")
''',
             explain=r'''List comprehension luôn tạo **list mới**, không sửa dãy đang duyệt. Muốn đếm thì dùng `len(kq)`.'''),
        dict(id="bk-list-040", topic="list", type="concept", level=3,
             q="Phát biểu nào **sai** về `sorted(...)` và `sort()`?",
             options=["`sorted(...)` chỉ dùng được với list; gọi trên tuple hay chuỗi sẽ báo lỗi",
                      "`sorted(...)` luôn trả về một list mới",
                      "`ds.sort()` chỉ có ở list và trả về `None`",
                      "Gọi `sorted(ds)` không làm thay đổi `ds`"], answer=0,
             check=r'''
if sorted((3, 1, 2)) == [1, 2, 3] and sorted("cba") == ["a", "b", "c"]:
    print("`sorted(...)` chỉ dùng được với list; gọi trên tuple hay chuỗi sẽ báo lỗi")
''',
             explain=r'''`sorted` nhận mọi dãy (list, tuple, chuỗi...) và luôn trả về **list** mới: `sorted("cba")` là `['a', 'b', 'c']`. Ba phát biểu còn lại đều đúng.'''),
        dict(id="bk-list-041", topic="list", type="concept", level=3,
             q="List `ds` có `n` phần tử và `1 <= k <= n`. Phần tử `ds[-k]` luôn chính là phần tử nào?",
             options=["`ds[n - k]`", "`ds[k - 1]`", "`ds[n - k - 1]`", "`ds[k]`"], answer=0,
             check=r'''
ds = [10, 11, 12, 13, 14, 15, 16]
n = len(ds)
ks = range(1, n + 1)
if all(ds[-k] == ds[n - k] for k in ks) and not all(ds[-k] == ds[k - 1] for k in ks):
    print("`ds[n - k]`")
''',
             explain=r'''Chỉ số âm được đổi thành `n + (-k)`, tức `n - k`. Ví dụ `ds[-1]` là `ds[n - 1]`, phần tử cuối.'''),
        dict(id="bk-list-042", topic="list", type="concept", level=3,
             q="Thao tác nào dùng được với list nhưng **không** dùng được với tuple `x`?",
             options=["`x.sort()`", "`len(x)`", "`x[1:3]`", "`x.count(2)`"], answer=0,
             check=r'''
t = (3, 1, 2)
try:
    t.sort()
    co_sort = True
except AttributeError:
    co_sort = False
if not co_sort and len(t) == 3 and t[1:3] == (1, 2) and t.count(2) == 1:
    print("`x.sort()`")
''',
             explain=r'''Tuple bất biến nên không có các phương thức sửa tại chỗ như `sort`, `append`, `remove`. Các thao tác chỉ đọc (`len`, lát cắt, `count`, `index`) vẫn dùng được; lát cắt của tuple trả về tuple mới.'''),
        dict(id="bk-list-043", topic="list", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [3, 1, 2]
b = sorted(a)
b.append(0)
print(a, b)
''',
             options=["[3, 1, 2] [1, 2, 3, 0]", "[1, 2, 3, 0] [1, 2, 3, 0]",
                      "[3, 1, 2] [0, 1, 2, 3]", "[1, 2, 3] [1, 2, 3, 0]"], answer=0, verify="stdout",
             explain=r'''`sorted(a)` tạo list mới nên `b` độc lập với `a`; `a` giữ nguyên thứ tự cũ. `append(0)` chỉ thêm vào cuối `b`, không sắp xếp lại.'''),
        dict(id="bk-list-044", topic="list", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def f(ds):
    ds.append(len(ds))
    return ds

a = [7]
b = f(a)
b.append(9)
print(a)
''',
             options=["[7, 1, 9]", "[7]", "[7, 1]", "[7, 9]"], answer=0, verify="stdout",
             explain=r'''Hàm sửa chính list `a` (thêm `len([7])` là `1`) rồi trả về **cùng list đó**, nên `b` là một tên khác của `a`. `b.append(9)` cũng sửa `a`.'''),
        dict(id="bk-list-045", topic="list", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [[0] * 2] * 2
a[0][0] = 5
print(a)
''',
             options=["[[5, 0], [5, 0]]", "[[5, 0], [0, 0]]", "[[5, 0, 0, 0]]", "[5, 0, 0, 0]"], answer=0, verify="stdout",
             explain=r'''`[[0] * 2] * 2` lặp **tham chiếu** tới cùng một list con `[0, 0]`, giống như alias. Sửa `a[0][0]` thì `a[1]` (cùng list con) cũng đổi. Muốn hai list con độc lập phải tạo từng cái, ví dụ `[[0] * 2 for i in range(2)]`.'''),
        dict(id="bk-list-046", topic="list", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = [1, 2, 3]
y = x[:]
y[0] = 9
z = x
z[1] = 8
print(x)
''',
             options=["[1, 8, 3]", "[9, 8, 3]", "[1, 2, 3]", "[9, 2, 3]"], answer=0, verify="stdout",
             explain=r'''`y` là bản sao nên sửa `y` không đụng `x`. `z = x` là alias nên `z[1] = 8` sửa chính `x`.'''),
        dict(id="bk-list-047", topic="list", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [1, 2]
b = a
a = a + [3]
print(a, b)
''',
             options=["[1, 2, 3] [1, 2]", "[1, 2, 3] [1, 2, 3]", "[1, 2] [1, 2]", "[1, 2] [1, 2, 3]"],
             answer=0, verify="stdout",
             explain=r'''`a + [3]` tạo **list mới**, rồi phép gán cho tên `a` trỏ sang list mới đó. `b` vẫn trỏ list cũ `[1, 2]`. So với `a.append(3)` thì khác: `append` sửa list chung nên `b` sẽ thấy.'''),
        dict(id="bk-list-048", topic="list", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
pairs = [(2, "b"), (1, "c"), (2, "a")]
print(sorted(pairs)[0], max(pairs))
''',
             options=["(1, 'c') (2, 'b')", "(1, 'c') (2, 'a')", "(2, 'a') (2, 'b')", "Lỗi TypeError"],
             answer=0, verify="stdout",
             explain=r'''Tuple được so từng phần tử từ trái sang phải: so số trước, bằng nhau mới so chữ. Nhỏ nhất là `(1, 'c')`; giữa `(2, 'a')` và `(2, 'b')` thì `'b'` lớn hơn nên `max` là `(2, 'b')`.'''),
        dict(id="bk-list-049", topic="list", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [1, 2, 3]
b = [1, 2, 3]
print(a == b, a is b)
''',
             options=["True False", "True True", "False False", "False True"], answer=0, verify="stdout",
             explain=r'''`==` so **nội dung**: hai list có cùng phần tử nên `True`. `is` hỏi có phải **cùng một đối tượng** không: đây là hai list được tạo riêng nên `False`.'''),
        dict(id="bk-list-050", topic="list", type="bug", level=3,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
ds = [2, 4]
tong = ds.append(6)
print(tong + 1)
''',
             options=["Lỗi TypeError", "In ra: 7", "In ra: 3", "In ra: [2, 4, 6, 1]"], answer=0,
             verify="error:TypeError",
             explain=r'''`append` sửa list tại chỗ và trả về `None`, nên `tong` là `None`. `None + 1` gây `TypeError`.'''),
        dict(id="bk-list-051", topic="list", type="bug", level=3,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
t = (1, 2)
t.append(3)
print(t)
''',
             options=["Lỗi AttributeError", "Lỗi TypeError", "In ra: (1, 2, 3)", "In ra: (1, 2)"], answer=0,
             verify="error:AttributeError",
             explain=r'''Tuple bất biến nên **không có** phương thức `append`; gọi phương thức không tồn tại gây `AttributeError`. `TypeError` là lỗi khi gán theo chỉ số như `t[0] = 3`.'''),
        dict(id="bk-list-052", topic="list", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
ds = [3, 8, 1, 6]
lon = [x for x in ds if x > ds[0]]
ds.sort()
print(lon, ds[0])
''',
             options=["[8, 6] 1", "[6, 8] 1", "[8, 6] 3", "[1, 6, 8] 1"], answer=0, verify="stdout",
             explain=r'''Lúc tạo `lon`, `ds[0]` còn là `3` nên giữ lại `8` và `6` theo đúng thứ tự xuất hiện. `lon` là list riêng nên `ds.sort()` sau đó không làm đổi nó; còn `ds[0]` giờ là `1`.'''),
    ],
    exercises=[
        dict(id="bk-list-e01", topic="list", level=1, mode="function",
             title="Xoay trái một list",
             recap=r'''
Lát cắt `ds[a:b]` lấy các phần tử từ chỉ số `a` đến **trước** `b` và luôn tạo **list mới**; bỏ
trống `a` nghĩa là từ đầu, bỏ trống `b` nghĩa là tới hết. Lát cắt vượt phạm vi không gây lỗi, chỉ
trả về list ngắn hơn hoặc rỗng.

Phép `+` nối hai list thành một list mới. `k % n` đưa một số `k` bất kỳ về khoảng `0` đến `n - 1`.
''',
             example=r'''
Chia một list thành hai nửa (nửa đầu ít hơn nếu số phần tử lẻ):

```python
def chia_doi(ds):
    giua = len(ds) // 2
    return ds[:giua], ds[giua:]     # hai list mới, ds không đổi

print(chia_doi([1, 2, 3, 4, 5]))    # ([1, 2], [3, 4, 5])
print(chia_doi([]))                 # ([], [])
```

Bài dưới đây cũng cắt list thành hai phần rồi ghép lại theo thứ tự khác.
''',
             statement=r'''
**Xoay trái** một list `k` bước là đưa `k` phần tử đầu tiên xuống cuối, giữ nguyên thứ tự của chúng.

Viết hàm `xoay_trai(ds, k)` trả về **list mới** là `ds` sau khi xoay trái `k` bước. `k` là số
nguyên không âm và có thể lớn hơn số phần tử (xoay `n` bước với list `n` phần tử thì về như cũ).
List `ds` truyền vào **không được thay đổi**; list rỗng thì trả về `[]`.

Ví dụ:

```python
print(xoay_trai([1, 2, 3, 4, 5], 2))   # [3, 4, 5, 1, 2]
print(xoay_trai([1, 2, 3], 4))         # [2, 3, 1]
```
''',
             starter=r'''
def xoay_trai(ds, k):
    """Trả về list mới là ds xoay trái k bước.

    Tham số:
        ds (list): list bất kỳ, có thể rỗng. KHÔNG bị thay đổi.
        k (int): số bước, k >= 0.
    Trả về:
        list: list mới sau khi xoay.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def xoay_trai(ds, k):
    """Trả về list mới là ds xoay trái k bước."""
    if len(ds) == 0:
        return []
    k = k % len(ds)            # xoay n bước thì như không xoay
    return ds[k:] + ds[:k]     # phần sau lên đầu, k phần tử đầu xuống cuối
''',
             hints=[r'''Với `k` nhỏ hơn số phần tử: kết quả là phần từ chỉ số `k` trở đi, nối với `k` phần tử đầu, tức `ds[k:] + ds[:k]`.''',
                    r'''Khi `k` lớn hơn hoặc bằng số phần tử, thay `k` bằng `k % len(ds)` trước.''',
                    r'''Xử lý list rỗng riêng để tránh `k % 0` (lỗi `ZeroDivisionError`).'''],
             tests=[dict(call="xoay_trai([1, 2, 3, 4, 5], 2)", expect="[3, 4, 5, 1, 2]"),
                    dict(call="xoay_trai([1, 2, 3], 0)", expect="[1, 2, 3]"),
                    dict(call="xoay_trai([1, 2, 3], 3)", expect="[1, 2, 3]"),
                    dict(call="xoay_trai([1, 2, 3], 4)", expect="[2, 3, 1]"),
                    dict(call="xoay_trai([], 5)", expect="[]"),
                    dict(call='xoay_trai(["a"], 7)', expect="['a']"),
                    dict(setup="a = [1, 2, 3]", call="xoay_trai(a, 1)", after="a", expect="[1, 2, 3]",
                         label="a = [1, 2, 3]\nxoay_trai(a, 1)\n→ kiểm tra: a vẫn nguyên")]),
        dict(id="bk-list-e02", topic="list", level=2, mode="function",
             title="Trộn xen kẽ hai list",
             recap=r'''
Khi cần đi **cùng vị trí** trên hai list, hãy lặp theo chỉ số: `for i in range(n):` rồi dùng `a[i]`
và `b[i]`. Chọn `n = min(len(a), len(b))` để không vượt phạm vi của list ngắn hơn.

Lát cắt `a[n:]` lấy phần còn lại từ chỉ số `n`; nếu `n` đã tới hết list thì kết quả là `[]`, không lỗi.
''',
             example=r'''
Cộng từng cặp phần tử cùng vị trí của hai list có cùng độ dài:

```python
def tong_cap(a, b):
    kq = []
    for i in range(len(a)):
        kq.append(a[i] + b[i])
    return kq

print(tong_cap([1, 2, 3], [10, 20, 30]))   # [11, 22, 33]
```

Bài dưới đây cũng duyệt cùng chỉ số trên hai list, nhưng hai list có thể dài ngắn khác nhau.
''',
             statement=r'''
Viết hàm `xen_ke(a, b)` trả về **list mới** gồm các phần tử của `a` và `b` xếp xen kẽ, bắt đầu bằng
phần tử của `a`: `a[0], b[0], a[1], b[1], ...`. Khi một list đã hết phần tử thì nối nốt phần còn lại
của list kia vào cuối. Hai list `a`, `b` không được thay đổi.

Ví dụ:

```python
print(xen_ke([1, 2, 3], ["x", "y"]))   # [1, 'x', 2, 'y', 3]
print(xen_ke([], [4, 5]))              # [4, 5]
```
''',
             starter=r'''
def xen_ke(a, b):
    """Trả về list mới gồm phần tử của a và b xếp xen kẽ, bắt đầu bằng a.

    Tham số:
        a (list), b (list): hai list bất kỳ, có thể rỗng. KHÔNG bị thay đổi.
    Trả về:
        list: list mới.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def xen_ke(a, b):
    """Trả về list mới gồm phần tử của a và b xếp xen kẽ, bắt đầu bằng a."""
    kq = []
    n = min(len(a), len(b))       # số cặp đủ cả hai bên
    for i in range(n):
        kq.append(a[i])
        kq.append(b[i])
    return kq + a[n:] + b[n:]     # phần thừa của list dài hơn (list kia cho [])
''',
             hints=[r'''Số cặp xen kẽ được là `n = min(len(a), len(b))`. Duyệt `for i in range(n):` và lần lượt `append(a[i])`, `append(b[i])`.''',
                    r'''Sau vòng lặp, phần thừa của `a` là `a[n:]`, của `b` là `b[n:]`; một trong hai sẽ là list rỗng.''',
                    r'''Đừng dùng `a.extend(...)` hay `b.pop(...)` vì chúng sửa list đầu vào. Hãy tích luỹ vào một list mới `kq`.'''],
             tests=[dict(call='xen_ke([1, 2, 3], ["x", "y"])', expect="[1, 'x', 2, 'y', 3]"),
                    dict(call="xen_ke([], [4, 5])", expect="[4, 5]"),
                    dict(call="xen_ke([1], [2, 3, 4])", expect="[1, 2, 3, 4]"),
                    dict(call="xen_ke([], [])", expect="[]"),
                    dict(call='xen_ke(["a", "b"], ["c", "d"])', expect="['a', 'c', 'b', 'd']"),
                    dict(call="xen_ke([7, 8, 9], [])", expect="[7, 8, 9]"),
                    dict(setup="a = [1, 2]\nb = [3]", call="xen_ke(a, b)", after="(a, b)", expect="([1, 2], [3])",
                         label="a = [1, 2]; b = [3]\nxen_ke(a, b)\n→ kiểm tra: a và b vẫn nguyên")]),
        dict(id="bk-list-e03", topic="list", level=3, mode="stdin",
             title="Hàng đợi khám bệnh",
             recap=r'''
List dùng làm **hàng đợi**: `append(x)` xếp vào cuối, `insert(0, x)` chen lên đầu, `pop(0)` lấy
người đầu hàng ra **và trả về** người đó.

`remove(x)` xoá lần xuất hiện **đầu tiên** của giá trị `x`, nhưng gây `ValueError` nếu không có
`x`, nên hãy kiểm tra `x in ds` trước. `pop` trên list rỗng gây `IndexError`. `" ".join(ds)` ghép
list chuỗi thành một dòng.
''',
             example=r'''
Một chồng sách: lệnh `dat <ten>` đặt sách lên trên cùng, lệnh `lay` lấy cuốn trên cùng ra và in tên:

```python
q = int(input())
chong = []
for i in range(q):
    phan = input().split()
    if phan[0] == "dat":
        chong.append(phan[1])     # trên cùng = cuối list
    elif len(chong) == 0:
        print("Rong")
    else:
        print(chong.pop())        # lấy và xoá phần tử cuối
```

Với input `4`, `dat Toan`, `dat Ly`, `lay`, `lay` chương trình in `Ly` rồi `Toan`. Bài dưới đây lấy
người ở **đầu** list thay vì cuối, và có thêm lệnh chen hàng, rời hàng.
''',
             statement=r'''
Phòng khám quản lý hàng đợi bằng một list tên bệnh nhân.

**Input:** dòng 1 là số lệnh `q`. Mỗi dòng trong `q` dòng tiếp theo là một lệnh (tên viết liền,
không dấu):

- `den <ten>`: bệnh nhân xếp vào **cuối** hàng.
- `uutien <ten>`: bệnh nhân được chen lên **đầu** hàng.
- `kham`: in tên người đứng đầu hàng và đưa người đó ra khỏi hàng; hàng rỗng thì in `Khong co ai`.
- `ve <ten>`: bệnh nhân có tên đó rời hàng (nếu có nhiều người trùng tên thì người đứng trước rời);
  không có ai tên đó thì bỏ qua.

**Output:** kết quả của các lệnh `kham` theo thứ tự, mỗi kết quả một dòng. Cuối cùng in một dòng
`Con lai: ` kèm tên những người còn trong hàng theo thứ tự, cách nhau một dấu cách; nếu hàng rỗng
thì in `Con lai: khong ai`.

Ví dụ, với input

```text
7
den An
den Binh
uutien Chi
kham
ve Binh
den Dung
kham
```

chương trình in ra

```text
Chi
An
Con lai: Dung
```

Đọc dữ liệu bằng `input()` **không kèm lời nhắc**.
''',
             starter=r'''
q = int(input())
hang = []                     # hàng đợi: đầu hàng là hang[0]
for i in range(q):
    phan = input().split()    # ví dụ ['den', 'An'] hoặc ['kham']
    lenh = phan[0]
    # Viết code xử lý từng loại lệnh ở đây

# In dòng "Con lai: ..." ở đây
''',
             solution=r'''
q = int(input())
hang = []                     # hàng đợi: đầu hàng là hang[0]
for i in range(q):
    phan = input().split()    # ví dụ ['den', 'An'] hoặc ['kham']
    lenh = phan[0]
    if lenh == "den":
        hang.append(phan[1])
    elif lenh == "uutien":
        hang.insert(0, phan[1])
    elif lenh == "kham":
        if len(hang) == 0:
            print("Khong co ai")
        else:
            print(hang.pop(0))        # lấy và xoá người đầu hàng
    elif lenh == "ve":
        if phan[1] in hang:           # tránh ValueError khi không có người đó
            hang.remove(phan[1])

if len(hang) == 0:
    print("Con lai: khong ai")
else:
    print("Con lai: " + " ".join(hang))
''',
             hints=[r'''Bốn lệnh ứng với bốn thao tác list: `append`, `insert(0, ...)`, `pop(0)`, `remove`.''',
                    r'''Lệnh `kham` phải kiểm tra hàng rỗng trước khi `pop(0)`; lệnh `ve` phải kiểm tra `ten in hang` trước khi `remove`.''',
                    r'''Dòng cuối: nếu `len(hang) == 0` thì in `Con lai: khong ai`, ngược lại in `"Con lai: " + " ".join(hang)`.'''],
             tests=[dict(stdin="7\nden An\nden Binh\nuutien Chi\nkham\nve Binh\nden Dung\nkham\n",
                         stdout="Chi\nAn\nCon lai: Dung\n"),
                    dict(stdin="1\nkham\n", stdout="Khong co ai\nCon lai: khong ai\n"),
                    dict(stdin="3\nden A\nve B\nden C\n", stdout="Con lai: A C\n"),
                    dict(stdin="4\nden A\nden A\nve A\nkham\n", stdout="A\nCon lai: khong ai\n"),
                    dict(stdin="5\nuutien X\nuutien Y\nden Z\nkham\nkham\n", stdout="Y\nX\nCon lai: Z\n"),
                    dict(stdin="3\nden A\nkham\nkham\n", stdout="A\nKhong co ai\nCon lai: khong ai\n")]),
    ],
)


# ---------------- Hàm sinh câu hỏi (số liệu ngẫu nhiên) ----------------

def gen_cat_lat(rng):
    """Lát cắt với chỉ số ngẫu nhiên: [a:b], [-k:], [a::2]."""
    n = rng.randint(5, 7)
    ds = rng.sample(range(10, 60), n)
    kind = rng.randrange(3)
    if kind == 0:
        a = rng.randint(1, n - 3)
        b = rng.randint(a + 1, n - 1)
        expr = f"ds[{a}:{b}]"
        wrong = [ds[a:b + 1], ds[a - 1:b], ds[a + 1:b + 1], ds[a - 1:b - 1], ds[b:], ds[:a]]
        explain = (f"`ds[{a}:{b}]` lấy các chỉ số từ {a} đến {b - 1} (không gồm {b}); chỉ số bắt đầu từ 0, "
                   f"nên phần tử đầu được lấy là `ds[{a}]` = {ds[a]}.")
        level = 1
    elif kind == 1:
        k = rng.randint(2, n - 2)
        expr = f"ds[-{k}:]"
        wrong = [ds[-k - 1:], ds[-k + 1:], ds[:k], ds[:-k], ds[-k:-1]]
        explain = f"`ds[-{k}:]` lấy {k} phần tử cuối: từ chỉ số `-{k}` (tức {n - k}) tới hết list."
        level = 2
    else:
        a = rng.randint(0, 1)
        expr = f"ds[{a}::2]"
        wrong = [ds[a + 1::2], ds[a::3], ds[::-2], ds[a:], ds[a:a + 2]]
        chi_so = ", ".join(str(i) for i in range(a, n, 2))
        explain = f"`ds[{a}::2]` bắt đầu ở chỉ số {a} và nhảy 2 bước: lấy các chỉ số {chi_so}."
        level = 2
    code = f"ds = {ds}\nprint({expr})"
    opts, ans = options(run(code), wrong)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=level, explain=explain)


def _mo_phong(ds, ops, mode):
    """Chạy lại chuỗi thao tác, có thể theo một cách hiểu sai (để làm phương án nhiễu)."""
    ds = list(ds)
    for ten, arg in ops:
        if ten == "append":
            ds.append(arg)
        elif ten == "insert":
            i, x = arg
            ds.insert(i + 1 if mode == "chen_sau" else i, x)
        elif ten == "pop":
            if arg is None:
                ds.pop(0 if mode == "pop_dau" else -1)
            elif mode == "pop_gia_tri" and arg in ds:
                ds.remove(arg)
            else:
                ds.pop(arg)
        elif ten == "remove":
            if mode == "remove_chi_so" and arg < len(ds):
                ds.pop(arg)
            else:
                ds.remove(arg)
        elif ten == "reverse":
            if mode == "reverse_sap_xep":
                ds.sort(reverse=True)
            else:
                ds.reverse()
    return ds


def gen_chuoi_thao_tac(rng):
    """Một chuỗi 3 thao tác append / insert / pop / remove / reverse trên list ngẫu nhiên."""
    ds = rng.sample(range(1, 10), 3)
    cur = list(ds)
    ops, lines = [], []
    for _ in range(3):
        ten = rng.choice(["append", "insert", "pop", "remove", "reverse"])
        if ten in ("pop", "remove") and len(cur) <= 2:
            ten = "append"          # giữ list luôn có ít nhất 2 phần tử để câu hỏi có ý nghĩa
        if ten == "append":
            x = rng.randint(10, 20)
            ops.append((ten, x))
            lines.append(f"ds.append({x})")
        elif ten == "insert":
            i, x = rng.randint(0, len(cur) - 1), rng.randint(10, 20)
            ops.append((ten, (i, x)))
            lines.append(f"ds.insert({i}, {x})")
        elif ten == "pop":
            if rng.random() < 0.5:
                ops.append((ten, None))
                lines.append("ds.pop()")
            else:
                i = rng.randint(0, len(cur) - 1)
                ops.append((ten, i))
                lines.append(f"ds.pop({i})")
        elif ten == "remove":
            v = rng.choice(cur)
            ops.append((ten, v))
            lines.append(f"ds.remove({v})")
        else:
            ops.append((ten, None))
            lines.append("ds.reverse()")
        cur = _mo_phong(ds, ops, "dung")
    code = f"ds = {ds}\n" + "\n".join(lines) + "\nprint(ds)"
    dung = run(code)
    wrong = []
    for m in ("chen_sau", "pop_dau", "pop_gia_tri", "remove_chi_so", "reverse_sap_xep"):
        try:
            wrong.append(_mo_phong(ds, ops, m))
        except (ValueError, IndexError):
            pass
    wrong += [_mo_phong(ds, ops[:-1], "dung"), cur[::-1], sorted(cur), cur[1:] + cur[:1], cur + [0],
              list(ds), cur[:-1]]
    buoc = "; ".join(f"sau `{line}` là `{_mo_phong(ds, ops[:i + 1], 'dung')}`" for i, line in enumerate(lines))
    explain = ("Truy vết từng dòng: " + buoc + ". Nhớ: `insert(i, x)` chèn **trước** vị trí i, `pop()` lấy "
               "phần tử cuối, `pop(i)` theo chỉ số, `remove(x)` theo giá trị, `reverse()` chỉ đảo thứ tự.")
    opts, ans = options(dung, wrong)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2, explain=explain)


def gen_alias(rng):
    """Alias (b = a) so với bản sao (a[:], list(a), a.copy())."""
    x, y, z = rng.sample(range(1, 30), 3)
    cach = rng.choice(["b = a", "b = a", "b = a[:]", "b = list(a)", "b = a.copy()"])
    sua = rng.choice([f"b.append({z})", f"b[0] = {z}"])
    a0 = [x, y]
    b1 = [x, y, z] if "append" in sua else [z, y]
    alias = cach == "b = a"
    a1 = b1 if alias else a0
    khac = a0 if alias else b1
    code = f"a = [{x}, {y}]\n{cach}\n{sua}\nprint(a, len(b))"
    wrong = [f"{khac} {len(b1)}", f"{khac} {len(a0)}", f"{a1} {len(b1) + 1}", f"{khac} {len(b1) + 1}",
             f"{a0 + b1} {len(b1)}"]
    if alias:
        explain = (f"`b = a` không sao chép: `a` và `b` là hai tên của cùng một list, nên `{sua}` "
                   f"sửa luôn list mà `a` đang trỏ tới: `a` thành `{a1}`.")
    else:
        explain = (f"`{cach}` tạo một **list mới** độc lập, nên `{sua}` chỉ sửa `b` (thành `{b1}`); "
                   f"`a` vẫn là `{a0}`.")
    opts, ans = options(run(code), wrong)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2, explain=explain)


def gen_sort_sorted(rng):
    """sort() sửa tại chỗ và trả về None; sorted() tạo list mới."""
    n = rng.randint(4, 5)
    a = rng.sample(range(1, 40), n)
    s = sorted(a)
    while a == s or a == s[::-1]:      # list đã có thứ tự sẵn thì không phân biệt được các phương án
        rng.shuffle(a)
    kind = rng.randrange(4)
    if kind == 0:
        code = f"a = {a}\nb = a.sort()\nprint(a, b)"
        wrong = [f"{a} None", f"{s} {s}", f"{a} {s}", f"None {s}", f"{s[::-1]} None"]
        explain = f"`a.sort()` sắp xếp chính `a` thành `{s}` và trả về `None`, nên `b` là `None`."
    elif kind == 1:
        code = f"a = {a}\nb = sorted(a)\nprint(a, b)"
        wrong = [f"{s} {s}", f"{a} None", f"{s} None", f"{a} {a}", f"{a} {s[::-1]}"]
        explain = f"`sorted(a)` trả về list mới `{s}`; `a` giữ nguyên `{a}`."
    elif kind == 2:
        code = f"a = {a}\nb = sorted(a, reverse=True)\nprint(a[0], b[0])"
        wrong = [f"{s[-1]} {s[-1]}", f"{s[0]} {s[-1]}", f"{a[0]} {s[0]}", f"{s[0]} {s[0]}",
                 f"{a[-1]} {s[-1]}", f"{s[-1]} {a[0]}"]
        explain = (f"`a` không bị đổi nên `a[0]` vẫn là `{a[0]}`; `b` là list mới sắp giảm dần nên `b[0]` "
                   f"là số lớn nhất `{s[-1]}`.")
    else:
        code = f"a = {a}\na.sort(reverse=True)\nprint(a[-1], len(a))"
        wrong = [f"{s[-1]} {n}", f"{a[-1]} {n}", f"{s[0]} {n - 1}", f"{s[-1]} {n - 1}", f"None {n}"]
        explain = f"`a.sort(reverse=True)` sắp `a` giảm dần tại chỗ, phần tử cuối là số nhỏ nhất `{s[0]}`; độ dài vẫn là {n}."
    opts, ans = options(run(code), wrong)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=1 if kind < 2 else 2,
                explain=explain)


def gen_comprehension(rng):
    """List comprehension có điều kiện lọc với dữ liệu ngẫu nhiên."""
    ds = rng.sample(range(1, 20), rng.randint(5, 6))
    mau = rng.choice([("x * {k}", lambda x, k: x * k), ("x + {k}", lambda x, k: x + k),
                      ("x // {k}", lambda x, k: x // k), ("x % {k}", lambda x, k: x % k)])
    k = rng.randint(2, 4)
    t = sorted(ds)[len(ds) // 2]
    dieu_kien = rng.choice([(f"x > {t}", lambda x: x > t), ("x % 2 == 0", lambda x: x % 2 == 0),
                            (f"x < {t}", lambda x: x < t)])
    bt_text, f = mau[0].format(k=k), mau[1]
    dk_text, cond = dieu_kien
    code = f"ds = {ds}\nprint([{bt_text} for x in ds if {dk_text}])"
    dung_list = [f(x, k) for x in ds if cond(x)]
    giu_lai = [x for x in ds if cond(x)]
    wrong = [[f(x, k) for x in ds], giu_lai, [f(x, k) for x in ds if not cond(x)],
             [f(x, k) for x in ds if cond(f(x, k))], sorted(dung_list, reverse=True), len(dung_list),
             dung_list + [0]]
    explain = (f"Comprehension giữ lại các `x` thoả `{dk_text}` (đó là {giu_lai}), rồi tính `{bt_text}` "
               f"cho từng phần tử được giữ: `{dung_list}`.")
    opts, ans = options(run(code), wrong)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2, explain=explain)


def gen_tuple_mo_goi(rng):
    """Mở gói tuple và hoán đổi: tuple gốc không đổi."""
    a, b, c = rng.sample(range(1, 30), 3)
    p, q = rng.choice([("x", "z"), ("x", "y"), ("y", "z")])
    in_t = rng.choice([0, -1])
    code = f"t = ({a}, {b}, {c})\nx, y, z = t\n{p}, {q} = {q}, {p}\nprint(x, y, z, t[{in_t}])"
    gia_tri = {"x": a, "y": b, "z": c}
    sau = dict(gia_tri)
    sau[p], sau[q] = gia_tri[q], gia_tri[p]
    goc_t = (a, b, c)
    t_doi = (sau["x"], sau["y"], sau["z"])
    wrong = [f"{a} {b} {c} {goc_t[in_t]}", f"{sau['x']} {sau['y']} {sau['z']} {t_doi[in_t]}",
             f"{a} {b} {c} {t_doi[in_t]}", f"{sau['x']} {sau['y']} {sau['z']} {goc_t[-1 - in_t]}",
             "Lỗi TypeError"]
    explain = (f"`x, y, z = t` mở gói: x = {a}, y = {b}, z = {c}. `{p}, {q} = {q}, {p}` hoán đổi hai biến "
               f"`{p}` và `{q}`. Tuple `t` bất biến và không gắn với các biến, nên `t[{in_t}]` vẫn là {goc_t[in_t]}.")
    opts, ans = options(run(code), wrong)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2, explain=explain)


GENERATORS = [gen_cat_lat, gen_chuoi_thao_tac, gen_alias, gen_sort_sorted, gen_comprehension, gen_tuple_mo_goi]
