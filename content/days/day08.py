DAY = dict(
    day=8,
    theory=[
        dict(h="Tạo list, chỉ số và slicing", md=r'''
**List** (danh sách) gom nhiều giá trị vào một biến, để xử lý cả nhóm bằng vòng lặp thay vì đặt tên
cho từng giá trị. List là tập hợp **có thứ tự**, **thay đổi được** (mutable), viết trong `[ ]`, các
phần tử cách nhau bằng dấu phẩy.

Chỉ số và cắt lát hoạt động **y như với chuỗi** ở ngày 2: chỉ số bắt đầu từ `0`, chỉ số âm đếm từ
cuối (`-1` là phần tử cuối), và `ds[a:b]` lấy từ chỉ số `a` đến **trước** `b`.

```python
diem = [7.5, 9.0, 6.0, 8.5, 10.0]
print(diem[0], diem[-1])    # 7.5 10.0
print(diem[1:4])            # [9.0, 6.0, 8.5]   chỉ số 1, 2, 3 (không gồm 4)
print(diem[:2], diem[3:])   # [7.5, 9.0] [8.5, 10.0]
print(diem[::2])            # [7.5, 6.0, 10.0]  bước nhảy 2
print(diem[::-1])           # [10.0, 8.5, 6.0, 9.0, 7.5]  đảo ngược

diem[2] = 6.5               # sửa phần tử ở chỉ số 2
print(diem)                 # [7.5, 9.0, 6.5, 8.5, 10.0]
```

Hai dòng cuối là điểm khác với chuỗi: chuỗi bất biến, còn list **sửa được từng phần tử** bằng cách
gán vào một chỉ số.

Cú pháp slicing là `ds[bắt_đầu:kết_thúc:bước]` và luôn tạo ra một **list mới**. Sửa list mới đó
không làm đổi list gốc (riêng list chứa list thì chỉ cấp trên cùng được chép, như đã thấy ở ngày 5).

> ⚠️ Chỉ số ngoài phạm vi gây `IndexError`. List 5 phần tử chỉ có chỉ số 0 đến 4, nên đọc `diem[5]` hay gán `diem[5] = 6.5` đều lỗi: gán vào chỉ số không làm list dài ra, muốn thêm phần tử phải dùng `append`. Slicing thì không lỗi: `diem[3:100]` cho `[8.5, 10.0]`.
'''),
        dict(h="Phép toán và hàm dựng sẵn với list", md=r'''
List và chuỗi đều là dãy, nên nhiều phép toán quen thuộc với chuỗi cũng dùng được cho list:

```python
a = [1, 2, 3]
print(len(a))                   # 3
print(a + [4, 5])               # [1, 2, 3, 4, 5]  nối, tạo list mới
print([0] * 3)                  # [0, 0, 0]        lặp
print(2 in a, 9 not in a)       # True True
print(min(a), max(a), sum(a))   # 1 3 6
print(sum(a) / len(a))          # 2.0  -> trung bình cộng
```

| Phép toán | Ý nghĩa | Lưu ý |
|---|---|---|
| `a + b` | Nối hai list thành một **list mới** | Cả hai vế phải là list: `a + 4` gây `TypeError`, phải viết `a + [4]` |
| `a * n` | Lặp lại `n` lần | Hay dùng để tạo sẵn list gồm `n` số 0: `[0] * n` |
| `x in a` | `x` có bằng một phần tử nào của `a` không | So cả kiểu dữ liệu: `"2" in [1, 2, 3]` là `False` |
| `len`, `min`, `max`, `sum` | Số phần tử, nhỏ nhất, lớn nhất, tổng | Làm thay cả một vòng lặp tích luỹ của ngày 4 |

Sau tất cả các lệnh trên, `a` vẫn là `[1, 2, 3]`: `+` và `*` tạo ra list mới chứ không sửa `a`.

List có thể rỗng (`[]`), có thể trộn kiểu như `[1, "two", 3.0]` (nhưng nên đồng nhất), và có thể
chứa list khác. List là nền tảng cho các cấu trúc lớn hơn như bảng điểm hay ma trận.
'''),
        dict(h="Phương thức thêm, xoá, tìm, sắp xếp", md=r'''
List có sẵn nhiều **phương thức** (hàm gọi bằng dấu chấm sau tên list) để thêm, xoá, tìm và sắp xếp:

| Phương thức | Tác dụng |
|---|---|
| `ds.append(x)` | Thêm `x` vào cuối |
| `ds.insert(i, x)` | Chèn `x` vào trước vị trí `i` |
| `ds.extend(ds2)` | Nối mọi phần tử của `ds2` vào cuối |
| `ds.remove(x)` | Xoá lần xuất hiện **đầu tiên** của giá trị `x`; không có thì `ValueError` |
| `ds.pop()`, `ds.pop(i)` | Xoá và **trả về** phần tử cuối, hoặc phần tử tại chỉ số `i` |
| `ds.sort()`, `ds.sort(reverse=True)` | Sắp xếp tăng dần, giảm dần |
| `ds.reverse()` | Đảo ngược thứ tự |
| `ds.index(x)` | Chỉ số của lần xuất hiện đầu tiên; không có thì `ValueError` |
| `ds.count(x)` | Số lần `x` xuất hiện |

```python
nums = [10, 20, 30, 40, 50]
nums.append(60)       # [10, 20, 30, 40, 50, 60]
nums.insert(2, 25)    # [10, 20, 25, 30, 40, 50, 60]
nums.remove(30)       # [10, 20, 25, 40, 50, 60]
cuoi = nums.pop()     # cuoi = 60, nums = [10, 20, 25, 40, 50]
dau = nums.pop(0)     # dau = 10,  nums = [20, 25, 40, 50]
```

Khi đọc một lời gọi, hãy hỏi trước tiên: thứ trong ngoặc là **chỉ số** hay **giá trị**?

- `insert(2, 25)`: số đầu là **chỉ số**, số sau là giá trị. Số 25 được đặt vào chỉ số 2, các phần
  tử từ đó trở đi dịch sang phải một ô.
- `remove(30)`: 30 là **giá trị** cần xoá, không phải chỉ số 30. Python tìm từ trái sang và xoá số
  30 đầu tiên nó gặp.
- `pop(0)`: 0 là **chỉ số**. Khác với `remove`, `pop` còn **trả về** phần tử vừa xoá, nên có thể gán
  nó vào một biến như `dau = nums.pop(0)`.

Nhớ cặp dễ nhầm: `remove` xoá theo **giá trị**, `pop` xoá theo **chỉ số**.

> ⚠️ `remove(x)` và `index(x)` gây `ValueError` khi `x` không có trong list. Nếu chưa chắc thì kiểm
> tra `x in ds` trước rồi mới gọi.
'''),
        dict(h="Sửa tại chỗ hay tạo list mới?", md=r'''
Mọi thao tác trên list thuộc một trong hai nhóm, và nhầm nhóm là nguồn lỗi lớn nhất của chủ đề này:

- **Sửa tại chỗ** (in place): thay đổi chính list đang có. Các phương thức `append`, `insert`,
  `extend`, `remove`, `sort`, `reverse` thuộc nhóm này. Việc của chúng là sửa, nên chúng không đưa
  lại kết quả nào: giá trị trả về là `None`.
- **Tạo list mới**: `sorted(ds)`, slicing và `+` tạo ra một list mới rồi trả về nó, để nguyên list cũ.

```python
a = [3, 1, 2]
b = sorted(a)     # b = [1, 2, 3], a vẫn là [3, 1, 2]
c = a.sort()      # a thành [1, 2, 3], còn c là None
```

Dòng cuối làm hai việc: `a.sort()` sắp xếp chính `a`, rồi giá trị trả về của nó (là `None`) được
gán cho `c`. Từ đó sinh ra lỗi kinh điển:

```python
a = [3, 1, 2]
a = a.sort()      # a vừa được sắp xếp xong thì bị gán đè bằng None
print(a)          # None
```

Cách nhớ: phương thức sửa tại chỗ thì viết **đứng riêng một dòng** (`a.sort()`); thao tác tạo list
mới thì **phải gán** kết quả vào một biến (`b = sorted(a)`), không gán là mất.

| Muốn | Sửa tại chỗ | Tạo list mới |
|---|---|---|
| Sắp xếp | `a.sort()` | `sorted(a)` |
| Đảo ngược | `a.reverse()` | `a[::-1]` |
| Thêm một phần tử | `a.append(x)` | `a + [x]` |
| Thêm nhiều phần tử | `a.extend(b)` | `a + b` |

Chọn cột nào? Nếu sau đó vẫn cần list gốc (ví dụ còn phải tra vị trí ban đầu của một phần tử) thì
tạo list mới; nếu không cần nữa thì sửa tại chỗ cho gọn.
'''),
        dict(h="Tính khả biến và alias", md=r'''
Mục này cần một hình dung đúng về biến: biến không phải cái hộp **chứa** list, mà là một **cái tên
trỏ tới** đối tượng list nằm trong bộ nhớ. Phép gán `b = a` không sao chép gì cả; nó chỉ gắn thêm
tên `b` vào **cùng** list đó. Hai tên cùng trỏ một đối tượng gọi là **alias** (bí danh), và sửa qua
tên này thì tên kia cũng thấy.

> `b = a` giống gửi cho bạn **đường dẫn** tới một tài liệu dùng chung: ai sửa thì người kia cũng
> thấy. `c = a[:]` giống tải về một **bản sao**: sửa bản sao không ảnh hưởng bản gốc.

```python
a = [1, 2, 3]
b = a            # alias: a và b là cùng một list
c = a[:]         # bản sao (cũng có thể viết list(a) hoặc a.copy())
b.append(4)
print(a)         # [1, 2, 3, 4]  -> a thay đổi theo b
print(c)         # [1, 2, 3]     -> bản sao không đổi
```

Có ba tên nhưng trong bộ nhớ chỉ có **hai** list:

| Tên | Trỏ tới | Sau `b.append(4)` |
|---|---|---|
| `a` và `b` | Cùng một list | `[1, 2, 3, 4]` |
| `c` | Một list khác, là bản sao do `a[:]` tạo ra | `[1, 2, 3]` |

`b.append(4)` sửa tại chỗ list mà `b` trỏ tới. Đó cũng chính là list của `a`, nên in `a` thấy số 4.

Chuyện này chỉ xảy ra với kiểu **khả biến** (mutable), tức kiểu sửa tại chỗ được, như list. Số và
chuỗi không sửa tại chỗ được, nên hai tên cùng trỏ một số hay một chuỗi không gây rắc rối gì.

> ⚠️ Phân biệt **sửa** với **gán lại**. `b.append(4)` sửa list chung. Còn `b = [9]` cho tên `b` trỏ
> sang một list khác: từ đó `a` và `b` hết liên quan, và `a` không đổi.

Slide Bài 8 nhắc: thao tác trên list có thể ảnh hưởng trực tiếp đến dữ liệu gốc. Khi cần giữ dữ
liệu gốc, hãy sao chép trước rồi mới sửa trên bản sao.
'''),
        dict(h="List làm đối số của hàm", md=r'''
Truyền list vào hàm cũng là một phép gán: khi gọi `them_diem(diem, 9)`, Python gán ngầm `ds = diem`.
Vậy tham số `ds` là một **alias** của list bên ngoài, và mọi điều ở mục trước áp dụng nguyên xi:

- Hàm **sửa** list (`append`, `sort`, gán `ds[i] = ...`) thì bên ngoài thấy thay đổi, dù hàm không
  `return` gì.
- Hàm **gán lại** tên tham số (`ds = ...`) thì chỉ đổi cái tên cục bộ, không ảnh hưởng gì tới bên ngoài.

```python
def them_diem(ds, d):
    ds.append(d)        # sửa chính list được truyền vào

def lam_moi(ds):
    ds = []             # chỉ cho tên cục bộ ds trỏ sang một list khác

diem = [7, 8]
them_diem(diem, 9)
lam_moi(diem)
print(diem)             # [7, 8, 9]
```

1. `them_diem(diem, 9)`: `ds` trỏ tới cùng list với `diem`. `ds.append(9)` sửa list đó, nên `diem`
   thành `[7, 8, 9]`.
2. `lam_moi(diem)`: lúc đầu `ds` cũng trỏ tới list của `diem`. Lệnh `ds = []` tạo một list rỗng mới
   và cho tên `ds` trỏ sang đó. List của `diem` không bị đụng tới; hàm kết thúc thì `ds` biến mất
   cùng list rỗng kia.

Vì hàm có thể âm thầm sửa dữ liệu của người gọi, đặc tả của hàm nên nói rõ hàm **sửa list tại chỗ**
hay **trả về list mới**. Muốn không đụng tới list gốc: `ban_sao = ds[:]` rồi làm việc trên `ban_sao`.
'''),
    ],
    pitfalls=[
        r'''`a = a.sort()` biến `a` thành `None`, vì `sort()` sửa tại chỗ và không trả về gì. Viết `a.sort()` đứng riêng, hoặc `a = sorted(a)`.''',
        r'''`b = a` không tạo bản sao. Muốn sao chép phải viết `a[:]`, `list(a)` hoặc `a.copy()`.''',
        r'''`a.append([4, 5])` thêm **một** phần tử là cả list `[4, 5]`; `a.extend([4, 5])` mới thêm hai phần tử `4` và `5`.''',
        r'''List `n` phần tử chỉ có chỉ số `0` đến `n - 1`. Gán `grades[5] = 6.5` trên list 5 phần tử gây `IndexError`; muốn thêm phải dùng `append`.''',
        r'''`remove(x)` xoá theo giá trị và chỉ xoá lần xuất hiện đầu tiên; `pop(i)` xoá theo chỉ số và trả về phần tử bị xoá.''',
        r'''Slicing không gồm biên phải: `a[1:4]` lấy các chỉ số 1, 2, 3.''',
        r'''Hàm sửa list được truyền vào thì list bên ngoài cũng đổi. Nếu đề yêu cầu "không làm thay đổi list gốc", hãy sao chép trước khi `sort` hay `remove`.''',
    ],
    quiz=[
        dict(id="d08-q01", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
nums = [10, 20, 30, 40, 50]
print(nums[1], nums[-1], nums[1:4])
''',
             options=["20 50 [20, 30, 40]", "10 50 [10, 20, 30, 40]", "20 50 [20, 30, 40, 50]", "20 40 [20, 30, 40]"],
             answer=0, verify="stdout",
             explain=r'''Chỉ số bắt đầu từ 0 nên `nums[1]` là `20`; `nums[-1]` là phần tử cuối `50`; `nums[1:4]` lấy chỉ số 1, 2, 3, không gồm 4.'''),
        dict(id="d08-q02", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [1, 2, 3, 4, 5, 6]
print(a[::2], a[-2:], a[::-1][0])
''',
             options=["[1, 3, 5] [5, 6] 6", "[2, 4, 6] [5, 6] 6", "[1, 3, 5] [4, 5] 6", "[1, 3, 5] [5, 6] 1"],
             answer=0, verify="stdout",
             explain=r'''`a[::2]` lấy cách một phần tử bắt đầu từ chỉ số 0. `a[-2:]` là hai phần tử cuối. `a[::-1]` là list đảo ngược nên phần tử đầu của nó là `6`.'''),
        dict(id="d08-q03", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [1, 2, 3]
a.append([4, 5])
print(len(a))
b = [1, 2, 3]
b.extend([4, 5])
print(len(b))
''',
             options=["4\n5", "5\n5", "4\n4", "5\n4"], answer=0, verify="stdout",
             explain=r'''`append` thêm đúng một phần tử (ở đây là cả list `[4, 5]`) nên `a` có 4 phần tử. `extend` nối từng phần tử của `[4, 5]` nên `b` có 5 phần tử.'''),
        dict(id="d08-q04", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
nums = [10, 20, 30, 40, 50]
nums.insert(2, 25)
nums.remove(40)
x = nums.pop()
y = nums.pop(0)
print(nums, x, y)
''',
             options=["[20, 25, 30] 50 10", "[10, 20, 25, 30] 50 10", "[20, 25, 30] 10 50", "[20, 30, 25] 50 10"],
             answer=0, verify="stdout",
             explain=r'''Sau `insert`: `[10, 20, 25, 30, 40, 50]`. Sau `remove(40)`: `[10, 20, 25, 30, 50]`. `pop()` lấy ra phần tử cuối `50`, `pop(0)` lấy ra phần tử đầu `10`, còn lại `[20, 25, 30]`.'''),
        dict(id="d08-q05", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [3, 1, 2]
b = a.sort()
print(a, b)
''',
             options=["[1, 2, 3] None", "[3, 1, 2] [1, 2, 3]", "[1, 2, 3] [1, 2, 3]", "[3, 1, 2] None"],
             answer=0, verify="stdout",
             explain=r'''`sort()` sắp xếp chính list `a` và trả về `None`, nên `b` là `None`. Đây là lý do không được viết `a = a.sort()`.'''),
        dict(id="d08-q06", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [3, 1, 2]
b = sorted(a, reverse=True)
print(a, b)
''',
             options=["[3, 1, 2] [3, 2, 1]", "[3, 2, 1] [3, 2, 1]", "[3, 1, 2] [1, 2, 3]", "[3, 2, 1] None"],
             answer=0, verify="stdout",
             explain=r'''`sorted` trả về một list mới và không đụng tới `a`. Có `reverse=True` nên list mới giảm dần: `[3, 2, 1]`.'''),
        dict(id="d08-q07", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [1, 2, 3]
b = a
c = a[:]
b.append(4)
c.append(5)
print(a, b, c)
''',
             options=["[1, 2, 3, 4] [1, 2, 3, 4] [1, 2, 3, 5]",
                      "[1, 2, 3] [1, 2, 3, 4] [1, 2, 3, 5]",
                      "[1, 2, 3, 4, 5] [1, 2, 3, 4, 5] [1, 2, 3, 4, 5]",
                      "[1, 2, 3, 4] [1, 2, 3, 4] [1, 2, 3, 4, 5]"],
             answer=0, verify="stdout",
             explain=r'''`b = a` là alias nên `b.append(4)` cũng làm `a` thay đổi. `c = a[:]` là bản sao được tạo **trước** khi thêm 4, nên `c` chỉ có thêm `5`.'''),
        dict(id="d08-q08", topic="list", type="bug",
             q="Đây là câu hỏi trong slide Bài 8. Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
grades = [9.0, 8.5, 7.5, 10.0, 9.5]
grades[5] = 6.5
print(grades)
''',
             options=["Lỗi IndexError", "In ra: [9.0, 8.5, 7.5, 10.0, 9.5, 6.5]", "In ra: [9.0, 8.5, 7.5, 10.0, 6.5]", "Lỗi KeyError"],
             answer=0, verify="error:IndexError",
             explain=r'''List có 5 phần tử với chỉ số 0 đến 4. Chỉ số 5 không tồn tại và phép gán theo chỉ số không tự nới rộng list, nên Python ném `IndexError`. Muốn thêm: `grades.append(6.5)`.'''),
        dict(id="d08-q09", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def them_diem(ds, d):
    ds.append(d)

def gan_lai(ds):
    ds = [0, 0]

diem = [7, 8]
them_diem(diem, 9)
gan_lai(diem)
print(diem)
''',
             options=["[7, 8, 9]", "[7, 8]", "[0, 0]", "[0, 0, 9]"], answer=0, verify="stdout",
             explain=r'''`them_diem` sửa chính list được truyền vào nên `diem` có thêm `9`. `gan_lai` chỉ cho tên cục bộ `ds` trỏ sang list mới, list bên ngoài không đổi.'''),
        dict(id="d08-q10", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [1, 2] * 2 + [3]
print(a, 2 in a, a.count(2), a.index(2))
''',
             options=["[1, 2, 1, 2, 3] True 2 1", "[2, 4, 3] True 1 1", "[1, 2, 1, 2, 3] True 2 3", "[1, 2, 1, 2, 3] True 1 1"],
             answer=0, verify="stdout",
             explain=r'''`[1, 2] * 2` lặp list thành `[1, 2, 1, 2]` (không nhân từng phần tử), cộng thêm `[3]`. Số `2` xuất hiện 2 lần, và `index` trả về chỉ số của lần **đầu tiên**, là `1`.'''),
        dict(id="d08-q11", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
diem = [7.5, 9.0, 6.0, 8.5]
print(max(diem), min(diem), sum(diem) / len(diem))
''',
             options=["9.0 6.0 7.75", "9.0 6.0 31.0", "8.5 7.5 7.75", "9 6 7.75"], answer=0, verify="stdout",
             explain=r'''`max` và `min` trả về chính phần tử trong list (kiểu `float` nên in `9.0`, `6.0`). Tổng là `31.0`, chia cho 4 phần tử được trung bình `7.75`.'''),
        dict(id="d08-q12", topic="list", type="concept",
             q="Lệnh nào sau đây tạo ra một **list mới** và để nguyên list `a`?",
             options=["`b = sorted(a)`", "`b = a.sort()`", "`b = a.reverse()`", "`b = a`"], answer=0,
             explain=r'''`sorted(a)` trả về list mới. `a.sort()` và `a.reverse()` sửa chính `a` rồi trả về `None`. `b = a` chỉ tạo thêm một tên cho cùng list đó.'''),
        dict(id="d08-q13", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [10, 20, 30]
print(a[1:10], a[5:], len(a[:0]))
''',
             options=["[20, 30] [] 0", "Lỗi IndexError", "[20, 30] [30] 0", "[20, 30] [] 1"], answer=0, verify="stdout",
             explain=r'''Slicing không báo lỗi khi vượt phạm vi, nó chỉ lấy phần có thật: `a[1:10]` là `[20, 30]`, `a[5:]` và `a[:0]` là list rỗng. Chỉ truy cập một chỉ số như `a[5]` mới gây `IndexError`.'''),
        dict(id="d08-q14", topic="list", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
a = [5, 3, 8]
a.remove(4)
print(a)
''',
             options=["Lỗi ValueError", "In ra: [5, 3, 8]", "Lỗi IndexError", "In ra: [5, 3]"], answer=0,
             verify="error:ValueError",
             explain=r'''`remove(4)` xoá theo **giá trị** 4, không phải theo chỉ số. Giá trị 4 không có trong list nên Python ném `ValueError`. Nên kiểm tra `if 4 in a:` trước khi xoá.'''),
        dict(id="d08-q15", topic="list", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [4, 1, 3]
b = a
a.sort()
b.reverse()
print(a)
''',
             options=["[4, 3, 1]", "[1, 3, 4]", "[3, 1, 4]", "[4, 1, 3]"], answer=0, verify="stdout",
             explain=r'''`a` và `b` là cùng một list. `a.sort()` cho `[1, 3, 4]`, sau đó `b.reverse()` đảo chính list ấy thành `[4, 3, 1]`.'''),
    ],
    exercises=[
        dict(id="d08-e01", topic="list", level=1, mode="function",
             title="Cập nhật bảng điểm",
             recap=r'''
List là **khả biến** (mutable): `append(x)` thêm vào cuối, `sort()` sắp xếp **tại chỗ**. Cả hai đều
sửa chính list đó và trả về `None`, nên không viết `ds = ds.sort()`.

`sort(reverse=True)` sắp xếp giảm dần. Chỉ số `0` là phần tử đầu, chỉ số `-1` là phần tử cuối.

Khi truyền một list vào hàm, hàm nhận **cùng một list**: sửa trong hàm thì bên ngoài cũng thấy.
''',
             example=r'''
Thêm một tên vào danh sách lớp, sắp xếp theo bảng chữ cái và trả về số học sinh:

```python
def them_ten(lop, ten):
    lop.append(ten)          # sửa tại chỗ
    lop.sort()               # sắp xếp tại chỗ, tăng dần
    return len(lop)

ds = ["Chi", "An"]
print(them_ten(ds, "Bình"))  # 3
print(ds)                    # ['An', 'Bình', 'Chi']  -> list bên ngoài đã đổi
```

Bài dưới đây cũng sửa list tại chỗ, nhưng sắp xếp theo chiều ngược lại và trả về hai giá trị.
''',
             statement=r'''
Biến thể của "Bài tập nhanh: List" trong slide. Viết hàm `cap_nhat_diem(grades, diem_moi)` làm ba việc:

1. Thêm `diem_moi` vào cuối list `grades`.
2. Sắp xếp `grades` theo thứ tự **giảm dần**, sửa **tại chỗ**.
3. Trả về bộ `(diem_cao_nhat, diem_thap_nhat)` của list sau khi thêm.

Ví dụ:

```python
g = [9.5, 8.0, 7.0, 10.0]
print(cap_nhat_diem(g, 9.0))   # (10.0, 7.0)
print(g)                       # [10.0, 9.5, 9.0, 8.0, 7.0]
```
''',
             starter=r'''
def cap_nhat_diem(grades, diem_moi):
    """Thêm diem_moi vào grades, sắp xếp grades giảm dần tại chỗ.

    Tham số:
        grades (list): danh sách điểm, có thể rỗng. Bị thay đổi sau lời gọi.
        diem_moi (float): điểm cần thêm.
    Trả về:
        tuple: (điểm cao nhất, điểm thấp nhất) của grades sau khi thêm.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def cap_nhat_diem(grades, diem_moi):
    """Thêm diem_moi vào grades, sắp xếp grades giảm dần tại chỗ."""
    grades.append(diem_moi)
    grades.sort(reverse=True)       # sửa tại chỗ, không gán lại
    return grades[0], grades[-1]    # đã giảm dần: đầu là lớn nhất, cuối là nhỏ nhất
''',
             hints=[r'''Ba phương thức cần dùng theo đúng thứ tự: `append`, rồi `sort(reverse=True)`.''',
                    r'''Đừng viết `grades = sorted(...)`: lệnh đó tạo list mới và list bên ngoài hàm sẽ không đổi.''',
                    r'''Sau khi sắp giảm dần, điểm cao nhất là `grades[0]`, thấp nhất là `grades[-1]`.'''],
             tests=[dict(setup="g = [9.5, 8.0, 7.0, 10.0]", call="cap_nhat_diem(g, 9.0)", expect="(10.0, 7.0)"),
                    dict(setup="g = [9.5, 8.0, 7.0, 10.0]", call="cap_nhat_diem(g, 9.0)", after="g",
                         expect="[10.0, 9.5, 9.0, 8.0, 7.0]"),
                    dict(setup="g = [5.0]", call="cap_nhat_diem(g, 6.5)", expect="(6.5, 5.0)"),
                    dict(setup="g = [5.0]", call="cap_nhat_diem(g, 6.5)", after="g", expect="[6.5, 5.0]"),
                    dict(setup="g = []", call="cap_nhat_diem(g, 8.0)", expect="(8.0, 8.0)"),
                    dict(setup="g = [7.0, 7.0, 9.0]", call="cap_nhat_diem(g, 3.5)", after="g",
                         expect="[9.0, 7.0, 7.0, 3.5]")]),
        dict(id="d08-e02", topic="list", level=2, mode="function",
             title="Bỏ điểm thấp nhất mà không đụng list gốc",
             recap=r'''
`b = a` **không** sao chép list: `a` và `b` là hai tên của cùng một list (alias). Muốn có list mới
độc lập, dùng `a[:]`, `list(a)` hoặc `a.copy()`.

`remove(x)` xoá **lần xuất hiện đầu tiên** của giá trị `x` (không có thì `ValueError`), còn
`pop(i)` xoá theo chỉ số. Cả hai đều sửa tại chỗ.
''',
             example=r'''
Trả về list mới đã bỏ phần tử đầu tiên bằng `0`, list gốc giữ nguyên:

```python
def bo_so_0_dau_tien(ds):
    moi = list(ds)        # bản sao độc lập
    if 0 in moi:
        moi.remove(0)     # chỉ sửa bản sao
    return moi

a = [3, 0, 5, 0]
print(bo_so_0_dau_tien(a))   # [3, 5, 0]
print(a)                     # [3, 0, 5, 0]
```

Điểm mấu chốt là sao chép **trước** khi sửa. Bài dưới đây bỏ phần tử nhỏ nhất thay vì số 0.
''',
             statement=r'''
Giảng viên cho phép bỏ đi **một** điểm thấp nhất trước khi tính tổng kết.

Viết hàm `bo_diem_thap_nhat(ds)` trả về một **list mới** gồm các điểm của `ds` theo đúng thứ tự
cũ, nhưng đã bỏ đi một điểm thấp nhất (nếu điểm thấp nhất xuất hiện nhiều lần thì chỉ bỏ lần đầu
tiên). List `ds` truyền vào **không được thay đổi**.

Ví dụ:

```python
a = [7, 5, 9, 5]
print(bo_diem_thap_nhat(a))   # [7, 9, 5]
print(a)                      # [7, 5, 9, 5]  (vẫn nguyên)
```

Tiền điều kiện: `ds` có ít nhất một phần tử.
''',
             starter=r'''
def bo_diem_thap_nhat(ds):
    """Trả về list mới gồm các điểm của ds sau khi bỏ một điểm thấp nhất.

    Tham số:
        ds (list): danh sách điểm, không rỗng. KHÔNG bị thay đổi.
    Trả về:
        list: list mới, giữ nguyên thứ tự các điểm còn lại.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def bo_diem_thap_nhat(ds):
    """Trả về list mới gồm các điểm của ds sau khi bỏ một điểm thấp nhất."""
    ban_sao = ds[:]                 # sao chép để không đụng vào list gốc
    ban_sao.remove(min(ban_sao))    # remove chỉ xoá lần xuất hiện đầu tiên
    return ban_sao
''',
             hints=[r'''Nếu gọi `ds.remove(...)` trực tiếp thì list bên ngoài cũng mất phần tử. Hãy tạo bản sao trước: `ban_sao = ds[:]`.''',
                    r'''`min(ban_sao)` cho điểm thấp nhất; `remove(x)` xoá đúng một lần xuất hiện đầu tiên của `x`.''',
                    r'''Nhớ `return ban_sao`. Đừng viết `return ban_sao.remove(...)` vì `remove` trả về `None`.'''],
             tests=[dict(call="bo_diem_thap_nhat([7, 5, 9, 5])", expect="[7, 9, 5]"),
                    dict(setup="a = [7, 5, 9, 5]", call="bo_diem_thap_nhat(a)", after="a", expect="[7, 5, 9, 5]",
                         label="a = [7, 5, 9, 5]\nbo_diem_thap_nhat(a)\n→ kiểm tra: a vẫn nguyên"),
                    dict(call="bo_diem_thap_nhat([8])", expect="[]"),
                    dict(call="bo_diem_thap_nhat([3, 4, 5])", expect="[4, 5]"),
                    dict(call="bo_diem_thap_nhat([9.5, 8.0, 7.0, 10.0])", expect="[9.5, 8.0, 10.0]"),
                    dict(setup="a = [2, 1]", call="bo_diem_thap_nhat(a)", after="a", expect="[2, 1]",
                         label="a = [2, 1]\nbo_diem_thap_nhat(a)\n→ kiểm tra: a vẫn nguyên"),
                    dict(call="bo_diem_thap_nhat([6, 6, 6])", expect="[6, 6]")]),
        dict(id="d08-e03", topic="list", level=3, mode="stdin",
             title="Điểm của ban giám khảo",
             recap=r'''
`sorted(ds)` trả về **list mới** đã sắp xếp, `ds` giữ nguyên; `ds.sort()` thì sửa chính `ds`.

Lát cắt `ds[a:b]` lấy từ chỉ số `a` đến **trước** `b`; chỉ số âm đếm từ cuối, nên `ds[1:-1]` là bỏ
phần tử đầu và phần tử cuối.

`ds.index(x)` trả về chỉ số (từ 0) của lần xuất hiện **đầu tiên** của `x`. `sum`, `len`, `min`,
`max` dùng trực tiếp trên list số.
''',
             example=r'''
Đọc một dòng số, in số lớn thứ hai và vị trí (tính từ 1) của số nhỏ nhất:

```python
so = [int(x) for x in input().split()]   # ví dụ: 4 9 1 7
tang = sorted(so)                        # [1, 4, 7, 9]; so vẫn là [4, 9, 1, 7]
print(tang[-2])                          # 7
print(so.index(min(so)) + 1)             # 3
```

Giữ list gốc để còn tìm vị trí, và dùng bản đã sắp xếp để lấy theo thứ hạng.
''',
             statement=r'''
Một tiết mục được `n` giám khảo chấm điểm (số nguyên từ 0 đến 100). Điểm chính thức là trung bình
cộng sau khi **bỏ một điểm cao nhất và một điểm thấp nhất**.

**Input:** dòng 1 là số giám khảo `n` (`n` ≥ 3). Dòng 2 gồm `n` số nguyên cách nhau một dấu cách.

**Output:** 3 dòng:

1. Các điểm sắp xếp **tăng dần**, cách nhau một dấu cách.
2. Điểm chính thức, làm tròn 2 chữ số thập phân.
3. Vị trí (tính từ 1) của giám khảo cho điểm cao nhất; nếu có nhiều người cùng cho điểm cao nhất
   thì lấy người đứng trước trong input.

Ví dụ, với input

```text
5
70 95 60 95 80
```

chương trình in ra

```text
60 70 80 95 95
81.67
2
```

Đọc dữ liệu bằng `input()` **không kèm lời nhắc**. Khoảng trắng thừa ở cuối dòng không ảnh hưởng kết quả chấm.
''',
             starter=r'''
n = int(input())
diem = []
for chu in input().split():
    diem.append(int(chu))

# Viết phần còn lại ở đây
''',
             solution=r'''
n = int(input())
diem = []
for chu in input().split():
    diem.append(int(chu))

tang_dan = sorted(diem)       # list mới; diem vẫn giữ thứ tự ban đầu để tìm vị trí
for d in tang_dan:
    print(d, end=" ")
print()

giua = tang_dan[1:-1]         # bỏ phần tử nhỏ nhất (đầu) và lớn nhất (cuối)
print(f"{sum(giua) / len(giua):.2f}")

print(diem.index(max(diem)) + 1)    # index trả về lần xuất hiện đầu tiên, tính từ 0
''',
             hints=[r'''Dùng `sorted(diem)` chứ đừng `diem.sort()`: bạn vẫn cần thứ tự ban đầu để trả lời dòng 3.''',
                    r'''Trên list đã sắp tăng dần, lát cắt `[1:-1]` chính là dãy sau khi bỏ một điểm thấp nhất và một điểm cao nhất.''',
                    r'''Vị trí giám khảo: `diem.index(max(diem)) + 1`. Để in các số trên một dòng, dùng vòng lặp với `print(d, end=" ")` rồi `print()` để xuống dòng.'''],
             tests=[dict(stdin="5\n70 95 60 95 80\n", stdout="60 70 80 95 95\n81.67\n2\n"),
                    dict(stdin="3\n1 2 3\n", stdout="1 2 3\n2.00\n3\n"),
                    dict(stdin="4\n50 50 50 50\n", stdout="50 50 50 50\n50.00\n1\n"),
                    dict(stdin="6\n100 0 55 45 80 20\n", stdout="0 20 45 55 80 100\n50.00\n1\n"),
                    dict(stdin="3\n9 7 8\n", stdout="7 8 9\n8.00\n1\n"),
                    dict(stdin="5\n10 20 30 40 41\n", stdout="10 20 30 40 41\n30.00\n5\n")]),
    ],
)
