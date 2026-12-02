DAY = dict(
    day=2,
    theory=[
        dict(h="input() luôn trả về chuỗi", md=r'''
Chương trình cần dữ liệu từ bên ngoài, và `input()` là cách nhận dữ liệu đó: nó dừng chương trình
lại, chờ người dùng gõ một dòng rồi nhấn Enter, và trả về đúng dòng vừa gõ.

Điều phải nhớ: `input()` **luôn trả về chuỗi** (`str`), kể cả khi người dùng gõ số. Với Python,
gõ `5` là gõ ký tự `'5'`, chưa phải số 5. Muốn tính toán thì phải ép kiểu bằng `int()` hoặc `float()`.

```python
n = input()             # người dùng gõ 5 -> n là "5"
print(n * 2)            # 55  (lặp chuỗi, không phải nhân số)

n = int(input())        # ép sang số nguyên
gia = float(input())    # ép sang số thực
print(n * 2, gia)
```

Lệnh `n = int(input())` được tính từ trong ra ngoài:

1. `input()` chạy trước và trả về một chuỗi, ví dụ `"5"`.
2. `int("5")` đổi chuỗi đó thành số nguyên `5`.
3. Phép gán đặt tên `n` cho số `5`. Từ đây `n * 2` mới là `10`.

Hai lỗi slide nhấn mạnh:

- **Quên ép kiểu**: kết quả sai mà Python không báo gì (`"5" * 2` ra `'55'`), hoặc lỗi `TypeError`
  khi cộng chuỗi với số.
- **Ép sai kiểu**: người dùng gõ `2.5` mà viết `int(input())` thì gặp `ValueError`, vì `"2.5"` không
  phải cách viết của một số nguyên. Dữ liệu có thể có phần thập phân thì dùng `float`.

> ⚠️ `input("Nhập tên: ")` in lời nhắc ra màn hình. Trong bài chấm tự động, lời nhắc bị tính là
> output thừa, nên hãy viết `input()` không kèm lời nhắc.
'''),
        dict(h="Đọc nhiều giá trị trên một dòng", md=r'''
Đề bài thường cho nhiều giá trị trên **cùng một dòng**, cách nhau bởi dấu cách, ví dụ `10 20`.
`input()` trả về cả dòng thành một chuỗi `"10 20"`, nên cần thêm một bước tách.

`split()` tách một chuỗi thành **list các chuỗi con** tại những chỗ có khoảng trắng:
`"10 20".split()` cho `['10', '20']`. Nó là một **phương thức** (method): hàm gắn với một giá trị,
gọi bằng dấu chấm viết sau giá trị đó.

```python
x, y = input().split()        # gõ "10 20" -> x = "10", y = "20"
a = int(x)
b = int(y)
print(a + b)                  # 30

ten, sl, gia = input().split()    # gõ "BookA 2 2.5"
thanh_tien = int(sl) * float(gia)
```

Dòng đầu tiên làm ba việc liên tiếp:

1. `input()` trả về `"10 20"`.
2. `.split()` tách chuỗi đó thành list `['10', '20']`.
3. Phép gán nhiều biến chia list cho các tên ở vế trái theo thứ tự: `x` nhận `'10'`, `y` nhận `'20'`.

> ⚠️ Các phần tách ra **vẫn là chuỗi**. Lúc này `x + y` là `'1020'`; phải ép kiểu từng phần rồi mới tính.

Số biến ở vế trái phải bằng đúng số phần tách được, nếu không Python báo `ValueError`.

Khi một dòng có nhiều số mà không biết trước bao nhiêu thì không viết sẵn được số biến. Dùng mẫu
sau để có ngay một list số nguyên:

```python
ds = [int(v) for v in input().split()]   # gõ "3 4 5" -> [3, 4, 5]
```

Đọc là "lấy `int(v)` với mỗi phần `v` tách được". Cách viết này tên là list comprehension, ngày 9
sẽ học kỹ; hiện giờ cứ dùng như một mẫu có sẵn.

`split()` không có gì trong ngoặc thì tách theo khoảng trắng và bỏ qua dấu cách thừa. Muốn tách theo
ký tự khác thì truyền ký tự đó vào: `"a,b,c".split(",")` cho `['a', 'b', 'c']`.
'''),
        dict(h="print(): nhiều đối số, sep và end", md=r'''
`print()` là chiều ngược lại của `input()`: đưa kết quả ra màn hình. Các giá trị đặt trong ngoặc
khi gọi hàm được gọi là **đối số** (argument). `print()` nhận bao nhiêu đối số cũng được, thuộc
kiểu nào cũng được, và có hai thói quen mặc định:

- chèn **một dấu cách** giữa các đối số;
- tự **xuống dòng** sau khi in xong.

Hai tham số `sep` (separator, thứ chèn giữa các đối số) và `end` (thứ in ở cuối) cho phép đổi hai
thói quen đó. Không viết gì thì `sep=" "` và `end="\n"` (ký tự xuống dòng).

```python
print("Tổng:", 3 + 4)        # Tổng: 7
print(1, 2, 3, sep="-")      # 1-2-3
print("A", end="")           # không xuống dòng
print("B")                   # AB
print()                      # in một dòng trống
```

Xem lệnh thứ ba và thứ tư: `end=""` khiến Python in `A` xong không xuống dòng, nên `B` của lệnh sau
nối ngay vào cùng dòng thành `AB`. Tóm lại, `sep` quyết định thứ nằm **giữa** các đối số của một
lệnh `print`, còn `end` quyết định lệnh `print` kế tiếp bắt đầu in từ đâu.

Vì `print` tự chuyển mọi đối số thành chuỗi nên `print("Tuổi:", 18)` chạy được. Còn
`print("Tuổi: " + 18)` thì lỗi `TypeError`: phép `+` được tính **trước khi** `print` nhận được gì,
mà `+` không cộng được chuỗi với số.

> ⚠️ Bài chấm tự động so từng ký tự. `print("Tổng:", 7)` in `Tổng: 7`, có một dấu cách do `sep`
> chèn vào. Nếu đề yêu cầu `Tổng:7` thì phải thêm `sep=""` hoặc dùng f-string.
'''),
        dict(h="Định dạng với .format() và f-string", md=r'''
Khi câu cần in xen kẽ chữ với nhiều giá trị, ghép bằng `+` và `str()` rất rối. Cách gọn hơn là viết
một **chuỗi mẫu** có các chỗ trống `{}` rồi để Python điền giá trị vào. Có hai cách:

```python
ten, diem = "An", 8.456
print("{} được {} điểm".format(ten, diem))   # theo thứ tự các dấu {}
print(f"{ten} được {diem} điểm")             # f-string: viết thẳng biến trong {}
print(f"{diem * 2}")                         # trong {} có thể là biểu thức
```

- `.format()`: các đối số được điền lần lượt vào các `{}` theo thứ tự từ trái sang phải.
- **f-string**: thêm chữ `f` ngay trước dấu nháy mở, rồi viết thẳng tên biến hoặc biểu thức trong
  `{}`. Python tính biểu thức đó và thay kết quả vào. Quên chữ `f` thì `{ten}` bị in nguyên văn.

Hai lệnh đầu cùng in `An được 8.456 điểm`. f-string ngắn và dễ đọc hơn nên được dùng nhiều hơn.

Sau dấu `:` trong `{}` là **phần định dạng**. Nó quy định giá trị được in ra *trông thế nào*, không
làm đổi giá trị của biến. Hay dùng nhất khi làm bài:

```python
print(f"{diem:.2f}")     # 8.46   -> đúng 2 chữ số thập phân
print(f"{5:.2f}")        # 5.00
print(f"{7:3d}|")        #   7|   -> rộng 3 ký tự, số căn phải
print(f"{ten:<5}|")      # An   | -> căn trái
print(f"{ten:>5}|")      #    An| -> căn phải
```

| Viết sau dấu `:` | Nghĩa |
|---|---|
| `.2f` | Số thực, làm tròn và in **đúng 2** chữ số sau dấu chấm (thiếu thì thêm số 0) |
| `3d` | Số nguyên chiếm **ít nhất 3** ký tự, thiếu thì thêm dấu cách ở bên trái |
| `<5`, `>5` | Chiếm ít nhất 5 ký tự, căn trái hoặc căn phải |

`round(x, 2)` làm tròn **giá trị** nhưng không giữ số 0 ở cuối: `print(round(3.5, 2))` in `3.5`.
Khi đề yêu cầu "đúng 2 chữ số thập phân", hãy dùng `f"{x:.2f}"`.
'''),
        dict(h="Chuỗi: chỉ số, cắt lát, bất biến", md=r'''
Chuỗi là một **dãy ký tự xếp theo thứ tự**. Mỗi ký tự có một số thứ tự gọi là **chỉ số** (index).
Chỉ số bắt đầu từ `0` chứ không phải 1; chỉ số âm đếm ngược từ cuối, `-1` là ký tự cuối cùng.

| Ký tự | P | y | t | h | o | n |
|---|---|---|---|---|---|---|
| Chỉ số | 0 | 1 | 2 | 3 | 4 | 5 |
| Chỉ số âm | -6 | -5 | -4 | -3 | -2 | -1 |

- `s[i]` lấy **một** ký tự tại chỉ số `i`.
- **Cắt lát** (slicing) `s[a:b]` lấy một đoạn từ chỉ số `a` đến **trước** `b`, không gồm `b`. Bỏ
  trống `a` là lấy từ đầu, bỏ trống `b` là lấy đến hết. Thêm số thứ ba, `s[a:b:c]`, là bước nhảy.

```python
s = "Python"
print(len(s))     # 6
print(s[0])       # P
print(s[-1])      # n
print(s[1:4])     # yth
print(s[:2])      # Py
print(s[2:])      # thon
print(s[::2])     # Pto
print(s[::-1])    # nohtyP  (đảo ngược chuỗi)
```

Đối chiếu với bảng: `s[1:4]` lấy các chỉ số 1, 2, 3 nên được `yth`; số ký tự lấy được là
`4 - 1 = 3`. `s[::2]` đi từ đầu đến hết, cách một lấy một (chỉ số 0, 2, 4). `s[::-1]` có bước `-1`
nên đi ngược từ cuối về đầu.

Vì đếm từ 0 nên chỉ số lớn nhất là `len(s) - 1`. Truy cập `s[10]` gây `IndexError` vì không có ký
tự nào ở đó. Cắt lát vượt biên như `s[2:10]` thì không lỗi: Python lấy được tới đâu thì lấy tới đó.

Chuỗi **bất biến** (immutable): đã tạo ra thì không sửa được từng ký tự, nên `s[0] = "J"` gây
`TypeError`. Muốn có chuỗi khác thì **tạo chuỗi mới** rồi gán lại cho tên cũ: `s = "J" + s[1:]`.
'''),
        dict(h="Phương thức chuỗi hay dùng", md=r'''
Chuỗi có sẵn nhiều phương thức, tức các hàm gọi bằng dấu chấm như `split()` ở mục trên. Viết
`s.upper()` nghĩa là "làm việc `upper` trên chuỗi `s`".

| Phương thức | Tác dụng | Ví dụ |
|---|---|---|
| `s.upper()`, `s.lower()` | Đổi thành chữ hoa, chữ thường | `"UeT".lower()` → `'uet'` |
| `s.strip()` | Bỏ khoảng trắng ở hai đầu | `"  hi ".strip()` → `'hi'` |
| `s.split()` | Tách thành list các từ | `"a b  c".split()` → `['a', 'b', 'c']` |
| `sep.join(ds)` | Ghép list chuỗi bằng `sep` | `"-".join(["a", "b"])` → `'a-b'` |
| `s.replace(a, b)` | Thay mọi `a` bằng `b` | `"banana".replace("a", "o")` → `'bonono'` |
| `s.find(x)` | Chỉ số đầu tiên của `x`, không có thì `-1` | `"banana".find("n")` → `2` |
| `s.count(x)` | Số lần xuất hiện của `x` | `"banana".count("a")` → `3` |
| `s.isdigit()`, `s.isalpha()` | Toàn chữ số? Toàn chữ cái? | `"12".isdigit()` → `True` |

Hai cặp dễ nhầm:

- `split` và `join` là hai chiều ngược nhau: `split` tách một chuỗi thành list, `join` ghép list
  chuỗi thành một chuỗi. Với `join`, chuỗi đứng **trước** dấu chấm là thứ được chèn vào giữa.
- `find` trả về **vị trí** (một chỉ số), còn `count` trả về **số lần** xuất hiện.

Vì chuỗi bất biến, các phương thức này **trả về giá trị mới** chứ không sửa chuỗi gốc. Muốn giữ kết
quả thì phải gán lại:

```python
ten = "  Lan "
ten.strip()             # tạo ra 'Lan' nhưng không ai giữ, ten vẫn như cũ
print(len(ten))         # 6
ten = ten.strip()       # gán lại thì ten mới đổi
print(len(ten))         # 3
```

Ký tự đặc biệt: `\n` là xuống dòng, `\t` là tab. Mỗi ký tự này viết bằng hai ký hiệu nhưng chỉ tính
là **một** ký tự: `len("a\nb")` bằng `3`.
'''),
    ],
    pitfalls=[
        r'''`input()` luôn trả về `str`: nhập `5` rồi tính `n * 2` sẽ ra `'55'`. Phải viết `int(input())`.''',
        r'''`int("2.5")` gây `ValueError`. Dữ liệu có thể là số thập phân thì dùng `float(input())`.''',
        r'''`input().split()` cho list **chuỗi**: `x, y = input().split()` rồi `x + y` là nối chuỗi (`'1020'`), không phải cộng số.''',
        r'''`print(a, b)` tự chèn một dấu cách và tự xuống dòng. Muốn bỏ thì dùng `sep=""`, `end=""`.''',
        r'''`round(3.5, 2)` in ra `3.5`, không phải `3.50`. Cần đúng 2 chữ số thập phân thì viết `f"{x:.2f}"`.''',
        r'''Chuỗi bất biến: `s[0] = "H"` gây `TypeError`, và `s.upper()` không đổi `s` nếu bạn không gán lại.''',
        r'''`s[a:b]` không gồm vị trí `b`; `s.find(x)` trả về `-1` (không phải lỗi) khi không tìm thấy.''',
    ],
    quiz=[
        dict(id="d02-q01", topic="io", type="concept",
             q="Người dùng gõ `42` rồi nhấn Enter. Giá trị mà `input()` trả về thuộc kiểu nào?",
             options=["str", "int", "float", "bool"], answer=0,
             stdin="42\n",
             check=r'''
print(type(input()).__name__)
''',
             explain=r'''`input()` luôn trả về chuỗi, ở đây là `"42"`. Python không tự đoán kiểu; muốn có số phải viết `int(input())`.'''),
        dict(id="d02-q02", topic="io", type="output",
             q="Người dùng nhập `5`. Đoạn code sau in ra gì?",
             code=r'''
n = input()
print(n * 2)
''',
             stdin="5\n",
             options=["55", "10", "5 5", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''`n` là chuỗi `"5"` nên `n * 2` là lặp chuỗi hai lần: `'55'`. Đây là lỗi "quên ép kiểu" trong slide; sửa bằng `n = int(input())`.'''),
        dict(id="d02-q03", topic="io", type="bug",
             q="Người dùng nhập `2.5`. Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
gia = int(input())
print(gia)
''',
             stdin="2.5\n",
             options=["Lỗi ValueError", "In ra: 2", "In ra: 2.5", "Lỗi TypeError"], answer=0,
             verify="error:ValueError",
             explain=r'''`int("2.5")` không chuyển được vì chuỗi không biểu diễn số nguyên, nên Python ném `ValueError`. `int(2.5)` (số thực) thì cho `2`, nhưng ở đây đầu vào là chuỗi. Dùng `float(input())`.'''),
        dict(id="d02-q04", topic="io", type="output",
             q="Người dùng nhập `10 20`. Đoạn code sau in ra gì?",
             code=r'''
x, y = input().split()
print(x + y)
''',
             stdin="10 20\n",
             options=["1020", "30", "10 20", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''`split()` trả về các **chuỗi** `"10"` và `"20"`, nên `+` là nối chuỗi: `'1020'`. Muốn ra 30 phải viết `int(x) + int(y)`.'''),
        dict(id="d02-q05", topic="io", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
print("A", "B", "C", sep="-")
print("X", end="")
print("Y")
''',
             options=["A-B-C\nXY", "A B C\nXY", "A-B-C\nX\nY", "A-B-C\nX Y"], answer=0, verify="stdout",
             explain=r'''`sep="-"` thay dấu cách giữa các đối số bằng dấu gạch. `end=""` bỏ ký tự xuống dòng nên `Y` được in ngay sau `X` trên cùng một dòng.'''),
        dict(id="d02-q06", topic="io", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
ten = "UET"
tuoi = 20
print("Tôi là {}, {} tuổi.".format(ten, tuoi))
''',
             options=["Tôi là UET, 20 tuổi.", "Tôi là {}, {} tuổi.", "Tôi là 20, UET tuổi.", "Lỗi TypeError"],
             answer=0, verify="stdout",
             explain=r'''`.format()` chèn các đối số vào các dấu `{}` theo đúng thứ tự: `ten` vào dấu thứ nhất, `tuoi` vào dấu thứ hai. Số được tự chuyển thành chuỗi nên không lỗi.'''),
        dict(id="d02-q07", topic="io", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
diem = 8.456
print(f"{diem:.2f}", round(diem, 1))
''',
             options=["8.46 8.5", "8.45 8.4", "8.46 8.46", "8.456 8.5"], answer=0, verify="stdout",
             explain=r'''`:.2f` làm tròn tới 2 chữ số thập phân: `8.46`. `round(diem, 1)` làm tròn tới 1 chữ số: `8.5`. Cả hai đều làm tròn chứ không cắt bỏ.'''),
        dict(id="d02-q08", topic="io", type="concept",
             q="Với `x = 3.5`, lệnh nào in ra đúng `3.50` (hai chữ số thập phân)?",
             options=['print(f"{x:.2f}")', "print(round(x, 2))", 'print("{x:.2f}")', "print(x, 2)"], answer=0,
             explain=r'''Chỉ f-string với `:.2f` mới giữ số 0 ở cuối. `round(x, 2)` vẫn in `3.5`. Chuỗi thiếu tiền tố `f` thì in nguyên văn `{x:.2f}`.'''),
        dict(id="d02-q09", topic="io", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "Python"
print(s[0], s[-1], s[1:4], s[::-1])
''',
             options=["P n yth nohtyP", "P n ytho nohtyP", "y n yth nohtyP", "P o yth nohtyP"],
             answer=0, verify="stdout",
             explain=r'''Chỉ số bắt đầu từ 0 nên `s[0]` là `P`; `s[-1]` là ký tự cuối `n`; `s[1:4]` lấy vị trí 1, 2, 3 (không gồm 4) là `yth`; `s[::-1]` đảo ngược chuỗi.'''),
        dict(id="d02-q10", topic="io", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
s = "hello"
s[0] = "H"
print(s)
''',
             options=["Lỗi TypeError", "In ra: Hello", "In ra: hello", "Lỗi IndexError"], answer=0,
             verify="error:TypeError",
             explain=r'''Chuỗi là bất biến nên không gán được vào `s[0]`; Python ném `TypeError`. Cách đúng là tạo chuỗi mới: `s = "H" + s[1:]`.'''),
        dict(id="d02-q11", topic="io", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "  Xin chao UET  "
t = s.strip().upper()
print(len(s), len(t), t)
''',
             options=["16 12 XIN CHAO UET", "12 12 XIN CHAO UET", "16 16 XIN CHAO UET", "16 12 Xin chao UET"],
             answer=0, verify="stdout",
             explain=r'''`strip()` trả về chuỗi **mới** đã bỏ 4 khoảng trắng ở hai đầu, còn `s` vẫn dài 16. `upper()` đổi tiếp chuỗi mới thành chữ hoa.'''),
        dict(id="d02-q12", topic="io", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
cau = "toi hoc lap trinh"
tu = cau.split()
print(len(tu), tu[1], "-".join(tu))
''',
             options=["4 hoc toi-hoc-lap-trinh", "4 toi toi-hoc-lap-trinh", "17 hoc toi-hoc-lap-trinh",
                      "4 hoc toi hoc lap trinh"],
             answer=0, verify="stdout",
             explain=r'''`split()` cho list 4 từ, `tu[1]` là từ thứ hai `hoc`. `"-".join(tu)` ghép các từ lại, chèn dấu gạch vào giữa.'''),
        dict(id="d02-q13", topic="io", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "banana"
print(s.count("a"), s.find("n"), s.find("x"), s.replace("a", "o"))
''',
             options=["3 2 -1 bonono", "3 3 -1 bonono", "3 2 0 bonono", "3 2 -1 bonana"],
             answer=0, verify="stdout",
             explain=r'''Có 3 chữ `a`. `find("n")` trả về chỉ số đầu tiên của `n` là 2 (đếm từ 0). Không tìm thấy thì `find` trả về `-1`. `replace` thay **mọi** chữ `a`.'''),
        dict(id="d02-q14", topic="io", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
a = "12"
b = "7"
print(a + b, int(a) + int(b), a.isdigit(), "1a".isdigit())
''',
             options=["127 19 True False", "19 19 True False", "127 19 True True", "127 127 True False"],
             answer=0, verify="stdout",
             explain=r'''`a + b` nối hai chuỗi thành `'127'`; ép sang `int` rồi cộng mới ra `19`. `isdigit()` chỉ đúng khi **mọi** ký tự là chữ số, nên `"1a"` cho `False`.'''),
        dict(id="d02-q15", topic="io", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "ab\ncd"
print(len(s))
print(s)
''',
             options=["5\nab\ncd", "6\nab\ncd", "5\nab\\ncd", "6\nab\\ncd"], answer=0, verify="stdout",
             explain=r'''`\n` là **một** ký tự xuống dòng, nên chuỗi dài 5 và khi in sẽ tách thành hai dòng `ab` và `cd`.'''),
        dict(id="d02-q16", topic="io", type="fill",
             q="Chương trình đọc một dòng gồm nhiều số nguyên cách nhau bởi dấu cách rồi in tổng của chúng. Cần điền gì vào `___`?",
             code=r'''
ds = [___ for x in input().split()]
print(sum(ds))
''',
             options=["int(x)", "x", "str(x)", "input(x)"], answer=0,
             explain=r'''`input().split()` cho list các chuỗi. Phải ép từng phần tử sang số bằng `int(x)` thì `sum` mới cộng được; để nguyên `x` sẽ gặp `TypeError`.'''),
        dict(id="d02-q17", topic="io", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
ten = "An"
diem = 9
print(f"{diem:<3}|{ten:>5}|{diem / 2:.1f}")
''',
             options=["9  |   An|4.5", "  9|An   |4.5", "9  |   An|4", "9|An|4.5"], answer=0, verify="stdout",
             explain=r'''`:<3` căn trái trong 3 ký tự (`9` rồi 2 dấu cách), `:>5` căn phải trong 5 ký tự (3 dấu cách rồi `An`), `:.1f` in một chữ số thập phân: `4.5`.'''),
    ],
    exercises=[
        dict(id="d02-e01", topic="io", level=1, mode="stdin",
             title="Lời chào và tuổi",
             recap=r'''
`input()` đọc **một dòng** người dùng gõ và luôn trả về **chuỗi** (`str`), kể cả khi người dùng gõ
số. Muốn tính toán phải ép kiểu: `int(input())`, `float(input())`.

f-string chèn giá trị vào chuỗi: `f"Xin chào {ten}!"`. Mọi thứ trong `{ }` được tính rồi đổi thành chữ.
''',
             example=r'''
Đọc tên một môn học và số tín chỉ, in ra số tiết học (mỗi tín chỉ 15 tiết):

```python
mon = input()                 # ví dụ: Tư duy tính toán
tin_chi = int(input())        # ví dụ: 5   (ép kiểu vì input() trả về chuỗi)
print(f"Môn {mon} có {tin_chi * 15} tiết.")
# Môn Tư duy tính toán có 75 tiết.
```

Nếu quên `int(...)` thì `tin_chi * 15` là lặp chuỗi `"5"` mười lăm lần, chứ không phải phép nhân.
''',
             statement=r'''
Viết chương trình đọc họ tên và năm sinh của một người, rồi in lời chào kèm số tuổi tính đến năm 2026.

**Input:** dòng 1 là họ tên (có thể gồm nhiều từ); dòng 2 là năm sinh (số nguyên).

**Output:** đúng một dòng có dạng `Xin chào <họ tên>! Năm 2026 bạn <tuổi> tuổi.`

Ví dụ, với input

```text
Nguyễn Văn An
2008
```

chương trình in ra

```text
Xin chào Nguyễn Văn An! Năm 2026 bạn 18 tuổi.
```

Lưu ý: dùng `input()` **không kèm lời nhắc**.
''',
             starter=r'''
ten = input()

# Viết code của bạn ở đây: đọc năm sinh, tính tuổi, in lời chào
''',
             solution=r'''
ten = input()
nam_sinh = int(input())      # input() trả về chuỗi nên phải ép sang int

tuoi = 2026 - nam_sinh
print(f"Xin chào {ten}! Năm 2026 bạn {tuoi} tuổi.")
''',
             hints=["Dòng thứ hai là số: đọc bằng `int(input())`.",
                    "Tuổi bằng `2026 - nam_sinh`.",
                    "Dùng f-string để ghép: `f\"Xin chào {ten}! Năm 2026 bạn {tuoi} tuổi.\"`"],
             tests=[dict(stdin="Nguyễn Văn An\n2008\n", stdout="Xin chào Nguyễn Văn An! Năm 2026 bạn 18 tuổi.\n"),
                    dict(stdin="Lê Thị Bình\n2000\n", stdout="Xin chào Lê Thị Bình! Năm 2026 bạn 26 tuổi.\n"),
                    dict(stdin="Chi\n2026\n", stdout="Xin chào Chi! Năm 2026 bạn 0 tuổi.\n"),
                    dict(stdin="UET\n2004\n", stdout="Xin chào UET! Năm 2026 bạn 22 tuổi.\n"),
                    dict(stdin="Minh Anh\n1999\n", stdout="Xin chào Minh Anh! Năm 2026 bạn 27 tuổi.\n")]),
        dict(id="d02-e02", topic="io", level=2, mode="function",
             title="Chuẩn hoá họ tên",
             recap=r'''
`s.split()` (không đối số) tách chuỗi theo **mọi** khoảng trắng và tự bỏ khoảng trắng thừa, kết quả
là list các từ. `" ".join(ds)` làm ngược lại: ghép list các chuỗi, chèn một dấu cách vào giữa.

Chuỗi **bất biến**: các phương thức như `upper()`, `lower()` trả về chuỗi **mới**, không sửa chuỗi
cũ. `tu[0]` là ký tự đầu, `tu[1:]` là phần còn lại từ vị trí 1.
''',
             example=r'''
Viết hoa toàn bộ chữ cái đầu của mỗi từ để tạo chữ viết tắt:

```python
def viet_tat(s):
    chu_dau = []
    for tu in s.split():              # "  dai  hoc cong nghe " -> ['dai', 'hoc', 'cong', 'nghe']
        chu_dau.append(tu[0].upper())
    return "".join(chu_dau)

print(viet_tat("  dai  hoc cong nghe "))   # DHCN
```

`split()` lo phần khoảng trắng lộn xộn, vòng lặp xử lý từng từ, `join` ghép kết quả lại.
''',
             statement=r'''
Dữ liệu họ tên do người dùng gõ thường lộn xộn: thừa khoảng trắng, viết hoa tuỳ tiện.

Viết hàm `chuan_hoa_ten(s)` trả về chuỗi họ tên đã chuẩn hoá:

- không còn khoảng trắng ở đầu và cuối;
- các từ cách nhau đúng **một** dấu cách;
- mỗi từ viết hoa chữ cái đầu, các chữ còn lại viết thường.

Ví dụ: `chuan_hoa_ten("  nguYỄn   văn  AN ")` trả về `"Nguyễn Văn An"`.

Chuỗi rỗng hoặc chỉ gồm khoảng trắng thì trả về chuỗi rỗng `""`.
''',
             starter=r'''
def chuan_hoa_ten(s):
    """Trả về họ tên đã chuẩn hoá.

    Tham số:
        s (str): họ tên do người dùng gõ.
    Trả về:
        str: các từ cách nhau một dấu cách, mỗi từ viết hoa chữ đầu.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def chuan_hoa_ten(s):
    """Trả về họ tên đã chuẩn hoá."""
    cac_tu = s.split()                 # tách theo khoảng trắng, tự bỏ khoảng trắng thừa
    ket_qua = []
    for tu in cac_tu:
        ket_qua.append(tu[0].upper() + tu[1:].lower())
    return " ".join(ket_qua)
''',
             hints=["`s.split()` không có đối số sẽ tách theo khoảng trắng và tự bỏ mọi khoảng trắng thừa.",
                    "Với mỗi từ `tu`: chữ đầu là `tu[0].upper()`, phần còn lại là `tu[1:].lower()`.",
                    "Gom các từ đã sửa vào một list rồi ghép lại bằng `\" \".join(...)`."],
             tests=[dict(call='chuan_hoa_ten("  nguYỄn   văn  AN ")', expect="'Nguyễn Văn An'"),
                    dict(call='chuan_hoa_ten("an")', expect="'An'"),
                    dict(call='chuan_hoa_ten("TRẦN THỊ B")', expect="'Trần Thị B'"),
                    dict(call='chuan_hoa_ten("le  minh   chau")', expect="'Le Minh Chau'"),
                    dict(call='chuan_hoa_ten("")', expect="''"),
                    dict(call='chuan_hoa_ten("    ")', expect="''")]),
        dict(id="d02-e03", topic="io", level=3, mode="stdin",
             title="Hoá đơn hiệu sách",
             recap=r'''
Một dòng có nhiều giá trị cách nhau bởi dấu cách: `a, b, c = input().split()` tách thành ba **chuỗi**;
ép kiểu từng cái trước khi tính.

f-string định dạng số thực: `f"{x:.2f}"` in `x` với đúng 2 chữ số thập phân (`5` thành `5.00`).

**Mẫu tích luỹ**: khởi tạo `tong = 0` trước vòng lặp, cộng dồn trong vòng lặp, in sau vòng lặp.
''',
             example=r'''
Đọc `n` rồi `n` dòng `<tên> <điểm>`, in điểm trung bình với 1 chữ số thập phân:

```python
n = int(input())
tong = 0
for i in range(n):
    ten, diem = input().split()        # hai chuỗi, ví dụ "An", "8.5"
    tong = tong + float(diem)          # ép kiểu trước khi cộng
print(f"Trung bình: {tong / n:.1f}")
```

Với input `2`, `An 8.5`, `Binh 7` chương trình in `Trung bình: 7.8`.
''',
             statement=r'''
Đây là bài toán thu ngân hiệu sách trong slide Bài 3: tính thành tiền từng mục và tổng tiền hoá đơn.

**Input:**

- Dòng 1: số nguyên `n` (`n` ≥ 0) là số mục trong hoá đơn.
- `n` dòng tiếp theo, mỗi dòng gồm `<tên> <số lượng> <đơn giá>` cách nhau bởi dấu cách. Tên là một
  từ không chứa dấu cách, số lượng là số nguyên, đơn giá là số thực.

**Output:**

- `n` dòng, mỗi dòng có dạng `<tên>: <thành tiền>`, với thành tiền = số lượng × đơn giá.
- Dòng cuối: `Tổng: <tổng tiền>`.

Mọi số tiền in với **đúng 2 chữ số thập phân**.

Ví dụ, với input

```text
2
BookA 1 10.0
BookB 2 2.5
```

chương trình in ra

```text
BookA: 10.00
BookB: 5.00
Tổng: 15.00
```
''',
             starter=r'''
n = int(input())
tong = 0

# Viết code của bạn ở đây: lặp n lần, mỗi lần đọc một dòng, tính và in thành tiền

''',
             solution=r'''
n = int(input())
tong = 0

for i in range(n):
    ten, so_luong, don_gia = input().split()      # ba chuỗi
    thanh_tien = int(so_luong) * float(don_gia)   # ép kiểu trước khi tính
    tong = tong + thanh_tien
    print(f"{ten}: {thanh_tien:.2f}")

print(f"Tổng: {tong:.2f}")
''',
             hints=["Mỗi dòng có đúng ba phần: `ten, so_luong, don_gia = input().split()`.",
                    "Cả ba đều là chuỗi. Ép `int(so_luong)` và `float(don_gia)` rồi mới nhân.",
                    "In 2 chữ số thập phân bằng `f\"{thanh_tien:.2f}\"`; cộng dồn `tong` trong vòng lặp và in sau vòng lặp."],
             tests=[dict(stdin="2\nBookA 1 10.0\nBookB 2 2.5\n", stdout="BookA: 10.00\nBookB: 5.00\nTổng: 15.00\n"),
                    dict(stdin="1\nVo 10 4.5\n", stdout="Vo: 45.00\nTổng: 45.00\n"),
                    dict(stdin="3\nToan 3 12.5\nLy 4 0.25\nHoa 2 19.99\n",
                         stdout="Toan: 37.50\nLy: 1.00\nHoa: 39.98\nTổng: 78.48\n"),
                    dict(stdin="0\n", stdout="Tổng: 0.00\n"),
                    dict(stdin="2\nBut 0 5.0\nThuoc 7 3\n", stdout="But: 0.00\nThuoc: 21.00\nTổng: 21.00\n")]),
    ],
)
