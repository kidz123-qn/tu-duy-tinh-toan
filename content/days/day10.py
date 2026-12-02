DAY = dict(
    day=10,
    theory=[
        dict(h="Dictionary là gì? Tạo và truy cập", md=r'''
Với list, muốn lấy một phần tử phải biết **vị trí** của nó. Nhưng thường ta chỉ biết **tên**: điểm
của bạn An, giá của quả táo. **Dictionary** (dict) lưu dữ liệu theo từng cặp **key: value**: key là
nhãn dùng để tra, value là dữ liệu gắn với nhãn đó. Trong một dict, mỗi key là **duy nhất**.

> Hình dung như sổ danh bạ: tra theo tên (key) để lấy số điện thoại (value).

```python
profile = {"name": "An", "major": "CS", "year": 3}
score = {"An": 9.0, "Bình": 8.5}
rong = {}                       # dict rỗng

print(profile["name"])          # An   -> truy cập bằng key
print(len(score))               # 2    -> số cặp key: value
```

Dict viết trong `{ }`, mỗi cặp có dạng `key: value`, các cặp cách nhau bằng dấu phẩy. Cách truy cập
`profile["name"]` giống list, chỉ khác là trong ngoặc vuông đặt **key** thay cho chỉ số: Python tìm
key `"name"` rồi trả về value đi cùng nó.

> ⚠️ Truy cập key không tồn tại, ví dụ `score["Chi"]`, gây `KeyError`. Key phải khớp cả kiểu: key
> `1` (số) khác key `"1"` (chuỗi).

Key phải là kiểu **hashable** (bất biến): `str`, `int`, `tuple` đều được, còn `list` thì không. Lý
do là Python dựa vào giá trị của key để tìm ra value, nên key không được phép thay đổi sau khi đã
nằm trong dict. Value thì kiểu gì cũng được, và nhiều key có thể mang cùng một value.

Vì sao dùng dict: gán nhãn dữ liệu bằng tên có nghĩa, tra cứu nhanh theo key, hợp với dữ liệu
có cấu trúc theo cặp (hồ sơ sinh viên, bảng giá, dữ liệu JSON).
'''),
        dict(h="Thêm, cập nhật, xoá và tra cứu an toàn", md=r'''
Dict là kiểu khả biến (mutable) như list: thêm, sửa, xoá ngay trên chính dict đó. Thêm và cập nhật
dùng **chung một cú pháp** `d[key] = value`; Python tự xét key đã có hay chưa.

```python
d = {"id": "S001", "name": "An", "grade": 9.2}
d["grade"] = 9.5              # key đã có   -> cập nhật value
d["year"] = 3                 # key chưa có -> thêm cặp mới
d.update({"major": "CS"})     # thêm hoặc cập nhật nhiều cặp một lúc
x = d.pop("year")             # xoá key và trả về value: x = 3
y = d.pop("age", None)        # key không có -> trả về giá trị mặc định None
```

Vì key là duy nhất nên gán cho key đã có sẽ **ghi đè** value cũ, không tạo ra cặp thứ hai. `pop`
giống `pop` của list: vừa xoá vừa trả về thứ bị xoá. Gọi `d.pop("age")` không kèm giá trị mặc định
khi key không có thì gặp `KeyError`.

**Ghi** vào key chưa có thì không sao (đó là thêm mới), nhưng **đọc** key chưa có bằng `d[key]`
gây `KeyError`. Có ba cách tránh khi không chắc key tồn tại:

```python
d = {"id": "S001", "name": "An", "grade": 9.5}
print("age" in d)             # False  -> in kiểm tra KEY
print(d.get("age"))           # None   -> get không gây lỗi
print(d.get("age", 18))       # 18     -> giá trị mặc định tự chọn
```

| Cách viết | Key có | Key không có |
|---|---|---|
| `d[key]` | Trả về value | `KeyError` |
| `d.get(key)` | Trả về value | `None` |
| `d.get(key, mặc_định)` | Trả về value | `mặc_định` |

`get` chỉ **đọc**: `d.get("age", 18)` trả về 18 nhưng không thêm key `"age"` vào dict.

> ⚠️ Toán tử `in` chỉ kiểm tra **key**. `9.5 in d` là `False` dù `9.5` đang là một value. Muốn tìm
> trong các value thì viết `9.5 in d.values()`.
'''),
        dict(h="Lặp qua dictionary", md=r'''
Một dict có ba thứ để lặp qua: các key, các value, hoặc các cặp. Viết `for … in d` thì Python mặc
định đưa ra **key**.

```python
d = {"An": 9.0, "Bình": 8.5, "Chi": 8.8}

for name in d:                    # mặc định lặp qua KEY
    print(name, d[name])

for k, v in d.items():            # lặp qua từng cặp (key, value)
    print(k, v)

print(list(d.keys()))             # ['An', 'Bình', 'Chi']
print(list(d.values()))           # [9.0, 8.5, 8.8]
print(max(d.values()))            # 9.0
```

| Cách viết | Mỗi lượt nhận được |
|---|---|
| `for name in d` hoặc `for name in d.keys()` | Một key |
| `for v in d.values()` | Một value |
| `for k, v in d.items()` | Một cặp `(key, value)`, được mở ra hai biến như tuple ở ngày 9 |

Hai vòng lặp trong ví dụ in ra cùng một kết quả. Cần cả key lẫn value thì `items()` gọn hơn, vì
không phải tra lại `d[name]` ở mỗi lượt.

`keys()` và `values()` không trả về list. Muốn in ra dạng list hoặc lấy theo chỉ số thì bọc trong
`list(...)`; còn `max`, `sum`, `len` và vòng `for` thì nhận trực tiếp được.

Dict **không phải sequence**: không có chỉ số nguyên, không slicing. `d[0]` nghĩa là "tìm key `0`"
chứ không phải "phần tử đầu tiên", nên với dict ở trên nó gây `KeyError`. Từ Python 3.7, dict giữ
**thứ tự chèn**: vòng lặp đi qua các key theo đúng thứ tự chúng được thêm vào.
'''),
        dict(h="Dict làm bộ tích luỹ: đếm tần suất", md=r'''
Mẫu tích luỹ ở ngày 4 dùng **một** biến đếm. Khi phải đếm **nhiều thứ cùng lúc** (mỗi ký tự xuất
hiện mấy lần) mà không biết trước có những thứ gì, ta dùng dict: mỗi key là một "ngăn đếm" riêng,
value là số đếm của ngăn đó. Gặp phần tử nào thì tăng ngăn của phần tử đó.

```python
text = "abba!"
count = {}
for ch in text:
    count[ch] = count.get(ch, 0) + 1
print(count)        # {'a': 2, 'b': 2, '!': 1}
```

Dòng trong vòng lặp đọc từ vế phải: lấy số đếm hiện tại của `ch` (chưa có thì coi là 0), cộng 1,
rồi ghi kết quả vào ngăn `ch`.

| Lượt | `ch` | `count.get(ch, 0)` | `count` sau lượt này |
|---|---|---|---|
| 1 | `'a'` | 0 (chưa có) | `{'a': 1}` |
| 2 | `'b'` | 0 (chưa có) | `{'a': 1, 'b': 1}` |
| 3 | `'b'` | 1 | `{'a': 1, 'b': 2}` |
| 4 | `'a'` | 1 | `{'a': 2, 'b': 2}` |
| 5 | `'!'` | 0 (chưa có) | `{'a': 2, 'b': 2, '!': 1}` |

Như mọi mẫu tích luỹ, lệnh khởi tạo `count = {}` phải nằm **trước** vòng lặp. Đặt nó trong vòng lặp
thì mỗi lượt lại xoá sạch kết quả đã đếm.

> ⚠️ Nếu viết `count[ch] += 1` thì lần đầu gặp `ch` sẽ gây `KeyError`. Lệnh này nghĩa là
> `count[ch] = count[ch] + 1`, tức phải **đọc** `count[ch]` trước, trong khi key đó chưa tồn tại.
> `get(ch, 0)` có mặt chính là để lo lần đầu ấy.

Cùng mẫu này dùng để đếm từ trong câu (`for tu in cau.split():`), cộng dồn số lượng theo mặt hàng
(thay `+ 1` bằng `+ so_luong`), gom điểm theo sinh viên. Thấy đề bài có chữ "đếm theo", "tổng theo",
"nhóm theo" là nghĩ tới dict.
'''),
        dict(h="Dict lồng nhau và list các dict", md=r'''
Value của dict có thể là bất cứ thứ gì, kể cả một list hay một dict khác. Nhờ đó ta mô tả được dữ
liệu nhiều tầng: mỗi sinh viên có tên và một danh sách điểm. Đọc từ ngoài vào trong, mỗi cặp `[ ]`
đi sâu thêm một tầng:

```python
students = {
    "S001": {"name": "An", "scores": [9.0, 8.5]},
    "S002": {"name": "Bình", "scores": [7.5, 8.0]},
}
print(students["S001"]["scores"][0])     # 9.0

for sid, info in students.items():
    tb = sum(info["scores"]) / len(info["scores"])
    print(sid, info["name"], tb)         # S001 An 8.75, rồi S002 Bình 7.75
```

Python tính `students["S001"]["scores"][0]` từng bước từ trái sang phải:

1. `students["S001"]` là dict `{"name": "An", "scores": [9.0, 8.5]}`.
2. Lấy `["scores"]` của dict đó được list `[9.0, 8.5]`.
3. Lấy `[0]` của list đó được `9.0`.

Ở mỗi bước hãy tự hỏi thứ đang cầm là dict hay list: dict thì đặt **key** trong ngoặc, list thì đặt
**chỉ số**. Trong vòng lặp, `info` lần lượt là dict của từng sinh viên, nên `info["scores"]` là
list điểm của người đó.

Dạng "list các dict" cũng rất hay gặp, mỗi dict là một bản ghi:

```python
lop = [{"ma": "S001", "ten": "An"}, {"ma": "S002", "ten": "Bình"}]
print(lop[1]["ten"])                     # Bình
```

Ở đây tầng ngoài là list nên dùng chỉ số trước (`lop[1]` là bản ghi thứ hai), rồi mới tới key
(`["ten"]`).

> ⚠️ Viết ngược thứ tự tầng là lỗi hay gặp: `lop["ten"]` gây `TypeError` vì `lop` là list, chỉ nhận
> chỉ số nguyên.
'''),
        dict(h="List hay dictionary?", md=r'''
Cả hai đều chứa được nhiều giá trị và đều sửa được. Chúng khác nhau ở **cách tìm lại** một giá trị:
list tìm theo vị trí, dict tìm theo key.

| | List | Dictionary |
|---|---|---|
| Cú pháp | `[1, 2, 3]` | `{"a": 1, "b": 2}` |
| Truy cập | Chỉ số: `ds[0]` | Key: `d["a"]` |
| Thứ tự | Có | Theo thứ tự chèn (Python ≥ 3.7) |
| Trùng lặp | Cho phép | Key phải duy nhất (value thì được trùng) |
| Mutable? | Có | Có |
| Dùng khi | Dãy dữ liệu có thứ tự, kích thước thay đổi | Ánh xạ key → value (bảng tra cứu) |

Câu hỏi để chọn: bạn sẽ lấy dữ liệu ra theo **thứ tự** hay theo **tên**?

- Cần giữ thứ tự, cho phép trùng, duyệt lần lượt (nhiệt độ đo mỗi giờ, hàng đợi): dùng list.
- Cần "biết cái này, tra ra cái kia" (mã môn ra số tín chỉ, tên ra điểm): dùng dict.

Một lỗi thường gặp mà slide nêu: dùng list trong khi bài toán cần **tra cứu theo từ khoá**.

```python
danh_ba = [["An", "0912"], ["Bình", "0988"]]     # list: phải duyệt để tìm An
for ten, so in danh_ba:
    if ten == "An":
        print(so)                                # 0912

danh_ba = {"An": "0912", "Bình": "0988"}         # dict: tra thẳng bằng key
print(danh_ba["An"])                             # 0912
```

Nếu bạn thấy mình phải duyệt cả list chỉ để tìm "số của bạn An", đó là lúc nên dùng dict.
'''),
    ],
    pitfalls=[
        r'''`d["age"]` với key không tồn tại gây `KeyError`. Dùng `d.get("age")` (trả về `None`), `d.get("age", 0)`, hoặc kiểm tra `"age" in d` trước.''',
        r'''`in` kiểm tra **key**, không kiểm tra value: với `d = {"An": 9.0}` thì `9.0 in d` là `False`.''',
        r'''`for x in d` duyệt qua **key**. Muốn cả hai thì viết `for k, v in d.items()`.''',
        r'''Gán `d[key] = v` với key đã có sẽ **ghi đè** value cũ chứ không tạo cặp thứ hai, vì key là duy nhất.''',
        r'''Khi đếm, `count[ch] += 1` gây `KeyError` ở lần gặp đầu tiên. Viết `count[ch] = count.get(ch, 0) + 1`.''',
        r'''Key phải hashable: `{[1, 2]: "a"}` gây `TypeError`, còn `{(1, 2): "a"}` thì hợp lệ.''',
        r'''Dict không có chỉ số: `d[0]` là tìm key `0`. Muốn key đầu tiên phải `list(d.keys())[0]`.''',
    ],
    quiz=[
        dict(id="d10-q01", topic="dict", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"id": "S001", "name": "An", "grade": 9.2}
d["grade"] = 9.5
d["year"] = 3
print(len(d), d["grade"], d["year"])
''',
             options=["4 9.5 3", "5 9.5 3", "3 9.5 3", "4 9.2 3"], answer=0, verify="stdout",
             explain=r'''Gán vào key đã có (`"grade"`) là cập nhật, không tăng số cặp. Gán vào key mới (`"year"`) là thêm một cặp. Vậy dict có 4 cặp.'''),
        dict(id="d10-q02", topic="dict", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
d = {"id": "S001", "name": "An"}
print(d["age"])
''',
             options=["Lỗi KeyError", "In ra: None", "Lỗi IndexError", "In ra: age"], answer=0,
             verify="error:KeyError",
             explain=r'''Truy cập bằng `[ ]` một key không tồn tại sẽ ném `KeyError`. Chỉ `d.get("age")` mới trả về `None` mà không lỗi.'''),
        dict(id="d10-q03", topic="dict", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"An": 9.0, "Bình": 8.5}
print(d.get("An"), d.get("Chi"), d.get("Chi", 0))
''',
             options=["9.0 None 0", "9.0 0 0", "9.0 None None", "Lỗi KeyError"], answer=0, verify="stdout",
             explain=r'''`get` không bao giờ gây `KeyError`. Key không có thì trả về `None`, hoặc trả về giá trị mặc định nếu bạn truyền tham số thứ hai.'''),
        dict(id="d10-q04", topic="dict", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
score = {"An": 9.0, "Bình": 8.5}
print("An" in score, 9.0 in score, "Chi" not in score)
''',
             options=["True False True", "True True True", "True False False", "False False True"],
             answer=0, verify="stdout",
             explain=r'''`in` chỉ tìm trong các **key**. `9.0` là value chứ không phải key nên `9.0 in score` là `False`.'''),
        dict(id="d10-q05", topic="dict", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
text = "banana"
count = {}
for ch in text:
    count[ch] = count.get(ch, 0) + 1
print(count)
''',
             options=["{'b': 1, 'a': 3, 'n': 2}", "{'a': 3, 'b': 1, 'n': 2}", "{'b': 1, 'a': 1, 'n': 1}", "{'b': 1, 'a': 2, 'n': 2}"],
             answer=0, verify="stdout",
             explain=r'''Mẫu đếm tần suất của slide: mỗi ký tự là một key, gặp thêm thì tăng 1. Dict giữ thứ tự chèn nên key xuất hiện theo thứ tự gặp lần đầu: `b`, `a`, `n` (không tự sắp theo bảng chữ cái).'''),
        dict(id="d10-q06", topic="dict", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"An": 9.0, "Bình": 8.5, "Chi": 8.8}
for name in d:
    print(name, end=" ")
''',
             options=["An Bình Chi", "9.0 8.5 8.8", "('An', 9.0) ('Bình', 8.5) ('Chi', 8.8)", "0 1 2"],
             answer=0, verify="stdout",
             explain=r'''Lặp trực tiếp trên dict là lặp qua **key**. Muốn value dùng `d.values()`, muốn cả cặp dùng `d.items()`.'''),
        dict(id="d10-q07", topic="dict", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"x": 1}
d["x"] = d["x"] + 2
d.update({"y": 5})
deleted = d.pop("y", None)
missing = d.pop("z", None)
print(d, deleted, missing)
''',
             options=["{'x': 3} 5 None", "{'x': 3, 'y': 5} 5 None", "{'x': 3} None None", "{'x': 2} 5 None"],
             answer=0, verify="stdout",
             explain=r'''`pop("y", None)` xoá key `"y"` và trả về value `5`. Key `"z"` không có nên `pop` trả về giá trị mặc định `None` thay vì gây lỗi.'''),
        dict(id="d10-q08", topic="dict", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
students = {
    "S001": {"name": "An", "scores": [9.0, 8.5]},
    "S002": {"name": "Bình", "scores": [7.5, 8.0]},
}
print(students["S002"]["scores"][1], len(students), len(students["S001"]))
''',
             options=["8.0 2 2", "7.5 2 2", "8.0 2 4", "8.5 2 2"], answer=0, verify="stdout",
             explain=r'''Đi từng tầng: `students["S002"]` là dict của Bình, `["scores"]` là list `[7.5, 8.0]`, `[1]` là `8.0`. Dict ngoài có 2 key; dict của An cũng có 2 key (`name`, `scores`).'''),
        dict(id="d10-q09", topic="dict", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"An": 9.0, "Bình": 8.5, "Chi": 8.8}
best = ""
top = 0
for k, v in d.items():
    if v > top:
        best, top = k, v
print(best, top, list(d.keys())[-1])
''',
             options=["An 9.0 Chi", "Chi 8.8 Chi", "An 9.0 An", "Bình 8.5 Chi"], answer=0, verify="stdout",
             explain=r'''Vòng lặp giữ lại cặp có value lớn nhất: `An` với `9.0`. `list(d.keys())` là `['An', 'Bình', 'Chi']` theo thứ tự chèn nên phần tử cuối là `Chi`.'''),
        dict(id="d10-q10", topic="dict", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
count = {}
for ch in "aba":
    count[ch] += 1
print(count)
''',
             options=["Lỗi KeyError", "In ra: {'a': 2, 'b': 1}", "In ra: {'a': 1, 'b': 1}", "Lỗi TypeError"],
             answer=0, verify="error:KeyError",
             explain=r'''`count[ch] += 1` phải đọc `count["a"]` trước khi cộng, mà dict đang rỗng nên ném `KeyError` ngay vòng đầu. Sửa: `count[ch] = count.get(ch, 0) + 1`.'''),
        dict(id="d10-q11", topic="dict", type="concept",
             q="Giá trị nào sau đây **không** dùng làm key của dictionary được?",
             options=["`[1, 2]`", "`(1, 2)`", "`\"S001\"`", "`42`"], answer=0,
             check=r'''
ok = []
for key in ([1, 2], (1, 2), "S001", 42):
    try:
        d = {key: "x"}
    except TypeError:
        ok.append(key)
print("`" + repr(ok[0]) + "`" if len(ok) == 1 else "sai")
''',
             explain=r'''Key phải là kiểu hashable (bất biến) như `str`, `int`, `tuple`. List thay đổi được nên không hashable; dùng list làm key gây `TypeError`.'''),
        dict(id="d10-q12", topic="dict", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"a": 1, "b": 2, "a": 3}
d["b"] = d["b"] * 10
print(d, len(d))
''',
             options=["{'a': 3, 'b': 20} 2", "{'a': 1, 'b': 20, 'a': 3} 3", "{'a': 1, 'b': 20} 2", "{'b': 20, 'a': 3} 2"],
             answer=0, verify="stdout",
             explain=r'''Key là duy nhất: lần viết `"a": 3` ghi đè value của key `"a"` đã có, nên dict chỉ có 2 cặp. Key `"a"` vẫn giữ vị trí chèn ban đầu, chỉ value đổi thành `3`.'''),
        dict(id="d10-q13", topic="dict", type="output",
             q="Biến thể câu hỏi trong slide Bài 8 (in điểm trung bình của tất cả sinh viên). Đoạn code sau in ra gì?",
             code=r'''
students = {
    "S001": {"name": "An", "score": 9.0},
    "S002": {"name": "Bình", "score": 8.5},
    "S003": {"name": "Chi", "score": 6.5},
}
total = 0
for sid, info in students.items():
    total += info["score"]
print(total / len(students))
''',
             options=["8.0", "24.0", "8", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''`items()` cho từng cặp (mã, dict thông tin); `info["score"]` lấy điểm. Tổng `24.0` chia cho 3 sinh viên được `8.0` (phép `/` cho `float`).'''),
        dict(id="d10-q14", topic="dict", type="concept",
             q="Với `d = {\"An\": 9.0, \"Bình\": 8.5}`, vì sao `d[0]` không lấy được \"phần tử đầu tiên\"?",
             options=["Vì dict không phải sequence: `d[0]` nghĩa là tìm key `0`, không có nên gây `KeyError`",
                      "Vì dict không lưu thứ tự chèn nên không có phần tử đầu tiên",
                      "Vì chỉ số của dict bắt đầu từ 1 chứ không phải 0",
                      "Vì với dict phải viết `d(0)` thay cho `d[0]`"], answer=0,
             check=r'''
d = {"An": 9.0, "Bình": 8.5}
try:
    d[0]
    print("sai")
except KeyError:
    print("Vì dict không phải sequence: `d[0]` nghĩa là tìm key `0`, không có nên gây `KeyError`")
''',
             explain=r'''Slide nhấn mạnh: dict không phải sequence nên không có chỉ số số nguyên. Cặp `[ ]` của dict luôn là tra theo key. Dict vẫn giữ thứ tự chèn (từ Python 3.7) nhưng không truy cập theo vị trí được.'''),
        dict(id="d10-q15", topic="dict", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
gio_hang = {"bút": 3, "vở": 5, "thước": 1}
gio_hang["vở"] -= 2
print(sum(gio_hang.values()), len(gio_hang), max(gio_hang.values()))
''',
             options=["7 3 3", "9 3 5", "7 2 3", "7 3 5"], answer=0, verify="stdout",
             explain=r'''Key `"vở"` đã tồn tại nên `-= 2` chạy bình thường, value còn `3`. Các value là `3, 3, 1`: tổng `7`, lớn nhất `3`. Số cặp vẫn là 3.'''),
    ],
    exercises=[
        dict(id="d10-e01", topic="dict", level=1, mode="function",
             title="Đếm tần suất từ trong câu",
             recap=r'''
Dictionary lưu các cặp **key: value**, key là duy nhất. `d[k]` với key chưa có gây `KeyError`,
còn `d.get(k, 0)` trả về `0` thay vì báo lỗi.

**Dict làm bộ tích luỹ**: khởi tạo `dem = {}` ngoài vòng lặp, mỗi lần gặp phần tử `x` thì
`dem[x] = dem.get(x, 0) + 1`. `s.split()` tách chuỗi theo khoảng trắng, `s.lower()` đổi về chữ thường.
''',
             example=r'''
Đếm mỗi chữ số xuất hiện bao nhiêu lần trong một số điện thoại:

```python
def dem_chu_so(sdt):
    dem = {}
    for ch in sdt:
        dem[ch] = dem.get(ch, 0) + 1
    return dem

print(dem_chu_so("0911"))   # {'0': 1, '9': 1, '1': 2}
```

Bài dưới đây đếm theo **từ** thay vì theo ký tự, nên cần tách câu thành list từ trước.
''',
             statement=r'''
Đây là "Bài tập nhanh" của slide Bài 8. Viết hàm `dem_tu(cau)` trả về một dictionary cho biết mỗi
từ xuất hiện bao nhiêu lần trong chuỗi `cau`.

- Các từ cách nhau bởi khoảng trắng.
- Không phân biệt hoa thường: đổi cả câu về chữ thường trước khi đếm.

Ví dụ:

```python
print(dem_tu("học học nữa học mãi"))
# {'học': 3, 'nữa': 1, 'mãi': 1}
print(dem_tu("Python python PYTHON"))
# {'python': 3}
```
''',
             starter=r'''
def dem_tu(cau):
    """Trả về dict ánh xạ mỗi từ (chữ thường) -> số lần xuất hiện trong cau.

    Tham số:
        cau (str): một câu, các từ cách nhau bởi khoảng trắng; có thể rỗng.
    Trả về:
        dict: key là từ, value là số lần xuất hiện. Câu rỗng trả về {}.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def dem_tu(cau):
    """Trả về dict ánh xạ mỗi từ (chữ thường) -> số lần xuất hiện trong cau."""
    dem = {}
    for tu in cau.lower().split():
        dem[tu] = dem.get(tu, 0) + 1     # lần đầu gặp: get trả về 0
    return dem
''',
             hints=[r'''`cau.lower().split()` cho list các từ đã viết thường; `split()` không tham số tự bỏ qua khoảng trắng thừa.''',
                    r'''Đây là mẫu "dict làm bộ tích luỹ": khởi tạo `dem = {}` trước vòng lặp.''',
                    r'''Trong vòng lặp: `dem[tu] = dem.get(tu, 0) + 1`. Cuối cùng `return dem`.'''],
             tests=[dict(call='dem_tu("học học nữa học mãi")', expect="{'học': 3, 'nữa': 1, 'mãi': 1}"),
                    dict(call='dem_tu("")', expect="{}"),
                    dict(call='dem_tu("Python python PYTHON")', expect="{'python': 3}"),
                    dict(call='dem_tu("a b c")', expect="{'a': 1, 'b': 1, 'c': 1}"),
                    dict(call='dem_tu("to be or not to be")', expect="{'to': 2, 'be': 2, 'or': 1, 'not': 1}"),
                    dict(call='dem_tu("  một   hai  một ")', expect="{'một': 2, 'hai': 1}")]),
        dict(id="d10-e02", topic="dict", level=2, mode="function",
             title="Điểm trung bình của cả lớp (dict lồng nhau)",
             recap=r'''
Value của dict có thể là list hoặc dict khác. Đọc từ ngoài vào trong, mỗi cặp `[ ]` đi sâu thêm
một tầng: `students["S001"]["scores"][0]`.

`for k, v in d.items():` duyệt đồng thời key và value. `len(d)` là số cặp key: value. Luôn xử lý
trường hợp dict rỗng trước khi chia cho `len(d)`.
''',
             example=r'''
Tìm tên sinh viên có **nhiều đầu điểm nhất**:

```python
def nhieu_diem_nhat(students):
    ten_kl, so_kl = None, -1
    for ma, info in students.items():
        if len(info["scores"]) > so_kl:
            ten_kl, so_kl = info["name"], len(info["scores"])
    return ten_kl

sv = {"S1": {"name": "An", "scores": [8]}, "S2": {"name": "Chi", "scores": [7, 9]}}
print(nhieu_diem_nhat(sv))    # Chi
```

Bài dưới đây cũng duyệt `items()` và đi vào `info["scores"]`, nhưng tích luỹ điểm trung bình.
''',
             statement=r'''
Dữ liệu lớp học được lưu như trong slide: một dictionary ánh xạ mã sinh viên tới một dictionary
thông tin, trong đó `"scores"` là list điểm (không rỗng) của sinh viên đó.

```python
students = {
    "S001": {"name": "An", "scores": [9.0, 8.5]},
    "S002": {"name": "Bình", "scores": [7.5, 8.0]},
}
```

Viết hàm `diem_tb_lop(students)` trả về **điểm trung bình của cả lớp**, tính bằng trung bình cộng
của điểm trung bình từng sinh viên. Nếu lớp không có sinh viên nào, trả về `0.0`.

Với ví dụ trên: An có trung bình `8.75`, Bình có `7.75`, nên kết quả là `8.25`.

Lưu ý: mỗi sinh viên có thể có số đầu điểm khác nhau, nên **không** được gộp tất cả điểm lại rồi chia.
''',
             starter=r'''
def diem_tb_lop(students):
    """Trả về trung bình cộng của điểm trung bình từng sinh viên.

    Tham số:
        students (dict): mã SV -> {"name": str, "scores": list số, không rỗng}.
    Trả về:
        float: điểm trung bình cả lớp; lớp rỗng trả về 0.0.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def diem_tb_lop(students):
    """Trả về trung bình cộng của điểm trung bình từng sinh viên."""
    if len(students) == 0:
        return 0.0
    tong = 0
    for ma, info in students.items():
        diem = info["scores"]
        tong += sum(diem) / len(diem)      # điểm trung bình của một sinh viên
    return tong / len(students)
''',
             hints=[r'''Xử lý ca biên trước: lớp rỗng thì `return 0.0`, tránh chia cho 0.''',
                    r'''Duyệt `for ma, info in students.items():`; điểm của một sinh viên nằm ở `info["scores"]`.''',
                    r'''Tích luỹ tổng các điểm trung bình cá nhân (`sum(diem) / len(diem)`), cuối cùng chia cho `len(students)`.'''],
             tests=[dict(setup='sv = {"S001": {"name": "An", "scores": [9.0, 8.5]}, "S002": {"name": "Bình", "scores": [7.5, 8.0]}}',
                         call="diem_tb_lop(sv)", expect="8.25"),
                    dict(call="diem_tb_lop({})", expect="0.0"),
                    dict(call='diem_tb_lop({"S009": {"name": "Chi", "scores": [10]}})', expect="10.0"),
                    dict(setup='sv = {"A": {"name": "An", "scores": [10, 0]}, "B": {"name": "Bình", "scores": [8]}}',
                         call="diem_tb_lop(sv)", expect="6.5"),
                    dict(setup='sv = {"A": {"name": "An", "scores": [6]}, "B": {"name": "Bình", "scores": [7]}, "C": {"name": "Chi", "scores": [8, 10]}}',
                         call="diem_tb_lop(sv)", expect="22 / 3"),
                    dict(setup='sv = {"A": {"name": "An", "scores": [5, 5, 5]}, "B": {"name": "Bình", "scores": [5]}}',
                         call="diem_tb_lop(sv)", expect="5.0")]),
        dict(id="d10-e03", topic="dict", level=3, mode="stdin",
             title="Quản lý kho hàng theo lệnh",
             recap=r'''
Gán `d[k] = v`: key chưa có thì **thêm**, đã có thì **cập nhật**. `d.get(k, 0)` đọc an toàn khi
chưa chắc key tồn tại. Từ Python 3.7, dict giữ **thứ tự chèn**: duyệt `items()` sẽ đi theo thứ tự
các key được thêm lần đầu.

Xử lý lệnh dạng văn bản: `phan = input().split()`, rồi dùng `if/elif` theo `phan[0]`.
''',
             example=r'''
Sổ điểm danh: lệnh `co <ten>` cộng một buổi có mặt, lệnh `xem <ten>` in số buổi:

```python
q = int(input())
so_buoi = {}
for i in range(q):
    phan = input().split()
    if phan[0] == "co":
        so_buoi[phan[1]] = so_buoi.get(phan[1], 0) + 1
    else:
        print(so_buoi.get(phan[1], 0))
```

Với input `3`, `co An`, `co An`, `xem An` chương trình in `2`. Bài dưới đây có thêm lệnh trừ và
phải kiểm tra đủ hàng trước khi trừ.
''',
             statement=r'''
Viết chương trình quản lý số lượng hàng trong kho bằng một dictionary (tên mặt hàng → số lượng).

**Input:** dòng 1 là số lệnh `q`. Mỗi dòng trong `q` dòng tiếp theo là một lệnh thuộc ba loại
(tên mặt hàng viết liền không dấu, số lượng là số nguyên dương):

- `nhap <ten> <so_luong>`: cộng thêm `so_luong` vào kho (mặt hàng chưa có thì tạo mới). Không in gì.
- `xuat <ten> <so_luong>`: nếu kho có đủ hàng thì trừ đi `so_luong` và không in gì; nếu không đủ
  (hoặc chưa có mặt hàng đó) thì in `Khong du hang` và giữ nguyên kho.
- `xem <ten>`: in số lượng hiện có của mặt hàng (in `0` nếu chưa có).

**Output:** kết quả của các lệnh theo đúng thứ tự. Sau khi xử lý hết lệnh, in thêm các mặt hàng
còn số lượng lớn hơn 0, theo thứ tự được nhập kho lần đầu, mỗi dòng có dạng `<ten>: <so_luong>`.

Ví dụ, với input

```text
6
nhap but 10
nhap vo 5
xuat but 3
xuat vo 9
xem but
xem thuoc
```

chương trình in ra

```text
Khong du hang
7
0
but: 7
vo: 5
```

Đọc dữ liệu bằng `input()` **không kèm lời nhắc**.
''',
             starter=r'''
q = int(input())
kho = {}                       # tên mặt hàng -> số lượng
for i in range(q):
    phan = input().split()     # ví dụ ['nhap', 'but', '10'] hoặc ['xem', 'but']
    lenh = phan[0]
    ten = phan[1]
    # Viết code xử lý từng loại lệnh ở đây

# In các mặt hàng còn lại ở đây
''',
             solution=r'''
q = int(input())
kho = {}                       # tên mặt hàng -> số lượng
for i in range(q):
    phan = input().split()     # ví dụ ['nhap', 'but', '10'] hoặc ['xem', 'but']
    lenh = phan[0]
    ten = phan[1]
    if lenh == "nhap":
        kho[ten] = kho.get(ten, 0) + int(phan[2])
    elif lenh == "xuat":
        so_luong = int(phan[2])
        if kho.get(ten, 0) >= so_luong:
            kho[ten] -= so_luong
        else:
            print("Khong du hang")
    else:                      # lệnh xem
        print(kho.get(ten, 0))

for ten, so_luong in kho.items():     # dict giữ thứ tự chèn = thứ tự nhập kho lần đầu
    if so_luong > 0:
        print(f"{ten}: {so_luong}")
''',
             hints=[r'''Lệnh `nhap` là mẫu tích luỹ với dict: `kho[ten] = kho.get(ten, 0) + so_luong`.''',
                    r'''Với `xuat` và `xem`, dùng `kho.get(ten, 0)` để mặt hàng chưa có được coi như số lượng 0, không bị `KeyError`.''',
                    r'''Phần in cuối: duyệt `for ten, so_luong in kho.items():` và chỉ in khi `so_luong > 0`. Dict tự giữ thứ tự chèn nên không cần sắp xếp.'''],
             tests=[dict(stdin="6\nnhap but 10\nnhap vo 5\nxuat but 3\nxuat vo 9\nxem but\nxem thuoc\n",
                         stdout="Khong du hang\n7\n0\nbut: 7\nvo: 5\n"),
                    dict(stdin="1\nxem but\n", stdout="0\n"),
                    dict(stdin="3\nnhap a 5\nxuat a 5\nxem a\n", stdout="0\n"),
                    dict(stdin="4\nnhap a 2\nnhap b 3\nnhap a 4\nxuat b 1\n", stdout="a: 6\nb: 2\n"),
                    dict(stdin="5\nxuat a 1\nnhap a 1\nxuat a 2\nxuat a 1\nnhap c 9\n",
                         stdout="Khong du hang\nKhong du hang\nc: 9\n"),
                    dict(stdin="2\nnhap sach 100\nxem sach\n", stdout="100\nsach: 100\n")]),
    ],
)
