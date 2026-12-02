"""Ba đề thi thử lập trình: Tiến độ 1 (đề A, đề B) và Tiến độ 2.

Bài trong đề dùng cùng định dạng với `exercises` của các ngày học (xem FORMAT.md)
và không trùng với bài của các ngày học.
"""

MOCKS = dict(
    # ------------------------------------------------------------------ ĐỀ A
    td1a=dict(
        title="Thi thử Tiến độ 1 — Đề A",
        minutes=90,
        intro=r'''
Đề gồm 4 bài thuộc phạm vi Bài 3–8a: biểu thức, nhập – xuất, rẽ nhánh, vòng lặp, hàm, list và dict.
Làm trong 90 phút như thi thật: không mở gợi ý, không tra cứu tài liệu, không dùng AI; bạn được
chạy thử chương trình bao nhiêu lần tùy ý. Bài chỉ được chấm và hiện lời giải mẫu sau khi nộp.
''',
        exercises=[
            dict(id="td1a-e01", topic="cond", level=1, mode="stdin",
                 title="Tiền điện bậc thang",
                 statement=r'''
Công ty điện lực tính tiền điện sinh hoạt theo **bậc thang**:

| Bậc | Phần điện năng tiêu thụ | Đơn giá |
|---|---|---|
| 1 | 50 kWh đầu tiên | 2000 đồng/kWh |
| 2 | Từ kWh thứ 51 đến kWh thứ 100 | 2500 đồng/kWh |
| 3 | Từ kWh thứ 101 trở đi | 3000 đồng/kWh |

Ví dụ, dùng 120 kWh thì phải trả `50 * 2000 + 50 * 2500 + 20 * 3000 = 285000` đồng.

**Input:** một dòng chứa số nguyên không âm `n` là số kWh đã dùng trong tháng.

**Output:** một dòng chứa tổng số tiền phải trả (số nguyên, đơn vị đồng).

Ví dụ, với input

```text
120
```

chương trình in ra

```text
285000
```

Đọc dữ liệu bằng `input()` **không kèm lời nhắc** và chỉ in đúng một dòng kết quả.
''',
                 starter=r'''
# Đọc dữ liệu bằng input() và in kết quả bằng print()
''',
                 solution=r'''
kwh = int(input())

if kwh <= 50:
    tien = kwh * 2000
elif kwh <= 100:
    # 50 kWh đầu giá bậc 1, phần còn lại giá bậc 2
    tien = 50 * 2000 + (kwh - 50) * 2500
else:
    tien = 50 * 2000 + 50 * 2500 + (kwh - 100) * 3000

print(tien)
''',
                 hints=["Có ba trường hợp theo `n`: không quá 50, từ 51 đến 100, và trên 100. Dùng `if / elif / else`.",
                        "Ở bậc 2, chỉ phần vượt quá 50 kWh (tức `n - 50`) mới tính giá 2500; 50 kWh đầu vẫn tính giá 2000.",
                        "Ở bậc 3: `50 * 2000 + 50 * 2500 + (n - 100) * 3000`."],
                 tests=[dict(stdin="120\n", stdout="285000\n"),
                        dict(stdin="0\n", stdout="0\n"),
                        dict(stdin="30\n", stdout="60000\n"),
                        dict(stdin="50\n", stdout="100000\n"),
                        dict(stdin="51\n", stdout="102500\n"),
                        dict(stdin="100\n", stdout="225000\n"),
                        dict(stdin="101\n", stdout="228000\n"),
                        dict(stdin="250\n", stdout="675000\n")]),

            dict(id="td1a-e02", topic="io", level=2, mode="function",
                 title="Đảo từng từ trong câu",
                 statement=r'''
Viết hàm `dao_tung_tu(cau)` nhận chuỗi `cau` gồm các từ cách nhau bởi một hoặc nhiều dấu cách.
Hàm trả về chuỗi mới trong đó **mỗi từ bị đảo ngược thứ tự ký tự**, còn **thứ tự các từ giữ nguyên**.

Trong kết quả, các từ cách nhau đúng **một** dấu cách và không có dấu cách thừa ở đầu hay cuối.

Ví dụ:

- `dao_tung_tu("Xin chao UET")` trả về `"niX oahc TEU"`
- `dao_tung_tu("  hai   tu ")` trả về `"iah ut"`
- `dao_tung_tu("")` trả về `""`
''',
                 starter=r'''
def dao_tung_tu(cau):
    """Đảo ngược ký tự trong từng từ của cau, giữ nguyên thứ tự các từ.

    Tham số:
        cau (str): các từ cách nhau bởi một hoặc nhiều dấu cách.
    Trả về:
        str: các từ đã đảo, cách nhau đúng một dấu cách.
    """
    # Viết code của bạn ở đây
    pass
''',
                 solution=r'''
def dao_tung_tu(cau):
    """Đảo ngược ký tự trong từng từ của cau, giữ nguyên thứ tự các từ."""
    ket_qua = []                      # biến tích luỹ: danh sách các từ đã đảo
    for tu in cau.split():            # split() tự bỏ mọi dấu cách thừa
        ket_qua.append(tu[::-1])      # slicing với bước -1 để đảo chuỗi
    return " ".join(ket_qua)
''',
                 hints=["`cau.split()` (không truyền tham số) tách câu thành list các từ và tự bỏ dấu cách thừa.",
                        "Đảo một chuỗi bằng slicing: `tu[::-1]`.",
                        "Gom các từ đã đảo vào một list rồi ghép lại bằng `\" \".join(...)`."],
                 tests=[dict(call='dao_tung_tu("Xin chao UET")', expect="'niX oahc TEU'"),
                        dict(call='dao_tung_tu("Python")', expect="'nohtyP'"),
                        dict(call='dao_tung_tu("")', expect="''"),
                        dict(call='dao_tung_tu("  hai   tu ")', expect="'iah ut'"),
                        dict(call='dao_tung_tu("a b c")', expect="'a b c'"),
                        dict(call='dao_tung_tu("Tu duy tinh toan")', expect="'uT yud hnit naot'"),
                        dict(call='dao_tung_tu("12 345")', expect="'21 543'"),
                        dict(call='dao_tung_tu("   ")', expect="''")]),

            dict(id="td1a-e03", topic="loop", level=2, mode="function",
                 title="Tổng từng cột của bảng",
                 statement=r'''
`bang` là một danh sách 2D **hình chữ nhật** chứa số: mỗi phần tử của `bang` là một hàng, mọi hàng
có cùng độ dài.

Viết hàm `tong_cot(bang)` trả về một list **mới**, trong đó phần tử thứ `j` là tổng các số ở cột `j`.

- Bảng rỗng `[]` thì trả về `[]`.
- Hàm **không được thay đổi** `bang`.

Ví dụ: `tong_cot([[1, 2, 3], [4, 5, 6]])` trả về `[5, 7, 9]`.
''',
                 starter=r'''
def tong_cot(bang):
    """Trả về list tổng của từng cột trong bảng 2D hình chữ nhật.

    Tham số:
        bang (list): danh sách các hàng, mọi hàng cùng độ dài; có thể rỗng.
    Trả về:
        list: phần tử thứ j là tổng cột j; [] nếu bang rỗng.
    """
    # Viết code của bạn ở đây
    pass
''',
                 solution=r'''
def tong_cot(bang):
    """Trả về list tổng của từng cột trong bảng 2D hình chữ nhật."""
    if len(bang) == 0:
        return []
    so_hang = len(bang)
    so_cot = len(bang[0])
    ket_qua = []
    for c in range(so_cot):           # vòng ngoài: từng cột
        tong = 0
        for r in range(so_hang):      # vòng trong: từng hàng của cột đó
            tong += bang[r][c]
        ket_qua.append(tong)
    return ket_qua
''',
                 hints=["Xử lý riêng bảng rỗng trước, vì khi đó không có `bang[0]` để lấy số cột.",
                        "Số cột là `len(bang[0])`. Vòng lặp ngoài chạy theo chỉ số cột, vòng trong chạy theo chỉ số hàng.",
                        "Với mỗi cột `c`: khởi tạo `tong = 0`, cộng dồn `bang[r][c]` với mọi `r`, rồi `append` vào kết quả."],
                 tests=[dict(call="tong_cot([[1, 2, 3], [4, 5, 6]])", expect="[5, 7, 9]"),
                        dict(call="tong_cot([])", expect="[]"),
                        dict(call="tong_cot([[7]])", expect="[7]"),
                        dict(call="tong_cot([[4, 5, 6]])", expect="[4, 5, 6]"),
                        dict(call="tong_cot([[1, 2], [3, 4], [5, 6]])", expect="[9, 12]"),
                        dict(call="tong_cot([[-1, 1], [1, -1]])", expect="[0, 0]"),
                        dict(call="tong_cot([[1.5, 2], [0.5, 3]])", expect="[2.0, 5]"),
                        dict(setup="b = [[1, 2], [3, 4]]", call="tong_cot(b)", after="b",
                             expect="[[1, 2], [3, 4]]")]),

            dict(id="td1a-e04", topic="dict", level=3, mode="function",
                 title="Phân nhóm học lực",
                 statement=r'''
Học lực được xếp loại theo điểm (thang 100):

| Điểm | Xếp loại |
|---|---|
| Từ 90 trở lên | `"Xuất sắc"` |
| Từ 70 đến dưới 90 | `"Giỏi"` |
| Từ 50 đến dưới 70 | `"Đạt"` |
| Dưới 50 | `"Trượt"` |

Viết hàm `phan_nhom(ds)`, trong đó `ds` là list các tuple `(ten, diem)`. Hàm trả về một **dict**:
key là xếp loại, value là **list tên** các sinh viên thuộc loại đó, theo đúng thứ tự xuất hiện trong `ds`.

Dict kết quả **chỉ chứa** những xếp loại thật sự có sinh viên. Danh sách rỗng thì trả về `{}`.

Ví dụ:

```python
phan_nhom([("An", 95), ("Binh", 72), ("Chi", 40), ("Dung", 88)])
# {"Xuất sắc": ["An"], "Giỏi": ["Binh", "Dung"], "Trượt": ["Chi"]}
```
''',
                 starter=r'''
def phan_nhom(ds):
    """Phân nhóm sinh viên theo học lực.

    Tham số:
        ds (list): các tuple (ten, diem), diem là số từ 0 đến 100.
    Trả về:
        dict: xếp loại -> list tên, theo thứ tự xuất hiện trong ds.
    """
    # Viết code của bạn ở đây
    pass
''',
                 solution=r'''
def xep_loai(diem):
    """Trả về xếp loại ứng với diem (thang 100)."""
    if diem >= 90:
        return "Xuất sắc"
    elif diem >= 70:
        return "Giỏi"
    elif diem >= 50:
        return "Đạt"
    else:
        return "Trượt"


def phan_nhom(ds):
    """Phân nhóm sinh viên theo học lực."""
    nhom = {}
    for ten, diem in ds:              # mỗi phần tử là tuple (ten, diem)
        loai = xep_loai(diem)
        if loai not in nhom:          # lần đầu gặp loại này: tạo list rỗng
            nhom[loai] = []
        nhom[loai].append(ten)
    return nhom
''',
                 hints=["Phân rã: viết riêng một hàm phụ `xep_loai(diem)` dùng chuỗi `if / elif / else`.",
                        "Duyệt `for ten, diem in ds:` để tách tuple thành hai biến.",
                        "Dict làm bộ tích luỹ: nếu xếp loại chưa có trong dict thì gán list rỗng, sau đó `append` tên vào list đó."],
                 tests=[dict(call='phan_nhom([("An", 95), ("Binh", 72), ("Chi", 40), ("Dung", 88)])',
                             expect='{"Xuất sắc": ["An"], "Giỏi": ["Binh", "Dung"], "Trượt": ["Chi"]}'),
                        dict(call="phan_nhom([])", expect="{}"),
                        dict(call='phan_nhom([("A", 90), ("B", 89.5), ("C", 70), ("D", 69), ("E", 50), ("F", 49.9)])',
                             expect='{"Xuất sắc": ["A"], "Giỏi": ["B", "C"], "Đạt": ["D", "E"], "Trượt": ["F"]}'),
                        dict(call='phan_nhom([("X", 10), ("Y", 20)])', expect='{"Trượt": ["X", "Y"]}'),
                        dict(call='phan_nhom([("Lan", 100)])', expect='{"Xuất sắc": ["Lan"]}'),
                        dict(call='phan_nhom([("An", 55), ("An", 60), ("Binh", 0)])',
                             expect='{"Đạt": ["An", "An"], "Trượt": ["Binh"]}'),
                        dict(call='phan_nhom([("C", 75), ("B", 80), ("A", 85)])',
                             expect='{"Giỏi": ["C", "B", "A"]}')]),
        ],
    ),

    # ------------------------------------------------------------------ ĐỀ B
    td1b=dict(
        title="Thi thử Tiến độ 1 — Đề B",
        minutes=90,
        intro=r'''
Đề gồm 4 bài thuộc phạm vi Bài 3–8a, độ khó tương đương Đề A nhưng thiên về vòng lặp và dictionary.
Làm trong 90 phút như thi thật: không mở gợi ý, không tra cứu tài liệu, không dùng AI; bạn được
chạy thử chương trình bao nhiêu lần tùy ý. Bài chỉ được chấm và hiện lời giải mẫu sau khi nộp.
''',
        exercises=[
            dict(id="td1b-e01", topic="loop", level=1, mode="stdin",
                 title="Tổng chữ số",
                 statement=r'''
Cho một số nguyên không âm `n`. Hãy tính **tổng các chữ số** của `n` và đếm xem `n` có bao nhiêu
**chữ số chẵn** (các chữ số 0, 2, 4, 6, 8).

**Input:** một dòng chứa số nguyên không âm `n` (có thể dài tới 50 chữ số, không có số 0 thừa ở đầu).

**Output:** hai dòng: dòng đầu là tổng các chữ số, dòng sau là số lượng chữ số chẵn.

Ví dụ, với input

```text
2048
```

chương trình in ra

```text
14
4
```

Giải thích: `2 + 0 + 4 + 8 = 14`, và cả bốn chữ số đều chẵn. Lưu ý số `0` có một chữ số (là chữ số chẵn).

Đọc dữ liệu bằng `input()` **không kèm lời nhắc**.
''',
                 starter=r'''
# Đọc dữ liệu bằng input() và in kết quả bằng print()
''',
                 solution=r'''
s = input().strip()          # giữ ở dạng chuỗi: mỗi ký tự là một chữ số

tong = 0
so_chan = 0
for ch in s:
    chu_so = int(ch)
    tong += chu_so
    if chu_so % 2 == 0:
        so_chan += 1

print(tong)
print(so_chan)
''',
                 hints=["Chuỗi cũng là một dãy: `for ch in s` duyệt qua từng ký tự (từng chữ số) của số vừa nhập.",
                        "Dùng hai biến tích luỹ khởi tạo bằng 0: một biến cộng dồn `int(ch)`, một biến đếm chữ số chẵn.",
                        "Chữ số chẵn khi `int(ch) % 2 == 0`. Cách này tự xử lý đúng trường hợp `n = 0`."],
                 tests=[dict(stdin="2048\n", stdout="14\n4\n"),
                        dict(stdin="0\n", stdout="0\n1\n"),
                        dict(stdin="7\n", stdout="7\n0\n"),
                        dict(stdin="13579\n", stdout="25\n0\n"),
                        dict(stdin="1000000\n", stdout="1\n6\n"),
                        dict(stdin="9876543210\n", stdout="45\n5\n"),
                        dict(stdin="123456789012345678901234567890\n", stdout="135\n15\n")]),

            dict(id="td1b-e02", topic="cond", level=2, mode="function",
                 title="Số ngày trong tháng",
                 statement=r'''
Viết hàm `so_ngay(thang, nam)` trả về số ngày của tháng `thang` trong năm `nam`.

- Các tháng 1, 3, 5, 7, 8, 10, 12 có 31 ngày; các tháng 4, 6, 9, 11 có 30 ngày.
- Tháng 2 có 29 ngày nếu `nam` là **năm nhuận**, ngược lại có 28 ngày.
- Năm nhuận là năm chia hết cho 4 nhưng không chia hết cho 100, hoặc chia hết cho 400.

Tiền điều kiện: `thang` là số nguyên từ 1 đến 12, `nam` là số nguyên dương.

Ví dụ: `so_ngay(2, 2024)` trả về `29`, `so_ngay(2, 1900)` trả về `28`, `so_ngay(4, 2025)` trả về `30`.
''',
                 starter=r'''
def so_ngay(thang, nam):
    """Trả về số ngày của tháng thang trong năm nam.

    Tham số:
        thang (int): từ 1 đến 12.
        nam (int): năm dương lịch, > 0.
    Trả về:
        int: 28, 29, 30 hoặc 31.
    """
    # Viết code của bạn ở đây
    pass
''',
                 solution=r'''
def so_ngay(thang, nam):
    """Trả về số ngày của tháng thang trong năm nam."""
    if thang == 2:
        nhuan = (nam % 4 == 0 and nam % 100 != 0) or nam % 400 == 0
        if nhuan:
            return 29
        else:
            return 28
    elif thang in [4, 6, 9, 11]:
        return 30
    else:
        return 31
''',
                 hints=["Chia ba trường hợp: tháng 2, nhóm tháng 30 ngày, và các tháng còn lại.",
                        "Kiểm tra tháng 30 ngày gọn nhất bằng toán tử thành viên: `thang in [4, 6, 9, 11]`.",
                        "Năm nhuận: `(nam % 4 == 0 and nam % 100 != 0) or nam % 400 == 0`. Chỉ cần xét điều này khi `thang == 2`."],
                 tests=[dict(call="so_ngay(1, 2025)", expect="31"),
                        dict(call="so_ngay(4, 2025)", expect="30"),
                        dict(call="so_ngay(2, 2024)", expect="29"),
                        dict(call="so_ngay(2, 2023)", expect="28"),
                        dict(call="so_ngay(2, 1900)", expect="28"),
                        dict(call="so_ngay(2, 2000)", expect="29"),
                        dict(call="so_ngay(11, 2026)", expect="30"),
                        dict(call="so_ngay(12, 2026)", expect="31"),
                        dict(call="[so_ngay(t, 2100) for t in range(1, 13)]",
                             expect="[31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]")]),

            dict(id="td1b-e03", topic="dict", level=2, mode="function",
                 title="Phần tử phổ biến nhất",
                 statement=r'''
Viết hàm `pho_bien_nhat(lst)` trả về phần tử **xuất hiện nhiều lần nhất** trong list `lst`.

- Nếu có nhiều phần tử cùng xuất hiện nhiều lần nhất, trả về phần tử **xuất hiện sớm nhất** trong `lst`.
- Nếu `lst` rỗng, trả về `None`.

Các phần tử của `lst` là số hoặc chuỗi.

Ví dụ:

- `pho_bien_nhat([3, 1, 3, 2, 1, 3])` trả về `3`
- `pho_bien_nhat(["a", "b", "b", "a"])` trả về `"a"` (hai phần tử cùng xuất hiện 2 lần, `"a"` đứng trước)
- `pho_bien_nhat([])` trả về `None`
''',
                 starter=r'''
def pho_bien_nhat(lst):
    """Trả về phần tử xuất hiện nhiều lần nhất trong lst.

    Nếu hoà thì lấy phần tử xuất hiện sớm nhất; lst rỗng thì trả về None.
    """
    # Viết code của bạn ở đây
    pass
''',
                 solution=r'''
def pho_bien_nhat(lst):
    """Trả về phần tử xuất hiện nhiều lần nhất trong lst."""
    # Bước 1: đếm tần suất bằng dict
    dem = {}
    for x in lst:
        dem[x] = dem.get(x, 0) + 1

    # Bước 2: duyệt lại theo thứ tự xuất hiện; chỉ đổi khi LỚN HƠN HẲN
    # nên khi hoà, phần tử đứng trước được giữ lại
    tot_nhat = None
    nhieu_nhat = 0
    for x in lst:
        if dem[x] > nhieu_nhat:
            nhieu_nhat = dem[x]
            tot_nhat = x
    return tot_nhat
''',
                 hints=["Bước đầu là mẫu đếm tần suất bằng dict: `dem[x] = dem.get(x, 0) + 1`.",
                        "Sau khi đếm xong, tìm phần tử có số đếm lớn nhất bằng mẫu \"tìm lớn nhất\": giữ hai biến là phần tử tốt nhất và số lần của nó.",
                        "Để xử lý trường hợp hoà, duyệt lại chính `lst` theo thứ tự và chỉ cập nhật khi số đếm lớn hơn hẳn (`>`), không dùng `>=`."],
                 tests=[dict(call="pho_bien_nhat([3, 1, 3, 2, 1, 3])", expect="3"),
                        dict(call="pho_bien_nhat([])", expect="None"),
                        dict(call='pho_bien_nhat(["a", "b", "b", "a"])', expect="'a'"),
                        dict(call="pho_bien_nhat([5])", expect="5"),
                        dict(call="pho_bien_nhat([1, 2, 3])", expect="1"),
                        dict(call="pho_bien_nhat([2, 2, 1, 1, 1])", expect="1"),
                        dict(call="pho_bien_nhat([4, 4, 7, 7, 7, 4])", expect="4"),
                        dict(call='pho_bien_nhat(["vnu", "uet", "uet"])', expect="'uet'")]),

            dict(id="td1b-e04", topic="dict", level=3, mode="stdin",
                 title="Điểm trung bình theo lớp",
                 statement=r'''
Phòng đào tạo có danh sách điểm của sinh viên thuộc nhiều lớp và cần tính điểm trung bình của từng lớp.

**Input:**

- Dòng đầu chứa số nguyên `n` (`n >= 1`) là số sinh viên.
- `n` dòng tiếp theo, mỗi dòng có dạng `ten lop diem`, cách nhau bởi dấu cách. `ten` và `lop` là một
  từ không chứa dấu cách, `diem` là số thực từ 0 đến 10.

**Output:** mỗi lớp một dòng có dạng `lop: trung_binh`, trong đó `trung_binh` là điểm trung bình của
lớp, in với **đúng 2 chữ số thập phân**. Các lớp được in theo **thứ tự xuất hiện lần đầu** trong input.

Ví dụ, với input

```text
5
An K70A 8.5
Binh K70B 7
Chi K70A 9.5
Dung K70C 6
Em K70B 8
```

chương trình in ra

```text
K70A: 9.00
K70B: 7.50
K70C: 6.00
```

Đọc dữ liệu bằng `input()` **không kèm lời nhắc**.
''',
                 starter=r'''
# Đọc dữ liệu bằng input() và in kết quả bằng print()
''',
                 solution=r'''
n = int(input())

tong = {}        # lớp -> tổng điểm
so_luong = {}    # lớp -> số sinh viên

for _ in range(n):
    ten, lop, diem = input().split()
    diem = float(diem)
    if lop not in tong:          # lần đầu gặp lớp này
        tong[lop] = 0
        so_luong[lop] = 0
    tong[lop] += diem
    so_luong[lop] += 1

# dict giữ thứ tự chèn nên các lớp được in theo thứ tự xuất hiện lần đầu
for lop in tong:
    print(f"{lop}: {tong[lop] / so_luong[lop]:.2f}")
''',
                 hints=["Mỗi dòng dữ liệu tách bằng `input().split()` thành ba chuỗi; nhớ ép điểm sang `float`.",
                        "Dùng hai dict làm bộ tích luỹ: một dict cộng dồn tổng điểm theo lớp, một dict đếm số sinh viên theo lớp.",
                        "Dict giữ thứ tự chèn, nên `for lop in tong` cho đúng thứ tự xuất hiện. In bằng `f\"{lop}: {tb:.2f}\"`."],
                 tests=[dict(stdin="5\nAn K70A 8.5\nBinh K70B 7\nChi K70A 9.5\nDung K70C 6\nEm K70B 8\n",
                             stdout="K70A: 9.00\nK70B: 7.50\nK70C: 6.00\n"),
                        dict(stdin="1\nAn K70A 10\n", stdout="K70A: 10.00\n"),
                        dict(stdin="3\nA L1 7\nB L1 8\nC L1 8\n", stdout="L1: 7.67\n"),
                        dict(stdin="4\nA CNTT 5\nB KHMT 9\nC KHMT 9\nD KHMT 10\n",
                             stdout="CNTT: 5.00\nKHMT: 9.33\n"),
                        dict(stdin="4\nA Z 1\nB A 2\nC Z 3\nD M 4\n", stdout="Z: 2.00\nA: 2.00\nM: 4.00\n"),
                        dict(stdin="6\nA X 0\nB Y 0.5\nC X 10\nD Y 1.5\nE X 5\nF Z 7.25\n",
                             stdout="X: 5.00\nY: 1.00\nZ: 7.25\n"),
                        dict(stdin="2\nA K1 8.75\nB K1 9.25\n", stdout="K1: 9.00\n")]),
        ],
    ),

    # ------------------------------------------------------------ TIẾN ĐỘ 2
    td2=dict(
        title="Thi thử Tiến độ 2",
        minutes=90,
        intro=r'''
Đề gồm 4 bài thuộc phạm vi Bài 9–13: tìm kiếm nhị phân, lớp và phương thức, đệ quy, ngoại lệ và đọc tệp.
Làm trong 90 phút như thi thật: không mở gợi ý, không tra cứu tài liệu, không dùng AI; bạn được
chạy thử chương trình bao nhiêu lần tùy ý. Bài chỉ được chấm và hiện lời giải mẫu sau khi nộp.
''',
        exercises=[
            dict(id="td2-e01", topic="algo", level=2, mode="function",
                 title="Vị trí đầu tiên trong dãy đã sắp xếp",
                 statement=r'''
`arr` là một list số nguyên **đã sắp xếp tăng dần**, có thể chứa các phần tử **trùng nhau**.

Viết hàm `tim_dau_tien(arr, x)` trả về **chỉ số nhỏ nhất** `i` sao cho `arr[i] == x`. Nếu `x` không có
trong `arr`, trả về `-1`.

Yêu cầu dùng **tìm kiếm nhị phân**: mỗi bước so sánh với phần tử ở giữa và loại đi một nửa đoạn đang
xét. Lời giải duyệt tuần tự từ đầu dãy không đạt yêu cầu của đề, kể cả khi qua được các ca thử.

Ví dụ:

- `tim_dau_tien([1, 3, 3, 3, 5, 7], 3)` trả về `1`
- `tim_dau_tien([2, 2, 2, 2], 2)` trả về `0`
- `tim_dau_tien([1, 2, 4, 8], 5)` trả về `-1`
''',
                 starter=r'''
def tim_dau_tien(arr, x):
    """Trả về chỉ số nhỏ nhất i sao cho arr[i] == x, hoặc -1 nếu không có.

    Tiền điều kiện: arr là list số nguyên đã sắp xếp tăng dần (có thể rỗng, có thể trùng).
    """
    # Viết code của bạn ở đây
    pass
''',
                 solution=r'''
def tim_dau_tien(arr, x):
    """Trả về chỉ số nhỏ nhất i sao cho arr[i] == x, hoặc -1 nếu không có."""
    left, right = 0, len(arr) - 1
    ket_qua = -1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == x:
            ket_qua = mid        # ghi nhận vị trí này...
            right = mid - 1      # ...rồi tìm tiếp ở nửa trái xem còn vị trí nào nhỏ hơn
        elif arr[mid] < x:
            left = mid + 1
        else:
            right = mid - 1
    return ket_qua
''',
                 hints=["Bắt đầu từ cài đặt tìm kiếm nhị phân trong slide: `left`, `right`, `mid = (left + right) // 2`, lặp khi `left <= right`.",
                        "Khi `arr[mid] == x`, đừng `return` ngay: bên trái `mid` vẫn có thể còn phần tử bằng `x`.",
                        "Lưu `mid` vào một biến kết quả rồi thu hẹp về nửa trái bằng `right = mid - 1`. Hết vòng lặp thì trả về biến đó (ban đầu là `-1`)."],
                 tests=[dict(call="tim_dau_tien([1, 3, 3, 3, 5, 7], 3)", expect="1"),
                        dict(call="tim_dau_tien([], 4)", expect="-1"),
                        dict(call="tim_dau_tien([2, 2, 2, 2], 2)", expect="0"),
                        dict(call="tim_dau_tien([1, 2, 4, 8], 8)", expect="3"),
                        dict(call="tim_dau_tien([1, 2, 4, 8], 1)", expect="0"),
                        dict(call="tim_dau_tien([1, 2, 4, 8], 5)", expect="-1"),
                        dict(call="tim_dau_tien([5], 5)", expect="0"),
                        dict(call="tim_dau_tien([1, 1, 2, 2, 2, 3, 3], 3)", expect="5"),
                        dict(call="tim_dau_tien([1, 1, 2, 2, 2, 3, 3], 2)", expect="2"),
                        dict(call="tim_dau_tien([10, 20, 30], 35)", expect="-1"),
                        dict(call="tim_dau_tien([0] * 50000 + [1] * 50000, 1)", expect="50000",
                             label="tim_dau_tien([0] * 50000 + [1] * 50000, 1)")]),

            dict(id="td2-e02", topic="oop", level=2, mode="function",
                 title="Lớp PhanSo",
                 statement=r'''
Định nghĩa lớp `PhanSo` biểu diễn một phân số với tử số và mẫu số là số nguyên.

**Hàm khởi tạo** `PhanSo(tu, mau)`:

- Nếu `mau == 0` thì ném `ValueError`.
- Phân số luôn được lưu ở dạng **tối giản** với **mẫu số dương** trong hai thuộc tính `tu` và `mau`.
  Ví dụ `PhanSo(6, 8)` có `tu == 3`, `mau == 4`; `PhanSo(2, -4)` có `tu == -1`, `mau == 2`;
  `PhanSo(0, 7)` có `tu == 0`, `mau == 1`.

**`__str__`** trả về chuỗi dạng `"tu/mau"`; riêng khi mẫu số bằng 1 thì chỉ trả về tử số, ví dụ `"2"`.

**`__eq__`**: hai phân số bằng nhau khi cùng giá trị, ví dụ `PhanSo(1, 2) == PhanSo(3, 6)` là `True`.
So sánh với một giá trị không phải `PhanSo` thì trả về `False`.

**Phương thức `cong(other)`** trả về một `PhanSo` **mới** là tổng của hai phân số; không thay đổi hai
phân số ban đầu.

Ví dụ:

```python
a = PhanSo(1, 2)
b = PhanSo(1, 3)
print(a.cong(b))          # 5/6
print(PhanSo(10, 5))      # 2
print(a == PhanSo(2, 4))  # True
```
''',
                 starter=r'''
class PhanSo:
    """Phân số tu/mau, luôn ở dạng tối giản với mẫu số dương."""

    def __init__(self, tu, mau):
        # Viết code của bạn ở đây
        pass
''',
                 solution=r'''
def ucln(a, b):
    """Ước chung lớn nhất của |a| và |b| (thuật toán Euclid)."""
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a


class PhanSo:
    """Phân số tu/mau, luôn ở dạng tối giản với mẫu số dương."""

    def __init__(self, tu, mau):
        if mau == 0:
            raise ValueError("Mẫu số phải khác 0")
        if mau < 0:                  # đưa dấu về tử số
            tu, mau = -tu, -mau
        g = ucln(tu, mau)            # mau != 0 nên g >= 1
        self.tu = tu // g
        self.mau = mau // g

    def __str__(self):
        if self.mau == 1:
            return str(self.tu)
        return str(self.tu) + "/" + str(self.mau)

    def __eq__(self, other):
        return (type(other) == PhanSo
                and self.tu == other.tu
                and self.mau == other.mau)

    def cong(self, other):
        tu_moi = self.tu * other.mau + other.tu * self.mau
        mau_moi = self.mau * other.mau
        return PhanSo(tu_moi, mau_moi)   # hàm khởi tạo tự rút gọn
''',
                 hints=["Trong `__init__`: kiểm tra `mau == 0` trước và `raise ValueError(...)`; nếu `mau < 0` thì đổi dấu cả tử và mẫu.",
                        "Rút gọn bằng ước chung lớn nhất: viết một hàm phụ dùng thuật toán Euclid (`while b != 0: a, b = b, a % b`), rồi chia cả tử và mẫu bằng `//`.",
                        "Vì mọi phân số đều đã tối giản, `__eq__` chỉ cần so `tu` với `tu`, `mau` với `mau` (sau khi kiểm tra kiểu của `other`). `cong` trả về `PhanSo(a.tu * b.mau + b.tu * a.mau, a.mau * b.mau)`."],
                 tests=[dict(call="str(PhanSo(1, 2))", expect="'1/2'"),
                        dict(call="str(PhanSo(6, 8))", expect="'3/4'"),
                        dict(call="str(PhanSo(2, -4))", expect="'-1/2'"),
                        dict(call="str(PhanSo(-3, -9))", expect="'1/3'"),
                        dict(call="str(PhanSo(10, 5))", expect="'2'"),
                        dict(call="str(PhanSo(0, 7))", expect="'0'"),
                        dict(setup="p = PhanSo(4, -6)", call="(p.tu, p.mau)", expect="(-2, 3)"),
                        dict(call="print(PhanSo(9, 12))", stdout="3/4\n"),
                        dict(call="PhanSo(1, 2) == PhanSo(3, 6)", expect="True"),
                        dict(call="PhanSo(1, 2) == PhanSo(1, 3)", expect="False"),
                        dict(call="PhanSo(1, 2) == 0.5", expect="False"),
                        dict(setup="a = PhanSo(1, 2)\nb = PhanSo(1, 3)", call="str(a.cong(b))", expect="'5/6'"),
                        dict(call="str(PhanSo(1, 6).cong(PhanSo(1, 3)))", expect="'1/2'"),
                        dict(call="str(PhanSo(1, 2).cong(PhanSo(-1, 2)))", expect="'0'"),
                        dict(call="PhanSo(1, 2).cong(PhanSo(1, 2)) == PhanSo(1, 1)", expect="True"),
                        dict(setup="a = PhanSo(1, 2)\nb = a.cong(PhanSo(1, 2))", call="str(a)", expect="'1/2'"),
                        dict(call="PhanSo(3, 0)", raises="ValueError")]),

            dict(id="td2-e03", topic="rec", level=2, mode="function",
                 title="Độ sâu lồng nhau",
                 statement=r'''
**Độ sâu** của một list được định nghĩa như sau:

- List không chứa list con nào (kể cả list rỗng `[]`) có độ sâu **1**.
- Ngược lại, độ sâu bằng **1 cộng với độ sâu lớn nhất** trong các list con của nó.

Viết hàm `do_sau(lst)` trả về độ sâu của `lst`. Các phần tử không phải list (số, chuỗi...) không làm
tăng độ sâu. Bài này **bắt buộc dùng đệ quy**, vì không biết trước list lồng nhau bao nhiêu mức.

Ví dụ:

- `do_sau([1, 2, 3])` trả về `1`
- `do_sau([1, [2, [3]]])` trả về `3`
- `do_sau([[], []])` trả về `2`
''',
                 starter=r'''
def do_sau(lst):
    """Trả về độ sâu lồng nhau của lst (list phẳng hoặc rỗng có độ sâu 1).

    Tham số:
        lst (list): phần tử là giá trị bất kỳ hoặc list khác, lồng nhau tùy ý.
    """
    # Viết code của bạn ở đây
    pass
''',
                 solution=r'''
def do_sau(lst):
    """Trả về độ sâu lồng nhau của lst (list phẳng hoặc rỗng có độ sâu 1)."""
    sau_nhat = 0                         # độ sâu lớn nhất trong các list con
    for item in lst:
        if isinstance(item, list):       # trường hợp đệ quy: phần tử là list
            d = do_sau(item)
            if d > sau_nhat:
                sau_nhat = d
    # Không có list con nào thì sau_nhat vẫn là 0 -> trả về 1 (trường hợp cơ sở)
    return 1 + sau_nhat
''',
                 hints=["Giống hàm in mục lục trong slide: duyệt từng phần tử, dùng `isinstance(item, list)` để biết phần tử có phải list con không.",
                        "Với mỗi list con, gọi đệ quy `do_sau(item)` và giữ lại giá trị lớn nhất (mẫu tích luỹ \"tìm lớn nhất\", khởi tạo bằng 0).",
                        "Kết quả là `1 + (độ sâu lớn nhất của các list con)`. Nếu không có list con nào, giá trị lớn nhất vẫn là 0 nên hàm trả về 1."],
                 tests=[dict(call="do_sau([])", expect="1"),
                        dict(call="do_sau([1, 2, 3])", expect="1"),
                        dict(call="do_sau([1, [2, [3]]])", expect="3"),
                        dict(call="do_sau([[], []])", expect="2"),
                        dict(call="do_sau([[[[]]]])", expect="4"),
                        dict(call="do_sau([1, [2, 3], [4, [5, [6]]], 7])", expect="4"),
                        dict(call='do_sau(["a", ["b", "c"], "d"])', expect="2"),
                        dict(call="do_sau([[1], [[2]], [[[3]]], [4]])", expect="4")]),

            dict(id="td2-e04", topic="file", level=3, mode="function",
                 title="Đọc tệp điểm có dòng lỗi",
                 statement=r'''
Một tệp văn bản lưu điểm, mỗi dòng có dạng `ten,diem`, ví dụ:

```text
An,8.5
Binh;7
Chi,chin

Dung,6
```

Viết hàm `doc_diem(ten_tep)` đọc tệp và trả về một **tuple** `(diem, so_dong_loi)`:

- `diem` là dict ánh xạ tên (chuỗi, đã bỏ khoảng trắng ở hai đầu) tới điểm kiểu `float`.
- `so_dong_loi` là số dòng **không hợp lệ**. Một dòng hợp lệ khi tách theo dấu phẩy được **đúng hai
  phần** và phần thứ hai đổi được sang `float`.
- Dòng trống (chỉ gồm khoảng trắng) được bỏ qua và **không** tính là dòng lỗi.
- Nếu một tên xuất hiện nhiều lần, lấy điểm của lần xuất hiện sau cùng.

Với tệp ví dụ ở trên, hàm trả về `({'An': 8.5, 'Dung': 6.0}, 2)`.

Dùng `try/except` để bỏ qua dòng lỗi. Nếu tệp không tồn tại, **không bắt** ngoại lệ: hãy để
`FileNotFoundError` lan ra ngoài hàm.
''',
                 starter=r'''
def doc_diem(ten_tep):
    """Đọc tệp điểm, mỗi dòng dạng "ten,diem".

    Trả về:
        tuple: (dict ten -> diem kiểu float, số dòng không hợp lệ).
    Ngoại lệ:
        FileNotFoundError nếu tệp không tồn tại.
    """
    # Viết code của bạn ở đây
    pass
''',
                 solution=r'''
def doc_diem(ten_tep):
    """Đọc tệp điểm, mỗi dòng dạng "ten,diem"."""
    diem = {}
    so_loi = 0
    with open(ten_tep, "r") as f:        # tệp không tồn tại -> FileNotFoundError tự lan ra
        for dong in f:
            dong = dong.strip()
            if dong != "":               # bỏ qua dòng trống
                try:
                    # Không đúng 2 phần -> ValueError khi gán; điểm không phải số -> ValueError của float()
                    ten, gia_tri = dong.split(",")
                    diem[ten.strip()] = float(gia_tri)
                except ValueError:
                    so_loi += 1
    return diem, so_loi
''',
                 hints=["Mở tệp bằng `with open(ten_tep, \"r\") as f:` rồi `for dong in f:` để đọc từng dòng; `dong.strip()` bỏ ký tự xuống dòng và khoảng trắng.",
                        "`ten, gia_tri = dong.split(\",\")` ném `ValueError` nếu không tách được đúng hai phần; `float(gia_tri)` cũng ném `ValueError` nếu không phải số.",
                        "Đặt hai lệnh đó trong `try`, và trong `except ValueError:` tăng biến đếm dòng lỗi. Đừng bọc lệnh `open` trong `try`, để `FileNotFoundError` lan ra ngoài."],
                 tests=[dict(files={"diem.txt": "An,8.5\nBinh,7\nChi,9.25\n"},
                             call="doc_diem('diem.txt')",
                             expect="({'An': 8.5, 'Binh': 7.0, 'Chi': 9.25}, 0)"),
                        dict(files={"lop.txt": "An,8.5\nBinh;7\nChi,chin\n\nDung,6\n"},
                             call="doc_diem('lop.txt')",
                             expect="({'An': 8.5, 'Dung': 6.0}, 2)"),
                        dict(files={"rong.txt": ""},
                             call="doc_diem('rong.txt')", expect="({}, 0)"),
                        dict(files={"cach.txt": "  An , 8 \nBinh,  7.5\n   \n"},
                             call="doc_diem('cach.txt')",
                             expect="({'An': 8.0, 'Binh': 7.5}, 0)"),
                        dict(files={"trung.txt": "An,5\nBinh,6\nAn,9\n"},
                             call="doc_diem('trung.txt')",
                             expect="({'An': 9.0, 'Binh': 6.0}, 0)"),
                        dict(files={"cuoi.txt": "An,1\nBinh,2"},
                             call="doc_diem('cuoi.txt')",
                             expect="({'An': 1.0, 'Binh': 2.0}, 0)"),
                        dict(files={"loi.txt": "abc\nEm,10,9\nx,y\n"},
                             call="doc_diem('loi.txt')", expect="({}, 3)"),
                        dict(files={"kieu.txt": "An,7\n"},
                             call="type(doc_diem('kieu.txt')[0]['An']).__name__",
                             expect="'float'",
                             label="Điểm trong dict phải có kiểu float"),
                        dict(call="doc_diem('khong_co.txt')", raises="FileNotFoundError")]),
        ],
    ),
)
