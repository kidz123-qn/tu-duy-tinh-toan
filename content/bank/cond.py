from genlib import run, options

BANK = dict(
    topic="cond",
    recap=r'''
**Câu lệnh `if`.** Khối lệnh thụt lề sau `if <điều kiện>:` chỉ chạy khi điều kiện là `True`. Điều kiện
là mọi biểu thức cho `True`/`False`: so sánh (`x % 2 == 0`), biến `bool` (`is_rainy`), hoặc ghép bằng
`and`, `or`, `not`. Khối lệnh được xác định bằng **thụt lề**; thiếu dấu `:` hoặc thụt lề sai là lỗi cú pháp.

```python
if score >= 90:
    print("Excellent!")
elif score >= 70:          # chỉ xét khi điều kiện phía trên sai
    print("Good job!")
else:                      # khi mọi điều kiện đều sai
    print("Keep trying.")
```

**Quy tắc của chuỗi `if – elif – else`:** `if` đứng đầu và chỉ một lần; `elif` bao nhiêu cũng được;
`else` tuỳ chọn và đứng cuối. Điều kiện được kiểm tra **từ trên xuống**, gặp điều kiện đúng đầu
tiên thì chạy nhánh đó và **bỏ qua** phần còn lại. Vì vậy xét ngưỡng từ cao xuống thấp.

**Nhiều `if` riêng rẽ khác chuỗi `if – elif`:** mỗi `if` riêng đều được kiểm tra nên có thể chạy
nhiều khối; chuỗi `if – elif` chỉ chạy **tối đa một** khối.

**Rẽ nhánh lồng nhau:** một `if` nằm trong khối của `if` khác; `else` thuộc về `if` có **cùng mức thụt lề**.

**Cấu trúc và luồng:** cấu trúc là cách code được viết (mọi khả năng); luồng là thứ tự lệnh thực sự
chạy trong **một** lần chạy, có nhánh bị bỏ qua. Biến chỉ được tạo khi lệnh gán **thực sự chạy**:
gán trong một nhánh không chạy rồi dùng biến đó sẽ gây `NameError`.

**Gỡ lỗi bằng print:** *trace* đặt `print` ở đầu khối để biết khối có chạy không; *watch* đặt
`print` sau lệnh gán để xem giá trị biến.

**Kiểm thử:** chạy với dữ liệu cụ thể, so kết quả thực tế với mong đợi. Quy tắc **1–2–0**: 1 ca cơ
bản, 2 ca biên (đúng ngưỡng và ngay ngoài ngưỡng), tạm bỏ qua ca bất thường. Phải có đủ ca để **mọi
nhánh** đều chạy ít nhất một lần. **Hộp đen**: tạo ca thử chỉ từ đặc tả; **hộp kính**: dựa cả đặc
tả lẫn mã nguồn.
''',
    examples=[
        dict(title="Chọn nhánh trong chuỗi if – elif", md=r'''
**Đề:** với `t = 25`, đoạn code sau in ra gì?

```python
if t >= 30:
    print("Nóng")
elif t >= 20:
    print("Mát")
elif t >= 10:
    print("Se lạnh")
else:
    print("Lạnh")
```

**Cách làm:** kiểm tra lần lượt từ trên xuống, dừng ở điều kiện đúng **đầu tiên**.

| Điều kiện | Giá trị với `t = 25` | Hành động |
|---|---|---|
| `t >= 30` | `False` | bỏ qua, xét tiếp |
| `t >= 20` | `True` | in `Mát`, **dừng** |
| `t >= 10` | (không xét) | |

**Đáp án:** chỉ một dòng `Mát`. Dù `t >= 10` cũng đúng, nhánh đó không bao giờ được xét tới.
'''),
        dict(title="Nhiều if riêng rẽ", md=r'''
**Đề:** với `n = 30`, đoạn code sau in ra gì?

```python
if n % 2 == 0:
    print("chia hết cho 2")
if n % 3 == 0:
    print("chia hết cho 3")
elif n % 5 == 0:
    print("chia hết cho 5")
```

**Cách làm:** tách thành từng "khối quyết định" độc lập. Ở đây có **hai** khối: `if` thứ nhất đứng
riêng; `if` thứ hai cùng `elif` tạo thành một chuỗi.

1. Khối 1: `30 % 2 == 0` đúng → in `chia hết cho 2`.
2. Khối 2: `30 % 3 == 0` đúng → in `chia hết cho 3`, bỏ qua `elif` dù `30 % 5 == 0` cũng đúng.

**Đáp án:** hai dòng `chia hết cho 2` và `chia hết cho 3`.
'''),
        dict(title="Thiết kế ca kiểm thử cho hàm tính phí", md=r'''
**Đề:** hàm `phi_gui_xe(gio)` thu 5000 đồng nếu gửi **không quá** 4 giờ, quá 4 giờ thì mỗi giờ
thêm 2000 đồng. Hãy chọn ca kiểm thử theo quy tắc 1–2–0.

**Cách làm:**

1. **Ngưỡng** nằm ở `gio = 4` (chỗ công thức thay đổi).
2. **1 ca cơ bản:** một giá trị bình thường, ví dụ `gio = 2` → `5000`.
3. **2 ca biên:** đúng ngưỡng `gio = 4` → `5000`; ngay ngoài ngưỡng `gio = 5` → `7000`.
4. **0 ca bất thường:** tạm bỏ qua giờ âm, giờ không phải số.

**Kiểm tra lại:** hai nhánh (≤ 4 và > 4) đều đã được chạy. Nếu code viết nhầm `gio < 4` thì ca
`gio = 4` sẽ cho `7000` thay vì `5000` và lộ lỗi ngay; ca `gio = 2` thì không phát hiện được.
'''),
    ],
    questions=[
        # ---- Mức 1: cơ bản ----
        dict(id="bk-cond-001", topic="cond", type="concept", level=1,
             q="Khối lệnh bên trong `if <điều kiện>:` được thực thi khi nào?",
             options=["Khi điều kiện có giá trị `True`", "Khi điều kiện có giá trị `False`",
                      "Luôn được thực thi đúng một lần", "Khi mọi biến trong điều kiện đã có giá trị"], answer=0,
             explain=r'''Python tính điều kiện; nếu là `True` thì chạy khối lệnh, nếu là `False` thì bỏ qua khối đó và chạy tiếp lệnh sau nó.'''),
        dict(id="bk-cond-002", topic="cond", type="concept", level=1,
             q="Trong Python, làm sao để biết những lệnh nào thuộc khối lệnh của một `if`?",
             options=["Các lệnh được thụt lề vào sau dòng `if ...:`", "Các lệnh nằm trong cặp ngoặc nhọn `{ }`",
                      "Các lệnh nằm giữa `if` và từ khoá `end`", "Các lệnh nằm trên cùng dòng với `if`, cách nhau bởi dấu phẩy"],
             answer=0,
             explain=r'''Python dùng **thụt lề** để tạo khối lệnh. Lệnh đầu tiên không còn thụt lề là lệnh nằm ngoài `if` và luôn được chạy.'''),
        dict(id="bk-cond-003", topic="cond", type="concept", level=1,
             q="Phát biểu nào **đúng** về `else` trong chuỗi `if – elif – else`?",
             options=["`else` là tuỳ chọn; nếu có thì đứng cuối và chạy khi mọi điều kiện phía trên đều sai",
                      "`else` là bắt buộc trong mọi câu lệnh `if`",
                      "`else` phải đứng ngay sau `if`, trước các `elif`",
                      "Một chuỗi `if` có thể có nhiều nhánh `else`"], answer=0,
             explain=r'''Slide: `if` chỉ xuất hiện một lần ở đầu, `elif` không giới hạn và nằm giữa, `else` tuỳ chọn và đứng cuối cùng.'''),
        dict(id="bk-cond-004", topic="cond", type="concept", level=1,
             q="Một chuỗi `if – elif – else` có thể có bao nhiêu nhánh `elif`?",
             options=["Bao nhiêu cũng được, kể cả không có", "Tối đa một", "Tối đa ba", "Phải có ít nhất một"],
             answer=0,
             explain=r'''`elif` không giới hạn số lượng và cũng không bắt buộc: `if – else` hay chỉ `if` đều hợp lệ.'''),
        dict(id="bk-cond-005", topic="cond", type="concept", level=1,
             q="Theo slide, **luồng chương trình** (program flow) là gì?",
             options=["Thứ tự các lệnh thực sự được thực thi trong một lần chạy",
                      "Cách mã nguồn được trình bày trong tệp, theo thứ tự dòng và mức thụt lề",
                      "Tổng số dòng lệnh của chương trình",
                      "Thứ tự định nghĩa các hàm trong tệp"], answer=0,
             explain=r'''Cách mã được trình bày là **cấu trúc**. Luồng là chuyện xảy ra trong một lần chạy cụ thể, nên có những lệnh nằm trong cấu trúc mà luồng không đi qua.'''),
        dict(id="bk-cond-006", topic="cond", type="concept", level=1,
             q="Theo slide, **kiểm thử** (testing) là gì?",
             options=["Chạy chương trình với dữ liệu cụ thể rồi so kết quả thực tế với kết quả mong đợi",
                      "Đọc lại mã nguồn để tìm lỗi chính tả",
                      "Thêm chú thích để giải thích từng dòng lệnh",
                      "Chạy chương trình nhiều lần cho tới khi không còn báo lỗi"], answer=0,
             explain=r'''Kiểm thử gồm ba việc: quan sát kết quả thực tế, so với kết quả mong đợi, phát hiện khác biệt. Chạy "không báo lỗi" chưa có nghĩa là chạy **đúng**.'''),
        dict(id="bk-cond-007", topic="cond", type="concept", level=1,
             q="Trong quy tắc kiểm thử **1–2–0**, con số **1** chỉ loại ca kiểm thử nào?",
             options=["Ca cơ bản (happy path): kịch bản phổ biến nhất", "Ca biên: ngay tại ngưỡng",
                      "Ca bất thường: dữ liệu hiếm hoặc không hợp lệ", "Chạy chương trình đúng một lần"], answer=0,
             explain=r'''1 ca cơ bản kiểm tra logic chính, 2 ca biên (tại ngưỡng và ngay ngoài ngưỡng) bắt lỗi ở ranh giới, 0 ca bất thường: tạm bỏ qua, bổ sung sau nếu cần.'''),
        dict(id="bk-cond-008", topic="cond", type="concept", level=1,
             q="Đặt `print(\"inside else\")` ở **đầu** khối `else` để làm gì?",
             options=["Truy vết (trace): biết khối `else` có được chạy hay không",
                      "Theo dõi (watch): xem giá trị của một biến sau lệnh gán",
                      "Làm cho khối `else` luôn được chạy",
                      "Kiểm thử hộp đen cho hàm"], answer=0,
             explain=r'''Lệnh trace đặt ở đầu khối có thể bị bỏ qua: thấy dòng đó in ra nghĩa là luồng chương trình đã đi vào khối. Watch là `print` đặt **sau lệnh gán** để xem giá trị.'''),
        dict(id="bk-cond-009", topic="cond", type="concept", level=1,
             q="Biểu thức nào **không** dùng được làm điều kiện cho `if` theo cách slide dạy?",
             options=["`x = 5` (lệnh gán)", "`x % 2 == 0`", "`is_windy and not is_rainy`", "`temp >= 30`"], answer=0,
             explain=r'''Điều kiện phải là một **biểu thức** cho `True`/`False`. `x = 5` là lệnh gán nên `if x = 5:` là lỗi cú pháp; so sánh bằng phải dùng `==`.'''),
        dict(id="bk-cond-010", topic="cond", type="concept", level=1,
             q="Dấu `:` ở cuối dòng `if x > 0:` có vai trò gì?",
             options=["Kết thúc phần đầu của câu lệnh và báo rằng khối lệnh thụt lề sẽ theo sau",
                      "Là phép so sánh giữa `x` và `0`",
                      "Đánh dấu chú thích, Python bỏ qua phần sau nó",
                      "Không có vai trò gì, có thể bỏ đi"], answer=0,
             explain=r'''Mọi câu lệnh mở khối (`if`, `elif`, `else`, `for`, `while`, `def`…) đều kết thúc bằng `:`. Thiếu dấu này thì Python báo `SyntaxError: expected ':'`.'''),
        dict(id="bk-cond-011", topic="cond", type="concept", level=1,
             q="Kiểm thử **hộp kính** (glass box) là gì?",
             options=["Tạo ca kiểm thử dựa cả vào đặc tả lẫn mã nguồn của hàm",
                      "Tạo ca kiểm thử chỉ dựa vào đặc tả, không xem mã nguồn",
                      "Kiểm thử bằng cách xem giao diện chương trình",
                      "Chạy thử chương trình mà không có dữ liệu đầu vào"], answer=0,
             explain=r'''Hộp kính: nhìn được "bên trong" nên có thể chọn ca thử để mọi nhánh `if` đều chạy. Chỉ dựa vào đặc tả là kiểm thử **hộp đen**.'''),
        dict(id="bk-cond-012", topic="cond", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = -3
if x > 0:
    print("dương")
else:
    print("không dương")
''',
             options=["không dương", "dương", "dương\nkhông dương", "(không in gì)"], answer=0, verify="stdout",
             explain=r'''`-3 > 0` là `False` nên khối `if` bị bỏ qua và khối `else` chạy. Hai nhánh của `if – else` không bao giờ cùng chạy.'''),
        dict(id="bk-cond-013", topic="cond", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
t = 31
if t >= 30:
    print("Nóng")
print("Hết")
''',
             options=["Nóng\nHết", "Nóng", "Hết", "Hết\nNóng"], answer=0, verify="stdout",
             explain=r'''Điều kiện đúng nên in `Nóng`. Lệnh `print("Hết")` không thụt lề nên nằm **ngoài** `if` và luôn chạy sau đó.'''),
        dict(id="bk-cond-014", topic="cond", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
is_windy = True
is_rainy = False
if is_windy and not is_rainy:
    print("Thả diều")
else:
    print("Ở nhà")
''',
             options=["Thả diều", "Ở nhà", "Thả diều\nỞ nhà", "(không in gì)"], answer=0, verify="stdout",
             explain=r'''`not is_rainy` là `True`, `is_windy` cũng `True`, nên `True and True` là `True` và nhánh `if` chạy.'''),
        dict(id="bk-cond-015", topic="cond", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = 4
b = 9
if a > b:
    print(a)
else:
    print(b)
''',
             options=["9", "4", "4\n9", "a"], answer=0, verify="stdout",
             explain=r'''`4 > 9` sai nên nhánh `else` chạy và in `b`, tức `9`. Đoạn code này in ra số lớn hơn trong hai số.'''),
        dict(id="bk-cond-016", topic="cond", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
diem = 49
if diem >= 50:
    print("Qua")
elif diem >= 40:
    print("Thi lại")
else:
    print("Học lại")
''',
             options=["Thi lại", "Qua", "Học lại", "Thi lại\nHọc lại"], answer=0, verify="stdout",
             explain=r'''`49 >= 50` sai nên xét tiếp `elif`: `49 >= 40` đúng, in `Thi lại` rồi bỏ qua `else`.'''),
        dict(id="bk-cond-017", topic="cond", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 10
if x % 3 == 0:
    print("Fizz")
elif x % 5 == 0:
    print("Buzz")
else:
    print(x)
''',
             options=["Buzz", "Fizz", "10", "Fizz\nBuzz"], answer=0, verify="stdout",
             explain=r'''`10 % 3` là 1 nên điều kiện đầu sai; `10 % 5` là 0 nên in `Buzz`. Nhánh `else` bị bỏ qua.'''),

        # ---- Mức 2: vận dụng ----
        dict(id="bk-cond-018", topic="cond", type="concept", level=2,
             q="Ba lệnh `if` riêng rẽ khác gì một chuỗi `if – elif – elif` có cùng ba điều kiện?",
             options=["Ba `if` riêng thì điều kiện nào cũng được kiểm tra nên có thể chạy nhiều khối; chuỗi `if – elif` chạy tối đa một khối",
                      "Không khác gì, hai cách luôn cho cùng kết quả",
                      "Ba `if` riêng chỉ chạy khối đầu tiên đúng; chuỗi `if – elif` chạy mọi khối đúng",
                      "Chuỗi `if – elif` luôn chạy đủ cả ba khối"], answer=0,
             explain=r'''Ví dụ của slide: với `x = 0`, ba `if x == 0` riêng in cả ba dòng, còn chuỗi `if – elif – elif` chỉ in dòng đầu. Chọn cách viết theo ý: các trường hợp **loại trừ nhau** thì dùng `elif`.'''),
        dict(id="bk-cond-019", topic="cond", type="concept", level=2,
             q="Đoạn xếp loại viết `if diem >= 50: ... elif diem >= 70: ... elif diem >= 90: ...` bị sai ở đâu?",
             options=["Ngưỡng thấp đặt trước nên mọi điểm từ 50 trở lên đều dừng ở nhánh đầu; hai nhánh sau không bao giờ chạy",
                      "Phải dùng nhiều `if` riêng thay cho `elif`",
                      "Thiếu `else` ở cuối nên chương trình báo lỗi",
                      "Phải dùng `>` thay cho `>=`"], answer=0,
             explain=r'''Điều kiện được xét từ trên xuống: `95 >= 50` đúng ngay nên ra "Đạt" thay vì "Xuất sắc". Khi xét ngưỡng, đặt ngưỡng **cao nhất** lên đầu.'''),
        dict(id="bk-cond-020", topic="cond", type="concept", level=2,
             q="Theo slide, phát biểu nào **đúng** khi so sánh cấu trúc chương trình với luồng chương trình?",
             options=["Cấu trúc định nghĩa mọi khả năng qua nhiều lần chạy; luồng là điều thực sự xảy ra trong một lần chạy",
                      "Cấu trúc và luồng luôn giống hệt nhau",
                      "Luồng là thứ tự các dòng trong tệp; cấu trúc là thứ tự thực thi",
                      "Mỗi dòng trong cấu trúc đều được thực thi đúng một lần trong luồng"], answer=0,
             explain=r'''`print("odd")` xuất hiện trong cấu trúc chương trình chẵn lẻ, nhưng với `x = 10` thì luồng chạy không đi qua nó: lệnh đó được thực thi 0 lần.'''),
        dict(id="bk-cond-021", topic="cond", type="concept", level=2,
             q="Với đoạn `if raining:` lồng `if freezing:` (mỗi cấp có `else`, tổng 4 kết quả), slide chọn những ca kiểm thử nào?",
             options=["Bốn tổ hợp (raining, freezing): (True, True), (True, False), (False, True), (False, False)",
                      "Hai ca: raining = True và raining = False",
                      "Một ca bất kỳ là đủ vì chỉ có hai biến",
                      "Ba ca, bỏ qua tổ hợp (False, False) vì không có lỗi"], answer=0,
             explain=r'''Mỗi tổ hợp dẫn tới một nhánh khác nhau; thiếu tổ hợp nào thì nhánh tương ứng chưa bao giờ được chạy thử.'''),
        dict(id="bk-cond-022", topic="cond", type="concept", level=2,
             q="Theo slide, khi nào **nên tránh** dùng `print()` để gỡ lỗi?",
             options=["Khi gỡ lỗi hệ thống lớn: nên ưu tiên debugger và logging",
                      "Khi chương trình chỉ có vài dòng",
                      "Khi cần biết một khối `if` có chạy hay không",
                      "Khi cần xem nhanh giá trị một biến"], answer=0,
             explain=r'''`print()` hợp với kiểm tra nhanh đoạn mã nhỏ. Với hệ thống lớn, nhiều `print` làm rối output và khó bật tắt; debugger (breakpoint, step, watch) và logging phù hợp hơn.'''),
        dict(id="bk-cond-023", topic="cond", type="concept", level=2,
             q="Lý do nào **không** phải là lý do cần kiểm thử mà slide nêu?",
             options=["Để chương trình chạy nhanh hơn",
                      "Để phát hiện lỗi trước khi chương trình chạy sai trong thực tế",
                      "Để dễ bảo trì khi thay đổi mã nguồn",
                      "Để tự tin hơn khi phát triển tính năng mới"], answer=0,
             explain=r'''Kiểm thử tìm lỗi và xác nhận chương trình làm đúng, không làm chương trình chạy nhanh hơn.'''),
        dict(id="bk-cond-024", topic="cond", type="concept", level=2,
             q="Theo quy tắc 1–2–0, các ca **bất thường** (giờ làm âm, đơn giá bằng 0, số cực lớn…) được xử lý thế nào?",
             options=["Tạm bỏ qua, bổ sung sau nếu cần", "Phải viết đầu tiên, trước mọi ca khác",
                      "Mỗi loại bất thường viết ít nhất hai ca", "Thay thế cho các ca biên"], answer=0,
             explain=r'''Số `0` trong 1–2–0 nghĩa là tạm chưa viết ca bất thường, để bao phủ nhanh phần quan trọng nhất trước: logic chính (1) và ngưỡng (2).'''),
        dict(id="bk-cond-025", topic="cond", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
tuoi = 16
co_ve = True
if co_ve:
    if tuoi >= 18:
        print("Vé người lớn")
    else:
        print("Vé học sinh")
else:
    print("Mua vé")
''',
             options=["Vé học sinh", "Vé người lớn", "Mua vé", "Vé học sinh\nMua vé"], answer=0, verify="stdout",
             explain=r'''`co_ve` đúng nên vào khối ngoài; trong đó `16 >= 18` sai nên chạy `else` bên trong. `else` ngoài cùng thuộc về `if co_ve` nên bị bỏ qua.'''),
        dict(id="bk-cond-026", topic="cond", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 12
kq = ""
if x % 2 == 0:
    kq = kq + "A"
if x % 3 == 0:
    kq = kq + "B"
if x % 5 == 0:
    kq = kq + "C"
print(kq)
''',
             options=["AB", "A", "ABC", "B"], answer=0, verify="stdout",
             explain=r'''Ba `if` riêng rẽ nên điều kiện nào cũng được kiểm tra: 12 chia hết cho 2 và 3 nên thêm `A`, `B`; không chia hết cho 5. Nếu dùng `elif` thì chỉ được `A`.'''),
        dict(id="bk-cond-027", topic="cond", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = 3
b = 3
if a > b:
    lon = a
elif a < b:
    lon = b
else:
    lon = "bằng nhau"
print(lon)
''',
             options=["bằng nhau", "3", "Lỗi NameError", "(không in gì)"], answer=0, verify="stdout",
             explain=r'''Hai điều kiện đều sai nên nhánh `else` chạy và gán `lon`. Mọi nhánh đều gán `lon` nên sau chuỗi `if` biến này chắc chắn tồn tại.'''),
        dict(id="bk-cond-028", topic="cond", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def phan_loai(n):
    if n < 0:
        return "âm"
    if n == 0:
        return "không"
    return "dương"

print(phan_loai(0), phan_loai(-2), phan_loai(5))
''',
             options=["không âm dương", "âm không dương", "không âm âm", "dương âm dương"], answer=0, verify="stdout",
             explain=r'''`return` kết thúc hàm ngay, nên dù dùng hai `if` riêng thì mỗi lời gọi cũng chỉ trả về một kết quả. Với `0`, `if` đầu sai, `if` thứ hai đúng: trả về `"không"`.'''),
        dict(id="bk-cond-029", topic="cond", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
h = 14
if h < 12:
    buoi = "sáng"
elif h < 18:
    buoi = "chiều"
else:
    buoi = "tối"
print("Chào buổi " + buoi)
''',
             options=["Chào buổi chiều", "Chào buổi sáng", "Chào buổi tối", "Chào buổi sáng\nChào buổi chiều"],
             answer=0, verify="stdout",
             explain=r'''`14 < 12` sai; `14 < 18` đúng nên `buoi = "chiều"`. Khi tới `elif`, ta đã biết chắc `h >= 12`, nên không cần viết lại điều kiện đó.'''),
        dict(id="bk-cond-030", topic="cond", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 2
y = 5
print("truoc")
if x > y:
    print("nhanh 1")
elif x * 2 > y:
    print("nhanh 2")
else:
    print("nhanh 3")
print("sau")
''',
             options=["truoc\nnhanh 3\nsau", "truoc\nnhanh 2\nsau", "nhanh 3", "truoc\nsau"], answer=0, verify="stdout",
             explain=r'''Đây là truy vết: `2 > 5` sai; `2 * 2 > 5` tức `4 > 5` cũng sai; nên chạy `else`. Hai lệnh `print` ngoài chuỗi `if` luôn chạy.'''),
        dict(id="bk-cond-031", topic="cond", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
a = 0
b = 7
if a > 0 or b > 0:
    print("X")
if not (a > 0 and b > 0):
    print("Y")
''',
             options=["X\nY", "X", "Y", "(không in gì)"], answer=0, verify="stdout",
             explain=r'''`False or True` là `True` nên in `X`. `a > 0 and b > 0` là `False`, phủ định thành `True` nên in tiếp `Y`. Hai `if` riêng rẽ nên cả hai đều được kiểm tra.'''),
        dict(id="bk-cond-032", topic="cond", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
def phi(km):
    if km <= 10:
        return km * 5
    return 50 + (km - 10) * 3

print(phi(10), phi(11), phi(4))
''',
             options=["50 53 20", "50 55 20", "53 53 20", "50 33 20"], answer=0, verify="stdout",
             explain=r'''`phi(10)` rơi vào nhánh `<= 10`: 50. `phi(11)`: 50 + 1 × 3 = 53. `phi(4)`: 20. Hai giá trị 10 và 11 chính là cặp ca biên của ngưỡng này.'''),
        dict(id="bk-cond-033", topic="cond", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
diem = 8.5
vang = 2
if diem >= 8 and vang <= 2:
    print("Học bổng")
elif diem >= 8:
    print("Giỏi")
else:
    print("Khá")
''',
             options=["Học bổng", "Giỏi", "Học bổng\nGiỏi", "Khá"], answer=0, verify="stdout",
             explain=r'''Cả hai vế của `and` đều đúng (`2 <= 2`) nên nhánh đầu chạy. Nhánh `elif` cũng đúng nhưng không được xét vì đã có nhánh đúng phía trên.'''),
        dict(id="bk-cond-034", topic="cond", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
x = 5
if x = 5:
    print("năm")
''',
             options=["Lỗi SyntaxError", "In ra: năm", "Không in gì", "Lỗi NameError"], answer=0,
             verify="error:SyntaxError",
             explain=r'''`=` là lệnh gán, không dùng được làm điều kiện. Python phát hiện lỗi cú pháp trước khi chạy. Sửa: `if x == 5:`.'''),
        dict(id="bk-cond-035", topic="cond", type="bug", level=2,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
x = 3
if x > 0:
print("dương")
''',
             options=["Lỗi IndentationError", "In ra: dương", "Không in gì", "Lỗi NameError"], answer=0,
             verify="error:IndentationError",
             explain=r'''Sau dòng `if ...:` phải có ít nhất một lệnh thụt lề. `IndentationError` là một loại lỗi cú pháp, được phát hiện trước khi chương trình chạy.'''),

        # ---- Mức 3: nâng cao ----
        dict(id="bk-cond-036", topic="cond", type="concept", level=3,
             q="Trong đoạn code sau, dòng `B` được in ra khi nào?",
             code=r'''
if x > 0:
    if y > 0:
        print("A")
    else:
        print("B")
else:
    print("C")
''',
             options=["Khi `x > 0` đúng và `y > 0` sai", "Khi `y > 0` sai, bất kể `x`",
                      "Khi `x > 0` sai", "Khi cả `x > 0` và `y > 0` đều sai"], answer=0,
             check=r'''
def chay(x, y):
    if x > 0:
        if y > 0:
            return "A"
        else:
            return "B"
    else:
        return "C"
if chay(1, -1) == "B" and chay(-1, -1) == "C" and chay(-1, 1) == "C":
    print("Khi `x > 0` đúng và `y > 0` sai")
''',
             explain=r'''`else` in `B` thuộc về `if y > 0` (cùng mức thụt lề) và nằm trong khối của `if x > 0`. Nên phải vào được khối ngoài (`x > 0` đúng) rồi điều kiện trong sai. Khi `x > 0` sai thì luôn in `C`.'''),
        dict(id="bk-cond-037", topic="cond", type="concept", level=3,
             q="Hàm `xep_loai(diem)` có các ngưỡng 90, 70, 50 (thang 100). Bộ ca thử nào vừa chạy qua mọi nhánh vừa thử đúng mọi ngưỡng?",
             options=["90, 89, 70, 69, 50, 49", "91, 80, 55, 40", "100, 100, 0, 0", "90, 70, 50"], answer=0,
             explain=r'''Bộ `91, 80, 55, 40` chạy đủ 4 nhánh nhưng không thử ngưỡng: viết nhầm `>` thay cho `>=` sẽ không bị phát hiện. Mỗi ngưỡng cần một cặp: **tại** ngưỡng và **ngay dưới** ngưỡng. `90, 70, 50` thì không chạm tới nhánh "Trượt".'''),
        dict(id="bk-cond-038", topic="cond", type="concept", level=3,
             q="Đọc mã nguồn, bạn thấy hàm có một nhánh riêng `if n == 13:`, nên bạn thêm ca thử `n = 13`. Bạn đang dùng kiểu kiểm thử nào?",
             options=["Hộp kính (glass box)", "Hộp đen (black box)", "Truy vết (trace)", "Theo dõi (watch)"], answer=0,
             explain=r'''Ca thử này chỉ nghĩ ra được nhờ **nhìn vào mã nguồn**, nên là hộp kính. Hộp đen chỉ dựa vào đặc tả; trace và watch là kỹ thuật gỡ lỗi, không phải kiểu kiểm thử.'''),
        dict(id="bk-cond-039", topic="cond", type="concept", level=3,
             q="Chương trình có `print` truy vết ở đầu mỗi khối của một `if – else` so sánh `x_score > y_score`. Dấu vết in ra là `before if`, `inside else`, `after if`. Suy ra được gì?",
             options=["`x_score > y_score` sai, tức `x_score <= y_score`",
                      "`x_score < y_score` chắc chắn đúng",
                      "`x_score > y_score` đúng",
                      "Chương trình đã chạy cả hai khối `if` và `else`"], answer=0,
             explain=r'''Khối `else` chạy nghĩa là điều kiện `x_score > y_score` sai. Phủ định của `>` là `<=`, nên **có thể** hai điểm bằng nhau; không suy ra được `<` chắc chắn đúng.'''),
        dict(id="bk-cond-040", topic="cond", type="concept", level=3,
             q="Vì sao một biến được gán **bên trong** một nhánh `if` có thể gây `NameError` khi dùng ở dòng sau chuỗi `if`?",
             options=["Vì biến chỉ được tạo khi lệnh gán thực sự chạy; nếu nhánh đó bị bỏ qua thì biến chưa tồn tại",
                      "Vì biến gán trong `if` tự bị xoá khi ra khỏi khối `if`",
                      "Vì Python cấm dùng biến ở ngoài khối lệnh đã tạo ra nó",
                      "Vì mọi biến trong `if` đều là biến cục bộ"], answer=0,
             check=r'''
x = 1
if x > 0:
    tao_trong_if = "có"
if tao_trong_if == "có":
    print("Vì biến chỉ được tạo khi lệnh gán thực sự chạy; nếu nhánh đó bị bỏ qua thì biến chưa tồn tại")
''',
             explain=r'''Khi nhánh **có** chạy, biến vẫn tồn tại sau `if` và dùng bình thường (slide: "`b` vẫn tồn tại sau `if` nếu đã được gán"). Lỗi chỉ xảy ra trong lần chạy mà luồng không đi qua lệnh gán.'''),
        dict(id="bk-cond-041", topic="cond", type="concept", level=3,
             q="Phát biểu nào **sai** về chuỗi `if – elif – else`?",
             options=["Có thể viết một nhánh `elif` đứng riêng mà không có `if` phía trước",
                      "Các điều kiện được kiểm tra theo thứ tự từ trên xuống",
                      "Gặp điều kiện đúng đầu tiên thì các nhánh sau bị bỏ qua",
                      "`else` chạy khi tất cả điều kiện phía trên đều sai"], answer=0,
             explain=r'''`elif` chỉ hợp lệ khi tiếp nối một `if` (hoặc `elif`) ngay phía trên; đứng riêng là lỗi cú pháp. Ba phát biểu còn lại đúng như slide.'''),
        dict(id="bk-cond-042", topic="cond", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 5
if x > 0:
    if x > 10:
        print("lớn")
else:
    print("không dương")
print("hết")
''',
             options=["hết", "không dương\nhết", "lớn\nhết", "(không in gì)"], answer=0, verify="stdout",
             explain=r'''`else` có cùng mức thụt lề với `if x > 0` nên thuộc về `if` **ngoài**. `x > 0` đúng nên vào khối ngoài, nhưng `x > 10` sai và `if` trong không có `else`: không in gì. Chỉ còn `hết`.'''),
        dict(id="bk-cond-043", topic="cond", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
a, b, c = 3, 7, 5
if a > b:
    if a > c:
        lon = a
    else:
        lon = c
elif b > c:
    lon = b
else:
    lon = c
print(lon)
''',
             options=["7", "5", "3", "Lỗi NameError"], answer=0, verify="stdout",
             explain=r'''`3 > 7` sai nên bỏ qua cả khối lồng bên trong, xét `elif`: `7 > 5` đúng nên `lon = 7`. Đoạn code tìm số lớn nhất trong ba số.'''),
        dict(id="bk-cond-044", topic="cond", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
def kiem_tra(n):
    if n % 2 == 0:
        print("chẵn")
        return n // 2
    print("lẻ")
    return n * 3 + 1

x = kiem_tra(6)
y = kiem_tra(x)
print(x, y)
''',
             options=["chẵn\nlẻ\n3 10", "chẵn\n3 10", "chẵn\nlẻ\n3 9", "chẵn\nchẵn\n3 1"], answer=0, verify="stdout",
             explain=r'''`kiem_tra(6)`: 6 chẵn nên in `chẵn` và trả về 3 (`return` kết thúc hàm, bỏ qua phần sau). `kiem_tra(3)`: 3 lẻ nên in `lẻ` và trả về 3 × 3 + 1 = 10.'''),
        dict(id="bk-cond-045", topic="cond", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
diem = 6
dat = diem >= 5
gioi = diem >= 8
if dat and not gioi:
    print("Đạt")
elif gioi:
    print("Giỏi")
print(dat, gioi)
''',
             options=["Đạt\nTrue False", "Giỏi\nTrue False", "Đạt\n6 6", "True False"], answer=0, verify="stdout",
             explain=r'''Biểu thức so sánh được gán vào biến nên `dat` là `True`, `gioi` là `False`. Điều kiện đầu `True and not False` đúng nên in `Đạt`; dòng cuối in hai giá trị `bool`.'''),
        dict(id="bk-cond-046", topic="cond", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
ten = "an"
if ten == "An":
    print("Chào An")
elif ten.lower() == "an":
    print("Gần đúng")
else:
    print("Không quen")
''',
             options=["Gần đúng", "Chào An", "Không quen", "Chào An\nGần đúng"], answer=0, verify="stdout",
             explain=r'''So sánh chuỗi phân biệt hoa thường: `"an" == "An"` là `False`. `"an".lower()` vẫn là `"an"` nên điều kiện thứ hai đúng.'''),
        dict(id="bk-cond-047", topic="cond", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
x = 4
print("x =", x)
if x > 3:
    x = x - 3
    print("x =", x)
if x > 3:
    x = x - 3
    print("x =", x)
print("cuối:", x)
''',
             options=["x = 4\nx = 1\ncuối: 1", "x = 4\nx = 1\nx = -2\ncuối: -2", "x = 4\ncuối: 1", "x = 4\nx = 1\nx = 1\ncuối: 1"],
             answer=0, verify="stdout",
             explain=r'''Các lệnh `print("x =", x)` là *watch*. Sau `if` thứ nhất `x` thành 1; khi tới `if` thứ hai thì điều kiện được tính với giá trị **mới** `1 > 3`, sai nên khối thứ hai không chạy.'''),
        dict(id="bk-cond-048", topic="cond", type="bug", level=3,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
x = 3
if x > 5:
    print("lớn")
else:
    print("nhỏ")
elif x == 3:
    print("ba")
''',
             options=["Lỗi SyntaxError", "In ra: nhỏ", "In ra: ba", "In ra: nhỏ rồi ba"], answer=0,
             verify="error:SyntaxError",
             explain=r'''`else` phải là nhánh cuối cùng; `elif` đứng sau `else` là sai cú pháp, nên chương trình không chạy dòng nào.'''),
        dict(id="bk-cond-049", topic="cond", type="bug", level=3,
             q="Hàm sau cần trả về `\"miễn phí\"` cho trẻ dưới 6 tuổi. Đoạn code in ra gì?",
             code=r'''
def loai_ve(tuoi):
    if tuoi < 18:
        return "trẻ em"
    elif tuoi < 6:
        return "miễn phí"
    else:
        return "người lớn"

print(loai_ve(4))
''',
             options=["trẻ em", "miễn phí", "người lớn", "(không in gì)"], answer=0, verify="stdout",
             explain=r'''`4 < 18` đúng ngay ở nhánh đầu nên trả về `"trẻ em"`; nhánh `tuoi < 6` không bao giờ được chạy với bất kỳ giá trị nào. Sửa: đặt điều kiện `tuoi < 6` lên trước.'''),
        dict(id="bk-cond-050", topic="cond", type="bug", level=3,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
def danh_gia(diem):
    if diem >= 5:
        kq = "Đạt"
    elif diem >= 0:
        kq = "Trượt"
    return kq

print(danh_gia(-1))
''',
             options=["Lỗi UnboundLocalError", "In ra: Trượt", "In ra: None", "In ra: Đạt"], answer=0,
             verify="error:UnboundLocalError",
             explain=r'''Với `-1`, cả hai điều kiện đều sai và không có `else`, nên `kq` chưa từng được gán. Dùng biến cục bộ chưa có giá trị gây `UnboundLocalError` (một dạng của `NameError`). Thêm nhánh `else` để mọi trường hợp đều gán `kq`.'''),
    ],
    exercises=[
        dict(id="bk-cond-e01", topic="cond", level=1, mode="function",
             title="Số lớn nhất trong ba số",
             recap=r'''
`if – elif – else` chọn **đúng một** nhánh: nhánh đầu tiên có điều kiện đúng. Ghép nhiều so sánh
bằng `and` khi cần cả hai cùng đúng, ví dụ `a >= b and a >= c`.

Mỗi nhánh có thể `return` thẳng kết quả; `return` kết thúc hàm ngay.
''',
             example=r'''
Số lớn hơn trong hai số, không dùng `max()`:

```python
def lon_hon(a, b):
    if a >= b:
        return a
    else:
        return b

print(lon_hon(3, 8), lon_hon(5, 5))   # 8 5
```

Dùng `>=` để khi hai số bằng nhau vẫn có nhánh trả về đúng giá trị.
''',
             statement=r'''
Viết hàm `so_lon_nhat(a, b, c)` trả về số lớn nhất trong ba số, **không dùng** hàm `max()`.

Ví dụ: `so_lon_nhat(3, 7, 5)` trả về `7`; `so_lon_nhat(5, 5, 3)` trả về `5`.
''',
             starter=r'''
def so_lon_nhat(a, b, c):
    """Trả về số lớn nhất trong a, b, c (không dùng max)."""
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def so_lon_nhat(a, b, c):
    """Trả về số lớn nhất trong a, b, c (không dùng max)."""
    if a >= b and a >= c:
        return a
    elif b >= c:          # tới đây a không phải lớn nhất
        return b
    else:
        return c
''',
             hints=["`a` là lớn nhất khi `a >= b and a >= c`.",
                    "Nếu `a` không lớn nhất thì chỉ cần so `b` với `c`.",
                    "Dùng `>=` thay vì `>` để các trường hợp bằng nhau vẫn trả về đúng."],
             tests=[dict(call="so_lon_nhat(3, 7, 5)", expect="7"),
                    dict(call="so_lon_nhat(9, 2, 4)", expect="9"),
                    dict(call="so_lon_nhat(1, 2, 8)", expect="8"),
                    dict(call="so_lon_nhat(5, 5, 3)", expect="5"),
                    dict(call="so_lon_nhat(-1, -5, -3)", expect="-1"),
                    dict(call="so_lon_nhat(4, 4, 4)", expect="4"),
                    dict(call="so_lon_nhat(2, 6, 6)", expect="6")]),
        dict(id="bk-cond-e02", topic="cond", level=2, mode="function",
             title="Giá vé bảo tàng",
             recap=r'''
Khi giá phụ thuộc nhiều yếu tố, xét các trường hợp **đặc biệt** trước (trẻ nhỏ, người cao tuổi),
trường hợp chung để cuối. Trong một nhánh có thể đặt thêm một `if` lồng để xét yếu tố thứ hai.

Tham số kiểu `bool` dùng thẳng làm điều kiện: `if la_sinh_vien:`. Mỗi ngưỡng là một chỗ cần thử
ca biên.
''',
             example=r'''
Vé vào công viên: trẻ dưới 12 tuổi 10000 đồng; người lớn 20000 đồng, riêng cuối tuần 30000 đồng:

```python
def gia_cong_vien(tuoi, cuoi_tuan):
    if tuoi < 12:
        return 10000
    else:
        if cuoi_tuan:          # if lồng: xét yếu tố thứ hai
            return 30000
        return 20000

print(gia_cong_vien(8, True), gia_cong_vien(30, True), gia_cong_vien(30, False))
# 10000 30000 20000
```
''',
             statement=r'''
Bảo tàng bán vé theo bảng sau:

| Đối tượng | Giá vé |
|---|---|
| Dưới 6 tuổi | `0` |
| Từ 6 đến 17 tuổi | `20000` |
| Từ 60 tuổi trở lên | `25000` |
| Từ 18 đến 59 tuổi, là sinh viên | `30000` |
| Từ 18 đến 59 tuổi, không phải sinh viên | `50000` |

Viết hàm `gia_ve(tuoi, la_sinh_vien)` trả về giá vé (số nguyên), trong đó `tuoi` là số nguyên không
âm và `la_sinh_vien` là `True` hoặc `False`.

Ví dụ: `gia_ve(20, True)` trả về `30000`; `gia_ve(65, True)` trả về `25000`.
''',
             starter=r'''
def gia_ve(tuoi, la_sinh_vien):
    """Trả về giá vé bảo tàng theo tuổi và việc có phải sinh viên không."""
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def gia_ve(tuoi, la_sinh_vien):
    """Trả về giá vé bảo tàng theo tuổi và việc có phải sinh viên không."""
    if tuoi < 6:
        return 0
    elif tuoi < 18:
        return 20000
    elif tuoi >= 60:
        return 25000
    else:                      # 18 đến 59 tuổi
        if la_sinh_vien:
            return 30000
        return 50000
''',
             hints=["Xét theo tuổi trước: dưới 6, dưới 18, từ 60 trở lên; phần còn lại là 18–59.",
                    "Chỉ nhóm 18–59 mới cần xét `la_sinh_vien`, nên đặt một `if` lồng trong nhánh cuối.",
                    "Thử các ca biên: 5, 6, 17, 18, 59, 60."],
             tests=[dict(call="gia_ve(5, False)", expect="0"),
                    dict(call="gia_ve(6, False)", expect="20000"),
                    dict(call="gia_ve(17, True)", expect="20000"),
                    dict(call="gia_ve(18, True)", expect="30000"),
                    dict(call="gia_ve(18, False)", expect="50000"),
                    dict(call="gia_ve(59, True)", expect="30000"),
                    dict(call="gia_ve(60, True)", expect="25000"),
                    dict(call="gia_ve(75, False)", expect="25000")]),
        dict(id="bk-cond-e03", topic="cond", level=3, mode="stdin",
             title="Giải phương trình bậc nhất",
             recap=r'''
Xét các trường hợp **đặc biệt** trước bằng `if`, trường hợp thông thường để ở `else`. Một trường
hợp đặc biệt có thể lại chia thành hai khả năng: dùng `if` lồng bên trong.

Đọc hai số nguyên trên một dòng: `a, b = [int(x) for x in input().split()]`. In số thực với 2 chữ
số thập phân: `f"{x:.2f}"`.
''',
             example=r'''
Chia hai số an toàn: đọc `a b`, in thương với 2 chữ số thập phân, hoặc báo lỗi khi `b` bằng 0:

```python
a, b = [int(x) for x in input().split()]
if b == 0:
    print("Không chia được")
else:
    print(f"{a / b:.2f}")
```

Trường hợp đặc biệt (`b == 0`) được xét trước, nên trong `else` ta yên tâm chia.
''',
             statement=r'''
Giải phương trình `a·x + b = 0` với `a`, `b` là số nguyên.

**Input:** một dòng gồm hai số nguyên `a b`.

**Output:** đúng một dòng:

- `Vô số nghiệm` nếu `a = 0` và `b = 0`;
- `Vô nghiệm` nếu `a = 0` và `b ≠ 0`;
- ngược lại in `x = <nghiệm>` với nghiệm có đúng 2 chữ số thập phân.

Ví dụ: input `2 -4` in ra `x = 2.00`; input `0 5` in ra `Vô nghiệm`.
''',
             starter=r'''
a, b = [int(x) for x in input().split()]

# Viết code của bạn ở đây
''',
             solution=r'''
a, b = [int(x) for x in input().split()]

if a == 0:
    if b == 0:
        print("Vô số nghiệm")
    else:
        print("Vô nghiệm")
else:
    x = -b / a
    print(f"x = {x:.2f}")
''',
             hints=["Trường hợp đặc biệt là `a == 0`: khi đó phương trình thành `b = 0`.",
                    "Trong nhánh `a == 0`, dùng `if` lồng để phân biệt `b == 0` và `b != 0`.",
                    "Khi `a != 0`, nghiệm là `-b / a`; in bằng `f\"x = {x:.2f}\"`."],
             tests=[dict(stdin="2 -4\n", stdout="x = 2.00\n"),
                    dict(stdin="0 0\n", stdout="Vô số nghiệm\n"),
                    dict(stdin="0 5\n", stdout="Vô nghiệm\n"),
                    dict(stdin="3 1\n", stdout="x = -0.33\n"),
                    dict(stdin="-4 2\n", stdout="x = 0.50\n"),
                    dict(stdin="1 7\n", stdout="x = -7.00\n")]),
    ],
)

KHONG_IN = "(không in gì)"


def gen_nguong(rng):
    """Chuỗi if – elif với ngưỡng ngẫu nhiên; giá trị thường rơi đúng ngưỡng để thử >= so với >."""
    nhan = rng.choice([("Xuất sắc", "Giỏi", "Khá", "Trung bình"), ("Nóng", "Ấm", "Mát", "Lạnh"),
                       ("A", "B", "C", "D"), ("Cao", "Vừa", "Thấp", "Rất thấp")])
    t1 = rng.choice([80, 85, 90])
    t2 = t1 - rng.choice([10, 15])
    t3 = t2 - rng.choice([10, 15, 20])
    bien = rng.choice(["diem", "x", "t"])
    op = rng.choice([">=", ">"])
    v = rng.choice([t1, t1 - 1, t2, t2 - 1, t3, t3 - 1, t1 + 3, t3 - 5, (t1 + t2) // 2])
    code = (f"{bien} = {v}\nif {bien} {op} {t1}:\n    print(\"{nhan[0]}\")\nelif {bien} {op} {t2}:\n"
            f"    print(\"{nhan[1]}\")\nelif {bien} {op} {t3}:\n    print(\"{nhan[2]}\")\nelse:\n    print(\"{nhan[3]}\")")
    dung = run(code)

    def chon(dk):
        for lbl, t in zip(nhan, (t1, t2, t3)):
            if dk(v, t):
                return lbl
        return nhan[3]

    dao_dau = chon((lambda a, b: a > b) if op == ">=" else (lambda a, b: a >= b))
    dk_that = (lambda a, b: a >= b) if op == ">=" else (lambda a, b: a > b)
    moi_dung = "\n".join(lbl for lbl, t in zip(nhan, (t1, t2, t3)) if dk_that(v, t)) or nhan[3]
    sai = [dao_dau, moi_dung] + [lbl for lbl in nhan if lbl != dung]
    buoc = []
    for t in (t1, t2, t3):
        ok = dk_that(v, t)
        buoc.append(f"`{v} {op} {t}` là `{ok}`")
        if ok:
            break
    ket = (f"Vì vậy in `{dung}` và bỏ qua các nhánh còn lại." if dung != nhan[3]
           else f"Mọi điều kiện đều sai nên nhánh `else` chạy, in `{dung}`.")
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=1,
                explain=f"Xét từ trên xuống với `{bien} = {v}`: " + "; ".join(buoc)
                        + f". {ket} Lưu ý toán tử là `{op}`.")


def gen_nhieu_if(rng):
    """Ba if riêng rẽ (cộng dồn nhiều nhánh) so với chuỗi if – elif (chỉ một nhánh)."""
    x = rng.choice([6, 10, 12, 15, 18, 20, 30, 9, 4, 7, 14, 21, 35, 45, 60, 42, 28])
    ds = rng.sample([2, 3, 4, 5, 7], 3)
    chu = ["A", "B", "C"]
    rieng = rng.random() < 0.5
    kw = ["if", "if", "if"] if rieng else ["if", "elif", "elif"]
    lines = [f"x = {x}", 'kq = ""']
    for k, d, c in zip(kw, ds, chu):
        lines += [f"{k} x % {d} == 0:", f'    kq = kq + "{c}"']
    lines.append("print(kq)")
    code = "\n".join(lines)
    tat_ca = "".join(c for d, c in zip(ds, chu) if x % d == 0)
    dau_tien = next((c for d, c in zip(ds, chu) if x % d == 0), "")
    dung = run(code)

    def hien(s):
        return s or KHONG_IN

    sai = [hien(dau_tien if rieng else tat_ca), "ABC", KHONG_IN, hien(tat_ca[::-1]), "A", "B", "C", "AB", "BC"]
    chi_tiet = ", ".join(f"`x % {d} == 0` là `{x % d == 0}`" for d in ds)
    cach = ("Ba `if` riêng rẽ nên điều kiện nào cũng được kiểm tra và **mọi** nhánh đúng đều chạy."
            if rieng else "Đây là chuỗi `if – elif` nên chỉ nhánh đúng **đầu tiên** chạy.")
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2,
                explain=f"{cach} Với `x = {x}`: {chi_tiet}. Kết quả: `{hien(tat_ca if rieng else dau_tien)}`.")


def gen_long_nhau(rng):
    """if lồng hai cấp; đôi khi thiếu else bên trong nên có thể không in gì."""
    a = rng.randint(-5, 15)
    b = rng.randint(-5, 15)
    k1 = rng.choice([0, 5])
    k2 = rng.choice([0, 10])
    nhan = rng.sample(["P", "Q", "R", "S", "Mua", "Nắng", "Đi", "Ở"], 4)
    thieu_else = rng.random() < 0.3
    trong_tren = f"    if b > {k2}:\n        print(\"{nhan[0]}\")"
    if not thieu_else:
        trong_tren += f"\n    else:\n        print(\"{nhan[1]}\")"
    code = (f"a = {a}\nb = {b}\nif a > {k1}:\n{trong_tren}\nelse:\n    if b > {k2}:\n        print(\"{nhan[2]}\")\n"
            f"    else:\n        print(\"{nhan[3]}\")")
    dung = run(code)
    sai = [lbl for lbl in nhan if lbl != dung] + [KHONG_IN, f"{nhan[0]}\n{nhan[2]}"]
    duong = (f"`a > {k1}` là `{a > k1}` nên vào khối `{'if' if a > k1 else 'else'}` ngoài; "
             f"trong đó `b > {k2}` là `{b > k2}`.")
    if thieu_else and a > k1 and not b > k2:
        duong += " Khối `if` bên trong không có `else` nên không in gì."
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2,
                explain=duong + " Mỗi `else` thuộc về `if` có cùng mức thụt lề với nó.")


def gen_bien_trong_nhanh(rng):
    """Biến chỉ được tạo khi lệnh gán thực sự chạy: in giá trị hoặc NameError."""
    n = rng.randint(1, 30)
    k = rng.randint(2, 6)
    form = rng.randrange(3)
    if form == 0:
        cond, nhan = f"n % {k} == 0", "chia hết"
    elif form == 1:
        cond, nhan = f"n > {k * 4}", "lớn"
    else:
        cond, nhan = f"n < {k * 3}", "nhỏ"
    co_elif = rng.random() < 0.35
    code = f"n = {n}\nif {cond}:\n    kq = \"{nhan}\""
    if co_elif:
        code += f"\nelif n == {n}:\n    kq = \"bằng {n}\""
    code += "\nprint(kq)"
    dung = run(code)
    sai = ["Lỗi NameError", nhan, f"không {nhan}", "None", KHONG_IN, f"bằng {n}"]
    if dung == "Lỗi NameError":
        explain = (f"Với `n = {n}`, điều kiện `{cond}` sai nên lệnh gán `kq = ...` không chạy; "
                   "biến `kq` chưa từng được tạo nên `print(kq)` gây `NameError`.")
    else:
        explain = (f"Với `n = {n}`, luồng chương trình đi qua lệnh gán `kq = \"{dung}\"`, nên `kq` tồn tại và "
                   "được in ra. Biến chỉ được tạo khi lệnh gán **thực sự chạy**.")
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=2, explain=explain)


def gen_ham_bac(rng):
    """Hàm tính tiền theo bậc, gọi đúng tại và quanh ngưỡng (ca biên)."""
    if rng.random() < 0.5:
        nguong = rng.choice([100, 150, 200, 300, 500])
        phi = rng.choice([15, 20, 25, 30])
        op = rng.choice(["<", "<="])
        code = (f"def phi_ship(tong):\n    if tong {op} {nguong}:\n        return {phi}\n    return 0\n\n"
                f"print(phi_ship({nguong - 1}), phi_ship({nguong}), phi_ship({nguong + 1}))")
        tai = phi if op == "<=" else 0
        sai = [f"{phi} {phi - tai} 0", f"{phi} {phi} {phi}", "0 0 0", f"0 {tai} {phi}", f"{phi} {tai} {phi}"]
        explain = (f"`phi_ship({nguong - 1})`: `{nguong - 1} {op} {nguong}` đúng nên trả về {phi}. "
                   f"`phi_ship({nguong})`: `{nguong} {op} {nguong}` là `{op == '<='}` nên trả về {tai}. "
                   f"`phi_ship({nguong + 1})`: điều kiện sai nên trả về 0. Ngưỡng chính là chỗ `<` và `<=` khác nhau.")
    else:
        n1 = rng.choice([100, 200])
        n2 = n1 + rng.choice([100, 200, 300])
        p1 = rng.choice([5, 10])
        p2 = p1 + rng.choice([5, 10])
        code = (f"def giam(tien):\n    if tien >= {n2}:\n        return tien * {p2} // 100\n"
                f"    elif tien >= {n1}:\n        return tien * {p1} // 100\n    return 0\n\n"
                f"print(giam({n1}), giam({n2 - 1}), giam({n2}))")

        def dung_cach(t, nguoc=False, chat=False):
            ds = [(n1, p1), (n2, p2)] if nguoc else [(n2, p2), (n1, p1)]
            for ng, p in ds:
                if (t > ng) if chat else (t >= ng):
                    return t * p // 100
            return 0

        def chuoi(**kw):
            return " ".join(str(dung_cach(t, **kw)) for t in (n1, n2 - 1, n2))

        sai = [chuoi(nguoc=True), chuoi(chat=True), chuoi(nguoc=True, chat=True),
               f"{n1 * p1 // 100} {(n2 - 1) * p2 // 100} {n2 * p2 // 100}", f"0 {(n2 - 1) * p1 // 100} {n2 * p2 // 100}"]
        explain = (f"Xét ngưỡng cao trước. `giam({n1})`: chưa tới {n2} nhưng `>= {n1}` nên giảm {p1}%: "
                   f"{n1 * p1 // 100}. `giam({n2 - 1})`: vẫn dưới {n2} nên giảm {p1}%: {(n2 - 1) * p1 // 100}. "
                   f"`giam({n2})`: đúng ngưỡng `>= {n2}` nên giảm {p2}%: {n2 * p2 // 100}.")
    opts, ans = options(run(code), sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=3, explain=explain)


GENERATORS = [gen_nguong, gen_nhieu_if, gen_long_nhau, gen_bien_trong_nhanh, gen_ham_bac]
