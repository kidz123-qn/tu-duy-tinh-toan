DAY = dict(
    day=25,
    theory=[
        dict(h="Vì sao cần tệp, và đường dẫn tới tệp", md=r'''
Biến nằm trong bộ nhớ của chương trình đang chạy. Vì vậy dữ liệu trong biến (ví dụ một list tên vừa
nhập) sẽ **mất hết khi chương trình kết thúc**. Tệp (file) nằm trên ổ đĩa, cho ta nơi lưu trữ bền
vững cho chương trình, dữ liệu đầu vào và kết quả đầu ra, không phụ thuộc việc chương trình đang
chạy hay đã dừng. File I/O (đọc/ghi tệp) còn dùng để xử lý tệp lớn mà không cần nạp hết vào bộ nhớ,
đọc cấu hình, ghi log, xuất kết quả.

Tệp nằm trong hệ thống thư mục phân cấp: thư mục chứa tệp và các thư mục con. Muốn mở một tệp phải
chỉ cho Python biết nó ở đâu bằng **đường dẫn** (path):

- **Tuyệt đối** (absolute): bắt đầu từ thư mục gốc, ví dụ `D:/code/data/names.txt`. Chạy chương
  trình từ đâu thì nó vẫn chỉ đúng một tệp đó.
- **Tương đối** (relative): bắt đầu từ **thư mục làm việc hiện tại** (current working directory),
  tức thư mục mà chương trình đang đứng khi chạy, ví dụ `data/names.txt`.

Python ghép thư mục làm việc với đường dẫn tương đối để ra vị trí thật. Nếu thư mục làm việc là
`D:/code` thì `data/names.txt` chính là `D:/code/data/names.txt`; chạy chương trình từ thư mục khác
thì cùng đường dẫn tương đối đó lại chỉ tới một tệp khác.

Trên Windows, đường dẫn dùng dấu `\`, nhưng trong chuỗi Python `\` là ký tự escape: `\n` là xuống
dòng, `\t` là dấu tab. Chuỗi `"D:\data\new.txt"` vì thế chứa một ký tự xuống dòng ở giữa chứ không
phải chữ `\n`. Nên ưu tiên viết `/` hoặc dùng **raw string** (thêm tiền tố `r`): trong raw string,
ký tự escape được hiểu như ký tự bình thường.

```python
print("abc\ndef")     # in hai dòng: abc rồi def
print(r"abc\ndef")    # in đúng một dòng: abc\ndef
```

(Slide in nhầm kết quả của dòng thứ hai thành `abc]ndef`.)
'''),
        dict(h="open, mode và close", md=r'''
Chương trình không đụng thẳng vào tệp trên đĩa. Trước khi truy cập dữ liệu phải **mở tệp**: `open`
trả về một **đối tượng tệp** (file object), và mọi thao tác đọc, ghi đều đi qua đối tượng này.

```python
file = open('filename.txt', 'mode')
```

Tham số thứ hai là **mode**, cho biết bạn định làm gì với tệp:

| Mode | Ý nghĩa | Hành vi |
|---|---|---|
| `r` | Read (đọc) | Tệp không tồn tại hoặc sai đường dẫn thì ném `FileNotFoundError` |
| `w` | Write (ghi) | Tạo mới nếu chưa có; **ghi đè** (xoá nội dung cũ) nếu đã tồn tại |
| `a` | Append (ghi thêm) | Tạo mới nếu chưa có; ghi thêm vào **cuối** tệp |

Không ghi mode thì mặc định là `r`. Sau khi mở có thể xem `file.name` (tên tệp), `file.mode`
(mode đã mở), `file.closed` (`False` khi đang mở, `True` khi đã đóng).

> ⚠️ Mode `w` xoá nội dung cũ **ngay lúc mở**, chưa cần ghi gì. Mở nhầm một tệp có sẵn bằng `w` là
> mất dữ liệu của tệp đó. Muốn giữ nội dung cũ và viết tiếp thì dùng `a`.

Dùng xong phải gọi `file.close()` để đóng tệp và giải phóng tài nguyên, vì ba lý do:

- tệp có thể bị khóa khi đang mở, chương trình khác không dùng được;
- dữ liệu ghi có thể còn nằm trong buffer, chưa ra đĩa;
- tránh rò rỉ tài nguyên.

Buffer là vùng nhớ tạm: khi bạn gọi `write`, Python gom dữ liệu vào đó và chỉ chép xuống đĩa khi
buffer đầy hoặc khi tệp được đóng. Chưa `close()` thì thứ vừa ghi có thể chưa hề có trong tệp.

> Mẹo thực hành (ngoài slide): tệp có tiếng Việt thì nên mở kèm `encoding="utf-8"`.
'''),
        dict(h="Ghi và đọc nội dung", md=r'''
`write` ghi một **chuỗi** vào tệp đang mở và **không tự thêm** ký tự xuống dòng `\n`. Nó khác
`print` ở cả hai điểm: `print` nhận mọi kiểu dữ liệu và tự xuống dòng.

```python
f = open("names.txt", "w")
f.write("An")
f.write("Binh\n")       # tệp lúc này chứa: AnBinh rồi mới xuống dòng
f.write(str(2026))      # write chỉ nhận chuỗi, số phải đổi bằng str()
f.close()
```

Tệp `names.txt` giờ có hai dòng. Hai lần `write` đầu dính liền nhau vì giữa chúng không có `\n`:

```text
AnBinh
2026
```

Bốn cách đọc:

| Lệnh | Trả về |
|---|---|
| `f.read()` | Toàn bộ phần còn lại của tệp, dạng một chuỗi |
| `f.read(k)` | `k` ký tự tiếp theo, dạng chuỗi |
| `f.readline()` | Một dòng tiếp theo, dạng chuỗi (còn nguyên `\n` ở cuối) |
| `f.readlines()` | Các dòng còn lại, dạng **list các chuỗi** |

Chữ "còn lại" và "tiếp theo" trong bảng là do tệp có một **con trỏ đọc** chỉ tiến về phía trước:
lệnh đọc sau tiếp tục từ chỗ lệnh đọc trước dừng lại. Đọc tiếp tệp vừa ghi ở trên:

```python
f = open("names.txt")
print(repr(f.read(2)))       # 'An'        con trỏ đứng sau chữ n
print(repr(f.readline()))    # 'Binh\n'    phần còn lại của dòng 1
print(f.readlines())         # ['2026']    các dòng còn lại
print(repr(f.read()))        # ''          hết tệp: chuỗi rỗng
f.close()
```

Khi con trỏ đã ở cuối tệp, mọi lệnh đọc đều trả về chuỗi rỗng (hoặc list rỗng) chứ không báo lỗi.
Muốn đọc lại từ đầu thì mở tệp lần nữa.

Cũng có thể duyệt từng dòng bằng `for line in f:`. Mỗi dòng đọc được vẫn còn `\n` ở cuối, nên
thường phải `rstrip()` hoặc `strip()` trước khi xử lý.

> ⚠️ `'Binh\n'` và `'Binh'` là hai chuỗi khác nhau. So sánh hay tìm kiếm trên dòng chưa bỏ `\n` sẽ
> cho kết quả sai mà không báo lỗi gì.
'''),
        dict(h="with: tự động đóng tệp", md=r'''
Tự gọi `close()` có hai chỗ hở: dễ quên, và nếu có ngoại lệ xảy ra trước dòng `close()` thì dòng đó
không bao giờ chạy. Câu lệnh `with` (context manager) **tự động đóng tệp** khi ra khỏi khối lệnh,
kể cả khi có lỗi xảy ra giữa chừng. Đây là cách viết được khuyến nghị.

```python
with open("names.txt", "a") as file:
    file.write("Chi\n")              # ghi thêm một dòng vào cuối tệp

with open("names.txt", "r") as file:
    for line in file:
        print(line.rstrip())         # bỏ \n ở cuối để không in thừa dòng trống

print(file.closed)                   # True: ra khỏi with là tệp đã đóng
```

Cách đọc `with open(...) as file:`: mở tệp, gọi file object mà `open` trả về là `file`, chạy khối
lệnh thụt lề, rồi đóng tệp. Không cần gọi `close()` nữa. Về tác dụng, nó giống việc đặt phần làm
việc với tệp trong `try` và gọi `close()` trong `finally`.

Vì sao cần `rstrip()` khi in: `line` đã có sẵn `\n` ở cuối, `print` lại thêm một lần xuống dòng nữa,
nên in thẳng `line` thì giữa các dòng xuất hiện dòng trống.

> ⚠️ Ra khỏi khối `with`, biến `file` vẫn còn nhưng tệp đã đóng; đọc hay ghi tiếp sẽ gặp
> `ValueError`. Mọi thao tác với tệp phải nằm thụt lề **bên trong** khối `with`.
'''),
        dict(h="Mô-đun os và os.path", md=r'''
Đọc và ghi là làm việc với **nội dung** tệp. Những việc bạn vẫn làm bằng chuột trong trình quản lý
tệp, như đổi tên, xoá, tạo thư mục, xem thư mục có gì, thì nằm trong mô-đun `os` (operating system).

```python
import os
```

| Hàm | Ý nghĩa |
|---|---|
| `os.rename(cũ, mới)` | Đổi tên tệp |
| `os.remove(tên)` | Xoá tệp |
| `os.mkdir(tên)` | Tạo thư mục mới (trong thư mục hiện tại nếu dùng đường dẫn tương đối) |
| `os.rmdir(tên)` | Xoá thư mục; phải xoá hết nội dung bên trong trước |
| `os.chdir(tên)` | Đổi thư mục làm việc (cẩn thận khi đang dùng đường dẫn tương đối) |
| `os.getcwd()` | Lấy thư mục làm việc hiện tại |
| `os.listdir(path)` | Liệt kê nội dung thư mục (trả về list tên) |
| `os.path.join(a, b)` | Ghép các thành phần đường dẫn một cách "thông minh" |
| `os.path.exists(path)` | Kiểm tra đường dẫn có tồn tại không (`True`/`False`) |

Ba điểm cần hiểu thêm:

- `os.path.join` "thông minh" ở chỗ tự chèn dấu phân cách đúng với hệ điều hành đang chạy (`\` trên
  Windows, `/` trên Linux và macOS), nên cùng một đoạn code chạy được ở mọi nơi. Tự cộng chuỗi kiểu
  `base_dir + "/" + ten` thì dễ thừa hoặc thiếu dấu.
- `os.chdir` đổi thư mục làm việc, mà đường dẫn tương đối lại được tính từ thư mục làm việc. Sau khi
  `chdir`, cùng chuỗi `data/names.txt` sẽ chỉ tới một tệp khác.
- `os.remove` và `os.rename` trên một tệp không tồn tại sẽ ném `FileNotFoundError`, giống `open` ở
  mode `r`.

```python
base_dir = "D:/data"
path = os.path.join(base_dir, "names.txt")
if os.path.exists(path):
    print("Đã có tệp", path)
```

Kiểm tra `os.path.exists` trước khi mở mode `r` là một cách tránh `FileNotFoundError`: đây là kiểu
"dùng `if` kiểm tra trước" của bài ngoại lệ.
'''),
        dict(h="CSV, JSON và tệp nhị phân", md=r'''
Các tệp từ đầu bài tới giờ là **tệp văn bản**: bên trong là ký tự, mở bằng Notepad đọc được. CSV và
JSON cũng là tệp văn bản, chỉ thêm quy ước về cách sắp xếp nội dung để chương trình dễ tách dữ liệu.

**CSV** (Comma Separated Values) biểu diễn bảng bằng văn bản: mỗi dòng là một bản ghi, các cột cách
nhau bằng dấu phẩy. Ví dụ tệp `students.csv`:

```text
Nam,K68
Lan,K69
```

Đọc bằng cách bỏ `\n` rồi tách theo dấu phẩy:

```python
with open("students.csv") as file:
    for line in file:
        row = line.rstrip().split(",")
        print(f"{row[0]} is in {row[1]}")
```

Với dòng đầu: `line` là `'Nam,K68\n'`; `rstrip()` bỏ `\n` còn `'Nam,K68'`; `split(",")` cho list
`['Nam', 'K68']`; nên `row[0]` là tên và `row[1]` là lớp, in ra `Nam is in K68`. Quên `rstrip()` thì
cột cuối dính theo `\n`. Mọi cột đọc lên đều là **chuỗi**; cột số phải tự đổi bằng `int()` hay `float()`.

**JSON** (JavaScript Object Notation) là định dạng trao đổi dữ liệu nhẹ, dễ đọc cho cả người và máy,
trông giống dict của Python: `{"name": "Nam", "age": 18, "city": "Ha Noi"}`. Khác với CSV, JSON giữ
được cấu trúc lồng nhau và kiểu dữ liệu: số ghi ra đọc lại vẫn là số. Dùng gói `json`:

```python
import json

user = {"name": "Nam", "age": 18}
with open("user.json", "w") as f:
    json.dump(user, f)          # đối tượng Python -> tệp JSON
with open("user.json") as f:
    data = json.load(f)         # tệp JSON -> dict
text = json.dumps(user)         # đối tượng Python -> chuỗi JSON
```

| Hàm | Chiều chuyển đổi | Làm việc với |
|---|---|---|
| `json.dump(obj, f)` | Python → JSON | Tệp đang mở `f` |
| `json.dumps(obj)` | Python → JSON | Chuỗi (chữ `s` là string), không đụng tới tệp |
| `json.load(f)` | JSON → Python | Tệp đang mở `f` |

Sau đoạn code trên, `data` là một dict bằng đúng `user` (`data["age"]` là số nguyên 18), còn `text`
là chuỗi `'{"name": "Nam", "age": 18}'`.

Ý cần nhớ cho trắc nghiệm: **load** là JSON → dict, **dump/dumps** là đối tượng Python → JSON.
Slide viết giản lược `json.load("user.json")` và `json.dumps(user, "user.json")`; khi chạy thật thì
`json.load` và `json.dump` nhận **file object** đã mở như trên.

**Tệp nhị phân** (ảnh, âm thanh) chứa các byte chứ không phải ký tự, nên không đọc bằng `read()` như
văn bản mà cần thư viện riêng. Ảnh được xử lý bằng thư viện PIL: `Image.open(path)` để mở,
`im.show()` để hiển thị.
'''),
    ],
    pitfalls=[
        r'''Mở tệp đã có bằng mode `w` là **xoá sạch nội dung cũ** ngay lập tức. Muốn giữ nội dung cũ và ghi thêm thì dùng `a`.''',
        r'''`write()` không tự xuống dòng: hai lần `write("A")`, `write("B")` cho `AB`. Muốn mỗi lần một dòng phải tự thêm `"\n"`.''',
        r'''`write()` chỉ nhận chuỗi: `f.write(10)` gây `TypeError`. Viết `f.write(str(10))` hoặc dùng f-string.''',
        r'''Mỗi dòng đọc từ tệp còn `\n` ở cuối: `"An\n" == "An"` là `False`. Hãy `rstrip()` trước khi so sánh hay `split`.''',
        r'''Mode `r` với tệp không tồn tại ném `FileNotFoundError`; chỉ `w` và `a` mới tự tạo tệp mới.''',
        r'''Đọc xong bằng `read()` thì con trỏ đã ở cuối tệp: gọi `read()` lần nữa chỉ nhận chuỗi rỗng `''`.''',
        r'''Quên `close()` (và không dùng `with`) thì dữ liệu vừa ghi có thể còn trong buffer, đọc lại sẽ không thấy.''',
        r'''Đường dẫn Windows viết trong chuỗi thường như `"C:\new\table.txt"` chứa `\n` và `\t`. Dùng `/` hoặc raw string `r"C:\new\table.txt"`.''',
    ],
    quiz=[
        dict(id="d25-q01", topic="file", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
with open("a.txt", "w") as f:
    f.write("UET")
    f.write("VNU")

with open("a.txt", "r") as f:
    print(f.read())
''',
             options=["UETVNU", "UET\nVNU", "UET VNU", "VNU"], answer=0, verify="stdout",
             explain=r'''`write()` không tự thêm ký tự xuống dòng hay dấu cách, nên hai lần ghi nối liền nhau thành `UETVNU`. Phương án `VNU` là do nghĩ lần ghi sau đè lần ghi trước; trong cùng một lần mở, các lần `write` nối tiếp nhau.'''),
        dict(id="d25-q02", topic="file", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
with open("log.txt", "w") as f:
    f.write("A\n")
with open("log.txt", "w") as f:
    f.write("B\n")
with open("log.txt", "a") as f:
    f.write("C\n")
with open("log.txt") as f:
    print(f.read())
''',
             options=["B\nC", "A\nB\nC", "C", "A\nC"], answer=0, verify="stdout",
             explain=r'''Lần mở thứ hai dùng mode `w` nên nội dung `A` bị ghi đè, tệp chỉ còn `B`. Lần thứ ba dùng mode `a` nên `C` được ghi thêm vào cuối.'''),
        dict(id="d25-q03", topic="file", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
with open("so.txt", "w") as f:
    f.write("10\n20\n30\n")

with open("so.txt") as f:
    dong = f.readlines()
print(len(dong), repr(dong[0]))
''',
             options=["3 '10\\n'", "3 '10'", "4 '10\\n'", "1 '10\\n20\\n30\\n'"],
             answer=0, verify="stdout",
             explain=r'''`readlines()` trả về list các dòng, mỗi dòng là một chuỗi **còn nguyên** `\n` ở cuối. Tệp có 3 dòng nên list có 3 phần tử. Một chuỗi duy nhất chứa cả tệp là kết quả của `read()`.'''),
        dict(id="d25-q04", topic="file", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
with open("t.txt", "w") as f:
    f.write("Hello\nWorld\n")

with open("t.txt") as f:
    a = f.read(2)
    b = f.readline()
    c = f.read()
print(repr(a), repr(b), repr(c))
''',
             options=["'He' 'llo\\n' 'World\\n'", "'He' 'Hello\\n' 'World\\n'",
                      "'He' 'llo\\n' ''", "'Hello' 'World\\n' ''"],
             answer=0, verify="stdout",
             explain=r'''Con trỏ đọc chỉ tiến về phía trước. `read(2)` lấy `He`; `readline()` đọc **phần còn lại** của dòng hiện tại là `llo\n`; `read()` lấy mọi thứ còn lại là `World\n`.'''),
        dict(id="d25-q05", topic="file", type="bug",
             q="Trong thư mục làm việc **không có** tệp `khong_co.txt`. Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
f = open("khong_co.txt", "r")
print(f.read())
f.close()
''',
             options=["Lỗi FileNotFoundError", "In ra một dòng trống",
                      "Tạo tệp mới rồi in ra chuỗi rỗng", "Lỗi ValueError"],
             answer=0, verify="error:FileNotFoundError",
             explain=r'''Mode `r` yêu cầu tệp phải tồn tại; nếu không, `open` ném `FileNotFoundError`. Chỉ mode `w` và `a` mới tự tạo tệp mới.'''),
        dict(id="d25-q06", topic="file", type="concept",
             q="Tệp `diem.txt` đã có sẵn dữ liệu. Muốn ghi thêm một dòng vào **cuối** tệp mà vẫn giữ nội dung cũ, phải mở bằng mode nào?",
             options=["`a`", "`w`", "`r`", "Mode nào cũng giữ nguyên nội dung cũ"], answer=0,
             explain=r'''`a` (append) ghi thêm vào cuối tệp. `w` xoá nội dung cũ rồi mới ghi. `r` chỉ để đọc, gọi `write` sẽ lỗi.'''),
        dict(id="d25-q07", topic="file", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
with open("x.txt", "w") as f:
    print(f.closed, f.mode)
print(f.closed)
''',
             options=["False w\nTrue", "False w\nFalse", "True w\nTrue", "False x.txt\nTrue"],
             answer=0, verify="stdout",
             explain=r'''Bên trong khối `with` tệp đang mở nên `f.closed` là `False`, và `f.mode` là `w`. Ra khỏi khối `with`, tệp được đóng tự động nên `f.closed` thành `True`.'''),
        dict(id="d25-q08", topic="file", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
print(len("a\nb"), len(r"a\nb"))
print(r"a\nb")
''',
             options=["3 4\na\\nb", "3 3\na\nb", "4 4\na\\nb", "3 4\na\nb"], answer=0, verify="stdout",
             explain=r'''Trong chuỗi thường, `\n` là **một** ký tự xuống dòng nên độ dài là 3. Trong raw string, `\` và `n` là hai ký tự bình thường nên độ dài là 4 và khi in ra thấy đúng `a\nb` trên một dòng.'''),
        dict(id="d25-q09", topic="file", type="concept",
             q="Điều nào sau đây **không** phải là lý do cần đóng tệp sau khi dùng (theo slide)?",
             options=["Đóng tệp thì nội dung tệp mới được mã hóa để bảo mật",
                      "Tệp có thể bị khóa khi đang mở",
                      "Dữ liệu ghi có thể còn nằm trong buffer, chưa ra đĩa",
                      "Tránh rò rỉ tài nguyên"],
             answer=0,
             explain=r'''Slide nêu ba lý do: tệp có thể bị khóa khi đang mở, dữ liệu ghi có thể còn trong buffer, và tránh rò rỉ tài nguyên. Đóng tệp không liên quan gì tới mã hóa.'''),
        dict(id="d25-q10", topic="file", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
with open("sv.csv", "w") as f:
    f.write("An,9\nBinh,7\nChi,8\n")

tong = 0
with open("sv.csv") as f:
    for line in f:
        row = line.rstrip().split(",")
        tong += int(row[1])
print(tong)
''',
             options=["24", "978", "3", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''Mỗi dòng được bỏ `\n` rồi tách theo dấu phẩy thành `[tên, điểm]`. Điểm là chuỗi nên phải `int(row[1])` trước khi cộng: 9 + 7 + 8 = 24. Nếu quên `int` thì `tong += row[1]` mới gây `TypeError`.'''),
        dict(id="d25-q11", topic="file", type="concept",
             q="Đường dẫn **tương đối** như `data/names.txt` được tính bắt đầu từ đâu?",
             options=["Từ thư mục làm việc hiện tại (current working directory)",
                      "Từ thư mục gốc của ổ đĩa",
                      "Từ thư mục cài đặt Python",
                      "Từ thư mục chứa tệp vừa được mở gần nhất"],
             answer=0,
             explain=r'''Đường dẫn tuyệt đối bắt đầu từ thư mục gốc; đường dẫn tương đối bắt đầu từ thư mục làm việc hiện tại, lấy được bằng `os.getcwd()` và đổi được bằng `os.chdir()`.'''),
        dict(id="d25-q12", topic="file", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
import os

with open("diem.txt", "w") as f:
    f.write("9")
print(os.path.exists("diem.txt"), os.path.exists("khac.txt"))
os.rename("diem.txt", "khac.txt")
print(os.path.exists("diem.txt"), os.path.exists("khac.txt"))
''',
             options=["True False\nFalse True", "True False\nTrue True",
                      "True True\nFalse True", "False False\nFalse True"],
             answer=0, verify="stdout",
             explain=r'''Mode `w` tạo tệp `diem.txt` nên lúc đầu chỉ tệp này tồn tại. `os.rename` **đổi tên** chứ không sao chép: sau đó `diem.txt` không còn, chỉ còn `khac.txt`.'''),
        dict(id="d25-q13", topic="file", type="concept",
             q="Trong gói `json`, thao tác nào chuyển dữ liệu JSON thành đối tượng `dict` của Python?",
             options=["`json.load`", "`json.dumps`", "`json.write`", "`json.split`"], answer=0,
             explain=r'''**load** đi theo chiều JSON → Python (dict). **dump/dumps** đi theo chiều ngược lại: đối tượng Python → JSON. Gói `json` không có `write` hay `split`.'''),
        dict(id="d25-q14", topic="file", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
import json

user = {"name": "Nam", "age": 18}
with open("user.json", "w") as f:
    json.dump(user, f)
with open("user.json") as f:
    data = json.load(f)
data["age"] += 1
print(type(data).__name__, data["age"])
''',
             options=["dict 19", "str 19", "dict 18", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''`json.dump` ghi dict ra tệp dạng JSON; `json.load` đọc lại thành **dict**, trong đó `age` vẫn là số nguyên 18 nên cộng 1 được 19.'''),
        dict(id="d25-q15", topic="file", type="concept",
             q="Ưu điểm chính của cách viết `with open(...) as f:` là gì?",
             options=["Tệp được tự động đóng khi ra khỏi khối `with`",
                      "Tệp được mở nhanh hơn so với gọi `open` trực tiếp",
                      "Không cần chỉ định mode khi ghi tệp",
                      "`write()` sẽ tự thêm ký tự xuống dòng"],
             answer=0,
             explain=r'''`with` là context manager: ra khỏi khối là tệp tự đóng, không cần gọi `close()`, nên code an toàn hơn. Nó không thay đổi mode hay cách hoạt động của `write`.'''),
        dict(id="d25-q16", topic="file", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
with open("n.txt", "w") as f:
    f.write(2026)
''',
             options=["Lỗi TypeError", "Tệp chứa chuỗi 2026", "Lỗi ValueError", "Tệp chứa 2026 kèm ký tự xuống dòng"],
             answer=0, verify="error:TypeError",
             explain=r'''`write()` chỉ ghi **chuỗi**. Truyền số nguyên vào gây `TypeError`. Sửa: `f.write(str(2026))` hoặc `f.write(f"{2026}\n")`.'''),
        dict(id="d25-q17", topic="file", type="concept",
             q="Hàm nào trả về **list tên** các tệp và thư mục nằm trong một thư mục?",
             options=["`os.listdir(path)`", "`os.getcwd()`", "`os.path.exists(path)`", "`os.chdir(path)`"],
             answer=0,
             explain=r'''`os.listdir(path)` liệt kê nội dung thư mục. `os.getcwd()` trả về thư mục làm việc hiện tại, `os.path.exists` kiểm tra sự tồn tại, `os.chdir` đổi thư mục làm việc.'''),
    ],
    exercises=[
        dict(id="d25-e01", topic="file", level=1, mode="function",
             title="Đếm số dòng code",
             recap=r'''
Mở tệp bằng `open(tên, mode)`, nhận về **file object**. Mode `"r"` để đọc; tệp không tồn tại thì
ném `FileNotFoundError`. Dùng `with open(...) as f:` thì tệp **tự đóng** khi ra khỏi khối.

File object là iterable: `for dong in f:` duyệt từng dòng, **mỗi dòng còn giữ ký tự `\n` ở cuối**
(trừ có thể dòng cuối cùng). Vì vậy một dòng "trống" đọc được là `"\n"` chứ không phải `""`;
`dong.strip()` bỏ `\n` cùng khoảng trắng ở hai đầu.
''',
             example=r'''
Đếm số dòng bắt đầu bằng ký tự `#` (dòng chú thích) trong một tệp:

```python
def dem_chu_thich(ten_tep):
    dem = 0
    with open(ten_tep, "r") as f:
        for dong in f:
            if dong.strip().startswith("#"):   # bỏ khoảng trắng đầu dòng trước khi xét
                dem += 1
    return dem
```

Với tệp gồm ba dòng `# a`, `x = 1`, `    # b`, hàm trả về `2`. Bài dưới đây đếm theo một điều
kiện khác nhưng dùng đúng khung đọc tệp này.
''',
             statement=r'''
Đây là bài "Lines of Code" cuối slide. Viết hàm `dem_dong_code(ten_tep)` trả về số dòng **không
trống** của tệp văn bản `ten_tep`. Dòng chỉ gồm khoảng trắng (dấu cách, tab) cũng tính là dòng trống.

Ví dụ: tệp `a.py` có nội dung

```text
x = 1

print(x)
```

thì `dem_dong_code("a.py")` trả về `2`.

Nếu tệp không tồn tại, cứ để `FileNotFoundError` lan truyền (không cần bắt).
''',
             starter=r'''
def dem_dong_code(ten_tep):
    """Trả về số dòng không trống trong tệp văn bản ten_tep.

    Tham số:
        ten_tep (str): đường dẫn tới tệp cần đếm.
    Trả về:
        int: số dòng có ít nhất một ký tự khác khoảng trắng.
    """
    # Viết code của bạn ở đây (nên dùng with)
    pass
''',
             solution=r'''
def dem_dong_code(ten_tep):
    """Trả về số dòng không trống trong tệp văn bản ten_tep."""
    dem = 0
    with open(ten_tep, "r") as f:
        for dong in f:
            if dong.strip() != "":      # strip bỏ cả \n lẫn khoảng trắng
                dem += 1
    return dem
''',
             hints=["Mở tệp bằng `with open(ten_tep, \"r\") as f:` rồi duyệt `for dong in f:`.",
                    "Một dòng trống đọc được là `\"\\n\"`, không phải chuỗi rỗng. Dùng `dong.strip()` để bỏ `\\n` và khoảng trắng.",
                    "Mẫu tích luỹ: tăng biến đếm khi `dong.strip() != \"\"`, cuối hàm `return` biến đếm."],
             tests=[dict(files={"a.py": "x = 1\ny = 2\nprint(x + y)\n"}, call='dem_dong_code("a.py")', expect="3",
                         label='dem_dong_code("a.py") với tệp có 3 dòng lệnh'),
                    dict(files={"b.py": "x = 1\n\n\ny = 2\n"}, call='dem_dong_code("b.py")', expect="2",
                         label='dem_dong_code("b.py") với tệp có 2 dòng lệnh và 2 dòng trống'),
                    dict(files={"c.py": ""}, call='dem_dong_code("c.py")', expect="0",
                         label='dem_dong_code("c.py") với tệp rỗng'),
                    dict(files={"d.py": "   \n\t\nprint('hi')"}, call='dem_dong_code("d.py")', expect="1",
                         label='dem_dong_code("d.py") với 2 dòng chỉ có khoảng trắng và 1 dòng lệnh'),
                    dict(files={"e.py": "a = 1\nb = 2\nc = 3\nd = 4\ne = 5"}, call='dem_dong_code("e.py")', expect="5",
                         label='dem_dong_code("e.py") với 5 dòng lệnh, dòng cuối không có ký tự xuống dòng'),
                    dict(call='dem_dong_code("khong_co.py")', raises="FileNotFoundError",
                         label='dem_dong_code("khong_co.py") khi tệp không tồn tại')]),
        dict(id="d25-e02", topic="file", level=2, mode="function",
             title="Ghi nhật ký \"I was here\"",
             recap=r'''
| Mode | Tệp chưa có | Tệp đã có |
|---|---|---|
| `"r"` | `FileNotFoundError` | đọc từ đầu |
| `"w"` | tạo mới | **xoá sạch** nội dung cũ rồi ghi |
| `"a"` | tạo mới | **giữ** nội dung cũ, ghi thêm vào cuối |

`f.write(s)` ghi chuỗi `s` và **không tự thêm** ký tự xuống dòng. `f.readlines()` trả về list các
dòng còn lại của tệp. Dữ liệu ghi có thể còn nằm trong bộ đệm cho tới khi tệp được đóng, nên hãy
đóng tệp (ra khỏi khối `with`) trước khi mở lại để đọc.
''',
             example=r'''
Ghi đè một tệp bằng danh sách tên, mỗi tên một dòng, rồi trả về số ký tự của tệp:

```python
def ghi_danh_sach(ten_tep, ds):
    with open(ten_tep, "w") as f:      # w: tệp cũ (nếu có) bị xoá
        for ten in ds:
            f.write(ten + "\n")        # tự thêm \n cho mỗi dòng
    with open(ten_tep, "r") as f:      # tệp đã đóng, giờ mở lại để đọc
        return len(f.read())

print(ghi_danh_sach("ds.txt", ["An", "Bo"]))   # 6  ("An\nBo\n")
```

Bài dưới đây cần **giữ** nội dung cũ, nên phải chọn mode khác `w`.
''',
             statement=r'''
Viết hàm `ghi_nhat_ky(ten_tep, noi_dung)`:

1. **ghi thêm** chuỗi `noi_dung` thành một dòng mới ở **cuối** tệp `ten_tep` (nhớ kết thúc dòng bằng
   `\n`); nếu tệp chưa tồn tại thì tạo mới;
2. trả về **tổng số dòng** của tệp sau khi ghi.

Ví dụ: tệp `nk.txt` đang có một dòng `dong 1`. Sau `ghi_nhat_ky("nk.txt", "I was here")` tệp có nội dung

```text
dong 1
I was here
```

và hàm trả về `2`.

Giả thiết: nếu tệp đã có nội dung thì nội dung đó kết thúc bằng ký tự xuống dòng.
''',
             starter=r'''
def ghi_nhat_ky(ten_tep, noi_dung):
    """Ghi thêm noi_dung thành một dòng ở cuối tệp, trả về số dòng của tệp sau khi ghi.

    Tham số:
        ten_tep (str): đường dẫn tệp nhật ký (được tạo mới nếu chưa có).
        noi_dung (str): nội dung một dòng, không chứa ký tự xuống dòng.
    Trả về:
        int: tổng số dòng của tệp sau khi ghi.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def ghi_nhat_ky(ten_tep, noi_dung):
    """Ghi thêm noi_dung thành một dòng ở cuối tệp, trả về số dòng của tệp sau khi ghi."""
    with open(ten_tep, "a") as f:       # mode a: ghi thêm, tự tạo tệp nếu chưa có
        f.write(noi_dung + "\n")        # write không tự xuống dòng
    # Ra khỏi with thứ nhất thì tệp đã đóng, dữ liệu chắc chắn đã ra đĩa.
    with open(ten_tep, "r") as f:
        return len(f.readlines())
''',
             hints=["Mode nào vừa tạo tệp nếu chưa có, vừa giữ nội dung cũ? Đó là `a`.",
                    "`write()` không tự thêm `\\n`: ghi `noi_dung + \"\\n\"`.",
                    "Đóng tệp (ra khỏi khối `with`) rồi mới mở lại bằng mode `r` để đếm: `len(f.readlines())`."],
             tests=[dict(files={"nk1.txt": "dong 1\n"}, call='ghi_nhat_ky("nk1.txt", "I was here")', expect="2",
                         label='ghi_nhat_ky("nk1.txt", "I was here") khi tệp đang có 1 dòng'),
                    dict(files={"nk2.txt": "dong 1\n"}, call='ghi_nhat_ky("nk2.txt", "I was here")',
                         after='open("nk2.txt").read()', expect="'dong 1\\nI was here\\n'",
                         label='Nội dung tệp sau ghi_nhat_ky("nk2.txt", "I was here") (tệp đang có: dong 1)'),
                    dict(call='ghi_nhat_ky("moi1.txt", "xin chao")', expect="1",
                         label='ghi_nhat_ky("moi1.txt", "xin chao") khi tệp chưa tồn tại'),
                    dict(call='ghi_nhat_ky("moi2.txt", "xin chao")',
                         after='open("moi2.txt").read()', expect="'xin chao\\n'",
                         label='Nội dung tệp mới sau ghi_nhat_ky("moi2.txt", "xin chao")'),
                    dict(setup='ghi_nhat_ky("hai.txt", "a")', call='ghi_nhat_ky("hai.txt", "b")', expect="2"),
                    dict(setup='ghi_nhat_ky("ba.txt", "a")\nghi_nhat_ky("ba.txt", "b")',
                         call='ghi_nhat_ky("ba.txt", "c")',
                         after='open("ba.txt").read()', expect="'a\\nb\\nc\\n'")]),
        dict(id="d25-e03", topic="file", level=3, mode="function",
             title="Danh sách sinh viên theo khoa từ tệp CSV",
             recap=r'''
**CSV** (Comma Separated Values) biểu diễn bảng bằng văn bản: mỗi dòng là một bản ghi, các cột
cách nhau bằng dấu phẩy. Cách đọc trong slide: với mỗi dòng, `dong.rstrip().split(",")` cho ra
list các cột.

Khi cần **gom nhóm** theo một cột, dùng dict làm bộ tích luỹ: key là giá trị của cột nhóm, value là
list các bản ghi thuộc nhóm đó. Gặp key lần đầu thì tạo list rỗng trước khi `append`.
''',
             example=r'''
Tệp `diem.csv` có các dòng dạng `tên,điểm`. Tính tổng điểm theo từng tên (một người có thể xuất hiện
nhiều lần):

```python
def tong_theo_ten(ten_tep):
    tong = {}
    with open(ten_tep, "r") as f:
        for dong in f:
            row = dong.rstrip().split(",")
            ten, diem = row[0], int(row[1])
            tong[ten] = tong.get(ten, 0) + diem    # dict làm bộ tích luỹ
    return tong
```

Với ba dòng `An,5` / `Binh,7` / `An,3`, kết quả là `{'An': 8, 'Binh': 7}`. Bài dưới đây gom **list
tên** thay vì cộng điểm, và phải xử lý thêm dòng trống, khoảng trắng thừa.
''',
             statement=r'''
Tệp CSV chứa danh sách sinh viên, mỗi dòng có dạng `tên,khoa`:

```text
An,CNTT
Binh,DTVT
Chi,CNTT
```

Viết hàm `sinh_vien_theo_khoa(ten_tep)` đọc tệp và trả về một **dict** ánh xạ tên khoa sang **list
tên sinh viên** của khoa đó, theo đúng thứ tự xuất hiện trong tệp. Với tệp trên, kết quả là

```python
{'CNTT': ['An', 'Chi'], 'DTVT': ['Binh']}
```

Yêu cầu thêm:

- bỏ qua các dòng trống;
- bỏ khoảng trắng thừa quanh tên và quanh khoa (dòng ` Dung , CNTT ` cho tên `Dung`, khoa `CNTT`);
- tệp rỗng thì trả về dict rỗng.
''',
             starter=r'''
def sinh_vien_theo_khoa(ten_tep):
    """Đọc tệp CSV dạng "tên,khoa" và gom tên sinh viên theo khoa.

    Tham số:
        ten_tep (str): đường dẫn tệp CSV.
    Trả về:
        dict: tên khoa -> list tên sinh viên theo thứ tự xuất hiện.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def sinh_vien_theo_khoa(ten_tep):
    """Đọc tệp CSV dạng "tên,khoa" và gom tên sinh viên theo khoa."""
    ket_qua = {}
    with open(ten_tep, "r") as f:
        for dong in f:
            dong = dong.strip()
            if dong != "":                      # bỏ qua dòng trống
                row = dong.split(",")
                ten = row[0].strip()
                khoa = row[1].strip()
                if khoa not in ket_qua:         # khoa mới: tạo list rỗng trước
                    ket_qua[khoa] = []
                ket_qua[khoa].append(ten)
    return ket_qua
''',
             hints=["Đọc từng dòng trong khối `with`, `strip()` rồi `split(\",\")` như ví dụ CSV trong slide.",
                    "Dict đóng vai trò bộ tích luỹ: key là tên khoa, value là list tên. Gặp khoa lần đầu thì gán `ket_qua[khoa] = []`.",
                    "Sau khi chắc chắn key đã có, `ket_qua[khoa].append(ten)`. Nhớ `strip()` riêng từng phần sau khi tách."],
             tests=[dict(files={"sv1.csv": "An,CNTT\nBinh,DTVT\nChi,CNTT\n"},
                         call='sinh_vien_theo_khoa("sv1.csv")', expect="{'CNTT': ['An', 'Chi'], 'DTVT': ['Binh']}",
                         label='sinh_vien_theo_khoa("sv1.csv") với 3 dòng: An,CNTT / Binh,DTVT / Chi,CNTT'),
                    dict(files={"sv2.csv": "An,CNTT\n\nBinh,DTVT\n\n"},
                         call='sinh_vien_theo_khoa("sv2.csv")', expect="{'CNTT': ['An'], 'DTVT': ['Binh']}",
                         label='sinh_vien_theo_khoa("sv2.csv") với tệp có xen dòng trống'),
                    dict(files={"sv3.csv": ""}, call='sinh_vien_theo_khoa("sv3.csv")', expect="{}",
                         label='sinh_vien_theo_khoa("sv3.csv") với tệp rỗng'),
                    dict(files={"sv4.csv": "Dung,CHKT"}, call='sinh_vien_theo_khoa("sv4.csv")',
                         expect="{'CHKT': ['Dung']}",
                         label='sinh_vien_theo_khoa("sv4.csv") với một dòng không có ký tự xuống dòng ở cuối'),
                    dict(files={"sv5.csv": " Dung , CNTT \nEm,CNTT\n"}, call='sinh_vien_theo_khoa("sv5.csv")',
                         expect="{'CNTT': ['Dung', 'Em']}",
                         label='sinh_vien_theo_khoa("sv5.csv") với khoảng trắng thừa quanh tên và khoa'),
                    dict(files={"sv6.csv": "A,X\nB,Y\nC,X\nD,Z\nE,Y\nF,X\n"},
                         call='sinh_vien_theo_khoa("sv6.csv")',
                         expect="{'X': ['A', 'C', 'F'], 'Y': ['B', 'E'], 'Z': ['D']}",
                         label='sinh_vien_theo_khoa("sv6.csv") với 6 sinh viên thuộc 3 khoa X, Y, Z')]),
    ],
)
