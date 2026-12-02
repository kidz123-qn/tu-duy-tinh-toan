from genlib import run, options

BANK = dict(
    topic="file",
    recap=r'''
**Vì sao cần tệp.** Biến và list mất hết khi chương trình kết thúc. Tệp lưu dữ liệu **bền vững**
qua nhiều lần chạy: chương trình, dữ liệu đầu vào, kết quả, cấu hình, log. Đọc từng dòng còn giúp xử
lý tệp lớn mà không cần nạp hết vào bộ nhớ.

**Đường dẫn.** *Tuyệt đối* bắt đầu từ thư mục gốc (`D:/code/a.txt`); *tương đối* bắt đầu từ
**thư mục làm việc hiện tại** (`data/a.txt`). Trên Windows, `\` là ký tự escape trong chuỗi Python
(`"\n"` là xuống dòng), nên ưu tiên dấu `/` hoặc raw string `r"D:\new\a.txt"`.

**Mở và đóng.** `f = open(tên, mode)` trả về một *file object*; xong việc gọi `f.close()` để giải
phóng tài nguyên (tệp có thể bị khóa, dữ liệu ghi có thể còn trong buffer). Cách khuyên dùng:
`with open(tên, mode) as f:` tự đóng tệp khi ra khỏi khối, kể cả khi có lỗi.

| Mode | Tệp chưa có | Tệp đã có |
|---|---|---|
| `"r"` (mặc định) | `FileNotFoundError` | đọc từ đầu |
| `"w"` | tạo mới | **xoá sạch** rồi ghi |
| `"a"` | tạo mới | giữ nguyên, ghi thêm vào **cuối** |

Thuộc tính: `f.name`, `f.mode`, `f.closed`.

**Đọc và ghi.** `f.write(s)` ghi chuỗi, **không tự thêm** `\n` và chỉ nhận `str`. Đọc:
`f.read()` (phần còn lại thành một chuỗi), `f.read(k)` (k ký tự tiếp theo), `f.readline()` (một
dòng), `f.readlines()` (list các dòng còn lại), hoặc `for line in f:`. Mọi cách đọc đều đi tiếp từ
**vị trí đã đọc tới**; mỗi dòng đọc được thường còn `\n` ở cuối.

**Thư viện `os`.** `os.rename`, `os.remove` (tệp); `os.mkdir`, `os.rmdir` (thư mục, phải rỗng),
`os.chdir`, `os.getcwd()`, `os.listdir(path)`; `os.path.join(a, b)` ghép đường dẫn, `os.path.exists(p)`
trả `True`/`False`.

**Định dạng khác.** CSV: mỗi dòng một bản ghi, `line.rstrip().split(",")`. JSON (gói `json`):
`json.load(f)` đọc từ file object thành `dict`, `json.dump(obj, f)` ghi vào tệp, `json.dumps(obj)` trả
về chuỗi JSON. Ảnh là tệp nhị phân, dùng thư viện như PIL (`Image.open`).
''',
    examples=[
        dict(title="Truy vết các mode w và a", md=r'''
**Đề:** đoạn code sau in ra gì?

```python
with open("nk.txt", "w") as f:
    f.write("A")
with open("nk.txt", "a") as f:
    f.write("B\n")
with open("nk.txt", "a") as f:
    f.write("C")
with open("nk.txt", "w") as f:
    f.write("D")
with open("nk.txt", "a") as f:
    f.write("E\n")
with open("nk.txt") as f:
    print(repr(f.read()))
```

**Cách làm:** ghi lại nội dung tệp sau mỗi khối `with`.

| Bước | Mode | Nội dung tệp sau bước |
|---|---|---|
| 1 | `w` | `"A"` |
| 2 | `a` | `"AB\n"` |
| 3 | `a` | `"AB\nC"` |
| 4 | `w` | `"D"` (mọi thứ trước đó bị xoá) |
| 5 | `a` | `"DE\n"` |

`write` không tự xuống dòng nên `D` và `E` dính nhau.

**Đáp án:** `'DE\n'`.
'''),
        dict(title="Đọc CSV và tính toán theo cột", md=r'''
**Đề:** tệp `sv.csv` có nội dung

```text
An,CNTT,8
Binh,DTVT,6
Chi,CNTT,9
```

Viết đoạn code in điểm trung bình của khoa `CNTT`.

**Cách làm:** đọc từng dòng, bỏ `\n` ở cuối, tách theo dấu phẩy, lọc theo cột thứ hai, tích luỹ
tổng và số lượng.

```python
tong = 0
dem = 0
with open("sv.csv") as f:
    for line in f:
        row = line.rstrip().split(",")      # ['An', 'CNTT', '8']
        if row[1] == "CNTT":
            tong += int(row[2])             # cột điểm vẫn là chuỗi, phải ép kiểu
            dem += 1
print(tong / dem)
```

Hai bẫy hay gặp: quên `rstrip()` thì cột cuối là `'8\n'` (vẫn `int` được, nhưng so sánh chuỗi sẽ sai);
quên `int(...)` thì phép cộng gây `TypeError`.

**Đáp án:** `8.5`.
'''),
        dict(title="Con trỏ đọc đi tiếp, không quay lại", md=r'''
**Đề:** tệp `t.txt` chứa `"10\n20\n30\n40\n"`. Đoạn code sau in ra gì?

```python
with open("t.txt") as f:
    a = f.read(1)
    b = f.readline()
    c = f.readlines()
    d = f.read()
print(repr(a), repr(b), c, repr(d))
```

**Cách làm:** hình dung một "con trỏ" đánh dấu vị trí đang đọc.

1. `read(1)` lấy 1 ký tự: `'1'`; con trỏ đứng ngay sau nó.
2. `readline()` đọc **phần còn lại** của dòng đầu, gồm cả `\n`: `'0\n'`.
3. `readlines()` lấy mọi dòng còn lại: `['20\n', '30\n', '40\n']`.
4. Con trỏ đã ở cuối tệp nên `read()` trả về chuỗi rỗng `''`.

**Đáp án:** `'1' '0\n' ['20\n', '30\n', '40\n'] ''`.
'''),
    ],
    questions=[
        # ---- Mức 1: cơ bản ----
        dict(id="bk-file-001", topic="file", type="concept", level=1,
             q="Theo slide, giá trị chính của việc lưu dữ liệu vào tệp là gì?",
             options=["Dữ liệu được lưu bền vững, không mất khi chương trình kết thúc",
                      "Chương trình chạy nhanh hơn vì không cần dùng biến",
                      "Dữ liệu tự động được kiểm tra lỗi trước khi lưu",
                      "Tệp giúp chương trình không cần dùng hàm input()"], answer=0,
             explain=r'''Ví dụ trong slide: list `names` mất hết sau khi chương trình kết thúc. Tệp cung cấp lưu trữ bền vững, không phụ thuộc chương trình đang chạy hay đã dừng.'''),
        dict(id="bk-file-002", topic="file", type="concept", level=1,
             q="Đường dẫn **tuyệt đối** (absolute path) bắt đầu từ đâu?",
             options=["Từ thư mục gốc (root directory) của hệ thống tệp",
                      "Từ thư mục làm việc hiện tại",
                      "Từ thư mục chứa trình thông dịch Python",
                      "Từ thư mục của tệp được mở gần nhất"], answer=0,
             explain=r'''Tuyệt đối: bắt đầu từ thư mục gốc, ví dụ `D:/data/names.txt`. Tương đối: bắt đầu từ thư mục làm việc hiện tại, ví dụ `data/names.txt`.'''),
        dict(id="bk-file-003", topic="file", type="concept", level=1,
             q="Hàm `open(\"diem.txt\", \"r\")` trả về gì?",
             options=["Một đối tượng tệp (file object) để đọc/ghi qua các phương thức như read, write",
                      "Toàn bộ nội dung của tệp dưới dạng một chuỗi",
                      "Danh sách các dòng của tệp",
                      "Giá trị True nếu tệp tồn tại, False nếu không"], answer=0,
             check=r'''
with open("diem.txt", "w") as g:
    g.write("9\n")
f = open("diem.txt", "r")
if hasattr(f, "read") and not isinstance(f, (str, list, bool)):
    print("Một đối tượng tệp (file object) để đọc/ghi qua các phương thức như read, write")
f.close()
''',
             explain=r'''`open` chỉ mở tệp và trả về file object (còn gọi là file handle). Muốn lấy nội dung phải gọi thêm `f.read()`, `f.readlines()`... Kiểm tra tồn tại là việc của `os.path.exists`.'''),
        dict(id="bk-file-004", topic="file", type="concept", level=1,
             q="Mở bằng mode `\"w\"` một tệp **chưa tồn tại** thì điều gì xảy ra?",
             options=["Python tạo một tệp mới rỗng để ghi vào",
                      "Python ném FileNotFoundError",
                      "Python mở tệp ở chế độ chỉ đọc",
                      "Python hỏi người dùng có muốn tạo tệp không"], answer=0,
             check=r'''
import os
open("moi_tao.txt", "w").close()
if os.path.exists("moi_tao.txt"):
    print("Python tạo một tệp mới rỗng để ghi vào")
''',
             explain=r'''Bảng mode của slide: `w` tạo mới nếu chưa có (và ghi đè nếu đã có). Chỉ mode `r` mới ném `FileNotFoundError` khi tệp không tồn tại.'''),
        dict(id="bk-file-005", topic="file", type="concept", level=1,
             q="Tệp `ghi_chu.txt` đang có nội dung. Mở nó bằng mode `\"w\"` rồi ghi chuỗi `\"moi\"`. Nội dung tệp sau đó là gì?",
             options=["Chỉ còn chuỗi moi, nội dung cũ bị xoá",
                      "Nội dung cũ, rồi tới chuỗi moi ở cuối",
                      "Chuỗi moi, rồi tới nội dung cũ",
                      "Nội dung cũ giữ nguyên vì tệp đã tồn tại"], answer=0,
             check=r'''
with open("ghi_chu.txt", "w") as f:
    f.write("noi dung cu")
with open("ghi_chu.txt", "w") as f:
    f.write("moi")
with open("ghi_chu.txt") as f:
    if f.read() == "moi":
        print("Chỉ còn chuỗi moi, nội dung cũ bị xoá")
''',
             explain=r'''Mode `w` ghi đè: tệp đã có thì bị xoá sạch trước khi ghi. Muốn giữ nội dung cũ và ghi thêm vào cuối phải dùng mode `a`.'''),
        dict(id="bk-file-006", topic="file", type="concept", level=1,
             q="Thuộc tính nào của file object cho biết **mode** đã dùng để mở tệp?",
             options=["f.mode", "f.name", "f.closed", "f.open"], answer=0,
             check=r'''
with open("m.txt", "w") as f:
    if f.mode == "w":
        print("f.mode")
''',
             explain=r'''Slide liệt kê ba thuộc tính: `f.name` (tên tệp), `f.mode` (mode đã mở, ví dụ `'r'`), `f.closed` (`False` nếu đang mở, `True` nếu đã đóng).'''),
        dict(id="bk-file-007", topic="file", type="concept", level=1,
             q="Phương thức nào đọc **toàn bộ phần còn lại** của tệp thành **một chuỗi**?",
             options=["f.read()", "f.readline()", "f.readlines()", "f.read(1)"], answer=0,
             check=r'''
with open("a.txt", "w") as f:
    f.write("x\ny\n")
with open("a.txt") as f:
    s = f.read()
if s == "x\ny\n":
    print("f.read()")
''',
             explain=r'''`read()` trả về một chuỗi gồm mọi ký tự còn lại. `readline()` chỉ đọc một dòng; `readlines()` trả về **list** các dòng; `read(1)` chỉ đọc 1 ký tự.'''),
        dict(id="bk-file-008", topic="file", type="concept", level=1,
             q="Hàm `os.getcwd()` trả về gì?",
             options=["Đường dẫn của thư mục làm việc hiện tại",
                      "Danh sách các tệp trong thư mục hiện tại",
                      "Tên của tệp Python đang chạy",
                      "Thư mục cài đặt Python"], answer=0,
             check=r'''
import os
if isinstance(os.getcwd(), str) and os.path.isdir(os.getcwd()):
    print("Đường dẫn của thư mục làm việc hiện tại")
''',
             explain=r'''`getcwd` = *get current working directory*. Liệt kê nội dung thư mục là việc của `os.listdir(path)`.'''),
        dict(id="bk-file-009", topic="file", type="concept", level=1,
             q="Lệnh nào **xoá một tệp** trong thư viện `os`?",
             options=["os.remove(path)", "os.rmdir(path)", "os.rename(path)", "os.listdir(path)"], answer=0,
             check=r'''
import os
open("rac.txt", "w").close()
os.remove("rac.txt")
if not os.path.exists("rac.txt"):
    print("os.remove(path)")
''',
             explain=r'''`os.remove` xoá tệp. `os.rmdir` xoá **thư mục** (và thư mục phải rỗng). `os.rename` đổi tên, `os.listdir` liệt kê nội dung thư mục.'''),
        dict(id="bk-file-010", topic="file", type="concept", level=1,
             q="Lệnh nào **tạo một thư mục mới** trong thư mục hiện tại?",
             options=["os.mkdir(\"newdir\")", "os.chdir(\"newdir\")", "open(\"newdir\", \"w\")", "os.path.join(\"newdir\")"], answer=0,
             check=r'''
import os
os.mkdir("newdir")
if os.path.isdir("newdir"):
    print('os.mkdir("newdir")')
''',
             explain=r'''`os.mkdir` tạo thư mục. `os.chdir` đổi thư mục làm việc sang một thư mục **đã có**; `open(..., "w")` tạo một **tệp** chứ không phải thư mục.'''),
        dict(id="bk-file-011", topic="file", type="concept", level=1,
             q=r"Muốn viết đường dẫn Windows `C:\new\data.txt` trong code mà `\n` **không** bị hiểu thành ký tự xuống dòng, cách viết nào đúng?",
             options=[r'r"C:\new\data.txt"', r'"C:\new\data.txt"', r'f"C:\new\data.txt"', r'u"C:\new\data.txt"'], answer=0,
             check=r'''
s = r"C:\new\data.txt"
if "\n" not in s and len(s) == 15:
    print(r'r"C:\new\data.txt"')
''',
             explain=r'''Tiền tố `r` tạo **raw string**: ký tự escape được hiểu như ký tự bình thường. Không có `r` (kể cả với `f` hay `u`) thì `\n` thành xuống dòng. Slide cũng gợi ý dùng dấu `/` thay cho `\`.'''),
        dict(id="bk-file-012", topic="file", type="concept", level=1,
             q="Theo slide, tệp **CSV** là gì?",
             options=["Cách biểu diễn bảng bằng văn bản: mỗi dòng một bản ghi, các cột cách nhau bằng dấu phẩy",
                      "Một định dạng ảnh nén dùng cho bảng tính",
                      "Một tệp nhị phân chỉ mở được bằng thư viện PIL",
                      "Một tệp Python chứa các hàm xử lý bảng"], answer=0,
             explain=r'''CSV (Comma Separated Values) là văn bản thuần, ví dụ `Hermione,Gryffindor`. Đọc bằng cách duyệt từng dòng rồi `rstrip().split(",")`.'''),
        dict(id="bk-file-013", topic="file", type="concept", level=1,
             q="Trong gói `json`, lệnh `json.dump(obj, f)` làm gì?",
             options=["Chuyển đối tượng Python obj thành JSON và ghi vào tệp f",
                      "Đọc dữ liệu JSON từ tệp f thành đối tượng Python",
                      "Xoá nội dung JSON trong tệp f",
                      "In nội dung JSON của obj ra màn hình"], answer=0,
             check=r'''
import json
with open("u.json", "w") as f:
    json.dump({"a": 1}, f)
with open("u.json") as f:
    if f.read() == '{"a": 1}':
        print("Chuyển đối tượng Python obj thành JSON và ghi vào tệp f")
''',
             explain=r'''`dump` ghi ra tệp, `load` đọc từ tệp. Còn `json.dumps(obj)` (có chữ s) trả về **chuỗi** JSON chứ không ghi vào tệp.'''),
        dict(id="bk-file-014", topic="file", type="concept", level=1,
             q="Khi **không** dùng `with`, thứ tự đúng của các bước làm việc với tệp là gì?",
             options=["open → read/write → close", "read/write → open → close",
                      "open → close → read/write", "close → open → read/write"], answer=0,
             explain=r'''Phải mở tệp để có file object, thao tác đọc/ghi qua nó, rồi đóng tệp để giải phóng tài nguyên. Đọc/ghi sau khi đã đóng sẽ gây lỗi.'''),
        dict(id="bk-file-015", topic="file", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
with open("t.txt", "w") as f:
    f.write("Xin")
    f.write(" chao")
with open("t.txt") as f:
    print(len(f.read()))
''',
             options=["8", "9", "7", "2"], answer=0, verify="stdout",
             explain=r'''Tệp chứa `"Xin chao"` (3 + 5 = 8 ký tự). `write` không tự thêm `\n` nên không có ký tự thứ 9. Ra `2` là do nhầm số lần gọi `write` với số ký tự.'''),
        dict(id="bk-file-016", topic="file", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
with open("bao_cao.txt", "w") as f:
    print(f.name)
''',
             options=["bao_cao.txt", "w", "False", "(không in gì)"], answer=0, verify="stdout",
             explain=r'''`f.name` là tên tệp đã truyền cho `open`. `w` là giá trị của `f.mode`, `False` là của `f.closed` khi tệp đang mở.'''),
        dict(id="bk-file-017", topic="file", type="output", level=1,
             q="Đoạn code sau in ra gì? (tệp `nk.txt` ban đầu chưa tồn tại)",
             code=r'''
for i in range(3):
    with open("nk.txt", "a") as f:
        f.write("lan " + str(i) + "\n")
with open("nk.txt") as f:
    print(f.read().count("lan"))
''',
             options=["3", "1", "0", "2"], answer=0, verify="stdout",
             explain=r'''Mode `a` tạo tệp ở lần đầu và giữ nội dung cũ ở các lần sau, nên tệp có 3 dòng `lan 0`, `lan 1`, `lan 2`. Nếu dùng `w` thì chỉ còn dòng cuối (đáp án 1).'''),

        # ---- Mức 2: vận dụng ----
        dict(id="bk-file-018", topic="file", type="concept", level=2,
             q="Chương trình gọi `f.write(...)` nhưng chưa đóng tệp. Mở tệp đó bằng một chương trình khác thì có thể **chưa thấy** dữ liệu vừa ghi. Theo slide, vì sao?",
             options=["Dữ liệu ghi có thể còn nằm trong buffer, chưa được đưa ra đĩa",
                      "Vì write chỉ ghi khi chuỗi kết thúc bằng \\n",
                      "Vì tệp mở bằng w luôn rỗng cho tới khi chương trình kết thúc",
                      "Vì hệ điều hành mã hóa tệp cho tới khi tệp được đóng"], answer=0,
             explain=r'''Slide nêu ba lý do cần `close()`: tệp có thể bị khóa khi đang mở; dữ liệu ghi có thể còn trong buffer, chưa ra đĩa; tránh rò rỉ tài nguyên. Đóng tệp (hoặc ra khỏi `with`) đẩy dữ liệu ra đĩa.'''),
        dict(id="bk-file-019", topic="file", type="concept", level=2,
             q="Điểm khác nhau giữa `f.readline()` và `f.readlines()` là gì?",
             options=["readline() đọc một dòng tiếp theo (một chuỗi); readlines() đọc mọi dòng còn lại thành một list",
                      "readline() đọc mọi dòng thành list; readlines() đọc một dòng",
                      "Hai phương thức giống hệt nhau, chỉ khác cách viết",
                      "readline() bỏ ký tự \\n ở cuối dòng, còn readlines() thì giữ"], answer=0,
             check=r'''
with open("x.txt", "w") as f:
    f.write("a\nb\nc\n")
with open("x.txt") as f:
    mot = f.readline()
    con_lai = f.readlines()
if mot == "a\n" and con_lai == ["b\n", "c\n"]:
    print("readline() đọc một dòng tiếp theo (một chuỗi); readlines() đọc mọi dòng còn lại thành một list")
''',
             explain=r'''`readline()` trả về `'a\n'` (vẫn giữ `\n`), sau đó `readlines()` trả về các dòng **còn lại** `['b\n', 'c\n']`. Cả hai đều giữ ký tự xuống dòng.'''),
        dict(id="bk-file-020", topic="file", type="concept", level=2,
             q="Khi duyệt `for line in f:` trên một tệp văn bản, mỗi giá trị `line` có dạng gì?",
             options=["Một chuỗi chứa một dòng, thường còn ký tự \\n ở cuối",
                      "Một list các từ trong dòng đó",
                      "Một chuỗi đã được bỏ sẵn khoảng trắng hai đầu",
                      "Một số nguyên nếu dòng đó chứa số"], answer=0,
             check=r'''
with open("y.txt", "w") as f:
    f.write("9\n10\n")
with open("y.txt") as f:
    cac_dong = [line for line in f]
if cac_dong == ["9\n", "10\n"]:
    print("Một chuỗi chứa một dòng, thường còn ký tự \\n ở cuối")
''',
             explain=r'''File object là iterable; mỗi lần lặp cho một dòng dạng chuỗi, giữ nguyên `\n` (trừ có thể dòng cuối của tệp). Muốn là số phải tự `int(line)`; muốn bỏ `\n` phải `strip()`/`rstrip()`.'''),
        dict(id="bk-file-021", topic="file", type="concept", level=2,
             q="Vì sao khi đọc CSV, slide viết `line.rstrip().split(\",\")` chứ không chỉ `line.split(\",\")`?",
             options=["Để bỏ ký tự \\n ở cuối dòng, nếu không cột cuối cùng sẽ dính \\n",
                      "Để đổi các cột thành số nguyên",
                      "Để bỏ dấu phẩy ở đầu dòng",
                      "Vì split không dùng được nếu chưa gọi rstrip"], answer=0,
             check=r'''
line = "Harry,Gryffindor\n"
if line.split(",")[1] == "Gryffindor\n" and line.rstrip().split(",")[1] == "Gryffindor":
    print("Để bỏ ký tự \\n ở cuối dòng, nếu không cột cuối cùng sẽ dính \\n")
''',
             explain=r'''`"Harry,Gryffindor\n".split(",")` cho `['Harry', 'Gryffindor\n']`. So sánh `row[1] == "Gryffindor"` khi đó sẽ ra `False`. `rstrip()` bỏ khoảng trắng và `\n` ở cuối trước khi tách.'''),
        dict(id="bk-file-022", topic="file", type="concept", level=2,
             q="Gọi `os.rmdir(\"anh\")` trong khi thư mục `anh` vẫn còn tệp bên trong. Điều gì xảy ra?",
             options=["Báo lỗi; theo slide phải xoá hết nội dung bên trong trước",
                      "Thư mục và mọi tệp bên trong bị xoá",
                      "Chỉ các tệp bên trong bị xoá, thư mục được giữ lại",
                      "Thư mục được đổi tên thành anh_old"], answer=0,
             check=r'''
import os
os.mkdir("anh")
open(os.path.join("anh", "a.png"), "w").close()
try:
    os.rmdir("anh")
except OSError:
    if os.path.exists(os.path.join("anh", "a.png")):
        print("Báo lỗi; theo slide phải xoá hết nội dung bên trong trước")
''',
             explain=r'''Bảng thao tác thư mục của slide ghi chú `os.rmdir`: "cần xoá hết nội dung bên trong trước". Với thư mục không rỗng, Python ném lỗi (`OSError`) và không xoá gì.'''),
        dict(id="bk-file-023", topic="file", type="concept", level=2,
             q="Muốn tránh `FileNotFoundError`, có thể kiểm tra trước xem tệp có tồn tại không bằng hàm nào?",
             options=["os.path.exists(path)", "os.getcwd()", "os.listdir()", "open(path, \"w\")"], answer=0,
             check=r'''
import os
if os.path.exists("khong_co.txt") is False:
    print("os.path.exists(path)")
''',
             explain=r'''`os.path.exists` trả về `True`/`False` mà không ném lỗi. Mở bằng `"w"` thì không lỗi nhưng **tạo tệp mới** (và xoá nội dung nếu tệp đã có), không phải cách kiểm tra.'''),
        dict(id="bk-file-024", topic="file", type="concept", level=2,
             q="Thư mục `data` chứa tệp `a.txt`. Sau `os.chdir(\"data\")`, lệnh `open(\"a.txt\")` tìm tệp ở đâu?",
             options=["Trong thư mục data, vì đường dẫn tương đối tính từ thư mục làm việc mới",
                      "Trong thư mục cũ, vì chdir chỉ có tác dụng với lệnh os",
                      "Trong thư mục gốc của ổ đĩa",
                      "Trong thư mục chứa tệp Python đang chạy, bất kể chdir"], answer=0,
             check=r'''
import os
os.mkdir("data")
with open(os.path.join("data", "a.txt"), "w") as f:
    f.write("ok")
os.chdir("data")
with open("a.txt") as f:
    if f.read() == "ok":
        print("Trong thư mục data, vì đường dẫn tương đối tính từ thư mục làm việc mới")
''',
             explain=r'''`os.chdir` đổi thư mục làm việc; mọi đường dẫn tương đối sau đó tính từ thư mục mới. Vì vậy slide ghi chú "cẩn thận khi dùng path tương đối".'''),
        dict(id="bk-file-025", topic="file", type="concept", level=2,
             q="Điểm khác nhau giữa `json.dump(obj, f)` và `json.dumps(obj)` là gì?",
             options=["dump ghi JSON vào tệp f; dumps trả về chuỗi JSON",
                      "dump trả về chuỗi JSON; dumps ghi vào tệp",
                      "dump dùng cho dict, dumps dùng cho list",
                      "Hai hàm giống hệt nhau, s chỉ là cách viết tắt"], answer=0,
             check=r'''
import json
s = json.dumps({"x": 1})
with open("j.json", "w") as f:
    kq = json.dump({"x": 1}, f)
if isinstance(s, str) and kq is None:
    print("dump ghi JSON vào tệp f; dumps trả về chuỗi JSON")
''',
             explain=r'''Chữ `s` ở cuối nghĩa là *string*: `dumps` trả về chuỗi như `'{"x": 1}'`. `dump` cần một file object đã mở để ghi và trả về `None`.'''),
        dict(id="bk-file-026", topic="file", type="concept", level=2,
             q="Theo slide, cách viết đường dẫn nào **an toàn** trong code Python chạy trên Windows?",
             options=['"D:/new/names.txt"', '"D:\\new\\names.txt" viết với một dấu \\ mỗi chỗ',
                      '"D:\\\\new\\\\names.txt" viết bằng f-string', 'Chỉ dùng tên tệp, không bao giờ dùng đường dẫn'], answer=0,
             explain=r'''Slide: trên Windows dấu `\` là ký tự escape trong Python, nên ưu tiên dấu `/` hoặc raw string `r"..."`. Viết `"D:\new..."` với một dấu `\` thì `\n` thành xuống dòng.'''),
        dict(id="bk-file-027", topic="file", type="concept", level=2,
             q="Khi nào nên lưu dữ liệu dưới dạng JSON thay vì CSV?",
             options=["Khi dữ liệu có cấu trúc gắn nhãn hoặc lồng nhau, ví dụ hồ sơ người dùng dạng dict",
                      "Khi dữ liệu là một bảng phẳng gồm hàng và cột đơn giản",
                      "Khi muốn tệp không đọc được bằng mắt",
                      "Khi dữ liệu là ảnh hoặc âm thanh"], answer=0,
             explain=r'''CSV hợp với bảng phẳng: mỗi dòng một bản ghi, các cột cách nhau bằng dấu phẩy. JSON đọc/ghi thẳng ra `dict` (cặp key: value, có thể lồng nhau), như ví dụ `{"name": "Nam", "age": 18, "city": "Ha Noi"}` trong slide. Ảnh là tệp nhị phân, dùng thư viện như PIL.'''),
        dict(id="bk-file-028", topic="file", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
with open("s.txt", "w") as f:
    f.write("ab\ncd\nef")
with open("s.txt") as f:
    f.readline()
    print(f.read())
''',
             options=["cd\nef", "ab\ncd\nef", "ab", "cd"], answer=0, verify="stdout",
             explain=r'''`readline()` đã đọc dòng đầu `ab\n` (dù không gán vào biến nào). `read()` đi tiếp từ vị trí đó nên chỉ còn `cd\nef`.'''),
        dict(id="bk-file-029", topic="file", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
with open("diem.csv", "w") as f:
    f.write("An,8\nBinh,5\nChi,9\n")

dem = 0
with open("diem.csv") as f:
    for line in f:
        ten, diem = line.rstrip().split(",")
        if int(diem) >= 8:
            dem += 1
print(dem)
''',
             options=["2", "3", "1", "0"], answer=0, verify="stdout",
             explain=r'''Mỗi dòng tách được đúng hai phần nên gán thẳng vào `ten, diem`. Điểm đọc ra là chuỗi, ép `int` rồi so sánh: An (8) và Chi (9) đạt, nên `dem` là 2.'''),
        dict(id="bk-file-030", topic="file", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
for ten in ["An", "Binh", "Chi"]:
    with open("ds.txt", "w") as f:
        f.write(ten + "\n")
with open("ds.txt") as f:
    print(f.read().strip())
''',
             options=["Chi", "An\nBinh\nChi", "An", "AnBinhChi"], answer=0, verify="stdout",
             explain=r'''Mỗi lượt lặp mở lại tệp bằng mode `w`, nên nội dung cũ bị xoá. Chỉ dòng ghi ở lượt cuối (`Chi`) còn lại. Muốn giữ cả ba dòng: dùng mode `a`, hoặc mở tệp một lần **bên ngoài** vòng lặp.'''),
        dict(id="bk-file-031", topic="file", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
with open("k.txt", "w") as f:
    f.write("a\nb")
with open("k.txt") as f:
    print(f.readlines())
''',
             options=["['a\\n', 'b']", "['a\\n', 'b\\n']", "['a', 'b']", "['a\\nb']"], answer=0, verify="stdout",
             explain=r'''Tệp không kết thúc bằng xuống dòng nên dòng cuối `'b'` không có `\n`; dòng đầu vẫn giữ `'a\n'`. Đây là lý do nên `strip()` từng dòng trước khi so sánh.'''),
        dict(id="bk-file-032", topic="file", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
import json

s = json.dumps({"ten": "An", "diem": [8, 9]})
print(type(s).__name__, s[0])
''',
             options=["str {", "dict t", "str t", "dict {"], answer=0, verify="stdout",
             explain=r'''`json.dumps` trả về **chuỗi** JSON `'{"ten": "An", "diem": [8, 9]}'`, nên kiểu là `str` và ký tự đầu là `{`. Chỉ khi `load`/`loads` ngược lại mới được `dict`.'''),
        dict(id="bk-file-033", topic="file", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
import os

os.mkdir("thu_muc")
for ten in ["b.txt", "a.txt"]:
    with open(os.path.join("thu_muc", ten), "w") as f:
        f.write("x")
print(sorted(os.listdir("thu_muc")))
''',
             options=["['a.txt', 'b.txt']", "['b.txt', 'a.txt']", "['thu_muc']", "[]"], answer=0, verify="stdout",
             explain=r'''`os.path.join("thu_muc", ten)` ghép thành đường dẫn tới tệp bên trong thư mục. `os.listdir` trả về list tên các tệp trong thư mục; `sorted` xếp theo thứ tự chữ cái.'''),
        dict(id="bk-file-034", topic="file", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
import os

with open("tam.txt", "w") as f:
    f.write("x")
os.remove("tam.txt")
print(os.path.exists("tam.txt"))
try:
    open("tam.txt")
except FileNotFoundError:
    print("không còn")
''',
             options=["False\nkhông còn", "True\nkhông còn", "False", "True"], answer=0, verify="stdout",
             explain=r'''Sau `os.remove`, tệp không còn nên `exists` trả về `False`, và mở bằng mode mặc định `r` ném `FileNotFoundError`, được bắt để in `không còn`.'''),
        dict(id="bk-file-035", topic="file", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
import os

os.mkdir("data")
with open(os.path.join("data", "x.txt"), "w") as f:
    f.write("1")
print(os.path.exists(os.path.join("data", "x.txt")), os.path.exists("x.txt"))
''',
             options=["True False", "True True", "False True", "False False"], answer=0, verify="stdout",
             explain=r'''Tệp được tạo **bên trong** thư mục `data`. Đường dẫn tương đối `"x.txt"` tính từ thư mục làm việc hiện tại, nơi không có tệp nào tên `x.txt`.'''),
        dict(id="bk-file-036", topic="file", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
with open("r.txt", "w") as f:
    f.write("python\nuet")
with open("r.txt") as f:
    a = f.read(3)
    b = f.readline()
    c = f.read()
print(a, b.strip(), c)
''',
             options=["pyt hon uet", "pyt python uet", "python uet", "pyt hon"], answer=0, verify="stdout",
             explain=r'''File object nhớ **vị trí đang đọc**. `read(3)` lấy `pyt`; `readline()` đọc tiếp từ đó tới hết dòng: `hon\n`; `read()` lấy phần còn lại `uet`. Không lệnh nào quay lại đầu tệp.'''),
        dict(id="bk-file-037", topic="file", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
with open("so.txt", "w") as f:
    for i in range(1, 4):
        f.write(str(i))
with open("so.txt") as f:
    print(len(f.readlines()), f.name)
''',
             options=["1 so.txt", "3 so.txt", "0 so.txt", "1 123"], answer=0, verify="stdout",
             explain=r'''`write` không tự thêm ký tự xuống dòng, nên tệp chỉ có một dòng `123`. `readlines()` trả về list một phần tử. `f.name` là tên tệp, không phải nội dung.'''),
        dict(id="bk-file-038", topic="file", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
f = open("c.txt", "w")
f.write("x")
a = f.closed
f.close()
with open("c.txt") as g:
    pass
print(a, f.closed, g.closed)
''',
             options=["False True True", "False True False", "True True True", "False False True"], answer=0, verify="stdout",
             explain=r'''Khi đang mở, `closed` là `False`. Sau `f.close()` thì `f.closed` là `True`. `g` được mở bằng `with` nên tự đóng khi ra khỏi khối, kể cả khi thân khối chỉ có `pass`.'''),
        dict(id="bk-file-039", topic="file", type="output", level=3,
             q="Đoạn code sau in ra gì? (tệp `log.txt` ban đầu chưa tồn tại)",
             code=r'''
with open("log.txt", "a") as f:
    f.write("A\n")
with open("log.txt", "a") as f:
    f.write("B\n")
with open("log.txt", "w") as f:
    f.write("C\n")
with open("log.txt") as f:
    print(f.read().split())
''',
             options=["['C']", "['A', 'B', 'C']", "['A', 'B']", "['C', 'A', 'B']"], answer=0, verify="stdout",
             explain=r'''Hai lần mở bằng `"a"` ghi thêm `A` rồi `B`. Lần mở bằng `"w"` **xoá sạch** nội dung cũ trước khi ghi `C`, nên tệp chỉ còn một dòng.'''),
        dict(id="bk-file-040", topic="file", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
with open("ds.csv", "w") as f:
    f.write("ten,diem\nAn,8\nBinh,6\nChi,9\n")
tong = 0
with open("ds.csv") as f:
    f.readline()
    for line in f:
        tong += int(line.rstrip().split(",")[1])
print(tong)
''',
             options=["23", "Lỗi ValueError", "17", "869"], answer=0, verify="stdout",
             explain=r'''`f.readline()` đầu tiên đọc và bỏ qua dòng tiêu đề `ten,diem`; vòng `for` tiếp tục từ dòng thứ hai. Cột thứ hai được đổi sang `int` rồi cộng: 8 + 6 + 9 = 23. Không ép kiểu thì sẽ thành nối chuỗi `"869"`.'''),
        dict(id="bk-file-041", topic="file", type="bug", level=3,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
with open("ds.csv", "w") as f:
    f.write("ten,diem\nAn,8\n")
tong = 0
with open("ds.csv") as f:
    for line in f:
        tong += int(line.split(",")[1])
print(tong)
''',
             options=["Lỗi ValueError", "In ra: 8", "Lỗi IndexError", "In ra: 0"], answer=0, verify="error:ValueError",
             explain=r'''Vòng lặp đọc cả dòng tiêu đề, nên lượt đầu gọi `int("diem\n")` và gây `ValueError`. Cần bỏ qua dòng đầu (gọi `f.readline()` một lần trước vòng lặp).'''),
        dict(id="bk-file-042", topic="file", type="concept", level=3,
             q="Cần xử lý một tệp log dung lượng 2 GB, từng dòng một. Vì sao `for line in f:` tốt hơn `f.read()`?",
             options=["Vì nó đọc lần lượt từng dòng, không nạp cả tệp vào bộ nhớ một lúc",
                      "Vì `f.read()` chỉ đọc được tệp nhỏ hơn 1 MB",
                      "Vì `for line in f:` tự bỏ qua các dòng trống",
                      "Vì `f.read()` tự xoá nội dung tệp sau khi đọc"], answer=0,
             explain=r'''Slide nêu một lợi ích của File I/O là xử lý tệp lớn hiệu quả, không cần nạp hết vào bộ nhớ. `f.read()` trả về **một chuỗi** chứa toàn bộ tệp, có thể quá lớn so với RAM. Duyệt tệp không bỏ dòng trống và không xoá gì cả.'''),
        dict(id="bk-file-043", topic="file", type="concept", level=3,
             q="Nếu một ngoại lệ xảy ra **bên trong** khối `with open(...) as f:`, tệp `f` sẽ thế nào?",
             options=["Vẫn được đóng tự động khi chương trình rời khỏi khối `with`",
                      "Vẫn mở cho tới khi chương trình kết thúc",
                      "Bị xoá vì ghi dở",
                      "Chỉ được đóng nếu ngoại lệ được bắt bằng `except` ngay trong khối"], answer=0,
             check=r'''
try:
    with open("e.txt", "w") as f:
        f.write("x")
        raise ValueError("loi")
except ValueError:
    pass
if f.closed:
    print("Vẫn được đóng tự động khi chương trình rời khỏi khối `with`")
''',
             explain=r'''`with` bảo đảm tệp được đóng khi rời khối, dù rời bình thường hay vì ngoại lệ. Đây là lý do slide khuyến nghị `with`: an toàn hơn tự gọi `close()`, vì lệnh `close()` có thể bị bỏ qua khi có lỗi xảy ra trước nó.'''),
        dict(id="bk-file-044", topic="file", type="concept", level=3,
             q="Tệp `D:/code/main.py` chứa lệnh `open(\"data.txt\")`. Bạn đứng ở thư mục `D:/` và chạy `python code/main.py`. Python tìm `data.txt` ở đâu?",
             options=["`D:/data.txt`, vì đường dẫn tương đối tính từ thư mục làm việc hiện tại",
                      "`D:/code/data.txt`, vì đó là thư mục chứa tệp `main.py`",
                      "Trong thư mục cài đặt Python",
                      "Ở mọi thư mục con của `D:/` cho tới khi tìm thấy"], answer=0,
             explain=r'''Đường dẫn tương đối bắt đầu từ **thư mục làm việc hiện tại** (`os.getcwd()`), tức nơi bạn đứng khi gõ lệnh, không phải thư mục chứa script. Đây là nguyên nhân hay gặp của `FileNotFoundError` khi chạy chương trình từ chỗ khác.'''),
        dict(id="bk-file-045", topic="file", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
import json

d = {1: "a", "ds": (2, 3)}
d2 = json.loads(json.dumps(d))
print(d2)
''',
             options=["{'1': 'a', 'ds': [2, 3]}", "{1: 'a', 'ds': (2, 3)}", "{1: 'a', 'ds': [2, 3]}", "{'1': 'a', 'ds': (2, 3)}"],
             answer=0, verify="stdout",
             explain=r'''JSON chỉ có key kiểu chuỗi và không có tuple. Khi ghi, key `1` thành `"1"` và tuple thành mảng; đọc lại thì mảng thành **list**. Vì vậy dữ liệu đọc từ JSON có thể khác kiểu so với lúc ghi.'''),
        dict(id="bk-file-046", topic="file", type="concept", level=3,
             q="Vì sao nên viết `os.path.join(thu_muc, ten)` thay vì tự nối chuỗi `thu_muc + \"/\" + ten`?",
             options=["Vì `join` tự dùng đúng dấu phân cách của hệ điều hành và không tạo dấu `/` thừa hay thiếu",
                      "Vì `join` tự tạo thư mục nếu nó chưa tồn tại",
                      "Vì `join` kiểm tra tệp có tồn tại hay không",
                      "Vì nối chuỗi bằng `+` không dùng được với tên tệp"], answer=0,
             explain=r'''Slide mô tả `os.path.join` là ghép các thành phần đường dẫn "một cách thông minh". Nó **không** tạo thư mục (đó là `os.mkdir`) và **không** kiểm tra tồn tại (đó là `os.path.exists`).'''),
        dict(id="bk-file-047", topic="file", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
with open("van.txt", "w") as f:
    f.write("Hoc Python\n\nmoi ngay mot chut\n")
with open("van.txt") as f:
    dong = f.readlines()
print(len(dong), sum([len(d.split()) for d in dong]))
''',
             options=["3 6", "2 6", "3 5", "4 6"], answer=0, verify="stdout",
             explain=r'''Tệp có 3 dòng: `Hoc Python`, một dòng trống, `moi ngay mot chut`. Dòng trống vẫn là một phần tử `"\n"` trong `readlines()`; `split()` của nó cho list rỗng nên đóng góp 0 từ. Tổng số từ 2 + 0 + 4 = 6.'''),
    ],
    exercises=[
        dict(id="bk-file-e01", topic="file", level=1, mode="function",
             title="Ghi danh sách ra tệp",
             recap=r'''
`open(ten, "w")` tạo tệp mới, hoặc **xoá sạch** tệp cũ rồi ghi từ đầu. Dùng `with open(...) as f:` để tệp
tự đóng khi xong.

`f.write(chuoi)` chỉ nhận **chuỗi** và **không tự thêm** ký tự xuống dòng: muốn mỗi phần tử một dòng thì
phải ghi thêm `"\n"`, và đổi số sang chuỗi bằng `str(...)`.
''',
             example=r'''
Ghi bảng cửu chương 2 ra tệp, mỗi phép tính một dòng:

```python
with open("bang2.txt", "w") as f:
    for i in range(1, 4):
        f.write("2 x " + str(i) + " = " + str(2 * i) + "\n")
```

Tệp nhận được có 3 dòng: `2 x 1 = 2`, `2 x 2 = 4`, `2 x 3 = 6`.
''',
             statement=r'''
Viết hàm `ghi_danh_sach(ten_tep, ds)` ghi từng phần tử của list `ds` ra tệp `ten_tep`, **mỗi phần tử một
dòng** (kể cả dòng cuối cũng kết thúc bằng xuống dòng). Nếu tệp đã có thì ghi đè. Phần tử có thể là số
hoặc chuỗi.

Ví dụ: sau `ghi_danh_sach("out.txt", ["An", 7])`, tệp `out.txt` có nội dung `"An\n7\n"`.
''',
             starter=r'''
def ghi_danh_sach(ten_tep, ds):
    """Ghi mỗi phần tử của ds thành một dòng trong tệp ten_tep (ghi đè).

    Tham số:
        ten_tep (str): tên tệp cần ghi.
        ds (list): các phần tử (số hoặc chuỗi).
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def ghi_danh_sach(ten_tep, ds):
    """Ghi mỗi phần tử của ds thành một dòng trong tệp ten_tep (ghi đè)."""
    with open(ten_tep, "w") as f:
        for x in ds:
            f.write(str(x) + "\n")
''',
             hints=["Mở tệp bằng `with open(ten_tep, \"w\") as f:` để ghi đè.",
                    "Duyệt từng phần tử và ghi `str(x) + \"\\n\"`: `write` không tự xuống dòng và chỉ nhận chuỗi."],
             tests=[dict(call='ghi_danh_sach("out.txt", ["An", "Bình"])', after='open("out.txt").read()', expect='"An\\nBình\\n"',
                         label='ghi_danh_sach("out.txt", ["An", "Bình"]) → nội dung tệp'),
                    dict(call='ghi_danh_sach("out.txt", ["1", 2, 3.5])', after='open("out.txt").read()', expect='"1\\n2\\n3.5\\n"',
                         label='ghi_danh_sach("out.txt", ["1", 2, 3.5]) → nội dung tệp'),
                    dict(call='ghi_danh_sach("out.txt", [])', after='open("out.txt").read()', expect='""',
                         label='ghi_danh_sach("out.txt", []) → tệp rỗng'),
                    dict(files={"out.txt": "noi dung cu\n"}, call='ghi_danh_sach("out.txt", ["moi"])',
                         after='open("out.txt").read()', expect='"moi\\n"',
                         label='Tệp đã có "noi dung cu" → ghi_danh_sach("out.txt", ["moi"]) phải ghi đè'),
                    dict(call='ghi_danh_sach("so.txt", [10, 20])', after='len(open("so.txt").readlines())', expect="2",
                         label='ghi_danh_sach("so.txt", [10, 20]) → tệp có 2 dòng')]),
        dict(id="bk-file-e02", topic="file", level=2, mode="function",
             title="Tìm các dòng chứa từ khoá",
             recap=r'''
Duyệt tệp từng dòng bằng `for line in f:`; mỗi `line` là một chuỗi, thường kết thúc bằng `"\n"`.

Muốn biết số thứ tự dòng, dùng một biến đếm tăng dần (mẫu tích luỹ), hoặc `enumerate(f, start=1)`.

So sánh không phân biệt hoa thường: đưa cả hai chuỗi về chữ thường bằng `.lower()` rồi mới dùng `in`.
''',
             example=r'''
Đếm số dòng **không rỗng** trong một tệp:

```python
def dem_dong_khong_rong(ten_tep):
    dem = 0
    with open(ten_tep) as f:
        for line in f:
            if line.strip() != "":    # bỏ "\n" và khoảng trắng rồi mới kiểm tra
                dem += 1
    return dem
```
''',
             statement=r'''
Viết hàm `tim_dong(ten_tep, tu)` trả về **list số thứ tự** (bắt đầu từ 1) của các dòng trong tệp
`ten_tep` có chứa chuỗi `tu`, **không phân biệt hoa thường**.

Ví dụ: nếu tệp `bai.txt` gồm ba dòng `Hoc Python`, `UET`, `python rat vui` thì
`tim_dong("bai.txt", "python")` trả về `[1, 3]`.
''',
             starter=r'''
def tim_dong(ten_tep, tu):
    """Trả về list số thứ tự (từ 1) các dòng chứa tu, không phân biệt hoa thường.

    Tham số:
        ten_tep (str): tên tệp văn bản cần đọc.
        tu (str): chuỗi cần tìm, không rỗng.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def tim_dong(ten_tep, tu):
    """Trả về list số thứ tự (từ 1) các dòng chứa tu, không phân biệt hoa thường."""
    kq = []
    so = 0
    with open(ten_tep) as f:
        for line in f:
            so += 1
            if tu.lower() in line.lower():
                kq.append(so)
    return kq
''',
             hints=["Mở tệp để đọc rồi duyệt `for line in f:`, kèm một biến đếm số thứ tự dòng.",
                    "Kiểm tra `tu.lower() in line.lower()`; thoả thì thêm số thứ tự vào list kết quả."],
             tests=[dict(files={"bai.txt": "Hoc Python\nUET\npython rat vui\n"}, call='tim_dong("bai.txt", "python")', expect="[1, 3]"),
                    dict(files={"bai.txt": "Hoc Python\nUET\npython rat vui\n"}, call='tim_dong("bai.txt", "UET")', expect="[2]"),
                    dict(files={"bai.txt": "Hoc Python\nUET\npython rat vui\n"}, call='tim_dong("bai.txt", "PYTHON")', expect="[1, 3]"),
                    dict(files={"bai.txt": "Hoc Python\nUET\npython rat vui\n"}, call='tim_dong("bai.txt", "java")', expect="[]"),
                    dict(files={"rong.txt": ""}, call='tim_dong("rong.txt", "a")', expect="[]"),
                    dict(files={"b.txt": "a\n\nab\n"}, call='tim_dong("b.txt", "a")', expect="[1, 3]",
                         label='tệp "a", dòng trống, "ab" → tim_dong(..., "a")  # dòng trống vẫn được đếm số thứ tự')]),
        dict(id="bk-file-e03", topic="file", level=3, mode="function",
             title="Tổng kết điểm từ tệp CSV",
             recap=r'''
Đọc CSV: bỏ dòng tiêu đề bằng một lần `f.readline()`, rồi với mỗi dòng dùng `line.strip().split(",")` để
tách cột (nhớ bỏ `"\n"` ở cuối). Các cột đọc ra đều là **chuỗi**, phải ép kiểu trước khi tính.

Ghi tệp kết quả bằng mode `"w"`, nhớ tự thêm `"\n"`. f-string định dạng số thực: `f"{x:.2f}"` cho đúng
2 chữ số thập phân.
''',
             example=r'''
Đọc tệp `ten,tuoi` (có tiêu đề) và trả về tuổi trung bình:

```python
def tuoi_trung_binh(ten_tep):
    tong = 0
    dem = 0
    with open(ten_tep) as f:
        f.readline()                       # bỏ dòng tiêu đề
        for line in f:
            cot = line.strip().split(",")
            tong += int(cot[1])
            dem += 1
    return tong / dem
```
''',
             statement=r'''
Tệp `ten_vao` là CSV có dòng tiêu đề, mỗi dòng sau có dạng `ten,diem_gk,diem_ck` (điểm có thể là số
thực). Có thể có dòng trống, cần bỏ qua.

Viết hàm `tong_ket_csv(ten_vao, ten_ra)`:

- ghi tệp `ten_ra` gồm dòng tiêu đề `ten,tb` và mỗi sinh viên một dòng `ten,tb`, trong đó `tb` là trung bình
  cộng hai điểm, viết với **đúng 2 chữ số thập phân**, theo thứ tự như tệp vào;
- trả về số sinh viên đã ghi.

Ví dụ: tệp vào `ten,gk,ck` / `An,7,8` / `Binh,9,6.5` thì hàm trả về `2` và tệp ra là
`ten,tb` / `An,7.50` / `Binh,7.75` (mỗi dòng kết thúc bằng xuống dòng).
''',
             starter=r'''
def tong_ket_csv(ten_vao, ten_ra):
    """Đọc điểm từ ten_vao, ghi điểm trung bình ra ten_ra, trả về số sinh viên.

    Tham số:
        ten_vao (str): tệp CSV có tiêu đề, mỗi dòng "ten,diem_gk,diem_ck".
        ten_ra (str): tệp CSV kết quả, mỗi dòng "ten,tb".
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def tong_ket_csv(ten_vao, ten_ra):
    """Đọc điểm từ ten_vao, ghi điểm trung bình ra ten_ra, trả về số sinh viên."""
    dong_ra = ["ten,tb"]
    with open(ten_vao) as f:
        f.readline()                          # bỏ dòng tiêu đề
        for line in f:
            line = line.strip()
            if line == "":
                continue                      # bỏ dòng trống
            ten, gk, ck = line.split(",")
            tb = (float(gk) + float(ck)) / 2
            dong_ra.append(f"{ten},{tb:.2f}")
    with open(ten_ra, "w") as f:
        for d in dong_ra:
            f.write(d + "\n")
    return len(dong_ra) - 1
''',
             hints=["Đọc và bỏ dòng tiêu đề bằng `f.readline()` trước vòng lặp.",
                    "Mỗi dòng: `strip()`, bỏ qua nếu rỗng, rồi `split(\",\")` thành ba phần và đổi điểm sang `float`.",
                    "Gom các dòng kết quả vào một list (bắt đầu bằng `\"ten,tb\"`), cuối cùng mở tệp ra bằng `\"w\"` và ghi từng dòng kèm `\"\\n\"`."],
             tests=[dict(files={"vao.csv": "ten,gk,ck\nAn,7,8\nBinh,9,6.5\n"}, call='tong_ket_csv("vao.csv", "ra.csv")', expect="2"),
                    dict(files={"vao.csv": "ten,gk,ck\nAn,7,8\nBinh,9,6.5\n"}, call='tong_ket_csv("vao.csv", "ra.csv")',
                         after='open("ra.csv").read()', expect='"ten,tb\\nAn,7.50\\nBinh,7.75\\n"',
                         label='vào: An,7,8 / Binh,9,6.5 → nội dung tệp ra.csv'),
                    dict(files={"vao.csv": "ten,gk,ck\n"}, call='tong_ket_csv("vao.csv", "ra.csv")',
                         after='open("ra.csv").read()', expect='"ten,tb\\n"',
                         label='tệp vào chỉ có tiêu đề → tệp ra chỉ có tiêu đề'),
                    dict(files={"vao.csv": "ten,gk,ck\nAn,10,9\n\n"}, call='tong_ket_csv("vao.csv", "ra.csv")', expect="1",
                         label='tệp vào có dòng trống ở cuối → chỉ đếm 1 sinh viên'),
                    dict(files={"vao.csv": "ten,gk,ck\nChi,5.5,6\nDung,0,0\n"}, call='tong_ket_csv("vao.csv", "kq.csv")',
                         after='open("kq.csv").read()', expect='"ten,tb\\nChi,5.75\\nDung,0.00\\n"',
                         label='vào: Chi,5.5,6 / Dung,0,0 → nội dung tệp kq.csv')]),
    ],
)


# ---- Hàm sinh câu hỏi số liệu ngẫu nhiên --------------------------------------

def gen_mode_w_a(rng):
    """Chuỗi các lần mở tệp bằng "w" và "a": nội dung cuối cùng còn lại gì."""
    chu = rng.sample(["A", "B", "C", "D", "E"], rng.randint(3, 4))
    modes = [rng.choice(["w", "a"]) for _ in chu]
    if "w" not in modes[1:]:
        modes[rng.randint(1, len(chu) - 1)] = "w"
    khoi = "".join(f'with open("t.txt", "{m}") as f:\n    f.write("{c}\\n")\n' for c, m in zip(chu, modes))
    code = khoi + 'with open("t.txt") as f:\n    print(f.read().split())'
    dung = run(code)
    cuoi_w = max(i for i, m in enumerate(modes) if m == "w")
    sai = [str(chu), str([chu[-1]]), str(chu[:cuoi_w]), str(chu[cuoi_w:][::-1]), str(chu[cuoi_w + 1:]), str(chu[::-1])]
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì? (tệp `t.txt` ban đầu chưa tồn tại)", code=code, options=opts, answer=ans, level=2,
                explain=(f'Mode `"a"` ghi thêm vào cuối, còn mode `"w"` xoá sạch nội dung cũ rồi mới ghi. Lần mở bằng `"w"` cuối cùng '
                         f'ghi `{chu[cuoi_w]}`, nên tệp chỉ còn các chữ từ đó trở đi: `{dung}`.'))


def gen_read_k(rng):
    """File object nhớ vị trí đọc: read(k), readline() rồi readlines()."""
    tu = rng.sample(["python", "while", "uet", "list", "tuple", "hanoi", "code", "file"], rng.randint(3, 4))
    k = rng.randint(1, len(tu[0]) - 1)
    noi_dung = "\\n".join(tu) + "\\n"
    code = (f'with open("d.txt", "w") as f:\n    f.write("{noi_dung}")\n'
            f'with open("d.txt") as f:\n    a = f.read({k})\n    b = f.readline()\n    c = f.readlines()\n'
            f"print(a, b.strip(), len(c))")
    dung = run(code)
    n = len(tu)
    a, b = tu[0][:k], tu[0][k:]
    sai = [f"{a} {tu[0]} {n - 1}", f"{a} {b} {n}", f"{a} {tu[1]} {n - 2}", f"{tu[0]} {tu[1]} {n - 2}",
           f"{a} {b} {n - 2}", f"{tu[0][:k + 1]} {tu[0][k + 1:]} {n - 1}"]
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=3,
                explain=(f"`read({k})` lấy {k} ký tự đầu `{a}`. `readline()` đọc **tiếp từ vị trí đó** tới hết dòng thứ nhất: `{b}`. "
                         f"`readlines()` lấy các dòng còn lại: {n - 1} dòng."))


def gen_csv_cot(rng):
    """Đọc CSV có dòng tiêu đề, cộng một cột số."""
    ten = rng.sample(["An", "Binh", "Chi", "Dung", "Em", "Giang"], rng.randint(3, 5))
    diem = [rng.randint(3, 10) for _ in ten]
    noi_dung = "ten,diem\\n" + "".join(f"{t},{d}\\n" for t, d in zip(ten, diem))
    nguong = rng.randint(5, 8)
    code = (f'with open("ds.csv", "w") as f:\n    f.write("{noi_dung}")\n'
            f"tong = 0\ndat = 0\nwith open(\"ds.csv\") as f:\n    f.readline()\n    for line in f:\n"
            f'        d = int(line.strip().split(",")[1])\n        tong += d\n        if d >= {nguong}:\n            dat += 1\n'
            f"print(tong, dat)")
    dung = run(code)
    t, dd = sum(diem), sum(1 for d in diem if d >= nguong)
    sai = [f"{t - diem[0]} {dd}", f"{t} {dd + 1}", f"{t} {sum(1 for d in diem if d > nguong)}", f"{t} {len(ten)}",
           f"{t - diem[-1]} {dd}", f"{t + 1} {dd}"]
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2,
                explain=(f"`readline()` đầu tiên bỏ qua dòng tiêu đề, vòng `for` đọc tiếp {len(ten)} dòng dữ liệu. "
                         f"Tổng điểm {' + '.join(map(str, diem))} = {t}; có {dd} điểm `>= {nguong}`."))


GENERATORS = [gen_mode_w_a, gen_read_k, gen_csv_cot]
