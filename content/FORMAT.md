# Định dạng nội dung bài học

Mỗi ngày học là một tệp `content/days/dayNN.py` chỉ chứa dữ liệu: một biến `DAY`.
Tiêu đề, mục tiêu, chủ đề của ngày nằm ở `content/curriculum.py`; tệp ngày chỉ chứa
lý thuyết, bẫy thường gặp, trắc nghiệm và bài lập trình. Tệp mẫu: `content/days/day01.py`.

Sau khi sửa nội dung, chạy `python tools/validate.py <số ngày>` cho tới khi báo **ĐẠT**.

## Quy ước viết chuỗi

- Mọi chuỗi nhiều dòng (`md`, `code`, `check`, `starter`, `solution`, `statement`, `explain`)
  viết bằng chuỗi thô ba nháy đơn `r'''...'''`, nội dung bắt đầu từ cột 0. Bộ nạp tự bỏ dòng
  trống đầu và cuối.
- Bên trong không được có `'''`. Docstring trong code dùng `"""`.
- `options`, `stdin`, `stdout`, `expect`, `call` là chuỗi thường; xuống dòng viết `\n`.

## Khung tệp

```python
DAY = dict(
    day=4,
    theory=[dict(h="Tiêu đề mục", md=r'''...'''), ...],     # 4–6 mục
    pitfalls=[r'''...''', ...],                             # 4–7 bẫy thường gặp
    quiz=[dict(...), ...],                                  # ít nhất 12 câu
    exercises=[dict(...), ...],                             # 3 bài: mức 1, 2, 3
)
```

## Lý thuyết (`theory`, `pitfalls`)

Trường `md` dùng Markdown rút gọn: đoạn văn cách nhau một dòng trống, `**đậm**`, `*nghiêng*`,
`` `code` ``, danh sách `- `, danh sách số `1. `, khối code ```` ```python ````, khối output
```` ```text ````, bảng kiểu GitHub, chú thích `> ` (bắt đầu bằng `> ⚠️` để thành cảnh báo),
tiêu đề con `### `, liên kết `[chữ](url)`.

- Mỗi mục khoảng 150–300 chữ (không tính code) kèm ví dụ code ngắn chạy được; cả ngày 1.000–1.600
  chữ, đọc trong 12–18 phút. Mục chỉ là bảng tra cứu thì ngắn hơn cũng được.
- Bám sát slide: dùng đúng thuật ngữ của slide (mẫu tích luỹ, biến vòng lặp, khung gọi hàm,
  tiền điều kiện...), kèm thuật ngữ tiếng Anh trong ngoặc ở lần đầu xuất hiện.
- Ví dụ lấy cùng tình huống với slide nhưng đổi số liệu, để không chỉ là chép lại.
- `pitfalls`: mỗi bẫy một câu ngắn nêu lỗi sai cụ thể và cách đúng, được dùng Markdown nội dòng.
- Tiêu đề mục (`h`) giữ nguyên khi viết lại nội dung: kho câu kiểm tra nhanh gắn với nguyên văn tiêu đề.

### Cách giải thích một khái niệm mới

Người đọc là sinh viên năm nhất mới biết `if`, `for` cơ bản. Tóm tắt slide bằng một câu định nghĩa
là chưa đủ. Mỗi khái niệm mới đi qua các bước dưới đây, bước nào không cần thì bỏ. Tệp mẫu:
`content/days/day03.py`.

1. **Lời thường trước, thuật ngữ sau.** Câu mở đầu nói khái niệm này *giải quyết việc gì* hoặc nối
   với điều đã học ("Cho tới giờ… Từ giờ…"), rồi mới đưa thuật ngữ in đậm kèm tiếng Anh.
2. **Không dùng thuật ngữ chưa giải thích.** Từ nào chưa có ở ngày trước (khối lệnh, biểu thức
   Boolean, khung, đối số…) thì giải thích ngay tại chỗ bằng nửa câu.
3. **Cho thấy Python làm gì từng bước.** Sau ví dụ, viết 2–4 bước đánh số hoặc một bảng truy vết
   biến cho *một* bộ dữ liệu cụ thể. Đây là phần hay bị thiếu nhất.
4. **Nêu lý do của quy tắc**, không chỉ quy tắc ("chỉ nhánh đúng đầu tiên chạy, nên điều kiện rộng
   đứng trước sẽ nuốt điều kiện hẹp").
5. **Một hình ảnh so sánh** khi nó thật sự giúp hình dung, đặt trong ô `> `. Nhiều nhất một cái mỗi mục.
6. **Chỗ dễ hiểu sai nhất** đặt ngay cạnh khái niệm, trong ô `> ⚠️`.

Chọn lọc chứ không kéo dài đều: mỗi mục chỉ đào sâu 1–3 ý *mới* của mục đó; bảng cú pháp và danh
sách hàm để nguyên. Không thêm kiến thức ngoài slide, không giải thích lại ý đã nói kỹ ở mục trước,
không viết câu dẫn rỗng. Mọi kết quả ghi trong bài (output, giá trị trong chú thích) phải được chạy
thử.

## Trắc nghiệm (`quiz`)

```python
dict(id="d04-q03", topic="loop", type="output",
     q="Đoạn code sau in ra gì?",
     code=r'''
total = 0
for i in range(1, 5):
    total += i
print(total)
''',
     options=["10", "15", "6", "4"], answer=0, verify="stdout",
     explain=r'''`range(1, 5)` sinh 1, 2, 3, 4 (không gồm 5) nên tổng là 10. Chọn 15 là do tính cả 5.'''),
```

| Trường | Ý nghĩa |
|---|---|
| `id` | `dNN-qMM`, đánh số liên tục từ 01 |
| `topic` | Một id trong `TOPICS` của `curriculum.py` |
| `type` | `output` (đoán kết quả), `concept` (khái niệm), `bug` (tìm lỗi), `fill` (điền chỗ trống) |
| `q` | Câu hỏi, Markdown nội dòng |
| `code` | Đoạn code hiển thị (không bắt buộc) |
| `options` | 4 phương án (tối đa 5), khác nhau đôi một |
| `answer` | Chỉ số từ 0 của phương án đúng |
| `explain` | 1–3 câu: vì sao đúng, và phương án nhiễu hay bị chọn sai ở đâu |
| `verify` | `"stdout"`: chạy `code`, output phải đúng bằng phương án đúng. `"error:TypeError"`: `code` phải ném đúng ngoại lệ đó, phương án đúng ghi `Lỗi TypeError` |
| `check` | Code ẩn (không hiển thị) in ra đúng phương án đúng; dùng khi `code` là đoạn trích không chạy độc lập |
| `stdin` | Dữ liệu nhập nếu `code`/`check` gọi `input()` |

Quy tắc:

- Câu `type="output"` **bắt buộc** có `verify` hoặc `check`. Các loại khác nên có `check` khi
  đáp án kiểm chứng được bằng cách chạy code.
- Output nhiều dòng viết `"1\n2\n3"`. Chương trình không in gì thì phương án đúng là `(không in gì)`.
- Khi so sánh, khoảng trắng cuối dòng và dòng trống cuối bị bỏ qua, phần còn lại phải khớp từng ký tự.
- Giao diện xáo trộn thứ tự phương án, nên không viết "Tất cả đáp án trên", "Cả A và B".
- Phương án nhiễu phải là kết quả của một lỗi suy nghĩ có thật (quên `range` không gồm biên phải,
  nhầm `/` với `//`, nhầm `print` với `return`...), không đặt phương án vô lý.
- Code trong câu hỏi dài tối đa khoảng 12 dòng, không dùng số ngẫu nhiên, không phụ thuộc thời gian.
- Phân bố mỗi ngày: khoảng 7–8 câu `output`, 2–3 câu `concept`, 1–2 câu `bug` hoặc `fill`;
  đi từ dễ đến khó. Có ít nhất 2 câu lấy đúng tình huống "Câu hỏi" trong slide (đổi số liệu).

## Bài lập trình (`exercises`)

```python
dict(id="d04-e02", topic="loop", level=2, mode="function",
     title="Đếm nguyên âm",
     statement=r'''
Viết hàm `dem_nguyen_am(s)` trả về số ký tự là nguyên âm (`a`, `e`, `i`, `o`, `u`, không phân biệt
hoa thường) trong chuỗi `s`.

Ví dụ: `dem_nguyen_am("Hello UET")` trả về `4`.
''',
     starter=r'''
def dem_nguyen_am(s):
    """Trả về số nguyên âm trong chuỗi s."""
    # Viết code của bạn ở đây
    pass
''',
     solution=r'''
def dem_nguyen_am(s):
    """Trả về số nguyên âm trong chuỗi s."""
    dem = 0
    for ch in s.lower():
        if ch in "aeiou":
            dem += 1
    return dem
''',
     hints=["Đây là mẫu tích luỹ: khởi tạo biến đếm bằng 0 ở ngoài vòng lặp.",
            "Dùng `s.lower()` để không phải xét chữ hoa, rồi kiểm tra `ch in \"aeiou\"`."],
     tests=[dict(call='dem_nguyen_am("Hello UET")', expect="4"),
            dict(call='dem_nguyen_am("")', expect="0"),
            dict(call='dem_nguyen_am("xyz")', expect="0"),
            dict(call='dem_nguyen_am("AEIOU")', expect="5"),
            dict(call='dem_nguyen_am("lap trinh Python")', expect="3")]),
```

| Trường | Ý nghĩa |
|---|---|
| `id` | `dNN-eMM` |
| `level` | 1 dễ (5–8 phút), 2 vừa (10–15 phút), 3 thử thách (15–20 phút) |
| `mode` | `function`: chấm bằng cách gọi hàm/lớp. `stdin`: chương trình đọc `input()` và `print()` |
| `statement` | Đề bài (Markdown), luôn có ít nhất một ví dụ |
| `starter` | Code khởi đầu: chữ ký hàm, docstring đặc tả, `pass`. Phải đúng cú pháp và **không** qua hết ca thử |
| `solution` | Lời giải mẫu, chỉ dùng kiến thức đã học tới ngày đó, có thể kèm chú thích ngắn |
| `hints` | 2–3 gợi ý tăng dần, gợi ý cuối gần sát lời giải nhưng không phải code đầy đủ |
| `tests` | Ít nhất 5 ca: ca thường, ca biên (rỗng, 0, một phần tử, âm...), ca dễ sai |

Ca thử cho `mode="function"` (các trường `call`, `expect`, `after`, `setup` là **mã Python dạng chuỗi**):

| Trường | Ý nghĩa |
|---|---|
| `call` | Biểu thức được tính, ví dụ `"tong([1, 2])"` |
| `expect` | Biểu thức giá trị mong đợi, ví dụ `"3"`, `"[1, 2]"`, `"'abc'"`, `"None"`. Số thực so gần đúng; `True` không bằng `1`; list không bằng tuple |
| `setup` | Câu lệnh chạy trước `call`, ví dụ `"a = [6, 0, 7]"` |
| `after` | Biểu thức tính sau `call` để so với `expect`, dùng cho hàm sửa tại chỗ: `setup="a = [6, 0, 7]", call="tang_1(a)", after="a", expect="[7, 1, 8]"` |
| `stdout` | Nội dung hàm phải in ra, ví dụ `"1\n2\n"` |
| `raises` | Tên ngoại lệ mà `call` phải ném, ví dụ `"ValueError"` |
| `files` | Tệp tạo sẵn trước ca thử: `{"diem.txt": "An,9\nBinh,7\n"}` |
| `label` | Nhãn hiển thị thay cho nhãn tự sinh (không bắt buộc) |

Ca thử cho `mode="stdin"`: `dict(stdin="3 4\n", stdout="7\n")`. Đề bài phải ghi rõ định dạng
input, output và nhắc **không in lời nhắc trong `input()`**.

Quy tắc:

- Mỗi ngày: bài 1 mức 1, bài 2 mức 2, bài 3 mức 3. Ở giai đoạn 1 (ngày 1–12) mỗi ngày có ít nhất
  một bài `mode="stdin"`; các ngày còn lại chủ yếu `function`.
- Tên hàm và biến dùng tiếng Việt không dấu hoặc tiếng Anh, kiểu `snake_case`; tên lớp `CapWords`.
- Không dùng thư viện ngoài. Không dùng `random` (trừ khi đặt `random.seed` trong `setup`).
- Đề bài mô phỏng tình huống gần gũi (điểm số, hóa đơn, danh sách lớp, UET...), ưu tiên biến thể
  của ví dụ và bài tập cuối slide.
- Bài mức 3 nên kết hợp kiến thức ngày hôm đó với một ngày trước.

## Đề thi thử lập trình (`content/mocks.py`)

```python
MOCKS = dict(
    td1a=dict(title="...", minutes=90, intro=r'''...''', exercises=[...]),   # id bài: td1a-e01...
    td1b=dict(...), td2=dict(...),
)
```

Bài trong đề dùng cùng định dạng `exercises`, mỗi đề 4 bài xếp từ dễ đến khó và **không trùng**
với bài của các ngày học.

## Ngân hàng câu hỏi dự trữ (`content/reserve.py`)

`RESERVE = [dict(...), ...]`: câu trắc nghiệm cùng định dạng, id `rv-<topic>-NN`, ít nhất 3 câu
cho mỗi chủ đề. Chỉ dùng cho đề thi thử cuối kỳ và luyện theo chủ đề, không xuất hiện trong bài hằng ngày.

## Trình tự "lý thuyết → ví dụ → áp dụng" cho bài lập trình

Mọi bài lập trình của ngày học và của ngân hàng chủ đề có thêm hai trường, hiển thị **trước** đề bài:

| Trường | Ý nghĩa |
|---|---|
| `recap` | Nhắc lại lý thuyết cần cho bài này (Markdown, 3–6 dòng): khái niệm, cú pháp, một lưu ý dễ sai. Chỉ lý thuyết, chưa nói gì về đề bài |
| `example` | Ví dụ mẫu (Markdown): một bài **tương tự nhưng đơn giản hơn** kèm lời giải hoàn chỉnh trong khối ```` ```python ```` và 1–2 câu giải thích cách nghĩ. Không được là lời giải của chính bài này |

```python
dict(id="d04-e02", ...,
     recap=r'''
**Mẫu tích luỹ** (accumulator pattern): khởi tạo biến tích luỹ **ngoài** vòng lặp, cập nhật nó
**trong** vòng lặp, dùng kết quả **sau** vòng lặp. Chuỗi cũng là dãy nên `for ch in s` duyệt từng ký tự.
''',
     example=r'''
Đếm số chữ `a` trong một chuỗi:

```python
def dem_a(s):
    dem = 0                 # khởi tạo ngoài vòng lặp
    for ch in s:
        if ch == "a":
            dem += 1        # cập nhật trong vòng lặp
    return dem              # dùng sau vòng lặp
```

Bài dưới đây dùng đúng khung này, chỉ khác điều kiện trong `if`.
''',
     statement=r'''...''', ...)
```

## Kiểm tra nhanh sau từng mục lý thuyết (`content/checks/dayNN.py`)

Ở tab *Lý thuyết*, dưới mỗi mục có 2–3 câu kiểm tra nhanh, chọn ngẫu nhiên mỗi lần mở trang (ưu
tiên câu chưa gặp, câu vừa sai). Vì vậy mỗi mục cần một **kho** câu lớn hơn số câu hiện ra. Tệp mẫu:
`content/checks/day05.py`.

```python
SECTIONS = [
    dict(h="Lặp theo phần tử không sửa được list",      # trùng NGUYÊN VĂN `h` của mục lý thuyết cùng vị trí
         gen=["loop.gen_sua_tai_cho"],                  # không bắt buộc: mẫu sinh câu số liệu ngẫu nhiên
         ask=[dict(id="d05-t1-01", topic="loop", type="concept", level=1, ...), ...]),   # ít nhất 5 câu
    ...                                                 # đủ số mục, đúng thứ tự của `theory`
]
```

- `ask`: câu trắc nghiệm cùng định dạng `quiz`, thêm `level` bắt buộc; id `dNN-tS-KK` (S là số thứ
  tự mục, từ 1; KK từ 01). **Ít nhất 5 câu, nên 6.**
- Mỗi câu chỉ hỏi đúng kiến thức **của mục đó** (không hỏi mục sau, không cần kiến thức ngày sau),
  ngắn: code 2–8 dòng, đọc và trả lời trong 30–60 giây. Chủ yếu mức 1–2, có thể 1 câu mức 3.
- Trộn dạng hỏi: lý thuyết (`concept`: định nghĩa, khi nào dùng, phát biểu đúng/sai), đoán kết quả
  (`output`, bắt buộc `verify`), tìm lỗi (`bug`). Mỗi mục có ít nhất 2 câu `concept` nếu mục đó có ý
  lý thuyết; mục thuần cú pháp thì nghiêng về `output`.
- Không chép lại ví dụ của chính mục lý thuyết, không trùng câu trắc nghiệm của ngày (người học làm
  tab Trắc nghiệm ngay sau đó): đổi số liệu, đổi tình huống, đổi góc hỏi.
- `gen`: tên mẫu sinh dạng `"<chủ đề>.<tên hàm>"` lấy từ `GENERATORS` của `content/bank/<chủ đề>.py`,
  chỉ ghi khi mẫu đó hỏi **đúng** nội dung của mục. Khi có `gen`, một trong các câu hiện ra là câu số
  liệu ngẫu nhiên (lần nào cũng khác).

Kiểm tra: `python tools/validate.py <số ngày>` (chạy thật mọi câu `output`, báo trùng lặp, báo `h`
không khớp).

## Ngân hàng luyện tập theo chủ đề (`content/bank/<chủ đề>.py`)

Mỗi chủ đề có một tệp riêng, dùng cho mục *Luyện theo chủ đề* và đề thi thử cuối kỳ. Mục đích: đủ
nhiều câu để luyện lại sau thời gian dài không gặp câu cũ. Tệp mẫu: `content/bank/expr.py`.

```python
from genlib import run, options        # chỉ cần khi có GENERATORS

BANK = dict(
    topic="loop",
    recap=r'''...''',                  # tóm tắt lý thuyết cả chủ đề (Markdown, 250–450 chữ, có bảng/code)
    examples=[dict(title="...", md=r'''...'''), ...],     # ít nhất 3 ví dụ mẫu giải từng bước
    questions=[dict(id="bk-loop-001", level=1, ...), ...],   # ít nhất 45 câu
    exercises=[dict(id="bk-loop-e01", ...), ...],         # 3 bài lập trình mức 1, 2, 3 (có recap, example)
)

GENERATORS = [gen_tong_range, ...]     # ít nhất 4 hàm sinh câu hỏi
```

**`recap`** là bản ôn nhanh của cả chủ đề: định nghĩa, cú pháp, bảng so sánh, các bẫy. Viết để người
học đọc 3–5 phút là nhớ lại, không chép nguyên phần lý thuyết của ngày học.

**`examples`**: mỗi ví dụ là một câu hỏi kiểu đề thi kèm **cách suy luận từng bước** (bảng truy vết
biến, "bước 1… bước 2…"), kết thúc bằng đáp án. Xếp từ dễ đến khó.

**`questions`**: cùng định dạng câu trắc nghiệm, thêm trường bắt buộc `level`:

| `level` | Ý nghĩa |
|---|---|
| 1 | Cơ bản: nhớ và hiểu khái niệm, đọc được đoạn code 2–4 dòng |
| 2 | Vận dụng: truy vết đoạn code 5–9 dòng, phân biệt hai khái niệm gần nhau |
| 3 | Nâng cao: kết hợp nhiều ý, bẫy tinh vi, tìm lỗi |

- id `bk-<chủ đề>-NNN` (3 chữ số). Ít nhất 45 câu, trong đó **ít nhất 20 câu lý thuyết**
  (`type="concept"`), mỗi mức ít nhất 8 câu. Riêng `ct`: ít nhất 36 câu, toàn `concept`.
- Câu lý thuyết hỏi đúng những gì slide dạy: định nghĩa, thuật ngữ, "phát biểu nào đúng/sai",
  "khi nào dùng", so sánh, thứ tự các bước, nguyên nhân của một lỗi, mục đích của một cú pháp.
  Diễn đạt đa dạng: hỏi xuôi, hỏi ngược ("phát biểu nào **sai**"), tình huống, điền thuật ngữ.
  Câu nào kiểm chứng được bằng chạy code thì thêm `check`.
- Không trùng ý với câu đã có trong ngày học và `reserve.py` của chủ đề đó: đổi góc hỏi, đổi tình
  huống, đổi số liệu. Bộ kiểm tra báo lỗi nếu trùng nguyên văn `q` + `code`.

**`exercises`**: 3 bài lập trình mới (mức 1, 2, 3), id `bk-<chủ đề>-eNN`, đủ `recap` và `example`.

### Hàm sinh câu hỏi (`GENERATORS`)

Mỗi hàm nhận `rng` (một `random.Random`) và trả về một câu hỏi có **số liệu ngẫu nhiên**, để mỗi
lần luyện là một câu khác:

```python
def gen_tong_range(rng):
    a = rng.randint(1, 4)
    b = a + rng.randint(3, 6)
    code = f"total = 0\nfor i in range({a}, {b}):\n    total += i\nprint(total)"
    dung = run(code)                                   # luôn CHẠY THẬT để lấy đáp án
    sai = [sum(range(a, b + 1)), sum(range(a + 1, b)), b - a, sum(range(a, b)) + 1, sum(range(b))]
    opts, ans = options(dung, sai)
    return dict(q="Đoạn code sau in ra gì?", code=code, options=opts, answer=ans, level=1,
                explain=f"`range({a}, {b})` sinh các số từ {a} đến {b - 1}, không gồm {b}; tổng là {dung}.")
```

- `run(code, stdin="")` chạy code và trả về output; ném ngoại lệ thì trả về `"Lỗi TênNgoạiLệ"`;
  không in gì thì trả về `"(không in gì)"`.
- `options(đúng, [các phương án nhiễu])` trả về `(options, answer)`; tự bỏ phương án nhiễu trùng
  nhau hoặc trùng đáp án, và báo lỗi nếu không còn đủ 3. Vì vậy hãy liệt kê **dư** phương án nhiễu
  (5–8 giá trị), mỗi giá trị ứng với một lỗi suy nghĩ có thật, tính bằng công thức từ số liệu.
- Trả về `q`, `options`, `answer`, `explain`, `level`; thêm `code` nếu có. `explain` phải dùng đúng
  số liệu của câu đó (dùng f-string).
- Chỉ dùng `rng` để lấy số ngẫu nhiên (không dùng `random` toàn cục, không phụ thuộc ngày giờ), để
  cùng một hạt giống luôn cho cùng một câu.
- Mỗi hàm phải cho ra **ít nhất 8 biến thể** khác nhau; nên đổi cả số liệu lẫn chi tiết (tên biến,
  toán tử, chiều so sánh) chứ không chỉ một con số.
- Ít nhất 4 hàm mỗi chủ đề, phủ các dạng "đoán kết quả" quan trọng nhất của chủ đề (chủ đề `file`,
  `lib`: ít nhất 2; `ct`: không cần).

Bộ kiểm tra chạy mỗi hàm với 40 hạt giống và chạy lại code của vài câu trong tiến trình riêng để
đối chiếu đáp án: `python tools/validate.py bank:<chủ đề>`.

## Bí kíp luyện rồng (`content/rong/`)

Bộ bài lập trình cơ bản "Bí kíp luyện rồng" (codefun.vn, chủ biên Hồ Đắc Phương), sách gốc viết cho C,
được chuyển sang Python và hiển thị ở mục *Luyện rồng*. `content/rong/parts.py` chứa thông tin nguồn
(`SOURCE`) và các phần của sách (`PARTS`, id `I`…`VII`). Bài nằm trong `content/rong/rNN.py`, xếp đúng
thứ tự trong sách:

```python
PROBLEMS = [
    dict(id="lr-004", num=4, part="I", topic="expr", level=1, mode="stdin",
         title="Số số hạng",
         statement=r'''
Cho số nguyên dương `N`. Hãy đếm xem có bao nhiêu số nguyên dương **lớn hơn** `(N - 1) / 2`
và **không vượt quá** `N`.

**Input:** một dòng chứa số nguyên `N` (1 ≤ N ≤ 50).

**Output:** một số nguyên là số lượng đếm được.
''',
         samples=1,
         starter=r'''
# Đọc N, đếm các số nguyên x thỏa (N - 1) / 2 < x <= N rồi in ra
''',
         solution=r'''
n = int(input())
dem = 0
for x in range(1, n + 1):
    if x > (n - 1) / 2:
        dem += 1
print(dem)
''',
         hints=["Viết thử với N = 9: (9 - 1) / 2 = 4, các số thỏa là 5, 6, 7, 8, 9, nên đáp án là 5.",
                "Duyệt x từ 1 đến N, đếm những x lớn hơn `(N - 1) / 2` (mẫu đếm: khởi tạo 0 trước vòng lặp).",
                "Không cần vòng lặp cũng được: các số thỏa là từ `(N - 1) // 2 + 1` đến N, nên có `N - (N - 1) // 2` số."],
         explain=r'''
Điều kiện `x > (N - 1) / 2` dùng phép chia thực nên đúng cả khi N chẵn (N = 10 → 4.5 → các số 5..10).
Cách dùng công thức `N - (N - 1) // 2` nhanh hơn, nhưng cần chú ý: phép `//` của Python làm tròn
**xuống** (`-1 // 2 == -1`) còn phép chia số nguyên của C làm tròn **về 0**; ở đây N ≥ 1 nên hai cách
cho cùng kết quả.
''',
         tests=[dict(stdin="9\n", stdout="5\n"),
                dict(stdin="10\n", stdout="6\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="2\n"),
                dict(stdin="50\n", stdout="26\n")]),
]
```

| Trường | Ý nghĩa |
|---|---|
| `id`, `num` | `lr-NNN` với NNN là **số thứ tự bài in trong sách** (phần thân sách, không phải số trong mục lục) |
| `part` | id phần trong `PARTS` (`I` nhập–xuất, `II` điều kiện, `III` vòng lặp, `IV` xâu, `V` mảng, `VI` đệ quy, `VII` toán) |
| `topic` | chủ đề của khóa học gần nhất với bài (`expr`, `io`, `cond`, `loop`, `while`, `list`, `dict`, `func`, `rec`, `algo`) |
| `level` | 1 dễ, 2 vừa, 3 khó (theo độ khó thật của bài, không theo vị trí) |
| `statement` | Đề **viết lại bằng lời của mình** cho Python: nhiệm vụ, `**Input:**`, `**Output:**`, giới hạn. Không chép ví dụ vào đề |
| `samples` | Số ví dụ của sách; các ví dụ này đặt **đầu** `tests` và được hiện thành bảng Input/Output dưới đề |
| `starter` | Vài dòng chú thích gợi khung bài (không được qua hết ca thử) |
| `solution` | Đáp án Python dễ đọc, đúng kiến thức của phần đó, có chú thích ngắn khi cần |
| `hints` | **Hướng tư duy**, 2–4 bước mở dần: hiểu đề bằng ví dụ → ý tưởng → cách cài đặt / bẫy |
| `explain` | Phân tích đáp án (Markdown, 2–6 câu): vì sao đúng, trường hợp biên, lỗi hay gặp, cách khác |
| `tests` | Ít nhất 5 ca `dict(stdin=..., stdout=...)`: ví dụ của sách trước, sau đó ca biên và ca dễ sai |

Kiểm tra: `python tools/validate.py rong` (hoặc `rong:r03` cho một tệp).
