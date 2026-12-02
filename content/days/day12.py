DAY = dict(
    day=12,
    theory=[
        dict(h="Từ vấn đề đến code", md=r'''
**Vấn đề** là một khó khăn, khác biệt hay thách thức cần giải pháp. **Tư duy giải quyết vấn đề**
là quá trình hiểu vấn đề, khám phá các giải pháp khả thi và thiết kế thuật toán rõ ràng, từng bước
để giải quyết. Slide Bài 1 tóm lại thành một chuỗi:

```text
Vấn đề  →  Giải pháp  →  Thuật toán  →  Code
```

| Bước | Là gì | Ví dụ: tìm bạn cao điểm nhất lớp |
|---|---|---|
| **Vấn đề** | Tình huống cần giải quyết | Lớp có 60 bạn, cần biết ai cao điểm nhất |
| **Giải pháp** | Cách tiếp cận để đạt mục tiêu | Xem lần lượt từng điểm, luôn nhớ điểm cao nhất đã thấy |
| **Thuật toán** | Các bước giải rõ ràng | 1. Coi bạn đầu là cao nhất. 2. Gặp bạn điểm cao hơn thì nhớ bạn đó. 3. Hết danh sách thì in tên |
| **Code** | Thuật toán được viết bằng ngôn ngữ lập trình để máy thực hiện | Các bước trên viết bằng `for` và `if` |

Giải pháp mới là **ý tưởng**; thuật toán là ý tưởng đó viết thành các bước đủ rõ để làm theo mà
không phải nghĩ thêm.

Vì sao cần máy tính? Bảng so sánh của slide:

| Khía cạnh | Con người | Máy tính |
|---|---|---|
| Sáng tạo | Trực giác | Không sáng tạo |
| Quy mô | Vấn đề nhỏ | Dữ liệu lớn |
| Tốc độ | Chậm | Rất nhanh |
| Độ chính xác | Dễ sai | Luôn đúng |

Con người nghĩ ra lời giải, máy tính thực hiện lời giải đó nhanh và chính xác. Vì thế slide Bài 2
viết "Lập trình > gõ code": lập trình chỉ là công cụ để "bảo" máy tính thực thi lời giải.
'''),
        dict(h="Bốn kỹ năng của tư duy tính toán", md=r'''
**Tư duy tính toán** (Computational Thinking) là cách tiếp cận giải quyết vấn đề bằng cách dùng
các khái niệm trong Khoa học máy tính để thiết kế giải pháp. Nó gồm 4 kỹ năng cốt lõi:

| Kỹ năng | Ý nghĩa | Ví dụ trong slide |
|---|---|---|
| Phân rã (Decomposition) | Chia vấn đề lớn thành các phần nhỏ, dễ quản lý | Tính diện tích hình chữ nhật: nhập dài và rộng, tính, hiển thị |
| Nhận dạng mẫu (Pattern Recognition) | Tìm sự lặp lại, điểm chung, quy luật | In các số chẵn từ 1 đến 10: quy luật "chia hết cho 2" |
| Trừu tượng hóa (Abstraction) | Tập trung vào chi tiết quan trọng, bỏ qua phần không cần | Hàm `add_numbers(a, b)`: chỉ quan tâm kết quả `a + b` |
| Thiết kế thuật toán (Algorithm Design) | Tạo quy trình từng bước để giải quyết vấn đề | Tìm số lớn nhất trong danh sách bằng `find_max` |

Ví dụ xuyên suốt của Bài 2 (in lời chào tới 3 người) cho thấy ba kỹ năng sau nối tiếp nhau:

```python
print("Hello, An!")       # ba dòng chỉ khác nhau ở tên -> NHẬN DẠNG MẪU
print("Hello, Bình!")
print("Hello, Chi!")

def greet(name):          # gom mẫu chung vào một hàm -> TRỪU TƯỢNG HÓA
    print("Hello, " + name + "!")

greet("An")               # gọi greet 3 lần với 3 tên -> THIẾT KẾ THUẬT TOÁN
greet("Bình")
greet("Chi")
```

1. **Nhận dạng mẫu**: ba lệnh `print` chỉ khác nhau cái tên.
2. **Trừu tượng hóa**: phần giống nhau gom vào hàm `greet`, phần khác nhau thành tham số `name`.
   Người gọi chỉ cần biết hàm *làm gì*, không cần biết bên trong viết ra sao.
3. **Thiết kế thuật toán**: quy trình giải là gọi `greet` lần lượt với từng tên.

Còn việc chia "chương trình quản lý sinh viên" thành thêm, liệt kê, tìm theo mã, xoá là **phân rã**.

> ⚠️ Dễ nhầm nhận dạng mẫu với trừu tượng hóa: *nhận ra* điểm chung là nhận dạng mẫu, còn *gom*
> điểm chung đó vào một hàm và giấu chi tiết đi là trừu tượng hóa.
'''),
        dict(h="Lập trình là gì? Ba cách chạy code", md=r'''
Lập trình là: cho một tập lệnh và một nhiệm vụ, viết chuỗi lệnh để thực hiện nhiệm vụ đó. Scratch
dùng khối lệnh kéo thả, Python dùng câu lệnh văn bản, nhưng quy trình giống nhau:

1. **Viết code**: sắp xếp các lệnh theo thứ tự đúng.
2. **Kiểm tra code**: chạy thử để xem kết quả.
3. **Debug**: tìm lỗi, sửa lỗi, kiểm thử lại cho tới khi chương trình hoàn thiện.

Chương trình chạy không báo lỗi mà kết quả sai thì vẫn chưa xong: phải debug rồi kiểm tra lại.

Làm thế nào để viết được? Nghĩ theo ngôn ngữ lập trình: chia nhiệm vụ thành các bước nhỏ, và lặp
lại cho đến khi mỗi bước viết được bằng một lệnh.

Ba cách chạy code Python mà slide nêu:

| Cách | Thao tác |
|---|---|
| Chế độ tương tác | Gõ `python` trong Terminal/PowerShell, nhập từng lệnh sau `>>>`, thoát bằng `quit()` |
| Import module | Trong chế độ tương tác gõ `import add` để chạy tệp `add.py` |
| Chạy file script | Gõ `python add.py` |

Chế độ tương tác chạy **từng lệnh** ngay khi bạn nhấn Enter, và gõ tên biến là thấy ngay giá trị.
Chạy script thì chạy **cả tệp** và chỉ hiện ra những gì bạn `print`. Để ý `import add` viết tên
tệp **không kèm đuôi `.py`**.

Nếu chưa cài Python có thể dùng IDE online hoặc Google Colab.
'''),
        dict(h="AI là trợ lý: prompt và công cụ", md=r'''
**Prompt** (câu lệnh) là đầu vào hoặc chỉ dẫn bạn đưa cho AI để định hướng phản hồi: câu hỏi, phát
biểu hay mã nguồn. AI hỗ trợ được cả 4 bước tư duy tính toán và có thể sinh code, gợi ý code,
giải thích code, gỡ lỗi, sinh tài liệu, làm trợ giảng. Nhưng AI **không thay thế tư duy phản biện**.

Chiến lược viết prompt gồm 4 thành phần:

| Thành phần | Trả lời câu hỏi | Ví dụ |
|---|---|---|
| Vai trò | AI đóng vai ai? | "Hãy đóng vai chuyên gia Python…" |
| Mục tiêu | Cần làm việc gì? | "…giải thích vòng lặp for…" |
| Quy tắc | Theo ràng buộc nào? | "…chỉ dùng ví dụ đơn giản." |
| Đối tượng | Viết cho ai đọc? | "…cho người mới học." |

Prompt quá ngắn như "lập trình đếm từ" cho kết quả kém, vì AI phải tự đoán tên hàm, đầu vào và đầu
ra. Prompt tốt nêu rõ yêu cầu: "Viết hàm `count_words` có đầu vào là một chuỗi và trả về số từ
trong chuỗi đó."

Các kỹ thuật prompt được nhắc tới:

| Kỹ thuật | Cách làm |
|---|---|
| Zero-shot | Chỉ nêu yêu cầu, không kèm ví dụ mẫu |
| One-shot | Kèm **một** ví dụ mẫu (một cặp đầu vào và đầu ra mong muốn) |
| Few-shot | Kèm **vài** ví dụ mẫu |
| Đóng vai | Giao cho AI một vai trò |
| Chuỗi suy nghĩ | Yêu cầu AI suy luận từng bước rồi mới trả lời |

So sánh hai công cụ:

| | ChatGPT | GitHub Copilot |
|---|---|---|
| Định dạng | Chat hỏi–đáp theo prompt | Tích hợp trong IDE (VS Code), gợi ý khi bạn đang gõ |
| Tốt nhất cho | Động não ý tưởng, giải thích | Tăng tốc hoàn thiện mã lệnh |
| Thế mạnh | Linh hoạt, giải thích chi tiết | Tốc độ, nhận biết ngữ cảnh dự án |
'''),
        dict(h="Cạm bẫy của AI và cách dùng có trách nhiệm", md=r'''
| Cạm bẫy | Ví dụ trong slide |
|---|---|
| Quên trường hợp biên | Hàm tìm max chạy đúng với dữ liệu thường nhưng sai với list rỗng |
| Không hiệu quả | Hàm loại bỏ trùng lặp đúng chức năng nhưng chạy O(n²) |
| Rủi ro bảo mật | Hàm chạy lệnh hệ thống từ input người dùng có thể chạy cả lệnh xoá dữ liệu |
| Thiên kiến dữ liệu | AI học theo mẫu lỗi, thói quen cũ |
| Ảo giác | AI bịa ra hàm, thư viện, khái niệm không tồn tại; code đúng cú pháp nhưng sai logic |

Cả năm cạm bẫy đều cho ra code **trông đúng và thường vẫn chạy được**. Vì vậy **không tin AI
100%**. Sau khi nhận code từ AI, tự hỏi:

- Chạy được chưa?
- Chạy đúng với mọi trường hợp không? (bắt lỗi quên trường hợp biên)
- Có cách tốt hơn không? (bắt code không hiệu quả)
- Mình hiểu tất cả các dòng lệnh chưa?

Bạn là người soát cuối cùng.

**4 quy tắc vàng:**

- *Minh bạch*: ghi nhận khi dùng AI.
- *Trách nhiệm*: bạn chịu trách nhiệm cuối.
- *Hiểu biết*: hiểu rồi mới dùng.
- *Trung thực học thuật*: theo quy định khóa học. Đề cấm dùng AI thì ghi nguồn đầy đủ vẫn là vi phạm.

Hai cách dùng AI, mỗi cột đọc từ trên xuống như một quy trình:

| Chủ động (cộng tác với AI) | Thụ động (để AI làm "ông chủ") |
|---|---|
| Phân tích đề bài | Viết prompt |
| Viết prompt để nhận hướng dẫn | Dán vào ChatGPT |
| Tự tay lập trình | Copy kết quả |
| Khi có lỗi, hỏi AI để hiểu và tự sửa | Nộp bài |

Bốn dấu hiệu phụ thuộc AI (mắc từ 2 dấu hiệu trở lên là cần cảnh giác): cắt dán mà không hiểu; hỏi
ngay AI khi cần debug; không giải thích nổi code mình dùng; điểm cao nhưng "rỗng" nền tảng.
'''),
        dict(h="Áp dụng: phân rã một đề bài dài", md=r'''
Đề thi lập trình thường dài. Đừng viết một khối code từ đầu đến cuối; hãy dùng chính 4 kỹ năng trên.
Ví dụ một đề chấm trắc nghiệm: cho đáp án và bài làm của nhiều thí sinh, in số câu đúng của từng
người và người cao điểm nhất.

1. **Phân rã**: gạch chân input và output, rồi chia việc thành các bước nhỏ (đọc dữ liệu, xử lý
   một phần tử, tổng hợp, in kết quả). Với đề trên: đọc đáp án, chấm **một** bài, lặp qua các thí
   sinh, in tổng kết.
2. **Nhận dạng mẫu**: bước nào giống bài đã làm? "Đếm theo nhóm" là dict tích luỹ; "tìm lớn nhất"
   là giữ kỷ lục trong vòng lặp; "lọc" là comprehension có `if`. Ở đề trên, "người cao điểm nhất"
   là mẫu giữ kỷ lục.
3. **Trừu tượng hóa**: mỗi bước nhỏ thành một hàm có tên rõ nghĩa và đặc tả một dòng. Khi gọi hàm,
   bạn chỉ cần nhớ nó *làm gì*, không cần nhớ *làm thế nào*.
4. **Thiết kế thuật toán**: viết các bước bằng chú thích trước, rồi mới điền code; thử từng hàm
   với ca thường và ca biên.

```python
def cham(bai_lam, dap_an):
    """Trả về số câu đúng của một bài làm."""
    ...                      # hàm nhỏ, viết và thử riêng được

# 1. Đọc đáp án và số thí sinh
# 2. Với mỗi thí sinh: chấm bằng cham(), in kết quả, cập nhật người cao điểm nhất
# 3. In phần tổng kết
```

Khung này chưa có dòng xử lý nào nhưng đã cho thấy toàn bộ lời giải; việc còn lại là điền từng phần.

Ba bài lập trình hôm nay đều theo cách này: đề dài hơn thường lệ, nhưng mỗi bước chỉ là một mẫu bạn đã luyện.
'''),
    ],
    pitfalls=[
        r'''Đừng nhầm **phân rã** với **trừu tượng hóa**: phân rã là *chia nhỏ* vấn đề; trừu tượng hóa là *bỏ bớt chi tiết không cần*, chỉ giữ phần cốt yếu (ví dụ gom mẫu chung vào một hàm).''',
        r'''**Nhận dạng mẫu** là *phát hiện* điểm chung hay quy luật; còn *viết ra các bước giải* mới là thiết kế thuật toán.''',
        r'''Tư duy tính toán không đồng nghĩa với gõ code: nó là kỹ năng phân tích và giải quyết vấn đề, lập trình chỉ là công cụ để máy thực thi lời giải.''',
        r'''AI có thể **ảo giác**: bịa ra hàm hay thư viện không tồn tại, hoặc viết code đúng cú pháp nhưng sai logic. Luôn chạy thử với cả ca biên trước khi tin.''',
        r'''Prompt quá ngắn ("lập trình đếm từ") cho kết quả kém. Prompt tốt nêu rõ tên hàm, đầu vào, đầu ra, và nếu cần thì thêm vai trò, quy tắc, đối tượng.''',
        r'''Dùng AI kiểu thụ động (viết prompt, dán, copy, nộp) cho điểm cao nhưng "rỗng" nền tảng; trong bài thi offline sẽ không có AI bên cạnh.''',
        r'''Lời khuyên của học phần: **không** code trước khi nghĩ. Với đề dài, viết các bước bằng chú thích rồi mới điền code.''',
    ],
    quiz=[
        dict(id="d12-q01", topic="ct", type="concept",
             q="Khi làm chương trình quản lý sinh viên, bạn chia nó thành các chức năng: thêm sinh viên, liệt kê, tìm theo mã, xoá sinh viên. Đây là kỹ năng nào của tư duy tính toán?",
             options=["Phân rã (Decomposition)", "Nhận dạng mẫu (Pattern Recognition)", "Trừu tượng hóa (Abstraction)", "Thiết kế thuật toán (Algorithm Design)"],
             answer=0,
             explain=r'''Phân rã là bẻ nhỏ vấn đề lớn thành các phần nhỏ, dễ xử lý. Đây đúng là ví dụ "CT với AI (1)" trong slide Bài 2.'''),
        dict(id="d12-q02", topic="ct", type="concept",
             q="Bạn nhận ra ba dòng `print(\"Hello, An!\")`, `print(\"Hello, Bình!\")`, `print(\"Hello, Chi!\")` có cùng một khuôn, chỉ khác nhau ở tên. Việc phát hiện ra điểm chung này là kỹ năng nào?",
             options=["Nhận dạng mẫu (Pattern Recognition)", "Phân rã (Decomposition)", "Trừu tượng hóa (Abstraction)", "Thiết kế thuật toán (Algorithm Design)"],
             answer=0,
             explain=r'''Nhận dạng mẫu là tìm điểm giống nhau, xu hướng, quy luật. Ở đây mẫu chung là `print("Hello, [tên]!")` lặp lại, chỉ khác tên.'''),
        dict(id="d12-q03", topic="ct", type="concept",
             q="Tiếp theo, bạn viết hàm `greet(name)` để xử lý mẫu chung đó. Người gọi chỉ cần biết hàm in lời chào, không cần biết bên trong viết thế nào. Đây là kỹ năng nào?",
             options=["Trừu tượng hóa (Abstraction)", "Nhận dạng mẫu (Pattern Recognition)", "Phân rã (Decomposition)", "Thiết kế thuật toán (Algorithm Design)"],
             answer=0,
             explain=r'''Trừu tượng hóa là tập trung vào phần cốt yếu và bỏ qua chi tiết không cần. Slide Bài 2 dùng chính hàm `greet(name)` để minh họa bước này.'''),
        dict(id="d12-q04", topic="ct", type="concept",
             q="Để tìm số lớn nhất, bạn viết ra quy trình: gán `max_num` bằng phần tử đầu; duyệt từng phần tử; phần tử nào lớn hơn thì cập nhật `max_num`; cuối cùng trả về `max_num`. Đây là kỹ năng nào?",
             options=["Thiết kế thuật toán (Algorithm Design)", "Nhận dạng mẫu (Pattern Recognition)", "Trừu tượng hóa (Abstraction)", "Phân rã (Decomposition)"],
             answer=0,
             explain=r'''Thiết kế thuật toán là tạo quy trình từng bước để giải quyết vấn đề. Hàm `find_max` là ví dụ của slide Bài 1 cho kỹ năng này.'''),
        dict(id="d12-q05", topic="ct", type="concept",
             q="Theo slide Bài 1, giải quyết vấn đề với tư duy tính toán đi theo chuỗi nào?",
             options=["Vấn đề → Giải pháp → Thuật toán → Code",
                      "Vấn đề → Code → Thuật toán → Giải pháp",
                      "Code → Vấn đề → Giải pháp → Thuật toán",
                      "Vấn đề → Thuật toán → Giải pháp → Code"], answer=0,
             explain=r'''Hiểu vấn đề trước, tìm cách tiếp cận (giải pháp), cụ thể hóa thành các bước rõ ràng (thuật toán), cuối cùng mới viết code. Code luôn đứng cuối: đừng code trước khi nghĩ.'''),
        dict(id="d12-q06", topic="ct", type="concept",
             q="Theo bảng so sánh trong slide Bài 1, đâu là thế mạnh của **con người** so với máy tính?",
             options=["Sáng tạo, có trực giác", "Xử lý dữ liệu lớn", "Tốc độ rất nhanh", "Độ chính xác: luôn đúng"], answer=0,
             explain=r'''Bảng của slide: con người có trực giác sáng tạo nhưng chỉ xử lý vấn đề nhỏ, chậm, dễ sai. Máy tính không sáng tạo nhưng xử lý dữ liệu lớn, rất nhanh, luôn đúng.'''),
        dict(id="d12-q07", topic="ct", type="concept",
             q="Cách nào sau đây **không** nằm trong 3 cách chạy code Python mà slide Bài 1 nêu?",
             options=["Biên dịch chương trình thành tệp `.exe` rồi mới chạy",
                      "Chế độ tương tác: gõ `python` rồi nhập từng lệnh",
                      "Import module: `import add`",
                      "Chạy file script: `python add.py`"], answer=0,
             explain=r'''Ba cách trong slide là chế độ tương tác, import module và chạy file script. Python không yêu cầu biên dịch ra tệp `.exe` trước khi chạy.'''),
        dict(id="d12-q08", topic="ct", type="concept",
             q="Theo chiến lược prompt của slide Bài 2, prompt nào dưới đây tốt nhất?",
             options=["Viết hàm `count_words` có đầu vào là một chuỗi và trả về số từ trong chuỗi đó",
                      "lập trình đếm từ",
                      "đếm từ python",
                      "Code giúp mình bài này với"], answer=0,
             explain=r'''Prompt tốt nêu rõ yêu cầu: tên hàm, đầu vào, đầu ra. Ba prompt còn lại quá ngắn và lỏng lẻo; "lập trình đếm từ" chính là ví dụ prompt kém trong slide.'''),
        dict(id="d12-q09", topic="ct", type="concept",
             q="Xét prompt: \"Hãy đóng vai chuyên gia Python, giải thích vòng lặp for, chỉ dùng ví dụ đơn giản, cho người mới học.\" Cụm \"chỉ dùng ví dụ đơn giản\" ứng với thành phần nào của chiến lược prompt?",
             options=["Quy tắc", "Vai trò", "Mục tiêu", "Đối tượng"], answer=0,
             explain=r'''Bốn thành phần: Vai trò ("đóng vai chuyên gia Python"), Mục tiêu ("giải thích vòng lặp for"), Quy tắc ("chỉ dùng ví dụ đơn giản"), Đối tượng ("cho người mới học").'''),
        dict(id="d12-q10", topic="ct", type="concept",
             q="AI trả lời bạn bằng một hàm thư viện nghe rất hợp lý nhưng thực tế không tồn tại. Slide Bài 2 gọi hiện tượng này là gì?",
             options=["Ảo giác", "Thiên kiến dữ liệu", "Rủi ro bảo mật", "Quên trường hợp biên"], answer=0,
             explain=r'''Ảo giác: AI bịa ra hàm, thư viện, khái niệm không có. Thiên kiến dữ liệu là học theo mẫu lỗi hay thói quen cũ. Cách phòng: luôn kiểm chứng kết quả AI tạo ra.'''),
        dict(id="d12-q11", topic="ct", type="concept",
             q="Bạn nhờ AI \"viết hàm tìm max trong list\". Hàm chạy đúng với `[3, 9, 2]` nhưng báo lỗi với `[]`. Đây là cạm bẫy nào trong slide?",
             options=["Quên trường hợp biên", "Không hiệu quả", "Rủi ro bảo mật", "Thiên kiến dữ liệu"], answer=0,
             explain=r'''Code chạy được với dữ liệu thường nhưng sai ở trường hợp biên (ví dụ danh sách rỗng) là "Ví dụ 1" trong phần cạm bẫy. "Không hiệu quả" là khi code đúng nhưng chậm, như khử trùng lặp O(n²).'''),
        dict(id="d12-q12", topic="ct", type="concept",
             q="Đâu **không** phải là một trong 4 quy tắc vàng dùng AI có trách nhiệm?",
             options=["Tốc độ: nộp bài càng nhanh càng tốt",
                      "Minh bạch: ghi nhận khi dùng AI",
                      "Trách nhiệm: bạn chịu trách nhiệm cuối",
                      "Hiểu biết: hiểu rồi mới dùng"], answer=0,
             explain=r'''Bốn quy tắc vàng là Minh bạch, Trách nhiệm, Hiểu biết và Trung thực học thuật. Không có quy tắc nào về tốc độ.'''),
        dict(id="d12-q13", topic="ct", type="concept",
             q="Theo slide, cách dùng AI nào là **chủ động**?",
             options=["Tự phân tích đề, tự tay lập trình, khi có lỗi thì hỏi AI để hiểu rồi tự sửa",
                      "Viết prompt, dán vào ChatGPT, copy kết quả rồi nộp bài",
                      "Gặp lỗi là hỏi ngay AI, chưa cần đọc thông báo lỗi",
                      "Dùng code AI sinh ra dù không giải thích được từng dòng"], answer=0,
             explain=r'''Chủ động: phân tích đề bài, viết prompt để nhận hướng dẫn, tự tay lập trình, khi có lỗi thì hỏi AI để hiểu và tự sửa. Các phương án còn lại là cách dùng thụ động hoặc dấu hiệu phụ thuộc AI.'''),
        dict(id="d12-q14", topic="ct", type="concept",
             q="Theo slide Bài 2, GitHub Copilot khác ChatGPT chủ yếu ở điểm nào?",
             options=["Copilot tích hợp trong trình soạn thảo, gợi ý code theo ngữ cảnh khi đang gõ; ChatGPT là dạng hỏi–đáp, mạnh về giải thích và động não ý tưởng",
                      "Copilot chỉ dùng để giải thích lỗi, còn ChatGPT chỉ dùng để sinh code",
                      "Code do Copilot gợi ý không cần kiểm chứng vì nó hiểu ngữ cảnh dự án",
                      "ChatGPT chạy bên trong VS Code, còn Copilot chỉ chạy trên trình duyệt"], answer=0,
             explain=r'''Bảng so sánh của slide: ChatGPT là chat, tốt cho động não và giải thích; Copilot tích hợp trong IDE, tốt cho tăng tốc hoàn thiện mã, mạnh về tốc độ và nhận biết ngữ cảnh. Gợi ý của công cụ nào cũng phải kiểm chứng.'''),
        dict(id="d12-q15", topic="ct", type="concept",
             q="Sau khi AI sinh code, câu hỏi nào **không** nằm trong danh sách tự kiểm chứng của slide?",
             options=["Code này có dài hơn 50 dòng không?",
                      "Chạy được chưa?",
                      "Chạy đúng với mọi trường hợp không?",
                      "Mình hiểu tất cả các dòng lệnh chưa?"], answer=0,
             explain=r'''Bốn câu hỏi kiểm chứng: Chạy được chưa? Chạy đúng với mọi trường hợp không? Có cách tốt hơn không? Mình hiểu tất cả các dòng lệnh chưa? Độ dài code không phải tiêu chí.'''),
        dict(id="d12-q16", topic="ct", type="concept",
             q="Dấu hiệu nào cho thấy bạn đang **phụ thuộc** vào AI, theo slide Bài 2?",
             options=["Không giải thích nổi đoạn code mình vừa dùng",
                      "Tự debug trước, bí quá mới hỏi AI để hiểu lỗi",
                      "Ghi rõ đoạn nào trong bài do AI gợi ý",
                      "Chạy thử code AI sinh ra với nhiều trường hợp"], answer=0,
             explain=r'''Bốn dấu hiệu phụ thuộc: cắt dán mà không hiểu, hỏi ngay AI khi cần debug, không giải thích nổi code mình dùng, điểm cao nhưng "rỗng" nền tảng. Ba phương án còn lại là cách dùng chủ động, minh bạch và có kiểm chứng.'''),
    ],
    exercises=[
        dict(id="d12-e01", topic="dict", level=1, mode="function",
             title="Tính tiền giỏ hàng",
             recap=r'''
**Phân rã** là chia bài toán thành các bước nhỏ, mỗi bước ứng với một mẫu đã học.

- Duyệt dictionary: `for key, value in d.items()` lấy cả key lẫn value.
- Tra cứu an toàn: `d.get(key, 0)` trả về `0` khi key không có, không gây `KeyError`.
- **Mẫu tích luỹ**: khởi tạo biến tổng bằng `0` ngoài vòng lặp, cộng dồn trong vòng lặp.
''',
             example=r'''
Tính tổng calo của một bữa ăn (list tên món) theo bảng calo; món lạ tính là 0:

```python
def tong_calo(bua_an, bang_calo):
    tong = 0                               # biến tích luỹ
    for mon in bua_an:                     # duyệt từng món
        tong += bang_calo.get(mon, 0)      # tra bảng, không có thì 0
    return tong

bang = {"cơm": 200, "trứng": 80}
print(tong_calo(["cơm", "trứng", "kem"], bang))    # 280
```

Bài dưới đây có cùng ba bước, chỉ khác là giỏ hàng cũng là dictionary nên mỗi món có thêm số lượng.
''',
             statement=r'''
Một cửa hàng văn phòng phẩm lưu **bảng giá** bằng dictionary (tên món → đơn giá) và mỗi **giỏ
hàng** cũng là một dictionary (tên món → số lượng).

Viết hàm `tong_tien(gio_hang, bang_gia)` trả về tổng số tiền phải trả. Món nào trong giỏ mà
**không có trong bảng giá** thì bỏ qua (coi như 0 đồng).

Ví dụ:

```python
bang_gia = {"bút": 5000, "vở": 12000, "thước": 8000}
print(tong_tien({"bút": 3, "vở": 2}, bang_gia))     # 3*5000 + 2*12000 = 39000
print(tong_tien({"tẩy": 4}, bang_gia))              # 0
```

Trước khi code, hãy tự phân rã: (1) duyệt từng món trong giỏ, (2) tra đơn giá, (3) cộng dồn.
Mỗi bước là mẫu nào bạn đã học?
''',
             starter=r'''
def tong_tien(gio_hang, bang_gia):
    """Trả về tổng tiền của giỏ hàng theo bảng giá.

    Tham số:
        gio_hang (dict): tên món -> số lượng (số nguyên >= 0).
        bang_gia (dict): tên món -> đơn giá.
    Trả về:
        số: tổng tiền; món không có trong bang_gia được tính 0 đồng.
    """
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def tong_tien(gio_hang, bang_gia):
    """Trả về tổng tiền của giỏ hàng theo bảng giá."""
    tong = 0                                        # biến tích luỹ
    for mon, so_luong in gio_hang.items():          # (1) duyệt từng món
        don_gia = bang_gia.get(mon, 0)              # (2) tra giá, không có thì 0
        tong += so_luong * don_gia                  # (3) cộng dồn
    return tong
''',
             hints=[r'''Duyệt cả tên món lẫn số lượng bằng `for mon, so_luong in gio_hang.items():`.''',
                    r'''Tra giá an toàn: `bang_gia.get(mon, 0)` trả về 0 khi món không có trong bảng giá, tránh `KeyError`.''',
                    r'''Đây là mẫu tích luỹ: `tong = 0` trước vòng lặp, `tong += so_luong * don_gia` trong vòng lặp, `return tong` sau vòng lặp.'''],
             tests=[dict(call='tong_tien({"bút": 3, "vở": 2}, {"bút": 5000, "vở": 12000, "thước": 8000})', expect="39000"),
                    dict(call='tong_tien({}, {"bút": 5000})', expect="0"),
                    dict(call='tong_tien({"tẩy": 4}, {"bút": 5000})', expect="0"),
                    dict(call='tong_tien({"bút": 1, "tẩy": 2, "vở": 1}, {"bút": 5000, "vở": 12000})', expect="17000"),
                    dict(call='tong_tien({"sách": 2}, {"sách": 45500.5})', expect="91001.0"),
                    dict(call='tong_tien({"a": 0, "b": 10}, {"a": 100, "b": 1})', expect="10")]),
        dict(id="d12-e02", topic="list", level=2, mode="function",
             title="Quản lý dữ liệu lớp học",
             recap=r'''
Dữ liệu dạng "nhiều bản ghi" thường lưu bằng **list các dict**: mỗi dict là một bản ghi, truy cập
bằng `ds[i]["key"]` hoặc `for banghi in ds`.

**Mẫu tìm kiếm**: duyệt từng bản ghi, gặp bản ghi khớp thì `return` ngay; duyệt hết mà không thấy
thì `return None` **sau** vòng lặp.

Khi đã phân rã thành nhiều hàm, hàm sau nên **gọi lại** hàm trước thay vì viết lại. List là kiểu
khả biến nên hàm `append` vào list được truyền vào thì bên ngoài cũng thấy.
''',
             example=r'''
Thư viện là list các dict `{"ma": ..., "con": ...}` (số cuốn còn lại). Viết hai hàm tìm sách và cho mượn:

```python
def tim_sach(thu_vien, ma):
    for sach in thu_vien:
        if sach["ma"] == ma:
            return sach            # thấy thì trả về ngay
    return None                    # duyệt hết mà không thấy

def cho_muon(thu_vien, ma):
    sach = tim_sach(thu_vien, ma)  # dùng lại hàm tìm
    if sach is None or sach["con"] == 0:
        return False
    sach["con"] -= 1               # sửa bản ghi ngay trong list
    return True

tv = [{"ma": "B1", "con": 1}]
print(cho_muon(tv, "B1"), cho_muon(tv, "B1"), cho_muon(tv, "B9"))   # True False False
```
''',
             statement=r'''
Đây là "Thử thách tích hợp" của slide Bài 8. Lớp học được lưu bằng **list các dict**, mỗi dict là
một sinh viên với ba key `"ma"`, `"ten"`, `"diem"`:

```python
lop = [{"ma": "S001", "ten": "An", "diem": 9.0},
       {"ma": "S002", "ten": "Bình", "diem": 8.5}]
```

Bài toán được phân rã thành ba hàm. Hãy viết cả ba:

1. `tim_theo_ma(lop, ma)`: trả về dict của sinh viên có mã `ma`, hoặc `None` nếu không có.
2. `them_sinh_vien(lop, ma, ten, diem)`: nếu mã chưa tồn tại thì thêm sinh viên mới vào **cuối**
   `lop` và trả về `True`; nếu mã đã có thì **không thêm** và trả về `False`.
3. `diem_trung_binh(lop)`: trả về điểm trung bình của cả lớp; lớp rỗng trả về `0.0`.

Ví dụ:

```python
print(tim_theo_ma(lop, "S002"))                    # {'ma': 'S002', 'ten': 'Bình', 'diem': 8.5}
print(them_sinh_vien(lop, "S003", "Chi", 7.0))     # True  (lop giờ có 3 sinh viên)
print(them_sinh_vien(lop, "S001", "Dũng", 5.0))    # False (trùng mã S001)
print(diem_trung_binh(lop))                        # (9.0 + 8.5 + 7.0) / 3
```

Gợi ý: hàm 2 nên **gọi lại** hàm 1 để kiểm tra trùng mã. Đó chính là lợi ích của trừu tượng hóa.
''',
             starter=r'''
def tim_theo_ma(lop, ma):
    """Trả về dict sinh viên có mã `ma` trong list `lop`, hoặc None nếu không có."""
    # Viết code của bạn ở đây
    pass


def them_sinh_vien(lop, ma, ten, diem):
    """Thêm {"ma": ma, "ten": ten, "diem": diem} vào cuối lop nếu mã chưa có.

    Trả về True nếu thêm được, False nếu mã đã tồn tại (khi đó lop không đổi).
    """
    # Viết code của bạn ở đây
    pass


def diem_trung_binh(lop):
    """Trả về điểm trung bình của cả lớp; lớp rỗng trả về 0.0."""
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
def tim_theo_ma(lop, ma):
    """Trả về dict sinh viên có mã `ma` trong list `lop`, hoặc None nếu không có."""
    for sv in lop:
        if sv["ma"] == ma:
            return sv
    return None                 # duyệt hết mà không thấy


def them_sinh_vien(lop, ma, ten, diem):
    """Thêm {"ma": ma, "ten": ten, "diem": diem} vào cuối lop nếu mã chưa có.

    Trả về True nếu thêm được, False nếu mã đã tồn tại (khi đó lop không đổi).
    """
    if tim_theo_ma(lop, ma) is not None:      # dùng lại hàm đã viết
        return False
    lop.append({"ma": ma, "ten": ten, "diem": diem})
    return True


def diem_trung_binh(lop):
    """Trả về điểm trung bình của cả lớp; lớp rỗng trả về 0.0."""
    if len(lop) == 0:
        return 0.0
    tong = 0
    for sv in lop:
        tong += sv["diem"]
    return tong / len(lop)
''',
             hints=[r'''`tim_theo_ma`: duyệt `for sv in lop:`; gặp `sv["ma"] == ma` thì `return sv` ngay. `return None` đặt **sau** vòng lặp.''',
                    r'''`them_sinh_vien`: gọi `tim_theo_ma(lop, ma)`; nếu kết quả khác `None` thì trả về `False`, ngược lại `lop.append({...})` rồi trả về `True`.''',
                    r'''`diem_trung_binh`: xử lý lớp rỗng trước để tránh chia cho 0, sau đó dùng mẫu tích luỹ trên `sv["diem"]`.'''],
             tests=[dict(setup='lop = [{"ma": "S001", "ten": "An", "diem": 9.0}, {"ma": "S002", "ten": "Bình", "diem": 8.5}]',
                         call='tim_theo_ma(lop, "S002")', expect='{"ma": "S002", "ten": "Bình", "diem": 8.5}'),
                    dict(setup='lop = [{"ma": "S001", "ten": "An", "diem": 9.0}, {"ma": "S002", "ten": "Bình", "diem": 8.5}]',
                         call='tim_theo_ma(lop, "S999")', expect="None"),
                    dict(setup='lop = [{"ma": "S001", "ten": "An", "diem": 9.0}, {"ma": "S002", "ten": "Bình", "diem": 8.5}]',
                         call='them_sinh_vien(lop, "S003", "Chi", 7.0)', expect="True"),
                    dict(setup='lop = [{"ma": "S001", "ten": "An", "diem": 9.0}, {"ma": "S002", "ten": "Bình", "diem": 8.5}]',
                         call='them_sinh_vien(lop, "S003", "Chi", 7.0)', after="(len(lop), lop[-1])",
                         expect='(3, {"ma": "S003", "ten": "Chi", "diem": 7.0})'),
                    dict(setup='lop = [{"ma": "S001", "ten": "An", "diem": 9.0}, {"ma": "S002", "ten": "Bình", "diem": 8.5}]',
                         call='them_sinh_vien(lop, "S001", "Dũng", 5.0)', expect="False"),
                    dict(setup='lop = [{"ma": "S001", "ten": "An", "diem": 9.0}, {"ma": "S002", "ten": "Bình", "diem": 8.5}]',
                         call='them_sinh_vien(lop, "S001", "Dũng", 5.0)', after="len(lop)", expect="2"),
                    dict(setup='lop = [{"ma": "S001", "ten": "An", "diem": 9.0}, {"ma": "S002", "ten": "Bình", "diem": 8.5}]',
                         call="diem_trung_binh(lop)", expect="8.75"),
                    dict(call="diem_trung_binh([])", expect="0.0"),
                    dict(setup='lop = []\nthem_sinh_vien(lop, "A", "An", 6.0)\nthem_sinh_vien(lop, "B", "Ba", 9.0)\nthem_sinh_vien(lop, "A", "Trùng mã", 0.0)',
                         call="diem_trung_binh(lop)", expect="7.5")]),
        dict(id="d12-e03", topic="loop", level=3, mode="stdin",
             title="Chấm bài trắc nghiệm",
             recap=r'''
Đề dài thì **phân rã trước khi code**: đọc dữ liệu, xử lý từng dòng, in kết quả tổng hợp.

- So hai chuỗi cùng độ dài theo từng vị trí: `for i in range(len(a))` rồi so `a[i]` với `b[i]`.
- Đếm theo từng vị trí: tạo list bộ đếm `[0] * n`, tăng `dem[i] += 1`.
- Tìm lớn nhất và giữ phần tử **đứng trước** khi hoà: chỉ cập nhật khi `>` (không phải `>=`).
- `ds.index(min(ds))` cho vị trí **đầu tiên** của giá trị nhỏ nhất.
''',
             example=r'''
Mỗi dòng gồm tên và chuỗi điểm danh 5 buổi (`X` là có mặt). Đếm số người có mặt ở từng buổi:

```python
n = int(input())
co_mat = [0] * 5                       # co_mat[i] = số người có mặt buổi i
for k in range(n):
    ten, diem_danh = input().split()   # ví dụ: An XX-X-
    for i in range(5):
        if diem_danh[i] == "X":
            co_mat[i] += 1
print(co_mat)
print(co_mat.index(min(co_mat)) + 1)   # buổi vắng nhiều nhất, tính từ 1
```

Với input `2`, `An XX-X-`, `Binh X-XX-` chương trình in `[2, 1, 1, 2, 0]` rồi `5`.
''',
             statement=r'''
Viết chương trình chấm một bài kiểm tra trắc nghiệm cho cả lớp.

**Input:**

- Dòng 1: chuỗi đáp án, mỗi ký tự là đáp án của một câu, ví dụ `ABCDA` (đề có 5 câu).
- Dòng 2: số thí sinh `n` (`n` ≥ 1).
- `n` dòng tiếp theo: mỗi dòng gồm mã thí sinh và chuỗi bài làm, cách nhau một dấu cách. Chuỗi
  bài làm dài đúng bằng chuỗi đáp án; ký tự `-` nghĩa là bỏ trống câu đó.

**Output:**

- Với mỗi thí sinh, theo thứ tự nhập, một dòng `<mã>: <số câu đúng>/<tổng số câu>`.
- Một dòng `Cau kho nhat: <k>`, với `k` là số thứ tự (tính từ 1) của câu có **ít thí sinh làm đúng
  nhất**; nếu nhiều câu cùng ít nhất thì lấy câu có số thứ tự nhỏ nhất.
- Một dòng `Diem cao nhat: <mã>`, là mã thí sinh đúng nhiều câu nhất; nếu hòa thì lấy thí sinh
  đứng trước trong input.

Ví dụ, với input

```text
ABCDA
3
sv01 ABCDA
sv02 ABDD-
sv03 CBCDA
```

chương trình in ra

```text
sv01: 5/5
sv02: 3/5
sv03: 4/5
Cau kho nhat: 1
Diem cao nhat: sv01
```

Đề dài, nên hãy phân rã trước khi viết: một hàm `cham(bai_lam, dap_an)` trả về số câu đúng; một
list đếm số thí sinh làm đúng từng câu; hai biến giữ "kỷ lục" điểm cao nhất. Đọc dữ liệu bằng
`input()` **không kèm lời nhắc**.
''',
             starter=r'''
def cham(bai_lam, dap_an):
    """Trả về số câu đúng của bai_lam so với dap_an (hai chuỗi cùng độ dài)."""
    # Viết code của bạn ở đây
    pass


dap_an = input()
n = int(input())

# Viết phần còn lại ở đây
''',
             solution=r'''
def cham(bai_lam, dap_an):
    """Trả về số câu đúng của bai_lam so với dap_an (hai chuỗi cùng độ dài)."""
    dung = 0
    for i in range(len(dap_an)):
        if bai_lam[i] == dap_an[i]:
            dung += 1
    return dung


dap_an = input()
n = int(input())

so_cau = len(dap_an)
dung_theo_cau = [0] * so_cau      # dung_theo_cau[i] = số thí sinh làm đúng câu i
ma_cao_nhat = ""
diem_cao_nhat = -1                # nhỏ hơn mọi điểm có thể, để thí sinh đầu tiên luôn được ghi nhận

for k in range(n):
    ma, bai_lam = input().split()
    diem = cham(bai_lam, dap_an)
    print(f"{ma}: {diem}/{so_cau}")
    if diem > diem_cao_nhat:      # dùng > để khi hòa vẫn giữ thí sinh đứng trước
        diem_cao_nhat = diem
        ma_cao_nhat = ma
    for i in range(so_cau):
        if bai_lam[i] == dap_an[i]:
            dung_theo_cau[i] += 1

# index trả về vị trí đầu tiên của giá trị nhỏ nhất, đúng yêu cầu "số thứ tự nhỏ nhất"
kho_nhat = dung_theo_cau.index(min(dung_theo_cau)) + 1
print("Cau kho nhat:", kho_nhat)
print("Diem cao nhat:", ma_cao_nhat)
''',
             hints=[r'''Hàm `cham`: lặp theo chỉ số `for i in range(len(dap_an))` và đếm số vị trí mà `bai_lam[i] == dap_an[i]`.''',
                    r'''Tạo `dung_theo_cau = [0] * len(dap_an)`. Với mỗi thí sinh, câu nào đúng thì tăng phần tử tương ứng lên 1.''',
                    r'''Câu khó nhất: `dung_theo_cau.index(min(dung_theo_cau)) + 1`. Thí sinh cao điểm nhất: mẫu "giữ kỷ lục" với phép so sánh `>` (không phải `>=`) để ưu tiên người đứng trước.'''],
             tests=[dict(stdin="ABCDA\n3\nsv01 ABCDA\nsv02 ABDD-\nsv03 CBCDA\n",
                         stdout="sv01: 5/5\nsv02: 3/5\nsv03: 4/5\nCau kho nhat: 1\nDiem cao nhat: sv01\n"),
                    dict(stdin="A\n1\nx A\n", stdout="x: 1/1\nCau kho nhat: 1\nDiem cao nhat: x\n"),
                    dict(stdin="AB\n2\nu --\nv --\n", stdout="u: 0/2\nv: 0/2\nCau kho nhat: 1\nDiem cao nhat: u\n"),
                    dict(stdin="ABCD\n3\na ABCA\nb ABCB\nc ABCD\n",
                         stdout="a: 3/4\nb: 3/4\nc: 4/4\nCau kho nhat: 4\nDiem cao nhat: c\n"),
                    dict(stdin="DCBA\n2\nm DCBA\nn DCBA\n", stdout="m: 4/4\nn: 4/4\nCau kho nhat: 1\nDiem cao nhat: m\n"),
                    dict(stdin="ABC\n4\ns1 A-C\ns2 -BC\ns3 AB-\ns4 CBA\n",
                         stdout="s1: 2/3\ns2: 2/3\ns3: 2/3\ns4: 1/3\nCau kho nhat: 1\nDiem cao nhat: s1\n")]),
    ],
)
