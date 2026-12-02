DAY = dict(
    day=11,
    theory=[
        dict(h="Sequence, iterable, iterator", md=r'''
Trước giờ ta lặp qua list, chuỗi, `range`. Chúng đều là **sequence** (dãy): có `len()` và có chỉ
số, nên biết trước số phần tử và lấy được phần tử bất kỳ bằng `ds[i]`. Nhưng vòng `for` còn chạy
được với dict và set, vốn không có chỉ số số nguyên. Vậy `for` không cần chỉ số. Nó chỉ cần một khả
năng đơn giản hơn: **đưa ra từng phần tử, lần lượt, cho tới hết**. Mọi đối tượng làm được việc đó
gọi là **iterable** (lặp được).

**Iterator** là thứ mà iterable tạo ra để thực hiện việc đưa phần tử: mỗi lần được hỏi, nó trả về
phần tử kế tiếp và tự nhớ mình đang ở đâu.

> Iterable giống một cuốn sách, iterator giống chiếc kẹp đánh dấu trang: nó nhớ bạn đang đọc tới
> đâu và chỉ tiến về phía trước. Một cuốn sách có thể có nhiều kẹp, mỗi kẹp ở một chỗ riêng.

| Khái niệm | Đặc điểm | Ví dụ |
|---|---|---|
| Sequence | Có `len()` và chỉ số: biết trước số phần tử, truy cập ngẫu nhiên | `list`, `tuple`, `str`, `range` |
| Iterable | Hỗ trợ `iter()` để lấy ra một iterator | mọi sequence, `dict`, `set` |
| Iterator | Hỗ trợ `next()`: mỗi lần trả về phần tử kế tiếp; không biết trước kích thước, không "nhảy cóc" | kết quả của `iter(...)` |

Mọi sequence đều là iterable, nhưng có iterable không phải sequence (dict, set). Iterator thì chỉ
biết "phần tử kế tiếp": nó không có `len()` và không có chỉ số.
'''),
        dict(h="iter(), next() và cách vòng for thực sự chạy", md=r'''
Hai hàm dựng sẵn ứng với hai khái niệm vừa học: `iter(x)` xin một iterator từ iterable `x`, còn
`next(it)` bảo iterator `it` đưa ra phần tử kế tiếp.

```python
lst = [10, 20]
it = iter(lst)       # xin một iterator từ list
print(next(it))      # 10
print(next(it))      # 20
# gọi next(it) thêm lần nữa sẽ gây StopIteration vì đã hết phần tử
```

`StopIteration` là cách iterator báo "hết rồi". `next` chỉ nhận iterator: `next(lst)` gây
`TypeError`, vì list là iterable chứ chưa phải iterator.

Vòng lặp `for x in ds:` làm đúng các việc đó thay bạn:

1. Gọi `iter(ds)` **một lần** để lấy iterator.
2. Gọi `next()` để lấy một phần tử, gán cho `x`, rồi chạy thân vòng lặp.
3. Lặp lại bước 2 cho tới khi `next()` báo `StopIteration`. Lúc đó vòng lặp kết thúc êm thấm,
   không báo lỗi gì.

Vòng `for` không hề dùng `ds[i]`, nên nó chạy được trên mọi iterable, kể cả thứ không có chỉ số.

Iterator chỉ đi **một chiều** và **dùng một lần**: phần tử đã lấy thì không quay lại được.

```python
it = iter("UET")
print(next(it))      # U
print(list(it))      # ['E', 'T']  -> chỉ còn phần chưa lấy
```

Sau dòng cuối, `it` đã cạn: gọi `list(it)` lần nữa chỉ được `[]`. Muốn duyệt lại từ đầu thì gọi
`iter("UET")` để lấy một iterator mới. Mỗi iterator giữ vị trí riêng, nên hai iterator trên cùng
một chuỗi không ảnh hưởng nhau. Bản thân chuỗi hay list thì không bị "dùng hết": vòng `for` nào
cũng tự xin một iterator mới.
'''),
        dict(h="Dictionary là iterable: keys, values, items", md=r'''
Dict không có chỉ số nhưng là iterable, nên `iter()` và `for` đều dùng được. Thứ nó đưa ra là các
**key**, theo thứ tự chèn (Python ≥ 3.7):

```python
dct = {"b": 2, "a": 1}
it = iter(dct)
print(next(it), next(it))      # b a
```

Kết quả là `b` rồi `a` vì `"b"` được đưa vào trước; dict không tự sắp xếp key.

Ba phương thức sau đều trả về **iterable**, không phải list:

| Phương thức | Lặp qua | Muốn có list |
|---|---|---|
| `d.keys()` | các key | `list(d.keys())` |
| `d.values()` | các value | `list(d.values())` |
| `d.items()` | các tuple `(key, value)` | `list(d.items())` |

"Là iterable, không phải list" nghĩa là: lặp qua được bằng `for`, đưa vào `list()`, `sum()`,
`max()`, `sorted()` được, nhưng **không có chỉ số**.

> ⚠️ Vì không phải list nên `d.keys()[0]` gây `TypeError`. Phải viết `list(d.keys())[0]`.

```python
d = {"An": 9.0, "Bình": 8.5}
for key in d:                  # khuyến nghị; không cần viết d.keys()
    print(key, d[key])
for val in d.values():
    print(val)
for key, val in d.items():
    print(key, val)
```

Ở vòng lặp thứ ba, mỗi lần `next()` đưa ra một tuple `(key, value)` và `for` mở tuple đó vào hai
biến. Nếu quên `.items()` mà viết `for key, val in d:` thì thứ bị mở ra là **từng key**: Python
tách chuỗi `"An"` thành `key = "A"`, `val = "n"`, rồi tới key `"Bình"` dài bốn ký tự thì báo
`ValueError`.
'''),
        dict(h="Set: tập hợp không thứ tự, không trùng", md=r'''
**Set** (tập hợp) sinh ra để trả lời nhanh một câu hỏi: phần tử này **đã có chưa**? Nó giống tập
hợp trong toán học: mỗi giá trị chỉ có mặt **một lần** và các phần tử **không có vị trí**. So với
hai cấu trúc đã học, set giống list nhưng không có thứ tự và không lặp lại phần tử; giống dict
nhưng chỉ có "khóa", không có value. Set viết trong `{ }`.

```python
s = {1, 2, 3}
print(1 in s, 0 in s)       # True False   -> kiểm tra thuộc
s.add(0)                    # s có 0, 1, 2, 3
s.add(1)                    # thêm trùng bị bỏ qua
s.remove(0)                 # s còn 1, 2, 3
print(len(s))               # 3

rong = set()                # set rỗng. Chú ý: {} là DICT rỗng
print(len(set("couscous"))) # 4 -> các ký tự khác nhau: c, o, u, s
print(set([1, 1, 2, 3]))    # {1, 2, 3}
```

Hai điều rút ra từ ví dụ:

- **Không trùng**: gọi `s.add(1)` khi 1 đã có thì không báo lỗi và cũng không thêm gì. Nhờ vậy
  `set(...)` là cách nhanh nhất để **loại phần tử trùng** khỏi một list hay một chuỗi:
  `set("couscous")` chỉ còn 4 ký tự.
- **`{}` không phải set rỗng**: cặp ngoặc nhọn trống đã được dành cho dict, nên set rỗng phải viết
  `set()`.

Set cũng là iterable nên duyệt được bằng `for`, nhưng **không có chỉ số**: `s[0]` gây `TypeError`.
Thứ tự phần tử khi in hay khi lặp không được bảo đảm, nên đừng viết code dựa vào thứ tự đó. Cần thứ
tự thì dùng `sorted(s)` (kết quả là list).

> ⚠️ `s.remove(x)` với `x` không có trong set gây `KeyError`. Phần tử được so đúng từng ký tự:
> `"an"` và `"An"` là hai phần tử khác nhau.
'''),
        dict(h="Phép toán tập hợp (mở rộng ngoài slide)", md=r'''
Slide chỉ dùng `add`, `remove`, `in` và `set()`. Python còn có sẵn các phép toán như trong toán
học, rất tiện khi so sánh hai nhóm dữ liệu: hai lớp có chung những sinh viên nào, ai có trong danh
sách này mà thiếu ở danh sách kia. Phần này là mở rộng, biết để viết code gọn hơn.

```python
a = {1, 2, 3, 4}
b = {3, 4, 5}
print(a | b)     # {1, 2, 3, 4, 5}   hợp: có ở a hoặc ở b
print(a & b)     # {3, 4}            giao: có ở cả hai
print(a - b)     # {1, 2}            hiệu: có ở a nhưng không có ở b
```

Cả ba phép đều **tạo set mới**, còn `a` và `b` giữ nguyên. Hợp và giao không phụ thuộc thứ tự viết,
hiệu thì có: `b - a` là `{5}`, khác với `a - b`.

Hai mẹo được dùng nhiều nhất, đều dựa vào việc set tự bỏ phần tử trùng:

```python
ds = [3, 1, 3, 2, 1]
print(len(set(ds)))                # 3    -> số giá trị phân biệt
print(len(set(ds)) != len(ds))     # True -> list có phần tử trùng
```

`set(ds)` là `{1, 2, 3}`, chỉ còn 3 phần tử trong khi list có 5. Hai độ dài khác nhau nghĩa là đã
có phần tử bị bỏ bớt, tức là list có giá trị lặp lại.
'''),
        dict(h="Chọn cấu trúc dữ liệu nào?", md=r'''
Bốn cấu trúc đã học khác nhau ở ba điểm: có giữ **thứ tự** không, có cho **trùng** không, và
**lấy dữ liệu ra** bằng cách nào.

| | List | Tuple | Dictionary | Set |
|---|---|---|---|---|
| Cú pháp | `[ ]` | `( )` | `{key: value}` | `{item, ...}` hoặc `set()` |
| Thứ tự | Có | Có | Theo thứ tự chèn | Không |
| Trùng lặp | Cho phép | Cho phép | Key duy nhất | Không |
| Thay đổi được | Có | Không | Có | Có |
| Truy cập | Chỉ số | Chỉ số | Key | Chỉ kiểm tra thuộc (`in`) |
| Dùng khi | Danh sách có thứ tự, kích thước thay đổi | Bản ghi cố định | Bảng tra cứu key → value | Loại bỏ trùng, kiểm tra thuộc nhanh |

Bốn câu hỏi để chọn nhanh:

- Cần giữ thứ tự và cho phép trùng? Dùng **list**.
- Một gói cố định gồm vài giá trị, không muốn bị sửa? Dùng **tuple**.
- Cần tra theo tên hoặc mã? Dùng **dict**.
- Chỉ cần biết "đã có chưa", không quan tâm thứ tự? Dùng **set**.

Nhiều bài cần phối hợp. Ví dụ "bỏ tên trùng nhưng giữ thứ tự xuất hiện": set biết ngay một tên đã
gặp chưa nhưng không giữ thứ tự, còn list giữ thứ tự nhưng không tự ngăn trùng. Dùng cả hai:

```python
diem_danh = ["Chi", "An", "Chi", "Bình", "An"]
da_gap = set()            # để hỏi "đã gặp chưa"
ket_qua = []              # để giữ thứ tự xuất hiện
for ten in diem_danh:
    if ten not in da_gap:
        da_gap.add(ten)
        ket_qua.append(ten)
print(ket_qua)            # ['Chi', 'An', 'Bình']
```

Chỉ viết `set(diem_danh)` thì cũng hết trùng, nhưng thứ tự `Chi`, `An`, `Bình` không còn được bảo đảm.
'''),
    ],
    pitfalls=[
        r'''`{}` là **dict** rỗng. Set rỗng phải viết `set()`.''',
        r'''Set không có thứ tự và không có chỉ số: `s[0]` gây `TypeError`. Muốn danh sách có thứ tự thì `sorted(s)`.''',
        r'''Thêm phần tử đã có vào set không gây lỗi và không làm set dài thêm.''',
        r'''Đừng dựa vào thứ tự in của set: nó không được bảo đảm. Khi cần in ổn định, hãy in `sorted(s)` hoặc `len(s)`.''',
        r'''Iterator dùng một lần: gọi `next()` khi đã hết phần tử gây `StopIteration`, và không quay lại phần tử cũ được.''',
        r'''`d.keys()`, `d.values()`, `d.items()` không phải list: không dùng chỉ số được. Cần thì bọc bằng `list(...)`.''',
        r'''Đổi list sang set sẽ **mất thứ tự** và mất phần tử trùng. Nếu đề yêu cầu "theo thứ tự xuất hiện", phải giữ thêm một list.''',
    ],
    quiz=[
        dict(id="d11-q01", topic="dict", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
it = iter("UET")
a = next(it)
b = next(it)
print(a, b, list(it))
''',
             options=["U E ['T']", "U E ['U', 'E', 'T']", "U U ['U', 'E', 'T']", "U E []"],
             answer=0, verify="stdout",
             explain=r'''Mỗi lần `next` lấy ra phần tử kế tiếp và iterator tiến lên một bước. Sau hai lần chỉ còn `'T'` chưa lấy, nên `list(it)` là `['T']`.'''),
        dict(id="d11-q02", topic="dict", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
lst = [1, 2]
it = iter(lst)
next(it)
next(it)
next(it)
''',
             options=["Lỗi StopIteration", "Lỗi IndexError", "Chạy bình thường, không in gì", "Quay lại phần tử đầu và trả về 1"],
             answer=0, verify="error:StopIteration",
             explain=r'''List có 2 phần tử nên lần `next` thứ ba không còn gì để trả về; iterator báo hiệu bằng `StopIteration`. Vòng `for` dựa vào chính tín hiệu này để biết lúc dừng.'''),
        dict(id="d11-q03", topic="dict", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
dct = {"b": 2, "a": 1}
it = iter(dct)
print(next(it), next(it))
''',
             options=["b a", "a b", "2 1", "('b', 2) ('a', 1)"], answer=0, verify="stdout",
             explain=r'''Lặp trên dict trả về **key**, theo thứ tự chèn chứ không theo bảng chữ cái: `b` trước, `a` sau.'''),
        dict(id="d11-q04", topic="dict", type="concept",
             q="Phát biểu nào **đúng** về sequence, iterable và iterator?",
             options=["Mọi sequence đều là iterable, nhưng có iterable không phải sequence (ví dụ dict, set)",
                      "Mọi iterable đều có chỉ số số nguyên và `len()`",
                      "Iterator cho phép truy cập ngẫu nhiên tới phần tử bất kỳ bằng chỉ số",
                      "Vòng `for` chỉ chạy được trên sequence"], answer=0,
             explain=r'''Sequence có `len()` và chỉ số. Iterable chỉ cần hỗ trợ `iter()`; dict và set là iterable nhưng không có chỉ số. Iterator chỉ có `next()`, đi lần lượt, không nhảy cóc.'''),
        dict(id="d11-q05", topic="dict", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
s = {1, 2, 3}
s.add(0)
s.add(1)
s.remove(3)
print(sorted(s), len(s), 3 in s)
''',
             options=["[0, 1, 2] 3 False", "[0, 1, 1, 2] 4 False", "[0, 1, 2, 3] 4 True", "[1, 2, 0] 3 False"],
             answer=0, verify="stdout",
             explain=r'''Thêm `0` thành công; thêm `1` bị bỏ qua vì đã có; xoá `3`. Set còn `0, 1, 2`. `sorted` trả về list tăng dần.'''),
        dict(id="d11-q06", topic="dict", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
print(len(set("couscous")), sorted(set([1, 1, 2, 3])))
''',
             options=["4 [1, 2, 3]", "8 [1, 1, 2, 3]", "4 [1, 1, 2, 3]", "5 [1, 2, 3]"], answer=0, verify="stdout",
             explain=r'''`set(...)` giữ mỗi giá trị một lần. `"couscous"` chỉ có 4 ký tự khác nhau: `c`, `o`, `u`, `s`. List `[1, 1, 2, 3]` còn `1, 2, 3`.'''),
        dict(id="d11-q07", topic="dict", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
a = {}
b = set()
c = {1}
print(type(a).__name__, type(b).__name__, type(c).__name__)
''',
             options=["dict set set", "set set set", "dict set dict", "set dict set"], answer=0, verify="stdout",
             explain=r'''Cặp ngoặc nhọn rỗng `{}` là dict rỗng. Set rỗng phải tạo bằng `set()`. Ngoặc nhọn có phần tử mà không có dấu hai chấm, như `{1}`, mới là set.'''),
        dict(id="d11-q08", topic="dict", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
s = {10, 20, 30}
print(s[0])
''',
             options=["Lỗi TypeError", "In ra: 10", "Lỗi IndexError", "Lỗi KeyError"], answer=0,
             verify="error:TypeError",
             explain=r'''Set không có thứ tự nên không hỗ trợ chỉ số; `s[0]` gây `TypeError` (không phải `IndexError`, vì khái niệm chỉ số không hề tồn tại với set).'''),
        dict(id="d11-q09", topic="dict", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"An": 9.0, "Bình": 8.5}
ks = list(d.keys())
total = 0
for v in d.values():
    total += v
for k, v in d.items():
    last = (k, v)
print(ks, total, last)
''',
             options=["['An', 'Bình'] 17.5 ('Bình', 8.5)",
                      "['An', 'Bình'] 17.5 ('An', 9.0)",
                      "[9.0, 8.5] 17.5 ('Bình', 8.5)",
                      "['An', 'Bình'] 17.5 ['Bình', 8.5]"], answer=0, verify="stdout",
             explain=r'''`keys()` cho các key, `values()` cho các value (tổng `17.5`), `items()` cho từng tuple `(key, value)`. Sau vòng lặp cuối, `last` là cặp cuối cùng `('Bình', 8.5)`.'''),
        dict(id="d11-q10", topic="dict", type="output",
             q="Hàm `print_counts` trong slide Bài 8a. Đoạn code sau in ra gì?",
             code=r'''
def print_counts(counts):
    for char in counts:
        print(char + " " + "*" * counts[char])

print_counts({"x": 3, "y": 1})
''',
             options=["x ***\ny *", "x 3\ny 1", "x***\ny*", "y *\nx ***"], answer=0, verify="stdout",
             explain=r'''Vòng `for` duyệt các key theo thứ tự chèn. Với mỗi key, `"*" * counts[char]` lặp dấu sao đúng số lần, nối sau key và một dấu cách.'''),
        dict(id="d11-q11", topic="dict", type="output",
             q="Đoạn code sau in ra gì? (Phép toán tập hợp là phần mở rộng ngoài slide.)",
             code=r'''
a = set("hello")
b = set("world")
print(sorted(a & b), len(a | b), sorted(a - b))
''',
             options=["['l', 'o'] 7 ['e', 'h']", "['l', 'l', 'o'] 10 ['e', 'h']", "['l', 'o'] 9 ['e', 'h']", "['l', 'o'] 7 ['d', 'r', 'w']"],
             answer=0, verify="stdout",
             explain=r'''`a` gồm `h, e, l, o` (chữ `l` chỉ tính một lần), `b` gồm `w, o, r, l, d`. Giao là `l, o`; hợp có 7 ký tự; hiệu `a - b` là phần chỉ `a` có: `e, h`.'''),
        dict(id="d11-q12", topic="dict", type="concept",
             q="Cần lưu danh bạ để tra số điện thoại theo tên thật nhanh. Cấu trúc nào phù hợp nhất?",
             options=["Dictionary: tên là key, số điện thoại là value",
                      "List các số điện thoại theo thứ tự nhập",
                      "Set các số điện thoại",
                      "Tuple các tên"], answer=0,
             explain=r'''Tra cứu theo "khoá" là đúng việc của dictionary (bảng tra cứu key → value). List buộc phải duyệt để tìm; set và tuple không gắn được tên với số.'''),
        dict(id="d11-q13", topic="dict", type="concept",
             q="Cần ghi nhận những mã sinh viên đã điểm danh để trả lời thật nhanh câu hỏi \"mã này điểm danh chưa?\". Không cần thứ tự và mỗi mã chỉ tính một lần. Cấu trúc nào phù hợp nhất?",
             options=["Set các mã đã điểm danh",
                      "List các mã theo thứ tự quét thẻ",
                      "Tuple các mã",
                      "Dictionary với key là số thứ tự 0, 1, 2..."], answer=0,
             explain=r'''Theo bảng so sánh của slide, set dùng khi cần loại bỏ trùng và kiểm tra thuộc nhanh. List vẫn làm được nhưng lưu cả mã trùng và phải duyệt để tìm.'''),
        dict(id="d11-q14", topic="dict", type="concept",
             q="Cấu trúc nào **vừa** giữ thứ tự, **vừa** cho phép phần tử trùng nhau, **vừa** thay đổi được sau khi tạo?",
             options=["List", "Tuple", "Set", "Dictionary (xét các key)"], answer=0,
             explain=r'''Tuple giữ thứ tự và cho trùng nhưng bất biến. Set không có thứ tự, không trùng. Key của dict phải duy nhất. Chỉ list thoả cả ba.'''),
        dict(id="d11-q15", topic="dict", type="output",
             q="Hàm `uniq_chars` trong slide Bài 8a. Đoạn code sau in ra gì?",
             code=r'''
def uniq_chars(s):
    uniq = set()
    for char in s:
        uniq.add(char)
    return uniq

u = uniq_chars("banana")
print(len(u), "n" in u, sorted(u))
''',
             options=["3 True ['a', 'b', 'n']", "6 True ['a', 'a', 'a', 'b', 'n', 'n']", "3 True ['b', 'a', 'n']", "3 False ['a', 'b', 'n']"],
             answer=0, verify="stdout",
             explain=r'''Set chỉ giữ mỗi ký tự một lần nên `"banana"` cho 3 phần tử. `sorted` trả về list theo thứ tự tăng dần `a, b, n`, không phải theo thứ tự xuất hiện.'''),
        dict(id="d11-q16", topic="dict", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
d = {"a": 1, "b": 2}
ks = d.keys()
print(ks[0])
''',
             options=["Lỗi TypeError", "In ra: a", "Lỗi KeyError", "In ra: 1"], answer=0,
             verify="error:TypeError",
             explain=r'''`d.keys()` trả về một iterable của các key chứ không phải list, nên không dùng chỉ số được. Sửa: `list(d.keys())[0]`.'''),
    ],
    exercises=[
        dict(id="d11-e01", topic="dict", level=1, mode="function",
             title="Ký tự chung của hai chuỗi",
             recap=r'''
**Set** là tập hợp các phần tử **không thứ tự, không trùng**. `set()` tạo set rỗng (còn `{}` là
dict rỗng). `s.add(x)` thêm phần tử, thêm trùng thì bị bỏ qua; `x in s` kiểm tra thuộc rất nhanh.

`set("abca")` cho tập các ký tự phân biệt `{'a', 'b', 'c'}`. Thứ tự in của set không cố định, nên
khi cần so sánh bằng mắt hãy dùng `sorted(s)`.
''',
             example=r'''
Trả về set các chữ số **có mặt** trong một chuỗi:

```python
def chu_so_co_mat(s):
    kq = set()
    for ch in s:
        if ch in "0123456789":
            kq.add(ch)          # chữ số lặp lại chỉ được giữ một lần
    return kq

print(sorted(chu_so_co_mat("a1b22c1")))   # ['1', '2']
```

Bài dưới đây dùng cùng khung, chỉ đổi điều kiện thành "có mặt ở chuỗi thứ hai".
''',
             statement=r'''
Viết hàm `ky_tu_chung(a, b)` trả về **set** gồm các ký tự xuất hiện ở **cả hai** chuỗi `a` và `b`
(phân biệt hoa thường). Nếu không có ký tự chung nào, trả về set rỗng.

Ví dụ:

```python
print(sorted(ky_tu_chung("hello", "world")))   # ['l', 'o']
print(ky_tu_chung("abc", "xyz"))               # set()
```
''',
             starter=r'''
def ky_tu_chung(a, b):
    """Trả về set các ký tự có mặt ở cả hai chuỗi a và b.

    Tham số:
        a (str), b (str): hai chuỗi bất kỳ, có thể rỗng.
    Trả về:
        set: các ký tự chung; không có thì trả về set rỗng.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def ky_tu_chung(a, b):
    """Trả về set các ký tự có mặt ở cả hai chuỗi a và b."""
    chung = set()               # set rỗng (không viết {} vì đó là dict)
    for ch in a:
        if ch in b:
            chung.add(ch)       # thêm trùng tự bị bỏ qua
    return chung
''',
             hints=[r'''Mẫu tích luỹ với set: khởi tạo `chung = set()` (không phải `{}`), rồi `add` dần.''',
                    r'''Duyệt từng ký tự của `a`; ký tự nào cũng có trong `b` (`ch in b`) thì thêm vào set.''',
                    r'''Cách gọn hơn dùng phép giao: `return set(a) & set(b)`.'''],
             tests=[dict(call='ky_tu_chung("hello", "world")', expect="{'l', 'o'}"),
                    dict(call='ky_tu_chung("abc", "xyz")', expect="set()"),
                    dict(call='ky_tu_chung("", "abc")', expect="set()"),
                    dict(call='ky_tu_chung("aaa", "a")', expect="{'a'}"),
                    dict(call='ky_tu_chung("UET", "VNU-UET")', expect="{'U', 'E', 'T'}"),
                    dict(call='ky_tu_chung("Python", "python")', expect="{'y', 't', 'h', 'o', 'n'}")]),
        dict(id="d11-e02", topic="dict", level=2, mode="function",
             title="Tìm các giá trị bị trùng",
             recap=r'''
Set thích hợp để trả lời câu hỏi "**đã gặp chưa?**": kiểm tra `x in da_gap` rồi `da_gap.add(x)`.

`sorted(...)` nhận bất kỳ iterable nào (list, set, chuỗi…) và luôn trả về **list mới** đã sắp xếp
tăng dần; list gốc không bị đổi.
''',
             example=r'''
Trả về phần tử **đầu tiên** bị lặp lại trong list, không có thì trả về `None`:

```python
def lap_dau_tien(ds):
    da_gap = set()
    for x in ds:
        if x in da_gap:
            return x          # gặp lại lần thứ hai
        da_gap.add(x)
    return None

print(lap_dau_tien([4, 2, 7, 2, 4]))   # 2
print(lap_dau_tien([1, 2, 3]))         # None
```

Bài dưới đây không dừng ở giá trị trùng đầu tiên mà gom **tất cả** giá trị trùng.
''',
             statement=r'''
Viết hàm `tim_trung(ds)` trả về **list đã sắp xếp tăng dần** gồm các giá trị xuất hiện **từ hai
lần trở lên** trong list `ds`. Mỗi giá trị trùng chỉ liệt kê một lần. Nếu không có giá trị nào
trùng, trả về list rỗng.

Ví dụ:

```python
print(tim_trung([5, 1, 5, 1, 2]))   # [1, 5]
print(tim_trung([3, 3, 3]))         # [3]
print(tim_trung([1, 2, 3]))         # []
```

Gợi ý cấu trúc: dùng một set ghi nhớ các giá trị **đã gặp**, và một set khác chứa các giá trị **bị trùng**.
''',
             starter=r'''
def tim_trung(ds):
    """Trả về list tăng dần các giá trị xuất hiện từ 2 lần trở lên trong ds.

    Tham số:
        ds (list): các phần tử cùng kiểu (toàn số hoặc toàn chuỗi), có thể rỗng.
    Trả về:
        list: các giá trị bị trùng, mỗi giá trị một lần, đã sắp xếp tăng dần.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def tim_trung(ds):
    """Trả về list tăng dần các giá trị xuất hiện từ 2 lần trở lên trong ds."""
    da_gap = set()
    trung = set()
    for x in ds:
        if x in da_gap:
            trung.add(x)        # gặp lại lần nữa: đây là giá trị trùng
        else:
            da_gap.add(x)
    return sorted(trung)        # sorted trả về list tăng dần
''',
             hints=[r'''Duyệt list một lần. Với mỗi `x`: nếu `x` đã nằm trong set `da_gap` thì nó là giá trị trùng, ngược lại thêm `x` vào `da_gap`.''',
                    r'''Chứa các giá trị trùng trong một set để một giá trị xuất hiện 3, 4 lần vẫn chỉ được ghi một lần.''',
                    r'''Kết quả phải là list tăng dần: `return sorted(trung)`.'''],
             tests=[dict(call="tim_trung([5, 1, 5, 1, 2])", expect="[1, 5]"),
                    dict(call="tim_trung([])", expect="[]"),
                    dict(call="tim_trung([1, 2, 3])", expect="[]"),
                    dict(call="tim_trung([3, 3, 3])", expect="[3]"),
                    dict(call='tim_trung(["b", "a", "b"])', expect="['b']"),
                    dict(call="tim_trung([4, 4, 2, 2, 9, 4])", expect="[2, 4]"),
                    dict(setup="a = [7, 7, 1]", call="tim_trung(a)", after="a", expect="[7, 7, 1]",
                         label="a = [7, 7, 1]\ntim_trung(a)\n→ kiểm tra: a vẫn nguyên")]),
        dict(id="d11-e03", topic="dict", level=3, mode="stdin",
             title="Điểm danh hai buổi học",
             recap=r'''
Chọn cấu trúc theo việc cần làm: **list** khi cần giữ thứ tự hoặc cho phép trùng; **set** khi cần
loại trùng và kiểm tra thuộc nhanh; **dict** khi cần tra cứu theo key.

`len(set(ds))` là số giá trị phân biệt. Phép hợp `a | b` gồm phần tử thuộc ít nhất một tập (đây là
phần mở rộng ngoài slide). `" ".join(ds_chuoi)` ghép list chuỗi thành một dòng.
''',
             example=r'''
Đọc một dòng từ, in số từ phân biệt và các từ theo thứ tự xuất hiện lần đầu:

```python
tu = input().split()          # ví dụ: to be or not to be
da_gap = set()
thu_tu = []
for t in tu:
    if t not in da_gap:
        da_gap.add(t)
        thu_tu.append(t)
print(len(da_gap))            # 4
print(" ".join(thu_tu))       # to be or not
```

Set lo việc "đã gặp chưa", list lo việc giữ thứ tự. Bài dưới đây dùng đúng cặp này cho hai buổi học.
''',
             statement=r'''
Lớp điểm danh bằng cách quét thẻ. Mỗi buổi học cho một dãy mã sinh viên theo thứ tự quét; một
sinh viên có thể lỡ quét thẻ nhiều lần.

**Input:** dòng 1 là các mã quét được ở buổi 1, dòng 2 là các mã quét được ở buổi 2. Các mã cách
nhau một dấu cách, mỗi dòng có ít nhất một mã.

**Output:** 3 dòng:

1. Số sinh viên khác nhau đi học **ít nhất một** buổi.
2. Các mã đi học **cả hai** buổi, theo thứ tự xuất hiện lần đầu ở buổi 1, cách nhau một dấu cách.
3. Các mã **chỉ** đi buổi 1, cũng theo thứ tự xuất hiện lần đầu ở buổi 1.

Ở dòng 2 và dòng 3, nếu không có mã nào thì in `Khong co`.

Ví dụ, với input

```text
sv03 sv01 sv03 sv02
sv02 sv04 sv03 sv03
```

chương trình in ra

```text
4
sv03 sv02
sv01
```

Hãy nghĩ trước xem phần nào cần **set** (kiểm tra "đã có chưa", đếm giá trị phân biệt) và phần nào
cần **list** (giữ thứ tự xuất hiện). Đọc dữ liệu bằng `input()` **không kèm lời nhắc**.
''',
             starter=r'''
buoi1 = input().split()
buoi2 = input().split()

# Viết phần còn lại ở đây
''',
             solution=r'''
buoi1 = input().split()
buoi2 = input().split()

tap2 = set(buoi2)                     # kiểm tra "có đi buổi 2 không" thật nhanh
print(len(set(buoi1) | tap2))         # hợp của hai tập = đi ít nhất một buổi

da_gap = set()                        # các mã của buổi 1 đã xét
ca_hai = []                           # list để giữ thứ tự xuất hiện
chi_buoi1 = []
for ma in buoi1:
    if ma not in da_gap:
        da_gap.add(ma)
        if ma in tap2:
            ca_hai.append(ma)
        else:
            chi_buoi1.append(ma)

if len(ca_hai) == 0:
    print("Khong co")
else:
    print(" ".join(ca_hai))

if len(chi_buoi1) == 0:
    print("Khong co")
else:
    print(" ".join(chi_buoi1))
''',
             hints=[r'''Dòng 1: số giá trị phân biệt của cả hai buổi là `len(set(buoi1) | set(buoi2))`, hoặc gộp hai list rồi lấy `len(set(...))`.''',
                    r'''Dòng 2 và 3 cần giữ thứ tự nên phải duyệt `buoi1` bằng vòng `for` và `append` vào list; dùng thêm một set `da_gap` để mỗi mã chỉ được xét một lần.''',
                    r'''Với mỗi mã chưa gặp: nếu `ma in set(buoi2)` thì cho vào list "cả hai", ngược lại cho vào list "chỉ buổi 1". In list bằng `" ".join(...)`, list rỗng thì in `Khong co`.'''],
             tests=[dict(stdin="sv03 sv01 sv03 sv02\nsv02 sv04 sv03 sv03\n", stdout="4\nsv03 sv02\nsv01\n"),
                    dict(stdin="a\na\n", stdout="1\na\nKhong co\n"),
                    dict(stdin="a b c\nd e\n", stdout="5\nKhong co\na b c\n"),
                    dict(stdin="x x x\nx\n", stdout="1\nx\nKhong co\n"),
                    dict(stdin="an binh chi dung\ndung chi binh an\n", stdout="4\nan binh chi dung\nKhong co\n"),
                    dict(stdin="m1 m2 m1 m3 m2\nm3 m5\n", stdout="4\nm3\nm1 m2\n")]),
    ],
)
