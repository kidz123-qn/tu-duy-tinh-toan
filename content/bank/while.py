from genlib import run, options

BANK = dict(
    topic="while",
    recap=r'''
**Vòng lặp `while`** lặp lại thân vòng lặp **chừng nào điều kiện lặp còn đúng**. Dùng khi không biết
trước phải lặp bao nhiêu lần (đoán số tới khi đúng, chia đôi tới khi còn 1, đọc tới khi gặp giá trị kết thúc).

```python
while <điều_kiện_lặp>:      # còn gọi là guard
    <thân vòng lặp>
```

**Luồng thực thi:** kiểm tra điều kiện → nếu `True` thì chạy thân rồi quay lại kiểm tra → nếu `False`
thì thoát, chạy lệnh đầu tiên sau vòng lặp. Điều kiện được kiểm tra **cả trước lượt đầu tiên**, nên thân có
thể chạy 0 lần.

**Vòng lặp vô hạn:** điều kiện không bao giờ thành `False` (quên cập nhật biến, cập nhật sai chiều).
Dừng chương trình bằng `Ctrl + C` (`KeyboardInterrupt`).

**4 câu hỏi thiết kế vòng lặp:**

| | Câu hỏi | Nghĩa |
|---|---|---|
| Q1 | Bắt đầu đúng chưa? | Khởi tạo biến đúng giá trị trước vòng lặp |
| Q2 | Giữ đúng quan hệ giữa các biến? | Mỗi lượt cập nhật để các biến luôn nhất quán (*loop invariant*) |
| Q3 | Có tiến bộ không? | Mỗi lượt đưa điều kiện lặp tiến dần về `False` |
| Q4 | Dừng đúng chưa? | Khi dừng, mục tiêu đã đạt |

**Biến cờ và `break`:** biến cờ (`still_playing = True`) điều khiển việc còn lặp hay không; `break`
dừng **ngay** vòng lặp **trong cùng** chứa nó. `while True:` + `break` hợp khi điểm dừng nằm giữa thân.

**`for` và `while`:** mọi vòng `for` viết lại được bằng `while` (dùng `iter`, `next`, `StopIteration`),
nên `while` tổng quát hơn; `for` vẫn nên dùng khi duyệt một dãy cho trước vì ngắn gọn, dễ đọc.
Đệ quy mạnh hơn `for` và tương đương `while`.
''',
    examples=[
        dict(title="Truy vết một vòng while", md=r'''
**Đề:** đoạn code sau in ra gì?

```python
x = 5
dem = 0
while x < 40:
    x = x * 2 + 1
    dem += 1
print(dem, x)
```

**Cách làm:** lập bảng, mỗi dòng là trạng thái **ngay trước** lần kiểm tra điều kiện.

| Lần kiểm tra | `x` | `dem` | `x < 40`? |
|---|---|---|---|
| 1 | 5 | 0 | đúng → chạy thân |
| 2 | 11 | 1 | đúng |
| 3 | 23 | 2 | đúng |
| 4 | 47 | 3 | **sai** → thoát |

Thoát vòng lặp rồi mới chạy `print`. **Đáp án:** `3 47`. Lưu ý giá trị cuối của `x` **vượt** 40, vì
điều kiện chỉ được kiểm tra sau khi cả thân đã chạy xong.
'''),
        dict(title="Thiết kế vòng lặp bằng 4 câu hỏi", md=r'''
**Đề:** viết vòng lặp tính tổng các số `1 + 2 + 3 + ...` cho tới khi tổng **vượt quá** `n`, rồi cho biết
đã cộng bao nhiêu số.

1. **Q1 – bắt đầu đúng:** `tong = 0`, `k = 0` (chưa cộng số nào).
2. **Q2 – giữ quan hệ:** sau mỗi lượt, `tong` luôn bằng `1 + 2 + ... + k`. Muốn vậy phải tăng `k` rồi
   cộng `k` vào `tong`.
3. **Q3 – có tiến bộ:** `tong` tăng sau mỗi lượt, nên điều kiện `tong <= n` chắc chắn sẽ thành sai.
4. **Q4 – dừng đúng:** khi thoát, `tong > n` và `k` là số các số đã cộng.

```python
def dem_so_hang(n):
    tong = 0
    k = 0
    while tong <= n:
        k += 1
        tong += k
    return k

print(dem_so_hang(10))    # 1+2+3+4 = 10 chưa vượt, cộng thêm 5 thành 15 -> 5
```
'''),
        dict(title="Biến cờ hay break?", md=r'''
**Đề:** tìm vị trí số âm đầu tiên trong list `ds` (giả sử chắc chắn có).

**Cách 1 – biến cờ:** điều kiện lặp nằm ở dòng `while`, dễ thấy khi nào dừng.

```python
i = 0
chua_thay = True
while chua_thay:
    if ds[i] < 0:
        chua_thay = False
    else:
        i += 1
```

**Cách 2 – `while True` và `break`:** điểm dừng nằm giữa thân, code ngắn hơn.

```python
i = 0
while True:
    if ds[i] < 0:
        break
    i += 1
```

Hai cách cho cùng kết quả. Slide nhắc: `break` dễ bị lạm dụng, chỉ dùng khi nó làm code **rõ hơn**;
và trong vòng lặp lồng nhau, `break` chỉ dừng vòng **trong cùng**.
'''),
    ],
    questions=[
        # ---- Mức 1: cơ bản --------------------------------------------------
        dict(id="bk-while-001", topic="while", type="concept", level=1,
             q="Vòng lặp `while` tiếp tục lặp **khi nào**?",
             options=["Chừng nào điều kiện lặp còn có giá trị `True`",
                      "Cho tới khi điều kiện lặp có giá trị `True`",
                      "Đúng một số lần cố định được ghi sau từ khóa `while`",
                      "Cho tới khi chạy hết các phần tử của một dãy"], answer=0,
             explain=r'''`while` lặp khi điều kiện còn đúng và dừng khi nó sai. "Chạy hết các phần tử của một dãy" là cách `for` hoạt động.'''),
        dict(id="bk-while-002", topic="while", type="concept", level=1,
             q="Điều kiện lặp của `while` được kiểm tra vào thời điểm nào?",
             options=["Trước mỗi lượt chạy thân vòng lặp, kể cả trước lượt đầu tiên",
                      "Sau khi thân vòng lặp đã chạy ít nhất một lần",
                      "Chỉ một lần duy nhất, ngay khi bắt đầu vòng lặp",
                      "Sau mỗi câu lệnh bên trong thân vòng lặp"], answer=0,
             explain=r'''Điều kiện được kiểm tra trước mỗi lượt. Nếu ngay lần đầu đã sai thì thân chạy **0 lần**. Python không kiểm tra lại giữa chừng sau từng câu lệnh của thân.'''),
        dict(id="bk-while-003", topic="while", type="concept", level=1,
             q="Tình huống nào **hợp với `while`** hơn `for`?",
             options=["Hỏi mật khẩu cho tới khi người dùng nhập đúng",
                      "In tất cả phần tử của một list cho trước",
                      "Tính tổng các số từ 1 đến 100",
                      "In mỗi ký tự của một chuỗi trên một dòng"], answer=0,
             explain=r'''Không biết trước người dùng sẽ nhập sai bao nhiêu lần, nên dùng `while`. Ba việc còn lại đều duyệt một dãy biết trước nên `for` ngắn gọn hơn.'''),
        dict(id="bk-while-004", topic="while", type="concept", level=1,
             q="Trong `while <biểu thức>:`, phần `<biểu thức>` còn được gọi là gì?",
             options=["Điều kiện lặp (loop condition, guard)",
                      "Biến vòng lặp (loop variable)",
                      "Thân vòng lặp (loop body)",
                      "Biến tích luỹ (accumulator)"], answer=0,
             explain=r'''Slide gọi đó là điều kiện lặp hay *guard*. Thân vòng lặp là các câu lệnh thụt lề bên dưới; biến vòng lặp là khái niệm của `for x in seq`.'''),
        dict(id="bk-while-005", topic="while", type="concept", level=1,
             q="Theo slide, **mục tiêu thiết kế** của điều kiện lặp là gì?",
             options=["Mỗi lượt lặp phải đưa điều kiện tiến dần về `False`, trừ khi cố ý lặp vô hạn",
                      "Điều kiện lặp phải luôn là `True` để vòng lặp chạy đủ lâu",
                      "Điều kiện lặp chỉ được chứa đúng một biến",
                      "Điều kiện lặp phải được viết dưới dạng một biến cờ"], answer=0,
             explain=r'''Nếu điều kiện không bao giờ thành `False` thì vòng lặp chạy mãi. Biến cờ chỉ là một cách, không bắt buộc; điều kiện có thể là biểu thức bất kỳ như `amount < 2 * initial`.'''),
        dict(id="bk-while-006", topic="while", type="concept", level=1,
             q="Lệnh `break` đặt trong thân một vòng lặp có tác dụng gì?",
             options=["Dừng ngay vòng lặp chứa nó và chạy tiếp lệnh sau vòng lặp đó",
                      "Bỏ qua phần còn lại của lượt hiện tại rồi sang lượt kế tiếp",
                      "Dừng toàn bộ chương trình",
                      "Quay lại kiểm tra điều kiện lặp từ đầu"], answer=0,
             explain=r'''`break` thoát hẳn vòng lặp. "Bỏ qua phần còn lại của lượt rồi sang lượt kế tiếp" là lệnh `continue`, không phải `break`.'''),
        dict(id="bk-while-007", topic="while", type="concept", level=1,
             q="Câu hỏi thiết kế **Q1. Bắt đầu đúng chưa?** yêu cầu kiểm tra điều gì?",
             options=["Các biến đã được khởi tạo đúng giá trị trước khi vào vòng lặp",
                      "Lượt lặp đầu tiên không được gây lỗi",
                      "Điều kiện lặp phải đúng ở lần kiểm tra đầu tiên",
                      "Thân vòng lặp phải bắt đầu bằng một lệnh `print`"], answer=0,
             explain=r'''Q1 là về khởi tạo, ví dụ `still_playing = True` hay `num_tries = 0`. Điều kiện lặp hoàn toàn có thể sai ngay từ đầu nếu không cần lặp lần nào.'''),
        dict(id="bk-while-008", topic="while", type="concept", level=1,
             q="Câu hỏi thiết kế **Q4. Dừng đúng chưa?** yêu cầu kiểm tra điều gì?",
             options=["Khi vòng lặp kết thúc thì mục tiêu của nó đã đạt được",
                      "Vòng lặp kết thúc trong vòng một giây",
                      "Vòng lặp luôn kết thúc bằng lệnh `break`",
                      "Biến đếm bằng đúng số phần tử của dãy"], answer=0,
             explain=r'''Ví dụ trò chơi đoán số: khi thoát vòng lặp thì `num == the_num`. Một vòng lặp dừng nhưng chưa đạt mục tiêu (dừng sớm hoặc muộn một lượt) vẫn là sai.'''),
        dict(id="bk-while-009", topic="while", type="concept", level=1,
             q="Khi điều kiện lặp có giá trị `False`, chương trình chạy tiếp ở đâu?",
             options=["Ở câu lệnh đầu tiên ngay sau vòng lặp (không thụt lề vào thân)",
                      "Ở câu lệnh đầu tiên của thân vòng lặp",
                      "Ở dòng `while`, để kiểm tra lại điều kiện",
                      "Chương trình dừng hẳn"], answer=0,
             explain=r'''Điều kiện sai thì Python bỏ qua thân và chạy lệnh kế tiếp ở cùng mức thụt lề với dòng `while`.'''),
        dict(id="bk-while-010", topic="while", type="concept", level=1,
             q="Vì sao trò chơi đoán số trong slide chuyển từ `for i in range(5)` sang `while still_playing`?",
             options=["Để người chơi đoán không giới hạn số lần cho tới khi đúng",
                      "Vì `for` không dùng được với `input()`",
                      "Vì `while` chạy nhanh hơn `for`",
                      "Để người chơi chỉ được đoán đúng một lần"], answer=0,
             explain=r'''Bản dùng `for` chỉ cho 5 lượt đoán. Muốn đoán tới khi đúng, không biết trước bao nhiêu lượt, thì dùng `while` với biến cờ.'''),
        dict(id="bk-while-011", topic="while", type="concept", level=1,
             q="Trong ví dụ tung xúc xắc của slide, biến `num_tries` đóng vai trò gì?",
             options=["Biến tích luỹ đếm số lần đã tung",
                      "Biến cờ quyết định khi nào dừng vòng lặp",
                      "Điều kiện lặp của vòng `while`",
                      "Giá trị của viên xúc xắc thứ nhất"], answer=0,
             explain=r'''`num_tries` khởi tạo bằng 0 rồi tăng 1 mỗi lượt, đến cuối thì in ra: đó là biến tích luỹ. Biến cờ là `snake_eyes`.'''),
        dict(id="bk-while-012", topic="while", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
i = 1
while i <= 4:
    print(i, end=" ")
    i += 1
''',
             options=["1 2 3 4", "1 2 3", "1 2 3 4 5", "0 1 2 3"], answer=0, verify="stdout",
             explain=r'''`i` lần lượt là 1, 2, 3, 4; khi `i = 5` thì `5 <= 4` sai nên dừng. Dùng `<=` nên giá trị 4 vẫn được in.'''),
        dict(id="bk-while-013", topic="while", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
n = 3
while n > 0:
    n -= 1
print(n)
''',
             options=["0", "1", "-1", "3"], answer=0, verify="stdout",
             explain=r'''`n` giảm 3 → 2 → 1 → 0. Khi `n = 0` thì `0 > 0` sai, thoát vòng lặp và in `0`.'''),
        dict(id="bk-while-014", topic="while", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
k = 0
while k < 10:
    k += 3
print(k)
''',
             options=["12", "9", "10", "3"], answer=0, verify="stdout",
             explain=r'''`k` lần lượt là 3, 6, 9, 12. Sau khi `k = 9` vẫn còn `9 < 10` nên chạy thêm một lượt thành 12 rồi mới dừng.'''),
        dict(id="bk-while-015", topic="while", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
dem = 0
while dem < 3:
    print("Hi")
    dem += 1
''',
             options=["Hi\nHi\nHi", "Hi\nHi", "Hi\nHi\nHi\nHi", "Hi"], answer=0, verify="stdout",
             explain=r'''Thân chạy khi `dem` là 0, 1, 2: đúng 3 lần. Khi `dem = 3` thì điều kiện sai.'''),
        dict(id="bk-while-016", topic="while", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
n = 1
while n < 50:
    n = n * 3
print(n)
''',
             options=["81", "27", "50", "243"], answer=0, verify="stdout",
             explain=r'''`n` là 1, 3, 9, 27, 81. Khi `n = 27` vẫn còn nhỏ hơn 50 nên nhân tiếp thành 81, rồi `81 < 50` sai nên dừng.'''),

        # ---- Mức 2: vận dụng ------------------------------------------------
        dict(id="bk-while-017", topic="while", type="concept", level=2,
             q="Phát biểu nào **sai** về quan hệ giữa `for` và `while`?",
             options=["Mọi vòng `while` đều viết lại được bằng một vòng `for` duyệt `range` có độ dài cố định",
                      "Mọi vòng `for` đều viết lại được bằng `while`",
                      "`while` tổng quát hơn `for`",
                      "`for` vẫn hữu ích vì ngắn gọn và dễ đọc khi duyệt một dãy"], answer=0,
             explain=r'''Vòng `while` có thể chạy một số lượt không biết trước (đoán số tới khi đúng), nên không phải lúc nào cũng đổi được sang `for` với `range` cố định. Ba phát biểu còn lại đúng theo slide.'''),
        dict(id="bk-while-018", topic="while", type="concept", level=2,
             q="**Biến cờ** (flag) trong một vòng `while` là gì?",
             options=["Một biến kiểu `bool` cho biết vòng lặp còn tiếp tục hay không",
                      "Biến đếm số lượt lặp đã chạy",
                      "Biến lưu kết quả cuối cùng của vòng lặp",
                      "Tên khác của lệnh `break`"], answer=0,
             explain=r'''Ví dụ `still_playing = True`: khởi tạo trước vòng lặp, dùng làm điều kiện lặp, và được gán `False` khi đạt mục tiêu.'''),
        dict(id="bk-while-019", topic="while", type="concept", level=2,
             q="Trong hai vòng lặp lồng nhau, lệnh `break` nằm ở vòng **bên trong** sẽ làm gì?",
             options=["Chỉ dừng vòng lặp bên trong; vòng ngoài vẫn chạy tiếp lượt sau",
                      "Dừng cả hai vòng lặp cùng lúc",
                      "Chỉ dừng vòng lặp bên ngoài",
                      "Gây lỗi cú pháp vì `break` không được nằm trong vòng lồng"], answer=0,
             explain=r'''`break` chỉ thoát vòng lặp **trong cùng** chứa nó. Muốn thoát cả vòng ngoài phải dùng thêm biến cờ hoặc tách thành hàm rồi `return`.'''),
        dict(id="bk-while-020", topic="while", type="concept", level=2,
             q="Theo slide, nên dùng `break` khi nào?",
             options=["Khi nó làm cho code rõ ràng hơn, vì `break` dễ bị lạm dụng",
                      "Ở mọi vòng lặp, để vòng lặp chắc chắn dừng",
                      "Chỉ trong vòng `for`, không bao giờ trong vòng `while`",
                      "Thay cho mọi điều kiện lặp, luôn viết `while True:`"], answer=0,
             explain=r'''Slide nhắc `break` dễ bị lạm dụng. Nó hợp khi điểm dừng nằm giữa thân (đọc input rồi mới biết có dừng không); còn nếu điều kiện dừng viết thẳng được ở dòng `while` thì nên viết ở đó.'''),
        dict(id="bk-while-021", topic="while", type="concept", level=2,
             q="Vòng lặp nào sau đây **chắc chắn** chạy vô hạn?",
             options=["`while True:` với thân không có `break` hay `return`",
                      "`while x > 0:` với thân là `x -= 1` (x là số nguyên dương)",
                      "`while i < 10:` với thân là `i += 2`",
                      "`while ds:` với thân là `ds.pop()`"], answer=0,
             explain=r'''Điều kiện `True` không bao giờ đổi, và không có cách thoát nào khác. Ba vòng còn lại đều tiến dần về điều kiện sai: `x` giảm, `i` tăng, list ngắn dần tới rỗng.'''),
        dict(id="bk-while-022", topic="while", type="concept", level=2,
             q="Trong ví dụ `double_investment` của slide, vì sao **không cần** biến cờ?",
             options=["Vì điều kiện dừng kiểm tra trực tiếp được bằng biểu thức `amount < 2*initial`",
                      "Vì vòng lặp luôn chạy đúng 10 lượt",
                      "Vì hàm dùng `break` để dừng",
                      "Vì `while` không cho phép dùng biến kiểu `bool`"], answer=0,
             explain=r'''Khi điều kiện dừng viết được thành một biểu thức từ các biến sẵn có thì đưa thẳng vào dòng `while`. Biến cờ hữu ích khi điều kiện chỉ biết được ở giữa thân, như trò chơi đoán số.'''),
        dict(id="bk-while-023", topic="while", type="concept", level=2,
             q="Khi nào dùng `while True:` kết hợp với `break` là hợp lý?",
             options=["Khi chỉ biết có dừng hay không ở giữa thân, ví dụ sau khi đọc input",
                      "Khi biết trước chính xác số lượt cần lặp",
                      "Khi muốn duyệt qua từng phần tử của một list",
                      "Khi muốn vòng lặp không bao giờ dừng trong mọi trường hợp"], answer=0,
             explain=r'''Ví dụ `x = input()` rồi `if x == 'quit': break`: phải đọc xong mới biết có dừng. Biết trước số lượt hoặc duyệt list thì dùng `for`.'''),
        dict(id="bk-while-024", topic="while", type="concept", level=2,
             q="Trong trò chơi đoán số của slide, việc gán `still_playing = False` khi `num == the_num` ứng với câu hỏi thiết kế nào?",
             options=["Q2. Có giữ đúng quan hệ giữa các biến không?",
                      "Q1. Bắt đầu đúng chưa?",
                      "Q4. Dừng đúng chưa?",
                      "Q3 không áp dụng cho trò chơi này"], answer=0,
             explain=r'''Slide ghi: Q2 – cập nhật quan hệ, đổi `still_playing` dựa trên `num` và `the_num`. Q1 là khởi tạo `still_playing = True`; Q4 là khi dừng thì `num == the_num`.'''),
        dict(id="bk-while-025", topic="while", type="bug", level=2,
             q="Đoạn code muốn tính tổng 1 + 2 + 3 + 4 + 5 nhưng chạy mãi không dừng. Nó vi phạm câu hỏi thiết kế nào?",
             code=r'''
tong = 0
i = 1
while i <= 5:
    tong += i
i += 1
print(tong)
''',
             options=["Q3. Có tiến bộ không? – `i += 1` nằm ngoài thân nên `i` không bao giờ tăng",
                      "Q1. Bắt đầu đúng chưa? – phải khởi tạo `i = 0`",
                      "Q4. Dừng đúng chưa? – phải dùng `i < 5` thay cho `i <= 5`",
                      "Q2. Giữ đúng quan hệ? – phải đổi `tong += i` thành `tong = i`"], answer=0,
             explain=r'''Dòng `i += 1` không thụt lề nên nằm sau vòng lặp. Trong thân, `i` luôn bằng 1 nên `i <= 5` luôn đúng: vòng lặp không tiến bộ. Sửa bằng cách thụt lề dòng đó vào thân.'''),
        dict(id="bk-while-026", topic="while", type="bug", level=2,
             q="Đoạn code muốn in các số 10, 9, 8, ..., 1. Lỗi nằm ở đâu?",
             code=r'''
i = 10
while i > 0:
    print(i)
    i += 1
''',
             options=["`i += 1` làm `i` tăng mãi nên `i > 0` luôn đúng; phải viết `i -= 1`",
                      "Phải khởi tạo `i = 0` thay vì `i = 10`",
                      "Điều kiện phải là `i >= 0` thay vì `i > 0`",
                      "Phải đặt `print(i)` sau `i += 1`"], answer=0,
             explain=r'''Biến được cập nhật sai chiều: điều kiện cần `i` giảm về 0 nhưng thân lại tăng `i`, nên chương trình in 10, 11, 12... mãi. Đây là lỗi Q3 (không tiến bộ).'''),
        dict(id="bk-while-027", topic="while", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
dem = 0
s = "banana"
i = 0
while i < len(s):
    if s[i] == "a":
        dem += 1
    i += 1
print(dem)
''',
             options=["3", "2", "6", "4"], answer=0, verify="stdout",
             explain=r'''`i` đi từ 0 tới 5, duyệt cả 6 ký tự; chữ `a` nằm ở vị trí 1, 3, 5 nên `dem = 3`. Đây chính là `for ch in s` viết bằng `while`.'''),
        dict(id="bk-while-028", topic="while", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
n = 40507
dem = 0
while n > 0:
    n = n // 10
    dem += 1
print(dem)
''',
             options=["5", "4", "6", "1"], answer=0, verify="stdout",
             explain=r'''Mỗi lượt bỏ đi một chữ số: 40507 → 4050 → 405 → 40 → 4 → 0, tổng cộng 5 lượt. Chữ số 0 ở giữa vẫn được đếm.'''),
        dict(id="bk-while-029", topic="while", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
n = 1234
dao = 0
while n > 0:
    dao = dao * 10 + n % 10
    n //= 10
print(dao)
''',
             options=["4321", "1234", "10", "432"], answer=0, verify="stdout",
             explain=r'''Mỗi lượt lấy chữ số cuối của `n` (`n % 10`) gắn vào cuối `dao`: 4 → 43 → 432 → 4321. Ra `10` là do nhầm thành tổng các chữ số.'''),
        dict(id="bk-while-030", topic="while", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
i = 0
while True:
    i += 2
    if i % 3 == 0:
        break
print(i)
''',
             options=["6", "3", "4", "2"], answer=0, verify="stdout",
             explain=r'''`i` là 2 (không chia hết cho 3), 4 (không), 6 (chia hết) thì `break`. `i` chỉ nhận giá trị chẵn nên không thể là 3.'''),
        dict(id="bk-while-031", topic="while", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = "hello world"
i = 0
while i < len(s) and s[i] != " ":
    i += 1
print(i, s[:i])
''',
             options=["5 hello", "6 hello", "5 hello world", "4 hell"], answer=0, verify="stdout",
             explain=r'''Vòng lặp dừng khi gặp dấu cách ở vị trí 5. `s[:5]` lấy các ký tự từ 0 đến 4, tức `hello`.'''),
        dict(id="bk-while-032", topic="while", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
n = 5
kq = 1
while n > 1:
    kq *= n
    n -= 2
print(kq)
''',
             options=["15", "120", "5", "8"], answer=0, verify="stdout",
             explain=r'''Lượt 1: `kq = 5`, `n = 3`. Lượt 2: `kq = 15`, `n = 1`. `1 > 1` sai nên dừng. Ra 120 là do nhầm thành giai thừa (giảm 1 thay vì 2).'''),
        dict(id="bk-while-033", topic="while", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a, b = 0, 1
while b < 30:
    a, b = b, a + b
print(a, b)
''',
             options=["21 34", "13 21", "34 55", "21 30"], answer=0, verify="stdout",
             explain=r'''Cặp `(a, b)` đi qua các số Fibonacci: (1, 1), (1, 2), (2, 3), (3, 5), (5, 8), (8, 13), (13, 21), (21, 34). Khi `b = 34` thì `34 < 30` sai nên dừng.'''),

        # ---- Mức 3: nâng cao ------------------------------------------------
        dict(id="bk-while-034", topic="while", type="concept", level=3,
             q="Xét vòng lặp dưới đây. Quan hệ nào **luôn đúng ở đầu mỗi lượt lặp** (loop invariant)?",
             code=r'''
tong = 0
i = 0
while i < len(ds):
    tong += ds[i]
    i += 1
''',
             options=["`tong` bằng tổng các phần tử `ds[0]`, ..., `ds[i-1]` (các phần tử trước vị trí `i`)",
                      "`tong` bằng tổng các phần tử `ds[0]`, ..., `ds[i]`",
                      "`tong` bằng tổng toàn bộ list `ds`",
                      "`tong` luôn bằng `i`"], answer=0,
             explain=r'''Ban đầu `i = 0`, `tong = 0` (tổng của 0 phần tử). Mỗi lượt cộng `ds[i]` rồi mới tăng `i`, nên quan hệ được giữ. Khi dừng, `i = len(ds)` thì `tong` là tổng cả list: đó là lý do invariant giúp chứng minh vòng lặp đúng.'''),
        dict(id="bk-while-035", topic="while", type="concept", level=3,
             q="Với `n` là số nguyên dương bất kỳ, vòng lặp nào **chắc chắn dừng**?",
             options=["`while n > 0:` với thân `n = n - 2`",
                      "`while n != 0:` với thân `n = n - 2`",
                      "`while n != 1:` với thân `n = n // 2 + 1`",
                      "`while n < 100:` với thân `n = n * 1`"], answer=0,
             explain=r'''`n > 0` sẽ sai khi `n` xuống 0 hoặc âm, dù `n` chẵn hay lẻ. Với `n != 0`, `n` lẻ nhảy qua 0 (1 → -1 → -3...) nên lặp mãi; với `n = 2`, `2 // 2 + 1 = 2` đứng yên; nhân 1 thì `n` không đổi.'''),
        dict(id="bk-while-036", topic="while", type="concept", level=3,
             q="Vì sao dãy Syracuse (Collatz) là ví dụ phù hợp với `while` hơn là `for`?",
             options=["Vì không biết trước cần bao nhiêu bước để giá trị về tới 1",
                      "Vì dãy Syracuse luôn có đúng 10 phần tử",
                      "Vì `for` không làm được phép chia lấy dư",
                      "Vì dãy Syracuse không cần điều kiện dừng"], answer=0,
             explain=r'''Số bước phụ thuộc vào giá trị ban đầu theo một cách khó đoán (6 cần 8 bước, 27 cần 111 bước), nên lặp "cho tới khi `x == 1`" bằng `while x != 1`.'''),
        dict(id="bk-while-037", topic="while", type="concept", level=3,
             q="Vì sao vòng `for` **không thể** thay thế hoàn toàn vòng `while`?",
             options=["Vì `for` duyệt qua một dãy cho trước, còn `while` lặp tới khi điều kiện sai mà không cần biết trước số lượt",
                      "Vì `for` không thể chứa câu lệnh `if` bên trong thân",
                      "Vì `for` chạy chậm hơn `while`",
                      "Vì `for` không cho phép dùng lệnh `break`"], answer=0,
             explain=r'''`for` gắn với một dãy hữu hạn đã có sẵn. Những bài "lặp cho tới khi..." (đoán số, tung xúc xắc tới khi ra hai mặt 1) không có sẵn dãy như vậy. `for` vẫn dùng được `if` và `break`.'''),
        dict(id="bk-while-038", topic="while", type="concept", level=3,
             q="Theo slide, phát biểu nào **đúng** về \"sức mạnh\" của đệ quy?",
             options=["Đệ quy mạnh hơn `for` và tương đương với `while`",
                      "Đệ quy yếu hơn cả `for` lẫn `while`",
                      "Đệ quy mạnh hơn `while` nhưng yếu hơn `for`",
                      "Đệ quy chỉ dùng được cho dữ liệu lồng nhau, không thay được vòng lặp"], answer=0,
             explain=r'''Đệ quy biểu diễn được việc lặp không biết trước số lần (giống `while`), điều `for` trên dãy hữu hạn không làm được. Đệ quy cũng thay được vòng lặp thông thường, ví dụ `blast_off` hay giai thừa.'''),
        dict(id="bk-while-039", topic="while", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 0
y = 10
while x < y:
    x += 2
    y -= 1
print(x, y)
''',
             options=["8 6", "6 7", "7 7", "10 5"], answer=0, verify="stdout",
             explain=r'''Các cặp `(x, y)` sau mỗi lượt: (2, 9), (4, 8), (6, 7), (8, 6). Lúc `(6, 7)` vẫn còn `6 < 7` nên chạy thêm lượt nữa; tới `(8, 6)` thì dừng.'''),
        dict(id="bk-while-040", topic="while", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
n = 6
kq = []
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    kq.append(n)
print(len(kq), kq[-2])
''',
             options=["8 2", "9 2", "8 1", "7 4"], answer=0, verify="stdout",
             explain=r'''Dãy giá trị được thêm vào: 3, 10, 5, 16, 8, 4, 2, 1 (giá trị đầu 6 không được thêm vì `append` đứng sau phép cập nhật). Có 8 phần tử, phần tử áp chót là 2.'''),
        dict(id="bk-while-041", topic="while", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
n = 13
bits = ""
while n > 0:
    bits = str(n % 2) + bits
    n = n // 2
print(bits)
''',
             options=["1101", "1011", "13", "110"], answer=0, verify="stdout",
             explain=r'''Các số dư lần lượt là 1, 0, 1, 1 (13 → 6 → 3 → 1 → 0). Mỗi số dư mới được ghép vào **đầu** chuỗi nên kết quả là `1101`. Ghép vào cuối sẽ ra `1011`.'''),
        dict(id="bk-while-042", topic="while", type="output", level=3,
             q="Đoạn code sau in ra gì với dữ liệu nhập lần lượt là `5`, `-2`, `8`, `0`, `3` (mỗi số một dòng)?",
             code=r'''
tong = 0
x = int(input())
while x != 0:
    tong += x
    x = int(input())
print(tong)
''',
             stdin="5\n-2\n8\n0\n3\n",
             options=["11", "14", "13", "6"], answer=0, verify="stdout",
             explain=r'''Số 0 là giá trị kết thúc (lính canh): vòng lặp dừng khi đọc được 0 và không đọc tiếp số 3. Tổng là 5 + (-2) + 8 = 11.'''),
        dict(id="bk-while-043", topic="while", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
for i in range(1, 4):
    j = 1
    while j <= 3:
        if i * j > 4:
            break
        print(i * j, end=" ")
        j += 1
''',
             options=["1 2 3 2 4 3", "1 2 3 2 4", "1 2 3", "1 2 3 2 4 6 3"], answer=0, verify="stdout",
             explain=r'''`break` chỉ dừng vòng `while` bên trong. Với `i = 1` in 1 2 3; `i = 2` in 2 4 rồi dừng ở 6; `i = 3` in 3 rồi dừng ở 6. Vòng `for` ngoài vẫn chạy đủ 3 lượt.'''),
        dict(id="bk-while-044", topic="while", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
s = 0
k = 1
while s + k <= 20:
    s += k
    k += 1
print(s, k)
''',
             options=["15 6", "21 7", "15 5", "10 5"], answer=0, verify="stdout",
             explain=r'''`s` lần lượt là 1, 3, 6, 10, 15 và `k` tăng tới 6. Lúc đó `15 + 6 = 21 > 20` nên dừng mà không cộng 6. Điều kiện kiểm tra **trước khi cộng** nên `s` không vượt 20.'''),
        dict(id="bk-while-045", topic="while", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
ds = [3, 1, 4, 1, 5]
tong = 0
while ds and tong < 6:
    tong += ds.pop()
print(tong, ds)
''',
             options=["6 [3, 1, 4]", "9 [3, 1]", "5 [3, 1, 4, 1]", "4 [1, 4, 1, 5]"], answer=0, verify="stdout",
             explain=r'''`pop()` lấy phần tử cuối: cộng 5 (tổng 5, vẫn < 6), cộng 1 (tổng 6) thì `6 < 6` sai nên dừng. List còn `[3, 1, 4]`. Điều kiện `ds` là `False` khi list rỗng nên không bao giờ `pop` trên list rỗng.'''),
        dict(id="bk-while-046", topic="while", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 1
i = 0
while x < 1000:
    x = x * 2 + 1
    i += 1
print(i, x)
''',
             options=["9 1023", "10 2047", "8 511", "9 1000"], answer=0, verify="stdout",
             explain=r'''`x` lần lượt là 3, 7, 15, 31, 63, 127, 255, 511, 1023 (đều có dạng 2^i − 1). Sau lượt thứ 9, `x = 1023` không còn nhỏ hơn 1000.'''),
    ],
    exercises=[
        dict(id="bk-while-e01", topic="while", level=1, mode="function",
             title="Bội số đầu tiên",
             recap=r'''
`while <điều kiện>:` lặp lại thân **chừng nào** điều kiện còn đúng. Khi muốn "thử lần lượt cho tới khi
tìm được", hãy viết điều kiện lặp là **điều ngược lại** của điều cần tìm: tìm số chia hết thì lặp khi
`x % k != 0`.

Đừng quên Q3: thân phải thay đổi biến trong điều kiện, nếu không vòng lặp chạy mãi.
''',
             example=r'''
Tìm số chính phương (bình phương của một số nguyên) đầu tiên lớn hơn hoặc bằng `a`:

```python
def chinh_phuong_dau_tien(a):
    k = 0
    while k * k < a:      # lặp khi CHƯA tìm thấy
        k += 1            # tiến bộ: thử số kế tiếp
    return k * k

print(chinh_phuong_dau_tien(20))   # 25
```

Khi vòng lặp dừng thì điều kiện đã sai, tức `k * k >= a`: đó chính là điều cần tìm (Q4).
''',
             statement=r'''
Viết hàm `boi_dau_tien(a, k)` trả về số nhỏ nhất **lớn hơn hoặc bằng** `a` mà chia hết cho `k`.
Dùng vòng lặp `while`.

Ví dụ: `boi_dau_tien(10, 3)` trả về `12`; `boi_dau_tien(12, 3)` trả về `12`.

Tiền điều kiện: `a >= 0`, `k >= 1`.
''',
             starter=r'''
def boi_dau_tien(a, k):
    """Trả về số nhỏ nhất >= a chia hết cho k.

    Tham số:
        a (int): số bắt đầu, a >= 0.
        k (int): số chia, k >= 1.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def boi_dau_tien(a, k):
    """Trả về số nhỏ nhất >= a chia hết cho k."""
    x = a
    while x % k != 0:     # lặp khi x chưa chia hết cho k
        x += 1
    return x
''',
             hints=["Bắt đầu thử từ chính `a`: gán `x = a`.",
                    "Lặp khi `x` **chưa** chia hết cho `k`, tức điều kiện `x % k != 0`; mỗi lượt tăng `x` thêm 1.",
                    "Khi vòng lặp dừng, `x` chia hết cho `k`: trả về `x`."],
             tests=[dict(call="boi_dau_tien(10, 3)", expect="12"),
                    dict(call="boi_dau_tien(12, 3)", expect="12"),
                    dict(call="boi_dau_tien(0, 5)", expect="0"),
                    dict(call="boi_dau_tien(7, 1)", expect="7"),
                    dict(call="boi_dau_tien(1, 10)", expect="10"),
                    dict(call="boi_dau_tien(99, 7)", expect="105")]),
        dict(id="bk-while-e02", topic="while", level=2, mode="function",
             title="Rút tiền tới khi không đủ",
             recap=r'''
Điều kiện lặp có thể ghép nhiều ý bằng `and`: vòng lặp chạy tiếp chỉ khi **tất cả** đều đúng, và dừng
ngay khi **một** ý sai.

Khi duyệt list bằng chỉ số trong `while`, luôn đặt `i < len(ds)` **trước** `and`: nếu `i` đã ra ngoài
list thì Python dừng đánh giá ở đó, không chạm tới `ds[i]` (nên không gây `IndexError`).
''',
             example=r'''
Cộng dần các số trong list cho tới khi gặp số âm đầu tiên (không cộng số âm đó):

```python
def tong_den_so_am(ds):
    i = 0
    tong = 0
    while i < len(ds) and ds[i] >= 0:
        tong += ds[i]
        i += 1
    return tong

print(tong_den_so_am([4, 2, -1, 5]))   # 6
print(tong_den_so_am([1, 2]))          # 3: hết list thì cũng dừng
```

Vòng lặp có **hai** cách dừng: hết list, hoặc gặp phần tử không thoả điều kiện.
''',
             statement=r'''
Một tài khoản có số dư `so_du`. Danh sách `cac_lan` ghi số tiền muốn rút **theo thứ tự**. Máy xử lý lần
lượt từng lần rút; nếu số tiền rút **lớn hơn** số dư hiện tại thì máy dừng hẳn, không xử lý các lần sau.

Viết hàm `rut_tien(so_du, cac_lan)` trả về bộ `(số lần rút thành công, số dư còn lại)`.

Ví dụ: `rut_tien(100, [30, 50, 40, 10])` trả về `(2, 20)`: rút 30 còn 70, rút 50 còn 20, lần rút 40
vượt số dư nên dừng (lần rút 10 không được xét).
''',
             starter=r'''
def rut_tien(so_du, cac_lan):
    """Xử lý lần lượt các lần rút, dừng ở lần đầu tiên vượt số dư.

    Tham số:
        so_du (int): số dư ban đầu, >= 0.
        cac_lan (list[int]): các số tiền muốn rút, theo thứ tự, mỗi số > 0.
    Trả về:
        tuple: (số lần rút thành công, số dư còn lại).
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def rut_tien(so_du, cac_lan):
    """Xử lý lần lượt các lần rút, dừng ở lần đầu tiên vượt số dư."""
    i = 0
    while i < len(cac_lan) and cac_lan[i] <= so_du:
        so_du -= cac_lan[i]
        i += 1
    return i, so_du      # i cũng chính là số lần rút thành công
''',
             hints=["Dùng chỉ số `i` bắt đầu từ 0 để đi qua `cac_lan`.",
                    "Vòng lặp chạy khi còn phần tử **và** lần rút hiện tại không vượt số dư: `i < len(cac_lan) and cac_lan[i] <= so_du`.",
                    "Mỗi lượt trừ tiền rồi tăng `i`. Khi dừng, `i` đúng bằng số lần rút thành công."],
             tests=[dict(call="rut_tien(100, [30, 50, 40, 10])", expect="(2, 20)"),
                    dict(call="rut_tien(100, [])", expect="(0, 100)"),
                    dict(call="rut_tien(50, [60, 10])", expect="(0, 50)"),
                    dict(call="rut_tien(90, [30, 30, 30])", expect="(3, 0)"),
                    dict(call="rut_tien(100, [100, 1])", expect="(1, 0)"),
                    dict(call="rut_tien(10, [5, 6, 1])", expect="(1, 5)",
                         label="rut_tien(10, [5, 6, 1])  # dừng ở 6, không xét tiếp lần rút 1")]),
        dict(id="bk-while-e03", topic="while", level=3, mode="stdin",
             title="Trò chơi đoán số",
             recap=r'''
`while True:` kết hợp `break` hợp với bài **đọc dữ liệu cho tới khi gặp điều kiện dừng**, vì phải đọc
xong một dòng mới biết có dừng hay không. Sau `break`, chương trình **không đọc thêm** dòng nào nữa.

Mỗi lần gọi `input()` đọc đúng **một dòng**; nhớ ép kiểu `int(...)` trước khi so sánh số.
''',
             example=r'''
Đọc các mật khẩu (mỗi dòng một chuỗi) cho tới khi gặp `uet2025`, in số lần nhập sai:

```python
sai = 0
while True:
    mk = input()
    if mk == "uet2025":
        break
    sai += 1
print("Nhap sai", sai, "lan")
```

Với dữ liệu `abc`, `123`, `uet2025`, `xyz` chương trình in `Nhap sai 2 lan` và không đọc tới `xyz`.
''',
             statement=r'''
Mô phỏng trò chơi đoán số của slide, không cần người chơi thật.

**Input:** dòng đầu là số bí mật. Các dòng sau, mỗi dòng là một lần đoán (số nguyên). Đảm bảo số bí
mật sẽ được đoán trúng ở một dòng nào đó.

**Output:** với mỗi lần đoán sai in `Lon qua` (đoán lớn hơn số bí mật) hoặc `Nho qua` (đoán nhỏ hơn),
mỗi thông báo một dòng. Khi đoán trúng, in `Dung sau k lan` với `k` là số lần đã đoán (tính cả lần
trúng), rồi **dừng**: không đọc các dòng còn lại.

Ví dụ, với input

```text
42
50
30
42
```

chương trình in ra

```text
Lon qua
Nho qua
Dung sau 3 lan
```

Đọc dữ liệu bằng `input()` **không kèm lời nhắc**.
''',
             starter=r'''
bi_mat = int(input())

# Viết code của bạn ở đây
''',
             solution=r'''
bi_mat = int(input())
lan = 0
while True:
    doan = int(input())
    lan += 1
    if doan == bi_mat:
        print("Dung sau", lan, "lan")
        break                     # đoán trúng: dừng, không đọc thêm
    elif doan > bi_mat:
        print("Lon qua")
    else:
        print("Nho qua")
''',
             hints=["Không biết trước người chơi đoán bao nhiêu lần, nên dùng `while True:` và `break`.",
                    "Mỗi lượt: đọc một số, tăng biến đếm, rồi so sánh với số bí mật.",
                    "Đặt `break` ngay sau khi in `Dung sau ... lan`, để chương trình không gọi `input()` thêm lần nào."],
             tests=[dict(stdin="42\n50\n30\n42\n", stdout="Lon qua\nNho qua\nDung sau 3 lan\n"),
                    dict(stdin="7\n7\n", stdout="Dung sau 1 lan\n"),
                    dict(stdin="10\n1\n2\n10\n99\n", stdout="Nho qua\nNho qua\nDung sau 3 lan\n"),
                    dict(stdin="5\n9\n8\n7\n6\n5\n", stdout="Lon qua\nLon qua\nLon qua\nLon qua\nDung sau 5 lan\n"),
                    dict(stdin="100\n-3\n200\n100\n", stdout="Nho qua\nLon qua\nDung sau 3 lan\n")]),
    ],
)


# ---- Hàm sinh câu hỏi số liệu ngẫu nhiên --------------------------------------

def gen_dem_luot(rng):
    """Đếm số lượt và giá trị cuối của một vòng while tăng dần (cộng hoặc nhân)."""
    start = rng.randint(1, 5)
    if rng.random() < 0.5:
        step = rng.randint(3, 7)
        limit = start + step * rng.randint(3, 6) + rng.randint(0, step - 1)
        update, back, fwd = f"x += {step}", (lambda v: v - step), (lambda v: v + step)
        cach = f"tăng {step} mỗi lượt"
    else:
        m = rng.choice([2, 3])
        limit = rng.choice([40, 50, 100, 200, 500])
        update, back, fwd = f"x = x * {m}", (lambda v: v // m), (lambda v: v * m)
        cach = f"nhân {m} mỗi lượt"
    code = f"x = {start}\nlan = 0\nwhile x < {limit}:\n    {update}\n    lan += 1\nprint(lan, x)"
    dung = run(code)
    lan, x = map(int, dung.split())
    sai = [f"{lan - 1} {back(x)}", f"{lan + 1} {fwd(x)}", f"{lan} {limit}", f"{lan + 1} {x}",
           f"{lan - 1} {x}", f"{lan} {back(x)}"]
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=1,
                explain=f"`x` bắt đầu từ {start} và {cach}. Sau {lan} lượt `x = {x}`, lúc đó `{x} < {limit}` sai nên dừng. "
                        f"Giá trị cuối vượt {limit} vì điều kiện chỉ được kiểm tra sau khi thân chạy xong.")


def gen_tru_dan(rng):
    """Trừ dần tới khi hết: bẫy giữa `> 0` và `>= 0`."""
    k = rng.randint(3, 9)
    n0 = k * rng.randint(3, 7) + rng.choice([0, 0, rng.randint(1, k - 1)])
    cond = rng.choice([">", ">="])
    code = f"n = {n0}\ndem = 0\nwhile n {cond} 0:\n    n -= {k}\n    dem += 1\nprint(n, dem)"
    dung = run(code)
    n, dem = map(int, dung.split())
    sai = [f"{n + k} {dem - 1}", f"0 {n0 // k}", f"{n0 % k} {n0 // k}", f"{n - k} {dem + 1}",
           f"{-(n0 % k)} {dem}", f"{n} {dem + 1}", f"{n} {dem - 1}"]
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2,
                explain=f"Mỗi lượt trừ {k}. Vòng lặp chạy khi `n {cond} 0`; sau {dem} lượt `n = {n}` thì điều kiện sai. "
                        + ("Với `>=`, khi `n` về đúng 0 vẫn còn lặp thêm một lượt nữa." if cond == ">=" and n0 % k == 0
                           else "Hãy để ý giá trị cuối có thể âm vì phép trừ chạy trước khi kiểm tra lại."))


def gen_chu_so(rng):
    """Tách chữ số bằng `% 10` và `// 10`: tổng, đếm hoặc đảo ngược."""
    n = rng.randint(100, 99999)
    if rng.random() < 0.3:
        n = n // 10 * 10        # có chữ số 0 ở cuối: bẫy khi đảo ngược
    so = [int(c) for c in str(n)]
    kind = rng.choice(["tong", "dem", "dao"])
    if kind == "tong":
        body, out, ten = "    kq += n % 10\n", "kq", "tổng các chữ số"
        sai = [sum(so) - so[-1], sum(so) - so[0], len(so), int(str(n)[::-1]), sum(so) + 1, sum(so) * 2]
    elif kind == "dem":
        body, out, ten = "    kq += 1\n", "kq", "số chữ số"
        sai = [len(so) - 1, len(so) + 1, sum(so), n // 10, 0]
    else:
        body, out, ten = "    kq = kq * 10 + n % 10\n", "kq", "số đảo ngược"
        rev = str(n)[::-1]
        sai = [n, rev[:-1] or "0", int(rev) * 10, int(rev[1:] or 0), n % 10, int(rev) + 1]
    code = f"n = {n}\nkq = 0\nwhile n > 0:\n{body}    n = n // 10\nprint({out})"
    dung = run(code)
    opts, ans = options(dung, sai)
    note = " Số 0 ở đầu kết quả bị mất vì kết quả là số nguyên." if kind == "dao" and n % 10 == 0 else ""
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2,
                explain=f"`n % 10` lấy chữ số cuối, `n // 10` bỏ chữ số cuối, lặp tới khi `n` về 0. "
                        f"Đoạn code tính {ten} của {n}: `{dung}`.{note}")


def gen_break_true(rng):
    """`while True` với `break`: dừng ở giá trị đầu tiên thoả điều kiện."""
    a = rng.randint(2, 6)
    b = rng.randint(3, 9)
    while b % a == 0 or a % b == 0:
        b += 1
    if rng.random() < 0.5:
        code = f"i = 0\nwhile True:\n    i += {a}\n    if i % {b} == 0:\n        break\nprint(i)"
        dung = run(code)
        v = int(dung)
        sai = [a * b if a * b != v else v + a, b, v - a, v + a, a, v + b]
        explain = (f"`i` chỉ nhận các bội của {a}: {a}, {2 * a}, {3 * a}, ... Vòng lặp dừng ở bội đầu tiên "
                   f"chia hết cho {b}, tức `{v}` (bội chung nhỏ nhất).")
    else:
        limit = b * rng.randint(2, 5) + rng.randint(1, 3)
        code = f"i = 0\nwhile True:\n    i += {a}\n    if i > {limit}:\n        break\nprint(i)"
        dung = run(code)
        v = int(dung)
        sai = [v - a, limit, limit + 1, v + a, (limit // a) * a]
        explain = (f"`i` tăng {a} mỗi lượt; `break` chạy ở lượt đầu tiên `i > {limit}`, tức `i = {v}`. "
                   f"Lệnh tăng đứng trước lệnh kiểm tra nên giá trị in ra đã vượt {limit}.")
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2, explain=explain)


def gen_cong_nguong(rng):
    """Cộng dồn khi chưa vượt ngưỡng: điều kiện kiểm tra trước khi cộng."""
    start = rng.randint(1, 3)
    step = rng.randint(1, 2)
    limit = rng.randint(15, 60)
    code = (f"s = 0\nk = {start}\nwhile s + k <= {limit}:\n    s += k\n    k += {step}\nprint(s, k)")
    dung = run(code)
    s, k = map(int, dung.split())
    sai = [f"{s + k} {k + step}", f"{s} {k - step}", f"{s - (k - step)} {k - step}", f"{limit} {k}",
           f"{s + k} {k}", f"{s} {k + step}"]
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=3,
                explain=f"Vòng lặp chỉ cộng `k` khi tổng mới không vượt {limit}. Khi `s = {s}`, `k = {k}` thì "
                        f"`{s} + {k} = {s + k} > {limit}` nên dừng mà **không** cộng {k}; vì vậy `s` không bao giờ vượt {limit}.")


GENERATORS = [gen_dem_luot, gen_tru_dan, gen_chu_so, gen_break_true, gen_cong_nguong]
