# Bí kíp luyện rồng: bài 250–292 (cuối Phần IV. Xâu, đầu Phần V. Mảng).
# Định dạng: content/FORMAT.md, mục "Bí kíp luyện rồng".

PROBLEMS = []

PROBLEMS += [
    dict(id="lr-250", num=250, part="IV", topic="io", level=1, mode="stdin",
         title="Erase Easy",
         statement=r'''
Để thử độ nhanh nhạy của ứng viên, giám đốc Quang đưa cho bạn một xâu `s` và hai vị trí `i`, `j`.
Hãy **xóa các ký tự từ vị trí `i` đến vị trí `j`** (tính cả hai đầu, vị trí đánh số từ 1) rồi in xâu còn lại.

**Input:** dòng đầu là xâu `s` (độ dài từ 2 đến 1000, không chứa dấu cách); dòng thứ hai gồm hai số
nguyên `i`, `j` (1 ≤ i ≤ j ≤ độ dài của `s`). Đảm bảo không xóa hết xâu.

**Output:** xâu sau khi xóa.
''',
         samples=1,
         starter=r'''
# Đọc xâu s và hai vị trí i, j
# Ghép phần đứng trước vị trí i với phần đứng sau vị trí j rồi in ra
''',
         solution=r'''
s = input()
i, j = map(int, input().split())
# Ký tự thứ i (đếm từ 1) là s[i - 1]
truoc = s[:i - 1]   # các ký tự ở vị trí 1 .. i-1
sau = s[j:]         # các ký tự ở vị trí j+1 .. cuối
print(truoc + sau)
''',
         hints=["Với `okey` và `i = 3, j = 4`: xóa ký tự thứ 3 và thứ 4 (`ey`), còn lại `ok`.",
                "Xâu mới gồm hai phần: các ký tự **trước** vị trí `i` và các ký tự **sau** vị trí `j`. Dùng cắt xâu để lấy từng phần.",
                "Vị trí trong đề đếm từ 1, chỉ số Python đếm từ 0: ký tự thứ `i` là `s[i - 1]`. Vậy phần trước là `s[:i - 1]`, phần sau là `s[j:]`."],
         explain=r'''
`s[:i - 1]` lấy các chỉ số 0 .. i-2, tức các vị trí 1 .. i-1; `s[j:]` lấy từ chỉ số `j`, tức vị trí j+1 trở đi.
Nối hai phần là đúng xâu đã bỏ đoạn `i..j`. Lỗi hay gặp là lệch 1 khi đổi vị trí sang chỉ số (viết `s[:i]` sẽ
giữ lại ký tự thứ `i`). Trong C phải dịch các ký tự phía sau lên; Python tạo xâu mới bằng phép cắt nên gọn hơn nhiều.
''',
         tests=[dict(stdin="okey\n3 4\n", stdout="ok\n"),
                dict(stdin="Smiles\n1 1\n", stdout="miles\n"),
                dict(stdin="abcdef\n2 5\n", stdout="af\n"),
                dict(stdin="hello\n5 5\n", stdout="hell\n"),
                dict(stdin="programming\n1 7\n", stdout="ming\n"),
                dict(stdin="a1b2c3\n3 3\n", stdout="a12c3\n"),
                dict(stdin="xy\n2 2\n", stdout="x\n")]),
    dict(id="lr-251", num=251, part="IV", topic="io", level=1, mode="stdin",
         title="Speech",
         statement=r'''
Ông Obama muốn biết bài phát biểu của mình có bao nhiêu từ và bao nhiêu câu. Hãy đếm giúp ông.

Đoạn văn nằm trên **một dòng** và kết thúc bằng dấu `!`. Các từ cách nhau bởi một hoặc nhiều dấu cách.
Mỗi câu kết thúc bằng **đúng một** dấu `.`, `?` hoặc `!`, viết liền sau từ cuối của câu.

**Input:** một dòng chứa đoạn văn (độ dài không quá 1000).

**Output:** hai số nguyên trên một dòng, cách nhau một dấu cách: số từ và số câu.
''',
         samples=1,
         starter=r'''
# Đọc đoạn văn
# Số từ: tách theo dấu cách; số câu: đếm các dấu . ? !
''',
         solution=r'''
s = input()
so_tu = len(s.split())      # split() bỏ qua mọi dấu cách thừa
so_cau = 0
for ch in s:
    if ch in ".?!":         # mỗi dấu kết thúc câu ứng với một câu
        so_cau += 1
print(so_tu, so_cau)
''',
         hints=["Trong ví dụ có 3 câu, mỗi câu 4 từ: `I am a student.` / `I study at HSGS.` / `I love my school!`, nên kết quả là `12 3`.",
                "Số từ chính là số phần tử sau khi tách xâu theo dấu cách. Số câu bằng số dấu kết thúc câu `.`, `?`, `!`.",
                'Dùng `s.split()` (không truyền đối số) để nhiều dấu cách liền nhau không tạo ra "từ rỗng"; duyệt từng ký tự và đếm những ký tự thuộc `".?!"`.'],
         explain=r'''
Dấu câu viết liền với từ nên không làm tăng số từ; `s.split()` tách theo mọi khoảng trắng và tự bỏ
khoảng trắng ở đầu, cuối và giữa các từ. Mỗi câu có đúng một dấu kết thúc nên đếm các ký tự `.`, `?`, `!`
cho ra số câu. Nếu dùng `s.split(" ")` thì hai dấu cách liền nhau sinh ra phần tử rỗng và đếm sai số từ.
Cách khác: `s.count(".") + s.count("?") + s.count("!")`.
''',
         tests=[dict(stdin="I am a student. I study at HSGS. I love my school!\n", stdout="12 3\n"),
                dict(stdin="Hello world!\n", stdout="2 1\n"),
                dict(stdin="Wow!\n", stdout="1 1\n"),
                dict(stdin="Are you ok? Yes.  I am   fine!\n", stdout="7 3\n"),
                dict(stdin="  Python is fun. Is it? Yes it is!\n", stdout="8 3\n"),
                dict(stdin="One. Two. Three. Four. Five!\n", stdout="5 5\n")]),
    dict(id="lr-252", num=252, part="IV", topic="io", level=1, mode="stdin",
         title="Position",
         statement=r'''
Công ty Xtring cần một chương trình: cho một câu và số nguyên `i`, in ra **từ thứ `i`** của câu
(các từ đánh số từ 1).

**Input:** dòng đầu là một câu chỉ gồm chữ cái và dấu cách, kết thúc bằng dấu chấm `.` viết liền sau từ cuối;
các từ cách nhau bởi một hoặc nhiều dấu cách. Dòng thứ hai là số nguyên `i` (1 ≤ i ≤ số từ của câu).

**Output:** từ thứ `i` của câu (không kèm dấu chấm).
''',
         samples=1,
         starter=r'''
# Đọc câu và số i
# Bỏ dấu chấm, tách câu thành danh sách từ rồi in từ thứ i
''',
         solution=r'''
s = input()
i = int(input())
s = s.replace(".", " ")    # bỏ dấu chấm cuối câu
tu = s.split()             # danh sách các từ
print(tu[i - 1])           # từ thứ i có chỉ số i - 1
''',
         hints=["Với câu `I am a student.` và `i = 4`, từ thứ 4 là `student` (không in dấu chấm).",
                "Tách câu thành danh sách từ bằng `split()`, từ thứ `i` nằm ở chỉ số `i - 1`.",
                "Bẫy: nếu tách luôn thì từ cuối là `student.` còn dính dấu chấm. Hãy bỏ dấu chấm trước khi tách, ví dụ thay `.` bằng dấu cách."],
         explain=r'''
Sau khi thay dấu chấm bằng dấu cách, `split()` cho đúng danh sách từ và tự bỏ các dấu cách thừa.
Từ thứ `i` (đếm từ 1) là `tu[i - 1]`. Hai lỗi hay gặp: quên bỏ dấu chấm (in ra `student.` khi hỏi từ cuối)
và dùng `tu[i]` làm lệch một từ.
''',
         tests=[dict(stdin="I am a student.\n4\n", stdout="student\n"),
                dict(stdin="I am a student.\n1\n", stdout="I\n"),
                dict(stdin="Hello.\n1\n", stdout="Hello\n"),
                dict(stdin="Python is a very popular language.\n6\n", stdout="language\n"),
                dict(stdin="Codefun teaches   programming.\n2\n", stdout="teaches\n"),
                dict(stdin="the quick brown fox jumps over the lazy dog.\n9\n", stdout="dog\n")]),
    dict(id="lr-253", num=253, part="IV", topic="io", level=1, mode="stdin",
         title="Count Digit R",
         statement=r'''
Nâng cấp chương trình đếm chữ: cho một xâu `s` và một chữ cái `c`, hãy đếm xem `c` xuất hiện bao nhiêu lần
trong `s`. Chữ hoa và chữ thường được coi là **khác nhau** (`a` khác `A`).

**Input:** dòng đầu là xâu `s` (độ dài không quá 1000); dòng thứ hai là một chữ cái `c`.

**Output:** số lần `c` xuất hiện trong `s`.
''',
         samples=1,
         starter=r'''
# Đọc xâu s và chữ cái c
# Đếm số ký tự của s bằng c
''',
         solution=r'''
s = input()
c = input().strip()
dem = 0
for ch in s:
    if ch == c:
        dem += 1
print(dem)
''',
         hints=["Xâu `Qwertyuioplkjhgfdsazxcvbnm` chứa chữ `a` đúng một lần nên kết quả là 1.",
                "Duyệt từng ký tự của `s`, mỗi khi gặp ký tự bằng `c` thì tăng biến đếm (khởi tạo 0 trước vòng lặp).",
                "So sánh `==` phân biệt hoa thường, đúng như đề yêu cầu. Có thể dùng luôn `s.count(c)`."],
         explain=r'''
Vòng lặp so từng ký tự với `c` và đếm số lần bằng nhau, nên cho đúng số lần xuất hiện. Phép `==` trên xâu
phân biệt hoa thường, vì vậy `A` không được tính khi hỏi `a` (giống quy ước ở bài Exist ngay sau).
Dùng `input().strip()` cho dòng thứ hai để lỡ có dấu cách thừa thì `c` vẫn là đúng một ký tự.
Cách ngắn gọn: `print(s.count(c))`.
''',
         tests=[dict(stdin="Qwertyuioplkjhgfdsazxcvbnm\na\n", stdout="1\n"),
                dict(stdin="banana\na\n", stdout="3\n"),
                dict(stdin="Hello World\nl\n", stdout="3\n"),
                dict(stdin="Hello World\nh\n", stdout="0\n"),
                dict(stdin="AaAaA\nA\n", stdout="3\n"),
                dict(stdin="rrrRRr\nr\n", stdout="4\n")]),
    dict(id="lr-254", num=254, part="IV", topic="io", level=1, mode="stdin",
         title="Exist",
         statement=r'''
Trường Midea chấm bài văn bằng cách xem từng từ có chứa "chữ quan trọng" hay không. Cho một xâu và một chữ cái,
hãy cho biết chữ cái đó **có xuất hiện** trong xâu không. Chữ hoa và chữ thường là **khác nhau**.

**Input:** dòng đầu là xâu `s` (độ dài không quá 1000); dòng thứ hai là một chữ cái `c`.

**Output:** `Yes` nếu `c` có trong `s`, ngược lại in `No`.
''',
         samples=1,
         starter=r'''
# Đọc xâu s và chữ cái c
# Kiểm tra c có nằm trong s không rồi in Yes hoặc No
''',
         solution=r'''
s = input()
c = input().strip()
if c in s:
    print("Yes")
else:
    print("No")
''',
         hints=["Ví dụ: xâu có chữ `a` thường nhưng không có `A` hoa, nên với `c = A` kết quả là `No`.",
                "Toán tử `in` kiểm tra một xâu con có nằm trong xâu khác hay không: `c in s`.",
                "Không đổi hoa thường trước khi so sánh, vì đề coi `a` và `A` là khác nhau. In đúng `Yes`/`No` (chữ đầu viết hoa)."],
         explain=r'''
`c in s` trả về `True` khi `c` xuất hiện ít nhất một lần trong `s`, đúng điều cần kiểm tra. Ví dụ của sách
cho thấy việc phân biệt hoa thường: xâu có `a` nhưng hỏi `A` thì in `No`. Cách khác là duyệt từng ký tự và
dừng khi gặp ký tự bằng `c`, hoặc kiểm tra `s.count(c) > 0`.
''',
         tests=[dict(stdin="qwertyuioplkjhGFdsazxcvbnm\nA\n", stdout="No\n"),
                dict(stdin="qwertyuioplkjhGFdsazxcvbnm\nG\n", stdout="Yes\n"),
                dict(stdin="abc\nc\n", stdout="Yes\n"),
                dict(stdin="a\na\n", stdout="Yes\n"),
                dict(stdin="Hello\nh\n", stdout="No\n"),
                dict(stdin="programming\nz\n", stdout="No\n")]),
    dict(id="lr-255", num=255, part="IV", topic="io", level=1, mode="stdin",
         title="Language",
         statement=r'''
Cần đoán một đoạn văn là tiếng Anh hay tiếng Pháp bằng cách đếm số chữ `t` và số chữ `s` trong đoạn văn
(**không phân biệt hoa thường**: `T` cũng tính là chữ `t`, `S` cũng tính là chữ `s`).

**Input:** một dòng chứa đoạn văn (độ dài không quá 1000).

**Output:** `English` nếu số chữ `t` nhiều hơn số chữ `s`; ngược lại (số chữ `s` nhiều hơn hoặc hai số bằng nhau)
in `France`.
''',
         samples=1,
         starter=r'''
# Đọc đoạn văn, đếm chữ t và chữ s (không phân biệt hoa thường)
# So sánh hai số đếm để in English hoặc France
''',
         solution=r'''
s = input().lower()     # đổi hết về chữ thường để T và t được tính như nhau
dem_t = 0
dem_s = 0
for ch in s:
    if ch == "t":
        dem_t += 1
    elif ch == "s":
        dem_s += 1
if dem_t > dem_s:
    print("English")
else:
    print("France")
''',
         hints=["Trong ví dụ có 6 chữ `t` và 5 chữ `s` (tính cả `S` trong `School`, `So`), nên in `English`.",
                "Dùng hai biến đếm, duyệt từng ký tự; đổi xâu về chữ thường trước bằng `lower()` để không bỏ sót chữ hoa.",
                "Chú ý trường hợp bằng nhau: đề yêu cầu in `France`, nên chỉ in `English` khi số `t` lớn hơn hẳn số `s`."],
         explain=r'''
Sau `lower()`, mọi `T`/`S` thành `t`/`s` nên hai biến đếm tính đủ cả chữ hoa. Điều kiện `dem_t > dem_s` dẫn tới
`English`; mọi trường hợp còn lại (kể cả bằng nhau, hay không có chữ nào) là `France`. Lỗi hay gặp là quên
chữ hoa (`STREET` có 2 chữ `T` và 1 chữ `S`) hoặc xử lý sai trường hợp bằng nhau.
Cách ngắn: `s.count("t")` và `s.count("s")` sau khi `lower()`.
''',
         tests=[dict(stdin="School is the bored place. So you should go to the game centre. It is funny and very good for heathy.\n", stdout="English\n"),
                dict(stdin="This is a test.\n", stdout="France\n"),
                dict(stdin="Sassy snakes slither.\n", stdout="France\n"),
                dict(stdin="STREET\n", stdout="English\n"),
                dict(stdin="Statistics\n", stdout="France\n"),
                dict(stdin="Bonjour\n", stdout="France\n"),
                dict(stdin="TATTOO\n", stdout="English\n")]),
    dict(id="lr-256", num=256, part="IV", topic="loop", level=1, mode="stdin",
         title="Truy vấn mã hóa",
         statement=r'''
Cho xâu `s` gồm các chữ cái thường và `n` truy vấn, mỗi truy vấn gồm một số `i` và một chữ cái `c`:
kiểm tra **ký tự ở vị trí `i`** của `s` (vị trí đánh số từ 1) **có phải là `c`** không.

**Input:** dòng đầu là xâu `s` (độ dài không quá 1000); dòng thứ hai là số `n` (1 ≤ n ≤ 1000);
`n` dòng tiếp theo, mỗi dòng gồm số `i` (1 ≤ i ≤ độ dài của `s`) và chữ cái `c`, cách nhau một dấu cách.

**Output:** một dòng gồm `n` chữ số viết liền nhau, chữ số thứ `k` là `1` nếu truy vấn thứ `k` đúng và `0` nếu sai.
''',
         samples=1,
         starter=r'''
# Đọc s và n; với mỗi truy vấn, so sánh ký tự thứ i của s với c
# Ghép các kết quả 1/0 thành một xâu và in trên một dòng
''',
         solution=r'''
s = input()
n = int(input())
kq = ""
for _ in range(n):
    phan = input().split()
    i = int(phan[0])
    c = phan[1]
    if s[i - 1] == c:      # vị trí i ứng với chỉ số i - 1
        kq += "1"
    else:
        kq += "0"
print(kq)
''',
         hints=["Xâu `abcdefghiklmn` không có chữ `j`, nên vị trí 13 là `n` chứ không phải `m`; năm truy vấn cho `1 0 1 1 0` → in `10110`.",
                "Với mỗi truy vấn, tách dòng thành số `i` và chữ `c`, so `s[i - 1]` với `c`.",
                "Các kết quả phải in **liền nhau trên một dòng**: cộng dồn vào một xâu kết quả rồi in một lần ở cuối (không `print` trong vòng lặp)."],
         explain=r'''
Mỗi truy vấn chỉ cần một phép so sánh `s[i - 1] == c`, chú ý đổi vị trí đếm từ 1 sang chỉ số đếm từ 0.
Kết quả được ghép vào xâu `kq` rồi in một lần nên các chữ số nằm liền nhau trên một dòng như đề yêu cầu.
Nếu `print` ngay trong vòng lặp, mỗi kết quả sẽ nằm một dòng và bị chấm sai.
Cách khác: gom vào list rồi `print("".join(ds))`.
''',
         tests=[dict(stdin="abcdefghiklmn\n5\n1 a\n2 c\n3 c\n5 e\n13 m\n", stdout="10110\n"),
                dict(stdin="a\n1\n1 a\n", stdout="1\n"),
                dict(stdin="a\n1\n1 b\n", stdout="0\n"),
                dict(stdin="hello\n4\n1 h\n5 o\n3 l\n4 o\n", stdout="1110\n"),
                dict(stdin="zzzz\n3\n4 z\n2 y\n1 z\n", stdout="101\n"),
                dict(stdin="abc\n6\n1 a\n1 a\n2 b\n3 b\n3 c\n2 a\n", stdout="111010\n")]),
    dict(id="lr-257", num=257, part="IV", topic="loop", level=1, mode="stdin",
         title="Mã hóa khác loại",
         statement=r'''
Cho xâu `s` chỉ gồm chữ cái thường và chữ cái hoa. Hãy mã hóa xâu thành một dãy chữ số: ký tự ở vị trí nào
là **chữ thường** thì ghi `1`, là **chữ hoa** thì ghi `0`.

**Input:** một dòng chứa xâu `s` (độ dài từ 1 đến 1000).

**Output:** dãy chữ số mã hóa, viết liền nhau trên một dòng.
''',
         samples=1,
         starter=r'''
# Đọc xâu s
# Với mỗi ký tự: chữ thường -> "1", chữ hoa -> "0"; ghép lại và in
''',
         solution=r'''
s = input()
kq = ""
for ch in s:
    if ch.islower():
        kq += "1"
    else:
        kq += "0"
print(kq)
''',
         hints=["`aBCdeefG`: a thường → 1, B hoa → 0, C hoa → 0, rồi d e e f thường → 1111, G hoa → 0, được `10011110`.",
                "Duyệt từng ký tự, dùng `ch.islower()` (hoặc `ch.isupper()`) để biết chữ thường hay chữ hoa.",
                "Ghép các chữ số vào một xâu rồi in một lần để chúng nằm liền nhau trên một dòng."],
         explain=r'''
Mỗi ký tự cho đúng một chữ số theo quy tắc, và thứ tự duyệt giữ nguyên thứ tự trong xâu, nên xâu kết quả có
cùng độ dài với `s`. `islower()` trả về `True` với chữ thường. Trong C người ta thường kiểm tra
`'a' <= ch && ch <= 'z'`; ở Python có thể viết y hệt `"a" <= ch <= "z"`.
''',
         tests=[dict(stdin="aBCdeefG\n", stdout="10011110\n"),
                dict(stdin="a\n", stdout="1\n"),
                dict(stdin="Z\n", stdout="0\n"),
                dict(stdin="ABC\n", stdout="000\n"),
                dict(stdin="abc\n", stdout="111\n"),
                dict(stdin="HelloWorld\n", stdout="0111101111\n"),
                dict(stdin="PyThOn\n", stdout="010101\n")]),
    dict(id="lr-258", num=258, part="IV", topic="io", level=2, mode="stdin",
         title="Two String",
         statement=r'''
Xét quan hệ giữa hai xâu `a` và `b` có cùng độ dài, chỉ gồm chữ cái. Hai xâu gọi là **viết ngược nhau** nếu ở mọi
vị trí `i`, ký tự `a[i]` và `b[i]` là cùng một chữ cái nhưng một bên là chữ hoa, một bên là chữ thường
(ví dụ `ABCdeefG` và `abcDEEFg`).

**Input:** dòng đầu là xâu `a`, dòng thứ hai là xâu `b` (cùng độ dài, từ 1 đến 1000).

**Output:** `1` nếu hai xâu giống hệt nhau; `2` nếu hai xâu viết ngược nhau; `3` trong các trường hợp còn lại.
''',
         samples=1,
         starter=r'''
# Đọc a, b
# Giống hệt -> 1; mọi vị trí cùng chữ nhưng khác hoa/thường -> 2; còn lại -> 3
''',
         solution=r'''
a = input()
b = input()
if a == b:
    print(1)
elif a.swapcase() == b:    # swapcase(): đổi chữ hoa thành thường và ngược lại
    print(2)
else:
    print(3)
''',
         hints=['`ABCdeefG` và `abcDEEFg`: vị trí nào cũng cùng chữ cái nhưng đảo hoa/thường, nên in `2`. Chú ý "ngược" ở đây **không** phải đảo thứ tự xâu.',
                "Kiểm tra giống hệt bằng `a == b`. Với quan hệ viết ngược: đổi hoa/thường toàn bộ xâu `a` rồi so với `b`.",
                "Có thể duyệt từng vị trí: cần `a[i].lower() == b[i].lower()` và `a[i] != b[i]` ở **mọi** vị trí; chỉ một vị trí sai là in `3`."],
         explain=r'''
`a.swapcase()` biến mọi chữ hoa thành thường và ngược lại; xâu này bằng `b` đúng khi ở từng vị trí hai ký tự
là cùng chữ cái nhưng khác kiểu chữ. Vì xâu chỉ gồm chữ cái nên hai điều kiện `1` và `2` không thể cùng đúng.
Bẫy hay gặp: hiểu "viết ngược" là đảo thứ tự (`abc` và `cba` vẫn là `3`), hoặc chỉ so sánh không phân biệt
hoa thường (khi đó `Hello` và `hello` bị in nhầm `2`, trong khi chữ `ello` giống hệt nhau).
''',
         tests=[dict(stdin="ABCdeefG\nabcDEEFg\n", stdout="2\n"),
                dict(stdin="Hello\nHello\n", stdout="1\n"),
                dict(stdin="Hello\nhELLO\n", stdout="2\n"),
                dict(stdin="Hello\nhello\n", stdout="3\n"),
                dict(stdin="abc\nabd\n", stdout="3\n"),
                dict(stdin="x\nX\n", stdout="2\n"),
                dict(stdin="abc\ncba\n", stdout="3\n")]),
]

PROBLEMS += [
    dict(id="lr-259", num=259, part="IV", topic="io", level=1, mode="stdin",
         title="Đối xứng xâu",
         statement=r'''
Một học sinh viết các xâu ký tự ra giấy trong giờ học và phát hiện có những xâu **đối xứng** (đọc từ trái sang phải
hay từ phải sang trái đều giống nhau). Hãy kiểm tra một xâu có đối xứng hay không. So sánh chính xác từng ký tự
(phân biệt chữ hoa và chữ thường).

**Input:** một dòng chứa xâu `s` (độ dài từ 1 đến 1000, không chứa dấu cách).

**Output:** `Yes` nếu `s` là xâu đối xứng, `No` nếu không.
''',
         samples=1,
         starter=r'''
# Đọc xâu s
# So sánh s với xâu đảo ngược của nó rồi in Yes hoặc No
''',
         solution=r'''
s = input()
if s == s[::-1]:        # s[::-1] là xâu s viết ngược
    print("Yes")
else:
    print("No")
''',
         hints=["`abccba` đọc ngược vẫn là `abccba` nên là xâu đối xứng; `ab` đọc ngược thành `ba`, không đối xứng.",
                "Xâu đối xứng khi và chỉ khi nó bằng chính xâu đảo ngược của nó; Python đảo xâu bằng `s[::-1]`.",
                "Cách không dùng phép cắt: so `s[i]` với `s[n - 1 - i]` cho `i` từ 0 đến `n // 2 - 1`, chỉ cần một cặp khác nhau là không đối xứng."],
         explain=r'''
`s[::-1]` tạo xâu đảo ngược; xâu bằng chính nó khi đảo ngược nghĩa là ký tự thứ `i` từ đầu trùng ký tự thứ `i`
từ cuối với mọi `i`, đúng định nghĩa đối xứng. Xâu một ký tự luôn đối xứng.
Lưu ý: phần OUTPUT của sách yêu cầu in `Yes`/`No` nhưng bảng ví dụ lại ghi `YES`; ở đây làm theo phần OUTPUT
nên ví dụ đã được sửa thành `Yes`.
''',
         tests=[dict(stdin="abccba\n", stdout="Yes\n"),
                dict(stdin="a\n", stdout="Yes\n"),
                dict(stdin="ab\n", stdout="No\n"),
                dict(stdin="abcba\n", stdout="Yes\n"),
                dict(stdin="Abba\n", stdout="No\n"),
                dict(stdin="racecar\n", stdout="Yes\n"),
                dict(stdin="abca\n", stdout="No\n")]),
    dict(id="lr-260", num=260, part="IV", topic="io", level=1, mode="stdin",
         title="Perfect String",
         statement=r'''
*(Tác giả: Nguyễn Long Nhật)* Một xâu được gọi là **hoàn hảo** nếu có đủ cả ba yếu tố:

- có ít nhất một chữ cái thường,
- có ít nhất một chữ cái in hoa,
- có ít nhất một chữ số.

Cho một xâu, hãy cho biết nó có hoàn hảo không.

**Input:** một dòng chứa xâu `s` (độ dài từ 1 đến 1000, có thể chứa dấu cách và các ký tự khác).

**Output:** `Perfect` nếu `s` là xâu hoàn hảo, ngược lại in `Not perfect`.
''',
         samples=1,
         starter=r'''
# Đọc xâu s, dùng ba biến cờ: có chữ thường, có chữ hoa, có chữ số
# Duyệt từng ký tự để bật cờ, cuối cùng kiểm tra cả ba cờ
''',
         solution=r'''
s = input()
co_thuong = False
co_hoa = False
co_so = False
for ch in s:
    if ch.islower():
        co_thuong = True
    elif ch.isupper():
        co_hoa = True
    elif ch.isdigit():
        co_so = True
if co_thuong and co_hoa and co_so:
    print("Perfect")
else:
    print("Not perfect")
''',
         hints=["`a1Abc` có chữ thường (`a`), chữ hoa (`A`) và chữ số (`1`) nên là `Perfect`; `abc` thiếu chữ hoa và chữ số.",
                "Dùng ba biến cờ, ban đầu là `False`; duyệt từng ký tự, gặp loại nào thì bật cờ của loại đó thành `True`.",
                "Sau vòng lặp mới kết luận: chỉ `Perfect` khi cả ba cờ đều `True` (dùng `and`). Các ký tự khác (dấu cách, dấu câu) không ảnh hưởng."],
         explain=r'''
Mỗi cờ ghi nhận "đã gặp ít nhất một ký tự loại này"; vì cờ chỉ được bật chứ không tắt, sau khi duyệt hết xâu
ba cờ cho biết chính xác xâu có đủ ba loại hay không. Lỗi hay gặp là kết luận ngay trong vòng lặp (in `Not perfect`
khi ký tự đầu không thỏa) hoặc dùng `or` thay cho `and`. Cách ngắn hơn:
`any(ch.islower() for ch in s)` và tương tự cho chữ hoa, chữ số.
''',
         tests=[dict(stdin="a1Abc\n", stdout="Perfect\n"),
                dict(stdin="abc\n", stdout="Not perfect\n"),
                dict(stdin="ABC123\n", stdout="Not perfect\n"),
                dict(stdin="aB\n", stdout="Not perfect\n"),
                dict(stdin="Z9z\n", stdout="Perfect\n"),
                dict(stdin="hello World 2024!\n", stdout="Perfect\n"),
                dict(stdin="1234\n", stdout="Not perfect\n"),
                dict(stdin="x Y\n", stdout="Not perfect\n")]),
    dict(id="lr-261", num=261, part="V", topic="list", level=1, mode="stdin",
         title="Average",
         statement=r'''
Cho dãy số nguyên có độ dài `n`. Hãy tính **trung bình cộng của các phần tử không âm** (lớn hơn hoặc bằng 0)
trong dãy.

**Input:** dòng đầu là số `n` (1 ≤ n ≤ 10^5); dòng tiếp theo gồm `n` số nguyên cách nhau một dấu cách, giá trị
tuyệt đối không vượt quá 10^9. Đảm bảo có ít nhất một phần tử không âm.

**Output:** trung bình cộng các phần tử không âm, làm tròn đến **2 chữ số thập phân**.
''',
         samples=1,
         starter=r'''
# Đọc n và dãy số
# Cộng dồn và đếm các phần tử >= 0, rồi in tổng / số lượng với 2 chữ số thập phân
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
tong = 0
dem = 0
for x in a:
    if x >= 0:          # số 0 cũng là số không âm
        tong += x
        dem += 1
print(f"{tong / dem:.2f}")
''',
         hints=["Dãy `-3 4 -2 5 2` có các phần tử không âm là 4, 5, 2: trung bình là 11 / 3 = 3.666..., in `3.67`.",
                "Dùng hai biến: tổng và số lượng các phần tử `x >= 0`. Kết quả là tổng chia số lượng (không phải chia `n`).",
                'Số 0 cũng là số không âm nên phải được đếm. In bằng `f"{tb:.2f}"` để luôn có đúng 2 chữ số thập phân.'],
         explain=r'''
Chỉ các phần tử `x >= 0` tham gia cả tổng lẫn số lượng, nên `tong / dem` đúng là trung bình cộng cần tìm;
đề đảm bảo `dem > 0` nên không chia cho 0. Ba lỗi hay gặp: chia cho `n` thay vì `dem`, dùng `x > 0` làm sót
các số 0, và in thiếu định dạng (`3.6666666666666665`). Trong C cần ép kiểu `(double)tong / dem`; phép `/`
của Python luôn cho số thực.
''',
         tests=[dict(stdin="5\n-3 4 -2 5 2\n", stdout="3.67\n"),
                dict(stdin="1\n0\n", stdout="0.00\n"),
                dict(stdin="3\n-1 -2 7\n", stdout="7.00\n"),
                dict(stdin="4\n1 2 3 4\n", stdout="2.50\n"),
                dict(stdin="6\n0 -5 0 -5 1 -5\n", stdout="0.33\n"),
                dict(stdin="3\n1000000000 1000000000 999999999\n", stdout="999999999.67\n"),
                dict(stdin="300\n-105713929 -393515685 884548926 363736166 564708458 267541240 -967450668 232591265 -221388694 338607326 -988961208 171030839 93387218 -777754826 928797455 806395092 908970578 -352847156 -95282921 989057805 969237862 -649509955 33376016 -829534549 -115863466 -282994247 -478340888 502851628 295176476 -786412019 544215409 921540284 970882019 327393969 38435711 -71752090 182393064 746784279 -942331232 49344835 -424220977 829851331 -494254686 156977241 674396210 875936445 -304861150 246176554 -309187175 716860994 -952181157 698522367 -797962667 -303786779 -855978521 -778514872 -19393983 502517711 -890599676 712254239 -853098025 -179951453 -788899421 -11250379 496225571 510963630 390903982 -222353520 881868705 -938121663 100668220 -505836301 -565550289 -915930686 -149412867 -337436269 279812998 -721248453 754506424 292107880 294036189 -793671278 18829716 -622026482 165363592 889211312 999633220 -184765263 757178453 305247870 745218899 -165728761 -511299936 482385359 -809587058 -341829563 -804087884 -499040854 -455637802 610838870 -804919785 630112080 -164155608 596999406 -304850681 938086128 -215962269 -198157139 591606244 -759686975 292542719 526568157 933580966 29043555 -158946132 -967126907 225657161 275791290 434971787 889364243 -374668348 -415437035 694605566 -34486189 -518408309 -115618911 978297228 -639432561 -631581553 -580281755 -734064374 -761202100 -109702952 -592805081 -744375689 -251216744 -111572135 -765338625 -525382355 -778225975 -259425703 -349612310 -767436654 -736783839 -164205087 -880069961 28755652 429549412 -960295264 -401915441 265995676 -575696640 193742892 -986156376 -214414190 -709622594 -671984162 803037902 818215263 782449411 959986021 -196124061 605568168 -874013418 -778445313 -950496772 683746357 868346549 -97254683 -191874579 139818667 423265131 -335063298 193781887 -159804128 -512507881 210072204 -52064947 649015425 -488929513 -977951383 -998306464 -464711212 -922461932 992499688 -752585366 -415589237 799127798 993308399 411970657 -226904619 -978856663 -139639902 -271419781 -64675581 -94363354 668838902 809228546 513295640 -77873756 -951496806 229306341 -590187438 -450352407 -271811184 -20181662 -248037692 904669341 -220651515 439899427 -338902083 53525922 -118047770 781470972 -731147954 -376399477 -544227765 276450238 -258567124 646829410 560013900 -771124580 -661226955 791677557 -815580599 467642292 -165505464 -248934311 -136706426 484225261 587512332 662068421 -476569420 -642272541 -272834256 -216055370 -62486712 -447905348 394626749 -702595132 -192387557 -917051640 575189899 289625248 -337453706 924438486 -175171485 281883214 853418087 714042128 -323941716 264009007 46708904 367895039 -758881704 -666356114 -41257299 582813330 845319061 818714228 353366339 848321810 519318119 379631864 86316422 -501855818 372971897 837238630 953505065 -559351569 742908607 -811291448 583153700 231148335 879872497 822895674 -245616646 358464908 765907495 665624383 -465510015 747864194 -699578168 -415690607 841218124 -438963008 422698883 -289486634 -898067603 80331339 892385694 -764430952 80038446 -172327132 471573551 543960968 71394767 -410535034 -790509510 545902037\n", stdout="541016637.29\n")]),
    dict(id="lr-262", num=262, part="V", topic="list", level=1, mode="stdin",
         title="Max Element",
         statement=r'''
Cho dãy số nguyên có độ dài `n`. Hãy in ra **phần tử lớn nhất** của dãy.

**Input:** dòng đầu là số `n` (1 ≤ n ≤ 10^5); dòng tiếp theo gồm `n` số nguyên cách nhau một dấu cách, giá trị
tuyệt đối không vượt quá 10^9.

**Output:** phần tử lớn nhất của dãy.
''',
         samples=1,
         starter=r'''
# Đọc n và dãy số
# Giữ biến lớn nhất, duyệt dãy và cập nhật khi gặp số lớn hơn
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
lon_nhat = a[0]         # bắt đầu từ phần tử đầu tiên, không phải từ 0
for x in a:
    if x > lon_nhat:
        lon_nhat = x
print(lon_nhat)
''',
         hints=["Dãy `5 -3 7 -1 6` có phần tử lớn nhất là 7.",
                "Giữ một biến `lon_nhat`, duyệt từng phần tử, gặp số lớn hơn thì cập nhật.",
                "Bẫy: khởi tạo `lon_nhat = 0` sẽ sai khi mọi số đều âm. Hãy khởi tạo bằng `a[0]`. (Python có sẵn `max(a)`.)"],
         explain=r'''
Sau khi duyệt phần tử thứ `k`, biến `lon_nhat` luôn bằng giá trị lớn nhất trong `k` phần tử đầu, nên khi duyệt
xong nó là phần tử lớn nhất của cả dãy. Khởi tạo bằng `a[0]` bảo đảm giá trị ban đầu là một phần tử thật của dãy;
khởi tạo bằng 0 sẽ in sai `0` với dãy `-1 -2 -3`. Hàm có sẵn `max(a)` cho cùng kết quả.
''',
         tests=[dict(stdin="5\n5 -3 7 -1 6\n", stdout="7\n"),
                dict(stdin="1\n-5\n", stdout="-5\n"),
                dict(stdin="3\n-1 -2 -3\n", stdout="-1\n"),
                dict(stdin="4\n1000000000 -1000000000 0 999999999\n", stdout="1000000000\n"),
                dict(stdin="5\n2 2 2 2 2\n", stdout="2\n"),
                dict(stdin="300\n-143208331 -321820781 798691964 -487016231 -794319575 -170538011 -113320840 12149574 -145284846 687694077 -777847993 595185458 -947148547 215525758 -21639416 956562225 546496578 -350684170 -164354689 8800376 453910599 -304662121 88258957 45043625 298815287 -857856206 935618832 -321510720 785149962 -194793289 -452365689 443781800 539767953 394277383 -590240864 -6464609 394199915 651907016 447623781 -577537161 -362731502 -673069844 702253471 447791844 288805970 -119599953 -896421035 962501781 89547623 -438303135 714409661 996475808 677465639 -250394109 -631494339 398978798 -263022422 -698744846 143946931 -361086269 351334755 226023170 -395115354 -728262921 452931598 -405277204 -852043570 -208500426 23841431 -492939276 -80426305 -303032816 267987284 957945172 -99419107 549404752 -457441348 -717835209 485408372 671500544 632262279 711100350 519452252 -612653717 703537689 -930984147 482490259 917913362 972516059 -301443715 -79210155 880827093 200989174 -312687150 -234496383 -161486733 -973541531 -779545329 644422770 -248405420 308873846 377771742 320833416 916581538 -828867351 528033622 -477549028 -284172622 -132980142 -305663055 -565083798 -415121901 365785700 -182186701 178791178 -635821523 462629767 -222423385 -745348729 -742565366 81384739 -810918986 -313646156 789725050 -110777678 679057917 307431417 27795055 -886539452 201023597 -165001519 -386917487 -982298394 -959132579 880857324 763885007 624344286 -358743824 383405582 -16819783 876680673 -9306920 458353529 -877986432 488703199 457152572 -258068272 -399460088 -143484435 517443326 248749609 -818694004 236856932 561376745 751213168 76851012 -125054764 687866100 913957739 -392732416 30937253 -277678409 637884722 -455966325 -489860263 -799527935 -272362096 -441342324 -918721175 -511924085 559663702 476756379 626649440 -388769842 -529710667 712917261 -530767204 -993266688 131000966 -459376172 130212604 150304978 -412481270 221497166 932338683 478672428 670136696 -9924634 9995492 -947945859 2296345 -871912767 402227946 -490957165 -987928285 -137042264 -352861644 269859767 -164441534 63834557 -668942047 431042161 961379940 -361515012 -860349624 822754859 -583436372 715423504 312685054 -2157769 -535182296 -488646182 16383284 752511537 -926451596 -615095498 747578073 -650164546 896573146 234555202 -943674100 59767376 998700694 -940874930 318104851 995221272 -939725884 171133282 -169737823 -346901344 515996133 161913018 -954258693 -349235804 -452505491 569765709 -183700718 551174011 770262038 643514702 -47293346 998276700 -622329820 -737357705 609817061 116629565 108628320 579271297 956779542 -325961160 936685961 139422932 -316642046 730045290 -518564320 483440489 317542623 -17661500 306363844 -491810135 218601361 497443195 -836758411 467793769 91949581 890889965 -721630189 547123759 344602598 -753065744 676342960 -957385617 97447705 -76844226 288181691 645049724 514798651 -142595829 -220084295 -763809089 668036953 -203844061 -539643491 -800409334 934766426 14013938 -401509632 640021998 -632184593 972624684 -448850957 -583631879 -10333831 -862823368 -128110407 254857104 -532397108 -738786810 763954928 -228939315\n", stdout="998700694\n")]),
    dict(id="lr-263", num=263, part="V", topic="list", level=1, mode="stdin",
         title="Min Element",
         statement=r'''
Cho dãy số nguyên có độ dài `n`. Hãy in ra **phần tử nhỏ nhất** của dãy.

**Input:** dòng đầu là số `n` (1 ≤ n ≤ 10^5); dòng tiếp theo gồm `n` số nguyên cách nhau một dấu cách, giá trị
tuyệt đối không vượt quá 10^9.

**Output:** phần tử nhỏ nhất của dãy.
''',
         samples=1,
         starter=r'''
# Đọc n và dãy số
# Giữ biến nhỏ nhất, duyệt dãy và cập nhật khi gặp số nhỏ hơn
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
nho_nhat = a[0]
for x in a:
    if x < nho_nhat:
        nho_nhat = x
print(nho_nhat)
''',
         hints=["Dãy `5 9 2 7 9` có phần tử nhỏ nhất là 2.",
                "Giống bài tìm lớn nhất nhưng đổi chiều so sánh: gặp số nhỏ hơn thì cập nhật.",
                'Khởi tạo bằng `a[0]` (không phải 0 hay một số "đủ lớn" tự đặt). Python có sẵn `min(a)`.'],
         explain=r'''
Biến `nho_nhat` luôn là giá trị nhỏ nhất trong các phần tử đã duyệt, nên cuối vòng lặp là nhỏ nhất của cả dãy.
Khởi tạo bằng 0 sẽ sai khi mọi số đều dương (in 0 dù 0 không có trong dãy). Nếu muốn khởi tạo bằng một số
"rất lớn" thì phải lớn hơn 10^9, ví dụ `float("inf")`; dùng `a[0]` là an toàn nhất.
''',
         tests=[dict(stdin="5\n5 9 2 7 9\n", stdout="2\n"),
                dict(stdin="1\n7\n", stdout="7\n"),
                dict(stdin="3\n1 2 3\n", stdout="1\n"),
                dict(stdin="4\n-1000000000 5 -3 0\n", stdout="-1000000000\n"),
                dict(stdin="5\n10 20 30 40 -1\n", stdout="-1\n"),
                dict(stdin="300\n373469600 -460670529 -59215235 -859396228 182685258 -286489037 267432706 -817973592 522075428 264553497 -452373186 84951131 -577282704 161436209 -423601484 -263824163 -118241497 621695480 -352548448 -147655283 20298629 77372528 588701760 -909736986 907767720 -298825764 219954637 -211192666 119523753 155246921 -796099520 -378978311 -336750868 819392362 932628364 578893748 168805969 672483755 592680641 404254835 564470732 69995118 -7844550 -483415246 707817301 478875935 694781985 -465022314 532985238 -439739050 447897832 65304237 947921064 -707367493 -215970189 -309046612 413539695 839883213 735066381 -58805326 -818203536 -137940222 -355331740 15467376 -737059369 -218839899 -207966461 3270364 14758739 434849343 -50180065 171973997 458447319 -154056189 -613061423 -185035349 -292732854 -135456653 6447036 916858330 505343477 -99201418 -2864333 -991195280 239106305 328421220 -668652554 -270338435 590142598 -100319854 21585360 811705777 199772233 746034081 956488508 -244894349 785634736 -862192837 -829033661 131822350 -941537822 325146036 207290321 -115791238 449143882 -945730620 511303388 208772997 90891993 -574685403 25395812 852977554 999043974 -692023727 -340975246 -300144847 34318349 -107340215 865211685 958074691 -242911799 656736764 88944312 413971809 -893393674 -163477141 -9234072 -519821250 954205199 -236120191 -462870390 665277754 128471344 -739716412 -374550885 309377383 520546621 -594337432 -674235138 -83031032 166356556 712085593 146984868 -27383674 851447038 665264101 402216278 -431235893 -640727746 -942040403 171828924 636381538 868557931 878876742 -160858000 -342486954 735787356 -284489867 -371321341 492219195 -544830616 177825774 -113467390 259848231 151982539 -197381271 -39870973 -633114627 -417916890 376732231 -962591130 -477161337 995990941 -434780584 100442781 -141953012 18012022 -512272971 -886976454 172394529 698275938 -769033514 -709118905 872238216 877678086 593984873 979501799 335444384 -609685048 976730226 -814445432 -361580176 -953227810 -45565215 48563416 538636023 778134348 -71381850 -752842985 329495718 -226741720 395847947 -484717006 -214302642 956267199 -874393079 -25156515 -913290003 732510289 935758334 -325582994 325531141 538218003 -657261899 375716740 72675952 400680505 -203578976 825051086 -32288041 -179392275 -317223069 935855795 -832317347 -658961728 118163144 325956482 -702299583 87057577 37971971 81486919 -460202806 38104555 -90969811 -336652139 -539254797 787283976 -418065808 679625051 143492974 -461422063 751672258 604028496 -903535380 69220756 492482040 974369315 558465833 -134705861 330985328 72584697 -776203187 906437251 997714626 359673061 -835749532 -865733973 368468521 -285058115 -954335335 987781149 -433353905 923924397 -21639760 -528556772 680434704 742729635 65494646 -875394907 -667518999 582942786 11664247 -886506456 -186945049 -939698257 -119978193 249285289 -963918764 -817787170 -860675012 868117567 326010755 270012559 -74396106 756583498 -384941283 401054794 -588807879 -831139570 -42482931 -221614316 -270418539 304021138 -145588307 -952820485 -53083544 -431792679 -93770962 -704553622 492426521\n", stdout="-991195280\n")]),
    dict(id="lr-264", num=264, part="V", topic="list", level=1, mode="stdin",
         title="Consecutive Gaps",
         statement=r'''
Cho dãy số nguyên có độ dài `n`. Hãy tìm **khoảng cách lớn nhất giữa hai phần tử liên tiếp**, tức giá trị lớn nhất
của `|a[i+1] - a[i]|`.

**Input:** dòng đầu là số `n` (2 ≤ n ≤ 10^5); dòng tiếp theo gồm `n` số nguyên cách nhau một dấu cách, giá trị
tuyệt đối không vượt quá 10^9.

**Output:** khoảng cách lớn nhất giữa hai phần tử liên tiếp.
''',
         samples=1,
         starter=r'''
# Đọc n và dãy số
# Duyệt các cặp kề nhau (a[i], a[i+1]), tính trị tuyệt đối hiệu và giữ giá trị lớn nhất
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
lon_nhat = 0
for i in range(n - 1):              # cặp cuối cùng là (a[n-2], a[n-1])
    kc = abs(a[i + 1] - a[i])
    if kc > lon_nhat:
        lon_nhat = kc
print(lon_nhat)
''',
         hints=["Dãy `2 8 -2 10 4` có các khoảng cách 6, 10, 12, 6; lớn nhất là 12.",
                "Duyệt `i` từ 0 đến `n - 2`, tính `abs(a[i + 1] - a[i])` và giữ giá trị lớn nhất.",
                "Bẫy: cho `i` chạy tới `n - 1` thì `a[i + 1]` vượt chỉ số; quên `abs` thì khoảng cách khi dãy giảm bị âm."],
         explain=r'''
Có đúng `n - 1` cặp liên tiếp, ứng với `i = 0 .. n-2`, và vòng lặp xét đủ cả. Khoảng cách luôn không âm nên có thể
khởi tạo `lon_nhat = 0`. Hiệu có thể tới 2·10^9, vượt kiểu `int` 32 bit của C (phải dùng `long long`), còn số nguyên
Python không bị tràn. Cách ngắn: `max(abs(a[i + 1] - a[i]) for i in range(n - 1))`.
''',
         tests=[dict(stdin="5\n2 8 -2 10 4\n", stdout="12\n"),
                dict(stdin="2\n5 5\n", stdout="0\n"),
                dict(stdin="2\n-1000000000 1000000000\n", stdout="2000000000\n"),
                dict(stdin="4\n1 2 3 4\n", stdout="1\n"),
                dict(stdin="5\n10 1 10 1 10\n", stdout="9\n"),
                dict(stdin="3\n7 -7 0\n", stdout="14\n"),
                dict(stdin="300\n925184157 780231637 635095644 891826042 -536357076 215080097 700733166 983893275 74847673 -973419908 754204429 -999549366 -893086966 235245064 674874875 214276661 -625155047 -729484865 -5193409 -436710484 46652922 -497005514 431278610 -555147850 -91666465 51210712 -613374680 920192011 -206088125 574803260 -745831222 163699860 -354542402 75514484 -141617703 285828250 -440690566 -812810723 533737348 45364560 430375131 -984684814 -18904840 -577160139 -263586948 -115379657 -631041140 -135787621 -67668303 687488011 -467157554 -660570195 433009420 -722201018 143944962 -157356163 -933148793 -354474157 377751318 -895988060 -695487400 453803223 322385717 -576959693 818088842 881321484 343373260 -391090995 792260968 -836806384 401550276 -540328534 -633118582 -924451453 615527837 748526913 -100131175 -102872044 93737698 -841216313 -529060762 -38429195 354578512 -445497153 -323339483 -774678660 -250294933 690840004 -593436624 496712142 456438842 552912198 -259619060 -423486829 -904342885 715031838 -916824750 866895763 -909300766 -22707226 932483355 -426767645 -881239649 747677651 358124991 287439751 -988095227 -418652659 -76140237 345335380 880826682 -522175550 778008392 -60688054 -35984705 427959127 294664834 202535474 -494928613 131625492 -186193190 -237238066 625189338 216400032 564505737 -257527275 -476250761 -399462280 298826981 751647491 -352764463 50771700 40874250 -831930870 -506159944 -851969799 -592018542 720825472 84425031 -160102041 -24996985 -518749178 288978464 897021648 725013423 986862693 807859852 -439999944 -414608697 55055921 729285873 -835118785 16778187 423208230 -498908982 595271232 676784623 -788083993 -203921100 -352646232 -866658656 282161112 -437356325 -170552893 -457539837 -815710585 -743868597 -20334663 577380942 750543633 -6490148 990968748 -988838783 -407973212 983982929 844465406 -725713128 639783220 -695672361 411033625 -816085763 -968929832 637645546 85183617 898696416 589902148 -986899202 -203252350 784548204 661163533 -934470298 909007609 -586167488 -135651428 988417347 569280178 -868708910 731960434 -87558211 528390326 398452688 -598377466 -604951591 -787226552 -881459487 -372920676 845093313 271741935 572219540 699167749 561053455 -290508027 301034765 630510497 283030842 544293765 -356624718 38074410 -593088556 194674126 -492834403 -10455838 682263519 562764992 -826533555 672172927 -25460565 -351263381 -657261776 401429222 630034582 -419152651 88094556 -962102340 -796786019 832250587 -735490893 -163083185 -801171748 724181594 -845499862 747683640 -842739029 782012345 935010590 -402698232 486038591 790435439 280380971 659979169 912166312 -907128026 368424353 -87259311 -395754214 926108035 742975767 922754024 -344323110 -985613095 333395115 -2811837 60476404 695516478 430478700 -843563473 525353217 -70864202 463243243 689421897 -536067991 194246975 -830175410 -651773793 -106525822 -924926684 426915528 266040994 693785643 -511520189 186349076 313413963 -799025815 -864328338 272059659 74252194 -99478965 -231513883 -224536250 751090517 340502690 424848594 498375935 198997494 -181956773 -849712594 297390697 915354796 -436596575 226791888\n", stdout="1979807531\n")]),
    dict(id="lr-265", num=265, part="V", topic="list", level=1, mode="stdin",
         title="Easy Counting 1",
         statement=r'''
Cho dãy số nguyên có độ dài `n` và số nguyên `x`. Hãy đếm số phần tử **lớn hơn hoặc bằng `x`**.

**Input:** dòng đầu gồm hai số `n` và `x` (1 ≤ n ≤ 10^5, |x| ≤ 10^9); dòng tiếp theo gồm `n` số nguyên cách nhau
một dấu cách, giá trị tuyệt đối không vượt quá 10^9.

**Output:** số phần tử lớn hơn hoặc bằng `x`.
''',
         samples=1,
         starter=r'''
# Đọc n, x và dãy số
# Đếm các phần tử a[i] >= x
''',
         solution=r'''
n, x = map(int, input().split())
a = list(map(int, input().split()))
dem = 0
for v in a:
    if v >= x:
        dem += 1
print(dem)
''',
         hints=["Với `x = 6` và dãy `3 5 2 8 6`: các số 8 và 6 thỏa (6 bằng `x` vẫn được tính), kết quả 2.",
                "Mẫu đếm: khởi tạo `dem = 0` trước vòng lặp, tăng khi gặp phần tử `>= x`.",
                "Chú ý dòng đầu có **hai** số; dùng `>=` chứ không phải `>`."],
         explain=r'''
Mỗi phần tử được xét đúng một lần và chỉ được đếm khi `v >= x`, nên `dem` là số phần tử thỏa mãn.
Lỗi hay gặp là dùng `>` (bỏ sót các phần tử bằng `x`) hoặc đọc dòng đầu như chỉ có một số.
Cách ngắn: `sum(1 for v in a if v >= x)`.
''',
         tests=[dict(stdin="5 6\n3 5 2 8 6\n", stdout="2\n"),
                dict(stdin="1 5\n5\n", stdout="1\n"),
                dict(stdin="3 10\n1 2 3\n", stdout="0\n"),
                dict(stdin="4 -5\n-5 -6 0 -4\n", stdout="3\n"),
                dict(stdin="5 1000000000\n1000000000 999999999 -1 1000000000 0\n", stdout="2\n"),
                dict(stdin="6 0\n0 0 0 -1 1 2\n", stdout="5\n"),
                dict(stdin="300 17\n214 989 -12 668 -744 383 281 -969 -71 115 -432 -355 -304 56 227 -618 -714 574 -894 922 -173 461 398 70 344 -317 -457 -161 917 -97 12 413 37 -884 -500 -169 342 668 955 -563 -673 949 348 829 382 338 -731 -779 857 -560 -558 -640 -819 -254 907 -485 967 -856 -899 193 -573 -731 779 -315 237 539 -686 -450 -50 -100 299 -378 650 816 206 552 688 150 788 -359 946 381 -786 855 -996 -449 760 -228 -310 -355 20 355 -984 11 297 636 -188 -49 417 959 -470 -924 -138 -524 384 -525 316 19 18 -499 359 434 -314 587 -228 -560 -35 -787 -528 -936 473 550 104 815 137 998 -892 -703 -524 126 -29 -936 573 511 133 315 879 225 -401 -530 -630 708 543 -928 150 31 702 -343 -988 -239 205 -271 -477 570 290 111 -18 618 -602 507 926 259 571 418 504 878 424 -489 867 874 720 819 -199 932 -365 -498 -975 360 -537 946 -233 987 -459 948 386 -479 430 627 47 106 878 -202 -418 644 -559 -196 -780 641 -197 116 517 386 739 534 -442 154 758 -652 495 607 920 113 648 794 466 621 867 478 398 419 -99 922 -47 965 731 626 613 523 -929 -578 -462 -117 -911 571 -39 915 -446 842 -843 18 -186 370 -621 -630 -444 -486 -679 919 503 628 -92 -731 -823 621 -674 999 -782 -53 -644 -809 -540 -31 391 -723 779 -521 84 860 -405 63 832 -790 -840 323 514 -768 -769 -536 -224 864 407 -551 -437 358 354 332 -902 425 -33 -19 73 -661 59 -944 -441 -516 -20 25 764 525\n", stdout="159\n")]),
    dict(id="lr-266", num=266, part="V", topic="list", level=2, mode="stdin",
         title="Palindrome Sequence",
         statement=r'''
Một dãy số gọi là **đối xứng** nếu đọc từ trái sang phải hay từ phải sang trái đều giống nhau. Ví dụ dãy
(1, 3, 3, 1) và (6, 9, 0, 9, 6) đối xứng, còn dãy (2, 7, 9) thì không. Dãy chỉ có 1 số được coi là đối xứng.

**Bài có nhiều test:** dữ liệu vào gồm nhiều bộ test liên tiếp, đọc đến hết dữ liệu.

**Input:** mỗi bộ test gồm hai dòng: dòng đầu là số `n` (1 ≤ n ≤ 10^5), dòng sau gồm `n` số nguyên cách nhau
một dấu cách, giá trị tuyệt đối không vượt quá 10^9.

**Output:** với mỗi bộ test, in `YES` nếu dãy đối xứng, ngược lại in `NO` (mỗi kết quả một dòng).
''',
         samples=1,
         starter=r'''
import sys
# Đọc mọi dòng không rỗng; mỗi bộ test chiếm 2 dòng (n và dãy số)
# Với mỗi dãy, so sánh với dãy đảo ngược rồi in YES/NO
''',
         solution=r'''
import sys

dong = []
for line in sys.stdin:
    if line.strip() != "":      # bỏ qua dòng trống nếu có
        dong.append(line)

# Mỗi bộ test gồm 2 dòng: dong[k] chứa n, dong[k + 1] chứa dãy số
for k in range(0, len(dong), 2):
    a = list(map(int, dong[k + 1].split()))
    if a == a[::-1]:            # dãy bằng dãy đảo ngược của nó
        print("YES")
    else:
        print("NO")
''',
         hints=["Ví dụ có hai bộ test: `1 5 10 10 5 1` đọc ngược vẫn vậy → `YES`; `1 9 9 9` đọc ngược là `9 9 9 1` → `NO`.",
                "Dãy đối xứng khi `a[i] == a[n - 1 - i]` với mọi `i`, hay gọn hơn: `a == a[::-1]`.",
                "Vì không biết trước số bộ test, đọc toàn bộ các dòng bằng `for line in sys.stdin`, rồi xử lý từng cặp dòng (dòng `n`, dòng dãy số)."],
         explain=r'''
So sánh danh sách với bản đảo ngược của nó kiểm tra đúng mọi cặp phần tử đối xứng nhau; dãy 1 phần tử luôn bằng
bản đảo ngược nên in `YES`. Phần khó của bài là đọc nhiều bộ test: gom các dòng không rỗng vào list, mỗi bộ test chiếm
đúng hai dòng liên tiếp nên duyệt `k = 0, 2, 4, ...`. Nên chuyển sang `int` trước khi so sánh để cách viết số
không ảnh hưởng tới kết quả. Ví dụ của sách gồm hai bộ test trong cùng một input, nên ở đây bài được làm theo
dạng nhiều test.
''',
         tests=[dict(stdin="6\n1 5 10 10 5 1\n4\n1 9 9 9\n", stdout="YES\nNO\n"),
                dict(stdin="1\n5\n", stdout="YES\n"),
                dict(stdin="2\n3 3\n2\n3 4\n", stdout="YES\nNO\n"),
                dict(stdin="5\n1 2 3 2 1\n", stdout="YES\n"),
                dict(stdin="3\n-1 0 1\n", stdout="NO\n"),
                dict(stdin="4\n1000000000 -7 -7 1000000000\n3\n1 2 1\n1\n-9\n", stdout="YES\nYES\nYES\n"),
                dict(stdin="6\n1 2 3 3 2 2\n", stdout="NO\n")]),
]

PROBLEMS += [
    dict(id="lr-267", num=267, part="V", topic="list", level=1, mode="stdin",
         title="Vị trí bé",
         statement=r'''
Cho dãy số nguyên có độ dài `n`. Mỗi thao tác được phép **đổi chỗ hai phần tử nằm cạnh nhau**.
Hãy tính số thao tác ít nhất để đưa phần tử nhỏ nhất của dãy về vị trí 1 (đầu dãy).
Nếu giá trị nhỏ nhất xuất hiện nhiều lần, chỉ cần đưa một trong các phần tử đó về đầu dãy.

**Input:** dòng đầu là số `n` (1 ≤ n ≤ 10^5); dòng tiếp theo gồm `n` số nguyên cách nhau một dấu cách, giá trị
tuyệt đối không vượt quá 10^9.

**Output:** số thao tác tối thiểu.
''',
         samples=1,
         starter=r'''
# Đọc n và dãy số
# Tìm vị trí xuất hiện đầu tiên của phần tử nhỏ nhất; số thao tác chính là khoảng cách tới đầu dãy
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
vt = 0                       # chỉ số của phần tử nhỏ nhất xuất hiện sớm nhất
for i in range(1, n):
    if a[i] < a[vt]:         # dùng < (không phải <=) để giữ vị trí xuất hiện đầu tiên
        vt = i
# Mỗi lần đổi chỗ với phần tử bên trái, phần tử nhỏ nhất tiến lên đúng 1 vị trí
print(vt)
''',
         hints=["Dãy `4 5 1 4 3`: số nhỏ nhất là 1 ở vị trí 3; đổi chỗ với số bên trái 2 lần là nó về đầu dãy, đáp án 2.",
                "Mỗi thao tác chỉ dời một phần tử đi 1 ô, nên phần tử ở chỉ số `i` (đếm từ 0) cần đúng `i` thao tác để về chỉ số 0.",
                "Nếu số nhỏ nhất xuất hiện nhiều lần, chọn lần xuất hiện **đầu tiên** (gần đầu dãy nhất): khi tìm, chỉ cập nhật vị trí khi gặp số nhỏ hơn hẳn (`<`)."],
         explain=r'''
Một thao tác đổi chỗ hai phần tử kề nhau chỉ dời phần tử nhỏ nhất đi tối đa 1 vị trí, nên từ chỉ số `i` cần ít nhất `i`
thao tác, và `i` thao tác (đổi liên tiếp với phần tử bên trái) là đủ. Vì vậy đáp án là chỉ số nhỏ nhất mà tại đó có giá trị
nhỏ nhất. Bẫy hay gặp: dùng `<=` khi tìm sẽ lấy lần xuất hiện **cuối** và cho đáp án lớn hơn.
Cách ngắn: `a.index(min(a))` (vì `index` trả về vị trí đầu tiên).
''',
         tests=[dict(stdin="5\n4 5 1 4 3\n", stdout="2\n"),
                dict(stdin="1\n7\n", stdout="0\n"),
                dict(stdin="3\n1 2 3\n", stdout="0\n"),
                dict(stdin="4\n5 4 3 2\n", stdout="3\n"),
                dict(stdin="6\n3 1 2 1 0 0\n", stdout="4\n"),
                dict(stdin="5\n2 -1 3 -1 4\n", stdout="1\n"),
                dict(stdin="300\n-776 -215 -488 -556 -853 138 -825 915 917 -772 -935 497 898 -695 299 -277 28 -129 -83 -333 57 310 264 293 -629 -884 429 -704 -293 318 -733 -358 -553 59 923 997 741 535 280 677 -203 40 981 208 737 809 -500 519 544 4 -827 -58 -446 922 -743 623 -949 233 -78 -79 508 -155 383 186 -450 289 -585 -955 -332 681 -829 68 -370 708 -920 14 364 204 -660 -203 -396 956 452 494 894 303 254 401 986 139 188 -462 -756 694 -579 439 281 -108 762 350 -101 398 -770 -734 -405 -356 -959 -209 761 539 840 -394 654 781 909 662 480 172 808 -40 8 -672 464 -424 453 -188 -605 -242 38 -726 330 413 779 164 -63 601 -889 436 -247 529 541 747 -972 -103 -829 908 -865 51 131 96 698 573 933 -918 -182 435 473 -324 -647 -787 -396 319 611 -632 421 -265 -616 -400 408 -283 -791 -84 542 -599 941 -384 308 -87 -541 -470 -225 853 -236 919 -636 -456 112 -282 -776 -422 75 275 244 925 429 392 -61 -616 925 835 -417 818 -136 429 143 -598 -127 751 82 -513 -117 811 -486 864 837 -121 -408 696 -147 -678 708 811 942 154 722 270 -402 670 565 -841 -455 -991 921 -803 140 307 -367 -587 24 -147 991 414 250 -62 882 217 -655 509 -758 -178 -503 775 -632 589 800 -630 -875 762 -690 -654 239 -193 553 -313 -292 -68 313 339 396 -677 617 -17 -40 973 810 510 17 712 604 -340 296 431 672 254 177 -158 230 379 885 -792 45 17 -120 -618 975 938 889 855 586 396\n", stdout="231\n")]),
    dict(id="lr-268", num=268, part="V", topic="list", level=2, mode="stdin",
         title="Beautiful Matrix",
         statement=r'''
Cho ma trận vuông `n × n` với `n` lẻ; ma trận có **đúng một ô mang số 1**, các ô còn lại mang số 0. Mỗi thao tác được
phép đổi chỗ **hai hàng kề nhau** hoặc **hai cột kề nhau**. Tính số thao tác ít nhất để đưa số 1 về **ô trung tâm**
của ma trận.

**Input:** dòng đầu là số `n` (1 ≤ n ≤ 99, `n` lẻ); `n` dòng tiếp theo, mỗi dòng gồm `n` số 0 hoặc 1 cách nhau một
dấu cách, mô tả một hàng của ma trận.

**Output:** số thao tác tối thiểu.
''',
         samples=1,
         starter=r'''
# Đọc ma trận, tìm hàng và cột của số 1
# Số thao tác = khoảng cách theo hàng + khoảng cách theo cột tới ô trung tâm
''',
         solution=r'''
n = int(input())
hang = 0
cot = 0
for i in range(n):
    row = input().split()
    for j in range(n):
        if row[j] == "1":
            hang = i
            cot = j
giua = n // 2                # chỉ số (đếm từ 0) của hàng/cột trung tâm
print(abs(hang - giua) + abs(cot - giua))
''',
         hints=["Ví dụ 5 × 5: số 1 ở hàng 2, cột 5; tâm là hàng 3, cột 3. Cần 1 lần đổi hàng và 2 lần đổi cột, tổng 3.",
                "Đổi hai hàng kề nhau chỉ làm số 1 dời lên/xuống 1 ô, đổi hai cột kề nhau chỉ dời trái/phải 1 ô. Hai việc độc lập với nhau.",
                "Tìm vị trí `(hang, cot)` của số 1; với chỉ số đếm từ 0, tâm là `(n // 2, n // 2)`. Đáp án: `abs(hang - n // 2) + abs(cot - n // 2)`."],
         explain=r'''
Mỗi thao tác chỉ thay đổi hàng **hoặc** cột của số 1 đúng 1 đơn vị, nên số thao tác ít nhất là khoảng cách theo hàng cộng
khoảng cách theo cột (khoảng cách Manhattan), và có thể đạt được bằng cách đổi liên tiếp về phía tâm. Với `n` lẻ, chỉ số
tâm đếm từ 0 là `n // 2` (đếm từ 1 là `(n + 1) / 2`). Lỗi hay gặp là trộn hai cách đếm này, lệch đi 1. Đây là bài
Codeforces 263A "Beautiful Matrix".
''',
         tests=[dict(stdin="5\n0 0 0 0 0\n0 0 0 0 1\n0 0 0 0 0\n0 0 0 0 0\n0 0 0 0 0\n", stdout="3\n"),
                dict(stdin="1\n1\n", stdout="0\n"),
                dict(stdin="3\n1 0 0\n0 0 0\n0 0 0\n", stdout="2\n"),
                dict(stdin="3\n0 0 0\n0 1 0\n0 0 0\n", stdout="0\n"),
                dict(stdin="5\n0 0 0 0 0\n0 0 0 0 0\n0 0 0 0 0\n0 0 0 0 0\n1 0 0 0 0\n", stdout="4\n"),
                dict(stdin="7\n0 0 0 0 0 0 0\n0 0 0 0 0 1 0\n0 0 0 0 0 0 0\n0 0 0 0 0 0 0\n0 0 0 0 0 0 0\n0 0 0 0 0 0 0\n0 0 0 0 0 0 0\n", stdout="4\n"),
                dict(stdin="9\n0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 1\n", stdout="8\n")]),
    dict(id="lr-269", num=269, part="V", topic="list", level=2, mode="stdin",
         title="Sum 1",
         statement=r'''
Cho ma trận vuông `n × n`. Tính tổng các phần tử nằm trên **hai đường chéo** của ma trận (đường chéo chính đi từ góc
trên trái xuống góc dưới phải, đường chéo phụ đi từ góc trên phải xuống góc dưới trái). Phần tử nằm trên cả hai đường
chéo (ô trung tâm khi `n` lẻ) chỉ được tính **một lần**.

**Input:** dòng đầu là số `n` (1 ≤ n ≤ 100); `n` dòng tiếp theo, mỗi dòng gồm `n` số nguyên cách nhau một dấu cách
(giá trị tuyệt đối không vượt quá 1000), mô tả một hàng của ma trận.

**Output:** tổng các phần tử trên hai đường chéo.
''',
         samples=1,
         starter=r'''
# Đọc ma trận thành list các hàng
# Cộng a[i][i] và a[i][n-1-i]; nếu hai ô trùng nhau thì chỉ cộng một lần
''',
         solution=r'''
n = int(input())
a = []
for _ in range(n):
    a.append(list(map(int, input().split())))
tong = 0
for i in range(n):
    tong += a[i][i]          # đường chéo chính
    j = n - 1 - i            # cột của đường chéo phụ ở hàng i
    if j != i:               # ô trung tâm đã được cộng ở trên
        tong += a[i][j]
print(tong)
''',
         hints=["Ví dụ 4 × 4: đường chéo chính 2 + 9 + 0 + 3 = 14, đường chéo phụ 9 + 9 + 1 + 2 = 21, tổng 35.",
                "Ở hàng `i` (đếm từ 0), ô thuộc đường chéo chính là cột `i`, ô thuộc đường chéo phụ là cột `n - 1 - i`.",
                "Khi `n` lẻ, ở hàng giữa hai ô này trùng nhau: chỉ cộng `a[i][n - 1 - i]` khi `n - 1 - i != i`."],
         explain=r'''
Mỗi hàng có đúng một ô của đường chéo chính và một ô của đường chéo phụ, nên một vòng lặp theo hàng là đủ (không
cần hai vòng lồng nhau duyệt cả ma trận). Điều kiện `j != i` loại trường hợp ô trung tâm bị cộng hai lần, chỉ xảy ra
khi `n` lẻ. Với `n = 1`, đáp án là chính phần tử duy nhất. Ví dụ của sách có `n` chẵn nên không cho biết cách tính
ô trung tâm; ở đây quy ước tính một lần như đã nêu trong đề.
''',
         tests=[dict(stdin="4\n2 7 0 9\n1 9 9 9\n3 1 0 8\n2 0 0 3\n", stdout="35\n"),
                dict(stdin="1\n5\n", stdout="5\n"),
                dict(stdin="3\n1 2 3\n4 5 6\n7 8 9\n", stdout="25\n"),
                dict(stdin="2\n1 2\n3 4\n", stdout="10\n"),
                dict(stdin="3\n-1 -1 -1\n-1 -1 -1\n-1 -1 -1\n", stdout="-5\n"),
                dict(stdin="5\n3 0 0 0 7\n0 1 0 2 0\n0 0 100 0 0\n0 -4 0 5 0\n6 0 0 0 8\n", stdout="128\n")]),
    dict(id="lr-270", num=270, part="V", topic="list", level=2, mode="stdin",
         title="Sum 2",
         statement=r'''
Cho ma trận vuông `n × n`, hàng và cột được đánh số từ 1. Tính tổng các phần tử nằm trên **hàng lẻ hoặc cột lẻ**
(mỗi phần tử chỉ được tính một lần, kể cả khi nó nằm trên cả hàng lẻ lẫn cột lẻ).

**Input:** dòng đầu là số `n` (1 ≤ n ≤ 100); `n` dòng tiếp theo, mỗi dòng gồm `n` số nguyên cách nhau một dấu cách
(giá trị tuyệt đối không vượt quá 1000), mô tả một hàng của ma trận.

**Output:** tổng cần tìm.
''',
         samples=1,
         starter=r'''
# Đọc ma trận
# Duyệt mọi ô (i, j); cộng ô đó nếu hàng hoặc cột của nó (đánh số từ 1) là số lẻ
''',
         solution=r'''
n = int(input())
a = []
for _ in range(n):
    a.append(list(map(int, input().split())))
tong = 0
for i in range(n):
    for j in range(n):
        # chỉ số i, j đếm từ 0, nên hàng thứ i + 1 lẻ khi i chẵn
        if (i + 1) % 2 == 1 or (j + 1) % 2 == 1:
            tong += a[i][j]
print(tong)
''',
         hints=["Ví dụ 4 × 4: tổng cả ma trận là 63; các ô nằm trên hàng chẵn **và** cột chẵn là 9, 9, 0, 3 (tổng 21); 63 − 21 = 42.",
                "Duyệt mọi ô bằng hai vòng lặp lồng nhau và cộng ô `(i, j)` khi hàng lẻ **hoặc** cột lẻ (dùng `or`, mỗi ô xét một lần nên không bị cộng trùng).",
                "Hàng/cột đánh số từ 1 nhưng chỉ số Python đếm từ 0: hàng thứ `i + 1` lẻ khi `i % 2 == 0`."],
         explain=r'''
Mỗi ô được xét đúng một lần và được cộng khi thỏa "hàng lẻ hoặc cột lẻ", nên các ô nằm ở giao của hàng lẻ và cột lẻ
không bị cộng hai lần. Ví dụ của sách xác nhận cách hiểu này: chỉ khi lấy "hàng lẻ **hoặc** cột lẻ" và đánh số từ 1
mới ra 42 (lấy "hàng lẻ **và** cột lẻ" chỉ được 5). Lỗi hay gặp: cộng tổng các hàng lẻ với tổng các cột lẻ mà quên
trừ phần giao, hoặc dùng `i % 2 == 1` với chỉ số đếm từ 0.
''',
         tests=[dict(stdin="4\n2 7 0 9\n1 9 9 9\n3 1 0 8\n2 0 0 3\n", stdout="42\n"),
                dict(stdin="1\n7\n", stdout="7\n"),
                dict(stdin="2\n1 2\n3 4\n", stdout="6\n"),
                dict(stdin="3\n1 1 1\n1 1 1\n1 1 1\n", stdout="8\n"),
                dict(stdin="3\n1 2 3\n4 5 6\n7 8 9\n", stdout="40\n"),
                dict(stdin="5\n-5 10 -5 10 1\n10 100 10 100 10\n-5 10 -5 10 1\n10 100 10 100 10\n1 1 1 1 1\n", stdout="87\n")]),
    dict(id="lr-271", num=271, part="V", topic="list", level=2, mode="stdin",
         title="Go to the Right!",
         statement=r'''
Cho dãy số có độ dài `n`. Mỗi thao tác dịch **tất cả** các phần tử sang phải một vị trí: phần tử ở vị trí 1 sang vị trí 2,
vị trí 2 sang vị trí 3, ..., vị trí `n - 1` sang vị trí `n`, còn phần tử ở vị trí `n` quay về vị trí 1.
In ra dãy sau khi thực hiện `x` thao tác.

**Input:** dòng đầu gồm số `n` và số thao tác `x` (1 ≤ n ≤ 10^5, 0 ≤ x ≤ 10^9); dòng tiếp theo gồm `n` số nguyên cách
nhau một dấu cách, giá trị tuyệt đối không vượt quá 10^9.

**Output:** dãy số sau `x` thao tác trên một dòng, các số cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Đọc n, x và dãy số
# Sau n thao tác dãy trở về như cũ, nên chỉ cần dịch k = x % n lần: k phần tử cuối lên đầu
''',
         solution=r'''
n, x = map(int, input().split())
a = list(map(int, input().split()))
k = x % n                    # dịch n lần thì dãy quay về như cũ
b = a[n - k:] + a[:n - k]    # k phần tử cuối lên đầu, phần còn lại theo sau
print(*b)
''',
         hints=["`5 2 1 4 3` dịch phải 1 lần thành `3 5 2 1 4`, dịch lần nữa thành `4 3 5 2 1`: hai phần tử cuối đã lên đầu.",
                "Sau `n` lần dịch, mọi phần tử về chỗ cũ. Vậy chỉ cần dịch `k = x % n` lần, và kết quả là `k` phần tử cuối đứng trước `n - k` phần tử đầu.",
                "Không mô phỏng từng thao tác: `x` có thể tới 10^9, lặp từng lần sẽ quá chậm. Dùng phép cắt `a[n - k:] + a[:n - k]` (đúng cả khi `k = 0`)."],
         explain=r'''
Dịch phải `k` lần đưa phần tử ở chỉ số `i` tới chỉ số `(i + k) % n`, tương đương đặt `k` phần tử cuối lên đầu. Vì dịch
`n` lần là trở lại như cũ nên `x` lần giống `x % n` lần; nhờ đó lời giải chạy trong O(n) dù `x` rất lớn. Khi `k = 0`,
`a[n:]` rỗng và `a[:n]` là cả dãy nên kết quả không đổi. Lỗi hay gặp: mô phỏng `x` lần (quá thời gian) hoặc dịch
nhầm sang trái (`a[k:] + a[:k]`).
''',
         tests=[dict(stdin="5 2\n5 2 1 4 3\n", stdout="4 3 5 2 1\n"),
                dict(stdin="1 1000000000\n7\n", stdout="7\n"),
                dict(stdin="3 0\n1 2 3\n", stdout="1 2 3\n"),
                dict(stdin="3 3\n1 2 3\n", stdout="1 2 3\n"),
                dict(stdin="4 1\n1 2 3 4\n", stdout="4 1 2 3\n"),
                dict(stdin="6 1000000007\n1 2 3 4 5 6\n", stdout="2 3 4 5 6 1\n"),
                dict(stdin="5 999999999\n-5 10 -15 20 -25\n", stdout="10 -15 20 -25 -5\n")]),
    dict(id="lr-272", num=272, part="V", topic="list", level=2, mode="stdin",
         title="Easy Shortest Path",
         statement=r'''
Trên một vòng tròn có `n` điểm được đánh số từ 1 đến `n` theo thứ tự. Khoảng cách giữa điểm `i` và điểm `i + 1` là `d_i`
(riêng `d_n` là khoảng cách giữa điểm `n` và điểm 1). Chỉ được đi dọc theo vòng tròn. Tìm khoảng cách ngắn nhất giữa
hai điểm `x` và `y`.

**Input:** dòng đầu là số `n` (3 ≤ n ≤ 100); dòng thứ hai gồm `n` số `d_1, d_2, ..., d_n` (1 ≤ d_i ≤ 100); dòng thứ ba
gồm hai số `x` và `y` (1 ≤ x, y ≤ n).

**Output:** khoảng cách ngắn nhất giữa hai điểm `x` và `y`.
''',
         samples=1,
         starter=r'''
# Đọc n, dãy d và hai điểm x, y
# Tính quãng đường đi theo một chiều; chiều kia bằng tổng vòng trừ đi quãng đó; lấy giá trị nhỏ hơn
''',
         solution=r'''
n = int(input())
d = list(map(int, input().split()))
x, y = map(int, input().split())
if x > y:                    # đổi chỗ để luôn có x <= y
    x, y = y, x
# Đi từ x tới y theo chiều tăng: cộng d_x, d_(x+1), ..., d_(y-1)
mot_chieu = 0
for i in range(x, y):
    mot_chieu += d[i - 1]    # d_i nằm ở chỉ số i - 1
chieu_kia = sum(d) - mot_chieu
print(min(mot_chieu, chieu_kia))
''',
         hints=["Vòng 4 điểm với `d = 2 3 4 9`: từ 1 đến 3 theo chiều tăng đi 2 + 3 = 5, theo chiều ngược đi 4 + 9 = 13; đáp án 5.",
                "Giữa hai điểm chỉ có hai đường: chiều tăng và chiều giảm. Hai đường này cộng lại đúng bằng chu vi vòng tròn (tổng các `d_i`).",
                "Đổi chỗ để `x <= y`, cộng `d_x .. d_(y-1)` (chỉ số Python `x - 1 .. y - 2`), chiều kia là `sum(d) - mot_chieu`. Đừng quên trường hợp `x = y` (đáp án 0) và `x > y`."],
         explain=r'''
Trên vòng tròn chỉ có hai cách đi giữa hai điểm, và tổng độ dài hai cách bằng chu vi, nên tính một chiều là đủ để suy ra
chiều kia. Đổi chỗ khi `x > y` giúp vòng lặp `range(x, y)` luôn đúng; khi `x = y` vòng lặp không chạy và đáp án là 0.
Lỗi hay gặp: chỉ tính một chiều, hoặc lệch chỉ số khi lấy `d_i` (phần tử thứ `i` nằm ở `d[i - 1]`).
''',
         tests=[dict(stdin="4\n2 3 4 9\n1 3\n", stdout="5\n"),
                dict(stdin="4\n2 3 4 9\n3 1\n", stdout="5\n"),
                dict(stdin="3\n1 1 1\n2 2\n", stdout="0\n"),
                dict(stdin="5\n10 1 1 1 1\n1 2\n", stdout="4\n"),
                dict(stdin="6\n1 2 3 4 5 6\n6 1\n", stdout="6\n"),
                dict(stdin="3\n100 100 100\n1 3\n", stdout="100\n"),
                dict(stdin="8\n5 1 1 1 1 1 1 9\n2 7\n", stdout="5\n")]),
    dict(id="lr-273", num=273, part="V", topic="list", level=1, mode="stdin",
         title="Unique 1",
         statement=r'''
Cho dãy số nguyên có độ dài `n` đã được **sắp xếp không giảm**. Hãy in ra các giá trị xuất hiện trong dãy theo thứ tự tăng
dần, mỗi giá trị **một lần** (tức là dãy sau khi bỏ các số trùng nhau).

**Input:** dòng đầu là số `n` (1 ≤ n ≤ 10^5); dòng tiếp theo gồm `n` số nguyên không giảm, cách nhau một dấu cách,
giá trị tuyệt đối không vượt quá 10^9.

**Output:** các giá trị khác nhau theo thứ tự tăng dần trên một dòng, cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Đọc dãy đã sắp xếp
# Giữ phần tử đầu tiên và mọi phần tử khác phần tử đứng ngay trước nó
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
kq = [a[0]]
for i in range(1, n):
    if a[i] != a[i - 1]:     # dãy đã sắp xếp nên các số bằng nhau đứng liền nhau
        kq.append(a[i])
print(*kq)
''',
         hints=["`2 4 4 4 5 9 9`: giữ lại `2 4 5 9`.",
                'Vì dãy đã sắp xếp, các số bằng nhau luôn đứng liền nhau. Một số là "mới" khi nó khác số đứng ngay trước.',
                "Lấy phần tử đầu tiên, rồi duyệt từ chỉ số 1 và chỉ thêm `a[i]` khi `a[i] != a[i - 1]`. In list bằng `print(*kq)`."],
         explain=r'''
Trong dãy không giảm, mọi bản sao của một giá trị nằm thành một đoạn liền nhau, nên chỉ phần tử đầu mỗi đoạn khác phần
tử đứng trước nó; giữ đúng các phần tử đó là được mỗi giá trị một lần, vẫn theo thứ tự tăng dần. Cách này chạy O(n).
Dùng `sorted(set(a))` cũng ra kết quả đúng nhưng không tận dụng việc dãy đã sắp xếp; còn cách kiểm tra
`if x not in kq` mất O(n^2) và chậm khi `n` lớn.
''',
         tests=[dict(stdin="7\n2 4 4 4 5 9 9\n", stdout="2 4 5 9\n"),
                dict(stdin="1\n5\n", stdout="5\n"),
                dict(stdin="5\n3 3 3 3 3\n", stdout="3\n"),
                dict(stdin="4\n1 2 3 4\n", stdout="1 2 3 4\n"),
                dict(stdin="6\n-1000000000 -1000000000 0 0 1000000000 1000000000\n", stdout="-1000000000 0 1000000000\n"),
                dict(stdin="8\n-5 -5 -3 -3 -3 0 7 7\n", stdout="-5 -3 0 7\n"),
                dict(stdin="400\n-50 -50 -50 -50 -50 -49 -49 -49 -48 -48 -48 -48 -47 -47 -47 -47 -47 -46 -46 -46 -46 -45 -45 -45 -45 -44 -44 -44 -44 -43 -43 -43 -43 -42 -42 -42 -42 -42 -41 -41 -41 -41 -40 -40 -40 -40 -40 -40 -40 -40 -39 -39 -39 -39 -39 -38 -38 -38 -38 -38 -37 -37 -37 -37 -37 -36 -36 -36 -35 -35 -35 -35 -35 -34 -33 -33 -33 -33 -32 -31 -31 -31 -31 -31 -30 -29 -29 -28 -28 -28 -28 -28 -28 -27 -27 -27 -26 -26 -26 -25 -25 -25 -25 -25 -25 -25 -24 -24 -24 -24 -23 -23 -22 -22 -22 -21 -21 -21 -21 -21 -21 -21 -20 -20 -20 -20 -20 -20 -20 -19 -19 -19 -19 -19 -18 -18 -18 -18 -18 -17 -17 -17 -17 -17 -16 -16 -16 -16 -15 -15 -15 -14 -14 -14 -13 -13 -13 -13 -13 -12 -12 -12 -12 -11 -11 -11 -10 -10 -9 -9 -9 -8 -8 -8 -8 -7 -7 -7 -7 -7 -6 -6 -6 -5 -5 -5 -5 -5 -5 -4 -4 -3 -3 -2 -2 -2 -1 0 0 0 0 1 1 1 1 1 2 3 3 3 3 4 4 4 4 4 5 5 5 5 5 5 5 6 6 7 7 7 8 8 8 8 9 9 9 9 9 9 9 10 10 10 10 11 11 11 11 12 12 12 12 12 13 13 13 14 14 15 15 15 15 15 16 16 16 16 16 17 17 18 19 19 19 20 20 20 20 20 21 21 21 21 21 21 22 22 22 22 22 23 23 23 24 24 24 24 24 25 25 25 26 26 26 26 27 27 27 27 28 28 29 29 29 29 29 29 29 29 29 30 30 30 30 30 30 31 31 31 31 31 31 31 32 32 32 32 32 33 33 33 34 34 34 34 34 34 34 35 35 35 35 35 36 36 36 38 38 38 39 39 39 39 39 40 41 41 41 41 41 41 42 42 43 43 43 43 43 43 44 45 45 45 45 45 45 46 46 46 46 46 47 47 47 48 48 48 48 48 49 49\n", stdout="-50 -49 -48 -47 -46 -45 -44 -43 -42 -41 -40 -39 -38 -37 -36 -35 -34 -33 -32 -31 -30 -29 -28 -27 -26 -25 -24 -23 -22 -21 -20 -19 -18 -17 -16 -15 -14 -13 -12 -11 -10 -9 -8 -7 -6 -5 -4 -3 -2 -1 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 38 39 40 41 42 43 44 45 46 47 48 49\n")]),
    dict(id="lr-274", num=274, part="V", topic="list", level=2, mode="stdin",
         title="Chuỗi dài",
         statement=r'''
Cho dãy số nguyên có độ dài `n`. Tìm **đoạn con liên tiếp dài nhất** mà mọi phần tử trong đoạn đều bằng nhau và in ra
độ dài của đoạn đó.

**Input:** dòng đầu là số `n` (1 ≤ n ≤ 10^5); dòng tiếp theo gồm `n` số nguyên cách nhau một dấu cách, giá trị tuyệt
đối không vượt quá 10^9.

**Output:** độ dài đoạn con dài nhất gồm các phần tử bằng nhau.
''',
         samples=1,
         starter=r'''
# Đọc dãy số
# Đếm độ dài đoạn bằng nhau hiện tại; gặp số khác số trước thì bắt đầu đếm lại từ 1; giữ giá trị lớn nhất
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
hien_tai = 1                 # độ dài đoạn bằng nhau kết thúc tại phần tử đang xét
dai_nhat = 1
for i in range(1, n):
    if a[i] == a[i - 1]:
        hien_tai += 1
    else:
        hien_tai = 1         # bắt đầu một đoạn mới
    if hien_tai > dai_nhat:
        dai_nhat = hien_tai
print(dai_nhat)
''',
         hints=["`1 7 2 2 2 4 1 1 7 7`: các đoạn bằng nhau dài nhất là `2 2 2`, độ dài 3.",
                "Duyệt từ trái sang phải, giữ `hien_tai` là độ dài đoạn bằng nhau kết thúc tại phần tử đang xét: bằng phần tử trước thì cộng 1, khác thì đặt lại về 1.",
                "Cập nhật `dai_nhat` **mỗi bước** (không chỉ khi gặp số khác), nếu không sẽ bỏ sót đoạn dài nhất nằm ở cuối dãy."],
         explain=r'''
`hien_tai` luôn bằng độ dài đoạn bằng nhau dài nhất kết thúc tại vị trí `i`, và mọi đoạn bằng nhau đều kết thúc tại một
vị trí nào đó, nên lấy giá trị lớn nhất của `hien_tai` qua mọi bước cho đúng đáp án. Khởi tạo bằng 1 vì một phần tử
đơn lẻ đã là một đoạn. Bài hỏi đoạn **liên tiếp**: trong `2 2 1 2 2 2 1 2` số 2 xuất hiện 6 lần nhưng đoạn dài nhất
chỉ là 3. Lỗi hay gặp: chỉ cập nhật đáp án khi gặp số khác, làm sai khi đoạn dài nhất nằm ở cuối.
''',
         tests=[dict(stdin="10\n1 7 2 2 2 4 1 1 7 7\n", stdout="3\n"),
                dict(stdin="1\n5\n", stdout="1\n"),
                dict(stdin="5\n1 2 3 4 5\n", stdout="1\n"),
                dict(stdin="4\n9 9 9 9\n", stdout="4\n"),
                dict(stdin="7\n1 1 2 2 2 2 3\n", stdout="4\n"),
                dict(stdin="6\n5 5 1 3 3 3\n", stdout="3\n"),
                dict(stdin="8\n2 2 1 2 2 2 1 2\n", stdout="3\n"),
                dict(stdin="400\n2 1 1 1 1 2 2 2 1 2 2 2 2 1 1 1 1 1 2 2 2 1 2 2 1 1 2 2 1 2 1 2 1 2 2 2 2 1 2 2 1 2 2 1 2 2 2 1 2 1 2 2 2 1 2 2 1 1 2 1 1 1 1 2 2 2 1 1 1 2 2 1 1 2 2 2 2 1 1 2 1 1 2 2 2 2 2 1 2 2 2 2 1 2 2 2 2 1 2 2 2 2 2 2 2 1 2 2 2 1 1 1 1 2 1 2 2 1 2 2 2 1 1 1 2 1 1 1 1 2 2 1 1 2 2 1 1 1 2 1 2 2 2 1 1 1 2 2 2 1 2 2 1 2 1 1 1 2 2 2 1 2 1 1 2 2 1 1 1 2 2 1 1 2 2 1 1 2 1 1 1 1 1 1 2 2 1 2 2 1 1 1 1 1 1 2 2 1 2 1 2 1 2 1 1 1 2 1 1 1 1 1 2 1 1 1 2 1 2 2 2 2 1 2 2 2 2 2 2 2 1 2 2 1 1 2 2 2 1 1 1 1 1 1 2 2 2 2 2 2 1 1 1 1 1 1 2 1 1 1 1 2 2 1 2 2 2 2 1 2 2 1 2 1 2 2 1 1 1 1 2 1 1 2 2 1 1 1 2 2 2 2 1 2 2 2 2 2 2 1 1 1 1 1 1 2 2 2 1 2 1 1 1 2 1 1 2 2 2 1 2 2 2 2 2 1 2 1 1 1 2 1 2 2 2 2 1 1 1 2 2 2 1 1 1 1 1 2 1 1 1 1 1 1 2 2 1 1 2 1 2 2 2 2 2 2 2 1 1 2 2 2 2 1 1 2 1 2 2 2 1 2 1 1 2 2 1 1 1 2 2 2 1 1 1 1 2 2 1 1\n", stdout="7\n")]),
    dict(id="lr-275", num=275, part="V", topic="list", level=2, mode="stdin",
         title="Unique 2",
         statement=r'''
Cho dãy số nguyên **không âm** có độ dài `n` (dãy **chưa** được sắp xếp). Hãy in ra các giá trị xuất hiện trong dãy
theo thứ tự tăng dần, mỗi giá trị một lần.

**Input:** dòng đầu là số `n` (1 ≤ n ≤ 10^5); dòng tiếp theo gồm `n` số nguyên cách nhau một dấu cách, mỗi số
từ 0 đến 100.

**Output:** các giá trị khác nhau theo thứ tự tăng dần trên một dòng, cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Các giá trị chỉ từ 0 đến 100: đánh dấu giá trị nào đã xuất hiện bằng một list 101 phần tử
# Duyệt v từ 0 đến 100, in các v đã được đánh dấu
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
co = [False] * 101           # co[v] = True nếu giá trị v có trong dãy
for x in a:
    co[x] = True
kq = []
for v in range(101):         # duyệt theo thứ tự tăng dần của giá trị
    if co[v]:
        kq.append(v)
print(*kq)
''',
         hints=["`9 4 2 4 9 5 4` gồm các giá trị 2, 4, 5, 9 (in theo thứ tự tăng, mỗi số một lần).",
                "Các số chỉ từ 0 đến 100, nên có thể dùng một list `co` gồm 101 phần tử để đánh dấu giá trị nào đã xuất hiện.",
                "Duyệt dãy để đánh dấu `co[x] = True`, sau đó duyệt `v` từ 0 đến 100 và lấy các `v` có `co[v]` đúng; kết quả tự động tăng dần."],
         explain=r'''
Mỗi giá trị xuất hiện được đánh dấu một lần dù lặp lại bao nhiêu lần, và việc duyệt `v` từ 0 đến 100 cho thứ tự tăng
dần, nên kết quả đúng mà không cần sắp xếp. Đây là kỹ thuật **mảng đánh dấu** rất hay dùng trong C khi miền giá trị
nhỏ, chạy O(n + 101). Trong Python cũng có thể viết gọn `print(*sorted(set(a)))`.
''',
         tests=[dict(stdin="7\n9 4 2 4 9 5 4\n", stdout="2 4 5 9\n"),
                dict(stdin="1\n0\n", stdout="0\n"),
                dict(stdin="5\n100 0 100 0 50\n", stdout="0 50 100\n"),
                dict(stdin="4\n7 7 7 7\n", stdout="7\n"),
                dict(stdin="6\n6 5 4 3 2 1\n", stdout="1 2 3 4 5 6\n"),
                dict(stdin="300\n85 15 1 99 82 71 21 52 100 87 68 15 41 2 78 69 33 46 50 91 53 84 60 26 0 66 73 22 46 100 32 3 21 57 38 18 41 38 32 90 23 80 16 2 34 7 3 10 91 34 35 69 99 76 91 94 84 17 18 99 78 48 28 48 74 76 66 86 45 84 19 18 99 27 96 29 8 64 81 87 83 56 89 44 88 7 2 32 63 97 62 92 12 30 100 82 80 6 87 72 10 19 73 57 96 52 98 77 1 79 100 25 24 63 90 78 30 55 81 43 92 87 66 19 52 5 2 93 13 40 38 27 90 57 56 94 92 10 10 75 46 57 44 86 72 54 1 34 79 35 56 72 30 74 17 3 25 66 32 30 77 40 74 71 12 31 25 23 53 64 61 70 63 48 77 2 91 26 20 94 8 53 30 28 33 88 6 61 85 4 69 10 63 89 0 59 45 1 65 53 4 74 31 53 19 92 41 100 10 76 70 67 31 17 75 51 87 72 87 63 24 24 21 78 21 13 70 52 35 83 32 73 82 87 74 82 42 83 84 67 39 11 62 80 46 19 5 86 53 58 9 25 48 91 11 3 53 15 0 89 28 38 37 34 54 34 54 93 62 65 49 52 58 5 6 17 59 34 93 61 74 4 51 92 90 45 95 97 12 61 18 2 81 75 46 42 82 22 32 17\n", stdout="0 1 2 3 4 5 6 7 8 9 10 11 12 13 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 37 38 39 40 41 42 43 44 45 46 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100\n")]),
]

PROBLEMS += [
    dict(id="lr-276", num=276, part="V", topic="list", level=2, mode="stdin",
         title="Easy Counting 2",
         statement=r'''
Cho dãy số nguyên **không âm** có độ dài `n`. Hãy đếm xem có bao nhiêu **giá trị** xuất hiện trong dãy từ 2 lần trở lên
(mỗi giá trị như vậy chỉ tính một lần).

**Input:** dòng đầu là số `n` (1 ≤ n ≤ 10^5); dòng tiếp theo gồm `n` số nguyên cách nhau một dấu cách, mỗi số
từ 0 đến 100.

**Output:** số giá trị xuất hiện từ 2 lần trở lên.
''',
         samples=1,
         starter=r'''
# Đếm số lần xuất hiện của từng giá trị 0..100 bằng một list 101 phần tử
# Đếm xem có bao nhiêu giá trị có số lần xuất hiện >= 2
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
dem = [0] * 101              # dem[v] = số lần giá trị v xuất hiện
for x in a:
    dem[x] += 1
kq = 0
for v in range(101):
    if dem[v] >= 2:
        kq += 1
print(kq)
''',
         hints=["`9 4 2 4 9 5 4`: số 9 xuất hiện 2 lần, số 4 xuất hiện 3 lần, các số khác 1 lần. Có 2 giá trị thỏa, đáp án là 2 (không phải 5 phần tử).",
                "Dùng list đếm `dem` gồm 101 phần tử: duyệt dãy và tăng `dem[x]`.",
                "Sau đó duyệt các giá trị `v` từ 0 đến 100 và đếm những `v` có `dem[v] >= 2`. Không đếm trong lúc duyệt dãy, kẻo một giá trị bị tính nhiều lần."],
         explain=r'''
Bước một đếm chính xác số lần xuất hiện của từng giá trị; bước hai xét mỗi giá trị đúng một lần nên mỗi giá trị lặp
lại chỉ góp 1 vào kết quả. Ví dụ của sách cho thấy đề đếm **giá trị** (2) chứ không đếm **phần tử** (5 phần tử
thuộc các giá trị lặp). Lỗi hay gặp là tăng kết quả mỗi khi gặp lại một số đã thấy, khiến số xuất hiện 3 lần bị tính 2 lần.
Có thể dùng `dict` để đếm khi miền giá trị lớn.
''',
         tests=[dict(stdin="7\n9 4 2 4 9 5 4\n", stdout="2\n"),
                dict(stdin="1\n5\n", stdout="0\n"),
                dict(stdin="4\n1 1 1 1\n", stdout="1\n"),
                dict(stdin="6\n0 100 0 100 50 50\n", stdout="3\n"),
                dict(stdin="5\n1 2 3 4 5\n", stdout="0\n"),
                dict(stdin="8\n3 3 3 2 2 1 0 0\n", stdout="3\n"),
                dict(stdin="150\n21 46 32 23 45 79 32 28 3 97 7 37 72 10 50 71 2 14 38 45 50 94 46 19 77 29 64 32 14 81 43 94 83 9 47 24 86 63 69 62 35 58 0 34 47 41 89 97 69 64 45 74 58 26 34 49 74 50 2 76 48 89 12 81 85 62 2 58 17 72 34 60 47 83 85 89 92 60 92 26 99 81 72 15 44 94 72 34 15 41 40 58 19 35 72 22 14 43 85 42 70 96 29 19 15 90 21 100 91 41 44 50 32 49 13 39 42 6 82 93 66 24 39 92 94 57 78 81 98 85 49 82 3 88 99 52 63 79 34 14 29 0 90 34 59 4 25 46 59 49\n", stdout="43\n")]),
    dict(id="lr-277", num=277, part="V", topic="list", level=2, mode="stdin",
         title="Painting Matrix",
         statement=r'''
Cho ma trận `n × m` chỉ gồm các ô mang số 0 và 1. Mỗi thao tác được phép tô màu **cả một hàng hoặc cả một cột**, với điều
kiện hàng hoặc cột đó **không chứa ô số 1 nào**. Hỏi tối đa có bao nhiêu ô được tô màu (một ô tô nhiều lần vẫn chỉ tính
một ô)?

**Input:** dòng đầu gồm hai số `n` và `m` (1 ≤ n, m ≤ 100); `n` dòng tiếp theo, mỗi dòng gồm `m` số 0 hoặc 1 cách nhau
một dấu cách, mô tả một hàng của ma trận.

**Output:** số ô tối đa có thể được tô màu.
''',
         samples=1,
         starter=r'''
# Đếm số hàng không có số 1 (r) và số cột không có số 1 (c)
# Số ô được tô = ô thuộc các hàng đó + ô thuộc các cột đó - phần giao bị đếm hai lần
''',
         solution=r'''
n, m = map(int, input().split())
a = []
for _ in range(n):
    a.append(list(map(int, input().split())))

r = 0                        # số hàng không chứa số 1
for i in range(n):
    if 1 not in a[i]:
        r += 1

c = 0                        # số cột không chứa số 1
for j in range(m):
    co_mot = False
    for i in range(n):
        if a[i][j] == 1:
            co_mot = True
    if not co_mot:
        c += 1

# r hàng có r*m ô, c cột có c*n ô, r*c ô nằm ở giao bị đếm hai lần
print(r * m + c * n - r * c)
''',
         hints=["Ví dụ 3 × 4: chỉ hàng 2 không có số 1 (4 ô); cột 2 và cột 4 không có số 1 (mỗi cột 3 ô); hai ô giao bị đếm trùng, nên 4 + 6 − 2 = 8.",
                "Tô màu không biến ô thành số 1, nên mọi hàng/cột không chứa số 1 đều tô được. Vậy chỉ cần đếm số hàng sạch `r` và số cột sạch `c`.",
                "Số ô được tô = `r * m + c * n - r * c` (bớt các ô nằm ở giao của hàng sạch và cột sạch). Cách khác: đánh dấu từng ô được tô rồi đếm."],
         explain=r'''
Việc tô màu không thay đổi các ô số 1, nên thứ tự tô không quan trọng và cách tốt nhất là tô mọi hàng và mọi cột không chứa
số 1. Theo nguyên lý bù trừ, số ô thuộc ít nhất một hàng sạch hoặc một cột sạch là `r·m + c·n − r·c`. Ma trận toàn 0 cho
`n·m`, ma trận mà hàng nào cũng có số 1 và cột nào cũng có số 1 cho 0. Lỗi hay gặp là quên trừ phần giao `r·c`.
''',
         tests=[dict(stdin="3 4\n1 0 0 0\n0 0 0 0\n0 0 1 0\n", stdout="8\n"),
                dict(stdin="1 1\n0\n", stdout="1\n"),
                dict(stdin="1 1\n1\n", stdout="0\n"),
                dict(stdin="2 2\n1 0\n0 1\n", stdout="0\n"),
                dict(stdin="2 3\n0 0 0\n0 0 0\n", stdout="6\n"),
                dict(stdin="3 3\n0 0 0\n0 1 0\n0 0 0\n", stdout="8\n"),
                dict(stdin="3 2\n1 1\n0 0\n0 0\n", stdout="4\n"),
                dict(stdin="4 6\n0 0 0 0 0 0\n0 1 0 0 0 0\n0 0 0 0 0 0\n0 0 0 0 1 0\n", stdout="20\n")]),
    dict(id="lr-278", num=278, part="V", topic="expr", level=2, mode="stdin",
         title="Easy Counting 3",
         statement=r'''
Cho dãy số nguyên có độ dài `n`, giá trị tuyệt đối của mỗi phần tử không vượt quá `x`. Cần thêm **ít nhất** bao nhiêu số
nguyên (mỗi số có giá trị tuyệt đối không vượt quá `x`) vào dãy để tổng tất cả các phần tử bằng 0?

**Bài có nhiều test:** dữ liệu vào gồm nhiều bộ test liên tiếp, đọc đến hết dữ liệu.

**Input:** mỗi bộ test gồm hai dòng: dòng đầu gồm `n` và `x` (1 ≤ n ≤ 10^5, 1 ≤ x ≤ 10^9), dòng sau gồm `n` số nguyên
cách nhau một dấu cách, giá trị tuyệt đối không vượt quá `x`.

**Output:** với mỗi bộ test, in số lượng số ít nhất cần thêm trên một dòng.
''',
         samples=1,
         starter=r'''
import sys
# Với mỗi bộ test: tính tổng S của dãy
# Mỗi số thêm vào làm |S| giảm tối đa x, nên cần làm tròn lên |S| / x
''',
         solution=r'''
import sys

dong = []
for line in sys.stdin:
    if line.strip() != "":
        dong.append(line)

for k in range(0, len(dong), 2):
    n, x = map(int, dong[k].split())
    a = list(map(int, dong[k + 1].split()))
    s = abs(sum(a))          # cần bù một lượng |S|
    # mỗi số thêm vào bù được tối đa x, nên cần ceil(s / x) số
    print((s + x - 1) // x)
''',
         hints=["Bộ test 1: tổng là 2, `x = 2`, thêm một số −2 là xong → 1. Bộ test 2: tổng là −4, `x = 3`, một số chỉ bù được tối đa 3 nên cần 2 số (ví dụ 3 và 1).",
                "Gọi `S` là tổng dãy. Mỗi số thêm vào có trị tuyệt đối không quá `x`, nên làm `|S|` giảm tối đa `x`. Đáp án là `|S| / x` làm tròn lên.",
                "Làm tròn lên bằng số nguyên: `(s + x - 1) // x` với `s = abs(S)`. Đọc nhiều bộ test bằng `for line in sys.stdin`, mỗi bộ test chiếm 2 dòng."],
         explain=r'''
`k` số, mỗi số có trị tuyệt đối không quá `x`, chỉ bù được tối đa `k·x`, nên cần `k ≥ |S| / x`; và `⌈|S| / x⌉` số là đủ
(thêm các số `−x` hoặc `x` cùng dấu bù, số cuối bù phần lẻ). Khi `S = 0` đáp án là 0. Công thức `(s + x - 1) // x`
chỉ đúng với `s ≥ 0`, vì vậy phải lấy `abs` trước: với số âm, `//` của Python làm tròn xuống, khác phép chia của C.
Có thể dùng `math.ceil(s / x)`, nhưng công thức chỉ dùng số nguyên an toàn hơn vì không đi qua số thực. Ví dụ của sách gồm hai bộ test trong cùng
một input nên bài được làm theo dạng nhiều test. Đây là bài Codeforces 401A "Vanya and Cards".
''',
         tests=[dict(stdin="3 2\n-1 1 2\n2 3\n-2 -2\n", stdout="1\n2\n"),
                dict(stdin="1 5\n0\n", stdout="0\n"),
                dict(stdin="3 1\n1 1 1\n", stdout="3\n"),
                dict(stdin="2 1000000000\n1000000000 1000000000\n", stdout="2\n"),
                dict(stdin="4 3\n3 3 -3 -3\n", stdout="0\n"),
                dict(stdin="5 4\n-4 -4 -4 -4 -3\n", stdout="5\n"),
                dict(stdin="2 5\n5 5\n3 2\n2 2 1\n1 7\n-6\n", stdout="2\n3\n1\n"),
                dict(stdin="300 999999937\n-404053503 460014243 -370312626 -147778761 264143818 -278824928 -418432493 495497790 114113053 260137444 936375899 -368501093 362152901 -11792464 -283037508 230271237 36121233 -571696244 215072282 -395786952 630085175 80639839 -14059733 905783115 326833144 -389157606 107996990 51907098 -634568621 -211626558 -317428954 434954887 548449424 -117984359 -110754700 546149171 -573556768 -554758856 -361146028 54481224 -561431071 -70235569 331760937 499107020 911066609 485851094 -66235016 -340873208 -853815028 -757840656 26582471 582022219 741489088 -526429587 824654633 -9048170 312106013 -999347509 390895133 -871169989 -823802065 194662809 -226299227 -615467224 -25581421 687439896 -339677574 -318843724 130688956 -412660214 353089151 42447935 -351369236 -578237963 543115073 233741792 80061410 -856866729 -562625624 520116852 866415759 197272125 166002954 284261006 243987883 -667291635 370379722 -340211339 -958081107 -979357723 834564796 259345112 698809536 126541514 -238864573 266041317 -912938246 -607295815 43191787 659311460 -740707659 702603759 -917440745 -700341331 -894269359 -196362148 -679666955 -291600326 -23842150 -93825011 -245799048 670775543 -964995560 -152696095 369715487 15114593 937028001 -889019894 -338955900 439796760 298622056 369525074 -433313589 -442667846 -773620750 250227715 647427694 -810449335 167820320 -199726785 489039060 428552246 -815830006 801082021 -241610452 -943396495 113451407 -46964346 527384788 -524534878 11107687 -365651334 932190603 878611183 -322888953 -909102418 -1786174 843984494 -127090649 -948612569 -309907551 -276170497 353976364 618896234 876484695 921715264 -573155451 -197620764 81340362 501586250 -554871199 -773412979 -611105182 542264427 88691503 -650681142 -40525577 -825925066 668779631 -232140824 757734827 -614074285 -502248941 -7204027 -832673999 648567923 -48671628 10241309 -465320631 720334585 -837956178 154153205 -428238470 -168206191 190458798 95955050 -614879810 29343232 502345305 -901953220 702148865 628141319 -83211790 288524461 -859288147 684898237 -610514066 -16190112 -986523819 -585955141 737979753 -108001933 476961569 -566348944 492067472 -22260996 176330986 524995034 -963740055 -638616804 345886538 -910041328 -725217169 -498542353 -991705446 -552979982 -125699880 275824395 -566579480 -509695269 -389234020 612185351 -278389252 26869434 -488668770 35683248 -189905102 11361786 132746100 627041821 -824542868 -841611411 841985502 946921098 -301585833 858406347 26534636 -715354867 405842467 -848409810 -355870071 -327066046 29870833 565629629 532816362 644259184 266861035 23491671 -332346301 -41339083 402017509 -536189275 -836382643 365658707 -861275456 135122907 253332188 -84220040 385797018 -201407349 245272119 177753631 316582224 225835903 -8220695 405080837 -310412813 -658674955 -461664865 892190689 790682052 -454889176 564250488 -800570921 -924710040 -43000048 897334236 285264115 -723483586 -785020687 739607982 290658122 765594048 242844749 487019071 244069264 -468380161 800947146 581125052 359992753 363118310 824940086 -45932506 -80572874 -814813953 -562873451 310466983 -728759363 647313797 -909009755\n", stdout="12\n")]),
    dict(id="lr-279", num=279, part="V", topic="list", level=1, mode="stdin",
         title="Fibonacci Sequence",
         statement=r'''
Dãy Fibonacci được định nghĩa: `F1 = F2 = 1` và `Fk = F(k-1) + F(k-2)` với `k ≥ 3`. Cho số `n`, hãy in dãy Fibonacci
từ số hạng thứ 1 đến số hạng thứ `n`.

**Input:** một dòng chứa số `n` (1 ≤ n ≤ 20).

**Output:** `n` số hạng đầu tiên của dãy Fibonacci trên một dòng, cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Bắt đầu từ list [1, 1], thêm số hạng mới bằng tổng hai số hạng cuối
# In n số hạng đầu tiên
''',
         solution=r'''
n = int(input())
f = [1, 1]
while len(f) < n:
    f.append(f[-1] + f[-2])  # số hạng mới = tổng hai số hạng cuối
print(*f[:n])                # cắt [:n] để đúng cả khi n = 1
''',
         hints=["Với `n = 4`: 1, 1, 2 (= 1 + 1), 3 (= 1 + 2), in `1 1 2 3`.",
                "Lưu các số hạng vào list, mỗi số hạng mới bằng tổng hai số hạng cuối `f[-1] + f[-2]`.",
                "Chú ý `n = 1` chỉ in một số `1`: khởi tạo `[1, 1]` rồi in `f[:n]` sẽ xử lý được trường hợp này."],
         explain=r'''
List `f` luôn chứa các số hạng đầu tiên theo đúng định nghĩa; vòng `while` dừng khi đủ `n` số hạng (với `n ≤ 2` thì không
cần thêm). In `f[:n]` để trường hợp `n = 1` không bị thừa số hạng thứ hai. Với `n = 20`, số hạng cuối là 6765.
Cách khác: dùng hai biến `a, b = 1, 1` và cập nhật `a, b = b, a + b` sau mỗi lần in.
''',
         tests=[dict(stdin="4\n", stdout="1 1 2 3\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="1 1\n"),
                dict(stdin="3\n", stdout="1 1 2\n"),
                dict(stdin="5\n", stdout="1 1 2 3 5\n"),
                dict(stdin="10\n", stdout="1 1 2 3 5 8 13 21 34 55\n"),
                dict(stdin="20\n", stdout="1 1 2 3 5 8 13 21 34 55 89 144 233 377 610 987 1597 2584 4181 6765\n")]),
    dict(id="lr-280", num=280, part="V", topic="list", level=2, mode="stdin",
         title="Pascal Triangle",
         statement=r'''
Cho số `n`, hãy in `n` dòng đầu tiên của **tam giác Pascal**: dòng đầu là `1`; mỗi dòng sau bắt đầu và kết thúc bằng `1`,
mỗi số ở giữa bằng tổng hai số đứng cạnh nhau ở dòng ngay trên.

**Input:** một dòng chứa số `n` (1 ≤ n ≤ 10).

**Output:** `n` dòng, dòng thứ `k` gồm `k` số của hàng thứ `k` trong tam giác Pascal, cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Bắt đầu với hàng [1]; in hàng hiện tại rồi tạo hàng tiếp theo từ nó
# Hàng mới: 1, tổng từng cặp số kề nhau của hàng cũ, rồi 1
''',
         solution=r'''
n = int(input())
hang = [1]
for _ in range(n):
    print(*hang)
    moi = [1]
    for i in range(len(hang) - 1):
        moi.append(hang[i] + hang[i + 1])   # tổng hai số kề nhau ở hàng trên
    moi.append(1)
    hang = moi
''',
         hints=["Với `n = 4`: `1`, `1 1`, `1 2 1`, `1 3 3 1` (ví dụ 3 = 1 + 2, 3 = 2 + 1 ở hàng trên).",
                "Mỗi hàng được tạo từ hàng ngay trên: thêm `1` ở đầu, các tổng `hang[i] + hang[i + 1]`, rồi `1` ở cuối.",
                "Giữ một list `hang`, lặp `n` lần: in `hang` rồi thay nó bằng hàng mới. Hàng có `k` số tạo ra `k - 1` tổng ở giữa."],
         explain=r'''
Hàng mới có `1` ở hai đầu và `len(hang) - 1` số ở giữa, mỗi số là tổng của hai số kề nhau phía trên, đúng định nghĩa tam giác
Pascal; độ dài tăng 1 sau mỗi hàng. In trước khi tạo hàng mới nên in đúng `n` hàng, bắt đầu từ `[1]`. Số thứ `j` của hàng
thứ `k` (đếm từ 0) chính là tổ hợp `C(k, j)`. Cách khác: dùng list hai chiều `c[k][j] = c[k-1][j-1] + c[k-1][j]`.
''',
         tests=[dict(stdin="4\n", stdout="1\n1 1\n1 2 1\n1 3 3 1\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="1\n1 1\n"),
                dict(stdin="3\n", stdout="1\n1 1\n1 2 1\n"),
                dict(stdin="6\n", stdout="1\n1 1\n1 2 1\n1 3 3 1\n1 4 6 4 1\n1 5 10 10 5 1\n"),
                dict(stdin="10\n", stdout="1\n1 1\n1 2 1\n1 3 3 1\n1 4 6 4 1\n1 5 10 10 5 1\n1 6 15 20 15 6 1\n1 7 21 35 35 21 7 1\n1 8 28 56 70 56 28 8 1\n1 9 36 84 126 126 84 36 9 1\n")]),
    dict(id="lr-281", num=281, part="V", topic="list", level=1, mode="stdin",
         title="Mảng 1",
         statement=r'''
Nhập một mảng gồm `n` phần tử. Hãy in ra **phần tử thứ `n`** của mảng (phần tử được đánh số từ 1).

**Input:** dòng đầu là số lượng phần tử `n` (1 ≤ n ≤ 200); dòng sau gồm `n` số nguyên cách nhau một dấu cách, giá trị
tuyệt đối không vượt quá 1000.

**Output:** phần tử thứ `n` của mảng.
''',
         samples=1,
         starter=r'''
# Đọc n và mảng
# Phần tử thứ n (đếm từ 1) có chỉ số n - 1
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
print(a[n - 1])      # cũng chính là a[-1], phần tử cuối cùng
''',
         hints=["Mảng `1 2 3 4` với `n = 4`: phần tử thứ 4 là 4, tức phần tử cuối cùng.",
                "Phần tử thứ `n` (đếm từ 1) nằm ở chỉ số `n - 1` (đếm từ 0).",
                "Viết `a[n]` sẽ gây lỗi `IndexError` vì chỉ số lớn nhất là `n - 1`. Có thể dùng `a[-1]`."],
         explain=r'''
Mảng có `n` phần tử với chỉ số từ 0 đến `n - 1`, nên phần tử thứ `n` là `a[n - 1]`, cũng là phần tử cuối `a[-1]`.
Lỗi hay gặp nhất là viết `a[n]`: trong C đây là truy cập ra ngoài mảng (cho giá trị rác), còn Python báo `IndexError`.
''',
         tests=[dict(stdin="4\n1 2 3 4\n", stdout="4\n"),
                dict(stdin="1\n-7\n", stdout="-7\n"),
                dict(stdin="3\n5 6 7\n", stdout="7\n"),
                dict(stdin="5\n9 8 7 6 5\n", stdout="5\n"),
                dict(stdin="2\n1000 -1000\n", stdout="-1000\n"),
                dict(stdin="6\n3 3 3 3 3 0\n", stdout="0\n")]),
    dict(id="lr-282", num=282, part="V", topic="list", level=1, mode="stdin",
         title="Mảng 2",
         statement=r'''
Nhập một mảng gồm `n` phần tử (đánh số từ 1). Nếu `n` chẵn thì in phần tử thứ `n / 2`, ngược lại in phần tử thứ
`(n - 1) / 2`.

**Input:** dòng đầu là số lượng phần tử `n` (2 ≤ n ≤ 200); dòng sau gồm `n` số nguyên cách nhau một dấu cách, giá trị
tuyệt đối không vượt quá 1000.

**Output:** phần tử thỏa mãn điều kiện đề bài.
''',
         samples=1,
         starter=r'''
# Đọc n và mảng
# Tính vị trí cần in theo n chẵn/lẻ, rồi đổi vị trí (đếm từ 1) sang chỉ số (đếm từ 0)
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
if n % 2 == 0:
    vt = n // 2
else:
    vt = (n - 1) // 2
print(a[vt - 1])     # phần tử thứ vt có chỉ số vt - 1
''',
         hints=["Mảng `5 2 1 3 4` có `n = 5` lẻ, nên in phần tử thứ (5 − 1) / 2 = 2, là số 2.",
                "Tính vị trí `vt` bằng `if n % 2 == 0`; dùng `//` để được số nguyên (phép `/` cho số thực, không dùng làm chỉ số được).",
                "Phần tử thứ `vt` (đếm từ 1) là `a[vt - 1]`. Nhận xét: cả hai trường hợp đều cho `vt = n // 2`."],
         explain=r'''
Với `n` chẵn, `n // 2` bằng `n / 2`; với `n` lẻ, `(n - 1) // 2` cũng bằng `n // 2`, nên thực ra luôn in `a[n // 2 - 1]`.
Hai lỗi hay gặp: dùng `n / 2` làm chỉ số (Python báo lỗi vì đó là số thực) và quên trừ 1 khi đổi vị trí sang chỉ số.
Đề cần `n ≥ 2`, vì với `n = 1` vị trí `(1 - 1) / 2 = 0` không tồn tại.
''',
         tests=[dict(stdin="5\n5 2 1 3 4\n", stdout="2\n"),
                dict(stdin="2\n7 8\n", stdout="7\n"),
                dict(stdin="3\n7 8 9\n", stdout="7\n"),
                dict(stdin="4\n1 2 3 4\n", stdout="2\n"),
                dict(stdin="6\n10 20 30 40 50 60\n", stdout="30\n"),
                dict(stdin="7\n1 2 3 4 5 6 7\n", stdout="3\n")]),
    dict(id="lr-283", num=283, part="V", topic="algo", level=1, mode="stdin",
         title="Mảng 3",
         statement=r'''
Nhập một mảng gồm `n` phần tử. In ra **3 phần tử nhỏ nhất** theo thứ tự tăng dần, tức là 3 phần tử đầu tiên của mảng sau
khi sắp xếp tăng dần (các phần tử bằng nhau vẫn tính riêng).

**Input:** dòng đầu là số lượng phần tử `n` (3 ≤ n ≤ 1000); dòng sau gồm `n` số nguyên cách nhau một dấu cách, giá trị
tuyệt đối không vượt quá 10^9.

**Output:** 3 phần tử nhỏ nhất theo thứ tự tăng dần trên một dòng, cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Đọc mảng, sắp xếp tăng dần
# In 3 phần tử đầu tiên
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
a.sort()             # sắp xếp tăng dần
print(a[0], a[1], a[2])
''',
         hints=["Mảng `5 2 1 3 4` sau khi sắp xếp là `1 2 3 4 5`; ba phần tử nhỏ nhất là `1 2 3`.",
                "Sắp xếp mảng tăng dần bằng `a.sort()` hoặc `sorted(a)`; ba phần tử nhỏ nhất nằm ở đầu.",
                'Nhớ chuyển các số sang `int` trước khi sắp xếp: sắp xếp xâu thì `"10"` đứng trước `"9"`.'],
         explain=r'''
Sau khi sắp xếp tăng dần, `a[0] ≤ a[1] ≤ a[2]` là ba giá trị nhỏ nhất (tính cả lặp lại), đúng thứ tự cần in.
Sắp xếp tốn O(n log n), dư sức với `n ≤ 1000`. Cách khác không cần sắp xếp: tìm phần tử nhỏ nhất, bỏ nó khỏi mảng,
lặp lại 3 lần. Lỗi hay gặp là sắp xếp list xâu (chưa đổi sang `int`), khi đó `-1` và `10` có thứ tự sai.
''',
         tests=[dict(stdin="5\n5 2 1 3 4\n", stdout="1 2 3\n"),
                dict(stdin="3\n3 2 1\n", stdout="1 2 3\n"),
                dict(stdin="4\n5 5 5 5\n", stdout="5 5 5\n"),
                dict(stdin="6\n-1 4 -1 0 8 -2\n", stdout="-2 -1 -1\n"),
                dict(stdin="7\n100 -100 50 -50 0 25 -25\n", stdout="-100 -50 -25\n"),
                dict(stdin="4\n10 9 100 11\n", stdout="9 10 11\n"),
                dict(stdin="500\n71192920 -933654828 361989554 836736080 -379668697 -525222356 -717467840 -889445751 -980445564 -497620416 -808720232 -766948023 -517226558 65398387 316179175 864936693 -17908753 142891032 -435707937 174402793 233825124 81593943 590572597 878869865 756669773 -311517035 -30986537 650213837 726795864 392163271 150606195 391071340 229792257 -431808237 576362664 305151055 -988160430 -696862176 333077670 -948653666 -449030983 218900469 948201042 -533601987 -677243814 478395650 899722466 -16970453 667434043 870250629 205593865 -8326248 294280604 -596569138 -394094802 58493869 262259523 -792163841 -100011284 39168402 -137958090 -776639991 394462588 -82538474 -70257614 179718203 2831141 903401023 -33593830 81631049 564378846 771130474 817617623 993401455 -133306790 -837331538 -324702244 460124637 -747598431 -821792958 -902054320 952398010 -414853626 583488240 865817411 -956570196 51347537 339455237 -817228822 -621199402 -724674694 935799227 -109829080 981449977 917019588 -666885533 -649916219 -68124052 -537624675 532837153 -774195079 796245379 489425385 747626860 -753309413 777648634 -993846787 -664166917 261601116 -92094345 196139182 -85588044 -550730686 604578902 491016779 507942127 196536796 -733246807 -812387246 956293344 162814958 -935415263 870302748 -582963209 577592363 185764325 455301672 -260655017 -410779493 31388186 759555089 -687648318 501362070 -815197338 321747470 786425940 -478450785 365090062 279756207 856141994 472067665 562602884 341757840 -959044874 172075228 59100798 -57807289 -809483397 544902642 -315012922 -194937427 975319558 905943791 215606638 -46520799 492731733 721740606 -398668052 127424960 -16297241 420902100 -192688306 702819919 -640603023 131199773 902477670 -970661986 -167088014 -300791065 93105028 72186284 -114447784 113174386 286030500 306489232 178691439 -157979063 -885682720 779719182 -854876730 102497194 322766431 -940550582 289817350 972662232 -308635302 -560826930 24209401 -318792806 828229044 261332066 915218267 756740828 -475577610 374716986 431920931 -616187797 853141375 268377793 155619857 551807193 161584199 -430752352 -371176679 -265748624 -618937778 618097037 655918790 -521852478 -470704523 862416884 -468498027 -839789096 558765744 -46068025 805759701 -128115917 -210433751 -429963271 -999802302 -290222221 592853267 162394040 533141141 -728836898 105356870 -705922491 -276402812 -599842799 374656678 858592488 -138003942 529036807 512326875 -244641153 901462125 -994213363 -731377346 -184734366 -307416658 -701521793 -104746971 256846704 883625523 -746843948 554367671 376845219 527938856 -903231079 744801196 -763987917 -175661374 91052891 -918318359 213676985 -15775504 -324367692 -26824422 596416641 723119249 377187952 401704274 848937507 -959349384 267472682 505771150 -328996351 716266798 -754422415 646066934 904430312 1969051 -314703927 339460100 502875399 -985127693 359965118 -833968933 878913875 -691824236 -31143687 -240595185 692062927 601963190 59054587 -876079492 -649864256 645282702 356098030 548727792 -735673238 357109788 -78423558 -640902083 -30813244 -464517238 887195482 -384527834 52298805 312777097 670290611 49186257 99067817 -137951503 26671191 -395546192 488529906 690184501 309940845 -762731959 407878063 395369595 -466647547 654176252 -971743022 710281929 -742086564 703731957 194161014 -159099319 -444643571 -732255108 697859369 -493055082 45041101 36091364 367991960 -891703276 -289334166 -413023958 144071299 812474955 486739383 547776378 -937829182 853953582 499199104 -825240488 85166224 449976067 229988670 -79261441 150821059 311079770 -501947753 -260741818 940480356 -312910425 498267405 219723433 -807862876 -892966573 -539900611 -284132208 57333586 547671381 707100004 -956707296 927474948 -260411985 317801413 -144839482 -644165541 -274740843 -662889767 200994706 467654253 -627549524 -995228142 461515999 -227357254 395859427 956461889 354906013 32343181 -598372584 -862490221 -58219313 843180630 735458748 -133704901 125109146 -841727198 979102042 -802382229 -694139974 397697586 503086338 -94175617 -738559357 814214679 405877179 -158804619 576971642 -750739164 248274071 -58043413 546323070 48658474 341121283 337267328 3489861 -77971617 553023141 98902831 -56627917 475679238 869723735 -610024992 545493369 -703492075 176044730 966998241 73972298 474818212 624740323 -274923747 -577326212 -683826459 181809620 -207165379 953041633 843625002 -512090284 -963110626 904145924 41607770 832175063 -116163321 -16200591 -107945479 -613931426 776586009 -92119771 -969781312 504068430 121553609 354913632 -31597308 -819882262 -286235960 -212194248 332463555 170856091 80230298 712253402 -163002001 -694007964 847196679 -809942648 508836102 -380059962 317057464 -581173568 91945577 -839814454 506363533 -462792844 -718711844 740693021 -862465824 -676975741 173364848 -525164603 -613508716 -673915937 -278621735 922702029 -231482415 786084059 343703668 291846404 290460577 818080942 -889428184 596951297 345251293 -664174342 -825585640 141923015 753433486 -420386293 -324897929 -691957841 -470795650 234013231 -57473521 799982104 -170675857 -467124571 648280090 925954171 -282962906 -790770284 812397908 -53610283 570664241 -742347103 460138185 -553248727\n", stdout="-999802302 -995228142 -994213363\n")]),
    dict(id="lr-284", num=284, part="V", topic="algo", level=1, mode="stdin",
         title="Mảng 4",
         statement=r'''
Nhập một mảng gồm `n` phần tử. In ra **3 phần tử lớn nhất** theo thứ tự giảm dần (các phần tử bằng nhau vẫn tính riêng).

**Input:** dòng đầu là số lượng phần tử `n` (3 ≤ n ≤ 1000); dòng sau gồm `n` số nguyên cách nhau một dấu cách, giá trị
tuyệt đối không vượt quá 10^9.

**Output:** 3 phần tử lớn nhất theo thứ tự giảm dần trên một dòng, cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Đọc mảng, sắp xếp giảm dần
# In 3 phần tử đầu tiên
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
a.sort(reverse=True)  # sắp xếp giảm dần
print(a[0], a[1], a[2])
''',
         hints=["Mảng `5 2 1 3 4`: ba phần tử lớn nhất theo thứ tự giảm dần là `5 4 3`.",
                "Sắp xếp giảm dần bằng `a.sort(reverse=True)`, ba phần tử lớn nhất nằm ở đầu.",
                "Hoặc sắp xếp tăng dần rồi lấy ba phần tử cuối theo thứ tự ngược: `a[-1], a[-2], a[-3]`."],
         explain=r'''
Sau khi sắp xếp giảm dần, ba phần tử đầu là ba giá trị lớn nhất theo đúng thứ tự cần in. Giá trị lặp lại được tính riêng
(mảng `7 7 1 7` cho `7 7 7`). Lỗi hay gặp là sắp xếp tăng dần rồi in `a[-3], a[-2], a[-1]`, khi đó thứ tự bị ngược.
''',
         tests=[dict(stdin="5\n5 2 1 3 4\n", stdout="5 4 3\n"),
                dict(stdin="3\n1 2 3\n", stdout="3 2 1\n"),
                dict(stdin="4\n7 7 1 7\n", stdout="7 7 7\n"),
                dict(stdin="6\n-1 -2 -3 -4 -5 -6\n", stdout="-1 -2 -3\n"),
                dict(stdin="5\n10 30 20 30 5\n", stdout="30 30 20\n"),
                dict(stdin="4\n9 100 10 99\n", stdout="100 99 10\n"),
                dict(stdin="500\n-237025383 518778391 372874065 539086655 -398741368 249733409 339628393 184900207 -815354191 460845983 56414811 -518902335 -772872633 932063469 -138943993 -700841 15949301 -161861906 -678391277 -972330320 175713817 -626599684 623314274 758224353 -283220372 -513195046 -702324826 929021162 -510203943 85988132 -220642752 134467446 -56931153 922717075 623972650 951721278 192823236 176394084 -404864301 688017264 -528395366 917914791 -671940074 293757853 -124123870 -864328919 681117272 549801011 73942424 -777114652 300120888 273624187 106395193 542690645 -68594646 -890253385 -31084032 519868716 6286663 521739894 427344138 227239228 733889050 -246787698 775583500 -977904656 580019808 -748581694 642063680 876749585 -679829294 -811697699 868094523 632734579 -800423914 -487802364 -3595907 -281060252 -356745398 -977467269 -497289070 -786110774 -27577869 156718887 -31270572 -720385003 -897249339 920638265 441287986 615106625 -869727130 683421970 661842438 -151751714 325135509 928080283 -734979209 854662366 -965295634 -299671110 -500129227 250001583 652649501 981880592 -234941468 -629047706 -973815549 -469507180 490207562 -212725888 -113112130 -309082142 -983703516 27715839 585947994 614688171 -753809367 290894548 146805156 69364956 736024710 37729343 -893687222 -80708601 189687879 -516496988 264372785 -90461552 163131586 568352576 -582443143 -350315680 481558543 199297066 -258701203 -718217707 -264921272 -588825630 235456615 -812299946 850915450 218627377 -992342185 -595341564 -213701508 -478272442 -469955387 -824593303 -15341594 -291518688 867267040 -56016367 295564835 -928644556 -586812316 -654405406 167431197 689422335 859197511 439660778 659559074 -852520137 -581803495 -607696263 273131348 184563130 799155253 173874773 142804805 -97881649 -292704518 47451020 -238819371 -742531074 157312205 807138508 -634395242 -982483781 614038986 -63072478 -799619834 918189931 617126750 -813483769 -35004425 317170232 326597277 351468221 88523535 654368634 458601801 -199698729 259640614 -554360907 24940092 -150758844 491410913 77537825 -222370310 -514490778 401211435 708139990 -97170917 -761594300 -764317335 -722870899 -466795350 -564714589 -564557690 853768810 21477834 614237792 680411531 -854209362 -318351545 630609948 -603992765 755156164 -60101901 -588095936 822793228 266066966 -471059752 742129222 -315094142 -513052444 127319510 368127534 291380622 -88655956 861166304 997623594 696704796 -811862993 834879678 -654583988 -305183637 651182602 133854671 -848639795 143088066 -728589653 790237171 -478882192 -244107022 868800188 228475671 -367125257 -211929714 718430076 147526981 -331069769 45778306 -399689320 900708046 119786459 72253911 -67870338 -840873773 -854516190 -946560575 -422669274 534692576 -728071572 360761024 282541816 -572937102 59067631 -357905349 -123381404 592720484 -35162579 514526787 -292703335 -938517020 211866669 -537453821 -586192805 262247626 -469242741 -879794643 214908315 -96154098 356854541 49390986 709488044 -932697591 386334232 760794053 -917860186 276012433 -453561407 253421478 725153932 -383381504 -147254205 704927421 -415810718 191410928 595514307 -577880114 626973407 779148050 -201008217 -908387942 292574311 -308048664 424722100 542885035 575558127 -354915504 -562482596 -383861599 -722723797 -466252959 857638683 246812933 -312491412 -294323725 618771646 394867047 -9297863 -439398557 258840199 582883220 -347834851 -838100889 -64587663 97389080 182696022 -414284814 -381586365 -509356605 -614387122 332284564 278166012 799887586 -257222159 -683319927 69248637 -228014713 238816918 -43057789 -430363803 151873496 -968779360 650282218 -240001464 -689167262 219085735 -264004344 -321449358 -358743554 920823118 -645278615 5987336 321777988 -304271463 -890695237 433458259 -407773161 372069090 601866005 -440745180 -495609921 400469235 -991693243 -796728683 -269844946 -468631991 -851880555 -837924050 -52667502 176042036 -165520593 845486650 -972464004 -627809742 201889107 -574247764 -122755516 744068895 -659874735 501300086 -492548708 -399428965 5958485 534307664 -903801469 -843206338 851142927 -140742559 -543956801 476227887 266688617 -235137076 -528422038 -750548666 -630316811 -758104899 -80860032 552083209 -565206521 -824792372 349554446 -926620434 980794248 229957165 412707201 384039600 -981379631 -362147033 -773575177 808898555 -382794110 215178133 -744411985 -931826654 -802108632 927311309 -441113517 53253357 -261164391 931976388 780173003 606586707 -613885343 388279903 -466414208 955413830 508768024 869873376 -328448779 -654495003 -437231967 -594632472 -446459969 894234378 -389064621 740328515 352399143 -488366858 789853374 -864793502 424669538 925844267 -921656189 948644340 273151000 -405707575 788769539 -863284323 -639738498 -537232882 417784629 -617983035 -40789732 -404229842 -137370306 -886831596 356761466 -402958133 358041415 -354178993 -907359855 -322774284 184002766 398397252 951639951 465528239 -591975185 125896187 -736603341 992432497 -748406102 -339227146 211348873 -742111029 823605704 -319258229 -191035340 -10830261 573549630 -966950530 720395689 -582923967 -833804790 -906126178 -470202213 437352949 322460591 -315447323 -901815845 -835774416 358369012 721672639 889804167 395638689 768675200 689825946\n", stdout="997623594 992432497 981880592\n")]),
]

PROBLEMS += [
    dict(id="lr-285", num=285, part="V", topic="algo", level=1, mode="stdin",
         title="Mảng 5",
         statement=r'''
Nhập một mảng gồm `n` phần tử. In mảng theo thứ tự **tăng dần**.

**Input:** dòng đầu là số lượng phần tử `n` (1 ≤ n ≤ 1000); dòng sau gồm `n` số nguyên cách nhau một dấu cách, giá trị
tuyệt đối không vượt quá 10^9.

**Output:** các phần tử của mảng theo thứ tự tăng dần trên một dòng, cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Đọc mảng (nhớ đổi sang số nguyên)
# Sắp xếp tăng dần rồi in trên một dòng
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
a.sort()
print(*a)
''',
         hints=["`5 2 1 3 4` sau khi sắp xếp tăng dần là `1 2 3 4 5`.",
                "Python có sẵn `a.sort()` (sắp xếp tại chỗ) và `sorted(a)` (tạo list mới); in list trên một dòng bằng `print(*a)`.",
                'Phải đổi sang `int` trước khi sắp xếp: list xâu `["10", "9", "100"]` sắp xếp thành `10 100 9` vì so sánh theo từng ký tự.'],
         explain=r'''
`a.sort()` sắp xếp các số nguyên tăng dần (các số bằng nhau đứng cạnh nhau), `print(*a)` in các phần tử cách nhau một dấu
cách. Lỗi hay gặp là sắp xếp ngay list xâu từ `input().split()`, khi đó so sánh theo thứ tự từ điển và `10` đứng trước `9`.
Nếu muốn tự cài đặt như trong C, có thể dùng sắp xếp chọn hoặc sắp xếp nổi bọt (O(n^2), vẫn đủ nhanh với `n ≤ 1000`).
''',
         tests=[dict(stdin="5\n5 2 1 3 4\n", stdout="1 2 3 4 5\n"),
                dict(stdin="1\n0\n", stdout="0\n"),
                dict(stdin="4\n4 3 2 1\n", stdout="1 2 3 4\n"),
                dict(stdin="5\n-3 10 -3 0 2\n", stdout="-3 -3 0 2 10\n"),
                dict(stdin="3\n10 9 100\n", stdout="9 10 100\n"),
                dict(stdin="6\n100 -100 50 -50 0 0\n", stdout="-100 -50 0 0 50 100\n"),
                dict(stdin="200\n-307289990 -662913252 501013538 592728052 -784495714 611679120 222980981 -116708108 815612526 -998690755 285839541 -501683550 -809630032 -628316626 129056582 -786527189 -181235718 -600149064 945006848 610658408 -429377960 -793752013 -739433345 -444693755 -556887270 117956617 901075481 178370178 -232784430 51546570 861036431 -792592526 101496203 600751597 -191653421 -82126861 -851205975 -939291000 -189995020 -452320933 -520751173 532643864 -409265814 345660924 -771658739 -564737433 -813113130 16805919 276325806 -667351857 -721004539 -301346879 334475929 85689066 952113294 -425708509 -211366209 -890238093 -645324519 634684847 -340437656 668920484 462989190 942160551 262969655 140790674 -633565873 672037159 232350957 571322005 623494422 -965773159 193398311 560161149 -585483079 -432252230 186898914 -728966348 -327210646 -140902813 -625119459 -350466781 -31519461 886703312 400539485 723100020 57724801 963278174 622395440 948156920 666933354 595016090 749147943 -151673191 -946196939 -223061288 910013375 -63620685 142289829 -743164862 261692359 -443982201 136313476 73030364 -947971326 277116893 -663939553 811796783 494568787 -320035097 -414948424 518424065 -759884883 922468475 -324621838 -190396470 -748481575 -624372535 -90012792 137325125 263162810 173565620 -194044225 896453338 -481757353 -494095858 259563694 -44906466 -232924957 -685386313 -60619196 384958633 774629388 535354099 364965369 719890321 -545603931 -355591267 -444351257 980382865 121843314 283246317 738363137 -770075286 597252553 -793791469 11941484 869312571 406176430 78025736 532283972 -54423217 -805952134 813488412 481555126 -409108672 -647080054 666984763 559191875 413165333 139715311 172829370 64151444 695361085 142179555 581152969 371151260 -397512979 -403099007 -664096795 749125557 -118997149 -788013952 -836256946 -263256714 544361508 851053977 250840676 -950848153 -93672550 791572810 -745825349 -989707853 693957222 -755675573 261504915 -17524941 -77999749 -148008754 909508238 71834178 722261303 767489101 -460682327 813324583 -210809547 -813193569 497117085 -163302642 -114598449\n", stdout="-998690755 -989707853 -965773159 -950848153 -947971326 -946196939 -939291000 -890238093 -851205975 -836256946 -813193569 -813113130 -809630032 -805952134 -793791469 -793752013 -792592526 -788013952 -786527189 -784495714 -771658739 -770075286 -759884883 -755675573 -748481575 -745825349 -743164862 -739433345 -728966348 -721004539 -685386313 -667351857 -664096795 -663939553 -662913252 -647080054 -645324519 -633565873 -628316626 -625119459 -624372535 -600149064 -585483079 -564737433 -556887270 -545603931 -520751173 -501683550 -494095858 -481757353 -460682327 -452320933 -444693755 -444351257 -443982201 -432252230 -429377960 -425708509 -414948424 -409265814 -409108672 -403099007 -397512979 -355591267 -350466781 -340437656 -327210646 -324621838 -320035097 -307289990 -301346879 -263256714 -232924957 -232784430 -223061288 -211366209 -210809547 -194044225 -191653421 -190396470 -189995020 -181235718 -163302642 -151673191 -148008754 -140902813 -118997149 -116708108 -114598449 -93672550 -90012792 -82126861 -77999749 -63620685 -60619196 -54423217 -44906466 -31519461 -17524941 11941484 16805919 51546570 57724801 64151444 71834178 73030364 78025736 85689066 101496203 117956617 121843314 129056582 136313476 137325125 139715311 140790674 142179555 142289829 172829370 173565620 178370178 186898914 193398311 222980981 232350957 250840676 259563694 261504915 261692359 262969655 263162810 276325806 277116893 283246317 285839541 334475929 345660924 364965369 371151260 384958633 400539485 406176430 413165333 462989190 481555126 494568787 497117085 501013538 518424065 532283972 532643864 535354099 544361508 559191875 560161149 571322005 581152969 592728052 595016090 597252553 600751597 610658408 611679120 622395440 623494422 634684847 666933354 666984763 668920484 672037159 693957222 695361085 719890321 722261303 723100020 738363137 749125557 749147943 767489101 774629388 791572810 811796783 813324583 813488412 815612526 851053977 861036431 869312571 886703312 896453338 901075481 909508238 910013375 922468475 942160551 945006848 948156920 952113294 963278174 980382865\n")]),
    dict(id="lr-286", num=286, part="V", topic="list", level=1, mode="stdin",
         title="Mảng 6",
         statement=r'''
Nhập một mảng gồm `n` phần tử. Tính **tổng** tất cả các phần tử trong mảng.

**Input:** dòng đầu là số lượng phần tử `n` (1 ≤ n ≤ 1000); dòng sau gồm `n` số nguyên cách nhau một dấu cách, giá trị
tuyệt đối không vượt quá 10^9.

**Output:** tổng các phần tử trong mảng.
''',
         samples=1,
         starter=r'''
# Đọc mảng
# Cộng dồn từng phần tử vào một biến tổng (khởi tạo 0)
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
tong = 0
for x in a:
    tong += x
print(tong)
''',
         hints=["`5 2 1 3 4` có tổng 15.",
                "Mẫu tích lũy: `tong = 0` trước vòng lặp, `tong += x` trong vòng lặp, in sau vòng lặp. (Python có sẵn `sum(a)`.)",
                "Tổng có thể vượt 2·10^9: trong C phải dùng `long long`, còn số nguyên Python không bị tràn."],
         explain=r'''
Mỗi phần tử được cộng đúng một lần vào `tong`, nên kết quả là tổng của mảng. Với `n = 1000` và giá trị tới 10^9, tổng có
thể tới 10^12, vượt kiểu `int` 32 bit của C; Python tự dùng số nguyên lớn nên không cần lo. Cách ngắn: `print(sum(a))`.
''',
         tests=[dict(stdin="5\n5 2 1 3 4\n", stdout="15\n"),
                dict(stdin="1\n-5\n", stdout="-5\n"),
                dict(stdin="3\n1000000000 1000000000 1000000000\n", stdout="3000000000\n"),
                dict(stdin="4\n-1 1 -1 1\n", stdout="0\n"),
                dict(stdin="5\n10 20 30 40 50\n", stdout="150\n"),
                dict(stdin="300\n-295706336 245807672 -715883883 780025872 -10988805 -11889853 -279382083 522985688 -686948148 -735299784 612533325 -146873421 -742186674 644922384 108922110 -572897344 967597494 -518482304 -731883954 993335546 -737047255 602425494 -585865370 229645392 894084066 -883551320 -910619372 -569693564 116265905 -784588993 -647740695 999796347 642836623 -666405491 469871014 -561239958 -939911374 -832823250 -786820867 -916852995 871523003 -948907596 -317203774 -91346873 -176715126 263187105 814561350 -433798601 691283421 804125199 454133371 127715516 -112476221 -456993754 734469962 -938023566 -676048083 -810176471 570223571 200312591 -396154067 900445514 458614823 -646057980 49858146 96250346 510009161 613063255 -9733998 -146595909 -727471539 -851278503 -383663523 -777854879 -824539074 -59504005 130864460 350559954 459504763 -407373644 -991054065 809938338 -562333106 734957878 679747054 -655199207 118629204 131204221 -910468417 360557461 112719244 491519747 779307617 -400477108 859455629 -698534094 715236394 325124603 211534109 -87516699 112161968 -640682337 646312279 -982552489 776813434 479131109 384656585 741376348 650667800 -319636806 -916006689 713483109 724788064 -745799275 833785658 -15839727 996636325 729988471 302088182 229562393 -462658201 -385183908 -402959832 819232940 694605210 -193935468 -334099907 -769110486 -44399975 -267800205 -949223919 -885143453 133628501 -687660808 -834927369 953600324 654638724 -113904486 -24477784 615230115 84812354 -318245709 -290323886 319928446 100960915 -2140789 200370860 -940651117 696694044 -966721374 -912973296 -538320128 -759663473 -402123568 133945041 782475345 321838795 661737740 -501417957 142717367 223610490 -316875628 -328867280 657626633 -195523625 734493894 -525248755 603273998 393412788 575942827 793130195 826482360 -414624743 -272402442 -24721473 26404193 366818178 -135079258 -942002151 -175611121 -173410604 64923519 40811519 -471310794 -739643494 -924385242 723527325 -929214407 -51827559 -525477202 198890259 -323682762 419658010 -55413486 10086131 -790422958 -477326646 -4284362 566965537 -292744188 -521965368 165751047 -605743685 2490560 -217338421 551768933 951647073 -558104291 -742723131 933845923 850016514 -423296214 544939504 -660969963 -239263422 500185465 -837569654 392150347 232972830 98076815 -934100872 -481886810 -847477721 -125465552 298159795 886566433 -406941901 949200377 517686150 -323348069 -214638628 -639396878 -678537991 -688744043 -693616903 6546746 -425658484 858684000 -285772075 -551386604 415327064 -896847268 853111969 -307398865 61649271 -153616154 -157983693 925280385 -891537125 -32936549 96481131 132533930 337878086 152225727 54038940 211466596 576871298 942515763 870653538 -47097889 409132263 -330116138 982464899 -39088766 973268257 -274482308 -671355581 -236029098 824611209 659686074 720037171 793533140 101897337 -875298376 -716516549 824200047 -343629264 507765449 -626138057 597066774 47038811 -770659895 -191995027 128143135 657074068 -761545080 294112684 -491928796 288718913 425487858 261757670 -794962516 -607384708 767526904 317742293 -826409372 -793345238 861361824 -297977225 346755532\n", stdout="-5422271027\n")]),
    dict(id="lr-287", num=287, part="V", topic="list", level=1, mode="stdin",
         title="Mảng 7",
         statement=r'''
Nhập một mảng gồm `n` phần tử. Tính **tích** tất cả các phần tử trong mảng.

**Input:** dòng đầu là số lượng phần tử `n` (1 ≤ n ≤ 100); dòng sau gồm `n` số nguyên cách nhau một dấu cách, giá trị
tuyệt đối không vượt quá 1000.

**Output:** tích các phần tử trong mảng (có thể là số rất lớn).
''',
         samples=1,
         starter=r'''
# Đọc mảng
# Nhân dồn từng phần tử vào một biến tích
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
tich = 1             # phần tử trung hòa của phép nhân là 1, không phải 0
for x in a:
    tich *= x
print(tich)
''',
         hints=["`5 2 1 3 4` có tích 5 · 2 · 1 · 3 · 4 = 120.",
                "Giống bài tính tổng nhưng dùng phép nhân: `tich *= x` trong vòng lặp.",
                "Bẫy: khởi tạo `tich = 0` thì kết quả luôn là 0. Phải khởi tạo `tich = 1`."],
         explain=r'''
Bắt đầu từ 1 (nhân với 1 không làm thay đổi giá trị) rồi nhân lần lượt từng phần tử, ta được tích cả mảng; chỉ cần một
phần tử bằng 0 là tích bằng 0, và dấu của tích phụ thuộc số phần tử âm. Tích có thể cực lớn (100 số 1000 cho 10^300):
trong C sẽ tràn số, còn Python tính chính xác nhờ số nguyên không giới hạn. Python 3.8+ có sẵn `math.prod(a)`.
''',
         tests=[dict(stdin="5\n5 2 1 3 4\n", stdout="120\n"),
                dict(stdin="1\n7\n", stdout="7\n"),
                dict(stdin="3\n2 0 5\n", stdout="0\n"),
                dict(stdin="4\n-1 2 -3 4\n", stdout="24\n"),
                dict(stdin="3\n-2 3 4\n", stdout="-24\n"),
                dict(stdin="10\n1000 1000 1000 1000 1000 1000 1000 1000 1000 1000\n", stdout="1000000000000000000000000000000\n"),
                dict(stdin="5\n-1000 -1000 -1000 999 1\n", stdout="-999000000000\n")]),
    dict(id="lr-288", num=288, part="V", topic="expr", level=2, mode="stdin",
         title="Mảng 8",
         statement=r'''
Nhập một mảng gồm `n` phần tử. Tính **trung bình cộng** các phần tử trong mảng và lấy **phần nguyên** theo cách của C:
bỏ phần thập phân, giữ dấu (ví dụ 3.8 → 3, −3.5 → −3, −0.75 → 0).

**Input:** dòng đầu là số lượng phần tử `n` (1 ≤ n ≤ 200); dòng sau gồm `n` số nguyên cách nhau một dấu cách, giá trị
tuyệt đối không vượt quá 1000.

**Output:** phần nguyên của trung bình cộng.
''',
         samples=1,
         starter=r'''
# Đọc mảng, tính tổng
# Chia tổng cho n và bỏ phần thập phân (cẩn thận với tổng âm)
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
tong = sum(a)
# Chia phần trị tuyệt đối rồi gắn lại dấu: bỏ phần thập phân như phép chia số nguyên của C
tb = abs(tong) // n
if tong < 0:
    tb = -tb
print(tb)
''',
         hints=["`5 2 1 3 4`: tổng 15, trung bình 15 / 5 = 3. Với `-3 -4`: trung bình −3.5, bỏ phần thập phân được −3.",
                "Với tổng không âm, `tong // n` là đủ. Nhưng phép `//` của Python làm tròn **xuống**: `-7 // 2` cho −4, còn C cho −3.",
                "Cách an toàn: chia trị tuyệt đối `abs(tong) // n` rồi gắn dấu âm nếu tổng âm. Cũng có thể dùng `int(tong / n)` vì `int()` cắt bỏ phần thập phân."],
         explain=r'''
Trong C, `tong / n` với hai số nguyên cắt bỏ phần thập phân (làm tròn về 0), và đề yêu cầu đúng như vậy. Phép `//` của
Python làm tròn xuống nên chỉ trùng với C khi tổng không âm; vì thế lời giải chia phần trị tuyệt đối rồi gắn dấu. Với tổng
−3 và `n = 4`, kết quả là 0 (Python không có "−0" cho số nguyên). `int(tong / n)` cũng đúng ở đây vì các số đủ nhỏ để
phép chia số thực không sai số.
''',
         tests=[dict(stdin="5\n5 2 1 3 4\n", stdout="3\n"),
                dict(stdin="3\n1 2 2\n", stdout="1\n"),
                dict(stdin="2\n-3 -4\n", stdout="-3\n"),
                dict(stdin="4\n-1 -1 -1 0\n", stdout="0\n"),
                dict(stdin="1\n-1000\n", stdout="-1000\n"),
                dict(stdin="3\n1000 1000 999\n", stdout="999\n"),
                dict(stdin="6\n-5 -5 -5 -5 -5 2\n", stdout="-3\n")]),
    dict(id="lr-289", num=289, part="V", topic="algo", level=2, mode="stdin",
         title="Mảng 9",
         statement=r'''
Nhập hai mảng `a` và `b`, mỗi mảng có `n` phần tử. Hai mảng gọi là **giống nhau** nếu chúng gồm cùng các giá trị với
cùng số lần xuất hiện (không quan tâm thứ tự). Hãy kiểm tra hai mảng có giống nhau không.

**Input:** dòng đầu là số lượng phần tử `n` (1 ≤ n ≤ 1000); dòng thứ hai gồm `n` phần tử của mảng `a`; dòng thứ ba
gồm `n` phần tử của mảng `b`. Các phần tử là số nguyên có giá trị tuyệt đối không vượt quá 10^9.

**Output:** `YES` nếu hai mảng giống nhau, ngược lại in `NO`.
''',
         samples=1,
         starter=r'''
# Đọc n và hai mảng
# Sắp xếp cả hai mảng rồi so sánh
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
# Cùng các giá trị với cùng số lần xuất hiện <=> sau khi sắp xếp hai mảng trùng nhau
if sorted(a) == sorted(b):
    print("YES")
else:
    print("NO")
''',
         hints=["`5 2 1 3 4` và `2 3 5 1 4` có cùng các số 1, 2, 3, 4, 5, chỉ khác thứ tự → `YES`.",
                "Khi bỏ qua thứ tự, cách dễ nhất là đưa cả hai về cùng một thứ tự: sắp xếp rồi so sánh từng phần tử.",
                "Đừng so sánh bằng `set`: `1 1 2` và `1 2 2` có cùng tập giá trị `{1, 2}` nhưng số lần xuất hiện khác nhau, phải in `NO`."],
         explain=r'''
Hai mảng có cùng các giá trị với cùng số lần xuất hiện khi và chỉ khi bản sắp xếp của chúng giống hệt nhau, nên
`sorted(a) == sorted(b)` kiểm tra đúng điều kiện. Ví dụ của sách (hai mảng khác thứ tự vẫn là `YES`) cho thấy "giống nhau"
ở đây không xét thứ tự. Lỗi hay gặp: so sánh `a == b` (bắt buộc cùng thứ tự) hoặc `set(a) == set(b)` (bỏ qua số lần
xuất hiện). Cách khác: đếm số lần xuất hiện bằng `dict` cho từng mảng rồi so sánh.
''',
         tests=[dict(stdin="5\n5 2 1 3 4\n2 3 5 1 4\n", stdout="YES\n"),
                dict(stdin="1\n7\n7\n", stdout="YES\n"),
                dict(stdin="1\n7\n8\n", stdout="NO\n"),
                dict(stdin="3\n1 1 2\n1 2 2\n", stdout="NO\n"),
                dict(stdin="4\n4 3 2 1\n1 2 3 4\n", stdout="YES\n"),
                dict(stdin="5\n-1 0 1 0 -1\n0 -1 -1 1 0\n", stdout="YES\n"),
                dict(stdin="3\n1 2 3\n1 2 4\n", stdout="NO\n"),
                dict(stdin="300\n-3 -49 0 -26 -11 -42 7 -50 46 -11 -18 40 41 -6 4 2 -18 42 49 15 -12 45 13 -45 28 30 22 45 48 41 -2 -43 26 37 36 45 -45 -15 -35 28 -36 -8 -40 25 -22 -4 -36 43 -10 -7 48 -17 32 46 35 -47 -25 -12 44 5 10 -21 43 -11 43 -27 39 0 -18 3 -19 -6 -16 -2 16 -22 50 -29 33 7 4 -33 -34 15 25 30 44 -13 -4 27 -26 1 43 -18 -2 15 -1 -34 50 31 21 -20 11 -49 -50 -16 19 25 -9 28 -40 -25 2 -9 46 -37 41 6 -24 -22 -27 -8 -27 40 39 -7 -21 3 -6 -28 -33 21 18 1 -12 -44 31 -32 3 -24 -22 37 -37 28 15 -1 -14 -4 27 15 -19 -11 10 40 -8 -31 -44 -34 30 18 4 17 -35 -41 -48 -4 -4 -3 28 -46 -1 47 -9 35 -12 -39 37 10 -44 -33 39 -31 -12 35 -36 -50 -32 -2 7 -10 -27 -20 -29 -30 -42 -21 -43 -48 12 -16 19 -30 -17 34 50 6 25 37 -20 10 3 44 -28 10 11 -36 26 -41 -45 -43 25 -20 42 -17 48 -47 -6 31 19 -9 -23 -22 -18 -11 -28 -10 -30 -3 29 -23 25 21 40 41 -24 -37 12 34 32 46 -48 -40 25 4 -31 48 4 -41 -20 -3 -8 -36 -38 -41 -38 -12 -27 -27 10 12 -19 -39 5 -35 -13 -12 32 -2 -29 30 27 -28 -19 -8 -2 -2 33 -34 -48 -39 -12 6 -9 33 -4 -8 16 -9 27 25\n50 50 50 49 48 48 48 48 47 46 46 46 46 45 45 45 44 44 44 43 43 43 43 42 42 41 41 41 41 40 40 40 40 39 39 39 37 37 37 37 36 35 35 35 34 34 33 33 33 32 32 32 31 31 31 30 30 30 30 29 28 28 28 28 28 27 27 27 27 26 26 25 25 25 25 25 25 25 25 22 21 21 21 19 19 19 18 18 17 16 16 15 15 15 15 15 13 12 12 12 11 11 10 10 10 10 10 10 7 7 7 6 6 6 5 5 4 4 4 4 4 3 3 3 3 2 2 1 1 0 0 -1 -1 -1 -2 -2 -2 -2 -2 -2 -2 -3 -3 -3 -3 -4 -4 -4 -4 -4 -4 -6 -6 -6 -6 -7 -7 -8 -8 -8 -8 -8 -8 -9 -9 -9 -9 -9 -9 -10 -10 -10 -11 -11 -11 -11 -11 -12 -12 -12 -12 -12 -12 -12 -12 -13 -13 -14 -15 -16 -16 -16 -17 -17 -17 -18 -18 -18 -18 -18 -19 -19 -19 -19 -20 -20 -20 -20 -20 -21 -21 -21 -22 -22 -22 -22 -22 -23 -23 -24 -24 -24 -25 -25 -26 -26 -27 -27 -27 -27 -27 -27 -28 -28 -28 -28 -29 -29 -29 -30 -30 -30 -31 -31 -31 -32 -32 -33 -33 -33 -34 -34 -34 -34 -35 -35 -35 -36 -36 -36 -36 -36 -37 -37 -37 -38 -38 -39 -39 -39 -40 -40 -40 -41 -41 -41 -41 -42 -42 -43 -43 -43 -44 -44 -44 -45 -45 -45 -46 -47 -47 -48 -48 -48 -48 -49 -49 -50 -50 -50\n", stdout="YES\n"),
                dict(stdin="300\n34 2 -42 -8 -21 -16 41 23 21 35 18 -25 -26 -45 -28 30 4 35 31 -3 -46 -41 13 -38 -21 16 9 -17 -4 15 -4 18 5 -7 38 -35 -21 -7 24 15 -48 36 34 -21 -33 -35 39 -23 36 19 -20 -11 -1 -14 36 25 40 17 37 -47 -30 -21 10 24 -29 -3 -31 -16 48 19 -24 49 46 -34 -35 34 -43 8 7 -24 37 -23 24 -9 18 31 -9 -33 48 20 38 -7 22 -10 -37 -35 -18 -40 -10 18 -4 49 41 44 -27 -49 35 12 -4 14 -17 32 11 41 23 47 -26 18 32 18 -13 49 48 -27 0 45 -34 37 -49 -34 -32 -31 10 4 -43 -1 -11 -4 -7 -41 42 -13 -28 -40 -8 -8 -29 19 -27 -3 -41 40 38 27 44 42 -3 -23 -37 20 46 1 -12 -5 14 -9 5 -28 10 -15 46 42 16 -16 -27 -28 38 -13 -47 50 -35 -18 -50 -44 -8 11 6 -29 -50 27 1 45 -24 16 -43 49 12 42 -17 39 -4 -13 -37 -1 -15 -9 -32 39 7 -27 9 -25 15 -20 3 3 44 -13 -50 -17 -26 -23 -8 -8 42 2 -30 6 -2 -34 2 -44 21 25 43 47 20 22 -45 28 43 -22 15 -44 -27 9 44 34 -1 -17 -39 9 37 -17 16 -3 42 -11 28 11 6 29 -17 -38 -26 -2 -20 35 -7 13 14 -15 3 -8 -28 -29 -15 13 47 31 39 9 -50 -44 -28 -6 35 11 7 36 20 40 -40 -27 -5 -36 -15 -31 -41 -50\n50 49 49 49 49 48 48 48 47 47 47 46 46 46 45 45 44 44 44 44 43 43 42 42 42 42 42 42 41 41 41 40 40 40 39 39 39 39 38 38 38 38 37 37 37 37 36 36 36 36 35 35 35 35 35 34 34 34 34 32 32 31 31 31 30 29 28 28 27 27 25 25 24 24 24 23 23 22 22 21 21 20 20 20 20 19 19 19 18 18 18 18 18 18 17 16 16 16 16 15 15 15 15 14 14 14 13 13 13 12 12 11 11 11 11 10 10 10 9 9 9 9 9 8 7 7 7 6 6 6 5 5 4 4 3 3 3 2 2 2 1 1 0 -1 -1 -1 -1 -2 -2 -3 -2 -3 -3 -3 -4 -4 -4 -4 -4 -4 -5 -5 -6 -7 -7 -7 -7 -7 -8 -8 -8 -8 -8 -8 -8 -9 -9 -9 -9 -10 -10 -11 -11 -11 -12 -13 -13 -13 -13 -13 -14 -15 -15 -15 -15 -15 -16 -16 -16 -17 -17 -17 -17 -17 -17 -17 -18 -18 -20 -20 -20 -21 -21 -21 -21 -21 -22 -23 -23 -23 -23 -24 -24 -24 -25 -25 -26 -26 -26 -26 -27 -27 -27 -27 -27 -27 -27 -28 -28 -28 -28 -28 -28 -29 -29 -29 -29 -30 -30 -31 -31 -31 -32 -32 -33 -33 -34 -34 -34 -34 -35 -35 -35 -35 -35 -36 -37 -37 -37 -38 -38 -39 -40 -40 -40 -41 -41 -41 -41 -42 -43 -43 -43 -44 -44 -44 -44 -45 -45 -46 -47 -47 -48 -49 -49 -50 -50 -50 -50 -50\n", stdout="NO\n")]),
    dict(id="lr-290", num=290, part="V", topic="list", level=1, mode="stdin",
         title="Mảng 10",
         statement=r'''
Nhập một mảng gồm `n` phần tử. Kiểm tra mảng có **tịnh tiến** (tăng dần) không: mảng tịnh tiến nếu mỗi phần tử đều
**lớn hơn hẳn** phần tử đứng ngay trước nó. Mảng chỉ có 1 phần tử được coi là tịnh tiến.

**Input:** dòng đầu là số lượng phần tử `n` (1 ≤ n ≤ 1000); dòng sau gồm `n` số nguyên cách nhau một dấu cách, giá trị
tuyệt đối không vượt quá 10^9.

**Output:** `YES` nếu mảng tịnh tiến, ngược lại in `NO`.
''',
         samples=1,
         starter=r'''
# Đọc mảng
# Duyệt các cặp kề nhau; chỉ cần một cặp a[i-1] >= a[i] là không tịnh tiến
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
tinh_tien = True
for i in range(1, n):
    if a[i] <= a[i - 1]:     # phần tử sau không lớn hơn phần tử trước
        tinh_tien = False
        break
if tinh_tien:
    print("YES")
else:
    print("NO")
''',
         hints=["`5 2 1 3 4` không tịnh tiến vì ngay cặp đầu 5 > 2. Còn `1 2 3 4` thì tịnh tiến; `1 2 2` thì không (2 không lớn hơn hẳn 2).",
                "Giả sử mảng tịnh tiến (biến cờ `True`), duyệt các cặp kề nhau `(a[i - 1], a[i])`; gặp cặp vi phạm thì đặt cờ `False`.",
                "Điều kiện vi phạm là `a[i] <= a[i - 1]` (có dấu bằng). Chỉ kết luận `YES` sau khi đã duyệt hết các cặp."],
         explain=r'''
Mảng tăng ngặt khi và chỉ khi mọi cặp phần tử kề nhau đều tăng, nên chỉ cần kiểm tra `n - 1` cặp kề nhau; gặp một cặp sai
là dừng được ngay. Mảng 1 phần tử không có cặp nào nên giữ nguyên `YES`. Đề gốc chỉ ghi "tịnh tiến" mà không định nghĩa,
và ví dụ của sách không phân biệt được các cách hiểu, nên ở đây quy ước rõ là **tăng ngặt**. Cách ngắn:
`all(a[i] > a[i - 1] for i in range(1, n))`.
''',
         tests=[dict(stdin="5\n5 2 1 3 4\n", stdout="NO\n"),
                dict(stdin="1\n5\n", stdout="YES\n"),
                dict(stdin="4\n1 2 3 4\n", stdout="YES\n"),
                dict(stdin="3\n1 2 2\n", stdout="NO\n"),
                dict(stdin="5\n-10 -5 0 5 10\n", stdout="YES\n"),
                dict(stdin="4\n1 3 2 4\n", stdout="NO\n"),
                dict(stdin="3\n3 2 1\n", stdout="NO\n"),
                dict(stdin="2\n1 2\n", stdout="YES\n")]),
    dict(id="lr-291", num=291, part="V", topic="dict", level=1, mode="stdin",
         title="Mảng 10",
         statement=r'''
Nhập một mảng gồm `n` phần tử. Tính **số lượng phần tử phân biệt** (số giá trị khác nhau) trong mảng.

**Input:** dòng đầu là số lượng phần tử `n` (1 ≤ n ≤ 1000); dòng sau gồm `n` số nguyên cách nhau một dấu cách, giá trị
tuyệt đối không vượt quá 10^9.

**Output:** số lượng giá trị khác nhau trong mảng.
''',
         samples=1,
         starter=r'''
# Đọc mảng
# Gom các giá trị vào một tập hợp (set) và đếm số phần tử của nó
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
cac_gia_tri = set(a)         # set tự loại bỏ các giá trị trùng nhau
print(len(cac_gia_tri))
''',
         hints=["`5 2 1 3 4` có 5 giá trị khác nhau. Mảng `7 7 7 7` chỉ có 1 giá trị.",
                "Tập hợp `set` chỉ giữ mỗi giá trị một lần, nên số phần tử của `set(a)` là số giá trị phân biệt.",
                "Không dùng set: sắp xếp mảng rồi đếm các vị trí `i` có `a[i] != a[i - 1]` (cộng thêm 1 cho phần tử đầu)."],
         explain=r'''
`set(a)` chứa mỗi giá trị của `a` đúng một lần, nên `len(set(a))` là số giá trị khác nhau. Trong C (không có `set`) người ta
thường sắp xếp mảng rồi đếm số lần giá trị thay đổi; cách đó cũng dùng được trong Python. Cách kiểm tra
`if x not in da_gap` với một list cũng đúng nhưng chậm hơn (O(n^2)). Sách in tên bài này trùng với bài trước (Mảng 10).
''',
         tests=[dict(stdin="5\n5 2 1 3 4\n", stdout="5\n"),
                dict(stdin="1\n0\n", stdout="1\n"),
                dict(stdin="4\n7 7 7 7\n", stdout="1\n"),
                dict(stdin="6\n1 2 1 2 1 2\n", stdout="2\n"),
                dict(stdin="5\n-1 1 -1 1 0\n", stdout="3\n"),
                dict(stdin="400\n61 88 54 34 9 100 9 61 79 42 19 43 1 67 90 8 45 17 4 72 14 10 78 15 18 48 79 68 66 29 73 28 11 21 60 85 37 63 56 95 20 88 79 54 61 22 9 22 69 1 18 21 13 8 95 52 88 95 79 35 50 33 6 17 98 99 25 52 18 23 98 90 84 15 40 80 88 14 71 84 46 91 63 84 8 69 15 48 68 57 59 65 73 90 73 8 76 75 31 93 52 15 63 39 12 93 46 39 62 32 94 24 18 46 75 83 29 61 94 98 97 17 89 45 7 52 20 61 55 64 26 20 47 69 96 27 13 94 78 8 86 71 17 66 67 6 34 27 48 2 1 95 68 27 12 14 56 9 42 56 63 75 20 41 46 61 10 77 28 56 35 3 21 85 55 34 68 16 67 13 27 15 58 63 68 96 64 86 91 17 5 14 3 96 39 69 69 60 72 53 65 54 44 39 58 86 35 60 22 5 27 16 69 91 31 2 91 7 78 66 26 88 44 19 15 11 6 33 56 29 74 18 76 50 79 15 38 52 80 35 49 33 95 19 21 1 10 95 34 76 64 80 31 9 43 4 76 26 76 25 73 96 39 100 82 84 48 92 33 99 83 83 7 46 4 85 43 99 88 48 68 3 16 57 11 68 15 22 94 98 70 77 100 71 25 87 61 9 86 26 75 12 34 99 70 69 21 16 68 98 43 57 20 98 27 44 42 87 25 98 58 73 48 74 81 38 32 93 69 94 80 99 10 6 67 71 1 87 58 23 2 18 64 40 74 28 70 18 4 68 58 57 36 66 78 84 24 26 22 71 72 100 32 69 37 80 49 57 92 93 17 29 74 76 10 60 26 43 52 30 74 16 82 38 62 19 58 75 1 97 32 87 42 9 27 89 81 9 11 74\n", stdout="99\n")]),
    dict(id="lr-292", num=292, part="V", topic="list", level=1, mode="stdin",
         title="Tổng chẵn",
         statement=r'''
Cho mảng `N` phần tử, vị trí đánh số từ 1. Tính tổng các phần tử nằm ở **vị trí chẵn** (vị trí 2, 4, 6, ...).

**Input:** dòng đầu là số `N` (1 ≤ N ≤ 30000); dòng tiếp theo gồm `N` số nguyên `a[i]` cách nhau một dấu cách
(|a[i]| ≤ 30000).

**Output:** tổng các phần tử ở vị trí chẵn trong mảng.
''',
         samples=1,
         starter=r'''
# Đọc mảng
# Vị trí chẵn (đếm từ 1) ứng với chỉ số lẻ (đếm từ 0): cộng a[1], a[3], a[5], ...
''',
         solution=r'''
n = int(input())
a = list(map(int, input().split()))
tong = 0
for i in range(1, n, 2):     # chỉ số 1, 3, 5, ... là các vị trí 2, 4, 6, ...
    tong += a[i]
print(tong)
''',
         hints=["`1 -8 -1 2 9`: các vị trí chẵn là vị trí 2 (−8) và vị trí 4 (2), tổng −6.",
                "Vị trí `i + 1` chẵn khi chỉ số `i` lẻ. Duyệt `range(1, n, 2)` để lấy các chỉ số 1, 3, 5, ...",
                "Đây là **vị trí** chẵn chứ không phải **giá trị** chẵn. Với `N = 1` không có vị trí chẵn nào, tổng là 0."],
         explain=r'''
`range(1, n, 2)` đi qua đúng các chỉ số lẻ 1, 3, 5, ..., tức các vị trí chẵn 2, 4, 6, ... khi đếm từ 1, nên tổng là đáp án.
Ví dụ của sách tình cờ cho cùng kết quả nếu cộng các **giá trị** chẵn (−8 và 2), nhưng đề yêu cầu cộng theo **vị trí**:
với `2 1 4 3 6 5` đáp án là 1 + 3 + 5 = 9. Lỗi hay gặp khác là dùng `range(0, n, 2)` (vị trí lẻ). Cách ngắn: `sum(a[1::2])`.
''',
         tests=[dict(stdin="5\n1 -8 -1 2 9\n", stdout="-6\n"),
                dict(stdin="1\n5\n", stdout="0\n"),
                dict(stdin="2\n3 4\n", stdout="4\n"),
                dict(stdin="6\n2 1 4 3 6 5\n", stdout="9\n"),
                dict(stdin="4\n-30000 30000 -30000 30000\n", stdout="60000\n"),
                dict(stdin="7\n0 -1 0 -1 0 -1 0\n", stdout="-3\n"),
                dict(stdin="301\n-25609 2585 7562 -15120 11554 26196 8607 758 -26861 3597 15704 8379 -1547 -28715 27856 -21972 18659 4691 -12928 26840 -27786 -8671 -2771 22423 -20365 -9542 4571 -13357 -20103 25035 11150 4670 -18978 -16548 -11117 -12204 2368 27868 28375 9766 -14012 -9101 10715 21048 -5815 -6476 -746 -2675 -4806 4290 -18987 -4771 -26637 26944 1264 -10216 -4524 -17718 -17745 16323 -24572 22396 4891 -29843 -13071 -28193 -12171 -8487 23272 -2553 -6105 2794 -26159 20288 -4787 26289 12887 20108 17001 18414 -27590 3596 -7426 -12824 -12144 20180 15886 -10421 -10123 4360 16645 -8556 284 -24574 13802 -26880 -6798 -349 23821 -5526 -26125 25701 22252 17937 -19505 -20979 15906 -20616 -5574 -26670 21145 -28400 -619 -12524 -9605 -29372 470 -21642 4489 -7704 -1798 4131 20166 22237 -24921 -20615 9086 16422 23444 23256 1988 -2382 24568 14838 23866 -16692 1231 4873 11876 -28200 4157 8758 20063 -21512 -8532 -11800 7325 -3104 -17330 -18949 -26314 -27987 -21836 -9261 -24813 26103 721 10873 13319 29898 22511 -2517 -15595 -22575 -20220 12891 27817 1161 -20757 -27076 4590 -20471 -16784 25587 7700 -6495 23158 -21074 -8803 1754 -431 -14463 27133 7281 -2730 7850 1436 1505 -14331 -20911 7044 15473 -24794 27472 -28551 -24032 20367 28217 18621 22434 -15070 26621 -14229 26050 -23733 -10951 11653 18240 23663 20099 25767 -9407 29664 -4149 -17823 615 -5039 5999 -7781 27175 -24998 -9725 -17013 20101 23269 19697 327 3821 13296 17506 16735 -4800 -22770 29387 -22958 15191 19776 -9538 -27547 20344 -17577 -19551 17455 -15951 -19213 1433 -25827 6272 24190 -19029 17778 -2303 -14126 -2260 -9894 29202 6476 -10908 13298 3938 4292 29475 -12057 27328 -19949 -27397 16571 23721 -12850 -596 1862 -19077 6757 5892 -11257 2210 28559 -17312 691 8574 28488 -13537 13733 3133 11757 22215 -3707 19721 -5993 22854 23619 -21618 -29900 18197 -26450 -23904 -19972 9589 -6386 27104 -26650\n", stdout="172866\n")]),
]
