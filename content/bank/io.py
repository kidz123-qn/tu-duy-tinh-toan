from genlib import run, options

BANK = dict(
    topic="io",
    recap=r'''
**Nhập dữ liệu.** `input()` đọc **một dòng** người dùng gõ và luôn trả về **chuỗi** (`str`), kể cả khi
người dùng gõ số. Muốn tính toán phải ép kiểu: `int(input())`, `float(input())`. Lời nhắc trong
`input("...")` cũng được in ra màn hình.

**Nhiều giá trị trên một dòng.** `s.split()` tách theo khoảng trắng (tự bỏ khoảng trắng thừa) và trả
về **list các chuỗi**; `s.split(",")` tách theo dấu phẩy. Hay dùng:

```python
a, b = input().split()                       # hai chuỗi
so = [int(x) for x in input().split()]       # list các số nguyên
```

**In dữ liệu.** `print(a, b, c)` in các giá trị cách nhau bởi `sep` (mặc định một dấu cách) và kết
thúc bằng `end` (mặc định xuống dòng `"\n"`).

| Cách viết | Kết quả |
|---|---|
| `print("A", "B", sep="-")` | `A-B` |
| `print("A", end="")` rồi `print("B")` | `AB` |
| `"{} có {} tín chỉ".format(mon, tc)` | chèn theo thứ tự các `{}` |
| `f"{x:.2f}"` | `x` với đúng 2 chữ số thập phân |
| `f"{ten:<8}"`, `f"{ten:>8}"` | căn trái / căn phải trong 8 ô |

**Chuỗi.** Chỉ số bắt đầu từ `0`; chỉ số âm đếm từ cuối (`s[-1]` là ký tự cuối). Cắt lát
`s[a:b]` lấy từ vị trí `a` đến `b - 1`; `s[a:b:c]` lấy cách `c` bước; `s[::-1]` đảo chuỗi. Truy cập
chỉ số vượt quá độ dài gây `IndexError`, nhưng cắt lát vượt quá thì không lỗi.

Chuỗi **bất biến**: `s[0] = "H"` gây `TypeError`; các phương thức trả về **chuỗi mới**:
`strip()`, `upper()`, `lower()`, `replace(a, b)`, `split()`, `"-".join(ds)`, `find(t)` (vị trí đầu
tiên hoặc `-1`), `count(t)`, `isdigit()`, `isalpha()`. `len(s)` đếm cả khoảng trắng; `"\n"` và
`"\t"` là **một** ký tự.

**Bẫy hay gặp:** quên ép kiểu (`"5" * 2` là `"55"`), cộng chuỗi với số (`TypeError`), in lời nhắc
trong `input("...")` khi đề yêu cầu chỉ in kết quả.
''',
    examples=[
        dict(title="Đọc và ép kiểu nhiều giá trị", md=r'''
**Đề:** người dùng nhập `3 4.5`. Đoạn code `a, b = input().split()` rồi `print(a * 2, float(b) * 2)` in ra gì?

**Cách làm:** theo dõi kiểu của từng biến.

| Bước | Biến | Giá trị | Kiểu |
|---|---|---|---|
| `input()` | | `"3 4.5"` | `str` |
| `.split()` | | `["3", "4.5"]` | `list` các `str` |
| gán | `a`, `b` | `"3"`, `"4.5"` | `str`, `str` |
| `a * 2` | | `"33"` | lặp chuỗi |
| `float(b) * 2` | | `9.0` | `float` |

**Đáp án:** `33 9.0`. Chỉ biến nào được ép kiểu mới tham gia phép tính số.
'''),
        dict(title="Cắt lát chuỗi từng bước", md=r'''
**Đề:** với `s = "TuDuyTinh"`, `print(s[2:5], s[-4:], s[::3])` in ra gì?

**Cách làm:** viết chỉ số dưới từng ký tự trước khi cắt.

```text
T  u  D  u  y  T  i  n  h
0  1  2  3  4  5  6  7  8
```

1. `s[2:5]` lấy vị trí 2, 3, 4 (không gồm 5): `Duy`
2. `s[-4:]` lấy 4 ký tự cuối: `Tinh`
3. `s[::3]` lấy vị trí 0, 3, 6: `T`, `u`, `i` thành `Tui`

**Đáp án:** `Duy Tinh Tui`. Lỗi hay gặp là lấy cả vị trí `b` khi cắt `s[a:b]`.
'''),
        dict(title="Định dạng kết quả bằng f-string", md=r'''
**Đề:** với `ten = "Bút"`, `gia = 3.456`, `sl = 12`, lệnh
`print(f"{ten:<5}|{sl:>4}|{gia * sl:.2f}")` in ra gì?

**Cách làm:** xử lý từng ô `{...}` một.

1. `{ten:<5}`: `"Bút"` căn trái trong 5 ô, thêm 2 dấu cách bên phải: `Bút  `
2. `{sl:>4}`: `12` căn phải trong 4 ô, thêm 2 dấu cách bên trái: `  12`
3. `{gia * sl:.2f}`: tính `3.456 * 12 = 41.472` trước, rồi làm tròn 2 chữ số: `41.47`

**Đáp án:** `Bút  |  12|41.47`. Biểu thức trong `{ }` được tính trước, định dạng sau dấu `:` áp
dụng lên kết quả.
'''),
    ],
    questions=[
        # ---- Mức 1: cơ bản ----
        dict(id="bk-io-001", topic="io", type="concept", level=1,
             q="Hàm dựng sẵn nào dùng để **nhận dữ liệu** người dùng gõ từ bàn phím?",
             options=["`input()`", "`print()`", "`read()`", "`scan()`"], answer=0,
             explain=r'''`input()` đọc một dòng người dùng gõ và trả về chuỗi. `print()` dùng để **xuất** dữ liệu; Python không có hàm dựng sẵn `read()` hay `scan()` cho bàn phím.'''),
        dict(id="bk-io-002", topic="io", type="concept", level=1,
             q="Trong Python, một chuỗi (`str`) được viết bằng cách nào?",
             options=["Đặt trong cặp nháy đơn hoặc cặp nháy kép, ví dụ `'Hello'` hay `\"Hello\"`",
                      "Chỉ được đặt trong cặp nháy kép `\"...\"`",
                      "Chỉ được đặt trong cặp nháy đơn `'...'`",
                      "Đặt trong cặp ngoặc nhọn `{...}`"], answer=0,
             explain=r'''Hai cách viết tương đương. Dùng nháy kép tiện khi chuỗi chứa dấu nháy đơn, như ví dụ của slide `"It's a good day"`. Ngoặc nhọn dùng cho set và dict.'''),
        dict(id="bk-io-003", topic="io", type="concept", level=1,
             q="Ký tự **đầu tiên** của chuỗi `s` có chỉ số (index) là bao nhiêu?",
             options=["0", "1", "-1", "`len(s)`"], answer=0,
             check=r'''
s = "UET"
if s[0] == "U":
    print("0")
''',
             explain=r'''Chỉ số trong Python bắt đầu từ `0`. Chỉ số `-1` là ký tự **cuối**; `len(s)` là vị trí ngay sau ký tự cuối nên truy cập `s[len(s)]` gây `IndexError`.'''),
        dict(id="bk-io-004", topic="io", type="concept", level=1,
             q="Với một chuỗi `s` không rỗng, `s[-1]` là gì?",
             options=["Ký tự cuối cùng của `s`", "Ký tự đầu tiên của `s`",
                      "Lỗi `IndexError` vì chỉ số không được âm", "Chuỗi `s` viết theo thứ tự ngược lại"], answer=0,
             check=r'''
s = "Python"
if s[-1] == "n":
    print("Ký tự cuối cùng của `s`")
''',
             explain=r'''Chỉ số âm đếm từ cuối: `-1` là ký tự cuối, `-2` là ký tự kế cuối. Đảo chuỗi phải dùng `s[::-1]`.'''),
        dict(id="bk-io-005", topic="io", type="concept", level=1,
             q="`len(s)` trả về gì khi `s` là một chuỗi?",
             options=["Số ký tự của chuỗi, tính cả dấu cách và dấu câu",
                      "Số từ trong chuỗi",
                      "Chỉ số của ký tự cuối cùng",
                      "Số chữ cái, không tính dấu cách"], answer=0,
             check=r'''
if len("Xin chao!") == 9:
    print("Số ký tự của chuỗi, tính cả dấu cách và dấu câu")
''',
             explain=r'''`len("Xin chao!")` là `9`: 7 chữ cái, 1 dấu cách, 1 dấu chấm than. Chỉ số của ký tự cuối là `len(s) - 1`; muốn đếm số từ thì dùng `len(s.split())`.'''),
        dict(id="bk-io-006", topic="io", type="concept", level=1,
             q="Tham số `sep` của `print()` dùng để làm gì?",
             options=["Quy định chuỗi được chèn **giữa** các giá trị được in",
                      "Quy định chuỗi được in ở **cuối** dòng",
                      "Quy định số chữ số thập phân khi in số thực",
                      "Tách dữ liệu người dùng nhập thành nhiều phần"], answer=0,
             explain=r'''`print("A", "B", sep="-")` in `A-B`. Chuỗi in ở cuối là tham số `end`; tách dữ liệu nhập là việc của `split()`.'''),
        dict(id="bk-io-007", topic="io", type="concept", level=1,
             q="Nếu không ghi gì, tham số `end` của `print()` có giá trị mặc định là gì?",
             options=["Ký tự xuống dòng `\"\\n\"`", "Một dấu cách `\" \"`", "Chuỗi rỗng `\"\"`", "Dấu chấm phẩy `\";\"`"],
             answer=0,
             explain=r'''Vì `end` mặc định là `"\n"` nên mỗi lệnh `print` kết thúc bằng việc xuống dòng. Dấu cách là giá trị mặc định của `sep`, không phải `end`.'''),
        dict(id="bk-io-008", topic="io", type="concept", level=1,
             q="Slide nói chuỗi là kiểu **bất biến** (immutable). Điều đó có nghĩa là gì?",
             options=["Không sửa được từng ký tự của chuỗi đã tạo; các phương thức như `upper()` trả về chuỗi mới",
                      "Không thể gán một chuỗi khác cho cùng một biến",
                      "Độ dài tối đa của chuỗi được cố định từ khi tạo",
                      "Không thể dùng chuỗi trong vòng lặp `for`"], answer=0,
             explain=r'''`s[0] = "H"` gây `TypeError`. Nhưng gán lại cả biến, `s = "Hello"`, thì vẫn được: lệnh đó gắn tên `s` với một chuỗi khác, chứ không sửa chuỗi cũ.'''),
        dict(id="bk-io-009", topic="io", type="concept", level=1,
             q="Phương thức nào bỏ các khoảng trắng ở **đầu và cuối** chuỗi?",
             options=["`strip()`", "`split()`", "`replace()`", "`lower()`"], answer=0,
             check=r'''
if "  An  ".strip() == "An":
    print("`strip()`")
''',
             explain=r'''`"  An  ".strip()` là `"An"`. `split()` tách chuỗi thành list các từ; `replace()` thay một chuỗi con bằng chuỗi khác; `lower()` chuyển chữ thường.'''),
        dict(id="bk-io-010", topic="io", type="concept", level=1,
             q="Trong f-string `f\"Tổng: {a + b}\"`, phần nằm trong cặp `{ }` được xử lý thế nào?",
             options=["Là một biểu thức: được tính ra giá trị rồi chèn vào chuỗi",
                      "Phải là tên một biến, không được chứa phép tính",
                      "Được in ra nguyên văn, kể cả hai dấu ngoặc nhọn",
                      "Là chú thích, Python bỏ qua khi chạy"], answer=0,
             check=r'''
a, b = 3, 4
if f"Tổng: {a + b}" == "Tổng: 7":
    print("Là một biểu thức: được tính ra giá trị rồi chèn vào chuỗi")
''',
             explain=r'''Với `a = 3`, `b = 4` thì `f"Tổng: {a + b}"` là `"Tổng: 7"`. Chỉ khi **thiếu chữ `f`** ở đầu thì `{a + b}` mới bị in nguyên văn.'''),
        dict(id="bk-io-011", topic="io", type="concept", level=1,
             q="Người dùng gõ một số. Vì sao phải viết `int(input())` thay vì chỉ `input()` trước khi tính toán?",
             options=["Vì `input()` luôn trả về chuỗi, cần ép sang số mới tính toán được",
                      "Vì `input()` trả về số thực, cần đổi sang số nguyên",
                      "Vì không có `int(...)` thì chương trình không dừng lại chờ người dùng gõ",
                      "Vì `int(...)` giúp in kết quả ra màn hình"], answer=0,
             explain=r'''Gõ `5` thì `input()` trả về chuỗi `"5"`; khi đó `"5" * 2` là `"55"` chứ không phải `10`. `input()` vẫn dừng chờ người dùng dù có ép kiểu hay không.'''),
        dict(id="bk-io-012", topic="io", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
print("Hà", "Nội")
''',
             options=["Hà Nội", "HàNội", "Hà,Nội", "('Hà', 'Nội')"], answer=0, verify="stdout",
             explain=r'''`print` nhận nhiều giá trị thì in chúng cách nhau bởi `sep`, mặc định là một dấu cách.'''),
        dict(id="bk-io-013", topic="io", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "UET-VNU"
print(len(s), s[3])
''',
             options=["7 -", "6 -", "7 T", "7 V"], answer=0, verify="stdout",
             explain=r'''Chuỗi có 7 ký tự (dấu `-` cũng là một ký tự). Chỉ số bắt đầu từ 0 nên `s[3]` là ký tự thứ tư: `-`.'''),
        dict(id="bk-io-014", topic="io", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
print("ab" + "cd" * 2)
''',
             options=["abcdcd", "abcdabcd", "abcd2", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''`*` ưu tiên hơn `+`: `"cd" * 2` là `"cdcd"` trước, rồi mới nối với `"ab"`. Ra `abcdabcd` là do nối trước rồi mới lặp.'''),
        dict(id="bk-io-015", topic="io", type="output", level=1,
             q="Người dùng nhập `An` rồi nhấn Enter. Đoạn code sau in ra gì?",
             code=r'''
ten = input()
print("Chào " + ten + "!")
''',
             stdin="An\n",
             options=["Chào An!", "Chào ten!", "Chào  An !", "Chào An"], answer=0, verify="stdout",
             explain=r'''`ten` giữ chuỗi `"An"`. Toán tử `+` nối chuỗi **không** chèn dấu cách, nên khoảng trắng chỉ có ở chỗ đã viết sẵn trong `"Chào "`.'''),
        dict(id="bk-io-016", topic="io", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "Python"
print(s.upper(), s.lower(), s)
''',
             options=["PYTHON python Python", "PYTHON python python", "PYTHON PYTHON PYTHON", "Python python Python"],
             answer=0, verify="stdout",
             explain=r'''`upper()` và `lower()` trả về **chuỗi mới**; chuỗi gốc `s` không đổi vì chuỗi bất biến. Ra `python` ở cuối là do tưởng `lower()` đã sửa luôn `s`.'''),
        dict(id="bk-io-017", topic="io", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(10, 20, 30, sep="")
''',
             options=["102030", "10 20 30", "10,20,30", "60"], answer=0, verify="stdout",
             explain=r'''`sep=""` nghĩa là không chèn gì giữa các giá trị, nên ba số dính liền nhau. `print` không cộng các số lại.'''),

        # ---- Mức 2: vận dụng ----
        dict(id="bk-io-018", topic="io", type="concept", level=2,
             q="Người dùng gõ `3 5 7` trên một dòng. Lệnh nào tạo ra **list ba số nguyên** `[3, 5, 7]`?",
             options=["`[int(x) for x in input().split()]`", "`int(input())`",
                      "`input().split()`", "`int(input().split())`"], answer=0,
             check=r'''
import io, sys
sys.stdin = io.StringIO("3 5 7\n")
if [int(x) for x in input().split()] == [3, 5, 7]:
    print("`[int(x) for x in input().split()]`")
''',
             explain=r'''`input().split()` cho `["3", "5", "7"]`: vẫn là chuỗi. Phải ép từng phần tử bằng `int(x)`. `int(input())` gây `ValueError` vì `"3 5 7"` không phải một số; `int(...)` cũng không nhận được list.'''),
        dict(id="bk-io-019", topic="io", type="concept", level=2,
             q="Phát biểu nào **sai** về phương thức `split()` của chuỗi?",
             options=["`s.split()` trả về một chuỗi mới đã bỏ hết khoảng trắng",
                      "`s.split()` trả về một list các chuỗi con",
                      "`s.split(\",\")` tách chuỗi tại các dấu phẩy",
                      "`s.split()` không đối số tự bỏ qua các khoảng trắng thừa giữa các từ"], answer=0,
             check=r'''
s = "  a  b c "
if s.split() == ["a", "b", "c"] and "x,y".split(",") == ["x", "y"] and type(s.split()) is list:
    print("`s.split()` trả về một chuỗi mới đã bỏ hết khoảng trắng")
''',
             explain=r'''`split()` luôn trả về **list**, ví dụ `"  a  b c ".split()` là `["a", "b", "c"]`. Ghép các phần lại thành một chuỗi là việc của `join`.'''),
        dict(id="bk-io-020", topic="io", type="concept", level=2,
             q="Trong lệnh `\"{} - {}\".format(a, b)`, các giá trị được chèn vào theo quy tắc nào?",
             options=["Theo thứ tự: cặp `{}` thứ nhất nhận `a`, cặp `{}` thứ hai nhận `b`",
                      "Theo tên biến: `{}` nào cũng nhận biến tên gần nhất",
                      "Giá trị lớn hơn được chèn vào cặp `{}` đứng trước",
                      "Cả hai cặp `{}` đều nhận giá trị của `a`"], answer=0,
             check=r'''
if "{} - {}".format(1, 2) == "1 - 2":
    print("Theo thứ tự: cặp `{}` thứ nhất nhận `a`, cặp `{}` thứ hai nhận `b`")
''',
             explain=r'''Slide: "thứ tự chèn theo vị trí của dấu `{}`". Với f-string thì khác: biểu thức được viết thẳng vào trong `{}`.'''),
        dict(id="bk-io-021", topic="io", type="concept", level=2,
             q="`f\"{x:.2f}\"` và `round(x, 2)` khác nhau ở điểm nào?",
             options=["`f\"{x:.2f}\"` cho một chuỗi luôn có đúng 2 chữ số thập phân; `round(x, 2)` cho một số, có thể ít chữ số hơn",
                      "Không khác gì nhau, chỉ là hai cách viết",
                      "`f\"{x:.2f}\"` cắt bỏ chữ số thừa, còn `round` mới làm tròn",
                      "`round(x, 2)` trả về chuỗi, còn f-string trả về số"], answer=0,
             check=r'''
x = 3.5
if f"{x:.2f}" == "3.50" and round(x, 2) == 3.5 and str(round(x, 2)) == "3.5":
    print("`f\"{x:.2f}\"` cho một chuỗi luôn có đúng 2 chữ số thập phân; `round(x, 2)` cho một số, có thể ít chữ số hơn")
''',
             explain=r'''Với `x = 3.5`: `f"{x:.2f}"` là chuỗi `"3.50"`, còn `round(x, 2)` là số `3.5` nên in ra `3.5`. Cả hai đều **làm tròn**, không cắt bỏ.'''),
        dict(id="bk-io-022", topic="io", type="concept", level=2,
             q="Cắt lát `s[a:b]` lấy những ký tự nào của chuỗi `s`?",
             options=["Từ vị trí `a` đến vị trí `b - 1` (không gồm `b`)", "Từ vị trí `a` đến vị trí `b`, gồm cả `b`",
                      "Từ vị trí `a + 1` đến vị trí `b`", "`b` ký tự bắt đầu từ vị trí `a`"], answer=0,
             check=r'''
if "Python"[1:4] == "yth":
    print("Từ vị trí `a` đến vị trí `b - 1` (không gồm `b`)")
''',
             explain=r'''`"Python"[1:4]` là `"yth"`: vị trí 1, 2, 3. Độ dài kết quả là `b - a` (khi không vượt quá chuỗi), không phải `b`.'''),
        dict(id="bk-io-023", topic="io", type="concept", level=2,
             q="Chuỗi `\"A\\nB\"` (viết trong code) gồm bao nhiêu ký tự, và in ra trông thế nào?",
             options=["3 ký tự; in ra `A` và `B` trên hai dòng", "4 ký tự; in ra `A\\nB` trên một dòng",
                      "2 ký tự; in ra `AB`", "3 ký tự; in ra `A B` trên một dòng"], answer=0,
             check=r'''
if len("A\nB") == 3:
    print("3 ký tự; in ra `A` và `B` trên hai dòng")
''',
             explain=r'''`\n` là ký tự xuống dòng: viết bằng hai ký hiệu nhưng chỉ là **một** ký tự. Muốn giữ nguyên dấu `\`, dùng raw string `r"A\nB"` (4 ký tự).'''),
        dict(id="bk-io-024", topic="io", type="concept", level=2,
             q="`s.find(t)` và `t in s` khác nhau thế nào?",
             options=["`find` trả về vị trí đầu tiên của `t` (hoặc `-1`), còn `in` chỉ trả về `True`/`False`",
                      "Hai cách cho kết quả giống hệt nhau",
                      "`find` trả về `True`/`False`, còn `in` trả về vị trí",
                      "`find` báo lỗi khi không tìm thấy, còn `in` trả về `-1`"], answer=0,
             check=r'''
s = "banana"
if s.find("n") == 2 and ("n" in s) is True and s.find("x") == -1:
    print("`find` trả về vị trí đầu tiên của `t` (hoặc `-1`), còn `in` chỉ trả về `True`/`False`")
''',
             explain=r'''Với `s = "banana"`: `s.find("n")` là `2`, còn `"n" in s` là `True`. Khi không có, `find` trả về `-1` chứ không báo lỗi.'''),
        dict(id="bk-io-025", topic="io", type="concept", level=2,
             q="Vì sao `print(\"Tổng: \" + 5)` báo lỗi, còn `print(\"Tổng:\", 5)` thì chạy được?",
             options=["`+` chỉ nối được hai chuỗi; còn `print` nhận nhiều đối số và tự đổi từng giá trị thành chữ",
                      "Vì số 5 phải viết trong ngoặc kép mới in được",
                      "Vì dấu phẩy tự động ép mọi giá trị sang kiểu `int`",
                      "Vì `print` chỉ nhận đúng một đối số"], answer=0,
             explain=r'''`"Tổng: " + 5` gây `TypeError` trước khi `print` kịp chạy. Còn `print("Tổng:", 5)` in `Tổng: 5`, cách nhau một dấu cách theo `sep`. Cách khác: `"Tổng: " + str(5)` hoặc `f"Tổng: {5}"`.'''),
        dict(id="bk-io-026", topic="io", type="output", level=2,
             q="Người dùng nhập `4` rồi `2.5` (hai dòng). Đoạn code sau in ra gì?",
             code=r'''
n = int(input())
g = float(input())
print(n * g, type(n * g).__name__)
''',
             stdin="4\n2.5\n",
             options=["10.0 float", "10 int", "2.52.52.52.5 str", "10.0 int"], answer=0, verify="stdout",
             explain=r'''Cả hai đã được ép sang số, nên `4 * 2.5` là phép nhân số. Có một toán hạng `float` nên kết quả `10.0` có kiểu `float`.'''),
        dict(id="bk-io-027", topic="io", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "Lap trinh"
print(s[2:6], s[:3], s[4:])
''',
             options=["p tr Lap trinh", "p tri Lap trinh", "ap t Lap  trinh", "p tr La trinh"], answer=0, verify="stdout",
             explain=r'''Chỉ số: `L0 a1 p2 ␣3 t4 r5 i6 n7 h8`. `s[2:6]` là vị trí 2–5: `p tr`; `s[:3]` là `Lap`; `s[4:]` là `trinh`. Dấu cách cũng chiếm một vị trí.'''),
        dict(id="bk-io-028", topic="io", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
print("A", "B", end="-")
print("C", "D", sep="+")
''',
             options=["A B-C+D", "A-B\nC+D", "A B-\nC+D", "A+B-C+D"], answer=0, verify="stdout",
             explain=r'''Lệnh thứ nhất in `A B` (sep mặc định là dấu cách) rồi kết thúc bằng `-` thay cho xuống dòng. Lệnh thứ hai in tiếp trên cùng dòng: `C+D`.'''),
        dict(id="bk-io-029", topic="io", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 7
y = 2
print(f"{x}/{y} = {x / y:.1f}", "{} dư {}".format(x // y, x % y))
''',
             options=["7/2 = 3.5 3 dư 1", "7/2 = 3.5 1 dư 3", "x/y = 3.5 3 dư 1", "7/2 = 3 3 dư 1"], answer=0,
             verify="stdout",
             explain=r'''f-string thay `{x}`, `{y}` bằng giá trị và tính `7 / 2` = `3.5`. `.format` chèn `7 // 2` = `3` vào `{}` thứ nhất và `7 % 2` = `1` vào `{}` thứ hai.'''),
        dict(id="bk-io-030", topic="io", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
ma = "ma-sv-2025"
phan = ma.split("-")
print(phan, len(phan))
''',
             options=["['ma', 'sv', '2025'] 3", "['ma-sv-2025'] 1", "ma sv 2025 3", "['ma', '-', 'sv', '-', '2025'] 5"],
             answer=0, verify="stdout",
             explain=r'''`split("-")` tách tại mỗi dấu `-` và **bỏ** dấu `-` đi, cho list ba chuỗi. `print` một list thì in cả ngoặc vuông và dấu nháy.'''),
        dict(id="bk-io-031", topic="io", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "abcdef"
print(s[1:5:2], s[::-1][:2])
''',
             options=["bd fe", "bce fe", "bd ab", "ace fe"], answer=0, verify="stdout",
             explain=r'''`s[1:5:2]` lấy vị trí 1, 3 (bước 2, dừng trước 5): `bd`. `s[::-1]` là `fedcba`, lấy 2 ký tự đầu: `fe`.'''),
        dict(id="bk-io-032", topic="io", type="output", level=2,
             q="Người dùng gõ `  7  ` (có dấu cách ở hai đầu) rồi nhấn Enter. Đoạn code sau in ra gì?",
             code=r'''
n = int(input())
print(n * 2)
''',
             stdin="  7  \n",
             options=["14", "Lỗi ValueError", "77", "  7    7  "], answer=0, verify="stdout",
             explain=r'''`int()` chấp nhận khoảng trắng ở **hai đầu** chuỗi, nên `int("  7  ")` là `7`. Nó chỉ báo `ValueError` khi phần còn lại không phải số nguyên, ví dụ `"7 8"` hay `"2.5"`.'''),
        dict(id="bk-io-033", topic="io", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "Python"
t = s.replace("P", "J")
print(s, t)
''',
             options=["Python Jython", "Jython Jython", "Python Python", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''`replace` trả về chuỗi **mới** gán cho `t`; `s` giữ nguyên vì chuỗi bất biến. Không có lỗi vì ta không sửa trực tiếp ký tự nào của `s`.'''),
        dict(id="bk-io-034", topic="io", type="bug", level=2,
             q="Người dùng nhập `5`. Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
n = input()
print(n + 1)
''',
             stdin="5\n",
             options=["Lỗi TypeError", "In ra: 6", "In ra: 51", "Lỗi ValueError"], answer=0, verify="error:TypeError",
             explain=r'''`n` là chuỗi `"5"`, cộng với số `1` gây `TypeError`. Sửa: `n = int(input())`. Muốn ra `51` thì phải viết `n + "1"`.'''),
        dict(id="bk-io-035", topic="io", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
s = "abc"
print(s[3])
''',
             options=["Lỗi IndexError", "In ra: c", "In ra một dòng trống", "Lỗi KeyError"], answer=0,
             verify="error:IndexError",
             explain=r'''Chuỗi có 3 ký tự ở vị trí 0, 1, 2. Vị trí 3 không tồn tại nên truy cập trực tiếp gây `IndexError`. Ký tự cuối là `s[2]` hoặc `s[-1]`.'''),

        # ---- Mức 3: nâng cao ----
        dict(id="bk-io-036", topic="io", type="concept", level=3,
             q="Với chuỗi `s = \"abc\"`, phát biểu nào **sai**?",
             options=["`s[2:100]` gây `IndexError` vì chuỗi ngắn hơn 100 ký tự",
                      "`s[-3:]` cho `\"abc\"`",
                      "`s[::-1]` cho `\"cba\"`",
                      "`s[:]` cho một chuỗi có nội dung giống hệt `s`"], answer=0,
             check=r'''
s = "abc"
if s[2:100] == "c" and s[-3:] == "abc" and s[::-1] == "cba" and s[:] == s:
    print("`s[2:100]` gây `IndexError` vì chuỗi ngắn hơn 100 ký tự")
''',
             explain=r'''Cắt lát **không bao giờ** báo lỗi vì vượt độ dài: `s[2:100]` chỉ lấy tới hết chuỗi, được `"c"`. Chỉ truy cập **một** chỉ số vượt quá, như `s[100]`, mới gây `IndexError`.'''),
        dict(id="bk-io-037", topic="io", type="concept", level=3,
             q="Người dùng nhập `3,5,8` (các số cách nhau bởi dấu phẩy, không có dấu cách). Lệnh nào cho `[\"3\", \"5\", \"8\"]`?",
             options=["`input().split(\",\")`", "`input().split()`", "`input().split(\" \")`", "`list(input())`"], answer=0,
             check=r'''
import io, sys
sys.stdin = io.StringIO("3,5,8\n")
if input().split(",") == ["3", "5", "8"]:
    print("`input().split(\",\")`")
''',
             explain=r'''`split()` không đối số chỉ tách theo khoảng trắng nên cho `["3,5,8"]`. `list("3,5,8")` tách thành từng ký tự, kể cả dấu phẩy: `["3", ",", "5", ",", "8"]`.'''),
        dict(id="bk-io-038", topic="io", type="concept", level=3,
             q="Bạn viết `s.upper()` trên một dòng riêng rồi `print(s)`, nhưng chuỗi in ra vẫn là chữ thường. Nguyên nhân là gì?",
             options=["Chuỗi bất biến: `upper()` trả về chuỗi mới, phải gán lại `s = s.upper()`",
                      "Phải viết `upper(s)` thay vì `s.upper()`",
                      "`print` luôn in chuỗi ở dạng chữ thường",
                      "`upper()` chỉ có tác dụng với chuỗi không có dấu cách"], answer=0,
             check=r'''
s = "uet"
s.upper()
a = s
s = s.upper()
if a == "uet" and s == "UET":
    print("Chuỗi bất biến: `upper()` trả về chuỗi mới, phải gán lại `s = s.upper()`")
''',
             explain=r'''Lệnh `s.upper()` đứng một mình tạo ra chuỗi mới rồi bỏ đi, không ai giữ nó. Mọi phương thức chuỗi đều như vậy: muốn dùng kết quả thì phải gán hoặc in trực tiếp.'''),
        dict(id="bk-io-039", topic="io", type="concept", level=3,
             q="Trong f-string `f\"{gia:>8.2f}\"`, phần định dạng `>8.2f` có nghĩa gì?",
             options=["Căn phải trong 8 ô, số thực với đúng 2 chữ số thập phân",
                      "Chỉ in khi `gia` lớn hơn 8, với 2 chữ số thập phân",
                      "Căn trái trong 8 ô, làm tròn tới hàng trăm",
                      "In 8 chữ số thập phân rồi lấy 2 ký tự đầu"], answer=0,
             check=r'''
gia = 3.14159
if f"{gia:>8.2f}" == "    3.14":
    print("Căn phải trong 8 ô, số thực với đúng 2 chữ số thập phân")
''',
             explain=r'''Sau dấu `:` là cách định dạng: `>` căn phải (còn `<` căn trái), `8` là độ rộng tối thiểu, `.2f` là số thực 2 chữ số thập phân. `3.14159` thành `"    3.14"` (4 dấu cách + 4 ký tự).'''),
        dict(id="bk-io-040", topic="io", type="concept", level=3,
             q="Bạn cần in các số 1, 2, 3 trên **cùng một dòng** bằng ba lệnh `print` riêng. Cách nào đúng?",
             options=["Dùng `end=\" \"` (hoặc `end=\"\"`) cho hai lệnh `print` đầu",
                      "Dùng `sep=\" \"` cho cả ba lệnh `print`",
                      "Thêm `\\n` vào cuối mỗi số",
                      "Không làm được, mỗi lệnh `print` luôn in trên một dòng mới"], answer=0,
             check=r'''
import contextlib, io
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    print(1, end=" ")
    print(2, end=" ")
    print(3)
if buf.getvalue() == "1 2 3\n":
    print('Dùng `end=" "` (hoặc `end=""`) cho hai lệnh `print` đầu')
''',
             explain=r'''`end` quyết định thứ in sau cùng; mặc định là `"\n"` nên mới xuống dòng. `sep` chỉ có tác dụng **bên trong** một lệnh `print` có nhiều giá trị.'''),
        dict(id="bk-io-041", topic="io", type="output", level=3,
             q="Người dùng nhập `3 4` rồi nhấn Enter. Đoạn code sau in ra gì?",
             code=r'''
a, b = [int(x) for x in input().split()]
print(a ** b, str(a) * b)
''',
             stdin="3 4\n",
             options=["81 3333", "64 3333", "81 12", "12 3333"], answer=0, verify="stdout",
             explain=r'''`a = 3`, `b = 4` là số nguyên. `3 ** 4` = `81` (không phải 4³ = 64). `str(a)` là chuỗi `"3"`, nhân 4 thành `"3333"`.'''),
        dict(id="bk-io-042", topic="io", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "Tu duy tinh toan"
print(s.count(" "), s.find("tinh"), s.split()[-1].upper())
''',
             options=["3 7 TOAN", "3 8 TOAN", "4 7 TOAN", "3 7 toan"], answer=0, verify="stdout",
             explain=r'''Có 3 dấu cách. `"tinh"` bắt đầu ở vị trí 7 (đếm từ 0: `Tu␣duy␣` chiếm 0–6). `split()[-1]` là từ cuối `"toan"`, viết hoa thành `TOAN`.'''),
        dict(id="bk-io-043", topic="io", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
print("-".join("abc"), "".join(["1", "2"]) * 2)
''',
             options=["a-b-c 1212", "-abc- 1212", "a-b-c 24", "abc 1212"], answer=0, verify="stdout",
             explain=r'''`join` nhận một dãy chuỗi; chuỗi `"abc"` cũng là một dãy gồm `a`, `b`, `c` nên được nối bằng `-`. `"".join(["1", "2"])` là chuỗi `"12"`, nhân 2 thành `"1212"`.'''),
        dict(id="bk-io-044", topic="io", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "racecar"
print(s == s[::-1], s[1:-1], s[-3:])
''',
             options=["True aceca car", "True acecar car", "False aceca car", "True aceca rac"], answer=0,
             verify="stdout",
             explain=r'''`"racecar"` đọc ngược vẫn vậy nên so sánh cho `True`. `s[1:-1]` bỏ ký tự đầu và cuối: `aceca`. `s[-3:]` là 3 ký tự cuối: `car`.'''),
        dict(id="bk-io-045", topic="io", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 1234.5678
print(f"{x:.1f}|{x:.0f}|{int(x)}")
''',
             options=["1234.6|1235|1234", "1234.5|1234|1234", "1234.6|1235|1235", "1234.6|1234.0|1234"], answer=0,
             verify="stdout",
             explain=r'''Định dạng `.1f` và `.0f` **làm tròn**: `1234.6` và `1235`. Còn `int(x)` **cắt** phần thập phân nên ra `1234`.'''),
        dict(id="bk-io-046", topic="io", type="output", level=3,
             q="Người dùng gõ `Nguyen  Van   An` (có nhiều dấu cách thừa). Đoạn code sau in ra gì?",
             code=r'''
t = input().split()
print(len(t), t[0][0] + t[-1][0])
''',
             stdin="Nguyen  Van   An\n",
             options=["3 NA", "6 NA", "3 Nn", "3 N A"], answer=0, verify="stdout",
             explain=r'''`split()` bỏ khoảng trắng thừa nên còn đúng 3 từ. `t[0][0]` là chữ đầu của từ đầu (`N`), `t[-1][0]` là chữ đầu của từ cuối (`A`), nối lại thành `NA`.'''),
        dict(id="bk-io-047", topic="io", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "a,b,,c"
phan = s.split(",")
print(len(phan), phan[2] == "")
''',
             options=["4 True", "3 False", "3 True", "4 False"], answer=0, verify="stdout",
             explain=r'''Khác với `split()` không đối số, `split(",")` **không** bỏ phần rỗng: hai dấu phẩy liền nhau tạo ra một chuỗi rỗng ở giữa, kết quả là `['a', 'b', '', 'c']`.'''),
        dict(id="bk-io-048", topic="io", type="bug", level=3,
             q="Người dùng nhập `8`. Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
x = input()
print(x > 5)
''',
             stdin="8\n",
             options=["Lỗi TypeError", "In ra: True", "In ra: False", "Lỗi ValueError"], answer=0, verify="error:TypeError",
             explain=r'''`x` là chuỗi `"8"`; Python không so sánh lớn/nhỏ được giữa chuỗi và số nên ném `TypeError`. Sửa: `x = int(input())`.'''),
        dict(id="bk-io-049", topic="io", type="bug", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
ten = "An"
print("Tên: {ten}")
''',
             options=["Tên: {ten}", "Tên: An", "Lỗi NameError", "Tên: "], answer=0, verify="stdout",
             explain=r'''Thiếu chữ `f` trước dấu nháy nên đây là chuỗi thường, `{ten}` được in nguyên văn. Sửa: `print(f"Tên: {ten}")`.'''),
        dict(id="bk-io-050", topic="io", type="bug", level=3,
             q="Người dùng nhập `1 2 3` trên một dòng. Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
a, b = input().split()
print(a, b)
''',
             stdin="1 2 3\n",
             options=["Lỗi ValueError", "In ra: 1 2 (bỏ qua số 3)", "Lỗi TypeError", "Lỗi IndexError"], answer=0,
             verify="error:ValueError",
             explain=r'''`split()` cho list 3 phần tử nhưng vế trái chỉ có 2 biến, nên Python ném `ValueError: too many values to unpack`. Số biến phải khớp đúng số phần tử.'''),
    ],
    exercises=[
        dict(id="bk-io-e01", topic="io", level=1, mode="function",
             title="Tạo địa chỉ email sinh viên",
             recap=r'''
`s.split()` tách chuỗi thành list các từ, tự bỏ khoảng trắng thừa ở đầu, cuối và giữa các từ.
Phần tử cuối của list lấy bằng chỉ số `-1`.

`lower()` trả về chuỗi mới viết thường. Ghép chuỗi bằng `+` hoặc f-string:
`f"{a}.{b}@vnu.edu.vn"`.
''',
             example=r'''
Tạo tên đăng nhập gồm họ và tên viết thường, nối bằng dấu `_`:

```python
def ten_dang_nhap(ho_ten):
    tu = ho_ten.split()                     # "Nguyen Van An" -> ['Nguyen', 'Van', 'An']
    return (tu[0] + "_" + tu[-1]).lower()   # từ đầu là họ, từ cuối là tên

print(ten_dang_nhap("  Nguyen  Van An "))   # nguyen_an
```

Nhờ `split()`, các khoảng trắng thừa không ảnh hưởng tới kết quả.
''',
             statement=r'''
Trường cấp email cho sinh viên theo mẫu `<tên>.<mã sinh viên>@vnu.edu.vn`, trong đó `<tên>` là
**từ cuối cùng** của họ tên, viết thường.

Viết hàm `tao_email(ho_ten, ma_sv)` trả về địa chỉ email. `ho_ten` có thể thừa khoảng trắng và
viết hoa lộn xộn; `ma_sv` là chuỗi chữ số.

Ví dụ: `tao_email("Nguyen Van An", "25020001")` trả về `"an.25020001@vnu.edu.vn"`.
''',
             starter=r'''
def tao_email(ho_ten, ma_sv):
    """Trả về email dạng <tên>.<mã sv>@vnu.edu.vn.

    Tham số:
        ho_ten (str): họ tên, có ít nhất một từ.
        ma_sv (str): mã sinh viên.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def tao_email(ho_ten, ma_sv):
    """Trả về email dạng <tên>.<mã sv>@vnu.edu.vn."""
    ten = ho_ten.split()[-1].lower()     # từ cuối cùng, viết thường
    return f"{ten}.{ma_sv}@vnu.edu.vn"
''',
             hints=["Dùng `ho_ten.split()` để có list các từ; từ cuối là phần tử `[-1]`.",
                    "Viết thường bằng `.lower()`, rồi ghép bằng f-string `f\"{ten}.{ma_sv}@vnu.edu.vn\"`."],
             tests=[dict(call='tao_email("Nguyen Van An", "25020001")', expect="'an.25020001@vnu.edu.vn'"),
                    dict(call='tao_email("  TRAN thi BINH ", "25020123")', expect="'binh.25020123@vnu.edu.vn'"),
                    dict(call='tao_email("Pham  Quoc   Huy", "2502")', expect="'huy.2502@vnu.edu.vn'"),
                    dict(call='tao_email("Minh", "25")', expect="'minh.25@vnu.edu.vn'"),
                    dict(call='tao_email("Le Chi", "1")', expect="'chi.1@vnu.edu.vn'")]),
        dict(id="bk-io-e02", topic="io", level=2, mode="function",
             title="Che số điện thoại",
             recap=r'''
Cắt lát: `s[:3]` là 3 ký tự đầu, `s[-3:]` là 3 ký tự cuối. `len(s)` cho độ dài chuỗi, nên số ký tự
ở giữa là `len(s) - 6`.

Nhân chuỗi với số nguyên là lặp chuỗi: `"*" * 4` là `"****"`. `strip()` bỏ khoảng trắng ở hai đầu.
''',
             example=r'''
Che mật khẩu: giữ 2 ký tự đầu, các ký tự còn lại thay bằng `*`:

```python
def an_mat_khau(mk):
    return mk[:2] + "*" * (len(mk) - 2)

print(an_mat_khau("matkhau"))   # ma*****
```

Số dấu `*` luôn bằng số ký tự bị che, nên độ dài chuỗi kết quả không đổi.
''',
             statement=r'''
Khi hiển thị số điện thoại trên màn hình, ứng dụng chỉ giữ **3 chữ số đầu** và **3 chữ số cuối**,
các chữ số ở giữa thay bằng dấu `*` (mỗi chữ số một dấu).

Viết hàm `che_so_dien_thoai(sdt)` trả về chuỗi đã che. `sdt` có thể có khoảng trắng ở hai đầu; sau
khi bỏ khoảng trắng, nó gồm ít nhất 7 chữ số.

Ví dụ: `che_so_dien_thoai("0912345678")` trả về `"091****678"`.
''',
             starter=r'''
def che_so_dien_thoai(sdt):
    """Giữ 3 chữ số đầu và 3 chữ số cuối, phần giữa thay bằng '*'.

    Tham số:
        sdt (str): số điện thoại, có thể thừa khoảng trắng ở hai đầu.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def che_so_dien_thoai(sdt):
    """Giữ 3 chữ số đầu và 3 chữ số cuối, phần giữa thay bằng '*'."""
    s = sdt.strip()
    return s[:3] + "*" * (len(s) - 6) + s[-3:]
''',
             hints=["Bỏ khoảng trắng hai đầu trước: `s = sdt.strip()`.",
                    "Ba phần: `s[:3]`, phần giữa, `s[-3:]`. Phần giữa có `len(s) - 6` ký tự.",
                    "Tạo phần giữa bằng `\"*\" * (len(s) - 6)`."],
             tests=[dict(call='che_so_dien_thoai("0912345678")', expect="'091****678'"),
                    dict(call='che_so_dien_thoai(" 0987654321 ")', expect="'098****321'"),
                    dict(call='che_so_dien_thoai("1234567")', expect="'123*567'"),
                    dict(call='che_so_dien_thoai("84912345678")', expect="'849*****678'"),
                    dict(call='che_so_dien_thoai("  1112223334  ")', expect="'111****334'")]),
        dict(id="bk-io-e03", topic="io", level=3, mode="stdin",
             title="In thẻ sinh viên",
             recap=r'''
Chuẩn hoá chuỗi gõ lộn xộn: `" ".join(s.split())` bỏ mọi khoảng trắng thừa; `strip()` bỏ khoảng
trắng hai đầu; `upper()` viết hoa.

`s.split("/")` tách theo dấu `/`. Muốn số luôn có 2 chữ số (thêm `0` phía trước khi cần), dùng
f-string `f"{n:02d}"` với `n` là số nguyên, hoặc mẹo cắt lát `("0" + s)[-2:]` với `s` là chuỗi.
''',
             example=r'''
Đọc giờ dạng `h:m` rồi in lại dạng `hh:mm`:

```python
h, m = input().strip().split(":")      # " 7:5 " -> ['7', '5']
print(f"{int(h):02d}:{int(m):02d}")    # 07:05
```

`02d` nghĩa là số nguyên, rộng 2 ô, thiếu thì thêm `0` bên trái. Cách khác không cần ép kiểu:
`("0" + h)[-2:]` cho `"07"` khi `h` là `"7"` và cho `"12"` khi `h` là `"12"`.
''',
             statement=r'''
Viết chương trình in thẻ sinh viên từ dữ liệu được gõ tay.

**Input:** ba dòng:

1. Họ tên: có thể thừa khoảng trắng ở đầu, cuối và giữa các từ, viết hoa thường lộn xộn.
2. Mã sinh viên: có thể thừa khoảng trắng ở hai đầu.
3. Ngày sinh dạng `ngày/tháng/năm`; ngày và tháng có thể có 1 hoặc 2 chữ số.

**Output:** đúng ba dòng:

```text
Họ tên: <HỌ TÊN VIẾT HOA, các từ cách nhau một dấu cách>
Mã SV: <mã sinh viên>
Ngày sinh: <dd>/<mm>/<năm>
```

trong đó ngày và tháng luôn có 2 chữ số.

Ví dụ, với input

```text
  nguyen   van an
 25020001
5/3/2007
```

chương trình in ra

```text
Họ tên: NGUYEN VAN AN
Mã SV: 25020001
Ngày sinh: 05/03/2007
```

Đọc dữ liệu bằng `input()` không kèm lời nhắc.
''',
             starter=r'''
ho_ten = input()
ma_sv = input()
ngay_sinh = input()

# Viết code của bạn ở đây
''',
             solution=r'''
ho_ten = " ".join(input().split()).upper()     # bỏ khoảng trắng thừa rồi viết hoa
ma_sv = input().strip()
ngay, thang, nam = input().strip().split("/")

print(f"Họ tên: {ho_ten}")
print(f"Mã SV: {ma_sv}")
print(f"Ngày sinh: {int(ngay):02d}/{int(thang):02d}/{nam}")
''',
             hints=["Họ tên: `\" \".join(s.split())` bỏ khoảng trắng thừa, rồi `.upper()`.",
                    "Ngày sinh: `ngay, thang, nam = s.strip().split(\"/\")` cho ba chuỗi.",
                    "In ngày, tháng đủ 2 chữ số: `f\"{int(ngay):02d}\"`."],
             tests=[dict(stdin="  nguyen   van an \n 25020001 \n5/3/2007\n",
                         stdout="Họ tên: NGUYEN VAN AN\nMã SV: 25020001\nNgày sinh: 05/03/2007\n"),
                    dict(stdin="Tran Thi Binh\n25020123\n15/11/2006\n",
                         stdout="Họ tên: TRAN THI BINH\nMã SV: 25020123\nNgày sinh: 15/11/2006\n"),
                    dict(stdin="le chi\n1\n1/1/2000\n",
                         stdout="Họ tên: LE CHI\nMã SV: 1\nNgày sinh: 01/01/2000\n"),
                    dict(stdin="Pham Quoc Huy\n2502\n09/12/2007\n",
                         stdout="Họ tên: PHAM QUOC HUY\nMã SV: 2502\nNgày sinh: 09/12/2007\n"),
                    dict(stdin="nguyễn thị hà\n25021111\n30/4/2007\n",
                         stdout="Họ tên: NGUYỄN THỊ HÀ\nMã SV: 25021111\nNgày sinh: 30/04/2007\n")]),
    ],
)


TU = ["TuDuyTinhToan", "Python", "LapTrinhPython", "DaiHocCongNghe", "UETVNU2025", "algorithm",
      "HaNoiMuaThu", "computational", "SinhVienNamNhat"]


def gen_cat_lat(rng):
    """Chỉ số và cắt lát chuỗi; nhiễu là các lỗi lệch một vị trí."""
    s = rng.choice(TU)
    n = len(s)
    a = rng.randint(1, min(3, n - 4))
    b = rng.randint(a + 2, min(n - 2, a + 6))
    k = rng.randint(2, 4)
    form = rng.randrange(3)
    if form == 0:
        code = f's = "{s}"\nprint(s[{a}:{b}], s[-{k}:])'
        sai = [f"{s[a:b + 1]} {s[-k:]}", f"{s[a + 1:b + 1]} {s[-k:]}", f"{s[a:b]} {s[:k]}",
               f"{s[a:b]} {s[-k - 1:]}", f"{s[a - 1:b]} {s[-k:]}", f"{s[a:b + 1]} {s[-k - 1:]}"]
        explain = (f"`s[{a}:{b}]` lấy vị trí {a} đến {b - 1} (không gồm {b}): `{s[a:b]}`. "
                   f"`s[-{k}:]` lấy {k} ký tự cuối: `{s[-k:]}`.")
        level = 1
    elif form == 1:
        step = rng.randint(2, 3)
        code = f's = "{s}"\nprint(s[::{step}], s[{a}::{step}])'
        sai = [f"{s[1::step]} {s[a::step]}", f"{s[::step]} {s[a + 1::step]}", f"{s[::step + 1]} {s[a::step + 1]}",
               f"{s[::step][::-1]} {s[a::step]}", f"{s[:step]} {s[a:a + step]}", f"{s[::step]} {s[a - 1::step]}"]
        explain = (f"`s[::{step}]` lấy các vị trí 0, {step}, {2 * step}, …: `{s[::step]}`. "
                   f"`s[{a}::{step}]` bắt đầu từ vị trí {a} rồi cứ cách {step} vị trí lấy một: `{s[a::step]}`.")
        level = 2
    else:
        code = f's = "{s}"\nprint(s[{a}], s[-{k}], len(s[{a}:{b}]))'
        sai = [f"{s[a - 1]} {s[-k]} {b - a}", f"{s[a]} {s[-k + 1]} {b - a}", f"{s[a]} {s[-k]} {b - a + 1}",
               f"{s[a + 1]} {s[-k - 1]} {b - a}", f"{s[a - 1]} {s[-k + 1]} {b - a + 1}", f"{s[a]} {s[k]} {b - a}"]
        explain = (f"Chỉ số bắt đầu từ 0 nên `s[{a}]` là ký tự thứ {a + 1}: `{s[a]}`. `s[-{k}]` là ký tự thứ {k} "
                   f"đếm từ cuối: `{s[-k]}`. `s[{a}:{b}]` có {b} - {a} = {b - a} ký tự.")
        level = 1
    opts, ans = options(run(code), sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=level, explain=explain)


def gen_print_sep_end(rng):
    """Kết hợp sep và end qua hai lệnh print."""
    a, b, c = rng.sample(["A", "B", "C", "X", "Y", "1", "2", "OK"], 3)
    sep = rng.choice(["-", "", ", ", "*", "|"])
    end = rng.choice(["!", "", "...", "#"])
    if rng.random() < 0.5:
        code = f'print("{a}", "{b}", sep="{sep}", end="{end}")\nprint("{c}")'
        sai = [f"{a} {b}{end}{c}", f"{a}{sep}{b}\n{c}", f"{a}{sep}{b}{sep}{end}{c}", f"{a}{end}{b}{sep}{c}",
               f"{a}{sep}{b}{end}\n{c}", f"{a} {b}\n{c}", f"{a}{sep}{b}{sep}{c}", f"{a}\n{b}\n{c}"]
        explain = (f'Lệnh 1 in `{a}` và `{b}` cách nhau bởi `sep="{sep}"`, rồi in `end="{end}"` **thay cho** '
                   f"việc xuống dòng. Vì vậy lệnh 2 in `{c}` ngay trên cùng dòng đó.")
    else:
        code = f'print("{a}", end="{end}")\nprint("{b}", "{c}", sep="{sep}")'
        sai = [f"{a}\n{b}{sep}{c}", f"{a}{end}{b} {c}", f"{a}{sep}{b}{end}{c}", f"{a} {b}{sep}{c}",
               f"{a}{end}\n{b}{sep}{c}", f"{a}{end}{b}{sep}{c}{end}", f"{a}\n{b}\n{c}", f"{a}{b}{c}"]
        explain = (f'Lệnh 1 in `{a}` rồi in `end="{end}"` thay cho xuống dòng. Lệnh 2 in tiếp trên cùng dòng: '
                   f'`{b}` và `{c}` cách nhau bởi `sep="{sep}"`.')
    opts, ans = options(run(code), sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2, explain=explain)


def gen_nhap_ep_kieu(rng):
    """input() trả về chuỗi: phân biệt nối/lặp chuỗi với phép tính sau khi ép kiểu."""
    x = rng.randint(2, 9)
    y = rng.randint(2, 9)
    form = rng.randrange(3)
    if form == 0:
        stdin = f"{x} {y}\n"
        q = f"Người dùng nhập `{x} {y}` rồi nhấn Enter. Đoạn code sau in ra gì?"
        code = "a, b = input().split()\nprint(a + b, int(a) + int(b))"
        sai = [f"{x + y} {x + y}", f"{x}{y} {x}{y}", f"{x + y} {x}{y}", f"{x}{y} {x * y}", f"{y}{x} {x + y}"]
        explain = (f'`a`, `b` là hai **chuỗi** `"{x}"`, `"{y}"`, nên `a + b` nối thành `"{x}{y}"`. '
                   f"Sau khi ép sang `int` mới cộng số: {x} + {y} = {x + y}.")
        level = 1
    elif form == 1:
        stdin = f"{x} {y}\n"
        q = f"Người dùng nhập `{x} {y}` rồi nhấn Enter. Đoạn code sau in ra gì?"
        code = "a, b = input().split()\nprint(a * int(b), int(a) * int(b))"
        sai = [f"{x * y} {x * y}", f"{str(x) * y} {str(x) * y}", f"{x}{y} {x * y}", f"{x * y} {str(x) * y}",
               f"{str(y) * x} {x * y}"]
        explain = (f'`a` vẫn là chuỗi `"{x}"`, nhân với số {y} thành lặp chuỗi `"{str(x) * y}"`. '
                   f"`int(a) * int(b)` mới là phép nhân số: {x} × {y} = {x * y}.")
        level = 2
    else:
        stdin = f"{x}\n{y}.5\n"
        q = f"Người dùng nhập `{x}` rồi `{y}.5` (hai dòng). Đoạn code sau in ra gì?"
        code = "a = input()\nb = float(input())\nprint(a * 2, b * 2)"
        sai = [f"{2 * x} {2 * y + 1}.0", f"{x}{x} {y}.5{y}.5", f"{2 * x} {2 * y + 1}", f"{x}{x} {2 * y + 1}",
               f"{x}2 {2 * y + 1}.0"]
        explain = (f'`a` không được ép kiểu nên `a * 2` lặp chuỗi `"{x}"` thành `"{x}{x}"`. `b` đã là `float` '
                   f"{y}.5 nên `b * 2` là {2 * y + 1}.0.")
        level = 2
    opts, ans = options(run(code, stdin), sai)
    return dict(q=q, code=code, stdin=stdin, options=opts, answer=ans, level=level, explain=explain)


def gen_dinh_dang(rng):
    """Định dạng số thực bằng f-string (làm tròn) so với int() (cắt); căn lề trái/phải."""
    if rng.random() < 0.55:
        nguyen = rng.randint(1, 99)
        tp = rng.randint(1000, 9999)
        x = f"{nguyen}.{tp}"
        code = "x = " + x + '\nprint(f"{x:.2f}|{x:.1f}|{int(x)}")'
        xf = float(x)
        tr2 = f"{nguyen}.{str(tp)[:2]}"
        tr1 = f"{nguyen}.{str(tp)[:1]}"
        sai = [f"{tr2}|{tr1}|{nguyen}", f"{xf:.2f}|{xf:.1f}|{round(xf)}", f"{xf:.3f}|{xf:.2f}|{nguyen}",
               f"{xf:.2f}|{xf:.1f}|{nguyen}.0", f"{x}|{xf:.1f}|{nguyen}", f"{tr2}|{xf:.1f}|{nguyen}"]
        explain = (f"`.2f` và `.1f` **làm tròn** {x} tới 2 và 1 chữ số thập phân: `{xf:.2f}`, `{xf:.1f}`. "
                   f"Còn `int(x)` **cắt** bỏ phần thập phân nên ra `{nguyen}`.")
        level = 2
    else:
        ten = rng.choice(["An", "Binh", "Chi", "Dung", "UET", "Hoa"])
        w = rng.randint(len(ten) + 2, len(ten) + 4)
        code = f'ten = "{ten}"\nprint(f"[{{ten:<{w}}}]", f"[{{ten:>{w}}}]")'
        pad = " " * (w - len(ten))
        sai = [f"[{pad}{ten}] [{ten}{pad}]", f"[{ten}] [{ten}]", f"[{ten}{pad} ] [ {pad}{ten}]",
               f"[{ten}{pad[1:]}] [{pad[1:]}{ten}]", f"[{ten}{' ' * w}] [{' ' * w}{ten}]"]
        explain = (f"`<{w}` căn **trái** trong {w} ô nên thêm {w - len(ten)} dấu cách bên phải; `>{w}` căn "
                   f"**phải** nên thêm {w - len(ten)} dấu cách bên trái. Độ rộng {w} tính cả các ký tự của `\"{ten}\"`.")
        level = 3
    opts, ans = options(run(code), sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=level, explain=explain)


CAU = ["banana", "mississippi", "tu duy tinh toan", "lap trinh python", "abracadabra", "hoc hoc nua hoc mai",
       "con meo ngoan"]


def gen_phuong_thuc(rng):
    """count, find, replace trên chuỗi ngẫu nhiên; nhiễu là đếm từ 1, chỉ thay lần đầu, tìm lần cuối."""
    s = rng.choice(CAU)
    ch = rng.choice(sorted(set(s.replace(" ", ""))))
    moi = rng.choice(["X", "_", "#"])
    code = f's = "{s}"\nprint(s.count("{ch}"), s.find("{ch}"), s.replace("{ch}", "{moi}"))'
    c, f_ = s.count(ch), s.find(ch)
    r, r1 = s.replace(ch, moi), s.replace(ch, moi, 1)
    sai = [f"{c} {f_ + 1} {r}", f"{c} {f_} {r1}", f"{c} {s.rfind(ch)} {r}", f"{c + 1} {f_} {r}",
           f"{c} {f_} {s}", f"{c - 1} {f_ + 1} {r}", f"{c} {f_ + 1} {r1}"]
    explain = (f'`"{ch}"` xuất hiện {c} lần; lần đầu tiên ở vị trí {f_} (đếm từ 0). `replace` thay **mọi** chỗ '
               f"xuất hiện và trả về chuỗi mới: `{r}`.")
    opts, ans = options(run(code), sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2, explain=explain)


GENERATORS = [gen_cat_lat, gen_print_sep_end, gen_nhap_ep_kieu, gen_dinh_dang, gen_phuong_thuc]
