from genlib import run, options

BANK = dict(
    topic="dict",
    recap=r'''
**Dictionary** là tập hợp các cặp **key: value**, mỗi key là **duy nhất**; viết `{key: value, ...}`.
Truy cập bằng **key**, không có chỉ số nguyên. Key phải là kiểu **hashable** (bất biến: `str`, `int`,
`tuple`...), value thì kiểu gì cũng được, kể cả list hay dict khác.

| Thao tác | Ý nghĩa |
|---|---|
| `d[k]` | Lấy value của key `k`; key không có → `KeyError` |
| `d[k] = v` | Key chưa có thì **thêm**, đã có thì **cập nhật** |
| `d.get(k)` / `d.get(k, mac_dinh)` | Như `d[k]` nhưng key không có thì trả `None` / `mac_dinh` |
| `k in d` | Kiểm tra **key** (không kiểm tra value) |
| `d.update({...})`, `d.pop(k, mac_dinh)` | Thêm/cập nhật nhiều cặp; xoá key và trả về value |
| `d.keys()`, `d.values()`, `d.items()` | Iterable của key, value, cặp `(key, value)` |

**Dict làm bộ tích luỹ**: `dem[x] = dem.get(x, 0) + 1` để đếm tần suất. `for k in d` duyệt **key**;
`for k, v in d.items()` duyệt cả hai. Từ Python 3.7 dict giữ **thứ tự chèn**.

**Iterable, iterator.** *Sequence* (list, tuple, str, range) có `len()` và chỉ số. *Iterable* là mọi
thứ tạo được iterator bằng `iter()`, nên `for` duyệt được (dict, set cũng là iterable). *Iterator*
cho phần tử kế tiếp bằng `next()`; hết phần tử thì ném `StopIteration`.

**Set** là tập hợp **không thứ tự, không trùng**: `{1, 2}` hoặc `set(...)`; `set()` là set rỗng
(còn `{}` là dict rỗng). `add`, `remove`, `in`; không có chỉ số. In set thì dùng `sorted(s)` để có
thứ tự ổn định.

| | List | Tuple | Dict | Set |
|---|---|---|---|---|
| Thứ tự | Có | Có | Theo thứ tự chèn | Không |
| Trùng lặp | Được | Được | Key duy nhất | Không |
| Truy cập | Chỉ số | Chỉ số | Key | Chỉ `in` |
| Dùng khi | Dãy thay đổi | Gói cố định | Tra cứu theo key | Loại trùng, kiểm tra thuộc |
''',
    examples=[
        dict(title="Truy vết một dictionary qua nhiều lệnh", md=r'''
**Đề:** đoạn code sau in ra gì?

```python
d = {"bút": 3}
d["vở"] = 2
d["bút"] = d["bút"] + 4
x = d.pop("vở")
print(d, x, d.get("vở", 0), len(d))
```

**Cách làm:** ghi lại dict sau mỗi lệnh.

| Sau lệnh | `d` | Ghi chú |
|---|---|---|
| `d["vở"] = 2` | `{'bút': 3, 'vở': 2}` | key mới → thêm |
| `d["bút"] = d["bút"] + 4` | `{'bút': 7, 'vở': 2}` | key đã có → cập nhật |
| `x = d.pop("vở")` | `{'bút': 7}` | xoá key và trả về value: `x = 2` |

`d.get("vở", 0)` không còn key nên trả về giá trị mặc định `0`; `len(d)` là `1`.

**Đáp án:** `{'bút': 7} 2 0 1`.
'''),
        dict(title="Dict làm bộ tích luỹ: cộng tiền theo mặt hàng", md=r'''
**Đề:** đoạn code sau in ra gì?

```python
don = [("bút", 5), ("vở", 12), ("bút", 3)]
tong = {}
for ten, tien in don:
    tong[ten] = tong.get(ten, 0) + tien
print(tong)
```

**Cách làm:** mỗi key là một "ngăn cộng dồn"; `get(ten, 0)` lo lần đầu gặp.

| Lượt | `ten`, `tien` | `tong.get(ten, 0)` | `tong` sau lượt |
|---|---|---|---|
| 1 | `"bút"`, 5 | 0 | `{'bút': 5}` |
| 2 | `"vở"`, 12 | 0 | `{'bút': 5, 'vở': 12}` |
| 3 | `"bút"`, 3 | 5 | `{'bút': 8, 'vở': 12}` |

**Đáp án:** `{'bút': 8, 'vở': 12}`. Thứ tự in là thứ tự key được thêm lần đầu.
'''),
        dict(title="Chọn đúng cấu trúc dữ liệu cho từng yêu cầu", md=r'''
**Đề:** với mỗi yêu cầu, nên dùng list, tuple, dict hay set?

1. Lưu điểm của từng sinh viên để tra theo mã sinh viên.
2. Lưu thứ tự các bài hát trong playlist, có thể thêm bớt.
3. Biết nhanh một mã sinh viên đã điểm danh hay chưa, không cần thứ tự.
4. Hàm trả về cùng lúc giá trị nhỏ nhất và lớn nhất.

**Cách làm:** hỏi ba câu: cần tra theo *tên/khoá* không? cần *giữ thứ tự* không? có được *trùng* không?

| Yêu cầu | Câu hỏi then chốt | Chọn |
|---|---|---|
| 1 | Tra theo mã → cần key | **dict** `{mã: điểm}` |
| 2 | Giữ thứ tự, thay đổi được | **list** |
| 3 | Chỉ hỏi "có thuộc không", không trùng | **set** |
| 4 | Gói cố định hai giá trị | **tuple** `(min, max)` |
'''),
    ],
    questions=[
        # ---------------- Mức 1: cơ bản ----------------
        dict(id="bk-dict-001", topic="dict", type="concept", level=1,
             q="Theo slide, **dictionary** là gì?",
             options=["Tập hợp các cặp `key: value`, trong đó mỗi key là duy nhất",
                      "Dãy có thứ tự các phần tử, truy cập bằng chỉ số nguyên từ 0",
                      "Tập hợp các phần tử không trùng, chỉ hỗ trợ kiểm tra thuộc",
                      "Dãy bất biến các giá trị, thường dùng để lưu toạ độ"], answer=0,
             explain=r'''Dict ánh xạ key → value, mỗi key xuất hiện một lần. Ba phương án còn lại lần lượt mô tả list, set và tuple.'''),
        dict(id="bk-dict-002", topic="dict", type="concept", level=1,
             q="Trong một dictionary `d`, ta lấy một value bằng cách nào?",
             options=["Dùng key của nó: `d[key]`",
                      "Dùng chỉ số nguyên: `d[0]`, `d[1]`, ...",
                      "Dùng phương thức `d.index(value)`",
                      "Phải duyệt toàn bộ dict vì không truy cập trực tiếp được"], answer=0,
             check=r'''
d = {"Toán": 8.5}
if d["Toán"] == 8.5:
    print("Dùng key của nó: `d[key]`")
''',
             explain=r'''Dict không phải sequence nên không có chỉ số nguyên; giá trị được tra trực tiếp bằng key, rất nhanh.'''),
        dict(id="bk-dict-003", topic="dict", type="concept", level=1,
             q="Theo slide, vì sao nên dùng dictionary?",
             options=["Để gắn nhãn dữ liệu bằng tên có nghĩa và tra cứu nhanh theo key",
                      "Để dữ liệu tự động được sắp xếp theo value",
                      "Để lưu được nhiều phần tử trùng nhau hơn list",
                      "Để không bao giờ bị lỗi khi truy cập key không tồn tại"], answer=0,
             explain=r'''Slide nêu ba lý do: gán nhãn bằng tên có nghĩa, tra cứu nhanh theo key, phù hợp dữ liệu dạng cặp. Truy cập key không có bằng `d[k]` vẫn gây `KeyError`.'''),
        dict(id="bk-dict-004", topic="dict", type="concept", level=1,
             q="Theo slide, **set** là gì?",
             options=["Tập hợp các phần tử không có thứ tự và không trùng nhau",
                      "Dãy có thứ tự cho phép phần tử trùng nhau",
                      "Tập hợp các cặp key: value",
                      "Dãy bất biến có thứ tự, truy cập bằng chỉ số"], answer=0,
             check=r'''
s = {3, 1, 3}
if len(s) == 2:
    print("Tập hợp các phần tử không có thứ tự và không trùng nhau")
''',
             explain=r'''Slide mô tả set "giống list nhưng không có vị trí và không lặp lại, giống dict nhưng chỉ có khoá".'''),
        dict(id="bk-dict-005", topic="dict", type="concept", level=1,
             q="Với dict `d`, `d.items()` trả về gì?",
             options=["Một iterable gồm các tuple `(key, value)`",
                      "Một list chỉ gồm các key",
                      "Một list chỉ gồm các value",
                      "Số cặp key: value có trong `d`"], answer=0,
             check=r'''
d = {"a": 1, "b": 2}
if list(d.items()) == [("a", 1), ("b", 2)]:
    print("Một iterable gồm các tuple `(key, value)`")
''',
             explain=r'''`items()` cho từng cặp `(key, value)`, nên viết được `for k, v in d.items():`. Key là `keys()`, value là `values()`, số cặp là `len(d)`.'''),
        dict(id="bk-dict-006", topic="dict", type="concept", level=1,
             q="Theo slide, set hữu ích nhất cho việc nào?",
             options=["Loại bỏ phần tử trùng và kiểm tra nhanh một phần tử có thuộc tập hay không",
                      "Lưu dữ liệu cần giữ đúng thứ tự xuất hiện",
                      "Tra cứu value theo key",
                      "Truy cập phần tử theo chỉ số"], answer=0,
             explain=r'''Bảng so sánh của slide ghi set "dùng khi: loại bỏ trùng, kiểm tra thuộc nhanh". Set không giữ thứ tự và không có chỉ số.'''),
        dict(id="bk-dict-007", topic="dict", type="concept", level=1,
             q="Theo các ví dụ đời thực trong slide, dữ liệu nào thường được biểu diễn bằng **dictionary**?",
             options=["Dữ liệu JSON nhận về từ một API",
                      "Toạ độ GPS (vĩ độ, kinh độ) của một địa điểm",
                      "Hàng đợi các công việc cần xử lý lần lượt",
                      "Playlist bài hát theo thứ tự phát"], answer=0,
             explain=r'''Slide ví dict như "từ điển, dữ liệu JSON trong API". Toạ độ là tuple, hàng đợi và playlist là list.'''),
        dict(id="bk-dict-008", topic="dict", type="concept", level=1,
             q="Cách viết nào tạo một dictionary có **hai** cặp key: value?",
             options=['`{"a": 1, "b": 2}`', '`{"a", 1, "b", 2}`', '`["a": 1, "b": 2]`', '`("a": 1, "b": 2)`'],
             answer=0,
             check=r'''
d = {"a": 1, "b": 2}
s = {"a", 1, "b", 2}
if type(d) is dict and len(d) == 2 and type(s) is set:
    print('`{"a": 1, "b": 2}`')
''',
             explain=r'''Dict dùng ngoặc nhọn và dấu hai chấm giữa key và value. `{"a", 1, "b", 2}` không có dấu hai chấm nên là một **set** 4 phần tử; hai cách cuối sai cú pháp.'''),
        dict(id="bk-dict-009", topic="dict", type="concept", level=1,
             q='Muốn thêm cặp key `"nam"` với value `3` vào dict `d`, viết thế nào?',
             options=['`d["nam"] = 3`', '`d.append("nam", 3)`', '`d.add("nam", 3)`', '`d.insert("nam", 3)`'],
             answer=0,
             check=r'''
d = {}
d["nam"] = 3
if d == {"nam": 3} and not hasattr(d, "append") and not hasattr(d, "add"):
    print('`d["nam"] = 3`')
''',
             explain=r'''Gán theo key: key chưa có thì được thêm, đã có thì bị cập nhật. Dict không có `append`, `add` hay `insert` (đó là phương thức của list và set).'''),
        dict(id="bk-dict-010", topic="dict", type="concept", level=1,
             q="Theo slide, **iterable** là gì?",
             options=["Kiểu dữ liệu tạo được iterator bằng `iter()`, nhờ đó duyệt được bằng `for`",
                      "Kiểu dữ liệu bắt buộc phải có chỉ số nguyên và `len()`",
                      "Một hàm trả về phần tử kế tiếp của list",
                      "Kiểu dữ liệu chỉ chứa các số"], answer=0,
             check=r'''
it1 = iter({"a": 1})
it2 = iter({5})
if next(it1) == "a" and next(it2) == 5:
    print("Kiểu dữ liệu tạo được iterator bằng `iter()`, nhờ đó duyệt được bằng `for`")
''',
             explain=r'''Iterable chỉ cần `iter()` dùng được. Dict và set không có chỉ số nhưng vẫn là iterable. "Có chỉ số và `len()`" là đặc điểm của sequence.'''),
        dict(id="bk-dict-011", topic="dict", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"Toán": 8, "Lý": 7}
print(d["Lý"])
''',
             options=["7", "8", "Lý", "Lỗi KeyError"], answer=0, verify="stdout",
             explain=r'''`d["Lý"]` tra value của key `"Lý"`, là `7`.'''),
        dict(id="bk-dict-012", topic="dict", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"a": 1}
d["b"] = 2
print(len(d), d)
''',
             options=["2 {'a': 1, 'b': 2}", "1 {'a': 1, 'b': 2}", "2 {'b': 2, 'a': 1}", "4 {'a': 1, 'b': 2}"],
             answer=0, verify="stdout",
             explain=r'''Gán key mới thì thêm cặp mới vào **cuối** (giữ thứ tự chèn). `len` đếm số **cặp**, không đếm riêng key và value, nên là `2`.'''),
        dict(id="bk-dict-013", topic="dict", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(len({3, 1, 3, 2}), len([3, 1, 3, 2]))
''',
             options=["3 4", "4 4", "3 3", "4 3"], answer=0, verify="stdout",
             explain=r'''Set tự bỏ phần tử trùng nên `{3, 1, 3, 2}` chỉ còn 3 phần tử. List giữ nguyên cả bốn.'''),
        dict(id="bk-dict-014", topic="dict", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"x": 10, "y": 20}
print(list(d.keys()), list(d.values()))
''',
             options=["['x', 'y'] [10, 20]", "[10, 20] ['x', 'y']", "['x', 10] ['y', 20]",
                      "[('x', 10), ('y', 20)] [10, 20]"], answer=0, verify="stdout",
             explain=r'''`keys()` cho các key, `values()` cho các value, cùng theo thứ tự chèn. `[('x', 10), ...]` là kết quả của `list(d.items())`.'''),
        dict(id="bk-dict-015", topic="dict", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"An": 7}
d["An"] = 9
print(d)
''',
             options=["{'An': 9}", "{'An': 7, 'An': 9}", "{'An': [7, 9]}", "{'An': 7}"], answer=0, verify="stdout",
             explain=r'''Key là duy nhất: gán vào key đã có thì **thay** value cũ, không tạo cặp thứ hai và không gộp thành list.'''),
        dict(id="bk-dict-016", topic="dict", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {1: "một", 2: "hai"}
print(d[2], 1 in d)
''',
             options=["hai True", "một True", "hai False", "Lỗi KeyError"], answer=0, verify="stdout",
             explain=r'''Ở đây key là số nguyên nên `d[2]` tra **key** `2`, không phải chỉ số: kết quả `"hai"`. `1 in d` kiểm tra key `1`, có tồn tại.'''),
        dict(id="bk-dict-017", topic="dict", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
for k, v in {"a": 1, "b": 2}.items():
    print(k * v)
''',
             options=["a\nbb", "a1\nb2", "1\n2", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''Mỗi lượt `k` là key (chuỗi), `v` là value (số). Chuỗi nhân số nguyên là lặp chuỗi: `"a" * 1` là `a`, `"b" * 2` là `bb`.'''),
        # ---------------- Mức 2: vận dụng ----------------
        dict(id="bk-dict-018", topic="dict", type="concept", level=2,
             q="Vì sao list **không** dùng làm key của dictionary được, còn tuple thì được?",
             options=["Key phải là kiểu hashable (bất biến); list thay đổi được nên không hashable, còn tuple thì bất biến",
                      "Vì list có thể rỗng, còn tuple luôn có ít nhất một phần tử",
                      "Vì list chứa được nhiều kiểu dữ liệu, còn tuple chỉ chứa một kiểu",
                      "Vì list luôn dài hơn tuple nên tốn quá nhiều bộ nhớ"], answer=0,
             check=r'''
d = {(1, 2): "ok"}
try:
    d[[1, 2]] = "x"
    duoc = True
except TypeError:
    duoc = False
if not duoc and d[(1, 2)] == "ok":
    print("Key phải là kiểu hashable (bất biến); list thay đổi được nên không hashable, còn tuple thì bất biến")
''',
             explain=r'''Slide ghi: key phải là kiểu hashable như `str`, `int`, `tuple`. Dùng list làm key gây `TypeError: unhashable type: 'list'`.'''),
        dict(id="bk-dict-019", topic="dict", type="concept", level=2,
             q="Phát biểu nào **sai** về dictionary?",
             options=["Hai key khác nhau không thể có cùng một value",
                      "Mỗi key trong một dict là duy nhất",
                      "Value có thể là list hoặc một dict khác",
                      "Gán vào một key đã có sẽ thay value cũ"], answer=0,
             check=r'''
d = {"An": 9, "Bình": 9, "Chi": [1, 2], "Dung": {"x": 1}}
d["An"] = 10
if len(d) == 4 and d["Bình"] == 9 and d["An"] == 10:
    print("Hai key khác nhau không thể có cùng một value")
''',
             explain=r'''Chỉ **key** phải duy nhất; value thì trùng thoải mái, ví dụ hai bạn cùng được 9 điểm: `{"An": 9, "Bình": 9}`.'''),
        dict(id="bk-dict-020", topic="dict", type="concept", level=2,
             q="Với key `k` **không có** trong dict `d`, `d[k]` và `d.get(k)` khác nhau thế nào?",
             options=["`d[k]` gây `KeyError`, còn `d.get(k)` trả về `None`",
                      "Cả hai đều trả về `None`",
                      "Cả hai đều gây `KeyError`",
                      "`d[k]` trả về `None`, còn `d.get(k)` gây `KeyError`"], answer=0,
             check=r'''
d = {}
try:
    d["k"]
    loi = False
except KeyError:
    loi = True
if loi and d.get("k") is None:
    print("`d[k]` gây `KeyError`, còn `d.get(k)` trả về `None`")
''',
             explain=r'''`get` là cách tra cứu an toàn; có thể truyền giá trị mặc định khác `None`, ví dụ `d.get(k, 0)`.'''),
        dict(id="bk-dict-021", topic="dict", type="concept", level=2,
             q="Theo slide, **iterator** khác **sequence** ở điểm nào?",
             options=["Iterator chỉ cho phần tử kế tiếp bằng `next()`, không biết trước số phần tử và không truy cập \"nhảy cóc\" theo chỉ số",
                      "Iterator luôn có `len()` và chỉ số, còn sequence thì không",
                      "Iterator chỉ dùng được với số, còn sequence dùng được với mọi kiểu",
                      "Iterator là một list đã được sắp xếp tăng dần"], answer=0,
             explain=r'''Slide: sequence có `len()` và indexing (biết trước số phần tử, truy cập ngẫu nhiên); iterator có `next()`, không biết trước kích thước, không "nhảy cóc".'''),
        dict(id="bk-dict-022", topic="dict", type="concept", level=2,
             q="Theo slide, vòng `for x in it:` hoạt động thế nào ở bên trong?",
             options=["Gọi `iter(it)` để lấy iterator, rồi gọi `next()` lần lượt cho tới khi gặp `StopIteration` thì dừng",
                      "Tính `len(it)` rồi lặp đúng chừng đó lần theo chỉ số",
                      "Sao chép `it` thành một list rồi duyệt list đó",
                      "Gọi `it.pop()` liên tục cho tới khi `it` rỗng"], answer=0,
             check=r'''
it = iter({"a": 1, "b": 2})
ds = []
while True:
    try:
        ds.append(next(it))
    except StopIteration:
        break
if ds == ["a", "b"]:
    print("Gọi `iter(it)` để lấy iterator, rồi gọi `next()` lần lượt cho tới khi gặp `StopIteration` thì dừng")
''',
             explain=r'''Slide Bài 11a viết lại `for x in iterable` bằng `while True` với `iter`, `next` và bắt `StopIteration`. Nhờ vậy `for` chạy được cả với dict và set, vốn không có chỉ số.'''),
        dict(id="bk-dict-023", topic="dict", type="concept", level=2,
             q="Theo slide, cách duyệt các **key** của dict `d` nào được khuyến nghị?",
             options=["`for key in d:`",
                      "`for key in d.keys():` (bắt buộc phải gọi `keys()`)",
                      "`for i in range(len(d)):` rồi lấy `d[i]`",
                      "`for key in d.items():`"], answer=0,
             explain=r'''Slide ghi `for key in d:` là cách khuyến nghị; `for key in d.keys():` vẫn chạy nhưng "không cần thiết". `d[i]` tra key `i` chứ không phải chỉ số; `items()` cho cặp chứ không cho key.'''),
        dict(id="bk-dict-024", topic="dict", type="concept", level=2,
             q="Cần đếm mỗi từ xuất hiện bao nhiêu lần trong một bài văn. Cấu trúc nào phù hợp nhất để lưu kết quả?",
             options=["Dict: từ là key, số lần xuất hiện là value",
                      "Set gồm các từ của bài văn",
                      "List gồm các từ theo thứ tự xuất hiện",
                      "Tuple gồm các từ của bài văn"], answer=0,
             explain=r'''Cần ánh xạ "từ → số lần" nên dùng dict làm bộ tích luỹ. Set chỉ biết từ nào có mặt, mất số lần; list và tuple không tra cứu theo từ được.'''),
        dict(id="bk-dict-025", topic="dict", type="concept", level=2,
             q="Phát biểu nào đúng về **thứ tự** khi duyệt dict và set?",
             options=["Dict duyệt theo thứ tự key được chèn (Python ≥ 3.7), còn set không đảm bảo thứ tự",
                      "Cả hai đều luôn duyệt theo thứ tự tăng dần",
                      "Dict duyệt theo value tăng dần, còn set theo thứ tự chèn",
                      "Cả hai đều duyệt ngẫu nhiên, mỗi lần chạy một khác"], answer=0,
             check=r'''
d = {"b": 1, "a": 2}
if list(d) == ["b", "a"]:
    print("Dict duyệt theo thứ tự key được chèn (Python ≥ 3.7), còn set không đảm bảo thứ tự")
''',
             explain=r'''Bảng của slide: dict "có (theo thứ tự chèn, từ Python 3.7)", set "không". Vì vậy khi in set nên dùng `sorted(s)`.'''),
        dict(id="bk-dict-026", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
nhom = {}
for tu in ["an", "bo", "anh", "ca", "ba"]:
    nhom[tu[0]] = nhom.get(tu[0], []) + [tu]
print(nhom["a"], len(nhom))
''',
             options=["['an', 'anh'] 3", "['an', 'anh'] 5", "['anh'] 3", "['a', 'a'] 3"], answer=0, verify="stdout",
             explain=r'''Key là chữ cái đầu, value là list các từ. `get(tu[0], [])` trả về list cũ (hoặc `[]` lần đầu) rồi nối thêm từ mới. Có 3 chữ cái đầu khác nhau: `a`, `b`, `c`.'''),
        dict(id="bk-dict-027", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"a": 5, "b": 2, "c": 8}
print(max(d), max(d.values()))
''',
             options=["c 8", "8 8", "c c", "a 5"], answer=0, verify="stdout",
             explain=r'''Duyệt một dict là duyệt **key**, nên `max(d)` so các chuỗi `"a"`, `"b"`, `"c"` và cho `c`. Muốn value lớn nhất phải viết `max(d.values())`.'''),
        dict(id="bk-dict-028", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"x": 1, "y": 2}
d.pop("x")
d["z"] = 3
print(list(d))
''',
             options=["['y', 'z']", "[2, 3]", "[('y', 2), ('z', 3)]", "['x', 'y', 'z']"], answer=0, verify="stdout",
             explain=r'''`list(d)` cho list các **key** theo thứ tự chèn. `"x"` đã bị `pop`, `"z"` được thêm vào cuối.'''),
        dict(id="bk-dict-029", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
da_gap = set()
dem = 0
for x in [5, 3, 5, 7, 3, 5]:
    if x in da_gap:
        dem += 1
    da_gap.add(x)
print(dem, len(da_gap))
''',
             options=["3 3", "2 3", "3 6", "0 3"], answer=0, verify="stdout",
             explain=r'''`dem` tăng mỗi khi gặp lại một giá trị đã thấy: lần thứ hai của 5, lần thứ hai của 3, lần thứ ba của 5, tổng 3 lần. Set chỉ giữ 3 giá trị phân biệt. Ra `2` là đếm số **giá trị** bị trùng thay vì số **lần** gặp lại.'''),
        dict(id="bk-dict-030", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"An": [8, 9], "Bình": [7]}
d["Bình"].append(10)
print(d["Bình"], len(d))
''',
             options=["[7, 10] 2", "[7] 2", "[7, 10] 3", "Lỗi AttributeError"], answer=0, verify="stdout",
             explain=r'''`d["Bình"]` là chính list `[7]` nằm trong dict, `append` sửa list đó tại chỗ. Số cặp key: value vẫn là 2.'''),
        dict(id="bk-dict-031", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"a": 1, "b": 2}
for k in d:
    d[k] = d[k] * 10
print(d)
''',
             options=["{'a': 10, 'b': 20}", "{'a': 1, 'b': 2}", "{10: 'a', 20: 'b'}", "Lỗi TypeError"],
             answer=0, verify="stdout",
             explain=r'''Duyệt key rồi gán `d[k] = ...` là cập nhật value của key đã có, nên dict bị sửa thật (khác với gán lại biến vòng lặp). Key giữ nguyên.'''),
        dict(id="bk-dict-032", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
ten = ["An", "Bình", "An", "Chi"]
print(len(ten), len(set(ten)), sorted(set(ten))[0])
''',
             options=["4 3 An", "4 4 An", "3 3 An", "4 3 Bình"], answer=0, verify="stdout",
             explain=r'''List có 4 phần tử; set bỏ một `"An"` trùng nên còn 3. Set không có chỉ số, nhưng `sorted(set(...))` là list nên lấy `[0]` được: `An` đứng đầu theo thứ tự chữ cái.'''),
        dict(id="bk-dict-033", topic="dict", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
d = {"a": 1}
print(d.get("b") + 1)
''',
             options=["Lỗi TypeError", "Lỗi KeyError", "In ra: 1", "In ra: None"], answer=0,
             verify="error:TypeError",
             explain=r'''`get` không gây `KeyError` mà trả về `None`; lỗi xảy ra ở bước sau: `None + 1` là `TypeError`. Muốn coi key thiếu là 0 thì viết `d.get("b", 0) + 1`.'''),
        dict(id="bk-dict-034", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
diem = {"An": 8, "Bình": 6, "Chi": 9}
dat = [t for t, d in diem.items() if d >= 7]
print(dat)
''',
             options=["['An', 'Chi']", "[8, 9]", "['Chi', 'An']", "[('An', 8), ('Chi', 9)]"], answer=0, verify="stdout",
             explain=r'''Mỗi cặp `(key, value)` của `items()` được mở gói thành `t`, `d`; giữ lại **tên** `t` của những bạn có điểm từ 7 trở lên, theo thứ tự chèn.'''),
        dict(id="bk-dict-035", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {}
d[(1, 2)] = "A"
d[(2, 1)] = "B"
d[(1, 2)] = "C"
print(d[(1, 2)], len(d))
''',
             options=["C 2", "A 2", "C 3", "A 3"], answer=0, verify="stdout",
             explain=r'''Tuple làm key được. `(1, 2)` và `(2, 1)` là hai key khác nhau vì tuple có thứ tự. Gán lần ba vào `(1, 2)` chỉ cập nhật value, nên vẫn có 2 key.'''),
        dict(id="bk-dict-036", topic="dict", type="concept", level=2,
             q="Vì sao slide khuyên dùng **set** thay cho list khi chỉ cần trả lời \"giá trị x có trong tập hay không\"?",
             options=["Vì set không chứa phần tử trùng và kiểm tra thuộc nhanh, không phải duyệt lần lượt như list",
                      "Vì set giữ đúng thứ tự thêm vào nên dễ tìm hơn",
                      "Vì set cho phép truy cập phần tử bằng chỉ số như `s[0]`",
                      "Vì list không hỗ trợ toán tử `in`"], answer=0,
             explain=r'''Bảng so sánh trong slide ghi set dùng để "loại bỏ trùng, kiểm tra thuộc nhanh". List vẫn dùng được `in`, chỉ là phải so sánh lần lượt từng phần tử. Set không có thứ tự và không có chỉ số.'''),
        dict(id="bk-dict-037", topic="dict", type="concept", level=3,
             q="Lệnh nào sau đây gây lỗi `TypeError`?",
             options=['`d = {[1, 2]: "a"}`', '`d = {(1, 2): "a"}`', '`d = {"a": [1, 2]}`', "`s = {(1, 2), (3, 4)}`"], answer=0,
             check=r'''
for ten, ma in [('`d = {[1, 2]: "a"}`', 'd = {[1, 2]: "a"}'), ('`d = {(1, 2): "a"}`', 'd = {(1, 2): "a"}'),
                ('`d = {"a": [1, 2]}`', 'd = {"a": [1, 2]}'), ("`s = {(1, 2), (3, 4)}`", "s = {(1, 2), (3, 4)}")]:
    try:
        exec(ma)
    except TypeError:
        print(ten)
''',
             explain=r'''Key của dict (và phần tử của set) phải **hashable**, tức không đổi được. List thay đổi được nên không làm key được: `TypeError: unhashable type: 'list'`. Tuple làm key được; còn **value** thì kiểu gì cũng được, kể cả list.'''),
        dict(id="bk-dict-038", topic="dict", type="concept", level=3,
             q="Đã duyệt hết một iterator `it` bằng `for x in it:`. Muốn duyệt lại từ đầu thì làm thế nào?",
             options=["Gọi `iter(...)` trên iterable ban đầu để có một iterator mới, rồi duyệt iterator mới đó",
                      "Viết lại `for x in it:` lần nữa, iterator sẽ tự quay về đầu",
                      "Gọi `next(it)` một lần để đưa iterator về phần tử đầu tiên",
                      "Không thể duyệt lại, kể cả với iterable ban đầu"], answer=0,
             check=r'''
ds = [1, 2]
it = iter(ds)
lan1 = list(it)
lan2 = list(it)
moi = list(iter(ds))
if lan1 == [1, 2] and lan2 == [] and moi == [1, 2]:
    print("Gọi `iter(...)` trên iterable ban đầu để có một iterator mới, rồi duyệt iterator mới đó")
''',
             explain=r'''Iterator chỉ đi tới, không quay lại và không "nhảy cóc". Đi hết rồi thì `next(it)` ném `StopIteration` và một vòng `for` mới trên `it` không chạy lượt nào. Iterable (list, dict, chuỗi) thì tạo được iterator mới bất cứ lúc nào.'''),
        dict(id="bk-dict-039", topic="dict", type="concept", level=3,
             q="Cần lưu điểm từng môn của mỗi sinh viên và tra nhanh theo mã sinh viên, rồi theo tên môn. Cách tổ chức nào phù hợp nhất?",
             options=["Dict: mã sinh viên → dict (tên môn → điểm)",
                      "List các list, mỗi list con là điểm của một sinh viên",
                      "Set các tuple `(mã, môn, điểm)`",
                      "Tuple các dict, mỗi dict là một môn học"], answer=0,
             explain=r'''Cả hai bước tra cứu đều theo **tên** (mã sinh viên, tên môn) nên dùng dict lồng nhau: `diem["S001"]["Toán"]`. List phải tra theo chỉ số hoặc duyệt tìm; set không tra theo key được; tuple không thêm sinh viên mới được.'''),
        dict(id="bk-dict-040", topic="dict", type="concept", level=3,
             q="Phát biểu nào **sai** về set?",
             options=["Set giữ phần tử theo thứ tự thêm vào, nên lấy được phần tử đầu tiên bằng `s[0]`",
                      "Gọi `s.add(x)` khi `x` đã có trong `s` thì `s` không thay đổi",
                      "Phần tử của set phải là kiểu hashable",
                      "Set là iterable nên duyệt được bằng vòng `for`"], answer=0,
             explain=r'''Set **không có thứ tự** và không hỗ trợ chỉ số: `s[0]` gây `TypeError`. Ba phát biểu còn lại đúng: thêm trùng bị bỏ qua, phần tử phải hashable, và `for x in s` chạy được.'''),
        dict(id="bk-dict-041", topic="dict", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
kho = {"bút": 5, "vở": 2}
don = [("bút", 3), ("thước", 1), ("vở", 2)]
for ten, sl in don:
    kho[ten] = kho.get(ten, 0) - sl
print(kho)
''',
             options=["{'bút': 2, 'vở': 0, 'thước': -1}", "{'bút': 2, 'thước': -1, 'vở': 0}",
                      "{'bút': 2, 'vở': 0}", "Lỗi KeyError"], answer=0, verify="stdout",
             explain=r'''`get("thước", 0)` trả về 0 nên không lỗi, và phép gán tạo key mới `'thước'` với value `-1`. Key mới được thêm vào **cuối** theo thứ tự chèn; cập nhật `'vở'` không làm đổi vị trí của nó.'''),
        dict(id="bk-dict-042", topic="dict", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"a": 1, "b": 2, "c": 1}
nguoc = {}
for k, v in d.items():
    nguoc[v] = k
print(nguoc)
''',
             options=["{1: 'c', 2: 'b'}", "{1: 'a', 2: 'b'}", "{1: ['a', 'c'], 2: ['b']}", "{'a': 1, 'b': 2, 'c': 1}"],
             answer=0, verify="stdout",
             explain=r'''Value `1` xuất hiện hai lần nên key `1` của `nguoc` được gán hai lần: lần đầu `'a'`, rồi bị ghi đè bằng `'c'`. Key của dict là duy nhất, gán lại chỉ cập nhật value.'''),
        dict(id="bk-dict-043", topic="dict", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = {"x": 1}
b = a
b["y"] = 2
c = dict(a)
c["z"] = 3
print(len(a), len(b), len(c))
''',
             options=["2 2 3", "1 2 3", "2 2 2", "1 1 3"], answer=0, verify="stdout",
             explain=r'''`b = a` không tạo dict mới: `a` và `b` là hai tên của **cùng** một dict, nên thêm `'y'` qua `b` thì `a` cũng thấy. `dict(a)` tạo **bản sao** nên thêm `'z'` vào `c` không ảnh hưởng `a`.'''),
        dict(id="bk-dict-044", topic="dict", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
it = iter("abc")
next(it)
print(list(it), list(it))
''',
             options=["['b', 'c'] []", "['a', 'b', 'c'] ['a', 'b', 'c']", "['b', 'c'] ['b', 'c']", "['a', 'b', 'c'] []"],
             answer=0, verify="stdout",
             explain=r'''`next(it)` đã lấy `'a'`. `list(it)` lần đầu lấy nốt `'b'`, `'c'` và đưa iterator tới cuối, nên lần thứ hai không còn gì: list rỗng.'''),
        dict(id="bk-dict-045", topic="dict", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = set("hello")
b = set("world")
print(sorted(a - b), len(a | b))
''',
             options=["['e', 'h'] 7", "['h', 'e'] 7", "['e', 'h'] 10", "['e', 'h', 'l'] 7"], answer=0, verify="stdout",
             explain=r'''`a = {h, e, l, o}` (chữ `l` trùng chỉ giữ một), `b = {w, o, r, l, d}`. `a - b` là các phần tử chỉ có trong `a`: `e`, `h`; `sorted` xếp theo thứ tự chữ cái. `a | b` có 7 phần tử khác nhau, không phải 4 + 5 = 9 hay 10.'''),
        dict(id="bk-dict-046", topic="dict", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
dem = {}
for ch in "mississippi":
    dem[ch] = dem.get(ch, 0) + 1
tot = ""
for k in dem:
    if tot == "" or dem[k] > dem[tot]:
        tot = k
print(tot, dem[tot])
''',
             options=["i 4", "s 4", "m 1", "i 11"], answer=0, verify="stdout",
             explain=r'''Tần suất: `m` 1, `i` 4, `s` 4, `p` 2, theo thứ tự chèn m, i, s, p. Vòng lặp chỉ đổi `tot` khi gặp số **lớn hơn hẳn**, nên khi tới `s` (cũng 4) thì vẫn giữ `i`.'''),
        dict(id="bk-dict-047", topic="dict", type="bug", level=3,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
d = {"a": 1, "b": 2}
for k in d:
    d[k + k] = 0
print(d)
''',
             options=["Lỗi RuntimeError vì dict thay đổi kích thước trong lúc đang được duyệt",
                      "In ra: {'a': 1, 'b': 2, 'aa': 0, 'bb': 0}",
                      "Vòng lặp chạy mãi vì luôn có key mới để duyệt",
                      "Lỗi KeyError vì key 'aa' chưa tồn tại"], answer=0, verify="error:RuntimeError",
             explain=r'''Python không cho thêm hay xoá key của một dict trong khi đang duyệt chính dict đó. Muốn làm vậy, hãy duyệt trên một bản sao các key: `for k in list(d):`. (Gán value cho key **đã có** thì vẫn được.)'''),
        dict(id="bk-dict-048", topic="dict", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
lop = {"A": {"An": 8, "Bo": 6}, "B": {"Chi": 9}}
tong = 0
dem = 0
for ten_lop in lop:
    for hs in lop[ten_lop]:
        tong += lop[ten_lop][hs]
        dem += 1
print(dem, tong / dem)
''',
             options=["3 7.666666666666667", "2 7.5", "3 23", "2 11.5"], answer=0, verify="stdout",
             explain=r'''Vòng ngoài duyệt key của dict ngoài (tên lớp), vòng trong duyệt key của dict trong (tên học sinh). Có 3 học sinh, tổng 23, trung bình `23 / 3`. Ra `2` là do chỉ đếm số lớp.'''),
    ],
    exercises=[
        dict(id="bk-dict-e01", topic="dict", level=1, mode="function",
             title="Tính tiền giỏ hàng",
             recap=r'''
Dict là bảng tra cứu **key → value**: `bang_gia["bút"]` lấy giá của bút. Tra một key **không có** sẽ gây
`KeyError`, nên trước khi tra hãy kiểm tra `key in d` (toán tử `in` kiểm tra **key**), hoặc dùng
`d.get(key, mặc_định)`.
''',
             example=r'''
Đếm có bao nhiêu món trong danh sách có mặt trong thực đơn:

```python
def dem_co_ban(thuc_don, ds_mon):
    dem = 0
    for mon in ds_mon:
        if mon in thuc_don:        # kiểm tra key trước khi dùng
            dem += 1
    return dem

print(dem_co_ban({"phở": 40000, "bún": 35000}, ["phở", "cơm", "bún"]))   # 2
```
''',
             statement=r'''
Viết hàm `tinh_gio_hang(bang_gia, gio_hang)`:

- `bang_gia` là dict ánh xạ tên món → đơn giá;
- `gio_hang` là list tên các món khách lấy (một món có thể xuất hiện nhiều lần).

Trả về tổng tiền. Món nào không có trong bảng giá thì **bỏ qua**.

Ví dụ: `tinh_gio_hang({"bút": 5000, "vở": 12000}, ["bút", "vở", "bút", "kẹo"])` trả về `22000`.
''',
             starter=r'''
def tinh_gio_hang(bang_gia, gio_hang):
    """Trả về tổng tiền của giỏ hàng, bỏ qua món không có trong bảng giá.

    Tham số:
        bang_gia (dict): tên món -> đơn giá.
        gio_hang (list): tên các món, có thể lặp lại.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def tinh_gio_hang(bang_gia, gio_hang):
    """Trả về tổng tiền của giỏ hàng, bỏ qua món không có trong bảng giá."""
    tong = 0
    for mon in gio_hang:
        if mon in bang_gia:
            tong += bang_gia[mon]
    return tong
''',
             hints=["Đây là mẫu tích luỹ: khởi tạo `tong = 0` rồi duyệt từng món trong giỏ.",
                    "Chỉ cộng khi `mon in bang_gia`, để món lạ không gây `KeyError`.",
                    "Có thể viết gọn bằng `tong += bang_gia.get(mon, 0)`."],
             tests=[dict(call='tinh_gio_hang({"bút": 5000, "vở": 12000}, ["bút", "vở", "bút", "kẹo"])', expect="22000"),
                    dict(call='tinh_gio_hang({"bút": 5000}, [])', expect="0"),
                    dict(call='tinh_gio_hang({}, ["bút"])', expect="0"),
                    dict(call='tinh_gio_hang({"a": 1, "b": 10}, ["b", "b", "b"])', expect="30"),
                    dict(call='tinh_gio_hang({"táo": 7000}, ["Táo", "táo"])', expect="7000",
                         label='tinh_gio_hang({"táo": 7000}, ["Táo", "táo"])  # key phân biệt hoa thường')]),
        dict(id="bk-dict-e02", topic="dict", level=2, mode="function",
             title="Đảo ngược dictionary",
             recap=r'''
Dict làm **bộ tích luỹ theo nhóm**: mỗi key là một nhóm, value là một list gom các phần tử của nhóm đó.
Gặp nhóm lần đầu thì phải tạo list rỗng trước rồi mới `append`.

Duyệt cả key lẫn value bằng `for k, v in d.items():`. Key của dict là duy nhất, nên khi nhiều key cũ
có cùng value thì phải **gom** chúng lại, không được gán đè.
''',
             example=r'''
Gom các từ theo độ dài:

```python
def theo_do_dai(ds):
    nhom = {}
    for tu in ds:
        n = len(tu)
        if n not in nhom:          # nhóm mới: tạo list rỗng
            nhom[n] = []
        nhom[n].append(tu)
    return nhom

print(theo_do_dai(["an", "bo", "anh"]))   # {2: ['an', 'bo'], 3: ['anh']}
```
''',
             statement=r'''
Viết hàm `dao_nguoc(d)` nhận dict `d` và trả về một dict **mới** ánh xạ mỗi value của `d` tới **list các
key** có value đó, mỗi list được sắp xếp tăng dần. Không được làm thay đổi `d`.

Ví dụ: `dao_nguoc({"An": "A", "Bo": "B", "Chi": "A"})` trả về `{"A": ["An", "Chi"], "B": ["Bo"]}`.
''',
             starter=r'''
def dao_nguoc(d):
    """Trả về dict mới: value -> list các key có value đó (đã sắp xếp tăng dần).

    Tham số:
        d (dict): dict có các value là kiểu hashable.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def dao_nguoc(d):
    """Trả về dict mới: value -> list các key có value đó (đã sắp xếp tăng dần)."""
    kq = {}
    for k, v in d.items():
        if v not in kq:
            kq[v] = []
        kq[v].append(k)
    for v in kq:
        kq[v].sort()          # chỉ sửa value của key đã có, không thêm key mới
    return kq
''',
             hints=["Duyệt `for k, v in d.items():` và gom `k` vào nhóm `v` của dict kết quả.",
                    "Gặp `v` lần đầu thì tạo `kq[v] = []` rồi mới `append(k)`.",
                    "Cuối cùng sắp xếp từng list bằng `kq[v].sort()`."],
             tests=[dict(call='dao_nguoc({"An": "A", "Bo": "B", "Chi": "A"})', expect='{"A": ["An", "Chi"], "B": ["Bo"]}'),
                    dict(call="dao_nguoc({})", expect="{}"),
                    dict(call='dao_nguoc({"x": 1})', expect='{1: ["x"]}'),
                    dict(call='dao_nguoc({"c": 1, "b": 1, "a": 1})', expect='{1: ["a", "b", "c"]}'),
                    dict(call='dao_nguoc({"a": 1, "b": 2})', expect='{1: ["a"], 2: ["b"]}'),
                    dict(setup='d = {"b": 1, "a": 1}', call="dao_nguoc(d)", after="d", expect='{"b": 1, "a": 1}',
                         label='d = {"b": 1, "a": 1}; dao_nguoc(d)  → d không bị thay đổi')]),
        dict(id="bk-dict-e03", topic="dict", level=3, mode="function",
             title="Gợi ý kết bạn",
             recap=r'''
Set hợp để tính toán trên **tập hợp không trùng**: `a | b` (hợp), `a & b` (giao), `a - b` (hiệu: có trong
`a` mà không có trong `b`). `set(ds)` tạo set từ một list; `s.add(x)` thêm một phần tử.

Thứ tự trong set không xác định, nên muốn trả về kết quả có thứ tự thì dùng `sorted(s)` (trả về list).
''',
             example=r'''
Tìm các môn mà An học nhưng Bình không học, theo thứ tự chữ cái:

```python
dang_ky = {"An": ["Toán", "Lý", "Hoá"], "Bình": ["Toán", "Văn"]}
chi_an = set(dang_ky["An"]) - set(dang_ky["Bình"])
print(sorted(chi_an))      # ['Hoá', 'Lý']
```
''',
             statement=r'''
Mạng xã hội lưu danh sách bạn bè bằng dict `ban_be`: mỗi người → list bạn của người đó.

Viết hàm `goi_y_ket_ban(ban_be, ten)` trả về list (sắp xếp tăng dần) những người là **bạn của bạn** của
`ten`, nhưng **chưa** là bạn của `ten` và **không phải** chính `ten`. Nếu `ten` không có trong `ban_be`
thì trả về list rỗng. Người có tên trong list bạn nhưng không phải key của `ban_be` được coi là không có bạn nào.

Ví dụ: với `ban_be = {"An": ["Bình", "Chi"], "Bình": ["An", "Dũng"], "Chi": ["An", "Dũng", "Em"]}`,
`goi_y_ket_ban(ban_be, "An")` trả về `["Dũng", "Em"]`.
''',
             starter=r'''
def goi_y_ket_ban(ban_be, ten):
    """Trả về list (đã sắp xếp) các bạn của bạn mà chưa là bạn của ten.

    Tham số:
        ban_be (dict): tên -> list tên bạn bè.
        ten (str): người cần gợi ý.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def goi_y_ket_ban(ban_be, ten):
    """Trả về list (đã sắp xếp) các bạn của bạn mà chưa là bạn của ten."""
    ban = set(ban_be.get(ten, []))
    ban_cua_ban = set()
    for b in ban:
        for bb in ban_be.get(b, []):
            ban_cua_ban.add(bb)
    goi_y = ban_cua_ban - ban - {ten}
    return sorted(goi_y)
''',
             hints=["Lấy tập bạn của `ten` bằng `set(ban_be.get(ten, []))` để không lỗi khi `ten` không có.",
                    "Duyệt từng người bạn `b`, thêm các bạn của `b` vào một set khác.",
                    "Bỏ đi những người đã là bạn và chính `ten` bằng phép hiệu `-`, rồi trả về `sorted(...)`."],
             tests=[dict(setup='bb = {"An": ["Bình", "Chi"], "Bình": ["An", "Dũng"], "Chi": ["An", "Dũng", "Em"], "Dũng": ["Bình", "Chi"], "Em": ["Chi"]}',
                         call='goi_y_ket_ban(bb, "An")', expect='["Dũng", "Em"]'),
                    dict(setup='bb = {"An": ["Bình", "Chi"], "Bình": ["An", "Dũng"], "Chi": ["An", "Dũng", "Em"], "Dũng": ["Bình", "Chi"], "Em": ["Chi"]}',
                         call='goi_y_ket_ban(bb, "Em")', expect='["An", "Dũng"]'),
                    dict(setup='bb = {"An": ["Bình", "Chi"], "Bình": ["An", "Dũng"], "Chi": ["An", "Dũng", "Em"], "Dũng": ["Bình", "Chi"], "Em": ["Chi"]}',
                         call='goi_y_ket_ban(bb, "Bình")', expect='["Chi"]'),
                    dict(setup='bb = {"An": ["Bình"]}', call='goi_y_ket_ban(bb, "Giang")', expect="[]",
                         label='goi_y_ket_ban({"An": ["Bình"]}, "Giang")  # người không có trong dict'),
                    dict(setup='bb = {"A": ["B"]}', call='goi_y_ket_ban(bb, "A")', expect="[]",
                         label='goi_y_ket_ban({"A": ["B"]}, "A")  # "B" không phải key'),
                    dict(setup='bb = {"A": ["B", "C"], "B": ["A", "C"], "C": ["A", "B"]}', call='goi_y_ket_ban(bb, "A")', expect="[]",
                         label="Ba người đều đã là bạn của nhau → không có gợi ý")]),
    ],
)


# ---- Hàm sinh câu hỏi số liệu ngẫu nhiên --------------------------------------

def gen_dem_tan_suat(rng):
    """Dict làm bộ đếm tần suất ký tự."""
    tu = rng.choice(["banana", "mississippi", "abracadabra", "hello", "committee", "bookkeeper", "programming", "assessment"])
    dem = {}
    for c in tu:
        dem[c] = dem.get(c, 0) + 1
    kieu = rng.choice(["mot", "len", "max"])
    if kieu == "mot":
        c = rng.choice(sorted(dem))
        tail = f'print(dem["{c}"], dem.get("z", 0))'
        sai = [f"{dem[c] - 1} 0", f"{dem[c] + 1} 0", f"{dem[c]} None", f"{len(tu)} 0", f"{dem[c]} 1", "Lỗi KeyError"]
        giai = f'Chữ `{c}` xuất hiện {dem[c]} lần. `"z"` không có trong dict nên `get("z", 0)` trả về giá trị mặc định 0, không gây lỗi.'
    elif kieu == "len":
        tail = "print(len(dem), len(tu))"
        sai = [f"{len(tu)} {len(tu)}", f"{len(dem)} {len(dem)}", f"{len(dem) + 1} {len(tu)}", f"{len(dem) - 1} {len(tu)}",
               f"{max(dem.values())} {len(tu)}"]
        giai = f"Mỗi ký tự **khác nhau** là một key, nên `len(dem)` = {len(dem)}; còn chuỗi có {len(tu)} ký tự."
    else:
        tail = "print(max(dem.values()), max(dem))"
        top, kmax = max(dem.values()), max(dem)
        best = [k for k in dem if dem[k] == top][0]
        sai = [f"{top} {best}", f"{kmax} {top}", f"{top - 1} {kmax}", f"{len(tu)} {kmax}", f"{top} {min(dem)}"]
        giai = (f"`max(dem.values())` là số lần xuất hiện lớn nhất ({top}). `max(dem)` so sánh các **key**, "
                f"tức các ký tự theo thứ tự chữ cái, nên ra `{kmax}`.")
    code = f'dem = {{}}\nfor c in "{tu}":\n    dem[c] = dem.get(c, 0) + 1\n{tail}'
    dung = run(code)
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=1, explain=giai)


def gen_get_mac_dinh(rng):
    """Tra cứu an toàn bằng get, có và không có giá trị mặc định."""
    keys = rng.sample(["An", "Bình", "Chi", "Dũng", "Em", "Giang"], 4)
    vals = rng.sample(range(5, 10), 3)
    d = dict(zip(keys[:3], vals))
    co, khong, md = rng.choice(keys[:3]), keys[3], rng.choice([0, -1, 10])
    code = f'diem = {d!r}\nprint(diem.get("{co}", {md}), diem.get("{khong}", {md}), diem.get("{khong}"))'
    dung = run(code)
    sai = [f"{d[co]} None None", f"{md} {md} None", f"{d[co]} {md} {md}", "Lỗi KeyError", f"{d[co]} 0 0",
           f"{co} {md} None", f"{d[co]} {md} 0"]
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=1,
                explain=(f'`"{co}"` có trong dict nên `get` trả về value `{d[co]}` (giá trị mặc định bị bỏ qua). '
                         f'`"{khong}"` không có: có giá trị mặc định thì trả về `{md}`, không có thì trả về `None`. `get` không bao giờ gây `KeyError`.'))


def gen_cap_nhat(rng):
    """Chuỗi thao tác thêm, ghi đè, xoá trên dict rồi hỏi kích thước và tổng."""
    d = {"a": rng.randint(1, 5), "b": rng.randint(1, 5)}
    lenh = []
    for _ in range(3):
        k, v = rng.choice("abcde"), rng.randint(1, 9)
        lenh.append(rng.choice([f'd["{k}"] = {v}', f'd.pop("{k}", None)', f'd.update({{"{k}": {v}}})']))
    than = "\n".join(lenh)
    code = f"d = {d!r}\n{than}\nprint(len(d), sum(d.values()))"
    dung = run(code)
    cuoi = run(f"d = {d!r}\n{than}\nprint(d)")
    L, S = map(int, dung.split())
    sai = [f"{L + 1} {S}", f"{L - 1} {S}", f"{L} {S + 1}", f"{len(d) + 3} {S}", f"{L} {S - 1}", f"{L + 1} {S + 2}"]
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2,
                explain=(f"Gán vào key chưa có thì **thêm** cặp mới, key đã có thì **ghi đè** value; `pop(k, None)` xoá key nếu có "
                         f"và không lỗi nếu không có. Sau các lệnh, `d = {cuoi}`."))


def gen_set(rng):
    """Khử trùng bằng set: kích thước, thứ tự sau khi sắp xếp, số phần tử thừa."""
    ds = [rng.randint(1, 6) for _ in range(rng.randint(6, 9))]
    L, U = len(ds), len(set(ds))
    kieu = rng.choice(["len", "sorted", "trung"])
    if kieu == "len":
        tail = "print(len(ds), len(set(ds)))"
        sai = [f"{U} {L}", f"{L} {L}", f"{L} {U + 1}", f"{L} {U - 1}", f"{L} {L - U}"]
        giai = f"List giữ cả phần tử trùng ({L} phần tử); set bỏ trùng nên chỉ còn {U} giá trị khác nhau."
    elif kieu == "sorted":
        tail = "print(sorted(set(ds)))"
        theo_lan_dau = list(dict.fromkeys(ds))
        sai = [str(sorted(ds)), str(theo_lan_dau), str(sorted(set(ds), reverse=True)), str(sorted(set(ds))[:-1]), str(ds)]
        giai = "`set(ds)` bỏ các giá trị trùng (và không có thứ tự); `sorted` trả về một **list** đã xếp tăng dần."
    else:
        tail = "print(len(ds) - len(set(ds)))"
        lap = sum(1 for v in set(ds) if ds.count(v) > 1)
        sai = [lap, U, L, L - U + 1, L - U - 1 if L - U > 0 else L + 1]
        giai = f"{L} − {U} = {L - U}: đó là số phần tử **thừa** do trùng lặp (không phải số giá trị bị lặp, là {lap})."
    code = f"ds = {ds}\n{tail}"
    dung = run(code)
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2, explain=giai)


def gen_in_key_value(rng):
    """Toán tử in trên dict kiểm tra key, không kiểm tra value."""
    tat_ca = ["x", "y", "z", "a", "b"]
    keys = rng.sample(tat_ca, 3)
    vals = rng.sample(range(1, 9), 3)
    d = dict(zip(keys, vals))
    v, k = rng.choice(vals), rng.choice(keys)
    vang = rng.choice([c for c in tat_ca if c not in keys])
    bieu_thuc = [f"{v} in d", f'"{k}" in d', f"{v} in d.values()", f'"{vang}" in d']
    rng.shuffle(bieu_thuc)
    code = f"d = {d!r}\nprint({', '.join(bieu_thuc)})"
    dung = run(code)
    gia_tri = dung.split()
    sai = []
    for i in range(4):
        lat = list(gia_tri)
        lat[i] = "True" if lat[i] == "False" else "False"
        sai.append(" ".join(lat))
    sai.append(" ".join("True" for _ in range(4)))
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2,
                explain=(f"`in` trên dict chỉ kiểm tra **key**: `{v} in d` là `False` dù {v} là một value. "
                         f"Muốn kiểm tra value phải viết `{v} in d.values()`."))


GENERATORS = [gen_dem_tan_suat, gen_get_mac_dinh, gen_cap_nhat, gen_set, gen_in_key_value]
