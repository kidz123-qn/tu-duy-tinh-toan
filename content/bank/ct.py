BANK = dict(
    topic="ct",
    recap=r'''
**Học phần** (Bài 0). Mã UET.COM1050, dạy bằng Python. Đánh giá: hàng tuần 40% (quiz Canvas 10%,
10 bài test lập trình offline 30%), hai bài kiểm tra tiến độ 30% (lập trình, offline, không Internet),
thi cuối kỳ 30% (trắc nghiệm giấy). Giáo trình chính: slide và *Think Python* (Allen Downey).
Slide khuyên **nên** tự gõ code, học từ ví dụ, kiểm thử và gỡ lỗi, dùng AI để hỏi gợi ý;
**không nên** phụ thuộc AI, chỉ xem slide, sợ sai, code trước khi nghĩ.

**Vấn đề** là khó khăn, khác biệt hay thách thức cần giải pháp. Giải quyết vấn đề đi theo chuỗi
**Vấn đề → Giải pháp → Thuật toán → Code**.

**Tư duy tính toán** là cách giải quyết vấn đề bằng các khái niệm của Khoa học máy tính, gồm 4 kỹ năng:

| Kỹ năng | Ý nghĩa | Ví dụ trong slide |
|---|---|---|
| Phân rã | Chia vấn đề lớn thành phần nhỏ, dễ quản lý | Diện tích hình chữ nhật: nhập → tính → in |
| Nhận dạng mẫu | Tìm điểm lặp lại, quy luật chung | In các số chẵn từ 1 đến 10 |
| Trừu tượng hóa | Giữ chi tiết quan trọng, bỏ phần không cần | Hàm `add_numbers(a, b)` |
| Thiết kế thuật toán | Quy trình từng bước, rõ ràng | Hàm `find_max` |

**Con người và máy tính**: con người sáng tạo, có trực giác nhưng chậm và dễ sai; máy tính không
sáng tạo nhưng xử lý dữ liệu lớn, rất nhanh, chính xác.

**Lập trình** là sắp xếp một tập lệnh cho trước để thực hiện một nhiệm vụ: viết code, chạy thử,
tìm và sửa lỗi, kiểm thử. Scratch dùng khối kéo thả, Python dùng câu lệnh văn bản, quy trình như nhau.
Ba cách chạy Python: chế độ tương tác (`>>>`, thoát bằng `quit()`), chạy file script, import module.

**AI hỗ trợ lập trình** (Bài 2). *Prompt* là đầu vào hay chỉ dẫn đưa cho AI. Prompt tốt nêu
**vai trò, mục tiêu, quy tắc, đối tượng**; kỹ thuật: zero/one/few-shot, đóng vai, chuỗi suy nghĩ.
ChatGPT hợp để hỏi đáp, giải thích, động não; Copilot gợi ý ngay trong trình soạn thảo khi bạn biết
mình cần viết gì. Cạm bẫy: quên trường hợp biên, code kém hiệu quả, rủi ro bảo mật, thiên kiến, ảo giác.

**Dùng AI có trách nhiệm**: 4 quy tắc vàng *minh bạch, trách nhiệm, hiểu biết, trung thực học thuật*;
luôn tự kiểm chứng (chạy được chưa, đúng mọi trường hợp chưa, có cách tốt hơn không, hiểu hết từng dòng chưa).
Chủ động: tự phân tích, tự code, hỏi AI để hiểu lỗi. Thụ động: dán đề, chép kết quả, nộp.
''',
    examples=[
        dict(title="Nhận ra kỹ năng tư duy tính toán trong một tình huống", md=r'''
**Đề:** Để tính tiền điện cho cả ký túc xá, bạn nhận thấy phòng nào cũng tính theo cùng một công
thức: lấy số điện mới trừ số cũ rồi nhân đơn giá. Việc nhận ra điều này là kỹ năng nào?

**Cách làm:** đối chiếu với **câu hỏi mà mỗi kỹ năng trả lời**.

| Kỹ năng | Câu hỏi nó trả lời |
|---|---|
| Phân rã | Vấn đề này gồm những phần nhỏ nào? |
| Nhận dạng mẫu | Các phần có gì **giống nhau**, lặp lại? |
| Trừu tượng hóa | Chi tiết nào quan trọng, chi tiết nào bỏ được? |
| Thiết kế thuật toán | Làm theo những bước nào, thứ tự ra sao? |

Từ khóa trong đề là "phòng nào cũng… cùng một công thức": đó là điểm chung lặp lại.

**Đáp án:** Nhận dạng mẫu. Nếu đề nói "chia việc thành ghi số, tính tiền, gửi hóa đơn" thì là phân
rã; nếu nói "chỉ cần số điện, không cần biết phòng sơn màu gì" thì là trừu tượng hóa.
'''),
        dict(title="Phân tích một prompt theo 4 thành phần", md=r'''
**Đề:** Prompt "Bạn là trợ giảng Python. Hãy giải thích lệnh `while` bằng tối đa 3 ví dụ ngắn,
không dùng `break`, cho sinh viên năm nhất." Hãy chỉ ra 4 thành phần của prompt.

**Cách làm:** đọc từng cụm và hỏi "cụm này trả lời câu hỏi gì?"

1. "Bạn là trợ giảng Python" → AI đóng **ai**? → **Vai trò**.
2. "Hãy giải thích lệnh `while`" → cần **làm gì**? → **Mục tiêu**.
3. "tối đa 3 ví dụ ngắn, không dùng `break`" → **giới hạn** nào? → **Quy tắc**.
4. "cho sinh viên năm nhất" → viết **cho ai đọc**? → **Đối tượng**.

**Nhận xét:** prompt có đủ 4 thành phần nên câu trả lời sẽ sát nhu cầu. Prompt kiểu "giải thích
while" chỉ có mục tiêu, nên slide gọi là prompt quá ngắn, lỏng lẻo.
'''),
        dict(title="Đánh giá một cách dùng AI", md=r'''
**Đề:** An nhờ AI viết hàm kiểm tra số nguyên tố, chép vào bài, chạy với `7` thấy đúng rồi nộp. Bài
nộp không ghi gì về việc dùng AI. Hàm thực ra trả về `True` với `1`. Hãy đánh giá theo slide.

**Cách làm:** soát lần lượt ba nhóm tiêu chí của slide.

1. **Chủ động hay thụ động?** An không tự phân tích, chỉ dán, chép, nộp → **thụ động**.
2. **Danh sách tự kiểm chứng:** An mới hỏi "chạy được chưa?", bỏ qua "chạy đúng với **mọi**
   trường hợp không?". Trường hợp biên `1` bị sai → đúng cạm bẫy **quên trường hợp biên**.
3. **4 quy tắc vàng:** không ghi nhận dùng AI → vi phạm **minh bạch**; nộp code mình chưa
   hiểu → vi phạm **hiểu biết**; lỗi trong bài vẫn là lỗi của An → quy tắc **trách nhiệm**.

**Kết luận:** cách đúng là tự viết, dùng AI để hỏi khi bí, kiểm thử với cả trường hợp biên
(`0`, `1`, `2`), và ghi chú rõ phần nào có AI hỗ trợ.
'''),
    ],
    questions=[
        dict(id="bk-ct-001", topic="ct", type="concept", level=1,
             q="Theo slide Bài 1, **vấn đề** (problem) được hiểu là gì?",
             options=["Một khó khăn, khác biệt hay thách thức cần có giải pháp",
                      "Một lỗi cú pháp khiến chương trình không chạy được",
                      "Một câu hỏi chỉ máy tính mới trả lời được",
                      "Một đoạn code chạy chậm cần được tối ưu"], answer=0,
             explain=r'''Slide định nghĩa: Vấn đề = khó khăn / khác biệt / thách thức cần giải pháp. Trò chơi Sudoku, việc quản lý chi tiêu hay tìm đường đi đều là "vấn đề", không riêng gì lỗi trong code.'''),
        dict(id="bk-ct-002", topic="ct", type="concept", level=1,
             q="Theo slide, **tư duy tính toán** là gì?",
             options=["Cách giải quyết vấn đề bằng các khái niệm của Khoa học máy tính để thiết kế giải pháp",
                      "Kỹ năng gõ code thật nhanh bằng một ngôn ngữ lập trình",
                      "Khả năng tính nhẩm nhanh và chính xác như máy tính",
                      "Thói quen dùng máy tính để tra cứu mọi câu trả lời"], answer=0,
             explain=r'''Tư duy tính toán là một **cách tiếp cận giải quyết vấn đề** (phân rã, nhận dạng mẫu, trừu tượng hóa, thiết kế thuật toán). Viết code chỉ là bước cuối để máy tính thực thi lời giải.'''),
        dict(id="bk-ct-003", topic="ct", type="concept", level=1,
             q="Kỹ năng nào sau đây **không** thuộc 4 kỹ năng cốt lõi của tư duy tính toán?",
             options=["Ghi nhớ cú pháp (Syntax Memorization)", "Phân rã (Decomposition)",
                      "Nhận dạng mẫu (Pattern Recognition)", "Trừu tượng hóa (Abstraction)"], answer=0,
             explain=r'''Bốn kỹ năng là phân rã, nhận dạng mẫu, trừu tượng hóa và thiết kế thuật toán. Nhớ cú pháp có ích khi viết code nhưng không phải một kỹ năng của tư duy tính toán.'''),
        dict(id="bk-ct-004", topic="ct", type="concept", level=1,
             q="**Phân rã** (Decomposition) có nghĩa là gì?",
             options=["Chia vấn đề lớn thành các phần nhỏ, dễ quản lý",
                      "Tìm những điểm lặp lại, giống nhau giữa các phần",
                      "Giữ chi tiết quan trọng và bỏ qua chi tiết không cần",
                      "Viết ra các bước giải theo đúng thứ tự"], answer=0,
             explain=r'''Ba phương án còn lại lần lượt là nhận dạng mẫu, trừu tượng hóa và thiết kế thuật toán.'''),
        dict(id="bk-ct-005", topic="ct", type="concept", level=1,
             q="**Trừu tượng hóa** (Abstraction) có nghĩa là gì?",
             options=["Tập trung vào chi tiết quan trọng, bỏ qua phần không cần thiết",
                      "Chia nhỏ vấn đề thành nhiều bước con",
                      "Tìm quy luật chung trong nhiều trường hợp",
                      "Đổi bài toán sang một ngôn ngữ lập trình khác"], answer=0,
             explain=r'''Ví dụ của slide là hàm `add_numbers(a, b)`: người dùng chỉ quan tâm kết quả `a + b`, không cần biết bên trong tính thế nào.'''),
        dict(id="bk-ct-006", topic="ct", type="concept", level=1,
             q="Theo slide, **thuật toán** được mô tả là gì?",
             options=["Công thức chính xác, gồm các bước rõ ràng để giải bài toán",
                      "Một ngôn ngữ lập trình dùng để viết code",
                      "Kết quả cuối cùng mà chương trình in ra màn hình",
                      "Bản vẽ giao diện của chương trình"], answer=0,
             explain=r'''Slide viết "Thuật toán = công thức chính xác để giải bài toán". Cùng một thuật toán có thể được cài bằng Scratch, Python hay ngôn ngữ khác.'''),
        dict(id="bk-ct-007", topic="ct", type="concept", level=1,
             q="Theo slide Bài 1, **lập trình** là gì?",
             options=["Cho một tập lệnh và một nhiệm vụ, viết chuỗi lệnh để thực hiện nhiệm vụ đó",
                      "Học thuộc tất cả hàm có sẵn của một ngôn ngữ",
                      "Dùng phần mềm vẽ để thiết kế giao diện ứng dụng",
                      "Nhờ máy tính tự nghĩ ra cách giải bài toán"], answer=0,
             explain=r'''Slide giải thích qua Scratch: có sẵn các lệnh (đi tiến, rẽ trái…) và một nhiệm vụ; lập trình là sắp các lệnh đó theo đúng thứ tự để hoàn thành nhiệm vụ.'''),
        dict(id="bk-ct-008", topic="ct", type="concept", level=1,
             q="Theo slide, Scratch và Python khác nhau ở điểm nào?",
             options=["Scratch dùng khối lệnh kéo thả, Python dùng câu lệnh văn bản; quy trình giải bài như nhau",
                      "Scratch không có vòng lặp và rẽ nhánh, còn Python thì có",
                      "Scratch giải được những bài mà Python không giải được",
                      "Python chỉ chạy được trên trang code.org"], answer=0,
             explain=r'''Slide nhấn mạnh "quy trình giống nhau: cùng nhiệm vụ, nhưng tập lệnh khác". Các màn chơi Scratch trong slide có cả vòng lặp và rẽ nhánh.'''),
        dict(id="bk-ct-009", topic="ct", type="concept", level=1,
             q="Đang ở chế độ tương tác của Python (dấu nhắc `>>>`), lệnh nào dùng để thoát ra theo slide?",
             options=["`quit()`", "`stop()`", "`close()`", "`end()`"], answer=0,
             explain=r'''Slide hướng dẫn: gõ `python` để vào chế độ tương tác, thoát bằng `quit()`. Ba lệnh còn lại không phải lệnh có sẵn của Python.'''),
        dict(id="bk-ct-010", topic="ct", type="concept", level=1,
             q="Theo slide Bài 2, **prompt** là gì?",
             options=["Đầu vào hay chỉ dẫn bạn đưa cho AI để định hướng phản hồi: câu hỏi, phát biểu hoặc mã nguồn",
                      "Câu trả lời mà trợ lý AI sinh ra",
                      "Tên của mô hình AI đang được sử dụng",
                      "Thông báo lỗi mà Python in ra khi chạy code"], answer=0,
             explain=r'''Prompt là thứ **bạn** đưa vào để định hướng AI. Ví dụ của slide: "Viết hàm Python `tinh_tong(a, b)` trả về tổng hai số."'''),
        dict(id="bk-ct-011", topic="ct", type="concept", level=1,
             q="Theo slide, **Trí tuệ nhân tạo** (AI) là gì?",
             options=["Ngành tạo ra hệ thống làm được các tác vụ cần trí tuệ con người như học, suy luận, hiểu ngôn ngữ",
                      "Một ngôn ngữ lập trình mới dùng thay cho Python",
                      "Một công cụ chỉ dùng để sinh code tự động",
                      "Một loại máy tính có tốc độ xử lý cao hơn"], answer=0,
             explain=r'''Slide liệt kê các năng lực của AI: nhận dạng tiếng nói, hiểu ngôn ngữ tự nhiên, thị giác, lập luận và ra quyết định. Sinh code chỉ là một ứng dụng.'''),
        dict(id="bk-ct-012", topic="ct", type="concept", level=1,
             q="Trong slide Bài 2, prompt nào được dùng để minh họa cạm bẫy **rủi ro bảo mật**?",
             options=["\"Viết hàm chạy lệnh hệ thống từ input người dùng.\"",
                      "\"Viết hàm tìm max trong list.\"",
                      "\"Viết hàm loại bỏ trùng lặp trong list.\"",
                      "\"Viết hàm `tinh_tong(a, b)` trả về tổng hai số.\""], answer=0,
             explain=r'''Hàm chạy lệnh hệ thống lấy từ input có thể bị lợi dụng để chạy lệnh nguy hiểm như `rm -rf /`. Hai prompt "tìm max" và "loại bỏ trùng lặp" minh họa cạm bẫy quên trường hợp biên và kém hiệu quả.'''),
        dict(id="bk-ct-013", topic="ct", type="concept", level=1,
             q="Ngoài slide, **giáo trình chính** của học phần là cuốn nào?",
             options=["*Think Python* của Allen Downey",
                      "*Computational Thinking* của Denning và Tedre",
                      "*Applied Computational Thinking with Python*",
                      "*Computer Science: An Interdisciplinary Approach*"], answer=0,
             explain=r'''Slide Bài 0 ghi giáo trình chính là slide của học phần và *Think Python*; ba cuốn còn lại là tài liệu tham khảo.'''),
        dict(id="bk-ct-014", topic="ct", type="concept", level=1,
             q="Theo slide Bài 0, thi **cuối kỳ** của học phần có hình thức nào?",
             options=["Trắc nghiệm trên giấy, offline, không Internet",
                      "Lập trình trên máy, được dùng Internet",
                      "Vấn đáp trực tiếp với giảng viên",
                      "Nộp bài tập lớn theo nhóm qua Canvas"], answer=0,
             explain=r'''Cuối kỳ (30%) là trắc nghiệm giấy. Phần thi **lập trình** offline là các bài test hàng tuần và hai bài kiểm tra tiến độ.'''),
        dict(id="bk-ct-015", topic="ct", type="concept", level=1,
             q="Theo slide Bài 0, hai bài **kiểm tra tiến độ** có hình thức nào?",
             options=["Lập trình, offline, không Internet",
                      "Trắc nghiệm trên giấy",
                      "Làm ở nhà và được dùng AI",
                      "Thuyết trình theo nhóm"], answer=0,
             explain=r'''Mỗi bài kiểm tra tiến độ chiếm 15% và là bài lập trình offline, không Internet, nên phải tự viết được code khi không có AI.'''),
        dict(id="bk-ct-016", topic="ct", type="concept", level=1,
             q="Theo phần \"Gợi ý chiến lược học tập\" của slide Bài 0, việc nào là **nên** làm?",
             options=["Trực tiếp gõ code và học từ ví dụ",
                      "Đọc thật kỹ slide thay cho việc tự code",
                      "Bắt tay vào code ngay rồi mới nghĩ cách giải",
                      "Tránh làm sai bằng cách chép lời giải có sẵn"], answer=0,
             explain=r'''Slide liệt kê nên: dùng AI để hỏi gợi ý, trực tiếp gõ code, học từ ví dụ, kiểm thử và gỡ lỗi. Không nên: phụ thuộc AI, chỉ xem slide, sợ sai, code trước khi nghĩ.'''),
        dict(id="bk-ct-017", topic="ct", type="concept", level=2,
             q="Để tìm đường từ Ngã Tư Sở đến UET, bạn chỉ giữ lại tên các tuyến đường, độ dài và mức tắc đường; bỏ qua màu sơn nhà hai bên đường hay tên các cửa hàng. Đây là kỹ năng nào?",
             options=["Trừu tượng hóa (Abstraction)", "Phân rã (Decomposition)",
                      "Nhận dạng mẫu (Pattern Recognition)", "Thiết kế thuật toán (Algorithm Design)"], answer=0,
             explain=r'''Chọn chi tiết nào quan trọng cho bài toán và bỏ đi phần còn lại chính là trừu tượng hóa. Chưa có bước chia nhỏ, tìm điểm chung hay viết quy trình nào ở đây.'''),
        dict(id="bk-ct-018", topic="ct", type="concept", level=2,
             q="Bạn làm ba bài: tính tổng một list, tính tích một list, đếm số phần tử dương. Bạn thấy cả ba đều theo khung \"khởi tạo một biến, duyệt từng phần tử, cập nhật biến\". Việc thấy ra khung chung đó là kỹ năng nào?",
             options=["Nhận dạng mẫu (Pattern Recognition)", "Phân rã (Decomposition)",
                      "Trừu tượng hóa (Abstraction)", "Thiết kế thuật toán (Algorithm Design)"], answer=0,
             explain=r'''Phát hiện điểm lặp lại giữa nhiều bài là nhận dạng mẫu. Khung chung này chính là mẫu tích luỹ học ở Bài 5.'''),
        dict(id="bk-ct-019", topic="ct", type="concept", level=2,
             q="Slide dùng ví dụ \"1. Nhập chiều dài và chiều rộng; 2. Tính diện tích = dài × rộng; 3. Hiển thị kết quả\" để minh họa kỹ năng nào?",
             options=["Phân rã (Decomposition)", "Nhận dạng mẫu (Pattern Recognition)",
                      "Trừu tượng hóa (Abstraction)", "Thiết kế thuật toán (Algorithm Design)"], answer=0,
             explain=r'''Slide đặt ví dụ diện tích hình chữ nhật dưới mục "Phân rã": một việc được chia thành ba phần nhỏ. Thiết kế thuật toán được minh họa bằng hàm `find_max`.'''),
        dict(id="bk-ct-020", topic="ct", type="concept", level=2,
             q="Slide dùng đoạn code sau để minh họa kỹ năng nào của tư duy tính toán?",
             code=r'''
for i in range(1, 11):
    if i % 2 == 0:
        print(i)
''',
             options=["Nhận dạng mẫu: quy luật \"số chẵn\" chia hết cho 2",
                      "Phân rã: chia bài toán thành 10 bước",
                      "Trừu tượng hóa: ẩn cách tính bên trong một hàm",
                      "Thiết kế thuật toán: tìm số lớn nhất trong dãy"], answer=0,
             explain=r'''Ví dụ "viết các số chẵn từ 1 đến 10" nằm ở mục Nhận dạng mẫu; quy luật được nhận ra là `i % 2 == 0`.'''),
        dict(id="bk-ct-021", topic="ct", type="concept", level=2,
             q="Cần xếp loại học lực cho 1 triệu sinh viên theo một quy tắc đã cho. Theo bảng so sánh của slide, vì sao việc này nên giao cho máy tính?",
             options=["Máy tính xử lý được dữ liệu lớn, rất nhanh và chính xác khi làm việc lặp lại",
                      "Máy tính sáng tạo hơn nên nghĩ ra cách xếp loại tốt hơn",
                      "Máy tính có trực giác về việc sinh viên nào học tốt",
                      "Máy tính tự hiểu bối cảnh và tự đặt ra quy tắc xếp loại"], answer=0,
             explain=r'''Bảng của slide: máy tính mạnh ở quy mô (dữ liệu lớn), tốc độ (rất nhanh) và độ chính xác; sáng tạo và trực giác là thế mạnh của con người.'''),
        dict(id="bk-ct-022", topic="ct", type="concept", level=2,
             q="Tệp `add.py` chỉ có hai dòng `x = 'Hello'` và `y = x + ' World'`. Chạy `python add.py` thì điều gì xảy ra?",
             options=["Chương trình chạy xong nhưng không in gì ra màn hình",
                      "Màn hình hiện `Hello World`",
                      "Python báo lỗi vì chương trình thiếu lệnh `print`",
                      "Python mở chế độ tương tác với dấu nhắc `>>>`"], answer=0,
             explain=r'''Slide nêu rõ: chạy module thì các lệnh được thực hiện nhưng chưa in kết quả. Chỉ ở chế độ tương tác, gõ tên biến mới hiện giá trị; khi chạy file phải dùng `print`.'''),
        dict(id="bk-ct-023", topic="ct", type="concept", level=2,
             q="Bạn gõ `python` trong PowerShell, rồi gõ `x = 5`, sau đó gõ `x * 2` và thấy ngay `10`. Đây là cách chạy code nào trong ba cách của slide?",
             options=["Chế độ tương tác", "Chạy file script",
                      "Import module", "Biên dịch ra tệp chạy"], answer=0,
             explain=r'''Chế độ tương tác (dấu nhắc `>>>`) thực thi từng lệnh và hiện giá trị ngay. Hai cách còn lại của slide là chạy file script và import module.'''),
        dict(id="bk-ct-024", topic="ct", type="concept", level=2,
             q="Vì sao slide xếp prompt \"lập trình đếm từ\" vào loại cần tránh?",
             options=["Vì quá ngắn và lỏng lẻo: không nêu tên hàm, đầu vào và đầu ra mong muốn",
                      "Vì viết bằng tiếng Việt nên AI không hiểu được",
                      "Vì có từ \"lập trình\" khiến AI từ chối trả lời",
                      "Vì quá dài nên AI bỏ sót ý"], answer=0,
             explain=r'''Slide đối chiếu với prompt tốt: "Viết hàm `count_words` có đầu vào là một chuỗi và trả về số từ trong chuỗi đó", tức nêu rõ yêu cầu.'''),
        dict(id="bk-ct-025", topic="ct", type="concept", level=2,
             q="Trong prompt \"Hãy đóng vai chuyên gia Python, giải thích vòng lặp for, chỉ dùng ví dụ đơn giản, cho người mới học\", cụm \"cho người mới học\" ứng với thành phần nào của chiến lược prompt?",
             options=["Đối tượng", "Vai trò", "Mục tiêu", "Quy tắc"], answer=0,
             explain=r'''Bốn thành phần: vai trò ("đóng vai chuyên gia Python"), mục tiêu ("giải thích vòng lặp for"), quy tắc ("chỉ dùng ví dụ đơn giản"), đối tượng ("cho người mới học").'''),
        dict(id="bk-ct-026", topic="ct", type="concept", level=2,
             q="Bạn đưa cho AI **một** cặp ví dụ mẫu (đầu vào `\"abc\"` thì đầu ra `\"cba\"`) rồi yêu cầu viết hàm làm việc tương tự. Đây là kỹ thuật prompt nào?",
             options=["One-shot", "Zero-shot", "Chuỗi suy nghĩ", "Đóng vai"], answer=0,
             explain=r'''Zero-shot là không đưa ví dụ nào, one-shot là đưa một ví dụ, few-shot là đưa vài ví dụ. Chuỗi suy nghĩ là yêu cầu AI trình bày từng bước lập luận.'''),
        dict(id="bk-ct-027", topic="ct", type="concept", level=2,
             q="Theo slide, khi nào GitHub Copilot phù hợp hơn ChatGPT?",
             options=["Khi bạn đã biết mình cần viết gì và muốn hoàn thiện code nhanh ngay trong trình soạn thảo",
                      "Khi cần động não nhiều ý tưởng cho một bài toán mới",
                      "Khi cần một lời giải thích dài và chi tiết về một khái niệm",
                      "Khi chưa biết bắt đầu giải bài toán từ đâu"], answer=0,
             explain=r'''Slide: Copilot tích hợp trong IDE, hiểu ngữ cảnh dự án, "phù hợp khi bạn biết mình cần viết gì". ChatGPT mạnh ở hỏi đáp, giải thích, động não.'''),
        dict(id="bk-ct-028", topic="ct", type="concept", level=2,
             q="AI viết hàm loại bỏ phần tử trùng lặp. Hàm cho kết quả đúng nhưng chạy rất lâu với list 100000 phần tử. Đây là cạm bẫy nào trong slide?",
             options=["Code không hiệu quả", "Quên trường hợp biên",
                      "Rủi ro bảo mật", "Ảo giác"], answer=0,
             explain=r'''Slide gọi đây là ví dụ "Không hiệu quả": đúng chức năng nhưng kém hiệu năng, cụ thể là cách khử trùng lặp O(n²).'''),
        dict(id="bk-ct-029", topic="ct", type="concept", level=2,
             q="Mô hình AI được học từ rất nhiều code cũ có thói quen viết sai, và nó lặp lại đúng thói quen sai đó khi sinh code cho bạn. Slide gọi hiện tượng này là gì?",
             options=["Thiên kiến dữ liệu (bias)", "Ảo giác (hallucination)",
                      "Quên trường hợp biên", "Rủi ro bảo mật"], answer=0,
             explain=r'''Thiên kiến dữ liệu là "học theo mẫu lỗi/thói quen cũ". Ảo giác là bịa ra hàm, thư viện hay khái niệm không tồn tại.'''),
        dict(id="bk-ct-030", topic="ct", type="concept", level=2,
             q="Dòng `print(\"Number of words: \" + count)` với `count = 5` gây `TypeError: can only concatenate str (not \"int\") to str`. Theo ví dụ trong slide Bài 2, cách sửa nào đúng?",
             options=["Đổi `count` sang chuỗi bằng `str(count)` hoặc dùng f-string",
                      "Đổi chuỗi sang số bằng `int(\"Number of words: \")`",
                      "Thêm `count = str` ở đầu chương trình",
                      "Thay dấu `+` bằng dấu `-`"], answer=0,
             check=r'''
count = 5
a = "Number of words: " + str(count)
b = f"Number of words: {count}"
if a == b == "Number of words: 5":
    print("Đổi `count` sang chuỗi bằng `str(count)` hoặc dùng f-string")
''',
             explain=r'''Không thể nối `str` với `int`. Chuyển `count` thành chuỗi bằng `str(count)`, hoặc viết `f"Number of words: {count}"`. Đổi chuỗi chữ sang `int` thì gây `ValueError`.'''),
        dict(id="bk-ct-031", topic="ct", type="concept", level=2,
             q="Theo slide, việc nào **không nên** dùng AI?",
             options=["Làm bài tập học thuật khi chưa được giảng viên cho phép",
                      "Sinh ví dụ code để học một kỹ năng mới",
                      "Nhờ giải thích một thông báo lỗi khó hiểu",
                      "Tự động hóa các việc lặp đi lặp lại"], answer=0,
             explain=r'''Slide liệt kê không nên: bài tập học thuật (trừ khi được phép), dữ liệu nhạy cảm, và khi đang học nền tảng thì nên tự vật lộn trước. Ba việc còn lại nằm trong danh sách "nên dùng".'''),
        dict(id="bk-ct-032", topic="ct", type="concept", level=2,
             q="Bạn tự soát và thấy mình (1) hay cắt dán code mà không hiểu, (2) cứ gặp lỗi là hỏi AI ngay. Theo slide, kết luận nào đúng?",
             options=["Cần cảnh giác, vì đã mắc từ 2 dấu hiệu phụ thuộc AI trở lên",
                      "Chưa đáng lo, chỉ khi mắc đủ 4 dấu hiệu mới là phụ thuộc",
                      "Không sao, vì cuối cùng vẫn là bạn tự nộp bài",
                      "Chỉ cần đổi sang một công cụ AI khác là ổn"], answer=0,
             explain=r'''Slide nêu 4 dấu hiệu phụ thuộc AI và kết luận: "Nếu mắc phải từ 2 mục trở lên: cần cảnh giác!"'''),
        dict(id="bk-ct-033", topic="ct", type="concept", level=3,
             q="Theo bảng so sánh con người và máy tính trong slide, phát biểu nào **sai**?",
             options=["Máy tính có thể tự sáng tạo ra cách giải mới tốt hơn con người",
                      "Máy tính xử lý được lượng dữ liệu lớn mà con người không kham nổi",
                      "Con người dễ sai sót hơn máy tính khi tính toán lặp đi lặp lại",
                      "Con người có trực giác, còn máy tính thì không"], answer=0,
             explain=r'''Bảng của slide ghi máy tính "không sáng tạo"; sáng tạo và trực giác là thế mạnh của con người. Vì thế con người thiết kế lời giải, máy tính thực thi nhanh và chính xác.'''),
        dict(id="bk-ct-034", topic="ct", type="concept", level=3,
             q="Phát biểu nào về **thuật toán** là **sai**?",
             options=["Một thuật toán chỉ có thể được viết bằng Python",
                      "Thuật toán phải gồm các bước rõ ràng, theo thứ tự xác định",
                      "Cùng một thuật toán có thể được cài bằng Scratch hoặc bằng Python",
                      "Có thể mô tả thuật toán bằng lời hoặc giả mã trước khi viết code"], answer=0,
             explain=r'''Thuật toán là quy trình giải bài, độc lập với ngôn ngữ. Slide cho thấy cùng một nhiệm vụ được giải bằng khối lệnh Scratch và bằng code Python.'''),
        dict(id="bk-ct-035", topic="ct", type="concept", level=3,
             q="Slide Bài 1 trả lời câu hỏi \"Làm thế nào để lập trình?\" bằng cách nào?",
             options=["Chia nhiệm vụ thành các bước nhỏ, lặp lại cho tới khi mỗi bước viết được bằng một lệnh",
                      "Viết toàn bộ code một lượt rồi mới nghĩ xem nên chia thế nào",
                      "Tìm code mẫu trên mạng rồi đổi tên biến cho phù hợp",
                      "Viết mỗi lệnh dài nhất có thể để chương trình ít dòng hơn"], answer=0,
             explain=r'''Slide: "Nghĩ theo ngôn ngữ lập trình. Chia nhiệm vụ thành các bước nhỏ. Lặp lại cho đến khi mỗi bước có thể viết bằng một lệnh." Đây chính là phân rã áp dụng vào việc viết code.'''),
        dict(id="bk-ct-036", topic="ct", type="concept", level=3,
             q="Trong danh sách tự kiểm chứng code do AI sinh, câu hỏi nào giúp phát hiện cạm bẫy **quên trường hợp biên** rõ nhất?",
             options=["Chạy đúng với mọi trường hợp không?",
                      "Chạy được chưa?",
                      "Có cách tốt hơn không?",
                      "Mình hiểu tất cả các dòng lệnh chưa?"], answer=0,
             explain=r'''Code quên trường hợp biên vẫn "chạy được" với dữ liệu thường, chỉ sai ở trường hợp đặc biệt như list rỗng. Phải thử cả trường hợp biên mới thấy lỗi. "Có cách tốt hơn không?" nhắm vào cạm bẫy kém hiệu quả.'''),
        dict(id="bk-ct-037", topic="ct", type="concept", level=3,
             q="Slide Bài 2 giải thích vì sao không thể \"giao não\" cho AI. Lý do nào **không** có trong slide?",
             options=["Vì AI luôn chạy chậm hơn con người",
                      "Vì AI có thể sai, và chỉ bạn hiểu bối cảnh để sửa",
                      "Vì tự gỡ lỗi rèn kỹ năng và tư duy sâu",
                      "Vì kiến thức nền tảng là gốc rễ của ứng dụng thực tế"], answer=0,
             explain=r'''Bốn lý do của slide: AI có thể sai, sáng tạo là của con người, gỡ lỗi rèn tư duy, kiến thức nền là gốc rễ. Tốc độ không phải lý do; AI thường trả lời rất nhanh.'''),
        dict(id="bk-ct-038", topic="ct", type="concept", level=3,
             q="Câu chuyện \"kinh nghiệm xương máu\" trong slide (AI sinh lệnh xóa nhầm file hệ thống) dẫn tới lời khuyên nào?",
             options=["Không chạy lệnh nguy hiểm như xóa file hay sửa hệ thống khi chưa hiểu 100% đoạn code",
                      "Chỉ nên dùng các công cụ AI trả phí vì chúng không bao giờ sai",
                      "Luôn chạy thử code của AI trên máy của người khác",
                      "Không bao giờ dùng AI để hỗ trợ viết code"], answer=0,
             explain=r'''Bài học của slide là phải hiểu trước khi chạy, nhất là với lệnh có thể gây hại. Slide không cấm dùng AI mà khuyên dùng chủ động và có trách nhiệm.'''),
        dict(id="bk-ct-039", topic="ct", type="concept", level=3,
             q="Theo gợi ý của slide, chú thích trích dẫn AI trong bài làm nên gồm những gì?",
             options=["Công cụ và ngày dùng, nội dung prompt, và ghi chú rằng bạn đã rà soát, chỉnh sửa",
                      "Chỉ cần ghi \"có dùng AI\" ở cuối bài",
                      "Tên công cụ AI và số dòng code AI viết, không cần prompt",
                      "Dán nguyên văn toàn bộ câu trả lời của AI vào bài nộp"], answer=0,
             explain=r'''Mẫu trong slide: "Đoạn này được ChatGPT gợi ý/ngày …, dựa trên prompt: "…". Tôi đã rà soát và chỉnh sửa để phù hợp yêu cầu bài." Đồng thời phải theo hướng dẫn của giảng viên.'''),
        dict(id="bk-ct-040", topic="ct", type="concept", level=3,
             q="Theo slide, phát biểu nào đúng về vai trò của AI trong tư duy tính toán?",
             options=["AI hỗ trợ được cả 4 bước tư duy tính toán nhưng không thay thế tư duy phản biện của bạn",
                      "AI chỉ hỗ trợ được bước cuối là viết code",
                      "AI thay thế bước thiết kế thuật toán nên người học chỉ cần phân rã",
                      "AI chỉ nên dùng sau khi chương trình đã chạy đúng hoàn toàn"], answer=0,
             explain=r'''Slide "AI: bạn đồng hành": không thay thế tư duy phản biện, hỗ trợ cả 4 bước, mục tiêu là học cách "ra lệnh" cho AI. Ví dụ `greet(name)` cho thấy AI giúp ở nhận dạng mẫu, trừu tượng hóa và thiết kế thuật toán.'''),
        dict(id="bk-ct-041", topic="ct", type="concept", level=3,
             q="Trong demo \"phân rã bài toán đếm số từ trong câu\" của slide, các bước được sắp theo thứ tự nào?",
             options=["Nhận input bằng `input()` → tách từ bằng `.split()` → đếm bằng `len()` → in kết quả",
                      "Đếm bằng `len()` → nhận input bằng `input()` → tách từ bằng `.split()` → in kết quả",
                      "Tách từ bằng `.split()` → đếm bằng `len()` → in kết quả → nhận input bằng `input()`",
                      "Nhận input bằng `input()` → đếm bằng `len()` → tách từ bằng `.split()` → in kết quả"], answer=0,
             check=r'''
cau = "tu duy tinh toan"        # giả lập dữ liệu do input() trả về
tu = cau.split()
if len(tu) == 4 and len(cau) != 4:
    print("Nhận input bằng `input()` → tách từ bằng `.split()` → đếm bằng `len()` → in kết quả")
''',
             explain=r'''Phải có chuỗi rồi mới tách, phải tách rồi mới đếm số từ. Nếu gọi `len()` trước khi tách sẽ đếm số **ký tự**, không phải số từ.'''),
        dict(id="bk-ct-042", topic="ct", type="concept", level=3,
             q="Bình dùng AI viết một phần bài thực hành nhưng không ghi chú gì về việc đó trong bài nộp. Việc không ghi chú này vi phạm **trực tiếp** quy tắc vàng nào?",
             options=["Minh bạch", "Hiểu biết", "Trách nhiệm", "Tốc độ"], answer=0,
             explain=r'''Quy tắc minh bạch là "ghi nhận khi dùng AI". Bốn quy tắc vàng là minh bạch, trách nhiệm, hiểu biết, trung thực học thuật; "tốc độ" không có trong danh sách.'''),
        dict(id="bk-ct-043", topic="ct", type="concept", level=3,
             q="Giảng viên hỏi Chi giải thích một đoạn trong bài nộp do AI viết, Chi không giải thích được. Chi đã bỏ qua quy tắc vàng nào?",
             options=["Hiểu biết: hiểu rồi mới dùng", "Minh bạch: ghi nhận khi dùng AI",
                      "Trách nhiệm: bạn chịu trách nhiệm cuối", "Trung thực học thuật: theo quy định khóa học"], answer=0,
             explain=r'''Dùng code mà không giải thích được tức là chưa hiểu đã dùng. Đây cũng là một trong 4 dấu hiệu phụ thuộc AI mà slide nêu.'''),
        dict(id="bk-ct-044", topic="ct", type="concept", level=3,
             q="Code do AI viết có lỗi làm kết quả bài thi sai. Dũng nói \"lỗi là của AI, không phải của em\". Theo slide, nhận định nào đúng?",
             options=["Sai, vì theo quy tắc trách nhiệm, người dùng AI chịu trách nhiệm cuối cùng về kết quả",
                      "Đúng, vì AI là bên trực tiếp viết ra đoạn code đó",
                      "Đúng, nếu Dũng đã ghi chú là có dùng AI",
                      "Sai, chỉ vì Dũng đã dùng ChatGPT thay cho Copilot"], answer=0,
             explain=r'''Slide: "Trách nhiệm: bạn chịu trách nhiệm cuối", "Bạn là người soát cuối cùng". Ghi chú minh bạch không chuyển trách nhiệm sang AI.'''),
        dict(id="bk-ct-045", topic="ct", type="concept", level=3,
             q="Về hệ sinh thái trợ lý AI cho lập trình trong slide, phát biểu nào **sai**?",
             options=["ChatGPT và Copilot là hai công cụ AI lập trình duy nhất hiện có",
                      "ChatGPT hoạt động theo kiểu hỏi đáp dựa trên prompt",
                      "Copilot gợi ý code ngay khi bạn đang gõ trong trình soạn thảo",
                      "Ngoài hai công cụ trên còn có Cursor, Codeium, Replit…"], answer=0,
             explain=r'''Slide có mục "Hệ sinh thái AI cho lập trình" nhắc tới nhiều công cụ khác như Cursor, Codeium, Replit.'''),
        dict(id="bk-ct-046", topic="ct", type="concept", level=3,
             q="Phát biểu nào phân biệt đúng **thiên kiến** và **ảo giác** của AI?",
             options=["Thiên kiến là lặp lại mẫu lỗi, thói quen cũ có trong dữ liệu; ảo giác là bịa ra hàm, thư viện hay khái niệm không tồn tại",
                      "Thiên kiến là bịa ra hàm không tồn tại; ảo giác là lặp lại thói quen cũ trong dữ liệu",
                      "Hai hiện tượng này chỉ xảy ra khi prompt được viết bằng tiếng Việt",
                      "Thiên kiến chỉ gặp khi sinh code, còn ảo giác chỉ gặp khi trả lời bằng văn bản"], answer=0,
             explain=r'''Ví dụ ảo giác trong slide: luật sư trích dẫn những vụ án không có thật do ChatGPT bịa ra. Cả hai hiện tượng đều có thể gặp ở code lẫn văn bản, nên luôn phải kiểm chứng.'''),
        dict(id="bk-ct-047", topic="ct", type="concept", level=3,
             q="Bạn đang học vòng lặp lần đầu và gặp một bài khó. Theo slide, cách làm nào phù hợp nhất?",
             options=["Tự vật lộn với bài trước; nếu bí thì hỏi AI để lấy gợi ý hoặc nhờ giải thích lỗi",
                      "Nhờ AI viết lời giải hoàn chỉnh rồi đọc cho hiểu",
                      "Tuyệt đối không dùng AI trong suốt học phần",
                      "Để AI viết trước một bản rồi so với bài của mình"], answer=0,
             explain=r'''Slide: khi học nền tảng hãy tự vật lộn với kiến thức trước; dùng AI để hỏi gợi ý và giải thích lỗi là nên. Slide không cấm AI hoàn toàn.'''),
        dict(id="bk-ct-048", topic="ct", type="concept", level=3,
             q="Theo slide Bài 0, những phần điểm nào đòi hỏi bạn **tự viết code**, và tổng tỉ trọng là bao nhiêu?",
             options=["10 bài test lập trình hàng tuần và hai bài kiểm tra tiến độ, tổng 60%",
                      "Chỉ thi cuối kỳ, 30%",
                      "Quiz chuyên cần trên Canvas và thi cuối kỳ, tổng 40%",
                      "Toàn bộ 100% điểm của học phần"], answer=0,
             explain=r'''Bài test lập trình hàng tuần chiếm 30%, hai bài kiểm tra tiến độ mỗi bài 15%: tổng 60%. Quiz Canvas (10%) và thi cuối kỳ trắc nghiệm giấy (30%) không yêu cầu viết code trên máy.'''),
    ],
    exercises=[],
)
