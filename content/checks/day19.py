SECTIONS = [
    dict(h="Kế thừa: lớp con chuyên biệt hóa lớp cha", gen=[], ask=[
        dict(id="d19-t1-01", topic="oop", type="concept", level=1,
             q="Cú pháp nào khai báo `XeTai` là lớp con của `Xe`?",
             options=["class XeTai(Xe):", "class Xe(XeTai):", "class XeTai extends Xe:", "class XeTai: Xe"], answer=0,
             explain=r'''Tên lớp cha được ghi trong ngoặc ngay sau tên lớp con. `class Xe(XeTai):` làm ngược lại: biến `Xe` thành lớp con của `XeTai`.'''),
        dict(id="d19-t1-02", topic="oop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
class Hinh:
    def __init__(self, ten):
        self.ten = ten

    def gioi_thieu(self):
        return "Tôi là " + self.ten

class Tron(Hinh):
    pass

print(Tron("hình tròn").gioi_thieu())
''',
             options=["Tôi là hình tròn", "Lỗi AttributeError", "Lỗi TypeError", "Tôi là Tron"], answer=0, verify="stdout",
             explain=r'''`Tron` không viết thêm gì nhưng thừa hưởng toàn bộ phương thức của `Hinh`, kể cả `__init__` và `gioi_thieu`. `self.ten` là chuỗi được truyền vào, không phải tên lớp.'''),
        dict(id="d19-t1-03", topic="oop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
class Vi:
    def __init__(self):
        self.tien = 100

class ViVip(Vi):
    def thuong(self):
        self.tien = self.tien * 2

v = ViVip()
v.thuong()
print(v.tien)
''',
             options=["200", "100", "Lỗi AttributeError", "Lỗi TypeError"], answer=0, verify="stdout",
             explain=r'''`ViVip()` dùng `__init__` thừa hưởng từ `Vi` nên `tien` là 100; phương thức riêng `thuong` của lớp con đọc và sửa chính thuộc tính đó, được 200.'''),
        dict(id="d19-t1-04", topic="oop", type="concept", level=1,
             q="`Taxi` là lớp con của `Xe` và có thêm phương thức `tinh_cuoc`. Phát biểu nào đúng?",
             options=["Đối tượng `Taxi` dùng được mọi phương thức của `Xe` lẫn `tinh_cuoc`; đối tượng `Xe` thì không có `tinh_cuoc`",
                      "Đối tượng `Xe` cũng tự có thêm phương thức `tinh_cuoc`",
                      "`Taxi` phải viết lại mọi phương thức của `Xe` thì mới dùng được",
                      "`Taxi` chỉ thừa hưởng `__init__`, không thừa hưởng phương thức nào khác"],
             answer=0,
             explain=r'''Lớp con thừa hưởng toàn bộ phương thức của lớp cha và thêm hành vi mới của riêng nó. Phần thêm vào lớp con không làm lớp cha thay đổi.'''),
        dict(id="d19-t1-05", topic="oop", type="concept", level=1,
             q="Trong ví dụ của slide, `InterestAccount(Account)` chỉ viết thêm `addInterest`. Lợi ích chính của kế thừa ở đây là gì?",
             options=["Dùng lại `__init__`, `deposit`, `printStatement` của `Account` mà không phải viết lại",
                      "Chương trình chạy nhanh hơn vì có ít lớp hơn",
                      "Mọi đối tượng `Account` cũng tính được tiền lãi",
                      "`InterestAccount` không cần lớp `Account` tồn tại nữa"],
             answer=0,
             explain=r'''Lớp con thừa hưởng toàn bộ phương thức của lớp cha, nên chỉ cần viết phần mới. Việc này không làm lớp cha `Account` có thêm `addInterest`.'''),
        dict(id="d19-t1-06", topic="oop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
class SanPham:
    def __init__(self, ten, gia):
        self.ten = ten
        self.gia = gia

class SanPhamGiamGia(SanPham):
    def gia_moi(self, pt):
        return self.gia - self.gia * pt // 100

s = SanPhamGiamGia("Bút", 20000)
print(s.ten, s.gia_moi(10), s.gia)
''',
             options=["Bút 18000 20000", "Bút 18000 18000", "Bút 2000 20000", "Lỗi AttributeError"], answer=0, verify="stdout",
             explain=r'''`gia_moi` dùng thuộc tính `gia` do `__init__` của lớp cha tạo ra, tính `20000 - 2000 = 18000` rồi **trả về**, không gán lại `self.gia`. Vì vậy `s.gia` vẫn là 20000.'''),
    ]),
    dict(h="Quy tắc tìm phương thức từ dưới lên (bottom-up)", gen=[], ask=[
        dict(id="d19-t2-01", topic="oop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
class A:
    def f(self):
        return "A.f"

class B(A):
    def f(self):
        return "B.f"

class C(B):
    pass

print(C().f(), A().f())
''',
             options=["B.f A.f", "A.f A.f", "B.f B.f", "Lỗi AttributeError"], answer=0, verify="stdout",
             explain=r'''`C` không có `f` nên Python đi lên `B`, tìm thấy ở đó và dừng, không đi tiếp lên `A`. Đối tượng của `A` thì tìm từ chính `A` nên dùng bản của `A`.'''),
        dict(id="d19-t2-02", topic="oop", type="bug", level=1,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
class The:
    def __init__(self, chu, so):
        self.chu = chu
        self.so = so

class TheSinhVien(The):
    pass

t = TheSinhVien("An")
''',
             options=["Lỗi TypeError", "Chạy bình thường, `t.so` là `None`", "Lỗi AttributeError", "Lỗi NameError"],
             answer=0, verify="error:TypeError",
             explain=r'''`TheSinhVien` không có `__init__` nên dùng `__init__` của `The`, hàm này cần đủ hai đối số `chu` và `so`. Thiếu `so` nên báo `TypeError: ... missing 1 required positional argument: 'so'`.'''),
        dict(id="d19-t2-03", topic="oop", type="concept", level=2,
             q="Phương thức `noi` của lớp cha có lệnh `self.ten()`. Gọi `noi` trên một đối tượng của lớp con, Python bắt đầu tìm `ten` từ đâu?",
             options=["Từ lớp của đối tượng (lớp con), rồi mới đi lên lớp cha",
                      "Từ lớp cha, vì lời gọi được viết trong phương thức của lớp cha",
                      "Từ lớp gốc `object`, rồi đi xuống",
                      "Chỉ trong lớp cha, không bao giờ xét lớp con"],
             answer=0,
             explain=r'''Việc tìm luôn bắt đầu từ lớp của **đối tượng** mà `self` trỏ tới, bất kể lời gọi được viết ở đâu. Nếu lớp con có `ten` thì bản của lớp con được dùng.'''),
        dict(id="d19-t2-04", topic="oop", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
class Ve:
    def gia(self):
        return 50

    def tong(self, n):
        return n * self.gia()

class VeTreEm(Ve):
    def gia(self):
        return 30

print(Ve().tong(2), VeTreEm().tong(2))
''',
             options=["100 60", "100 100", "60 60", "Lỗi AttributeError"], answer=0, verify="stdout",
             explain=r'''`VeTreEm` không có `tong` nên dùng bản của `Ve`; nhưng `self.gia()` bên trong được tìm từ lớp của đối tượng (`VeTreEm`), nên dùng giá 30. `100 100` là nghĩ rằng phương thức của lớp cha chỉ gọi được phương thức của lớp cha.'''),
        dict(id="d19-t2-05", topic="oop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
class A:
    def __init__(self):
        self.x = 7

class B(A):
    pass

class C(B):
    pass

print(C().x)
''',
             options=["7", "Lỗi AttributeError", "Lỗi TypeError", "None"], answer=0, verify="stdout",
             explain=r'''`C` và `B` đều không có `__init__`, nên Python đi tiếp lên `A` và dùng `__init__` của `A`. Việc tìm có thể đi lên qua nhiều tầng, cho tới khi gặp phương thức cần tìm.'''),
        dict(id="d19-t2-06", topic="oop", type="concept", level=2,
             q="Về quy tắc tìm phương thức từ dưới lên, phát biểu nào **sai**?",
             options=["Lớp cha không có phương thức thì Python tìm xuống các lớp con của nó",
                      "Việc tìm bắt đầu từ lớp của đối tượng",
                      "Không tìm thấy ở lớp nào thì ném `AttributeError`",
                      "Lớp con không định nghĩa `__init__` thì dùng `__init__` của lớp cha"],
             answer=0,
             explain=r'''Việc tìm chỉ đi **lên**, không bao giờ đi xuống: đối tượng của lớp cha không dùng được phương thức riêng của lớp con. Ba phát biểu còn lại đúng như slide.'''),
    ]),
    dict(h="super().__init__ khi lớp con có thêm thuộc tính", gen=["oop.gen_super_init"], ask=[
        dict(id="d19-t3-01", topic="oop", type="concept", level=1,
             q="Khi nào lớp con cần tự viết `__init__` và gọi `super().__init__(...)`?",
             options=["Khi lớp con có thêm thuộc tính riêng cần khởi tạo",
                      "Mọi lớp con đều bắt buộc phải làm vậy",
                      "Khi lớp con chỉ thêm phương thức mới, không thêm thuộc tính",
                      "Khi lớp cha không có `__init__`"],
             answer=0,
             explain=r'''Có thêm thuộc tính thì lớp con cần `__init__` riêng, và `super().__init__` lo phần trạng thái chung. Lớp con không có thuộc tính mới (như `DepositAccount`) thì không cần viết lại `__init__`.'''),
        dict(id="d19-t3-02", topic="oop", type="bug", level=1,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
class Sach:
    def __init__(self, ten):
        self.ten = ten

class SachDienTu(Sach):
    def __init__(self, ten, mb):
        super().__init__(self, ten)
        self.mb = mb

s = SachDienTu("Toán", 5)
''',
             options=["Lỗi TypeError", "Chạy bình thường", "Lỗi AttributeError", "Lỗi NameError"], answer=0, verify="error:TypeError",
             explain=r'''`super()` đã gắn với đối tượng hiện tại, nên truyền thêm `self` làm `__init__` của `Sach` nhận 3 đối số (kể cả `self` tự động) trong khi chỉ khai báo 2: `TypeError`. Viết đúng là `super().__init__(ten)`.'''),
        dict(id="d19-t3-03", topic="oop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
class Sach:
    def __init__(self, ten):
        self.ten = ten
        self.dang_muon = False

class SachDienTu(Sach):
    def __init__(self, ten, mb):
        super().__init__(ten)
        self.mb = mb

s = SachDienTu("Toán", 5)
print(s.ten, s.dang_muon, s.mb)
''',
             options=["Toán False 5", "Lỗi AttributeError", "Toán None 5", "None False 5"], answer=0, verify="stdout",
             explain=r'''`super().__init__(ten)` chạy `__init__` của `Sach`, tạo `ten` và `dang_muon`; sau đó lớp con gán thêm `mb`. Đối tượng có đủ cả phần chung lẫn phần riêng.'''),
        dict(id="d19-t3-04", topic="oop", type="bug", level=2,
             q="Lớp con quên gọi `super().__init__`. Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
class Sach:
    def __init__(self, ten):
        self.ten = ten

class SachDienTu(Sach):
    def __init__(self, ten, mb):
        self.mb = mb

s = SachDienTu("Toán", 5)
print(s.mb)
print(s.ten)
''',
             options=["In ra 5 rồi báo Lỗi AttributeError", "In ra 5 rồi in Toán",
                      "Lỗi TypeError ngay khi tạo `s`", "Lỗi AttributeError ngay khi tạo `s`, không in gì"],
             answer=0, verify="error:AttributeError",
             explain=r'''Tạo đối tượng vẫn chạy được vì `__init__` của lớp con nhận đủ đối số, và `s.mb` tồn tại. Nhưng `__init__` của `Sach` không tự chạy khi lớp con có `__init__` riêng, nên `s.ten` chưa từng được tạo: `AttributeError` ở lệnh in thứ hai.'''),
        dict(id="d19-t3-05", topic="oop", type="concept", level=1,
             q="Lớp con có `__init__` riêng. Khi tạo đối tượng của lớp con, `__init__` của lớp cha có tự chạy không?",
             options=["Không; phải gọi `super().__init__(...)` thì phần khởi tạo của lớp cha mới chạy",
                      "Có, nó luôn tự chạy trước `__init__` của lớp con",
                      "Có, nó luôn tự chạy sau `__init__` của lớp con",
                      "Chỉ tự chạy khi lớp con không có thuộc tính mới"],
             answer=0,
             explain=r'''Theo quy tắc bottom-up, Python tìm thấy `__init__` ở lớp con trước nên chỉ chạy bản đó. Muốn phần chung (như `_owner`, `_balance`) được tạo thì lớp con phải tự gọi `super().__init__(...)`.'''),
        dict(id="d19-t3-06", topic="oop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
class HinhChuNhat:
    def __init__(self, rong, cao):
        self.rong = rong
        self.cao = cao

class HinhVuong(HinhChuNhat):
    def __init__(self, canh):
        super().__init__(canh, canh)

v = HinhVuong(4)
print(v.rong * v.cao)
''',
             options=["16", "Lỗi TypeError", "8", "Lỗi AttributeError"], answer=0, verify="stdout",
             explain=r'''`__init__` của lớp con có thể nhận tham số khác lớp cha; ở đây nó truyền `canh` cho cả `rong` lẫn `cao`. Kết quả là 4 × 4 = 16, không có lỗi vì `super().__init__` nhận đủ hai đối số.'''),
    ]),
    dict(h="Ghi đè (overriding) và super().method()", gen=["oop.gen_ghi_de"], ask=[
        dict(id="d19-t4-01", topic="oop", type="concept", level=1,
             q="Lớp con ghi đè `mo_ta()` nhưng vẫn muốn chạy phần việc của bản ở lớp cha. Nên viết gì trong bản ghi đè?",
             options=["Gọi `super().mo_ta()` rồi thêm phần riêng",
                      "Gọi `self.mo_ta()` rồi thêm phần riêng",
                      "Gọi `mo_ta()` (không có tiền tố) rồi thêm phần riêng",
                      "Không làm được, vì ghi đè đã xóa hẳn bản của lớp cha"],
             answer=0,
             explain=r'''`super().mo_ta()` gọi bản của lớp cha mà không phải chép lại code. `self.mo_ta()` lại tìm từ lớp con, tức gọi chính bản ghi đè, nên đệ quy không dừng.'''),
        dict(id="d19-t4-02", topic="oop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
class Chim:
    def bay(self):
        return "bay cao"

class CanhCut(Chim):
    def bay(self):
        return "không bay được"

for c in [Chim(), CanhCut()]:
    print(c.bay())
''',
             options=["bay cao\nkhông bay được", "bay cao\nbay cao", "không bay được\nkhông bay được", "Lỗi TypeError"],
             answer=0, verify="stdout",
             explain=r'''`CanhCut` ghi đè `bay`, nên với đối tượng `CanhCut` Python tìm thấy bản của lớp con trước. Đối tượng `Chim` vẫn dùng bản của lớp cha; ghi đè không làm lớp cha thay đổi.'''),
        dict(id="d19-t4-03", topic="oop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
class Ve:
    def in_ve(self):
        print("Vé xem phim")

class VeVip(Ve):
    def in_ve(self):
        print("*** VIP ***")
        super().in_ve()

VeVip().in_ve()
''',
             options=["*** VIP ***\nVé xem phim", "Vé xem phim\n*** VIP ***", "*** VIP ***", "Vé xem phim"],
             answer=0, verify="stdout",
             explain=r'''Bản ghi đè in dòng riêng trước, rồi mới gọi `super().in_ve()` để in phần của lớp cha. Thứ tự in theo đúng thứ tự các lệnh; phần của lớp cha không tự động chạy trước.'''),
        dict(id="d19-t4-04", topic="oop", type="bug", level=3,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
class Ve:
    def gia(self):
        return 50

class VeVip(Ve):
    def gia(self):
        return self.gia() + 20

print(VeVip().gia())
''',
             options=["Lỗi RecursionError", "In ra 70", "In ra 50", "In ra 20"], answer=0, verify="error:RecursionError",
             explain=r'''Trong bản ghi đè, `self.gia()` lại được tìm từ lớp `VeVip`, nên phương thức gọi chính nó mãi tới khi Python báo `RecursionError`. Muốn lấy giá của lớp cha phải viết `super().gia() + 20`.'''),
        dict(id="d19-t4-05", topic="oop", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
class The:
    def mo_ta(self):
        return "Thẻ"

class TheVang(The):
    def mo_ta(self):
        return super().mo_ta() + " vàng"

class TheKimCuong(TheVang):
    def mo_ta(self):
        return super().mo_ta() + " kim cương"

print(TheKimCuong().mo_ta())
''',
             options=["Thẻ vàng kim cương", "Thẻ kim cương", "Thẻ vàng", "kim cương"], answer=0, verify="stdout",
             explain=r'''`super()` trong `TheKimCuong` chỉ tới lớp cha trực tiếp `TheVang`, mà bản của `TheVang` lại gọi `super()` tới `The`. Chuỗi được ghép dần: `Thẻ` → `Thẻ vàng` → `Thẻ vàng kim cương`.'''),
        dict(id="d19-t4-06", topic="oop", type="concept", level=1,
             q="Lớp con định nghĩa lại một phương thức đã có ở lớp cha. Vì sao khi gọi trên đối tượng lớp con, bản của lớp con được dùng?",
             options=["Vì việc tìm bắt đầu ở lớp của đối tượng và dừng ngay khi tìm thấy",
                      "Vì phương thức được định nghĩa sau trong tệp luôn được ưu tiên",
                      "Vì Python xóa phương thức cùng tên ở lớp cha",
                      "Vì Python chạy cả hai bản, bản của lớp con chạy sau cùng"],
             answer=0,
             explain=r'''Theo quy tắc bottom-up, Python thấy phương thức ở lớp con trước nên không đi lên lớp cha nữa. Bản của lớp cha vẫn còn nguyên và vẫn gọi được qua `super()`.'''),
    ]),
    dict(h="Lớp gốc object, isinstance và type", gen=["oop.gen_isinstance"], ask=[
        dict(id="d19-t5-01", topic="oop", type="concept", level=1,
             q="Lớp `C` không định nghĩa `__str__`, nhưng `print(C())` vẫn chạy được. Vì sao?",
             options=["Vì mọi lớp đều kế thừa từ `object`, lớp này có sẵn bản `__str__` mặc định",
                      "Vì `print` không cần đến `__str__`",
                      "Vì Python tự sinh `__str__` in ra các thuộc tính của đối tượng",
                      "Không chạy được, `print` sẽ báo `AttributeError`"],
             answer=0,
             explain=r'''Không thấy `__str__` ở `C` thì Python đi lên `object` và dùng bản mặc định, cho ra dạng `<__main__.C object at 0x...>`. Bản mặc định chỉ có tên lớp và địa chỉ, không liệt kê thuộc tính.'''),
        dict(id="d19-t5-02", topic="oop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
class ThietBi:
    pass

class DienThoai(ThietBi):
    pass

t = ThietBi()
print(isinstance(t, DienThoai), isinstance(t, ThietBi))
''',
             options=["False True", "True True", "False False", "True False"], answer=0, verify="stdout",
             explain=r'''`t` được tạo từ lớp cha `ThietBi`, nên nó không phải instance của lớp con `DienThoai`. `isinstance` chấp nhận lớp con của lớp được hỏi, chứ không chấp nhận theo chiều ngược lại.'''),
        dict(id="d19-t5-03", topic="oop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
class ThietBi:
    pass

class DienThoai(ThietBi):
    pass

x = DienThoai()
print(type(x) == DienThoai, type(x) == ThietBi, type(x) == object)
''',
             options=["True False False", "True True True", "True True False", "False False True"], answer=0, verify="stdout",
             explain=r'''`type(x)` trả về đúng lớp trực tiếp `DienThoai` và không leo lên lớp cha, nên so với `ThietBi` hay `object` đều `False`. Muốn chấp nhận cả lớp cha thì dùng `isinstance`.'''),
        dict(id="d19-t5-04", topic="oop", type="concept", level=1,
             q="Hàm `in_sao_ke(tk)` phải nhận cả đối tượng `Account` lẫn đối tượng của mọi lớp con của `Account`. Nên kiểm tra kiểu bằng biểu thức nào?",
             options=["isinstance(tk, Account)", "type(tk) == Account", "tk == Account", "tk is Account"], answer=0,
             explain=r'''`isinstance` đúng với `Account` và mọi lớp con của nó. `type(tk) == Account` sai với đối tượng lớp con, vì `type` chỉ cho lớp trực tiếp.'''),
        dict(id="d19-t5-05", topic="oop", type="concept", level=1,
             q="Khi ta viết `__str__` trong lớp của mình, theo slide đó thực chất là gì?",
             options=["Ghi đè phương thức `__str__` có sẵn của lớp `object`",
                      "Thêm một phương thức hoàn toàn mới mà `object` không có",
                      "Thừa hưởng `__str__` từ lớp con",
                      "Tự động gọi `super().__str__()`"],
             answer=0,
             explain=r'''`object` đã có bản `__str__` mặc định; định nghĩa lại nó trong lớp của mình là ghi đè. Nhờ quy tắc bottom-up, bản của ta được tìm thấy trước bản của `object`.'''),
        dict(id="d19-t5-06", topic="oop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
print(isinstance(5, object), isinstance("hi", object), type(5) == object)
''',
             options=["True True False", "False False False", "True True True", "False True False"], answer=0, verify="stdout",
             explain=r'''Mọi lớp, kể cả `int` và `str`, đều kế thừa từ `object`, nên `isinstance` cho `True`. Nhưng `type(5)` là lớp trực tiếp `int`, không phải `object`.'''),
    ]),
    dict(h="is, == và __eq__", gen=["oop.gen_bang_nhau"], ask=[
        dict(id="d19-t6-01", topic="oop", type="concept", level=1,
             q="Bản `__eq__` mặc định mà mọi lớp thừa hưởng từ `object` làm gì?",
             options=["`return self is other`: chỉ đúng khi là cùng một đối tượng",
                      "So sánh lần lượt từng thuộc tính của hai đối tượng",
                      "Luôn trả về `False`",
                      "So sánh hai chuỗi do `__str__` trả về"],
             answer=0,
             explain=r'''Vì vậy với lớp tự định nghĩa chưa ghi đè `__eq__`, `==` cho kết quả giống hệt `is`. Muốn so sánh theo nội dung phải tự viết `__eq__`.'''),
        dict(id="d19-t6-02", topic="oop", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
class SanPham:
    def __init__(self, ma, gia):
        self.ma = ma
        self.gia = gia

    def __eq__(self, other):
        return self.ma == other.ma

a = SanPham("P1", 5000)
b = SanPham("P1", 7000)
print(a == b, a is b)
''',
             options=["True False", "False False", "True True", "False True"], answer=0, verify="stdout",
             explain=r'''`a == b` được dịch thành `a.__eq__(b)`, chỉ so mã nên cho `True` dù giá khác nhau. `is` vẫn `False` vì `a` và `b` là hai đối tượng riêng.'''),
        dict(id="d19-t6-03", topic="oop", type="concept", level=1,
             q="Muốn hai đối tượng `Diem` có cùng tọa độ được coi là bằng nhau (`==` cho `True`), cần làm gì?",
             options=["Ghi đè `__eq__` trong lớp `Diem` để so sánh tọa độ",
                      "Dùng `is` thay cho `==`",
                      "Ghi đè `__str__` để hai điểm in ra giống nhau",
                      "Không cần làm gì, `==` đã so sánh các thuộc tính"],
             answer=0,
             explain=r'''`==` gọi `__eq__`, mà bản mặc định chỉ kiểm tra có cùng một đối tượng không. `__str__` chỉ ảnh hưởng cách in, không ảnh hưởng phép so sánh.'''),
        dict(id="d19-t6-04", topic="oop", type="bug", level=3,
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
class Diem:
    def __init__(self, x):
        self.x = x

    def __eq__(self, other):
        return self.x == other.x

print(Diem(1) == 1)
''',
             options=["Lỗi AttributeError", "In ra False", "In ra True", "Lỗi TypeError"], answer=0, verify="error:AttributeError",
             explain=r'''`Diem(1) == 1` gọi `__eq__` với `other = 1`, mà số nguyên không có thuộc tính `x`: `AttributeError`. Đó là lý do `__eq__` của slide kiểm tra `type(other) == Point3` trước, nhờ `and` dừng sớm.'''),
        dict(id="d19-t6-05", topic="oop", type="concept", level=2,
             q="Phát biểu nào về `is` và `==` là **sai**?",
             options=["Với lớp tự định nghĩa chưa có `__eq__`, `==` so sánh nội dung các thuộc tính",
                      "Với lớp chưa có `__eq__`, nếu `a is b` đúng thì `a == b` cũng đúng",
                      "Kiểu `list` đã ghi đè `==` để so sánh theo giá trị",
                      "Ghi đè `__eq__` không làm thay đổi kết quả của `is`"],
             answer=0,
             explain=r'''Chưa ghi đè `__eq__` thì `==` dùng bản của `object`, tức giống hệt `is`, không nhìn vào thuộc tính. Còn `is` luôn chỉ hỏi "có phải cùng một đối tượng không", không phụ thuộc `__eq__`.'''),
        dict(id="d19-t6-06", topic="oop", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
class The:
    def __init__(self, so):
        self.so = so

    def __eq__(self, other):
        return type(other) == The and self.so == other.so

t = The(5)
u = The(5)
u.so = 6
print(t == u, t == The(5), t is t)
''',
             options=["False True True", "True True True", "False False True", "True True False"], answer=0, verify="stdout",
             explain=r'''`__eq__` so sánh giá trị **hiện tại** của `so`: `u.so` đã đổi thành 6 nên `t == u` là `False`, còn `t == The(5)` là `True`. `t is t` luôn `True` vì là cùng một đối tượng.'''),
    ]),
]
