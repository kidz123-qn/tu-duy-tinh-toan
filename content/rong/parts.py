# Bộ bài "Bí kíp luyện rồng" (codefun.vn), chuyển sang Python.
# Bài nằm trong content/rong/rNN.py (biến PROBLEMS), mỗi bài gắn `part` là id một phần dưới đây.
# Định dạng: content/FORMAT.md, mục "Bí kíp luyện rồng".

SOURCE = dict(
    title="Bí kíp luyện rồng",
    author="Hồ Đắc Phương (chủ biên)",
    site="http://codefun.vn",
    note=r'''
Bộ bài lập trình cơ bản của codefun.vn, dùng để dạy nhập môn lập trình. Sách gốc viết cho C;
ở đây mỗi đề được **viết lại cho Python** (đọc bằng `input()`, in bằng `print()`), giữ nguyên yêu cầu,
giới hạn và ví dụ của sách. Mỗi bài có **hướng tư duy** (mở dần từng bước) và **đáp án** kèm phân tích.
''',
)

PARTS = [
    dict(id="I", title="Phần I. Nhập – xuất và phép toán", topic="io", intro=r'''
Đọc dữ liệu, tính toán bằng các phép toán số học, in kết quả đúng định dạng.

| Việc cần làm | Python |
|---|---|
| Đọc một số nguyên trên một dòng | `n = int(input())` |
| Đọc nhiều số trên cùng một dòng | `a, b = map(int, input().split())` |
| Chia lấy phần nguyên, lấy dư | `a // b`, `a % b` |
| Lũy thừa, căn bậc hai | `a ** b`, `math.sqrt(x)` hoặc `x ** 0.5` |
| In số thực với 2 chữ số thập phân | `print(f"{x:.2f}")` |
| Mã ký tự và ngược lại | `ord("a")` → 97, `chr(65)` → `"A"` |

Không in lời nhắc trong `input(...)`: máy chấm so sánh từng ký tự của output.
'''),
    dict(id="II", title="Phần II. Điều kiện", topic="cond", intro=r'''
Chọn hành động theo điều kiện bằng `if / elif / else`. Python không có `switch-case` kiểu C;
dùng chuỗi `elif` hoặc tra cứu trong dict.

- Điều kiện ghép: `and`, `or`, `not`; so sánh nối tiếp `0 <= x <= 10`.
- Xét **từ trường hợp hẹp nhất** (hoặc từ ngưỡng cao nhất) xuống, vì `elif` dừng ở nhánh đúng đầu tiên.
- Bài "có nhiều test" (đọc tới hết dữ liệu): `for line in sys.stdin:` sau khi `import sys`.
'''),
    dict(id="III", title="Phần III. Vòng lặp", topic="loop", intro=r'''
Lặp lại công việc bằng `for` (biết trước số lần) và `while` (lặp đến khi điều kiện sai).

- `for i in range(a, b + 1)`: duyệt từ `a` đến `b`.
- Mẫu tích lũy: khởi tạo biến **trước** vòng lặp, cập nhật **trong** vòng lặp, dùng **sau** vòng lặp.
- Tách chữ số: `n % 10` lấy chữ số cuối, `n //= 10` bỏ chữ số cuối.
- Với giới hạn lớn (10^9, 10^12) hãy tìm công thức thay vì lặp từng số.
'''),
    dict(id="IV", title="Phần IV. Xâu", topic="io", intro=r'''
Xử lý chuỗi ký tự (`str`). Chuỗi trong Python **không sửa tại chỗ được**: mọi phép biến đổi tạo chuỗi mới.

| Việc cần làm | Python |
|---|---|
| Độ dài, ký tự thứ i, đảo ngược | `len(s)`, `s[i]`, `s[::-1]` |
| Hoa / thường | `s.upper()`, `s.lower()`, `ch.isupper()`, `ch.isdigit()` |
| Tách từ, nối lại | `s.split()`, `" ".join(ds)` |
| Tìm, đếm, thay | `s.find(t)`, `s.count(t)`, `s.replace(a, b)` |
| Dịch ký tự trong bảng chữ cái | `chr((ord(ch) - ord("a") + k) % 26 + ord("a"))` |

Dòng có thể chứa dấu cách: đọc cả dòng bằng `input()`, đừng `split()` khi đề cần giữ nguyên.
'''),
    dict(id="V", title="Phần V. Mảng", topic="list", intro=r'''
Mảng trong C tương ứng với `list` trong Python.

- Đọc n số trên một dòng: `a = list(map(int, input().split()))`.
- Duyệt theo chỉ số khi cần vị trí: `for i in range(len(a))`; cần cả hai thì `enumerate(a)`.
- Hàm có sẵn: `sum(a)`, `max(a)`, `min(a)`, `a.index(x)`, `sorted(a)`.
- Mảng hai chiều: `[list(map(int, input().split())) for _ in range(m)]`.
- In list cách nhau dấu cách: `print(*a)`.
'''),
    dict(id="VI", title="Phần VI. Đệ quy", topic="rec", intro=r'''
Hàm đệ quy gọi lại chính nó với bài toán **nhỏ hơn**, cho tới **trường hợp cơ sở** trả lời được ngay.

1. Xác định trường hợp cơ sở (n = 0, n = 1, chuỗi rỗng...).
2. Giả sử hàm đã giải đúng bài nhỏ hơn, dùng kết quả đó để giải bài hiện tại.
3. Mỗi lần gọi phải tiến gần trường hợp cơ sở, nếu không sẽ gặp `RecursionError`.

Bài liệt kê (sinh mọi dãy, mọi cách đi) thường dùng **quay lui**: thử một lựa chọn, gọi đệ quy, rồi bỏ lựa chọn đó.
'''),
    dict(id="VII", title="Phần VII. Toán", topic="expr", intro=r'''
Các bài toán số học và hình học: ước chung, bội chung, số nguyên tố, phương trình, tam giác, hình tròn.

- `math.gcd(a, b)`; bội chung nhỏ nhất `a * b // math.gcd(a, b)`.
- Kiểm tra nguyên tố: thử chia đến `int(n ** 0.5)` (hoặc `math.isqrt(n)`).
- Khoảng cách hai điểm: `math.hypot(x2 - x1, y2 - y1)`.
- So sánh số thực: dùng sai số nhỏ, ví dụ `abs(a - b) < 1e-9`, thay vì `==`.
'''),
]
