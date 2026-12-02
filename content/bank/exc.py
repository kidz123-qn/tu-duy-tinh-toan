from genlib import run, options

BANK = dict(
    topic="exc",
    recap=r'''
**Hai loại lỗi.** *Lỗi cú pháp* (syntax error) vi phạm ngữ pháp Python, bị parser phát hiện **trước
khi chạy** nên không dòng nào được thực thi. *Ngoại lệ* (exception) là lỗi phát hiện **khi đang
chạy**, làm gián đoạn luồng thực thi. Một hàm kết thúc bình thường bằng `return` (không có thì trả
`None`), hoặc bất thường khi có ngoại lệ.

| Ngoại lệ | Khi nào gặp | Ví dụ |
|---|---|---|
| `ZeroDivisionError` | chia cho 0 | `5 / 0`, `5 // 0`, `5 % 0` |
| `IndexError` | chỉ số vượt phạm vi | `[1, 2][2]` |
| `KeyError` | key không có trong dict | `{"a": 1}["b"]` |
| `ValueError` | đúng kiểu nhưng giá trị không hợp lệ | `int("abc")` |
| `TypeError` | thao tác trên kiểu không tương thích | `"a" + 1` |
| `NameError` | dùng tên chưa được gán | `print(chua_co)` |
| `FileNotFoundError` | mở tệp không tồn tại để đọc | `open("x.txt")` |

**Xử lý ngoại lệ.**

```python
try:
    <lệnh có thể lỗi>          # lỗi ở đâu thì phần còn lại của try bị bỏ qua
except ValueError as e:        # nhánh đầu tiên khớp loại lỗi sẽ chạy; e là đối tượng ngoại lệ
    <xử lý>
except:                        # nhánh mặc định (nếu có) phải đứng cuối
    <xử lý mọi lỗi khác>
finally:
    <luôn chạy: dọn dẹp, đóng tệp>
```

Không nhánh nào khớp thì ngoại lệ **lan truyền** lên khung gọi hàm phía trên trong call stack; không
ai bắt thì chương trình dừng. `finally` vẫn chạy trước khi ngoại lệ lan đi.

**Chủ động ném lỗi:** `raise ValueError("thông báo")` để báo đầu vào sai hoặc lỗi logic có chủ đích.

**Assertion:** `assert điều_kiện, "thông báo"` ném `AssertionError` khi điều kiện sai. Dùng để phát
hiện sớm lỗi của lập trình viên (vi phạm tiền điều kiện), không dùng thay cho xử lý lỗi của người
dùng; chạy `python -O` sẽ bỏ qua mọi `assert`.

**Gỡ lỗi.** Bug do logic sai, cài đặt sai, giả định sai. Hãy hỏi "*code của tôi đang làm gì?*".
Quan sát bằng cách bước từng dòng (Python Tutor) hoặc `print`/`logging`: **trace** (đặt ở đầu khối
để biết khối có chạy) và **watch** (đặt sau lệnh gán để xem giá trị). `repr()` cho thấy dạng thật
của giá trị (dấu nháy, `\n`, khoảng trắng). Dự án lớn nên dùng `logging` vì bật/tắt theo mức
(`DEBUG`, `INFO`, `WARNING`, `ERROR`). Quy trình: tái hiện lỗi → giả thuyết → thử nhanh → sửa → thêm test.
''',
    examples=[
        dict(title="Truy vết try / except / finally", md=r'''
**Đề:** đoạn code sau in ra gì?

```python
def doi(s):
    try:
        print("thử", s)
        n = int(s)
        print("được", n)
        return n
    except ValueError:
        print("hỏng", s)
        return 0
    finally:
        print("xong", s)

print(doi("7") + doi("x"))
```

**Cách làm:** chạy từng lời gọi, ghi lại khối nào được thực thi.

| Lời gọi | `try` | `except` | `finally` | Trả về |
|---|---|---|---|---|
| `doi("7")` | in `thử 7`, `int` thành công, in `được 7` | bỏ qua | in `xong 7` | `7` |
| `doi("x")` | in `thử x`, `int("x")` lỗi → **bỏ qua** `print("được"...)` | in `hỏng x` | in `xong x` | `0` |

`finally` chạy **trước khi** hàm thật sự trả giá trị, kể cả khi `return` nằm trong `try` hay `except`.
Cuối cùng `print(7 + 0)` in `7`.

**Đáp án:**

```text
thử 7
được 7
xong 7
thử x
hỏng x
xong x
7
```
'''),
        dict(title="Ngoại lệ lan truyền theo call stack", md=r'''
**Đề:** đoạn code sau in ra gì?

```python
def c():
    print("c bắt đầu")
    x = [1, 2, 3][5]
    print("c kết thúc")

def b():
    try:
        c()
        print("b sau c")
    except KeyError:
        print("b bắt KeyError")

def a():
    try:
        b()
    except IndexError:
        print("a bắt IndexError")
    print("a kết thúc")

a()
```

**Cách làm:** vẽ call stack `a → b → c` rồi theo dấu ngoại lệ.

1. `c` in `c bắt đầu`, rồi `[1, 2, 3][5]` ném `IndexError`. `c` không có `try` nên dừng ngay,
   lỗi lan lên khung của `b`.
2. `b` có `try` nhưng chỉ bắt `KeyError`, không khớp. Phần còn lại của `try` trong `b`
   (`print("b sau c")`) bị bỏ qua, lỗi lan tiếp lên `a`.
3. `a` bắt `IndexError`: in `a bắt IndexError`, rồi chạy tiếp lệnh sau khối `try`: in `a kết thúc`.

**Đáp án:**

```text
c bắt đầu
a bắt IndexError
a kết thúc
```

Bài học: nhánh `except` chỉ bắt **đúng loại** lỗi ghi trong đó; không khớp thì lỗi đi tiếp lên trên.
'''),
        dict(title="Tìm bug bằng trace, watch và repr", md=r'''
**Đề:** hàm sau phải đếm số từ trong một câu, nhưng `dem_tu("Xin  chao UET")` trả về `4` thay vì `3`.

```python
def dem_tu(cau):
    return len(cau.split(" "))
```

**Cách làm:** đừng đoán, hãy xem code **đang làm gì**. Thêm một dòng theo dõi (watch) dùng `repr`:

```python
def dem_tu(cau):
    cac_tu = cau.split(" ")
    print("DEBUG cac_tu =", repr(cac_tu))
    return len(cac_tu)
```

Kết quả in ra:

```text
DEBUG cac_tu = ['Xin', '', 'chao', 'UET']
```

`repr` cho thấy có một chuỗi rỗng `''` giữa hai dấu cách liền nhau. Giả thuyết: tách theo `" "` sinh
ra phần tử rỗng. Sửa thành `cau.split()` (không đối số, tự bỏ mọi khoảng trắng thừa), xoá dòng
`DEBUG`, rồi thêm một ca kiểm thử với hai dấu cách liền nhau để bug không quay lại.

**Đáp án:** `return len(cau.split())`.
'''),
    ],
    questions=[
        # ---- Mức 1: cơ bản ----
        dict(id="bk-exc-001", topic="exc", type="concept", level=1,
             q="Theo slide, **ngoại lệ** (exception) là gì?",
             options=["Lỗi được phát hiện khi chương trình đang chạy, làm gián đoạn luồng thực thi bình thường",
                      "Lỗi vi phạm ngữ pháp Python, được phát hiện trước khi chương trình chạy",
                      "Một cảnh báo được in ra màn hình, sau đó chương trình vẫn chạy tiếp như cũ",
                      "Một lệnh đặc biệt dùng để kết thúc chương trình khi đã chạy xong"], answer=0,
             explain=r'''Ngoại lệ xảy ra lúc chạy (runtime), ví dụ `ZeroDivisionError`. Lỗi vi phạm ngữ pháp là **lỗi cú pháp**, bị parser bắt trước khi chạy. Ngoại lệ không được bắt sẽ làm chương trình dừng chứ không phải chỉ cảnh báo.'''),
        dict(id="bk-exc-002", topic="exc", type="concept", level=1,
             q="Dòng code nào sau đây có **lỗi cú pháp**, tức là chương trình chứa nó không chạy được dù chỉ một dòng?",
             options=["if x > 0 print(x)", "print(1 / 0)", "n = int('abc')", "ds = [1, 2]; print(ds[5])"], answer=0,
             check=r'''
for dong in ["if x > 0 print(x)", "print(1 / 0)", "n = int('abc')", "ds = [1, 2]; print(ds[5])"]:
    try:
        compile(dong, "<thu>", "exec")
    except SyntaxError:
        print(dong)
''',
             explain=r'''`if x > 0 print(x)` thiếu dấu `:` nên vi phạm ngữ pháp, bị phát hiện trước khi chạy. Ba dòng còn lại đúng cú pháp; chúng chỉ gây **ngoại lệ** khi chạy tới (`ZeroDivisionError`, `ValueError`, `IndexError`).'''),
        dict(id="bk-exc-003", topic="exc", type="concept", level=1,
             q="List `ds` có 3 phần tử. Lệnh `ds[3]` gây ra ngoại lệ nào?",
             options=["IndexError", "KeyError", "ValueError", "TypeError"], answer=0,
             check=r'''
ds = [10, 20, 30]
try:
    ds[3]
except Exception as e:
    print(type(e).__name__)
''',
             explain=r'''Chỉ số hợp lệ của list 3 phần tử là 0, 1, 2 (hoặc -1, -2, -3). Chỉ số vượt phạm vi gây `IndexError`. `KeyError` là của dict khi thiếu key.'''),
        dict(id="bk-exc-004", topic="exc", type="concept", level=1,
             q="Mở bằng mode `\"r\"` một tệp **không tồn tại** sẽ gây ra ngoại lệ nào?",
             options=["FileNotFoundError", "ValueError", "NameError", "IndexError"], answer=0,
             check=r'''
try:
    open("tep_khong_ton_tai_123.txt", "r")
except Exception as e:
    print(type(e).__name__)
''',
             explain=r'''Bảng ngoại lệ của slide: không tìm thấy tệp thì gặp `FileNotFoundError`; nên kiểm tra lại đường dẫn hoặc quyền truy cập.'''),
        dict(id="bk-exc-005", topic="exc", type="concept", level=1,
             q="Với `diem = {\"An\": 9}`, lệnh `diem[\"Binh\"]` gây ra ngoại lệ nào?",
             options=["KeyError", "IndexError", "NameError", "ValueError"], answer=0,
             check=r'''
diem = {"An": 9}
try:
    diem["Binh"]
except Exception as e:
    print(type(e).__name__)
''',
             explain=r'''Truy cập key không có trong dict gây `KeyError`. Muốn tránh thì dùng `diem.get("Binh")` hoặc kiểm tra `"Binh" in diem` trước.'''),
        dict(id="bk-exc-006", topic="exc", type="concept", level=1,
             q="Chương trình gọi `print(tong_diem)` nhưng trước đó chưa có lệnh nào gán giá trị cho `tong_diem`. Ngoại lệ nào xảy ra?",
             options=["NameError", "ValueError", "KeyError", "AttributeError"], answer=0,
             check=r'''
try:
    print(tong_diem)
except Exception as e:
    print(type(e).__name__)
''',
             explain=r'''Dùng một tên chưa từng được gán gây `NameError`. Lỗi này hay gặp khi gõ sai tên biến hoặc khi lệnh gán nằm trong một nhánh `if` không được chạy.'''),
        dict(id="bk-exc-007", topic="exc", type="concept", level=1,
             q="Trong cấu trúc `try / except / finally`, khối nào **luôn** được thực thi, dù có ngoại lệ hay không?",
             options=["finally", "except", "try (toàn bộ các lệnh)", "else"], answer=0,
             explain=r'''`finally` luôn chạy, kể cả khi lỗi không được bắt. `except` chỉ chạy khi có lỗi khớp loại; các lệnh trong `try` có thể bị bỏ qua một phần khi một lệnh trước đó gây lỗi.'''),
        dict(id="bk-exc-008", topic="exc", type="concept", level=1,
             q="Từ khóa nào của Python dùng để **chủ động ném** một ngoại lệ do bạn chọn, ví dụ `ValueError(\"tuổi âm\")`?",
             options=["raise", "throw", "except", "error"], answer=0,
             check=r'''
try:
    raise ValueError("tuổi âm")
except ValueError:
    print("raise")
''',
             explain=r'''Python dùng `raise`. Slide có nhắc một số ngôn ngữ khác gọi việc này là "throw", nhưng `throw` không phải từ khóa của Python. `except` là để **bắt** lỗi.'''),
        dict(id="bk-exc-009", topic="exc", type="concept", level=1,
             q="Theo slide, **debugging** là gì?",
             options=["Quá trình xác định, cô lập và sửa bug",
                      "Quá trình viết lại toàn bộ chương trình cho ngắn hơn",
                      "Quá trình chạy chương trình nhanh hơn bằng cách bỏ assert",
                      "Quá trình chuyển lỗi cú pháp thành ngoại lệ"], answer=0,
             explain=r'''Bug là sai sót gây hành vi bất ngờ; debugging là quá trình xác định, cô lập và sửa bug đó.'''),
        dict(id="bk-exc-010", topic="exc", type="concept", level=1,
             q="Theo slide, bug thường xuất phát từ đâu?",
             options=["Logic sai, cài đặt sai hoặc giả định sai của người viết code",
                      "Máy tính đôi khi tính toán sai các phép cộng",
                      "Python tự sinh lỗi ngẫu nhiên mỗi lần chạy",
                      "Chỉ từ lỗi cú pháp, ngoài ra không còn nguyên nhân nào"], answer=0,
             explain=r'''Slide liệt kê nguyên nhân thường gặp: logic sai, triển khai (cài đặt) sai, giả định sai. Máy tính không "tính nhầm"; nó làm đúng điều code bảo nó làm.'''),
        dict(id="bk-exc-011", topic="exc", type="concept", level=1,
             q="Hàm `repr()` hữu ích khi gỡ lỗi vì nó làm gì?",
             options=["Trả về biểu diễn chuỗi chuẩn của giá trị, cho thấy cả dấu nháy, khoảng trắng và ký tự như \\n",
                      "Tự động tìm dòng gây lỗi và in số dòng đó ra",
                      "Sửa giá trị sai thành giá trị đúng trước khi in",
                      "Chuyển mọi ngoại lệ thành cảnh báo để chương trình chạy tiếp"], answer=0,
             check=r'''
s = " An\n"
if repr(s) == "' An\\n'":
    print("Trả về biểu diễn chuỗi chuẩn của giá trị, cho thấy cả dấu nháy, khoảng trắng và ký tự như \\n")
''',
             explain=r'''`print(" An\n")` trông như "An" bình thường, còn `repr` hiện `' An\n'`: thấy ngay khoảng trắng thừa ở đầu và ký tự xuống dòng ở cuối. `repr` dành cho lập trình viên, không sửa hay tìm lỗi giúp bạn.'''),
        dict(id="bk-exc-012", topic="exc", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
try:
    print(int("7") * 2)
except ValueError:
    print("lỗi")
''',
             options=["14", "77", "lỗi", "14\nlỗi"], answer=0, verify="stdout",
             explain=r'''`int("7")` hợp lệ nên không có ngoại lệ: in `14` và bỏ qua khối `except`. Ra `77` là do quên rằng `int("7")` đã là số.'''),
        dict(id="bk-exc-013", topic="exc", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
ds = [4, 5, 6]
try:
    print(ds[3])
except IndexError:
    print("ngoài phạm vi")
print("xong")
''',
             options=["ngoài phạm vi\nxong", "6\nxong", "ngoài phạm vi", "xong"], answer=0, verify="stdout",
             explain=r'''`ds[3]` vượt phạm vi (chỉ số lớn nhất là 2) nên nhánh `except IndexError` chạy. Lỗi đã được bắt nên chương trình chạy tiếp và in `xong`.'''),
        dict(id="bk-exc-014", topic="exc", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
n = 5
assert n % 2 == 1, "n phải lẻ"
print(n * 2)
''',
             options=["10", "n phải lẻ", "Lỗi AssertionError", "(không in gì)"], answer=0, verify="stdout",
             explain=r'''`5 % 2 == 1` là `True` nên `assert` cho qua, chương trình in `10`. Thông báo của `assert` chỉ xuất hiện khi điều kiện **sai**.'''),
        dict(id="bk-exc-015", topic="exc", type="bug", level=1,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
ma_lop = "INT"
so = 1050
print(ma_lop + so)
''',
             options=["Lỗi TypeError", "In ra: INT1050", "In ra: INT 1050", "Lỗi ValueError"], answer=0,
             verify="error:TypeError",
             explain=r'''Nối `str` với `int` bằng `+` là thao tác trên hai kiểu không tương thích nên gây `TypeError`. Sửa: `ma_lop + str(so)`. Đây không phải `ValueError` vì không có giá trị nào sai, chỉ là sai kiểu.'''),
        dict(id="bk-exc-016", topic="exc", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
try:
    print("a")
finally:
    print("b")
print("c")
''',
             options=["a\nb\nc", "a\nc", "b\na\nc", "a\nb"], answer=0, verify="stdout",
             explain=r'''Không có lỗi nên `try` chạy hết (`a`), sau đó `finally` vẫn chạy (`b`), rồi chương trình tiếp tục (`c`). `finally` chạy **sau** `try`, không phải trước.'''),

        # ---- Mức 2: vận dụng ----
        dict(id="bk-exc-017", topic="exc", type="concept", level=2,
             q="Khi một lệnh ở giữa khối `try` gây ngoại lệ và có nhánh `except` khớp, các lệnh **còn lại** trong khối `try` sẽ thế nào?",
             options=["Bị bỏ qua; Python chuyển ngay sang nhánh except khớp",
                      "Vẫn chạy hết, sau đó Python mới chuyển sang nhánh except",
                      "Được chạy lại từ đầu khối try sau khi except xử lý xong",
                      "Chạy tiếp nhưng mọi phép tính đều cho kết quả None"], answer=0,
             check=r'''
log = []
try:
    log.append(1)
    int("x")
    log.append(2)
except ValueError:
    log.append(3)
if log == [1, 3]:
    print("Bị bỏ qua; Python chuyển ngay sang nhánh except khớp")
''',
             explain=r'''Slide: "Khi có lỗi trong `try`, phần còn lại của `try` bị bỏ qua, và chạy `except`". Sau `except`, chương trình đi tiếp xuống lệnh nằm **sau** cả khối `try/except`, không quay lại `try`.'''),
        dict(id="bk-exc-018", topic="exc", type="concept", level=2,
             q="Trường hợp nào sau đây ngoại lệ **không** được xử lý tại chỗ và sẽ lan truyền lên khung gọi hàm phía trên?",
             options=["Khối try chỉ có `except IOError:` trong khi lệnh bên trong ném ValueError",
                      "Khối try có `except ValueError:` và lệnh bên trong ném ValueError",
                      "Khối try có `except:` mặc định và lệnh bên trong ném ValueError",
                      "Khối try có `except TypeError:` rồi `except:` và lệnh bên trong ném ValueError"], answer=0,
             explain=r'''Ngoại lệ chỉ được bắt khi có nhánh khớp đúng loại hoặc có `except:` mặc định. `IOError` không khớp `ValueError`, lại không có nhánh mặc định, nên lỗi bị "đẩy lên" frame kế tiếp trên call stack.'''),
        dict(id="bk-exc-019", topic="exc", type="concept", level=2,
             q="Theo slide, vì sao chỉ dùng `if` để chặn lỗi trước là **chưa đủ**, cần thêm `try/except`?",
             options=["Nhiều trường hợp không có sẵn cách kiểm tra trước, ví dụ Python không có hàm is_int() cho chuỗi",
                      "Vì if chạy chậm hơn try/except rất nhiều lần",
                      "Vì if không dùng được bên trong một hàm",
                      "Vì if chỉ kiểm tra được số, không kiểm tra được chuỗi"], answer=0,
             explain=r'''Với `b == 0` thì `if` chặn được dễ dàng. Nhưng để biết chuỗi người dùng nhập có đổi sang `int` được không thì không có hàm `is_int()` sẵn; cách tổng quát là cứ thử `int(...)` trong `try` và bắt `ValueError`.'''),
        dict(id="bk-exc-020", topic="exc", type="concept", level=2,
             q="Khi so sánh `print` với `logging` để gỡ lỗi, phát biểu nào **sai**?",
             options=["print dễ bật/tắt có chọn lọc theo mức như DEBUG, INFO, ERROR",
                      "print rất nhanh và đơn giản cho đoạn code nhỏ",
                      "logging cần cấu hình ban đầu, ví dụ bằng logging.basicConfig",
                      "logging phù hợp với dự án lớn vì có thể thêm thời gian, mức log, tên module vào thông báo"], answer=0,
             explain=r'''Bảng so sánh của slide: `print` khó bật/tắt có chọn lọc và dễ làm "bẩn" output; khả năng điều chỉnh theo mức (DEBUG, INFO…) là ưu điểm của `logging`.'''),
        dict(id="bk-exc-021", topic="exc", type="concept", level=2,
             q="Đặt lệnh `print(\"tong =\", tong)` **ngay sau** một lệnh gán để xem biến vừa nhận giá trị gì. Theo slide, đây là kỹ thuật nào?",
             options=["Theo dõi (watch)", "Truy vết (trace)", "Kiểm thử hộp đen", "Assertion"], answer=0,
             explain=r'''Slide phân biệt: **trace** đặt ở đầu một khối có thể bị bỏ qua để biết khối đó có chạy không; **watch** đặt sau lệnh gán để xem giá trị của biến. Dùng cả hai để biết khối nào chạy và biến mang giá trị gì.'''),
        dict(id="bk-exc-022", topic="exc", type="concept", level=2,
             q="Một khối `try` có ba nhánh lần lượt: `except ValueError`, `except ZeroDivisionError`, `except:`. Lệnh trong `try` ném `ZeroDivisionError`. Nhánh nào chạy?",
             options=["Chỉ nhánh except ZeroDivisionError",
                      "Cả nhánh except ZeroDivisionError và nhánh except: mặc định",
                      "Chỉ nhánh except: mặc định vì nó bắt được mọi lỗi",
                      "Cả ba nhánh, lần lượt từ trên xuống"], answer=0,
             check=r'''
chay = []
try:
    1 / 0
except ValueError:
    chay.append("V")
except ZeroDivisionError:
    chay.append("Z")
except:
    chay.append("M")
if chay == ["Z"]:
    print("Chỉ nhánh except ZeroDivisionError")
''',
             explain=r'''Python xét các nhánh từ trên xuống và chạy **duy nhất** nhánh đầu tiên khớp. Nhánh `except:` mặc định chỉ chạy khi không nhánh nào phía trên khớp.'''),
        dict(id="bk-exc-023", topic="exc", type="concept", level=2,
             q="Vì sao **không nên** dùng `assert` để kiểm tra dữ liệu người dùng nhập trong một chương trình đã phát hành?",
             options=["Vì assert có thể bị tắt khi chạy bằng python -O, khi đó phép kiểm tra biến mất",
                      "Vì assert chỉ kiểm tra được số nguyên, không kiểm tra được chuỗi",
                      "Vì assert luôn làm chương trình chạy chậm gấp nhiều lần",
                      "Vì assert không có cách nào kèm thông báo lỗi"], answer=0,
             explain=r'''Slide: có thể tắt assertions khi chạy `python -O script.py`; assertions dùng để **phát hiện** lỗi của lập trình viên khi phát triển, không phải để bảo đảm đúng. Kiểm tra đầu vào của người dùng nên dùng `if` kèm `raise`, hoặc `try/except`.'''),
        dict(id="bk-exc-024", topic="exc", type="concept", level=2,
             q="Điểm khác nhau giữa `ValueError` và `TypeError` là gì?",
             options=["ValueError: đúng kiểu nhưng giá trị không hợp lệ (int(\"abc\")); TypeError: thao tác trên kiểu không tương thích (\"a\" + 1)",
                      "ValueError: thao tác trên kiểu không tương thích; TypeError: giá trị không hợp lệ",
                      "ValueError chỉ xảy ra với số, TypeError chỉ xảy ra với chuỗi",
                      "Hai tên gọi khác nhau của cùng một loại lỗi"], answer=0,
             check=r'''
loai = []
for bieu_thuc in ['int("abc")', '"a" + 1']:
    try:
        eval(bieu_thuc)
    except Exception as e:
        loai.append(type(e).__name__)
if loai == ["ValueError", "TypeError"]:
    print('ValueError: đúng kiểu nhưng giá trị không hợp lệ (int("abc")); TypeError: thao tác trên kiểu không tương thích ("a" + 1)')
''',
             explain=r'''`int` nhận chuỗi là đúng kiểu, chỉ là chuỗi `"abc"` không mang giá trị số nên gây `ValueError`. Còn `+` không định nghĩa cho cặp `str` và `int` nên gây `TypeError`.'''),
        dict(id="bk-exc-025", topic="exc", type="concept", level=2,
             q="Trong `except ValueError as e:`, phần `as e` dùng để làm gì?",
             options=["Gán đối tượng ngoại lệ vừa bắt được vào biến e, ví dụ để in thông báo lỗi",
                      "Đặt tên mới cho loại ngoại lệ ValueError trong toàn chương trình",
                      "Bắt thêm mọi loại ngoại lệ khác ngoài ValueError",
                      "Ném lại ngoại lệ đó lên khung gọi hàm phía trên"], answer=0,
             check=r'''
try:
    raise ValueError("Mật khẩu quá ngắn")
except ValueError as e:
    if str(e) == "Mật khẩu quá ngắn":
        print("Gán đối tượng ngoại lệ vừa bắt được vào biến e, ví dụ để in thông báo lỗi")
''',
             explain=r'''Ví dụ `check_password` của slide dùng `except ValueError as e: print("Invalid password:", e)` để in đúng thông báo đã truyền vào `raise`. `as e` không mở rộng phạm vi bắt lỗi.'''),
        dict(id="bk-exc-026", topic="exc", type="concept", level=2,
             q="Theo slide, có hai cách quan sát chương trình khi gỡ lỗi. Dùng Python Tutor để chạy từng dòng thuộc cách nào?",
             options=["Bước qua từng dòng, vẽ sơ đồ thực thi để xem luồng và giá trị biến",
                      "Dùng print/logging để in thông tin quan trọng ra màn hình",
                      "Kiểm thử hộp đen dựa trên đặc tả",
                      "Tắt mọi assert để chương trình chạy hết"], answer=0,
             explain=r'''Hai cách của slide: (1) bước qua từng dòng, vẽ sơ đồ thực thi hoặc dùng Python Tutor; (2) dùng `print`/`logging` để in giá trị biến trung gian, đầu vào và đầu ra của hàm.'''),
        dict(id="bk-exc-027", topic="exc", type="concept", level=2,
             q="Trong lệnh `logging.debug('x = %r', x)`, phần `%r` có tác dụng gì?",
             options=["Chèn repr(x) vào thông báo, cho thấy dạng lập trình viên của giá trị",
                      "Làm tròn x tới số nguyên gần nhất trước khi in",
                      "Chỉ in thông báo khi x là chuỗi rỗng",
                      "Ghi thông báo vào tệp thay vì ra màn hình"], answer=0,
             check=r'''
x = " a"
if "x = %r" % x == "x = ' a'":
    print("Chèn repr(x) vào thông báo, cho thấy dạng lập trình viên của giá trị")
''',
             explain=r'''Ví dụ logging của slide dùng `%r`: giá trị được chèn qua `repr`, nên chuỗi có khoảng trắng hay ký tự đặc biệt hiện rõ, giống mẹo dùng `repr()` khi debug bằng print.'''),
        dict(id="bk-exc-028", topic="exc", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def lay(ds, i):
    try:
        return ds[i]
    except IndexError:
        return "IE"
    except TypeError:
        return "TE"

print(lay([10, 20], 1), lay([10, 20], 5), lay([10, 20], "0"))
''',
             options=["20 IE TE", "10 IE TE", "20 IE IE", "20 TE TE"], answer=0, verify="stdout",
             explain=r'''`ds[1]` là `20`. `ds[5]` vượt phạm vi nên `IndexError`. Chỉ số là chuỗi `"0"` thì sai kiểu nên `TypeError`, không phải `IndexError`. Ra `10` là do nhầm chỉ số bắt đầu từ 1.'''),
        dict(id="bk-exc-029", topic="exc", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def a():
    print("a1")
    x = int("z")
    print("a2")

def b():
    try:
        a()
        print("b1")
    except ValueError:
        print("b2")
    print("b3")

b()
''',
             options=["a1\nb2\nb3", "a1\na2\nb1\nb3", "a1\nb1\nb2\nb3", "a1\nb2"], answer=0, verify="stdout",
             explain=r'''Lỗi xảy ra trong `a` (dòng `int("z")`), `a` không bắt nên dừng ngay, bỏ qua `a2`. Lỗi lan lên `b`: phần còn lại trong `try` của `b` (`b1`) bị bỏ qua, nhánh `except` in `b2`, rồi chạy tiếp lệnh sau khối `try` in `b3`.'''),
        dict(id="bk-exc-030", topic="exc", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def f():
    try:
        return "try"
    finally:
        print("finally")

print(f())
''',
             options=["finally\ntry", "try\nfinally", "try", "finally"], answer=0, verify="stdout",
             explain=r'''`return "try"` chuẩn bị giá trị trả về, nhưng trước khi hàm thật sự kết thúc thì `finally` vẫn chạy và in `finally`. Sau đó lệnh `print(f())` ở ngoài mới in giá trị trả về `try`.'''),
        dict(id="bk-exc-031", topic="exc", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
for s in ["3", "x", "5"]:
    try:
        print(int(s) * 2)
    except ValueError:
        print("bỏ qua", s)
''',
             options=["6\nbỏ qua x\n10", "6\nbỏ qua x", "6\n10", "33\nbỏ qua x\n55"], answer=0, verify="stdout",
             explain=r'''`try` nằm **trong** vòng lặp nên mỗi phần tử được xử lý riêng: chuỗi lỗi chỉ làm bỏ qua chính nó, vòng lặp vẫn chạy tiếp tới `"5"`.'''),
        dict(id="bk-exc-032", topic="exc", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
tong = 0
try:
    for s in ["4", "a", "6"]:
        tong += int(s)
except ValueError:
    print("dừng")
print(tong)
''',
             options=["dừng\n4", "dừng\n10", "10", "4"], answer=0, verify="stdout",
             explain=r'''`try` bao **ngoài** vòng lặp: gặp `"a"` thì lỗi nhảy thẳng ra `except`, vòng lặp kết thúc luôn nên `"6"` không bao giờ được cộng. `tong` dừng ở `4`. Muốn cộng tiếp `6` phải đặt `try` bên trong vòng lặp.'''),
        dict(id="bk-exc-033", topic="exc", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
for x in [4, 2, 0, 1]:
    print(8 // x)
print("hết")
''',
             options=["In ra 2 và 4, rồi dừng với lỗi ZeroDivisionError",
                      "In ra 2, 4, 0, 8 rồi in hết",
                      "In ra 2, 4, 8 rồi in hết (bỏ qua số 0)",
                      "Không in gì vì Python phát hiện phép chia cho 0 trước khi chạy"], answer=0,
             verify="error:ZeroDivisionError",
             explain=r'''Ngoại lệ chỉ xảy ra khi chạy tới `8 // 0`. Hai dòng đầu đã được in; không có `try` nên chương trình dừng ở lượt thứ ba, `1` và `"hết"` không được in. Chia cho 0 không phải lỗi cú pháp nên không bị phát hiện trước.'''),

        # ---- Mức 3: nâng cao ----
        dict(id="bk-exc-034", topic="exc", type="concept", level=3,
             q="Hàm `A` gọi `B`, `B` gọi `C`. Trong `C` xảy ra `ValueError`. Chỉ `A` có `try/except ValueError` bao quanh lời gọi `B()`. Điều gì xảy ra?",
             options=["Lỗi lan từ C lên B rồi lên A theo call stack; các lệnh còn lại của C và B không chạy; A bắt được lỗi",
                      "Chương trình dừng ngay trong C vì C không có try",
                      "B tự động bắt lỗi thay cho C vì B là hàm gọi trực tiếp C",
                      "C chạy tiếp các lệnh còn lại, sau đó A mới xử lý lỗi"], answer=0,
             check=r'''
log = []
def C():
    log.append("C1")
    int("x")
    log.append("C2")
def B():
    C()
    log.append("B2")
def A():
    try:
        B()
    except ValueError:
        log.append("A bắt")
A()
if log == ["C1", "A bắt"]:
    print("Lỗi lan từ C lên B rồi lên A theo call stack; các lệnh còn lại của C và B không chạy; A bắt được lỗi")
''',
             explain=r'''Ngoại lệ không được bắt sẽ được "đẩy lên" frame kế tiếp trên call stack để tìm nơi bắt. Mỗi frame nó đi qua đều kết thúc ngay. Chỉ khi không frame nào bắt thì chương trình mới dừng.'''),
        dict(id="bk-exc-035", topic="exc", type="concept", level=3,
             q="Khối `try` ném một ngoại lệ mà **không** nhánh `except` nào khớp, nhưng có `finally`. Điều gì xảy ra?",
             options=["finally vẫn chạy, sau đó ngoại lệ tiếp tục lan lên khung gọi hàm phía trên",
                      "finally bị bỏ qua vì ngoại lệ chưa được xử lý",
                      "finally chạy và tự động bắt luôn ngoại lệ đó",
                      "Ngoại lệ lan lên trước, finally chạy sau khi chương trình đã dừng hẳn"], answer=0,
             check=r'''
log = []
def f():
    try:
        int("x")
    except ZeroDivisionError:
        log.append("except")
    finally:
        log.append("finally")
try:
    f()
except ValueError:
    log.append("ngoài bắt")
if log == ["finally", "ngoài bắt"]:
    print("finally vẫn chạy, sau đó ngoại lệ tiếp tục lan lên khung gọi hàm phía trên")
''',
             explain=r'''Slide: `finally` luôn chạy, "dù ngoại lệ có được bắt hay không". Nhưng `finally` không bắt lỗi: chạy xong nó, ngoại lệ vẫn lan đi tiếp.'''),
        dict(id="bk-exc-036", topic="exc", type="concept", level=3,
             q="Xét khung `try: A; B; C` / `except X: D` / `finally: E`. Lệnh B ném ngoại lệ loại Y (khác X) và không có nhánh nào khác. Thứ tự các lệnh **được chạy** là gì?",
             options=["A, B, E, rồi ngoại lệ Y lan ra ngoài",
                      "A, B, C, D, E",
                      "A, B, D, E",
                      "A, B, rồi chương trình dừng ngay, không chạy E"], answer=0,
             explain=r'''B lỗi nên C bị bỏ qua. Y không khớp X nên D không chạy. `finally` (E) luôn chạy, sau đó Y lan ra ngoài vì chưa được xử lý.'''),
        dict(id="bk-exc-037", topic="exc", type="concept", level=3,
             q="Một bạn viết nhánh `except:` (mặc định) **trước** nhánh `except ValueError:` trong cùng một khối `try`. Điều gì xảy ra?",
             options=["Lỗi cú pháp: nhánh except mặc định phải đứng cuối cùng",
                      "Chạy được; nhánh except ValueError không bao giờ được dùng tới",
                      "Chạy được; Python tự xét nhánh except ValueError trước",
                      "Chạy được nhưng mỗi lỗi kích hoạt cả hai nhánh"], answer=0,
             check=r'''
src = "try:\n    x = 1\nexcept:\n    pass\nexcept ValueError:\n    pass\n"
try:
    compile(src, "<thu>", "exec")
except SyntaxError:
    print("Lỗi cú pháp: nhánh except mặc định phải đứng cuối cùng")
''',
             explain=r'''Python báo `SyntaxError: default 'except:' must be last` ngay khi đọc code, trước khi chạy. Nhánh mặc định bắt mọi lỗi nên phải đặt sau tất cả các nhánh có ghi tên loại lỗi.'''),
        dict(id="bk-exc-038", topic="exc", type="concept", level=3,
             q="Sau `logging.basicConfig(level=logging.INFO)`, lệnh nào dưới đây **không** in ra thông báo?",
             options=["logging.debug(...)", "logging.info(...)", "logging.warning(...)", "logging.error(...)"], answer=0,
             check=r'''
import io
import logging
buf = io.StringIO()
logging.basicConfig(level=logging.INFO, stream=buf, format="%(levelname)s", force=True)
logging.debug("d")
logging.info("i")
logging.warning("w")
logging.error("e")
da_in = buf.getvalue().split()
for ten, muc in [("logging.debug(...)", "DEBUG"), ("logging.info(...)", "INFO"),
                 ("logging.warning(...)", "WARNING"), ("logging.error(...)", "ERROR")]:
    if muc not in da_in:
        print(ten)
''',
             explain=r'''Đặt mức `INFO` nghĩa là chỉ ghi các thông báo từ `INFO` trở lên (`INFO`, `WARNING`, `ERROR`). `DEBUG` thấp hơn nên bị tắt. Đây chính là ưu điểm "bật/tắt theo mức" của logging so với print.'''),
        dict(id="bk-exc-039", topic="exc", type="concept", level=3,
             q="Quy trình gỡ lỗi của slide kết thúc bằng bước \"thêm test\" sau khi sửa. Bước này nhằm mục đích gì?",
             options=["Để lỗi vừa sửa bị phát hiện ngay nếu nó quay lại khi code được thay đổi về sau",
                      "Để chương trình chạy nhanh hơn sau khi sửa",
                      "Để thay thế cho việc tái hiện lỗi ở bước đầu",
                      "Để không cần đọc thông báo lỗi nữa"], answer=0,
             explain=r'''Ca thử tái hiện đúng lỗi cũ trở thành "lưới an toàn": sau này ai sửa code làm lỗi xuất hiện lại thì test thất bại ngay. Slide cũng nhấn mạnh kiểm thử giúp "bảo trì dễ dàng khi thay đổi mã nguồn".'''),
        dict(id="bk-exc-040", topic="exc", type="concept", level=3,
             q="Bạn viết hàm `can_bac_hai(x)` cho bạn cùng nhóm dùng; đặc tả ghi tiền điều kiện `x >= 0`. Bạn muốn lời gọi sai bị phát hiện **ngay** là lỗi của người gọi, kèm thông báo rõ. Theo slide, cách nào phù hợp nhất?",
             options=["Đặt assert x >= 0, \"x phải không âm, nhận \" + repr(x) ở đầu hàm",
                      "Bọc thân hàm trong try/except: pass để chương trình không bao giờ dừng",
                      "In một dòng cảnh báo rồi vẫn tính tiếp với x âm",
                      "Không làm gì, vì Python luôn tự báo lỗi đủ rõ ở bên trong hàm"], answer=0,
             explain=r'''Slide dùng `assert` để kiểm tra tiền điều kiện, giúp "báo lỗi sớm và rõ ràng" và có thông báo hữu ích cho lập trình viên. Nuốt lỗi bằng `except: pass` hay chỉ in cảnh báo đều làm bug bị che đi.'''),
        dict(id="bk-exc-041", topic="exc", type="concept", level=3,
             q="Hàm `greet(name)` nối chuỗi `\"Hello,\" + name`. Gọi `greet(6)` sẽ gây `TypeError` ngay trong hàm. Thêm `assert isinstance(name, str), \"name must be a string\"` ở đầu hàm mang lại lợi ích chính nào?",
             options=["Thông báo lỗi nói rõ ý định (name phải là chuỗi) và chỉ đúng nguyên nhân là vi phạm tiền điều kiện",
                      "Hàm sẽ tự đổi 6 thành \"6\" và chạy tiếp bình thường",
                      "Lỗi không còn xảy ra nữa vì assert đã bắt nó",
                      "Chương trình chạy nhanh hơn vì không phải nối chuỗi"], answer=0,
             explain=r'''Slide: lỗi do vi phạm tiền điều kiện thường cho thông báo không "nói rõ" ý định của người viết; assert giúp báo lỗi sớm, rõ, hữu ích cho người debug. Assert không sửa dữ liệu và cũng không làm lỗi biến mất: nó vẫn ném `AssertionError`.'''),
        dict(id="bk-exc-042", topic="exc", type="concept", level=3,
             q="Hàm đọc tệp cấu hình mở tệp bằng `f = open(ten)`, đọc dữ liệu, rồi đóng tệp. Việc đọc có thể gây lỗi. Đặt `f.close()` ở đâu để tệp **chắc chắn** được đóng?",
             options=["Trong khối finally", "Ở cuối khối try, sau lệnh đọc",
                      "Trong khối except", "Ngay trước lệnh open"], answer=0,
             explain=r'''Đặt ở cuối `try` thì sẽ bị bỏ qua khi lệnh đọc lỗi; đặt trong `except` thì không chạy khi đọc thành công. Slide: dùng `finally` để giải phóng tài nguyên như đóng file, ngắt kết nối. (Với tệp, cách viết `with open(...)` cũng tự đóng tệp.)'''),
        dict(id="bk-exc-043", topic="exc", type="concept", level=3,
             q="Một bạn bọc **toàn bộ** chương trình trong `try: ... except: pass` để \"không bao giờ thấy lỗi\". Vấn đề lớn nhất của cách làm này là gì?",
             options=["Mọi lỗi, kể cả bug của chính bạn, đều bị nuốt im lặng nên rất khó biết chương trình sai ở đâu",
                      "Python không cho phép đặt cả chương trình trong một khối try",
                      "Chương trình sẽ chạy chậm hơn hàng trăm lần",
                      "Khối except: pass sẽ tự in ra mọi lỗi nên màn hình bị rối"], answer=0,
             explain=r'''Slide nhấn mạnh xử lý lỗi phải "rõ ràng và có chủ đích", và khi gỡ lỗi cần đọc kỹ thông báo lỗi. `except: pass` xoá mất mọi thông báo, khiến bạn không còn bằng chứng để khoanh vùng bug.'''),
        dict(id="bk-exc-044", topic="exc", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
try:
    try:
        print(1 / 0)
    except ValueError:
        print("A")
    finally:
        print("B")
except ZeroDivisionError:
    print("C")
print("D")
''',
             options=["B\nC\nD", "A\nB\nC\nD", "C\nB\nD", "B\nD"], answer=0, verify="stdout",
             explain=r'''Khối `try` bên trong ném `ZeroDivisionError`, không khớp `except ValueError` nên `A` không in. `finally` bên trong vẫn chạy (`B`), rồi lỗi lan ra khối `try` bên ngoài và được bắt (`C`). Cuối cùng in `D`.'''),
        dict(id="bk-exc-045", topic="exc", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
diem = {"van": 8}
try:
    print(diem["toan"])
except KeyError as e:
    print("thiếu", e)
''',
             options=["thiếu 'toan'", "thiếu toan", "thiếu KeyError", "thiếu None"], answer=0, verify="stdout",
             explain=r'''Thông báo của `KeyError` chính là `repr` của key bị thiếu, nên `print(e)` in `'toan'` **có dấu nháy**. Đây là lý do khi gặp `KeyError: 'toan'` bạn biết ngay key nào không có.'''),
        dict(id="bk-exc-046", topic="exc", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def chia_12(ds):
    kq = []
    for x in ds:
        try:
            kq.append(12 // x)
        except ZeroDivisionError:
            kq.append(None)
        except TypeError:
            break
    return kq

print(chia_12([3, 0, "a", 4]))
''',
             options=["[4, None]", "[4, None, 3]", "[4, None, None, 3]", "[4]"], answer=0, verify="stdout",
             explain=r'''`12 // 3` = 4; `12 // 0` gây `ZeroDivisionError` nên thêm `None`; `12 // "a"` gây `TypeError` và nhánh đó `break` thoát vòng lặp, nên phần tử `4` cuối không bao giờ được xét.'''),
        dict(id="bk-exc-047", topic="exc", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def kiem_tra(ds):
    for x in ds:
        assert x > 0, f"gặp {x}"
    return "ổn"

try:
    print(kiem_tra([2, 5, -1, 3]))
except AssertionError as e:
    print("Lỗi:", e)
''',
             options=["Lỗi: gặp -1", "ổn", "Lỗi: gặp -1\nổn", "Lỗi: gặp 3"], answer=0, verify="stdout",
             explain=r'''Vòng lặp kiểm tra lần lượt 2, 5 rồi gặp -1: `assert` ném `AssertionError` kèm thông báo `gặp -1`, hàm dừng ngay nên không có `return "ổn"` và cũng không xét 3.'''),
        dict(id="bk-exc-048", topic="exc", type="bug", level=3,
             q="Hàm `kt` kiểm tra tuổi nhưng đặt hai phép kiểm tra **sai thứ tự**. Đoạn code sau in ra gì?",
             code=r'''
def kt(tuoi):
    if tuoi < 0:
        raise ValueError("âm")
    if not isinstance(tuoi, int):
        raise TypeError("không phải int")
    return tuoi

try:
    kt("20")
except TypeError as e:
    print("T:", e)
except ValueError as e:
    print("V:", e)
''',
             options=["T: '<' not supported between instances of 'str' and 'int'",
                      "T: không phải int", "V: âm", "20"], answer=0, verify="stdout",
             explain=r'''Phép so sánh `"20" < 0` chạy **trước** và tự gây `TypeError` của Python, nên thông báo là của Python chứ không phải `"không phải int"`. Bài học: kiểm tra **kiểu** trước rồi mới so sánh **giá trị**.'''),
        dict(id="bk-exc-049", topic="exc", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def xu_ly(x, nhat_ky):
    try:
        kq = 10 / x
        nhat_ky.append("ok")
        return kq
    except ZeroDivisionError:
        nhat_ky.append("chia 0")
        return None
    finally:
        nhat_ky.append("đóng")

nk = []
xu_ly(2, nk)
xu_ly(0, nk)
print(nk)
''',
             options=["['ok', 'đóng', 'chia 0', 'đóng']", "['ok', 'chia 0', 'đóng']",
                      "['ok', 'chia 0']", "['ok', 'đóng', 'chia 0']"], answer=0, verify="stdout",
             explain=r'''Mỗi lời gọi đều chạy `finally` trước khi trả giá trị: lần 1 ghi `ok` rồi `đóng`; lần 2 lỗi chia 0 nên ghi `chia 0` rồi `đóng`. Có hai lời gọi nên `đóng` xuất hiện hai lần.'''),
    ],
    exercises=[
        dict(id="bk-exc-e01", topic="exc", level=1, mode="function",
             title="Tra điểm có giá trị mặc định",
             recap=r'''
Truy cập một key không có trong dict, ví dụ `bang["Chi"]`, gây `KeyError`. Thay vì để chương trình
dừng, ta bắt lỗi đó:

```python
try:
    <lệnh có thể lỗi>
except KeyError:
    <làm gì khi thiếu key>
```

`return` đặt trong `try` hoặc trong `except` đều kết thúc hàm ngay như bình thường.
''',
             example=r'''
Đổi một chuỗi sang số nguyên, nếu không đổi được thì trả về `0`:

```python
def doc_so(s):
    try:
        return int(s)          # có thể gây ValueError
    except ValueError:
        return 0

print(doc_so("42"))            # 42
print(doc_so("bốn hai"))       # 0
```

Bài dưới đây dùng cùng khung, nhưng thao tác có thể lỗi là tra dict và giá trị thay thế do người
gọi truyền vào.
''',
             statement=r'''
Viết hàm `tra_diem(bang, ten, mac_dinh)`:

- nếu `ten` có trong dict `bang` thì trả về điểm của người đó;
- nếu không có thì trả về `mac_dinh`.

Ví dụ: với `bang = {"An": 9, "Binh": 0}`, `tra_diem(bang, "An", -1)` trả về `9`, còn
`tra_diem(bang, "Chi", -1)` trả về `-1`.

Yêu cầu: dùng `try/except KeyError` (không dùng `in` hay `get`).
''',
             starter=r'''
def tra_diem(bang, ten, mac_dinh):
    """Trả về bang[ten] nếu có, ngược lại trả về mac_dinh.

    Tham số:
        bang (dict): tên -> điểm.
        ten (str): tên cần tra.
        mac_dinh: giá trị trả về khi không có tên trong bảng.
    """
    # Viết code của bạn ở đây (dùng try/except KeyError)
    pass
''',
             solution=r'''
def tra_diem(bang, ten, mac_dinh):
    """Trả về bang[ten] nếu có, ngược lại trả về mac_dinh."""
    try:
        return bang[ten]
    except KeyError:
        return mac_dinh
''',
             hints=["Đặt `return bang[ten]` trong khối `try`.",
                    "Thêm nhánh `except KeyError:` trả về `mac_dinh`."],
             tests=[dict(call='tra_diem({"An": 9, "Binh": 0}, "An", -1)', expect="9"),
                    dict(call='tra_diem({"An": 9, "Binh": 0}, "Chi", -1)', expect="-1"),
                    dict(call='tra_diem({"An": 9, "Binh": 0}, "Binh", 5)', expect="0"),
                    dict(call='tra_diem({}, "An", 0)', expect="0"),
                    dict(call='tra_diem({"an": 7}, "An", "không có")', expect="'không có'"),
                    dict(call='tra_diem({"Dung": 7.5}, "Dung", None)', expect="7.5")]),
        dict(id="bk-exc-e02", topic="exc", level=2, mode="function",
             title="Đổi chuỗi sang số nguyên hoặc số thực",
             recap=r'''
`int(s)` ném `ValueError` khi `s` không phải chuỗi số nguyên (ví dụ `"3.5"`, `"abc"`, `""`).
`float(s)` chấp nhận nhiều dạng hơn (`"3.5"`, `"1e2"`, `"7"`) nhưng vẫn ném `ValueError` với `"abc"`.
Cả hai đều bỏ qua khoảng trắng ở hai đầu chuỗi.

Có thể đặt một khối `try/except` **bên trong** nhánh `except` của khối khác để "thử cách thứ hai"
khi cách thứ nhất thất bại.
''',
             example=r'''
Lấy phần tử theo chỉ số; nếu chỉ số vượt phạm vi thì thử lấy phần tử cuối; nếu list rỗng thì trả về
`None`:

```python
def lay_hoac_cuoi(ds, i):
    try:
        return ds[i]
    except IndexError:
        try:
            return ds[-1]          # cách thứ hai
        except IndexError:
            return None            # cả hai cách đều thất bại

print(lay_hoac_cuoi([4, 5], 9))    # 5
print(lay_hoac_cuoi([], 0))        # None
```
''',
             statement=r'''
Viết hàm `chuyen_so(s)` nhận một chuỗi và:

1. nếu `int(s)` thành công thì trả về số nguyên đó;
2. nếu không, nhưng `float(s)` thành công thì trả về số thực đó;
3. nếu cả hai đều thất bại thì trả về `None`.

Ví dụ: `chuyen_so("12")` trả về `12` (kiểu `int`), `chuyen_so("3.5")` trả về `3.5`,
`chuyen_so("abc")` trả về `None`.
''',
             starter=r'''
def chuyen_so(s):
    """Đổi chuỗi s sang int nếu được, nếu không thì sang float, nếu không nữa thì trả về None."""
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def chuyen_so(s):
    """Đổi chuỗi s sang int nếu được, nếu không thì sang float, nếu không nữa thì trả về None."""
    try:
        return int(s)
    except ValueError:
        try:
            return float(s)
        except ValueError:
            return None
''',
             hints=["Thử `int(s)` trước trong một khối `try`.",
                    "Trong nhánh `except ValueError` của khối thứ nhất, mở một khối `try` mới để thử `float(s)`.",
                    "Thứ tự quan trọng: thử `float` trước thì `\"12\"` sẽ thành `12.0` chứ không phải `12`."],
             tests=[dict(call='chuyen_so("12")', expect="12"),
                    dict(call='type(chuyen_so("12")).__name__', expect="'int'",
                         label='kiểu của chuyen_so("12") phải là int'),
                    dict(call='chuyen_so("3.5")', expect="3.5"),
                    dict(call='chuyen_so("abc")', expect="None"),
                    dict(call='chuyen_so(" 7 ")', expect="7"),
                    dict(call='chuyen_so("1e2")', expect="100.0"),
                    dict(call='chuyen_so("")', expect="None"),
                    dict(call='chuyen_so("-0.5")', expect="-0.5")]),
        dict(id="bk-exc-e03", topic="exc", level=3, mode="function",
             title="Chia hàng loạt và thống kê lỗi",
             recap=r'''
Một khối `try` có thể có **nhiều nhánh `except`**, mỗi nhánh xử lý một loại lỗi. Python xét các
nhánh từ trên xuống và chỉ chạy **nhánh đầu tiên khớp**.

Khi lệnh đầu tiên trong `try` đã lỗi thì các lệnh sau nó không chạy, nên với cùng một dữ liệu chỉ
có **một** lỗi được ghi nhận: lỗi xảy ra sớm nhất.

Đặt `try` **bên trong** vòng lặp để mỗi phần tử lỗi chỉ ảnh hưởng chính nó.
''',
             example=r'''
Mỗi chuỗi trong `cac_chi_so` là một chỉ số. Lấy các phần tử tương ứng của `ds`, đồng thời đếm số chỉ
số không phải số nguyên và số chỉ số vượt phạm vi:

```python
def lay_nhieu(ds, cac_chi_so):
    lay_duoc = []
    sai_kieu = 0
    vuot = 0
    for s in cac_chi_so:
        try:
            lay_duoc.append(ds[int(s)])    # int(s) chạy trước, rồi mới tới ds[...]
        except ValueError:
            sai_kieu += 1
        except IndexError:
            vuot += 1
    return lay_duoc, sai_kieu, vuot

print(lay_nhieu([10, 20, 30], ["0", "x", "7", "2"]))   # ([10, 30], 1, 1)
```
''',
             statement=r'''
Mỗi phần tử của list `ds` là một chuỗi có dạng `"a/b"` (đúng một dấu `/`). Viết hàm
`chia_hang_loat(ds)` trả về bộ ba `(ket_qua, loi_so, loi_chia_0)`:

- `ket_qua`: list các giá trị `a / b` (số thực) của những chuỗi hợp lệ, theo thứ tự xuất hiện;
- `loi_so`: số chuỗi có `a` hoặc `b` không đổi được sang `int` (`ValueError`);
- `loi_chia_0`: số chuỗi có `b` bằng 0 (`ZeroDivisionError`).

Chuỗi như `"x/0"` tính là **lỗi số** vì phải đổi được sang số thì mới tới bước chia.

Ví dụ: `chia_hang_loat(["6/3", "1/0", "x/2", "5/2"])` trả về `([2.0, 2.5], 1, 1)`.

Gợi ý tách: `"6/3".split("/")` cho `["6", "3"]`.
''',
             starter=r'''
def chia_hang_loat(ds):
    """Tính a / b cho từng chuỗi "a/b" và đếm hai loại lỗi.

    Trả về:
        tuple: (ket_qua, loi_so, loi_chia_0).
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def chia_hang_loat(ds):
    """Tính a / b cho từng chuỗi "a/b" và đếm hai loại lỗi."""
    ket_qua = []
    loi_so = 0
    loi_chia_0 = 0
    for s in ds:
        phan = s.split("/")
        try:
            a = int(phan[0])
            b = int(phan[1])
            ket_qua.append(a / b)
        except ValueError:
            loi_so += 1
        except ZeroDivisionError:
            loi_chia_0 += 1
    return ket_qua, loi_so, loi_chia_0
''',
             hints=["Ba biến tích luỹ khởi tạo ngoài vòng lặp: một list rỗng và hai bộ đếm bằng 0.",
                    "Trong vòng lặp: tách chuỗi, rồi đặt `int(...)` và phép chia trong cùng một khối `try`.",
                    "Hai nhánh `except ValueError` và `except ZeroDivisionError`, mỗi nhánh tăng bộ đếm của nó. Cuối hàm `return ket_qua, loi_so, loi_chia_0`."],
             tests=[dict(call='chia_hang_loat(["6/3", "1/0", "x/2", "5/2"])', expect="([2.0, 2.5], 1, 1)"),
                    dict(call="chia_hang_loat([])", expect="([], 0, 0)"),
                    dict(call='chia_hang_loat(["0/5"])', expect="([0.0], 0, 0)"),
                    dict(call='chia_hang_loat(["7/0", "8/0"])', expect="([], 0, 2)"),
                    dict(call='chia_hang_loat(["x/0"])', expect="([], 1, 0)"),
                    dict(call='chia_hang_loat(["a/b", "3/c", " 9 / 3 "])', expect="([3.0], 2, 0)"),
                    dict(call='chia_hang_loat(["10/4", "-6/3"])', expect="([2.5, -2.0], 0, 0)")]),
    ],
)


# ---- Hàm sinh câu hỏi (số liệu ngẫu nhiên, đáp án lấy bằng cách chạy thật) ----

_LOI = ["ValueError", "IndexError", "ZeroDivisionError", "KeyError", "TypeError"]


def gen_thu_tu_try(rng):
    """Thứ tự in của try / except / (except mặc định) / (finally) với lệnh gây lỗi ngẫu nhiên."""
    k = rng.randint(2, 6)
    tu = rng.choice(["ab", "x1", "mot", "3.5", "?", "hai"])
    lenh, loi = rng.choice([
        (f"n = int('{rng.randint(10, 99)}')", None),
        (f"n = int('{tu}')", "ValueError"),
        (f"n = [1, 2][{k}]", "IndexError"),
        (f"n = {rng.randint(5, 30)} // 0", "ZeroDivisionError"),
        (f"n = {{'a': 1}}['{rng.choice('bcxyz')}']", "KeyError"),
        (f"n = 'so' + {k}", "TypeError"),
    ])
    bat = rng.choice(_LOI)
    if loi is not None and rng.random() < 0.5:
        bat = loi
    co_mac_dinh = (loi is not None and bat != loi) or rng.random() < 0.3
    co_finally = rng.random() < 0.6
    dong = ["try:", '    print("A")', "    " + lenh, '    print("B")', f"except {bat}:", '    print("C")']
    if co_mac_dinh:
        dong += ["except:", '    print("X")']
    if co_finally:
        dong += ["finally:", '    print("D")']
    dong.append('print("E")')
    code = "\n".join(dong)

    fin = ["D"] if co_finally else []
    xu_ly = [] if loi is None else (["C"] if loi == bat else ["X"])
    nham_nhanh = ["X"] if xu_ly == ["C"] else ["C"]
    j = "\n".join
    sai = [
        j(["A", "B"] + xu_ly + fin + ["E"]),     # nghĩ phần còn lại của try vẫn chạy
        j(["A"] + xu_ly + ["E"]),                # quên finally
        j(["A"] + nham_nhanh + fin + ["E"]),     # nhầm nhánh except
        j(["A", "B"] + fin + ["E"]),             # nghĩ không có lỗi
        j(["A"] + xu_ly + fin),                  # quên lệnh sau khối try
        j(fin + ["A"] + xu_ly + ["E"]),          # nghĩ finally chạy trước
        j(["A", "B", "C"] + fin + ["E"]),        # nghĩ except luôn chạy
        j(["A", "C", "X"] + fin + ["E"]),        # nghĩ chạy mọi nhánh
    ]
    opts, ans = options(run(code), sai)

    if loi is None:
        y = f"`{lenh}` không gây lỗi nên khối `try` chạy hết (in A và B) và không nhánh `except` nào chạy"
    elif loi == bat:
        y = f"`{lenh}` gây `{loi}`, nên `print(\"B\")` bị bỏ qua và nhánh `except {bat}` khớp, in C"
    else:
        y = (f"`{lenh}` gây `{loi}`, nên `print(\"B\")` bị bỏ qua; nhánh `except {bat}` không khớp nên "
             f"nhánh `except:` mặc định chạy, in X")
    y += "; `finally` luôn chạy nên in D" if co_finally else ""
    y += "; cuối cùng chương trình chạy tiếp lệnh sau khối try, in E."
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2, explain="Lệnh " + y)


_GIAI_THICH_LOI = {
    "ValueError": "đúng kiểu nhưng giá trị không hợp lệ",
    "TypeError": "thao tác trên kiểu không tương thích",
    "IndexError": "chỉ số vượt phạm vi của list",
    "KeyError": "key không có trong dict",
    "ZeroDivisionError": "chia (hoặc lấy dư) cho 0",
    "NameError": "dùng một tên chưa từng được gán",
}
_NHAM = {
    "ValueError": ["TypeError", "IndexError"],
    "TypeError": ["ValueError", "NameError"],
    "IndexError": ["KeyError", "ValueError"],
    "KeyError": ["IndexError", "NameError"],
    "ZeroDivisionError": ["ValueError", "TypeError"],
    "NameError": ["KeyError", "ValueError"],
    None: ["ValueError", "TypeError"],
}
_TAT_CA_LOI = ["ValueError", "TypeError", "IndexError", "KeyError", "ZeroDivisionError", "NameError"]


def gen_loai_ngoai_le(rng):
    """Một biểu thức ngẫu nhiên: chạy được thì in gì, hay gây ngoại lệ nào?"""
    a, b, c = rng.randint(2, 30), rng.randint(2, 30), rng.randint(2, 30)
    tu = rng.choice(["abc", "hai", "x7", "3,5", "mot", "?"])
    ten = rng.choice(["tong_diem", "diem_tb", "so_luong", "ket_qua"])
    bieu_thuc, loi = rng.choice([
        (f"int('{tu}')", "ValueError"),
        (f"int(' {a} ')", None),
        (f"[{a}, {b}, {c}][{rng.randint(3, 6)}]", "IndexError"),
        (f"[{a}, {b}, {c}][-1]", None),
        (f"{a} / 0", "ZeroDivisionError"),
        (f"{a} % 0", "ZeroDivisionError"),
        (f"{{'x': {a}}}['y']", "KeyError"),
        (f"'{tu}' + {a}", "TypeError"),
        (f"'ab' * {rng.randint(2, 4)}", None),
        (f"len({a})", "TypeError"),
        (f"float('{a}.{b}')", None),
        (f"{ten} + 1", "NameError"),
    ])
    code = f"x = {bieu_thuc}\nprint(x)"
    dung = run(code)
    nhom = _NHAM[loi] + [t for t in _TAT_CA_LOI if t not in _NHAM[loi]]
    sai = ["Lỗi " + t for t in nhom if t != loi]
    if loi is not None:
        sai.insert(1, "(không in gì)")
    opts, ans = options(dung, sai)
    if loi is None:
        y = f"`{bieu_thuc}` hợp lệ nên không có ngoại lệ, chương trình in `{dung}`."
    else:
        y = f"`{bieu_thuc}` gây `{loi}`: {_GIAI_THICH_LOI[loi]}. Lỗi xảy ra trước `print` nên không có gì được in."
    return dict(q="Chạy đoạn code sau thì kết quả là gì? Nếu chương trình dừng vì ngoại lệ, chọn tên ngoại lệ đó.",
                code=code, options=opts, answer=ans, level=1, explain=y)


def gen_ham_nhieu_except(rng):
    """Hàm có hai nhánh except trả về hai giá trị khác nhau, gọi với ba đối số ngẫu nhiên."""
    n = rng.choice([12, 18, 20, 24, 30, 36, 40, 60])
    uoc = [d for d in range(2, n) if n % d == 0]
    va, vz = rng.sample([-1, -2, 0, 99, 100], 2)
    nhap = [str(rng.choice(uoc)), "0", rng.choice(["a", "x", "2.5", "", "ba"]), str(rng.choice(uoc))]
    rng.shuffle(nhap)
    nhap = nhap[:3]
    if all(s.isdigit() and s != "0" for s in nhap):
        nhap[rng.randrange(3)] = "0"
    code = (f"def f(s):\n    try:\n        return {n} // int(s)\n    except ValueError:\n        return {va}\n"
            f"    except ZeroDivisionError:\n        return {vz}\n\n"
            f"print(f({nhap[0]!r}), f({nhap[1]!r}), f({nhap[2]!r}))")

    def mo_hinh(s, doi_nhanh=False, chia_thuc=False):
        try:
            d = int(s)
        except ValueError:
            return vz if doi_nhanh else va
        if d == 0:
            return va if doi_nhanh else vz
        return n / d if chia_thuc else n // d

    def dong(**kw):
        return " ".join(str(mo_hinh(s, **kw)) for s in nhap)

    sai = [dong(doi_nhanh=True), dong(chia_thuc=True), dong(doi_nhanh=True, chia_thuc=True),
           " ".join(str(mo_hinh(s)) if s.isdigit() and s != "0" else "None" for s in nhap),
           "Lỗi ValueError", "Lỗi ZeroDivisionError"]
    opts, ans = options(run(code), sai)
    y = (f"Chuỗi không đổi được sang `int` gây `ValueError` nên trả về {va}; chuỗi `'0'` đổi được nhưng "
         f"chia cho 0 gây `ZeroDivisionError` nên trả về {vz}; còn lại trả về `{n} // int(s)` (chia lấy nguyên). "
         f"Mọi lỗi đều được bắt trong hàm nên chương trình không dừng.")
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2, explain=y)


def gen_try_trong_ngoai_vong_lap(rng):
    """Vị trí của try (trong hay ngoài vòng lặp) quyết định vòng lặp có chạy tiếp sau lỗi không."""
    so = [str(rng.randint(-5, 20)) for _ in range(rng.randint(3, 4))]
    rac = rng.sample(["a", "x", "3.5", "", "hai", "1e2"], rng.randint(1, 2))
    ds = so + rac
    rng.shuffle(ds)
    if ds[-1] in rac and rng.random() < 0.7:
        ds.append(str(rng.randint(1, 9)))      # có số đứng sau phần tử lỗi để thấy rõ khác biệt
    hop_le = [int(s) for s in ds if s not in rac]
    dau = next(i for i, s in enumerate(ds) if s in rac)
    truoc_loi = sum(int(s) for s in ds[:dau])
    so_loi = sum(1 for s in ds if s in rac)
    if rng.random() < 0.5:
        code = (f"tong = 0\ndem_loi = 0\nfor s in {ds!r}:\n    try:\n        tong += int(s)\n"
                f"    except ValueError:\n        dem_loi += 1\nprint(tong, dem_loi)")
        sai = [f"{truoc_loi} 1", f"{sum(hop_le)} 0", f"{truoc_loi} {so_loi}", f"{sum(hop_le)} {len(ds)}",
               f"{sum(hop_le)} {so_loi + 1}", "Lỗi ValueError"]
        y = (f"`try` nằm **trong** vòng lặp nên mỗi chuỗi lỗi chỉ làm tăng `dem_loi`, vòng lặp vẫn chạy hết: "
             f"tổng các số hợp lệ là {sum(hop_le)}, có {so_loi} chuỗi không đổi được.")
    else:
        code = (f"tong = 0\ntry:\n    for s in {ds!r}:\n        tong += int(s)\nexcept ValueError:\n"
                f"    print(\"dừng\")\nprint(tong)")
        sai = [f"dừng\n{sum(hop_le)}", f"{sum(hop_le)}", f"{truoc_loi}", "dừng\n0",
               f"dừng\n{truoc_loi}\n{sum(hop_le)}", "Lỗi ValueError"]
        y = (f"`try` bao **ngoài** vòng lặp: gặp chuỗi lỗi đầu tiên {ds[dau]!r} thì nhảy thẳng ra `except` "
             f"và vòng lặp kết thúc luôn, nên chỉ cộng được các số đứng trước nó: tổng {truoc_loi}.")
    opts, ans = options(run(code), sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2, explain=y)


def gen_assert_vong_lap(rng):
    """assert trong hàm được gọi lặp lại: dừng ở phần tử vi phạm đầu tiên."""
    gioi_han = rng.randint(5, 9)
    dk, kiem, thong_bao = rng.choice([
        ("x >= 0", lambda x: x >= 0, "âm"),
        (f"x <= {gioi_han}", lambda x: x <= gioi_han, "quá lớn"),
        ("x % 2 == 0", lambda x: x % 2 == 0, "lẻ"),
    ])
    he_so = rng.randint(2, 4)
    ds = [rng.randint(-3, 12) for _ in range(rng.randint(4, 5))]
    if rng.random() < 0.75 and all(kiem(x) for x in ds):
        ds[rng.randrange(1, len(ds))] = next(v for v in [-2, gioi_han + 3, 7, 11] if not kiem(v))
    code = (f"def xu_ly(x):\n    assert {dk}, \"{thong_bao} \" + str(x)\n    return x * {he_so}\n\n"
            f"kq = []\ntry:\n    for x in {ds!r}:\n        kq.append(xu_ly(x))\n"
            f"except AssertionError as e:\n    print(\"Lỗi:\", e)\nprint(kq)")
    vi_pham = [x for x in ds if not kiem(x)]
    dat = [x * he_so for x in ds if kiem(x)]
    if vi_pham:
        i = ds.index(vi_pham[0])
        truoc = [x * he_so for x in ds[:i]]
        sai = [f"Lỗi: {thong_bao} {vi_pham[0]}\n{dat}", f"{dat}", f"Lỗi: {thong_bao} {vi_pham[0]}",
               f"Lỗi: {thong_bao} {vi_pham[-1]}\n{truoc}",
               f"Lỗi: {thong_bao} {vi_pham[0]}\n{[x * he_so for x in ds[:i + 1]]}",
               f"{[x * he_so for x in ds]}", f"Lỗi: {vi_pham[0]}\n{truoc}"]
        dau = (f"Các phần tử trước {vi_pham[0]} thoả `{dk}` nên được nhân {he_so} và thêm vào `kq`. Tới {vi_pham[0]}"
               if i > 0 else f"Ngay phần tử đầu tiên {vi_pham[0]} đã không thoả `{dk}`, nên `kq` vẫn rỗng; tại đó")
        y = (f"{dau} thì `assert` ném `AssertionError`, vòng lặp dừng ngay; lỗi được bắt nên in thông báo "
             f"rồi in `kq` hiện có: {truoc}.")
    else:
        sai = [f"Lỗi: {thong_bao} {ds[0]}\n[]", f"{ds}", f"Lỗi: {thong_bao}\n{dat}", "[]", f"{dat[:-1]}"]
        y = f"Mọi phần tử đều thoả `{dk}` nên không có `AssertionError`; `kq` chứa mọi phần tử nhân {he_so}."
    opts, ans = options(run(code), sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2, explain=y)


def gen_finally_return(rng):
    """Hàm có return trong try/except và print trong finally, gọi hai lần trong một biểu thức."""
    n = rng.choice([12, 20, 24, 30, 36])
    v = rng.choice([-1, 0, 100])
    uoc = [d for d in range(1, n + 1) if n % d == 0]
    a, b = rng.choice(uoc), rng.choice([0, rng.choice(uoc)])
    if rng.random() < 0.5:
        a, b = b, a
    code = (f"def f(x):\n    try:\n        print(\"thử\", x)\n        return {n} // x\n"
            f"    except ZeroDivisionError:\n        print(\"lỗi\")\n        return {v}\n"
            f"    finally:\n        print(\"dọn\")\n\nprint(f({a}) + f({b}))")

    def kq(x):
        return v if x == 0 else n // x

    def khoi(x, co_don=True, don_truoc=False):
        phan = [f"thử {x}"] + (["lỗi"] if x == 0 else [])
        if not co_don:
            return phan
        return (["dọn"] + phan) if don_truoc else (phan + ["dọn"])

    tong = kq(a) + kq(b)
    j = "\n".join
    sai = [
        j(khoi(a, co_don=a != 0) + khoi(b, co_don=b != 0) + [str(tong)]),   # nghĩ finally bị bỏ khi lỗi
        j(khoi(a, False) + khoi(b, False) + [str(tong)]),                    # quên finally
        j(khoi(a, don_truoc=True) + khoi(b, don_truoc=True) + [str(tong)]),  # nghĩ finally chạy trước
        j(khoi(a) + khoi(b) + [str(tong + 1)]),
        j(khoi(a) + khoi(b)),
        j(khoi(a) + [str(kq(a))] + khoi(b) + [str(kq(b))]),
    ]
    opts, ans = options(run(code), sai)
    y = (f"Mỗi lời gọi in `thử x`, nếu x là 0 thì in `lỗi`; dù `return` nằm trong `try` hay `except`, `finally` "
         f"vẫn chạy trước khi hàm trả về nên luôn in `dọn`. Biểu thức cộng được tính sau khi cả hai lời gọi xong: "
         f"{kq(a)} + {kq(b)} = {tong}.")
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=3, explain=y)


GENERATORS = [gen_loai_ngoai_le, gen_thu_tu_try, gen_ham_nhieu_except, gen_try_trong_ngoai_vong_lap,
              gen_assert_vong_lap, gen_finally_return]
