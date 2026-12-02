SECTIONS = [
    dict(h="Dictionary là gì? Tạo và truy cập", gen=[], ask=[
        dict(id="d10-t1-01", topic="dict", type="concept", level=1,
             q="Phát biểu nào **đúng** về key của dictionary?",
             options=["Mỗi key là duy nhất và phải là kiểu hashable (bất biến) như `str`, `int`, `tuple`",
                      "Key có thể là bất kỳ kiểu nào, kể cả `list`",
                      "Value phải duy nhất, còn key thì được trùng nhau",
                      "Key bắt buộc phải là chuỗi"],
             answer=0,
             explain=r'''Key dùng để tra cứu nên phải duy nhất và hashable; `str`, `int`, `tuple` đều được. Chính **value** mới là phần được trùng và được mang kiểu bất kỳ.'''),
        dict(id="d10-t1-02", topic="dict", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
gia = {"táo": 12, "cam": 9, "lê": 15}
print(gia["cam"], len(gia))
''',
             options=["9 3", "9 6", "cam 3", "12 3"], answer=0, verify="stdout",
             explain=r'''`gia["cam"]` tra theo key `"cam"` và trả về value `9`. `len` đếm số **cặp** key: value (3), không đếm riêng key và value thành 6.'''),
        dict(id="d10-t1-03", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
phong = {101: "An", 102: "Bình"}
print(phong["101"])
''',
             options=["Lỗi KeyError", "An", "Lỗi TypeError", "None"], answer=0, verify="error:KeyError",
             explain=r'''Key trong dict là số nguyên `101`, còn `"101"` là chuỗi: hai key khác nhau, nên tra `"101"` gây `KeyError`. Truy cập bằng `[ ]` không bao giờ tự trả về `None`.'''),
        dict(id="d10-t1-04", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
toa_do = {(0, 0): "gốc", (1, 2): "A"}
print(toa_do[(1, 2)], len(toa_do))
''',
             options=["A 2", "Lỗi TypeError", "A 4", "gốc 2"], answer=0, verify="stdout",
             explain=r'''Tuple là bất biến nên hashable, dùng làm key được (chỉ `list` mới gây `TypeError`). Dict có 2 cặp; `len` không đếm các số bên trong tuple.'''),
        dict(id="d10-t1-05", topic="dict", type="concept", level=1,
             q='Cho `sv = {"ten": "An", "tuoi": 19}`. Phát biểu nào **sai**?',
             options=["`len(sv)` bằng 4 vì dict chứa 4 giá trị",
                      '`"ten"` là một key, `"An"` là value của key đó',
                      '`sv["tuoi"]` cho giá trị `19`',
                      "Các value trong một dict được phép khác kiểu nhau"],
             answer=0,
             explain=r'''Dict có 2 cặp key: value nên `len(sv)` là 2. Value có thể là chuỗi, số hay kiểu bất kỳ, không cần cùng kiểu.'''),
        dict(id="d10-t1-06", topic="dict", type="concept", level=2,
             q="Dòng nào tạo dictionary **hợp lệ** (không gây lỗi)?",
             options=['`d = {"mon": ["Toán", "Lý"]}`',
                      '`d = {["Toán", "Lý"]: "mon"}`',
                      '`d = {{"a": 1}: "b"}`',
                      '`d = {[1]: [1]}`'],
             answer=0,
             check=r'''
hop_le = []
for tao in ['{"mon": ["Toán", "Lý"]}', '{["Toán", "Lý"]: "mon"}', '{{"a": 1}: "b"}', '{[1]: [1]}']:
    try:
        eval(tao)
        hop_le.append(tao)
    except TypeError:
        pass
print("`d = " + hop_le[0] + "`" if len(hop_le) == 1 else "sai")
''',
             explain=r'''Chỉ **key** mới phải hashable; value là list hoàn toàn hợp lệ. List và dict đều thay đổi được nên dùng làm key sẽ gây `TypeError`.'''),
    ]),
    dict(h="Thêm, cập nhật, xoá và tra cứu an toàn",
         gen=["dict.gen_get_mac_dinh", "dict.gen_in_key_value", "dict.gen_cap_nhat"], ask=[
        dict(id="d10-t2-01", topic="dict", type="concept", level=1,
             q="Lệnh `d[k] = v` làm gì khi key `k` **đã có** trong `d`?",
             options=["Ghi đè value cũ bằng `v`; số cặp trong `d` không đổi",
                      "Thêm một cặp thứ hai cũng có key `k`",
                      "Gây `KeyError` vì key đã tồn tại",
                      "Bỏ qua lệnh, giữ nguyên value cũ"],
             answer=0,
             explain=r'''Key là duy nhất, nên gán vào key đã có là **cập nhật**; chỉ key chưa có mới tạo cặp mới. Không có lỗi nào xảy ra.'''),
        dict(id="d10-t2-02", topic="dict", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"x": 5, "y": 8}
v = d.pop("x")
print(v, d)
''',
             options=["5 {'y': 8}", "x {'y': 8}", "5 {'x': 5, 'y': 8}", "None {'y': 8}"], answer=0, verify="stdout",
             explain=r'''`pop("x")` xoá key `"x"` khỏi dict và trả về **value** của nó (`5`), không trả về key. Sau đó `d` chỉ còn cặp `'y': 8`.'''),
        dict(id="d10-t2-03", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"a": 1}
print(d.pop("b"))
''',
             options=["Lỗi KeyError", "None", "1", "Lỗi IndexError"], answer=0, verify="error:KeyError",
             explain=r'''Không truyền giá trị mặc định thì `pop` với key không có sẽ gây `KeyError`. Chỉ `d.pop("b", None)` mới trả về `None` một cách an toàn.'''),
        dict(id="d10-t2-04", topic="dict", type="concept", level=1,
             q='Muốn đọc điểm của `"Chi"` trong dict `diem`; nếu chưa có thì lấy `0` và không được gây lỗi. Viết thế nào?',
             options=['`diem.get("Chi", 0)`',
                      '`diem["Chi", 0]`',
                      '`diem.get(0, "Chi")`',
                      '`diem["Chi"]`'],
             answer=0,
             explain=r'''`get(key, mặc_định)`: tham số đầu là key cần tra, tham số thứ hai là giá trị trả về khi không có key. `diem["Chi"]` gây `KeyError` nếu chưa có `"Chi"`.'''),
        dict(id="d10-t2-05", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
kho = {"bút": 4, "vở": 7}
kho.update({"bút": 10, "tẩy": 2})
print(kho)
''',
             options=["{'bút': 10, 'vở': 7, 'tẩy': 2}",
                      "{'bút': 4, 'vở': 7, 'tẩy': 2}",
                      "{'vở': 7, 'bút': 10, 'tẩy': 2}",
                      "{'bút': 4, 'vở': 7, 'bút': 10, 'tẩy': 2}"], answer=0, verify="stdout",
             explain=r'''`update` cập nhật key đã có (`"bút"` thành 10) và thêm key mới (`"tẩy"`). Key `"bút"` vẫn giữ vị trí chèn ban đầu, không bị chuyển xuống cuối.'''),
        dict(id="d10-t2-06", topic="dict", type="bug", level=2,
             q="Đoạn code muốn kiểm tra có bạn nào được 10 điểm không, nhưng luôn in `Không ai được 10`. Lỗi ở đâu?",
             code=r'''
diem = {"An": 8, "Bình": 10}
if 10 in diem:
    print("Có người được 10")
else:
    print("Không ai được 10")
''',
             options=["`10 in diem` chỉ kiểm tra **key**, mà `10` là value",
                      "Phải viết `diem[10]` thay cho `10 in diem`",
                      "Toán tử `in` không dùng được với dict",
                      "Phải dùng `diem.get(10)` để kiểm tra value"],
             answer=0,
             explain=r'''Với dict, `in` chỉ tìm trong các key (`"An"`, `"Bình"`). `diem[10]` hay `diem.get(10)` cũng là tra theo key `10`, nên không giải quyết được.'''),
    ]),
    dict(h="Lặp qua dictionary", gen=[], ask=[
        dict(id="d10-t3-01", topic="dict", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
gia = {"phở": 40, "bún": 35}
for mon in gia:
    print(gia[mon], end=" ")
''',
             options=["40 35", "phở bún", "('phở', 40) ('bún', 35)", "Lỗi KeyError"], answer=0, verify="stdout",
             explain=r'''Biến vòng lặp `mon` nhận lần lượt các **key**, rồi `gia[mon]` tra ra value tương ứng. Vì `mon` luôn là key có thật nên không có `KeyError`.'''),
        dict(id="d10-t3-02", topic="dict", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"a": 3, "b": 1}
for k, v in d.items():
    print(k * v)
''',
             options=["aaa\nb", "3\n1", "a3\nb1", "a\nbbb"], answer=0, verify="stdout",
             explain=r'''`items()` cho từng cặp `(key, value)`: `k` là chuỗi, `v` là số, nên `k * v` lặp chuỗi `v` lần. Cặp đầu là `'a': 3` nên dòng đầu là `aaa`.'''),
        dict(id="d10-t3-03", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {1: "một", 0: "không"}
print(d[0])
''',
             options=["không", "một", "Lỗi KeyError", "Lỗi IndexError"], answer=0, verify="stdout",
             explain=r'''Dict không có chỉ số: `d[0]` là tìm **key** `0`, và key này có thật nên kết quả là `"không"`. Chọn `một` là nhầm `d[0]` thành "phần tử đầu tiên".'''),
        dict(id="d10-t3-04", topic="dict", type="concept", level=1,
             q="Trong vòng lặp `for x in d:` với `d` là dict, biến `x` lần lượt nhận gì?",
             options=["Các key, theo thứ tự chèn",
                      "Các value",
                      "Các cặp `(key, value)`",
                      "Các key, sắp xếp theo bảng chữ cái"],
             answer=0,
             explain=r'''Lặp trực tiếp trên dict là lặp qua key, theo đúng thứ tự các key được thêm vào (Python ≥ 3.7). Muốn cả cặp thì phải viết `d.items()`.'''),
        dict(id="d10-t3-05", topic="dict", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
d = {"b": 1, "c": 2, "a": 3}
print(list(d.keys())[0], max(d))
''',
             options=["b c", "b 3", "a c", "b a"], answer=0, verify="stdout",
             explain=r'''Key đầu theo thứ tự chèn là `b`. `max(d)` lặp qua **key** nên so sánh các chữ cái và ra `c`; muốn value lớn nhất phải viết `max(d.values())`.'''),
        dict(id="d10-t3-06", topic="dict", type="concept", level=2,
             q="Phát biểu nào **sai** về thứ tự và cách truy cập các cặp trong dictionary?",
             options=["Lấy được 2 cặp đầu tiên bằng slicing `d[:2]`",
                      "Từ Python 3.7, dict giữ thứ tự chèn",
                      "`d[0]` nghĩa là tìm key `0`",
                      "`list(d.keys())` cho một list các key"],
             answer=0,
             explain=r'''Dict không phải sequence nên không có slicing; `d[:2]` gây lỗi. Dict giữ thứ tự chèn nhưng vẫn chỉ truy cập theo key.'''),
    ]),
    dict(h="Dict làm bộ tích luỹ: đếm tần suất", gen=["dict.gen_dem_tan_suat"], ask=[
        dict(id="d10-t4-01", topic="dict", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
dem = {}
for tu in "xanh do xanh".split():
    dem[tu] = dem.get(tu, 0) + 1
print(dem)
''',
             options=["{'xanh': 2, 'do': 1}", "{'do': 1, 'xanh': 2}", "{'xanh': 1, 'do': 1}", "Lỗi KeyError"], answer=0, verify="stdout",
             explain=r'''`split()` cho list từ `['xanh', 'do', 'xanh']`; lần đầu gặp một từ thì `get` trả về 0, các lần sau cộng tiếp. Dict giữ thứ tự gặp lần đầu, không tự sắp xếp.'''),
        dict(id="d10-t4-02", topic="dict", type="concept", level=1,
             q="Vì sao `count[ch] += 1` gây `KeyError` ở lần **đầu tiên** gặp `ch`?",
             options=["Vì phải đọc `count[ch]` để cộng thêm, mà key `ch` chưa có trong dict",
                      "Vì `+=` không dùng được với value của dict",
                      "Vì key của dict phải là số nguyên",
                      "Vì dict rỗng `{}` không thêm được key mới"],
             answer=0,
             explain=r'''`count[ch] += 1` nghĩa là `count[ch] = count[ch] + 1`, phải đọc value cũ trước. `get(ch, 0)` thay value còn thiếu bằng 0 nên không lỗi.'''),
        dict(id="d10-t4-03", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
don = [("bút", 2), ("vở", 3), ("bút", 5)]
tong = {}
for ten, sl in don:
    tong[ten] = tong.get(ten, 0) + sl
print(tong)
''',
             options=["{'bút': 7, 'vở': 3}", "{'bút': 5, 'vở': 3}", "{'bút': 2, 'vở': 1}", "{'bút': 2, 'vở': 3}"], answer=0, verify="stdout",
             explain=r'''Đây là mẫu "tổng theo nhóm": mỗi lần gặp `"bút"` thì cộng thêm số lượng, `2 + 5 = 7`. `{'bút': 5, ...}` là kết quả nếu gán `tong[ten] = sl` (ghi đè thay vì cộng dồn).'''),
        dict(id="d10-t4-04", topic="dict", type="output", level=2,
             q="Đoạn code muốn đếm tần suất từng ký tự. Nó in ra gì?",
             code=r'''
for ch in "aab":
    dem = {}
    dem[ch] = dem.get(ch, 0) + 1
print(dem)
''',
             options=["{'b': 1}", "{'a': 2, 'b': 1}", "{'a': 1, 'b': 1}", "Lỗi KeyError"], answer=0, verify="stdout",
             explain=r'''`dem = {}` nằm **trong** vòng lặp nên mỗi lượt bộ đếm bị tạo lại từ đầu; cuối cùng chỉ còn ký tự cuối. Bộ tích luỹ phải khởi tạo một lần trước vòng lặp.'''),
        dict(id="d10-t4-05", topic="dict", type="concept", level=1,
             q="Bài nào phù hợp nhất với mẫu **dict làm bộ tích luỹ**?",
             options=["Đếm mỗi loại trái cây xuất hiện bao nhiêu lần trong danh sách đơn hàng",
                      "Tính tổng tất cả các số trong một list",
                      "Đảo ngược thứ tự một chuỗi",
                      "Kiểm tra một số có phải số nguyên tố không"],
             answer=0,
             explain=r'''Dấu hiệu là "đếm theo", "tổng theo", "nhóm theo": cần một ngăn đếm cho mỗi loại, tức mỗi loại là một key. Tính tổng cả list chỉ cần một biến tích luỹ.'''),
        dict(id="d10-t4-06", topic="dict", type="output", level=3,
             q="Chú ý giá trị mặc định của `get`. Đoạn code sau in ra gì?",
             code=r'''
dem = {}
for x in [3, 1, 3, 3]:
    dem[x] = dem.get(x, 1) + 1
print(dem[3], dem[1])
''',
             options=["4 2", "3 1", "4 1", "3 2"], answer=0, verify="stdout",
             explain=r'''Lần đầu gặp một số, `get(x, 1)` trả về 1 nên ngăn đếm bắt đầu từ 2 thay vì 1; mọi kết quả vì vậy dư 1. `3 1` là đáp số đúng của bài đếm, nhưng chỉ khi mặc định là 0.'''),
    ]),
    dict(h="Dict lồng nhau và list các dict", gen=[], ask=[
        dict(id="d10-t5-01", topic="dict", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
sv = {"ten": "Chi", "diem": [7, 9, 8]}
print(sv["diem"][1], len(sv["diem"]))
''',
             options=["9 3", "7 3", "9 2", "[7, 9, 8] 3"], answer=0, verify="stdout",
             explain=r'''`sv["diem"]` là list `[7, 9, 8]`; thêm `[1]` đi sâu một tầng, lấy phần tử chỉ số 1 là `9`. `len(sv["diem"])` đếm phần tử của list (3), không phải số key của `sv` (2).'''),
        dict(id="d10-t5-02", topic="dict", type="output", level=1,
             q="Đoạn code sau in ra gì?",
             code=r'''
lop = [{"ten": "An", "tuoi": 19}, {"ten": "Bình", "tuoi": 20}]
print(lop[0]["tuoi"] + lop[1]["tuoi"], len(lop))
''',
             options=["39 2", "39 4", "19 2", "Lỗi KeyError"], answer=0, verify="stdout",
             explain=r'''`lop` là list các dict: `lop[0]` là bản ghi của An, `["tuoi"]` lấy `19`; tương tự `lop[1]["tuoi"]` là `20`. `len(lop)` đếm số bản ghi (2), không đếm tổng số key.'''),
        dict(id="d10-t5-03", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
lop = [{"ma": "S1", "diem": 8}, {"ma": "S2", "diem": 6}]
print(lop["diem"][0])
''',
             options=["Lỗi TypeError", "8", "Lỗi KeyError", "[8, 6]"], answer=0, verify="error:TypeError",
             explain=r'''Tầng ngoài là **list** nên phải dùng chỉ số trước: `lop[0]["diem"]`. Dùng chuỗi làm chỉ số của list gây `TypeError` (không phải `KeyError`, vì list không có key).'''),
        dict(id="d10-t5-04", topic="dict", type="concept", level=1,
             q='Cho `cty = {"IT": {"truong_phong": "Lan", "nv": ["Hà", "Minh"]}}`. Biểu thức nào cho ra `"Minh"`?',
             options=['`cty["IT"]["nv"][1]`',
                      '`cty["nv"]["IT"][1]`',
                      '`cty["IT"]["nv"][2]`',
                      '`cty[0]["nv"][1]`'],
             answer=0,
             check=r'''
cty = {"IT": {"truong_phong": "Lan", "nv": ["Hà", "Minh"]}}
print('`cty["IT"]["nv"][1]`' if cty["IT"]["nv"][1] == "Minh" else "sai")
''',
             explain=r'''Đọc từ ngoài vào trong: key `"IT"` của dict ngoài, rồi key `"nv"` của dict trong, rồi chỉ số `1` của list. Dict ngoài không có key `0` hay `"nv"`.'''),
        dict(id="d10-t5-05", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
kho = {"A1": {"ten": "bút", "sl": 5}, "B2": {"ten": "vở", "sl": 0}}
for ma, info in kho.items():
    if info["sl"] == 0:
        print(ma, info["ten"])
''',
             options=["B2 vở", "A1 bút", "B2 0", "(không in gì)"], answer=0, verify="stdout",
             explain=r'''Mỗi vòng, `ma` là key ngoài và `info` là dict bên trong. Chỉ mặt hàng `B2` có `sl` bằng 0, nên in mã `B2` và tên `vở`.'''),
        dict(id="d10-t5-06", topic="dict", type="output", level=3,
             q="Đoạn code sau in ra gì?",
             code=r'''
lop = [{"ten": "An", "diem": 7}, {"ten": "Bình", "diem": 9}]
for sv in lop:
    sv["diem"] += 1
print(lop[0]["diem"], lop[1]["diem"])
''',
             options=["8 10", "7 9", "8 9", "Lỗi KeyError"], answer=0, verify="stdout",
             explain=r'''Biến vòng lặp `sv` trỏ tới **chính** từng dict trong list, và `sv["diem"] += 1` sửa bên trong dict đó, nên `lop` thấy thay đổi. `7 9` là nhầm với trường hợp gán lại cả biến `sv = ...`.'''),
    ]),
    dict(h="List hay dictionary?", gen=[], ask=[
        dict(id="d10-t6-01", topic="dict", type="concept", level=1,
             q="Cần lưu nhiệt độ đo được mỗi giờ trong ngày theo đúng thứ tự; nhiều giờ có thể cùng nhiệt độ. Cấu trúc nào phù hợp?",
             options=["List các nhiệt độ theo thứ tự giờ đo",
                      "Dict với key là nhiệt độ, value là giờ đo",
                      "Dict rỗng rồi thêm mỗi nhiệt độ làm một key",
                      "Một biến số thực, ghi đè sau mỗi giờ"],
             answer=0,
             explain=r'''Đây là dãy dữ liệu có thứ tự và cho phép trùng, đúng việc của list. Lấy nhiệt độ làm key thì các giờ trùng nhiệt độ sẽ ghi đè nhau, vì key phải duy nhất.'''),
        dict(id="d10-t6-02", topic="dict", type="concept", level=1,
             q="Cần tra nhanh **số tín chỉ** khi biết **mã môn học** (ví dụ `INT1008` → 3). Cấu trúc nào phù hợp nhất?",
             options=["Dict với key là mã môn, value là số tín chỉ",
                      "List các số tín chỉ theo thứ tự nhập",
                      "List các mã môn học",
                      "Dict với key là số tín chỉ, value là mã môn"],
             answer=0,
             explain=r'''Tra cứu theo từ khoá (mã môn) là đúng việc của dict. Lấy số tín chỉ làm key thì nhiều môn cùng 3 tín chỉ sẽ ghi đè nhau và không tra theo mã được.'''),
        dict(id="d10-t6-03", topic="dict", type="concept", level=2,
             q="Phát biểu nào **sai** khi so sánh list và dictionary?",
             options=["Dict không thay đổi được sau khi tạo, còn list thì được",
                      "List truy cập bằng chỉ số, dict truy cập bằng key",
                      "List cho phép phần tử trùng; key của dict phải duy nhất",
                      "Các value trong một dict được phép trùng nhau"],
             answer=0,
             explain=r'''Theo bảng so sánh, cả list lẫn dict đều mutable: dict thêm, sửa, xoá cặp được. Chỉ key mới phải duy nhất, value thì trùng thoải mái.'''),
        dict(id="d10-t6-04", topic="dict", type="output", level=2,
             q="Đoạn code chuyển hai list song song thành bảng tra cứu. Nó in ra gì?",
             code=r'''
ten = ["An", "Bình", "Chi"]
diem = [8, 6, 9]
d = {}
for i in range(len(ten)):
    d[ten[i]] = diem[i]
print(d["Chi"], len(d))
''',
             options=["9 3", "2 3", "9 6", "Lỗi KeyError"], answer=0, verify="stdout",
             explain=r'''Mỗi vòng gán `d[tên] = điểm`, nên `d` là `{'An': 8, 'Bình': 6, 'Chi': 9}` với 3 cặp. Giờ tra điểm theo tên chỉ cần `d["Chi"]`, không phải tìm chỉ số `2`.'''),
        dict(id="d10-t6-05", topic="dict", type="output", level=2,
             q="Đoạn code sau in ra gì?",
             code=r'''
ds = ["vở", "bút", "vở"]
d = {}
for x in ds:
    d[x] = len(x)
print(len(ds), len(d))
''',
             options=["3 2", "3 3", "2 2", "2 3"], answer=0, verify="stdout",
             explain=r'''List giữ cả phần tử trùng nên có 3 phần tử. Trong dict, lần gán thứ hai vào key `"vở"` chỉ ghi đè, nên dict có 2 cặp.'''),
        dict(id="d10-t6-06", topic="dict", type="concept", level=2,
             q='Đoạn code dưới đây tìm điểm của `"Chi"` bằng cách duyệt cả list. Theo slide, nên sửa cách lưu dữ liệu thế nào?',
             code=r'''
ds = [["An", 8], ["Bình", 6], ["Chi", 9]]
for cap in ds:
    if cap[0] == "Chi":
        print(cap[1])
''',
             options=['Lưu thành dict tên → điểm, rồi tra thẳng `d["Chi"]`',
                      "Sắp xếp `ds` theo tên rồi mới duyệt",
                      'Đổi mỗi cặp thành chuỗi như `"Chi 9"`',
                      'Giữ nguyên list và viết `ds["Chi"]`'],
             answer=0,
             explain=r'''Phải duyệt cả list chỉ để tìm "điểm của một bạn" là dấu hiệu nên dùng dict. List không tra theo tên được: `ds["Chi"]` gây `TypeError`.'''),
    ]),
]
