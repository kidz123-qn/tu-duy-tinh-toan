DAY = dict(
    day=23,
    theory=[
        dict(h="Lỗi cú pháp và ngoại lệ", md=r'''
Chương trình có thể hỏng ở hai thời điểm khác nhau: trước khi chạy và trong khi chạy.

**Lỗi cú pháp** (syntax error) xảy ra khi mã vi phạm ngữ pháp của Python: thiếu dấu `:`, thiếu
ngoặc, thụt lề sai. Trước khi chạy, Python đọc qua **toàn bộ** tệp; bộ phận làm việc này gọi là
parser. Lỗi cú pháp được **parser phát hiện trước khi chương trình chạy**, nên chỉ thiếu một ký
hiệu là không dòng nào được thực thi, kể cả những dòng đúng nằm phía trên.

```python
while True
    print("Hello world")
# SyntaxError: expected ':'
```

**Ngoại lệ** (exception) là lỗi được phát hiện **khi đang chạy**: mã đúng ngữ pháp, nhưng tới một
lệnh nào đó thì Python không thực hiện được. Nó làm gián đoạn luồng thực thi bình thường của chương
trình: các lệnh phía trước đã chạy xong, còn lệnh gây lỗi và mọi lệnh sau nó thì không.

```python
print("Bước 1")        # chạy bình thường
print(10 / 0)          # ZeroDivisionError: chương trình dừng ở đây
print("Bước 2")        # không bao giờ chạy
```

| | Lỗi cú pháp | Ngoại lệ |
|---|---|---|
| Phát hiện lúc nào | Trước khi chạy | Trong khi chạy, đúng tại lệnh gây lỗi |
| Các lệnh phía trên | Không lệnh nào chạy | Đã chạy xong |
| Cách đối phó | Phải sửa code | Có thể bắt bằng `try/except` |

Một hàm đúng cú pháp kết thúc theo một trong hai cách:

| Kiểu kết thúc | Dấu hiệu | Ý nghĩa |
|---|---|---|
| Bình thường | `return` | Trả về một giá trị; không có `return` thì tự trả về `None` |
| Bất thường | Exception | Hàm dừng trước khi chạy hết; ngoại lệ được "ném" ra (một số ngôn ngữ gọi là throw) |

Kết thúc bất thường thì hàm **không trả về gì cả**, kể cả `None`: nơi gọi nhận lấy chính ngoại lệ đó.
'''),
        dict(h="Các ngoại lệ thường gặp", md=r'''
Mỗi ngoại lệ có một **tên loại** cho biết chuyện gì đã sai. Thuộc các tên dưới đây thì nhìn thông
báo lỗi là biết phải tìm ở đâu.

| Ngoại lệ | Khi nào gặp | Ví dụ |
|---|---|---|
| `ZeroDivisionError` | Chia cho 0 | `10 / 0` |
| `IndexError` | Chỉ số vượt phạm vi danh sách | `[1, 2, 3][5]` |
| `KeyError` | Key không có trong dict | `{"An": 9}["Bình"]` |
| `ValueError` | Đúng kiểu nhưng giá trị không hợp lệ | `int("abc")`, `int("2.5")` |
| `TypeError` | Thao tác trên kiểu không tương thích | `"Tuổi: " + 18` |
| `NameError` | Dùng tên chưa được định nghĩa | `print(x)` khi chưa có `x` |
| `FileNotFoundError` | Mở để đọc một tệp không tồn tại | `open("khong_co.txt")` |

Hai cặp dễ lẫn:

- `ValueError` và `TypeError`: `int("abc")` nhận đúng kiểu (một chuỗi) nhưng nội dung chuỗi không
  đổi được thành số, nên là `ValueError`. Còn `"Tuổi: " + 18` sai ngay từ kiểu (chuỗi cộng với số),
  nên là `TypeError`.
- `IndexError` và `KeyError`: cùng là lấy thứ không có bằng `[ ]`, nhưng list báo `IndexError`, còn
  dict báo `KeyError`.

Ví dụ: `divide(10, 0)` dưới đây làm chương trình dừng với `ZeroDivisionError`, lệnh `print` không bao giờ chạy.

```python
def divide(a, b):
    return a / b

res = divide(10, 0)
print(res)
```

Dòng cuối của thông báo lỗi là `ZeroDivisionError: division by zero`: tên loại ngoại lệ đứng trước,
mô tả đứng sau.
'''),
        dict(h="Chặn lỗi bằng if và try/except", md=r'''
Ngoại lệ không nhất thiết làm chương trình dừng. Có hai cách để chương trình tự lo liệu tình huống xấu.

**Cách thứ nhất** là dùng `if` kiểm tra trước khi làm: `if b == 0:` thì báo lỗi và `return None`,
không thực hiện phép chia. Nhưng `if` không phải lúc nào cũng đủ: muốn kiểm tra "chuỗi này có phải
số nguyên không" thì cần một hàm kiểu `is_int()` mà Python không có sẵn.

**Cách tổng quát hơn** là **cứ thử, có lỗi thì xử lý**. Đặt các lệnh có thể gây lỗi vào khối `try`,
và viết việc cần làm khi có lỗi vào khối `except`:

```python
try:
    guess = input("Nhập một số nguyên: ")
    num = int(guess)                  # có thể ném ValueError
    print("Số vừa nhập là", num)
except:
    print("Lỗi! Đó không phải số nguyên")
print("Xong.")
```

| | Nhập `5` | Nhập `abc` |
|---|---|---|
| `num = int(guess)` | chạy bình thường | ném ngoại lệ |
| `print` trong `try` | chạy | **bị bỏ qua** |
| Khối `except` | **bị bỏ qua** | chạy |
| `print("Xong.")` | chạy | chạy |
| Màn hình | `Số vừa nhập là 5` rồi `Xong.` | `Lỗi! Đó không phải số nguyên` rồi `Xong.` |

Quy tắc rút ra:

- Ngay khi một lệnh trong `try` ném ngoại lệ, **phần còn lại của `try` bị bỏ qua** và Python nhảy
  xuống `except`. Nó không quay lại `try` để chạy nốt.
- Các lệnh trong `try` đứng **trước** lệnh gây lỗi thì đã chạy xong và vẫn giữ tác dụng.
- Không có ngoại lệ thì khối `except` bị bỏ qua.

Trong cả hai trường hợp chương trình không bị dừng và chạy tiếp lệnh sau khối `try/except`.
'''),
        dict(h="Bắt theo loại và ngoại lệ lan truyền", md=r'''
`except:` trần bắt **mọi** loại ngoại lệ, kể cả những lỗi ta không lường tới. Thường thì ta ghi rõ
loại muốn bắt ngay sau chữ `except`. Có thể viết nhiều nhánh `except`, mỗi nhánh cho một loại ngoại
lệ; nhánh `except:` trần là nhánh mặc định.

```python
try:
    num = int(input('? '))
except ValueError:
    print('Không phải số nguyên')
except TypeError:
    print('Sai kiểu dữ liệu')
except:
    print('Lỗi khác')
```

Giống chuỗi `if – elif – else`, Python xét các nhánh từ trên xuống và chạy nhánh `except` **đầu tiên
khớp** với loại ngoại lệ, chỉ một nhánh. Nhập `abc` thì `int` ném `ValueError`, nhánh đầu khớp, in
`Không phải số nguyên`.

Nếu không nhánh nào khớp và cũng không có nhánh mặc định thì ngoại lệ **không được xử lý**: nó **lan
truyền** (propagate), tức bị "đẩy lên" khung (frame) kế tiếp trên call stack để tìm nơi bắt. Nói
cách khác, hàm đang chạy dừng ngay và ngoại lệ được chuyển về **nơi đã gọi hàm đó**; nơi gọi không
bắt thì chuyển tiếp lên nơi gọi của nó. Không nơi nào bắt thì chương trình kết thúc với lỗi.

```python
def str_to_int(s):
    return int(s)

def func1():
    try:
        num = str_to_int('apple')     # ValueError phát sinh trong str_to_int
        print(num + 1)
    except IOError:                   # chỉ bắt IOError nên không khớp
        print('Not a number')

func1()                               # chương trình dừng với ValueError
```

Đường đi của ngoại lệ:

1. `int('apple')` ném `ValueError` bên trong `str_to_int`. Hàm này không có `try` nên dừng ngay,
   ngoại lệ lan về `func1`.
2. Trong `func1`, lời gọi gây lỗi nằm trong `try`, nhưng nhánh duy nhất chỉ bắt `IOError`: không
   khớp. `func1` cũng dừng, ngoại lệ lan tiếp ra dòng `func1()`.
3. Ở ngoài cùng không có `try` nào, nên chương trình kết thúc với `ValueError`. Không có gì được in.

Nếu sửa `except IOError` thành `except ValueError` thì ngoại lệ bị bắt ở bước 2 và chương trình in
`Not a number`.
'''),
        dict(h="finally: phần dọn dẹp luôn chạy", md=r'''
Có những việc phải làm **dù có lỗi hay không**, ví dụ đóng tệp đã mở. Viết chúng vào khối `finally`,
đặt sau các nhánh `except`.

```python
def divide(a, b):
    try:
        result = a / b
        print("Result is", result)
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    finally:
        print("Cleaning up and completing")

res = divide(10, 0)
print(res)
```

```text
Error: Cannot divide by zero.
Cleaning up and completing
None
```

Thứ tự chạy của `divide(10, 0)`:

1. `a / b` ném `ZeroDivisionError`, lệnh `print` còn lại trong `try` bị bỏ qua.
2. Nhánh `except ZeroDivisionError` khớp, in dòng `Error`.
3. Khối `finally` chạy, in dòng `Cleaning up`.
4. Dòng cuối là `None` vì hàm không có `return`.

Còn `divide(10, 2)` in `Result is 5.0`, bỏ qua `except`, rồi **vẫn** in dòng `Cleaning up`.

Khối `finally` **luôn chạy**:

| Tình huống | Thứ tự |
|---|---|
| `try` không có lỗi | `try` → `finally` |
| Có lỗi và có nhánh `except` khớp | `try` tới chỗ lỗi → `except` → `finally` |
| Có lỗi nhưng không được bắt | `try` tới chỗ lỗi → `finally` → ngoại lệ lan truyền tiếp |

Ngay cả khi trong `try` có lệnh `return`, khối `finally` vẫn chạy xong rồi hàm mới trả về.

Vì vậy `finally` dùng để giải phóng tài nguyên: đóng tệp, ngắt kết nối mạng, giải phóng bộ nhớ hoặc lock.
'''),
        dict(h="raise: chủ động ném ngoại lệ", md=r'''
Ngoại lệ có thể do Python tự ném (ví dụ hàm dựng sẵn `int()` ném `ValueError`), hoặc do **ta chủ
động ném** bằng `raise` trong hàm của mình, khi hàm nhận ra nó không thể làm đúng việc được giao.
Cú pháp là `raise LoạiNgoạiLệ("thông báo")`. Dùng `raise` để:

- báo hiệu đầu vào không hợp lệ hoặc lỗi logic;
- dừng thực thi khi có vấn đề quan trọng;
- ép việc xử lý lỗi trở nên rõ ràng và có chủ đích: nơi gọi không thể lờ ngoại lệ đi, hoặc bắt nó,
  hoặc chương trình dừng.

```python
def check_password(pwd):
    if len(pwd) < 6:
        raise ValueError("Mật khẩu phải dài ít nhất 6 ký tự.")
    if pwd.isalpha() or pwd.isdigit():
        raise ValueError("Mật khẩu phải có cả chữ và số.")
    print("Mật khẩu hợp lệ!")

try:
    check_password("abc12")
except ValueError as e:
    print("Mật khẩu không hợp lệ:", e)
```

Lần theo lời gọi `check_password("abc12")`:

1. Chuỗi dài 5 ký tự, ngắn hơn 6, nên lệnh `raise` đầu tiên chạy. Hàm **dừng ngay**: sau `raise`,
   phần còn lại của hàm không chạy nữa.
2. Ngoại lệ lan về nơi gọi. Lời gọi nằm trong `try` và nhánh `except ValueError` khớp.
3. `except ValueError as e` gán đối tượng ngoại lệ vào biến `e`; in `e` ra sẽ được thông báo đã
   truyền cho `raise`.

```text
Mật khẩu không hợp lệ: Mật khẩu phải dài ít nhất 6 ký tự.
```

`raise` giống `return` ở chỗ kết thúc hàm ngay, nhưng ý nghĩa thì ngược nhau:

| | `return` | `raise` |
|---|---|---|
| Hàm kết thúc | Bình thường | Bất thường |
| Nơi gọi | Nhận giá trị rồi chạy tiếp | Phải bắt bằng `try/except`, không thì cũng dừng |

> ⚠️ Viết `return ValueError("...")` thì **không** ném ngoại lệ. Hàm trả về đối tượng lỗi như một
> giá trị bình thường, nơi gọi chạy tiếp mà không biết có lỗi.
'''),
    ],
    pitfalls=[
        r'''Khi một lệnh trong `try` gây lỗi, các lệnh **còn lại của `try`** bị bỏ qua và không bao giờ được quay lại chạy.''',
        r'''`except` sai loại thì không bắt được: `except IOError` không bắt `ValueError`, ngoại lệ vẫn lan truyền và chương trình vẫn dừng.''',
        r'''`int("2.5")` và `int("abc")` gây `ValueError` (đúng kiểu `str` nhưng giá trị không hợp lệ), còn `"a" + 1` gây `TypeError`. Đừng nhầm hai loại này.''',
        r'''`finally` chạy cả khi không có lỗi lẫn khi lỗi không được bắt. Nó không "bắt" ngoại lệ, chỉ dọn dẹp.''',
        r'''Hàm chỉ `print` thông báo trong `except` mà không `return` gì thì trả về `None`; in kết quả của hàm sẽ thấy `None`.''',
        r'''Lỗi cú pháp không bắt được bằng `try/except` trong cùng tệp, vì parser đã dừng trước khi bất kỳ dòng nào chạy.''',
        r'''`except:` trần bắt mọi ngoại lệ, kể cả lỗi bạn không lường tới, nên dễ che mất bug. Khi biết rõ loại lỗi thì ghi rõ loại, ví dụ `except ValueError:`.''',
    ],
    quiz=[
        dict(id="d23-q01", topic="exc", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def lay_phan_tu(lst, idx):
    try:
        return lst[idx]
    except:
        return 'Ngoài phạm vi'

print('Dòng này có chạy không?')
print(lay_phan_tu([10, 20, 30], 7))
''',
             options=["Dòng này có chạy không?\nNgoài phạm vi",
                      "Ngoài phạm vi\nDòng này có chạy không?",
                      "Dòng này có chạy không?\nNone",
                      "Ngoài phạm vi"],
             answer=0, verify="stdout",
             explain=r'''Lệnh `print` đầu chạy bình thường. Sau đó `lst[7]` ném `IndexError` ngay trong `try`, nhánh `except` bắt được và trả về chuỗi `'Ngoài phạm vi'`. Đây là câu hỏi `get_item` trong slide.'''),
        dict(id="d23-q02", topic="exc", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def chia(a, b):
    try:
        kq = a / b
        print("Kết quả:", kq)
    except ZeroDivisionError:
        print("Lỗi: chia cho 0")
    finally:
        print("Dọn dẹp")

x = chia(8, 0)
print(x)
''',
             options=["Lỗi: chia cho 0\nDọn dẹp\nNone", "Lỗi: chia cho 0\nNone",
                      "Lỗi: chia cho 0\nDọn dẹp", "Dọn dẹp\nLỗi: chia cho 0\nNone"],
             answer=0, verify="stdout",
             explain=r'''`8 / 0` ném `ZeroDivisionError` nên lệnh `print("Kết quả:", kq)` bị bỏ qua, nhánh `except` chạy, rồi tới `finally`. Hàm không có `return` nên `x` là `None`.'''),
        dict(id="d23-q03", topic="exc", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
try:
    n = int("12")
    print("A")
except ValueError:
    print("B")
finally:
    print("C")
print("D")
''',
             options=["A\nC\nD", "A\nD", "A\nB\nC\nD", "B\nC\nD"], answer=0, verify="stdout",
             explain=r'''`int("12")` không gây lỗi nên `try` chạy hết và nhánh `except` bị bỏ qua. `finally` luôn chạy, kể cả khi không có lỗi, rồi chương trình đi tiếp tới `print("D")`.'''),
        dict(id="d23-q04", topic="exc", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
try:
    print("1")
    x = int("abc")
    print("2")
except ValueError:
    print("3")
print("4")
''',
             options=["1\n3\n4", "1\n2\n3\n4", "3\n4", "1\n3"], answer=0, verify="stdout",
             explain=r'''Lệnh `print("1")` chạy trước khi có lỗi. `int("abc")` ném `ValueError` nên phần còn lại của `try` (lệnh `print("2")`) bị bỏ qua. Sau khi `except` xử lý xong, chương trình chạy tiếp bình thường.'''),
        dict(id="d23-q05", topic="exc", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
def doi_so(s):
    return int(s)

def chay():
    try:
        n = doi_so('táo')
        print(n + 1)
    except IOError:
        print('Không phải số')

chay()
''',
             options=["Chương trình dừng với lỗi ValueError", "In ra: Không phải số",
                      "Chương trình dừng với lỗi IOError", "In ra: None"],
             answer=0, verify="error:ValueError",
             explain=r'''`int('táo')` ném `ValueError`. Nhánh `except IOError` không khớp loại nên ngoại lệ không được xử lý, nó lan truyền ra khỏi `chay()` và làm chương trình dừng.'''),
        dict(id="d23-q06", topic="exc", type="concept",
             q="Lỗi cú pháp (ví dụ thiếu dấu `:` sau `while True`) được phát hiện vào lúc nào?",
             options=["Bởi parser, trước khi chương trình bắt đầu chạy",
                      "Khi luồng thực thi đi tới đúng dòng bị sai",
                      "Chỉ khi dòng đó nằm trong khối `try`",
                      "Sau khi chương trình chạy xong toàn bộ"],
             answer=0,
             explain=r'''Lỗi cú pháp vi phạm ngữ pháp của Python nên parser phát hiện trước khi chạy; không dòng nào được thực thi. Ngoại lệ thì khác: chỉ xuất hiện khi đang chạy.'''),
        dict(id="d23-q07", topic="exc", type="concept",
             q="Lệnh `int('3.5')` gây ra ngoại lệ nào?",
             options=["ValueError", "TypeError", "ZeroDivisionError", "IndexError"], answer=0,
             check=r'''
try:
    int('3.5')
except Exception as e:
    print(type(e).__name__)
''',
             explain=r'''Đối số là chuỗi, đúng kiểu mà `int()` chấp nhận, nhưng nội dung `'3.5'` không phải số nguyên hợp lệ: đó là `ValueError`. `TypeError` chỉ xảy ra khi sai kiểu, ví dụ `int([1, 2])`.'''),
        dict(id="d23-q08", topic="exc", type="concept",
             q="Biểu thức nào sau đây gây `TypeError`?",
             options=['`"Điểm: " + 9`', '`int("chín")`', '`[1, 2][2]`', '`10 / 0`'], answer=0,
             explain=r'''Cộng `str` với `int` là thao tác trên kiểu không tương thích: `TypeError`. Ba phương án còn lại lần lượt gây `ValueError`, `IndexError` và `ZeroDivisionError`.'''),
        dict(id="d23-q09", topic="exc", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def thu(x):
    try:
        return 10 / int(x)
    except ValueError:
        return "không phải số"
    except ZeroDivisionError:
        return "chia cho 0"
    except:
        return "lỗi khác"

print(thu("0"), thu("hai"), thu(None), sep=" | ")
''',
             options=["chia cho 0 | không phải số | lỗi khác",
                      "chia cho 0 | không phải số | không phải số",
                      "lỗi khác | không phải số | lỗi khác",
                      "không phải số | không phải số | lỗi khác"],
             answer=0, verify="stdout",
             explain=r'''`int("0")` hợp lệ nhưng `10 / 0` ném `ZeroDivisionError`. `int("hai")` ném `ValueError`. `int(None)` sai kiểu nên ném `TypeError`, không khớp hai nhánh đầu và rơi vào nhánh `except:` mặc định.'''),
        dict(id="d23-q10", topic="exc", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def kiem_tra_tuoi(tuoi):
    if tuoi < 0:
        raise ValueError("Tuổi không được âm")
    return tuoi

try:
    kiem_tra_tuoi(-5)
    print("Hợp lệ")
except ValueError as e:
    print("Lỗi:", e)
''',
             options=["Lỗi: Tuổi không được âm", "Hợp lệ", "Hợp lệ\nLỗi: Tuổi không được âm",
                      "Lỗi: ValueError"],
             answer=0, verify="stdout",
             explain=r'''`raise` ném `ValueError` kèm thông báo, hàm dừng ngay nên `print("Hợp lệ")` bị bỏ qua. `as e` gán ngoại lệ vào `e`; in `e` ra chính là thông báo đã truyền cho `raise`.'''),
        dict(id="d23-q11", topic="exc", type="concept",
             q="Vì sao khối `finally` thường được dùng để đóng tệp hoặc ngắt kết nối?",
             options=["Vì nó luôn chạy, dù `try` có lỗi hay không và dù lỗi có được bắt hay không",
                      "Vì nó chỉ chạy khi khối `try` không có lỗi",
                      "Vì nó bắt được mọi ngoại lệ chưa có nhánh `except` riêng",
                      "Vì nó chạy trước khối `try` để chuẩn bị tài nguyên"],
             answer=0,
             explain=r'''`finally` bảo đảm thao tác dọn dẹp luôn diễn ra trong mọi tình huống. Nó không bắt ngoại lệ; việc bắt là của `except`.'''),
        dict(id="d23-q12", topic="exc", type="concept",
             q="Theo slide, một hàm đúng cú pháp có thể kết thúc thực thi theo những cách nào?",
             options=["Bình thường bằng `return` (không có thì trả về `None`), hoặc bất thường do ngoại lệ",
                      "Chỉ bằng lệnh `return`",
                      "Bằng `return` hoặc bằng `print`",
                      "Bình thường bằng `finally`, hoặc bất thường bằng `break`"],
             answer=0,
             explain=r'''Hai cách: kết thúc bình thường (gặp `return`, hoặc chạy hết thân hàm và tự trả về `None`) và kết thúc bất thường (ngoại lệ được ném, hàm dừng trước khi chạy hết).'''),
        dict(id="d23-q13", topic="exc", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
def trong():
    try:
        return [1, 2][5]
    finally:
        print("finally trong")

def ngoai():
    try:
        trong()
        print("sau trong")
    except IndexError:
        print("bắt ở ngoài")

ngoai()
''',
             options=["finally trong\nbắt ở ngoài", "bắt ở ngoài\nfinally trong",
                      "finally trong\nsau trong", "bắt ở ngoài"],
             answer=0, verify="stdout",
             explain=r'''`trong()` không có `except` nên `IndexError` không được bắt ở đó, nhưng `finally` vẫn chạy trước. Sau đó ngoại lệ lan truyền lên khung của `ngoai()`, nơi có `except IndexError` bắt được; `print("sau trong")` bị bỏ qua.'''),
        dict(id="d23-q14", topic="exc", type="concept",
             q="Theo slide, vì sao lập trình viên chủ động dùng `raise` trong hàm của mình?",
             options=["Để báo hiệu đầu vào không hợp lệ hoặc lỗi logic một cách rõ ràng, có chủ đích",
                      "Để chương trình bỏ qua lỗi và chạy tiếp như không có gì",
                      "Để chương trình chạy nhanh hơn",
                      "Để tắt mọi thông báo lỗi của Python"],
             answer=0,
             explain=r'''`raise` dùng để báo hiệu đầu vào sai hoặc lỗi logic, dừng thực thi khi có vấn đề quan trọng, và ép việc xử lý lỗi trở nên rõ ràng. Nó không che lỗi mà làm lỗi lộ ra sớm.'''),
        dict(id="d23-q15", topic="exc", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
diem = {"An": 9}
try:
    print(diem["Bình"])
except KeyError:
    print("Không có")
except:
    print("Lỗi khác")
''',
             options=["Không có", "Lỗi khác", "None", "Không có\nLỗi khác"], answer=0, verify="stdout",
             explain=r'''Truy cập key không tồn tại ném `KeyError`. Python chạy nhánh `except` đầu tiên khớp và chỉ chạy một nhánh, nên nhánh mặc định không chạy thêm.'''),
    ],
    exercises=[
        dict(id="d23-e01", topic="exc", level=1, mode="function",
             title="Chia an toàn",
             recap=r'''
**Ngoại lệ** (exception) là lỗi phát hiện khi chương trình **đang chạy**, ví dụ chia cho 0 gây
`ZeroDivisionError`. Nếu không ai bắt, chương trình dừng.

```python
try:
    <các lệnh có thể gây lỗi>
except TênNgoạiLệ:
    <xử lý khi lỗi đó xảy ra>
```

Khi một lệnh trong `try` gây lỗi, **phần còn lại của `try` bị bỏ qua** và Python nhảy sang nhánh
`except` khớp loại lỗi. `return` đặt trong `try` hay `except` đều kết thúc hàm như bình thường.
''',
             example=r'''
Lấy phần tử thứ `i` của list, trả về `None` nếu chỉ số vượt phạm vi:

```python
def lay_phan_tu(ds, i):
    try:
        return ds[i]            # có thể gây IndexError
    except IndexError:
        return None             # không cho chương trình dừng

print(lay_phan_tu([4, 5, 6], 1))    # 5
print(lay_phan_tu([4, 5, 6], 9))    # None
```

Bài dưới đây dùng đúng khung này, chỉ khác phép toán có thể gây lỗi và loại ngoại lệ cần bắt.
''',
             statement=r'''
Viết hàm `chia_an_toan(a, b)` trả về thương `a / b`. Nếu phép chia gây `ZeroDivisionError` thì hàm
**không được dừng chương trình** mà trả về `None`.

Ví dụ: `chia_an_toan(10, 4)` trả về `2.5`, còn `chia_an_toan(7, 0)` trả về `None`.

Yêu cầu: dùng `try/except ZeroDivisionError` (không dùng `if b == 0`), và hàm không in gì ra màn hình.
''',
             starter=r'''
def chia_an_toan(a, b):
    """Trả về a / b, hoặc None nếu không chia được vì b bằng 0.

    Tham số:
        a, b (int hoặc float).
    Trả về:
        float, hoặc None khi b == 0.
    """
    # Viết code của bạn ở đây (dùng try/except)
    pass
''',
             solution=r'''
def chia_an_toan(a, b):
    """Trả về a / b, hoặc None nếu không chia được vì b bằng 0."""
    try:
        return a / b
    except ZeroDivisionError:
        return None
''',
             hints=["Đặt phép chia vào khối `try` và `return` ngay kết quả.",
                    "Thêm nhánh `except ZeroDivisionError:` trả về `None`."],
             tests=[dict(call="chia_an_toan(10, 4)", expect="2.5"),
                    dict(call="chia_an_toan(7, 0)", expect="None"),
                    dict(call="chia_an_toan(0, 5)", expect="0.0"),
                    dict(call="chia_an_toan(-9, 3)", expect="-3.0"),
                    dict(call="chia_an_toan(0, 0)", expect="None"),
                    dict(call="chia_an_toan(1, 8)", expect="0.125")]),
        dict(id="d23-e02", topic="exc", level=2, mode="function",
             title="Cộng các chuỗi là số nguyên",
             recap=r'''
`int(s)` ném `ValueError` khi chuỗi `s` không biểu diễn một số nguyên (ví dụ `"abc"`, `"3.5"`, `""`).
Python **không có sẵn** hàm `is_int()`, nên cách tổng quát để thử đổi kiểu là `try/except ValueError`.

Vị trí của `try` quyết định phạm vi ảnh hưởng của lỗi:

- `try` **bao ngoài** vòng lặp: gặp lỗi đầu tiên là thoát cả vòng lặp.
- `try` **bên trong** vòng lặp: chỉ bỏ qua phần tử lỗi, vòng lặp chạy tiếp.
''',
             example=r'''
Đếm có bao nhiêu chuỗi trong list đổi được sang số thực:

```python
def dem_so_thuc(ds):
    dem = 0
    for s in ds:
        try:
            float(s)          # chỉ thử đổi kiểu, không cần giữ kết quả
            dem += 1          # chỉ chạy tới đây nếu float(s) không lỗi
        except ValueError:
            pass              # bỏ qua chuỗi lỗi, xét chuỗi tiếp theo
    return dem

print(dem_so_thuc(["1.5", "x", "2", ""]))   # 2
```

Bài dưới đây cũng đặt `try` trong vòng lặp, nhưng phải tích luỹ hai giá trị cùng lúc.
''',
             statement=r'''
Một cột dữ liệu được nhập tay nên lẫn cả giá trị rác. Viết hàm `tong_hop_le(ds)` nhận list các
chuỗi `ds` và trả về bộ đôi `(tong, so_loi)`:

- `tong`: tổng của những chuỗi đổi được sang số nguyên bằng `int()`;
- `so_loi`: số chuỗi **không** đổi được (khi `int()` ném `ValueError`).

Ví dụ: `tong_hop_le(["10", "abc", "5"])` trả về `(15, 1)`.

Lưu ý `int(" 4 ")` vẫn hợp lệ (bằng 4), còn `int("3.5")` và `int("")` thì ném `ValueError`.
Dùng `try/except ValueError` bên trong vòng lặp.
''',
             starter=r'''
def tong_hop_le(ds):
    """Cộng các chuỗi đổi được sang int, đếm số chuỗi không đổi được.

    Tham số:
        ds (list): danh sách các chuỗi.
    Trả về:
        tuple: (tong, so_loi).
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def tong_hop_le(ds):
    """Cộng các chuỗi đổi được sang int, đếm số chuỗi không đổi được."""
    tong = 0
    so_loi = 0
    for s in ds:
        try:
            tong += int(s)      # nếu int(s) lỗi thì phép cộng không xảy ra
        except ValueError:
            so_loi += 1
    return tong, so_loi
''',
             hints=["Hai biến tích luỹ: `tong = 0` và `so_loi = 0`, duyệt từng chuỗi bằng `for`.",
                    "Đặt `try/except` **bên trong** vòng lặp để một chuỗi lỗi không làm dừng cả vòng lặp.",
                    "Trong `try`: `tong += int(s)`. Trong `except ValueError`: `so_loi += 1`. Cuối hàm `return tong, so_loi`."],
             tests=[dict(call='tong_hop_le(["10", "abc", "5"])', expect="(15, 1)"),
                    dict(call='tong_hop_le(["1", "2", "3"])', expect="(6, 0)"),
                    dict(call="tong_hop_le([])", expect="(0, 0)"),
                    dict(call='tong_hop_le(["x", "y"])', expect="(0, 2)"),
                    dict(call='tong_hop_le(["7", "3.5", " 4 ", ""])', expect="(11, 2)"),
                    dict(call='tong_hop_le(["-2", "+8", "1e3"])', expect="(6, 1)")]),
        dict(id="d23-e03", topic="exc", level=3, mode="function",
             title="Đăng ký thành viên câu lạc bộ",
             recap=r'''
Ngoài việc để Python tự ném ngoại lệ, ta có thể **chủ động** ném bằng `raise`:

```python
raise ValueError("Thông báo mô tả lỗi")
```

Dùng `raise` để báo hiệu đầu vào không hợp lệ hoặc lỗi logic một cách rõ ràng, có chủ đích. Lệnh
`raise` kết thúc hàm ngay lập tức (giống `return`), và ngoại lệ lan lên nơi gọi hàm. Nơi gọi có thể
bắt lại bằng `except ValueError as e:` rồi in `e` để xem thông báo.

Quy ước thường dùng: sai **kiểu** dữ liệu thì `TypeError`, đúng kiểu nhưng sai **giá trị** thì `ValueError`.
''',
             example=r'''
Kiểm tra mật khẩu như ví dụ của slide (rút gọn):

```python
def kiem_tra_mat_khau(pwd):
    if not isinstance(pwd, str):
        raise TypeError("Mật khẩu phải là chuỗi.")
    if len(pwd) < 6:
        raise ValueError("Mật khẩu phải có ít nhất 6 ký tự.")
    return "Hợp lệ"

try:
    kiem_tra_mat_khau("abc")
except ValueError as e:
    print("Lỗi:", e)        # Lỗi: Mật khẩu phải có ít nhất 6 ký tự.
```

Bài dưới đây có ba điều kiện cần kiểm tra theo đúng thứ tự, mỗi điều kiện sai thì `raise` loại phù hợp.
''',
             statement=r'''
Viết hàm `dang_ky(ten, tuoi)` kiểm tra dữ liệu đăng ký và **chủ động ném ngoại lệ** khi dữ liệu sai:

1. Nếu `tuoi` không phải số nguyên (`int`): `raise TypeError` kèm một thông báo.
2. Nếu `ten` sau khi bỏ khoảng trắng hai đầu là chuỗi rỗng: `raise ValueError` kèm một thông báo.
3. Nếu `tuoi` nhỏ hơn 16 hoặc lớn hơn 100: `raise ValueError` kèm một thông báo.
4. Nếu mọi thứ hợp lệ: trả về chuỗi dạng `"<tên đã bỏ khoảng trắng hai đầu> (<tuổi>)"`.

Ví dụ: `dang_ky("  Bình  ", 20)` trả về `"Bình (20)"`, còn `dang_ky("Chi", 15)` ném `ValueError`.

Nội dung thông báo lỗi do bạn tự đặt; bài chấm theo **loại** ngoại lệ.
''',
             starter=r'''
def dang_ky(ten, tuoi):
    """Kiểm tra dữ liệu đăng ký và trả về chuỗi "<tên> (<tuổi>)".

    Tham số:
        ten (str): họ tên, không được rỗng sau khi bỏ khoảng trắng hai đầu.
        tuoi (int): tuổi, từ 16 đến 100.
    Trả về:
        str: ví dụ "Bình (20)".
    Ngoại lệ:
        TypeError nếu tuoi không phải int.
        ValueError nếu tên rỗng hoặc tuổi ngoài khoảng 16..100.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def dang_ky(ten, tuoi):
    """Kiểm tra dữ liệu đăng ký và trả về chuỗi "<tên> (<tuổi>)"."""
    if not isinstance(tuoi, int):
        raise TypeError("Tuổi phải là số nguyên.")
    ten = ten.strip()
    if ten == "":
        raise ValueError("Tên không được để trống.")
    if tuoi < 16 or tuoi > 100:
        raise ValueError("Tuổi phải nằm trong khoảng 16 đến 100.")
    return f"{ten} ({tuoi})"
''',
             hints=["Kiểm tra kiểu trước: `if not isinstance(tuoi, int): raise TypeError(\"...\")`.",
                    "Dùng `ten.strip()` để bỏ khoảng trắng hai đầu rồi so với chuỗi rỗng `\"\"`.",
                    "Sau `raise` hàm dừng ngay, nên không cần `else`: viết lần lượt ba lệnh `if ... raise`, cuối cùng `return f\"{ten} ({tuoi})\"`."],
             tests=[dict(call='dang_ky("An", 18)', expect="'An (18)'"),
                    dict(call='dang_ky("  Bình  ", 20)', expect="'Bình (20)'"),
                    dict(call='dang_ky("", 18)', raises="ValueError"),
                    dict(call='dang_ky("   ", 18)', raises="ValueError"),
                    dict(call='dang_ky("Chi", 15)', raises="ValueError"),
                    dict(call='dang_ky("Chi", 101)', raises="ValueError"),
                    dict(call='dang_ky("Chi", "18")', raises="TypeError"),
                    dict(call='dang_ky("Dũng", 16)', expect="'Dũng (16)'"),
                    dict(call='dang_ky("Em", 100)', expect="'Em (100)'")]),
    ],
)
