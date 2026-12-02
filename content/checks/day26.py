SECTIONS = [
    dict(h="Thư viện chuẩn, thư viện ngoài và pip", gen=[], ask=[
        dict(id="d26-t1-01", topic="lib", type="concept", level=1,
             q="Lệnh nào **gỡ cài đặt** thư viện `numpy`?",
             options=["`pip uninstall numpy`", "`pip remove numpy`", "`pip install --upgrade numpy`", "`pip list numpy`"],
             answer=0,
             explain=r'''Theo bảng lệnh pip: `install` để cài, `list` để liệt kê, `uninstall` để gỡ, `install --upgrade` để nâng cấp. pip không có lệnh `remove`.'''),
        dict(id="d26-t1-02", topic="lib", type="concept", level=2,
             q="Chạy `pip install pandas`, bạn thấy pip tự cài thêm cả `numpy` dù không yêu cầu. Vì sao?",
             options=["pip tự xử lý các gói phụ thuộc (dependencies) mà pandas cần để chạy",
                      "pip luôn cài kèm mọi gói phổ biến trên PyPI",
                      "numpy thuộc thư viện chuẩn nên được cài lại",
                      "Đây là lỗi của pip, nên gỡ numpy đi"],
             answer=0,
             explain=r'''pandas dựa trên numpy, tức numpy là gói phụ thuộc của pandas; pip tự tìm và cài các gói phụ thuộc như vậy. numpy là thư viện ngoài, không thuộc thư viện chuẩn, và gỡ nó đi thì pandas không chạy được.'''),
        dict(id="d26-t1-03", topic="lib", type="concept", level=2,
             q="Trên một máy vừa cài Python, `import math` chạy được nhưng `import numpy` báo `ModuleNotFoundError`. Giải thích nào đúng?",
             options=["numpy là thư viện ngoài, phải cài bằng `pip install numpy`; math là thư viện chuẩn có sẵn",
                      "Phải `import math` trước rồi mới `import numpy` được",
                      "Tên đúng phải viết hoa: `import Numpy`",
                      "numpy chỉ dùng được sau khi đã cài pandas"],
             answer=0,
             explain=r'''Thư viện chuẩn (`math`, `random`, `datetime`) có sẵn trong mọi bản cài Python. Thư viện ngoài như `numpy`, `pandas`, `matplotlib` phải được cài từ PyPI bằng pip rồi mới `import` được.'''),
        dict(id="d26-t1-04", topic="lib", type="concept", level=1,
             q="Theo slide, mục tiêu của việc dùng thư viện là gì?",
             options=["Tái sử dụng code, tăng hiệu quả và tiếp cận chức năng chuyên biệt",
                      "Bảo đảm chương trình không còn bug",
                      "Không cần học cách viết hàm nữa",
                      "Làm tệp mã nguồn nhỏ hơn bằng cách nén lại"],
             answer=0,
             explain=r'''Thư viện là tập hợp các module chứa hàm, lớp, phương thức viết sẵn; dùng lại chúng giúp không phải viết lại từ đầu. Thư viện không làm chương trình của bạn hết bug.'''),
        dict(id="d26-t1-05", topic="lib", type="concept", level=1,
             q="Lệnh `pip list` dùng để làm gì?",
             options=["Liệt kê các gói đã cài trên máy cùng phiên bản của chúng",
                      "Liệt kê mọi gói đang có trên PyPI",
                      "Cài tất cả các gói ghi trong một danh sách",
                      "Liệt kê các hàm có trong một module"],
             answer=0,
             explain=r'''`pip list` chỉ cho xem các gói **đã cài trên máy bạn** và phiên bản của chúng. Muốn cài thì dùng `pip install`; kho PyPI rất lớn, không liệt kê bằng lệnh này.'''),
        dict(id="d26-t1-06", topic="lib", type="concept", level=2,
             q="Về thư viện và pip, phát biểu nào **sai**?",
             options=["Phải chạy `pip install math` trước khi `import math`",
                      "PyPI là kho thư viện mà pip kết nối tới",
                      "`pandas`, `matplotlib`, `numpy` là thư viện ngoài",
                      "Nên ưu tiên thư viện chuẩn khi nó đã đủ dùng"],
             answer=0,
             explain=r'''`math` là thư viện chuẩn, có sẵn trong mọi bản cài Python nên chỉ cần `import math`. Ba phát biểu còn lại đúng với slide, kể cả gợi ý ưu tiên thư viện chuẩn khi đủ dùng.'''),
    ]),
    dict(h="math: hằng số, làm tròn, lũy thừa và căn", gen=["lib.gen_lam_tron"], ask=[
        dict(id="d26-t2-01", topic="lib", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
import math
print(math.ceil(3.0), math.ceil(-3.5), math.floor(-0.5))
''',
             options=["3 -3 -1", "4 -4 -1", "3 -4 0", "4 -3 0"], answer=0, verify="stdout",
             explain=r'''`3.0` đã là số nguyên nên `ceil` giữ nguyên 3. Với số âm, làm tròn **lên** là đi về phía 0 (`-3.5` thành `-3`), còn làm tròn **xuống** đi ra xa 0 (`-0.5` thành `-1`).'''),
        dict(id="d26-t2-02", topic="lib", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
import math
x = math.pow(3, 2)
print(x, type(x).__name__)
''',
             options=["9.0 float", "9 int", "9.0 int", "6.0 float"], answer=0, verify="stdout",
             explain=r'''`math.pow` **luôn** trả về `float`, kể cả khi hai đối số là số nguyên, nên được `9.0`. Muốn ra `9` kiểu `int` thì dùng `3 ** 2`.'''),
        dict(id="d26-t2-03", topic="lib", type="bug", level=1,
             q="Đoạn code muốn tính chu vi hình vuông có diện tích 25. Chạy nó thì điều gì xảy ra?",
             code=r'''
import math
dien_tich = 25
canh = sqrt(dien_tich)
print(4 * canh)
''',
             options=["Lỗi NameError", "20.0", "20", "Lỗi ValueError"], answer=0, verify="error:NameError",
             explain=r'''`import math` chỉ tạo ra tên `math`; muốn dùng hàm phải gọi kèm tên module: `math.sqrt(dien_tich)`. Tên `sqrt` đứng một mình chưa được định nghĩa nên gây `NameError` ngay ở dòng 3, chưa tới `print`.'''),
        dict(id="d26-t2-04", topic="lib", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
import math
r = 3
print(round(2 * math.pi * r, 2), math.sqrt(49) == 7)
''',
             options=["18.85 True", "18.85 False", "18.84 True", "9.42 True"], answer=0, verify="stdout",
             explain=r'''Chu vi `2 * pi * 3` xấp xỉ 18.8496, làm tròn 2 chữ số được 18.85. `math.sqrt(49)` là `7.0` (float) nhưng vẫn **bằng** `7` khi so sánh `==`, nên in `True`.'''),
        dict(id="d26-t2-05", topic="lib", type="concept", level=1,
             q="Với số **dương** `x`, hàm nào luôn cho cùng kết quả với `math.floor(x)`?",
             options=["`math.trunc(x)`", "`math.ceil(x)`", "`round(x)`", "`math.sqrt(x)`"],
             answer=0,
             explain=r'''Với số dương, cắt phần thập phân (`trunc`) cũng chính là làm tròn xuống (`floor`). Hai hàm chỉ khác nhau với số âm, ví dụ `trunc(-2.5)` là `-2` còn `floor(-2.5)` là `-3`. `round` thì có thể làm tròn lên.'''),
        dict(id="d26-t2-06", topic="lib", type="concept", level=2,
             q="Về các hàm của mô-đun `math`, phát biểu nào **sai**?",
             options=["`math.trunc(-2.7)` và `math.floor(-2.7)` cho cùng kết quả",
                      "`math.pow(2, 4)` trả về `16.0`",
                      "`math.sqrt(x)` chỉ dùng được khi `x >= 0`",
                      "`math.e` là cơ số của logarit tự nhiên"],
             answer=0,
             explain=r'''`math.trunc(-2.7)` cắt phần thập phân thành `-2`, còn `math.floor(-2.7)` đi về phía âm vô cùng thành `-3`. Các phát biểu còn lại đúng: `pow` luôn trả về float, `sqrt` cần `x >= 0`.'''),
    ]),
    dict(h="random: mô phỏng ngẫu nhiên", gen=[], ask=[
        dict(id="d26-t3-01", topic="lib", type="concept", level=1,
             q="Muốn mô phỏng một lần tung xúc xắc 6 mặt (kết quả từ 1 đến 6), lệnh nào đúng?",
             options=["`random.randint(1, 6)`", "`random.randint(1, 7)`", "`random.randint(0, 6)`", "`random.random() * 6`"],
             answer=0,
             explain=r'''`randint(a, b)` gồm **cả hai biên**, nên `randint(1, 6)` cho đúng 1..6. `randint(1, 7)` là suy theo `range` nên có thể ra 7; `random.random() * 6` cho số thực chứ không phải số nguyên.'''),
        dict(id="d26-t3-02", topic="lib", type="output", level=1,
             q="Đoạn code sau in ra gì? (Kết quả không phụ thuộc vào thứ tự xáo trộn.)",
             code=r'''
import random
ds = ["a", "b", "c"]
ds = random.shuffle(ds)
print(ds)
''',
             options=["None", "['a', 'b', 'c']", "[]", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''`random.shuffle` xáo trộn list tại chỗ và trả về `None`. Gán kết quả đó lại cho `ds` làm mất luôn list; đúng ra chỉ cần gọi `random.shuffle(ds)` rồi dùng tiếp `ds`.'''),
        dict(id="d26-t3-03", topic="lib", type="output", level=2,
             q="Đoạn code sau in ra gì? (`random.seed(5)` chỉ cố định chuỗi số ngẫu nhiên để lần chạy nào cũng như nhau.)",
             code=r'''
import random
random.seed(5)
gap = set()
for i in range(1000):
    gap.add(random.randint(1, 3))
print(sorted(gap))
''',
             options=["[1, 2, 3]", "[1, 2]", "[0, 1, 2]", "[0, 1, 2, 3]"], answer=0, verify="stdout",
             explain=r'''Sau 1000 lần rút, mọi giá trị có thể có của `randint(1, 3)` đều đã xuất hiện, và đó là 1, 2, 3: gồm cả hai biên. `[1, 2]` là nhầm với `range(1, 3)`; `randint(1, 3)` không bao giờ cho 0.'''),
        dict(id="d26-t3-04", topic="lib", type="output", level=1,
             q="Đoạn code sau in ra gì? (Kết quả không phụ thuộc vào phần tử được chọn.)",
             code=r'''
import random
mau = ["do", "xanh", "vang"]
c = random.choice(mau)
print(c in mau, len(mau))
''',
             options=["True 3", "True 2", "False 3", "False 2"], answer=0, verify="stdout",
             explain=r'''`random.choice` trả về **một phần tử** của dãy nên `c in mau` luôn đúng. Nó chỉ chọn chứ không lấy phần tử ra khỏi list, nên `mau` vẫn có 3 phần tử.'''),
        dict(id="d26-t3-05", topic="lib", type="concept", level=2,
             q="Giá trị nào **không thể** là kết quả của `random.random()`?",
             options=["`1.0`", "`0.0`", "`0.5`", "`0.999`"],
             answer=0,
             explain=r'''`random.random()` trả về số thực trong khoảng `[0, 1)`: có thể bằng 0 nhưng luôn **nhỏ hơn** 1. Khác với `randint(a, b)`, ở đây biên phải không được lấy.'''),
        dict(id="d26-t3-06", topic="lib", type="concept", level=2,
             q="Cần một số **thực** ngẫu nhiên trong khoảng `[0, 10)`. Biểu thức nào phù hợp?",
             options=["`random.random() * 10`", "`random.randint(0, 10)`", "`random.random(10)`", "`random.choice(10)`"],
             answer=0,
             explain=r'''`random.random()` cho số thực trong `[0, 1)`, nhân 10 được `[0, 10)`. `randint(0, 10)` cho số **nguyên** và có thể ra đúng 10; `random.random` không nhận đối số, còn `choice` cần một dãy chứ không nhận một số.'''),
    ]),
    dict(h="datetime: ngày, giờ, timedelta và strftime", gen=["lib.gen_cong_ngay"], ask=[
        dict(id="d26-t4-01", topic="lib", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
from datetime import datetime
t = datetime(2025, 3, 1, 8, 45)
print(t.strftime("%H:%M %d/%m"))
''',
             options=["08:45 01/03", "08:03 01/45", "8:45 1/3", "08:45 03/01"], answer=0, verify="stdout",
             explain=r'''`%H:%M` là giờ:phút (`08:45`), `%d/%m` là ngày/tháng (`01/03`); các mã này luôn in đủ hai chữ số. Phương án `08:03 01/45` là nhầm `%M` (phút) với `%m` (tháng).'''),
        dict(id="d26-t4-02", topic="lib", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
from datetime import datetime, timedelta
d = datetime(2025, 3, 1, 22, 0)
print(d + timedelta(hours=5))
''',
             options=["2025-03-02 03:00:00", "2025-03-01 27:00:00", "2025-03-01 03:00:00", "2025-03-06 22:00:00"],
             answer=0, verify="stdout",
             explain=r'''22 giờ cộng 5 giờ vượt quá nửa đêm nên sang ngày 2, lúc 3 giờ sáng: `timedelta` tự lo việc qua ngày. `2025-03-06 22:00:00` là nhầm `hours=5` thành 5 ngày.'''),
        dict(id="d26-t4-03", topic="lib", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
import datetime
d = datetime.date(2025, 2, 20)
print(d + datetime.timedelta(weeks=2))
''',
             options=["2025-03-06", "2025-02-34", "2025-03-04", "2025-02-22"], answer=0, verify="stdout",
             explain=r'''`weeks=2` là 14 ngày. Tháng 2/2025 có 28 ngày nên ngày 20 cộng 14 sang tháng 3: ngày 6. `2025-03-04` là tính như tháng nào cũng 30 ngày; `2025-02-22` là nhầm 2 tuần thành 2 ngày.'''),
        dict(id="d26-t4-04", topic="lib", type="concept", level=1,
             q="Trong thư viện `datetime`, đối tượng nào biểu diễn một **khoảng thời gian** (ví dụ 3 ngày 5 giờ) để cộng/trừ với ngày giờ?",
             options=["`timedelta`", "`datetime.time`", "`datetime.date`", "`strftime`"],
             answer=0,
             explain=r'''`timedelta(days=..., hours=...)` là một khoảng thời gian. `datetime.time` là một **thời điểm** trong ngày (giờ, phút, giây), `date` là một ngày cụ thể, còn `strftime` là phương thức đổi thời gian thành chuỗi.'''),
        dict(id="d26-t4-05", topic="lib", type="concept", level=2,
             q="Cho `d = date(2025, 3, 1)`. Mẫu nào trong `d.strftime(...)` cho ra chuỗi `01-03-2025`?",
             options=['`"%d-%m-%Y"`', '`"%d-%M-%Y"`', '`"%m-%d-%Y"`', '`"%Y-%m-%d"`'],
             answer=0,
             check=r'''
from datetime import date
d = date(2025, 3, 1)
for m in ["%d-%m-%Y", "%d-%M-%Y", "%m-%d-%Y", "%Y-%m-%d"]:
    if d.strftime(m) == "01-03-2025":
        print('`"' + m + '"`')
''',
             explain=r'''Cần ngày trước (`%d`), rồi tháng (`%m` chữ thường), rồi năm 4 chữ số (`%Y`). `%M` chữ hoa là phút; `%m-%d-%Y` cho `03-01-2025`; `%Y-%m-%d` cho `2025-03-01`.'''),
        dict(id="d26-t4-06", topic="lib", type="output", level=3,
             q="Bạn muốn in ngày theo dạng ngày/tháng/năm nhưng gõ nhầm một mã. Đoạn code sau in ra gì?",
             code=r'''
from datetime import date
d = date(2025, 12, 31)
print(d.strftime("%d/%M/%Y"))
''',
             options=["31/00/2025", "31/12/2025", "Lỗi ValueError", "31/M/2025"], answer=0, verify="stdout",
             explain=r'''`%M` là **phút**, không phải tháng. Một `date` không có giờ phút nên phút được coi là 0 và in `00`. Python không báo lỗi, nên bug này dễ lọt qua nếu không đọc kỹ kết quả.'''),
    ]),
    dict(h="matplotlib: trực quan hóa dữ liệu", gen=[], ask=[
        dict(id="d26-t5-01", topic="lib", type="concept", level=1,
             q="Trong quy trình ba bước của matplotlib, lệnh nào thực hiện bước **hiển thị** biểu đồ?",
             options=["`plt.show()`", "`plt.plot(x, y)`", "`plt.legend()`", "`plt.title(\"...\")`"],
             answer=0,
             explain=r'''Ba bước: chuẩn bị dữ liệu → vẽ (`plt.plot`, `plt.bar`...) → hiển thị bằng `plt.show()`. `plt.legend` và `plt.title` chỉ thêm chú giải và tiêu đề vào biểu đồ đang vẽ.'''),
        dict(id="d26-t5-02", topic="lib", type="concept", level=1,
             q="Muốn thể hiện **nhiệt độ trung bình của 12 tháng** trong năm để thấy xu hướng tăng giảm theo thời gian, nên dùng hàm nào?",
             options=["`plt.plot(thang, nhiet_do)`", "`plt.pie(nhiet_do)`", "`plt.hist(nhiet_do, bins=12)`",
                      "`plt.legend(nhiet_do)`"],
             answer=0,
             explain=r'''Biểu đồ đường hợp với dữ liệu biến thiên theo một trục liên tục, thường là thời gian. `plt.pie` dùng cho tỉ trọng "phần trong tổng"; `plt.hist` cho phân phối tần suất, không giữ thứ tự các tháng.'''),
        dict(id="d26-t5-03", topic="lib", type="concept", level=2,
             q="Muốn thể hiện **tỉ trọng** các khoản chi (ăn uống, đi lại, học tập) trong tổng chi tiêu một tháng, chọn biểu đồ nào?",
             options=["Biểu đồ tròn: `plt.pie(sizes, labels=...)`", "Biểu đồ đường: `plt.plot(x, y)`",
                      "Histogram: `plt.hist(data, bins=...)`", "Chỉ cần `plt.xlabel` và `plt.ylabel`"],
             answer=0,
             explain=r'''Biểu đồ tròn dành cho "phần trong tổng": mỗi lát là một khoản chi, thêm `autopct` để hiện phần trăm. Histogram dùng cho phân phối của một biến liên tục, không phải tỉ trọng.'''),
        dict(id="d26-t5-04", topic="lib", type="concept", level=2,
             q="Biểu đồ vẽ bởi đoạn code sau **còn thiếu** thành phần nào?",
             code=r'''
import matplotlib.pyplot as plt
nam = [2022, 2023, 2024]
so_sv = [300, 350, 420]
plt.plot(nam, so_sv)
plt.title("Số sinh viên nhập học")
plt.xlabel("Năm")
plt.show()
''',
             options=["Nhãn trục y (`plt.ylabel`)", "Tiêu đề (`plt.title`)", "Nhãn trục x (`plt.xlabel`)",
                      "Đường biểu diễn dữ liệu (`plt.plot`)"],
             answer=0,
             explain=r'''Code đã có dữ liệu, đường vẽ, tiêu đề và nhãn trục x, nhưng chưa gọi `plt.ylabel(...)`, nên người xem không biết trục y đo gì. Chỉ có một đường nên chưa cần `plt.legend()`.'''),
        dict(id="d26-t5-05", topic="lib", type="concept", level=2,
             q="Về các loại biểu đồ của matplotlib, phát biểu nào **sai**?",
             options=["`plt.hist` dùng để so sánh doanh số giữa các cửa hàng (các nhóm rời rạc)",
                      "`plt.bar(categories, values)` dùng để so sánh các nhóm rời rạc",
                      "Trong `plt.hist(data, bins=10)`, `bins` là số khoảng chia",
                      "Trong `plt.pie`, tham số `autopct` hiển thị phần trăm trên từng lát"],
             answer=0,
             explain=r'''So sánh các nhóm rời rạc là việc của biểu đồ cột `plt.bar`. Histogram thể hiện **phân phối** của một biến liên tục: đếm có bao nhiêu giá trị rơi vào mỗi khoảng.'''),
        dict(id="d26-t5-06", topic="lib", type="concept", level=1,
             q="Theo slide, vì sao cần trực quan hóa dữ liệu?",
             options=["Truyền đạt thông tin hiệu quả, nhìn nhanh xu hướng và điểm bất thường (outliers)",
                      "Để dữ liệu chiếm ít bộ nhớ hơn",
                      "Để chương trình tính toán nhanh hơn",
                      "Để tự động sửa các giá trị sai trong dữ liệu"],
             answer=0,
             explain=r'''"Một hình hơn ngàn lời": biểu đồ giúp thấy ngay xu hướng và điểm bất thường mà nhìn bảng số khó nhận ra. Vẽ biểu đồ không thay đổi hay sửa dữ liệu.'''),
    ]),
    dict(h="pandas: Series và DataFrame", gen=[], ask=[
        dict(id="d26-t6-01", topic="lib", type="concept", level=1,
             q="Trong đoạn code sau, `gia_tri` nhận giá trị nào?",
             code=r'''
import pandas as pd
s = pd.Series([10, 20, 30], index=["x", "y", "z"])
gia_tri = s["y"]
''',
             options=["20", "10", "30", "Lỗi, vì Series chỉ truy cập được bằng vị trí số"],
             answer=0,
             explain=r'''Mỗi giá trị của Series gắn với một nhãn trong **index**: `x` → 10, `y` → 20, `z` → 30. `s["y"]` lấy giá trị theo nhãn nên được 20; chọn 10 là nhầm nhãn `y` với vị trí 0.'''),
        dict(id="d26-t6-02", topic="lib", type="concept", level=2,
             q="DataFrame `df` có các hàng với nhãn index `\"a\"`, `\"b\"`, `\"c\"`, `\"d\"`. `df.loc[\"b\":\"d\"]` lấy những hàng nào?",
             options=["b, c, d", "b, c", "c, d", "Báo lỗi vì `.loc` không nhận nhãn là chuỗi"],
             answer=0,
             explain=r'''`.loc` làm việc theo **nhãn** và slice của nó **gồm** cả biên phải, nên lấy b, c, d. Chọn b, c là áp quy tắc của list (và của `.iloc`): không gồm biên phải.'''),
        dict(id="d26-t6-03", topic="lib", type="concept", level=2,
             q="Trong đoạn code sau, `kq` là gì?",
             code=r'''
import pandas as pd
s = pd.Series([5, 12, 8, 15], index=["An", "Binh", "Chi", "Dung"])
kq = s[["An", "Dung"]]
''',
             options=["Một Series gồm 2 phần tử: An → 5 và Dung → 15",
                      "Số 20, tổng của hai giá trị",
                      "Cả 4 phần tử, từ An đến Dung",
                      "Lỗi, phải viết `s[\"An\", \"Dung\"]`"],
             answer=0,
             explain=r'''Truyền vào **một list nhãn** (hai lớp ngoặc vuông) thì Series trả về đúng các phần tử ứng với những nhãn đó, vẫn ở dạng Series. Không có phép cộng nào; muốn lấy một khoảng liên tiếp thì mới dùng slice.'''),
        dict(id="d26-t6-04", topic="lib", type="concept", level=2,
             q="`df.iloc[0, 1]` lấy gì từ DataFrame `df`?",
             options=["Giá trị ở hàng vị trí 0, cột vị trí 1 (cột thứ hai)",
                      "Hai hàng đầu tiên: hàng 0 và hàng 1",
                      "Giá trị ở hàng có nhãn 1, cột có nhãn 0",
                      "Cột thứ nhất của hàng thứ hai"],
             answer=0,
             explain=r'''`.iloc[hàng, cột]` dùng **vị trí** số nguyên bắt đầu từ 0: phần đầu là hàng, phần sau là cột, nên vị trí cột 1 là cột thứ hai. Truy cập theo nhãn là việc của `.loc`.'''),
        dict(id="d26-t6-05", topic="lib", type="concept", level=1,
             q="`df.tail(3)` trả về gì?",
             options=["3 hàng cuối của DataFrame", "3 hàng đầu của DataFrame", "3 cột cuối của DataFrame",
                      "Chỉ hàng ở vị trí 3"],
             answer=0,
             explain=r'''`head(n)` lấy n dòng đầu, `tail(n)` lấy n dòng cuối; cả hai đều tính theo **hàng**. Hai phương thức này hay dùng để xem nhanh dữ liệu vừa đọc từ CSV.'''),
        dict(id="d26-t6-06", topic="lib", type="concept", level=2,
             q="Lệnh `df.sort_values(by=\"Diem\")` làm gì?",
             options=["Sắp xếp các hàng của `df` theo giá trị trong cột `Diem`",
                      "Sắp xếp tên các cột theo thứ tự chữ cái",
                      "Chỉ giữ lại cột `Diem`",
                      "Tính tổng các giá trị trong cột `Diem`"],
             answer=0,
             explain=r'''`sort_values(by=...)` sắp xếp các **hàng** theo giá trị của cột được chỉ định (mặc định tăng dần). Muốn lấy riêng một cột thì viết `df["Diem"]`.'''),
    ]),
]
