DAY = dict(
    day=19,
    theory=[
        dict(h="Kế thừa: lớp con chuyên biệt hóa lớp cha", md=r'''
Một ngân hàng có nhiều loại tài khoản giống nhau tới chín phần (chủ tài khoản, số dư, nộp tiền, in
sao kê) và chỉ khác vài điểm. Viết mỗi loại thành một lớp riêng từ đầu thì phải chép lại rất nhiều
code. **Kế thừa** (inheritance) cho phép tạo lớp mới lấy sẵn mọi thứ của một lớp đã có, chỉ viết
thêm phần khác biệt.

**Lớp con** (subclass) được định nghĩa dựa trên một lớp có sẵn gọi là **lớp cha** (superclass).
Lớp con *chuyên biệt hóa* lớp cha: thêm hành vi mới, hoặc tùy biến hành vi cũ. Cú pháp: ghi tên
lớp cha trong ngoặc.

```python
class Account:
    def __init__(self, owner, number):
        self._owner = owner
        self._number = number
        self._balance = 0

    def deposit(self, amount):
        self._balance += amount

    def printStatement(self):
        print('Owner: ' + self._owner)
        print('Balance: ' + str(self._balance))

class InterestAccount(Account):          # lớp con của Account
    def addInterest(self, pct_rate):
        interest = self._balance * pct_rate
        self.deposit(interest)

acct = InterestAccount('Binh', '456')    # dùng __init__ của Account
acct.deposit(2000)                       # dùng deposit của Account
acct.addInterest(0.1)                    # phương thức riêng của lớp con
acct.printStatement()
```

```text
Owner: Binh
Balance: 2200.0
```

Lớp `InterestAccount` chỉ viết đúng một phương thức, nhưng bốn dòng cuối đều chạy được:

1. `InterestAccount('Binh', '456')`: lớp con không có `__init__` nên `__init__` của `Account` chạy,
   tạo `_owner`, `_number` và `_balance = 0`.
2. `acct.deposit(2000)`: dùng `deposit` của `Account`, số dư thành 2000.
3. `acct.addInterest(0.1)`: tính lãi 2000 × 0.1 = 200.0 rồi gọi `self.deposit(200.0)`. Phương thức
   của lớp con gọi được phương thức thừa hưởng qua `self`.
4. `acct.printStatement()`: dùng bản của `Account`.

Vậy `InterestAccount` **thừa hưởng toàn bộ phương thức** của `Account` mà không phải viết lại.

> Mọi tài khoản có lãi đều là một tài khoản, nhưng không phải tài khoản nào cũng có lãi. Lớp con là
> "một loại đặc biệt" của lớp cha.
'''),
        dict(h="Quy tắc tìm phương thức từ dưới lên (bottom-up)", md=r'''
Làm sao Python biết `acct.deposit(2000)` phải chạy hàm nào, khi `InterestAccount` không hề có
`deposit`? Khi gặp `obj.method(...)`, Python tìm `method` theo thứ tự:

1. Bắt đầu trong **lớp của đối tượng**.
2. Nếu không có, đi lên **lớp cha**.
3. Tiếp tục đi lên cho đến khi tìm thấy hoặc hết lớp cha.
4. Không tìm thấy thì ném `AttributeError`.

Với `acct.deposit(2000)`: tìm trong `InterestAccount`, không có; đi lên `Account`, có, chạy bản đó.

Hệ quả:

- Lớp con không định nghĩa `__init__` thì dùng `__init__` của lớp cha:

```python
class DepositAccount(Account):
    pass                                  # không viết lại __init__

acct = DepositAccount('Anne', '2546')     # vẫn cần đủ 2 đối số như Account
```

- Việc tìm chỉ đi **lên**, không đi xuống: `Account('An', '1').addInterest(0.1)` gây
  `AttributeError` vì `Account` không biết gì về phương thức của lớp con.
- Việc tìm luôn bắt đầu từ lớp của **đối tượng**, kể cả khi lời gọi `self.f()` nằm trong một
  phương thức của lớp cha.

Hệ quả thứ ba dễ gây bất ngờ nhất:

```python
class Animal:
    def sound(self):
        return "..."

    def speak(self):
        return "Tôi kêu " + self.sound()

class Dog(Animal):
    def sound(self):
        return "gâu"

print(Dog().speak())    # Tôi kêu gâu
```

`Dog` không có `speak` nên Python đi lên và chạy `speak` của `Animal`. Nhưng bên trong, `self` vẫn
là đối tượng `Dog`, nên `self.sound()` lại được tìm **từ `Dog` trở lên** và gặp ngay bản trả về
`"gâu"`. Lệnh nằm ở lớp nào không quan trọng; quan trọng là `self` thuộc lớp nào.
'''),
        dict(h="super().__init__ khi lớp con có thêm thuộc tính", md=r'''
Nếu lớp con cần thêm thuộc tính, nó định nghĩa `__init__` riêng. Theo quy tắc bottom-up, Python
thấy `__init__` ngay ở lớp con và dừng tìm, nên `__init__` của lớp cha **không còn tự chạy**. Ta
phải tự gọi nó qua `super()` để khởi tạo phần trạng thái chung. Trong một phương thức của lớp con,
`super().f(...)` nghĩa là "chạy bản `f` của lớp cha trên chính đối tượng này".

```python
class CreditAccount(Account):
    def __init__(self, owner, number, limit):
        super().__init__(owner, number)   # phần chung: _owner, _number, _balance
        self._limit = limit               # phần riêng của lớp con

c = CreditAccount('Chi', '789', 5000)
c.deposit(100)                            # chạy được vì _balance đã được tạo
```

Khi tạo `CreditAccount('Chi', '789', 5000)`:

1. Python chạy `__init__` của `CreditAccount` với `owner='Chi'`, `number='789'`, `limit=5000`.
2. `super().__init__(owner, number)` chạy `__init__` của `Account` trên **cùng đối tượng đó**, tạo
   `_owner`, `_number`, `_balance`.
3. `self._limit = limit` thêm thuộc tính riêng của lớp con.

Ba điều cần nhớ:

- Không truyền `self` vào `super().__init__(...)`; Python tự truyền, như mọi lời gọi phương thức.
- Quên dòng `super().__init__(...)` thì đối tượng thiếu `_owner`, `_number`, `_balance`. Lỗi không
  hiện lúc tạo đối tượng mà hiện muộn hơn: các phương thức thừa hưởng như `deposit` sẽ gây
  `AttributeError` khi được gọi.
- Khi lớp con **không** có thuộc tính mới (như `DepositAccount`) thì không cần viết lại `__init__`.
'''),
        dict(h="Ghi đè (overriding) và super().method()", md=r'''
**Ghi đè** (overriding) là khi lớp con định nghĩa lại một phương thức đã có ở lớp cha, vì nó muốn
làm việc đó theo cách khác. Theo quy tắc bottom-up, Python gặp bản ở lớp con trước nên bản đó được
dùng; bản của lớp cha bị che đi với mọi đối tượng của lớp con.

Thường lớp con chỉ muốn **làm thêm** chứ không làm khác hẳn. Để không phải chép lại code của lớp
cha, gọi lại bản của cha bằng `super()` rồi thêm phần riêng:

```python
class Account:
    def __init__(self, owner, number):
        self._owner = owner
        self._number = number
        self._balance = 0.0

    def printStatement(self):
        print('Statement:')
        print('Account #: ' + self._number)
        print('Balance: $' + str(self._balance))

class CreditAccount(Account):
    def __init__(self, owner, number, limit):
        super().__init__(owner, number)
        self._limit = limit

    def printStatement(self):
        super().printStatement()               # phần chung, như lớp cha
        print('Limit: $' + str(self._limit))   # phần riêng của lớp con

CreditAccount('Chi', '789', 5000).printStatement()
```

```text
Statement:
Account #: 789
Balance: $0.0
Limit: $5000
```

Python tìm `printStatement` từ `CreditAccount` và thấy ngay bản ghi đè. Dòng đầu của nó gọi
`super().printStatement()`, tức bản của `Account`, in ra ba dòng đầu. Sau đó bản ghi đè in thêm
dòng `Limit`.

> ⚠️ Trong bản ghi đè, viết `self.printStatement()` thay cho `super().printStatement()` là gọi lại
> chính bản ghi đè. Nó tự gọi mình mãi cho tới khi Python dừng lại bằng `RecursionError`.
'''),
        dict(h="Lớp gốc object, isinstance và type", md=r'''
Mọi lớp đều kế thừa (trực tiếp hoặc gián tiếp) từ lớp gốc `object`. Viết `class C:` thực chất
tương đương `class C(object):`. Lớp `object` có sẵn các bản mặc định của `__str__`, `__eq__`...

Điều này giải thích hai chuyện đã gặp ở ngày 18. Lớp không định nghĩa `__str__` vẫn in được (dạng
`<__main__.C object at 0x...>`), vì Python tìm từ dưới lên và gặp bản của `object`. Và khi ta viết
`__str__` trong lớp của mình thì đó chính là **ghi đè** `object.__str__`.

Có hai cách hỏi "đối tượng này thuộc lớp nào", cho kết quả khác nhau khi có kế thừa:

| Hàm | Mô tả |
|---|---|
| `isinstance(obj, cls)` | `True` nếu `obj` là instance của `cls` **hoặc của bất kỳ lớp con nào** của `cls` |
| `type(obj)` | Trả về lớp **trực tiếp** của đối tượng; không "leo" lên lớp cha |

```python
a = InterestAccount('Binh', '456')
isinstance(a, InterestAccount)    # True
isinstance(a, Account)            # True  (InterestAccount là lớp con của Account)
isinstance(a, object)             # True
type(a) == Account                # False (lớp trực tiếp là InterestAccount)
```

`isinstance` hỏi "`a` có phải là **một loại** `Account` không?" và đi lên theo chuỗi lớp cha, nên
câu trả lời là có. `type(a)` chỉ cho đúng lớp đã tạo ra `a`. Vì vậy hàm nào muốn nhận cả đối tượng
của lớp cha lẫn của mọi lớp con thì kiểm tra bằng `isinstance`.
'''),
        dict(h="is, == và __eq__", md=r'''
Với đối tượng, "bằng nhau" có thể hiểu theo hai nghĩa, và Python có hai toán tử riêng:

| Khái niệm (theo slide) | Toán tử | Câu hỏi |
|---|---|---|
| Equality | `is` | Hai biến có trỏ tới **cùng một đối tượng** trong bộ nhớ không? |
| Equivalence | `==` | Hai đối tượng có **tương đương** về nội dung, ý nghĩa không? |

> Hai tờ 10 nghìn đồng tương đương nhau (`==`), nhưng vẫn là hai tờ giấy khác nhau (không `is`).

Python dịch `<expr1> == <expr2>` thành `<expr1>.__eq__(<expr2>)`. Bản mặc định trong `object` là
`return self is other`, nên với lớp tự định nghĩa, `==` **giống hệt `is`** cho tới khi ta ghi đè:

```python
class Point3:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __eq__(self, other):
        """Same coordinates"""
        return type(other) == Point3 \
            and self.x == other.x \
            and self.y == other.y \
            and self.z == other.z

p = Point3(0, 0, 0)
print(p == Point3(0, 0, 0))   # True   (không có __eq__ thì là False)
print(p is Point3(0, 0, 0))   # False  (vẫn là hai đối tượng khác nhau)
```

Cách đọc `__eq__` ở trên (dấu `\` cuối dòng chỉ để ngắt một lệnh dài thành nhiều dòng):

- `p == Point3(0, 0, 0)` thành `p.__eq__(Point3(0, 0, 0))`: `self` là `p`, `other` là điểm mới.
- `type(other) == Point3` đứng đầu để chặn trường hợp so với thứ không phải điểm, ví dụ `p == 5`.
  Số 5 không có thuộc tính `x`; nhờ `and` dừng ngay ở vế sai đầu tiên, `other.x` không bị đụng tới
  và kết quả là `False` thay vì `AttributeError`.
- Ba vế còn lại so từng tọa độ.

Mỗi lần gọi `Point3(0, 0, 0)` tạo một đối tượng mới, nên `is` vẫn cho `False` dù nội dung y hệt.

Kiểu dựng sẵn như `int`, `str`, `list` đã ghi đè `==` để so sánh giá trị. Các toán tử khác cũng
ứng với phương thức dunder (`!=` là `__ne__`, `+` là `__add__`, `<` là `__lt__`...), nhưng slide
nhấn mạnh: chỉ cần nhớ `__eq__`.
'''),
    ],
    pitfalls=[
        r'''Lớp con tự viết `__init__` mà quên `super().__init__(...)`: thuộc tính của lớp cha không được tạo, gọi phương thức thừa hưởng sẽ gặp `AttributeError`.''',
        r'''`type(obj) == Account` là `False` khi `obj` thuộc lớp con của `Account`. Muốn chấp nhận cả lớp con thì dùng `isinstance(obj, Account)`.''',
        r'''Chưa định nghĩa `__eq__` thì hai đối tượng có cùng nội dung vẫn **không** `==` nhau, vì mặc định `==` chính là `is`.''',
        r'''Tìm phương thức chỉ đi lên: đối tượng của lớp cha không dùng được phương thức riêng của lớp con (`AttributeError`).''',
        r'''`super().__init__(owner, number)` không có `self` trong ngoặc. Viết `super().__init__(self, owner, number)` là thừa một đối số và gây `TypeError`.''',
        r'''Khi ghi đè mà vẫn cần hành vi cũ, gọi `super().ten_phuong_thuc()` thay vì chép lại code của lớp cha.''',
        r'''Phương thức của lớp cha gọi `self.f()` sẽ chạy bản `f` **của lớp con** nếu đối tượng thuộc lớp con và lớp con đã ghi đè `f`.''',
    ],
    quiz=[
        dict(id="d19-q01", topic="oop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
class Account:
    def __init__(self, owner):
        self._owner = owner
        self._balance = 0

    def deposit(self, amount):
        self._balance += amount

class InterestAccount(Account):
    def addInterest(self, pct_rate):
        self.deposit(self._balance * pct_rate)

acct = InterestAccount("Anne")
acct.deposit(2000)
acct.addInterest(0.1)
print(acct._balance)
''',
             options=["2200.0", "2200", "2000", "Lỗi AttributeError"], answer=0, verify="stdout",
             explain=r'''`InterestAccount` thừa hưởng `__init__` và `deposit` của `Account`. Tiền lãi là `2000 * 0.1 = 200.0` (số thực), nên số dư là `2200.0` chứ không phải `2200`.'''),
        dict(id="d19-q02", topic="oop", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
class Account:
    def __init__(self, owner):
        self._owner = owner
        self._balance = 0

class InterestAccount(Account):
    def addInterest(self, pct_rate):
        self._balance += self._balance * pct_rate

acct = Account("Anne")
acct.addInterest(0.1)
print(acct._balance)
''',
             options=["Lỗi AttributeError", "In ra 0", "In ra 0.0", "Lỗi TypeError"], answer=0,
             verify="error:AttributeError",
             explain=r'''`acct` là đối tượng của lớp cha `Account`. Quy tắc bottom-up chỉ tìm từ lớp của đối tượng **đi lên**, không bao giờ đi xuống lớp con, nên không tìm thấy `addInterest` và ném `AttributeError`.'''),
        dict(id="d19-q03", topic="oop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
class A:
    def hello(self):
        return "A"

    def greet(self):
        return "Xin chào " + self.hello()

class B(A):
    def hello(self):
        return "B"

print(A().greet(), "-", B().greet())
''',
             options=["Xin chào A - Xin chào B", "Xin chào A - Xin chào A",
                      "Xin chào B - Xin chào B", "Lỗi AttributeError"], answer=0, verify="stdout",
             explain=r'''`B` không có `greet` nên dùng bản của `A`. Nhưng bên trong, `self.hello()` lại được tìm từ lớp của **đối tượng** (`B`) đi lên, nên chạy bản `hello` đã ghi đè và trả về `"B"`.'''),
        dict(id="d19-q04", topic="oop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
class Account:
    def describe(self):
        return ["Statement"]

class CreditAccount(Account):
    def describe(self):
        lines = super().describe()
        lines.append("Limit")
        return lines

print(CreditAccount().describe())
''',
             options=["['Statement', 'Limit']", "['Limit']", "['Statement']", "['Limit', 'Statement']"],
             answer=0, verify="stdout",
             explain=r'''`CreditAccount` ghi đè `describe`. `super().describe()` gọi lại bản của lớp cha để lấy `['Statement']`, sau đó lớp con thêm phần riêng `'Limit'` vào cuối.'''),
        dict(id="d19-q05", topic="oop", type="bug",
             q="Chạy đoạn code sau thì điều gì xảy ra?",
             code=r'''
class Account:
    def __init__(self, owner):
        self._owner = owner
        self._balance = 0.0

    def deposit(self, amount):
        self._balance += amount

class CreditAccount(Account):
    def __init__(self, owner, limit):
        self._limit = limit

acct = CreditAccount("Anne", 500)
acct.deposit(100)
''',
             options=["Lỗi AttributeError", "Lỗi TypeError",
                      "Chạy bình thường, số dư là 100.0", "Chạy bình thường, số dư là 600.0"], answer=0,
             verify="error:AttributeError",
             explain=r'''`CreditAccount` có `__init__` riêng nên `__init__` của `Account` không tự chạy, thuộc tính `_balance` chưa từng được tạo. `deposit` (thừa hưởng) đọc `self._balance` và gây `AttributeError`. Sửa: thêm `super().__init__(owner)` vào đầu `__init__` của lớp con.'''),
        dict(id="d19-q06", topic="oop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
class Account:
    def __init__(self, owner, number):
        self._owner = owner
        self._number = number

class DepositAccount(Account):
    pass

acct = DepositAccount("Anne", "2546")
print(acct._owner, acct._number)
''',
             options=["Anne 2546", "Lỗi TypeError", "Lỗi AttributeError", "None None"], answer=0,
             verify="stdout",
             explain=r'''`DepositAccount` không định nghĩa `__init__`. Theo quy tắc bottom-up, Python đi lên và dùng `__init__` của `Account`, nên hai thuộc tính được tạo bình thường.'''),
        dict(id="d19-q07", topic="oop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
class Account:
    pass

class InterestAccount(Account):
    pass

a = InterestAccount()
print(isinstance(a, Account), type(a) == Account, isinstance(a, object))
''',
             options=["True False True", "True True True", "False False True", "True False False"],
             answer=0, verify="stdout",
             explain=r'''`isinstance` chấp nhận cả lớp con nên `isinstance(a, Account)` là `True`. `type(a)` là lớp trực tiếp `InterestAccount`, không "leo" lên lớp cha, nên so với `Account` là `False`. Mọi đối tượng đều là instance của `object`.'''),
        dict(id="d19-q08", topic="oop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
a = [1, 2]
b = [1, 2]
c = a
print(a == b, a is b, a is c)
''',
             options=["True False True", "True True True", "False False True", "True False False"],
             answer=0, verify="stdout",
             explain=r'''`==` hỏi "nội dung có tương đương không": hai list cùng phần tử nên `True`. `is` hỏi "có phải cùng một đối tượng không": `a` và `b` là hai list riêng nên `False`, còn `c = a` là tên thứ hai của cùng list nên `True`.'''),
        dict(id="d19-q09", topic="oop", type="output",
             q="Lớp `Point3` dưới đây **chưa** định nghĩa `__eq__`. Đoạn code in ra gì?",
             code=r'''
class Point3:
    def __init__(self, x, y, z):
        self.x, self.y, self.z = x, y, z

p = Point3(0, 0, 0)
q = Point3(0, 0, 0)
r = p
print(p == q, p == r)
''',
             options=["False True", "True True", "False False", "True False"], answer=0, verify="stdout",
             explain=r'''Không ghi đè `__eq__` thì dùng bản của `object`: `return self is other`. `p` và `q` cùng tọa độ nhưng là hai đối tượng khác nhau nên `False`; `r` là chính `p` nên `True`.'''),
        dict(id="d19-q10", topic="oop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
class Point3:
    def __init__(self, x, y, z):
        self.x, self.y, self.z = x, y, z

    def __eq__(self, other):
        return (type(other) == Point3 and self.x == other.x
                and self.y == other.y and self.z == other.z)

p = Point3(1, 2, 3)
print(p == Point3(1, 2, 3), p is Point3(1, 2, 3), p == (1, 2, 3))
''',
             options=["True False False", "True True False", "True False True", "False False False"],
             answer=0, verify="stdout",
             explain=r'''Có `__eq__` nên hai điểm cùng tọa độ là `==`. `is` vẫn `False` vì đó là hai đối tượng riêng. So với tuple `(1, 2, 3)`, điều kiện `type(other) == Point3` sai nên kết quả là `False` (và nhờ `and` dừng sớm, không bị lỗi khi đọc `other.x`).'''),
        dict(id="d19-q11", topic="oop", type="concept",
             q="Khi gặp `obj.f()`, Python tìm phương thức `f` theo thứ tự nào?",
             options=["Từ lớp của obj, rồi lần lượt lên các lớp cha; không thấy thì ném AttributeError",
                      "Từ lớp gốc object, rồi lần lượt đi xuống các lớp con",
                      "Chỉ tìm trong lớp của obj; không thấy thì báo lỗi ngay",
                      "Trong mọi lớp của chương trình, theo thứ tự chúng được định nghĩa"], answer=0,
             explain=r'''Đó là quy tắc bottom-up của slide: bắt đầu ở lớp của đối tượng, không có thì đi lên lớp cha, tiếp tục cho tới khi tìm thấy hoặc hết lớp cha, cuối cùng mới ném `AttributeError`.'''),
        dict(id="d19-q12", topic="oop", type="concept",
             q="Định nghĩa `class C:` (không ghi lớp cha) thực chất tương đương với định nghĩa nào?",
             options=["class C(object):", "class C(self):", "class C(type):", "class C(None):"], answer=0,
             explain=r'''Mọi lớp đều kế thừa trực tiếp hoặc gián tiếp từ lớp gốc `object`. Nhờ đó lớp nào cũng có sẵn bản mặc định của `__str__`, `__eq__`...'''),
        dict(id="d19-q13", topic="oop", type="concept",
             q="Python dịch biểu thức `a == b` thành lời gọi nào?",
             options=["a.__eq__(b)", "a is b", "a.__str__() == b.__str__()", "type(a) == type(b)"], answer=0,
             explain=r'''Toán tử `==` được dịch thành lời gọi phương thức `__eq__` của toán hạng bên trái. Vì vậy ghi đè `__eq__` là cách tùy biến khái niệm "tương đương" cho lớp của mình.'''),
        dict(id="d19-q14", topic="oop", type="concept",
             q="Theo slide, toán tử `is` trả lời câu hỏi nào?",
             options=["Hai biến có trỏ tới cùng một đối tượng trong bộ nhớ không?",
                      "Hai đối tượng có tương đương về nội dung không?",
                      "Hai đối tượng có cùng kiểu không?",
                      "Đối tượng này có phải instance của lớp kia không?"], answer=0,
             explain=r'''`is` kiểm tra cùng một đối tượng. "Tương đương về nội dung" là `==`; "cùng kiểu" là so sánh `type(...)`; "là instance của lớp" là `isinstance`.'''),
        dict(id="d19-q15", topic="oop", type="fill",
             q="Điền vào chỗ `____` để `CreditAccount` khởi tạo đúng phần trạng thái của lớp cha.",
             code=r'''
class Account:
    def __init__(self, owner, number):
        self._owner = owner
        self._number = number
        self._balance = 0.0

class CreditAccount(Account):
    def __init__(self, owner, number, limit):
        ____
        self._limit = limit
''',
             options=["super().__init__(owner, number)", "super().__init__(self, owner, number)",
                      "Account.__init__(owner, number)", "super.__init__(owner, number)"], answer=0,
             explain=r'''`super()` (có cặp ngoặc) trả về "phần lớp cha" của đối tượng; gọi `__init__` qua nó thì **không** truyền `self`. Phương án có `self` bị thừa một đối số; `Account.__init__(owner, number)` lại thiếu `self`.'''),
        dict(id="d19-q16", topic="oop", type="output",
             q="Đoạn code sau in ra gì?",
             code=r'''
class Account:
    def __init__(self, number):
        self._number = number

    def __str__(self):
        return "Account #" + self._number

class CreditAccount(Account):
    pass

print(CreditAccount("123"))
''',
             options=["Account #123", "CreditAccount #123", "123", "Lỗi AttributeError"], answer=0,
             verify="stdout",
             explain=r'''`print` cần `__str__`. `CreditAccount` không có nên Python đi lên và dùng `__str__` của `Account`, bản này đã ghi đè `object.__str__`. Chuỗi `"Account #"` được viết cứng trong phương thức nên không đổi theo tên lớp con.'''),
    ],
    exercises=[
        dict(id="d19-e01", topic="oop", level=1, mode="function",
             title="Tài khoản tiết kiệm",
             recap=r'''
`class Con(Cha):` tạo **lớp con** (subclass) kế thừa toàn bộ phương thức của lớp cha, kể cả
`__init__`. Lớp con chỉ cần viết thêm phần mới.

Trong phương thức của lớp con, gọi phương thức kế thừa như bình thường: `self.ten_phuong_thuc(...)`.
Python tìm theo quy tắc từ dưới lên: lớp của đối tượng trước, rồi mới tới lớp cha.
''',
             example=r'''
Lớp `XeDien` kế thừa `Xe` và thêm đúng một phương thức, tận dụng phương thức có sẵn:

```python
class Xe:
    def __init__(self, ten):
        self.ten = ten
        self.quang_duong = 0

    def chay(self, km):
        self.quang_duong += km

class XeDien(Xe):                 # không viết lại __init__: dùng của Xe
    def chay_khu_hoi(self, km):
        self.chay(2 * km)         # gọi lại phương thức kế thừa

x = XeDien("VF3")
x.chay_khu_hoi(15)
print(x.ten, x.quang_duong)       # VF3 30
```
''',
             statement=r'''
Lớp `TaiKhoan` đã được viết sẵn trong phần code khởi đầu: mỗi tài khoản có thuộc tính `chu`,
`so_du` và phương thức `nap(so_tien)`.

Hãy định nghĩa lớp con `TaiKhoanTietKiem` kế thừa `TaiKhoan` và thêm **một** phương thức:

- `cong_lai(ty_le)`: tính tiền lãi bằng `so_du * ty_le` rồi nạp số tiền đó vào tài khoản bằng
  phương thức `nap` thừa hưởng từ lớp cha. Không trả về gì.

Không viết lại `__init__`, và không sửa lớp `TaiKhoan`.

Ví dụ:

```python
t = TaiKhoanTietKiem("An")     # dùng __init__ của TaiKhoan
t.nap(1000)
t.cong_lai(0.05)
t.so_du                        # 1050.0
```
''',
             starter=r'''
class TaiKhoan:
    """Tài khoản ngân hàng cơ bản (đã viết sẵn, không cần sửa)."""

    def __init__(self, chu):
        self.chu = chu
        self.so_du = 0

    def nap(self, so_tien):
        """Nạp so_tien vào tài khoản."""
        self.so_du += so_tien


class TaiKhoanTietKiem(TaiKhoan):
    """Tài khoản tiết kiệm: có thêm phương thức cộng lãi."""
    # Viết phương thức cong_lai(self, ty_le) ở đây
    pass
''',
             solution=r'''
class TaiKhoan:
    """Tài khoản ngân hàng cơ bản (đã viết sẵn, không cần sửa)."""

    def __init__(self, chu):
        self.chu = chu
        self.so_du = 0

    def nap(self, so_tien):
        """Nạp so_tien vào tài khoản."""
        self.so_du += so_tien


class TaiKhoanTietKiem(TaiKhoan):
    """Tài khoản tiết kiệm: có thêm phương thức cộng lãi."""

    def cong_lai(self, ty_le):
        """Cộng tiền lãi (so_du * ty_le) vào tài khoản."""
        tien_lai = self.so_du * ty_le
        self.nap(tien_lai)              # dùng lại phương thức của lớp cha
''',
             hints=["Xóa `pass` và viết `def cong_lai(self, ty_le):` thụt vào trong lớp `TaiKhoanTietKiem`.",
                    "Thuộc tính `so_du` do `__init__` của lớp cha tạo ra, lớp con đọc được qua `self.so_du`.",
                    "Tính `tien_lai = self.so_du * ty_le` rồi gọi `self.nap(tien_lai)`."],
             tests=[dict(setup="t = TaiKhoanTietKiem('An')\nt.nap(1000)\nt.cong_lai(0.05)", call="t.so_du", expect="1050.0"),
                    dict(setup="t = TaiKhoanTietKiem('An')", call="t.chu", expect="'An'"),
                    dict(setup="t = TaiKhoanTietKiem('An')\nt.cong_lai(0.1)", call="t.so_du", expect="0"),
                    dict(setup="t = TaiKhoanTietKiem('An')\nt.nap(200)\nt.cong_lai(0.5)\nt.cong_lai(0.5)",
                         call="t.so_du", expect="450.0"),
                    dict(call="isinstance(TaiKhoanTietKiem('An'), TaiKhoan)", expect="True"),
                    dict(call="hasattr(TaiKhoan('An'), 'cong_lai')", expect="False",
                         label="Lớp cha TaiKhoan không được có phương thức cong_lai"),
                    dict(setup="t = TaiKhoanTietKiem('An')\nt.nap(1000)", call="t.cong_lai(0.05)", expect="None")]),
        dict(id="d19-e02", topic="oop", level=2, mode="function",
             title="Nhân viên và quản lý",
             recap=r'''
Khi lớp con có thêm thuộc tính, nó viết `__init__` riêng và gọi `super().__init__(...)` để lớp cha
khởi tạo phần chung, rồi mới gán phần riêng.

**Ghi đè** (overriding): lớp con định nghĩa lại một phương thức của lớp cha; theo quy tắc từ dưới
lên, bản của lớp con được dùng. Muốn dùng lại bản của lớp cha rồi bổ sung thì gọi
`super().ten_phuong_thuc()`.
''',
             example=r'''
`Cho` kế thừa `ConVat`, có thêm thuộc tính và ghi đè một phương thức:

```python
class ConVat:
    def __init__(self, ten):
        self.ten = ten

    def mo_ta(self):
        return "Con vật tên " + self.ten

class Cho(ConVat):
    def __init__(self, ten, giong):
        super().__init__(ten)            # lớp cha lo phần chung
        self.giong = giong               # phần riêng của lớp con

    def mo_ta(self):                     # ghi đè
        return super().mo_ta() + ", giống " + self.giong

for c in [ConVat("Mun"), Cho("Vàng", "Phú Quốc")]:
    print(c.mo_ta())
# Con vật tên Mun
# Con vật tên Vàng, giống Phú Quốc
```

Cùng một lời gọi `c.mo_ta()`, mỗi đối tượng chạy bản của lớp mình.
''',
             statement=r'''
Viết hai lớp và một hàm để tính lương cho một công ty nhỏ.

**Lớp `NhanVien`**

- `NhanVien(ten, luong)` tạo nhân viên với hai thuộc tính `ten` và `luong`.
- `luong_thang()` trả về `luong`.
- `mo_ta()` trả về chuỗi `<ten> - lương <lương tháng>`, trong đó lương tháng lấy bằng cách gọi
  `self.luong_thang()`.

**Lớp `QuanLy` kế thừa `NhanVien`**

- `QuanLy(ten, luong, phu_cap)` có thêm thuộc tính `phu_cap`; phần `ten`, `luong` phải được khởi
  tạo qua `super().__init__`.
- Ghi đè `luong_thang()`: trả về lương tháng của lớp cha cộng `phu_cap`.
- Ghi đè `mo_ta()`: trả về mô tả của lớp cha, nối thêm ` (quản lý)`.

**Hàm `tong_luong(ds)`** trả về tổng lương tháng của mọi người trong list `ds` (có thể lẫn cả
`NhanVien` và `QuanLy`).

Ví dụ:

```python
NhanVien("An", 1000).mo_ta()            # 'An - lương 1000'
q = QuanLy("Binh", 2000, 500)
q.luong_thang()                         # 2500
q.mo_ta()                               # 'Binh - lương 2500 (quản lý)'
tong_luong([NhanVien("An", 1000), q])   # 3500
```
''',
             starter=r'''
class NhanVien:
    """Nhân viên có tên và lương cơ bản."""

    def __init__(self, ten, luong):
        pass

    def luong_thang(self):
        """Trả về lương tháng."""
        pass

    def mo_ta(self):
        """Trả về chuỗi '<ten> - lương <lương tháng>'."""
        pass


class QuanLy(NhanVien):
    """Quản lý: nhân viên có thêm phụ cấp."""
    # Viết __init__, luong_thang và mo_ta ở đây (nhớ dùng super())
    pass


def tong_luong(ds):
    """Trả về tổng lương tháng của mọi người trong list ds."""
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
class NhanVien:
    """Nhân viên có tên và lương cơ bản."""

    def __init__(self, ten, luong):
        self.ten = ten
        self.luong = luong

    def luong_thang(self):
        """Trả về lương tháng."""
        return self.luong

    def mo_ta(self):
        """Trả về chuỗi '<ten> - lương <lương tháng>'."""
        return self.ten + " - lương " + str(self.luong_thang())


class QuanLy(NhanVien):
    """Quản lý: nhân viên có thêm phụ cấp."""

    def __init__(self, ten, luong, phu_cap):
        super().__init__(ten, luong)        # khởi tạo phần chung ở lớp cha
        self.phu_cap = phu_cap

    def luong_thang(self):
        return super().luong_thang() + self.phu_cap

    def mo_ta(self):
        # super().mo_ta() gọi self.luong_thang(), tức bản đã ghi đè của QuanLy
        return super().mo_ta() + " (quản lý)"


def tong_luong(ds):
    """Trả về tổng lương tháng của mọi người trong list ds."""
    tong = 0
    for nv in ds:
        tong += nv.luong_thang()            # mỗi đối tượng tự dùng bản luong_thang của lớp mình
    return tong
''',
             hints=["`QuanLy.__init__` có ba tham số sau `self`. Dòng đầu tiên là `super().__init__(ten, luong)`, sau đó mới `self.phu_cap = phu_cap`.",
                    "Khi ghi đè, lấy kết quả của lớp cha bằng `super().luong_thang()` hoặc `super().mo_ta()` rồi cộng thêm phần riêng.",
                    "Trong `tong_luong`, chỉ cần gọi `nv.luong_thang()` cho từng phần tử: Python tự chọn đúng bản của `NhanVien` hay `QuanLy`."],
             tests=[dict(call="NhanVien('An', 1000).luong_thang()", expect="1000"),
                    dict(call="NhanVien('An', 1000).mo_ta()", expect="'An - lương 1000'"),
                    dict(call="QuanLy('Binh', 2000, 500).luong_thang()", expect="2500"),
                    dict(call="QuanLy('Binh', 2000, 500).mo_ta()", expect="'Binh - lương 2500 (quản lý)'"),
                    dict(setup="q = QuanLy('Binh', 2000, 500)", call="(q.ten, q.luong, q.phu_cap)",
                         expect="('Binh', 2000, 500)"),
                    dict(call="isinstance(QuanLy('Binh', 2000, 500), NhanVien)", expect="True"),
                    dict(call="tong_luong([NhanVien('An', 1000), QuanLy('Binh', 2000, 500), NhanVien('Chi', 800)])",
                         expect="4300"),
                    dict(call="tong_luong([])", expect="0")]),
        dict(id="d19-e03", topic="oop", level=3, mode="function",
             title="Sinh viên trùng mã",
             recap=r'''
`a is b` hỏi hai biến có trỏ tới **cùng một đối tượng** không; `a == b` hỏi hai đối tượng có
**tương đương** không. Python dịch `a == b` thành `a.__eq__(b)`. Lớp tự viết mà không định nghĩa
`__eq__` thì dùng bản của `object`, tức `==` giống hệt `is`.

Toán tử `in` trên list so từng phần tử bằng `==`, nên cũng dùng `__eq__` của bạn.
''',
             example=r'''
Hai toạ độ được coi là bằng nhau khi cùng `x` và cùng `y`:

```python
class ToaDo:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return type(other) == ToaDo and self.x == other.x and self.y == other.y

ds = [ToaDo(0, 0), ToaDo(3, 4)]
p = ToaDo(3, 4)
print(p == ds[1], p is ds[1], p in ds)   # True False True
```

`p` là đối tượng khác với `ds[1]` (`is` cho `False`) nhưng tương đương theo `__eq__`, nên `in` tìm thấy.
''',
             statement=r'''
Trong danh sách lớp, hai bản ghi được coi là **cùng một sinh viên** nếu có cùng mã sinh viên, dù
tên có thể được gõ khác nhau.

**Lớp `SinhVien`**

- `SinhVien(ma, ten)` có hai thuộc tính `ma` và `ten`.
- `__repr__` trả về chuỗi dạng `SinhVien(S001, An)`.
- `__eq__(other)`: trả về `True` khi `other` cũng là một `SinhVien` và có cùng `ma`; mọi trường hợp
  khác trả về `False` (kể cả khi `other` là chuỗi, số...).

**Hàm `them_neu_chua_co(ds, sv)`**: nếu trong list `ds` chưa có sinh viên nào bằng `sv` thì thêm `sv`
vào cuối `ds` và trả về `True`; ngược lại không thêm và trả về `False`.

**Hàm `dem_khac_nhau(ds)`**: trả về số sinh viên **khác nhau** trong list `ds`.

Ví dụ:

```python
SinhVien("S001", "An") == SinhVien("S001", "Nguyen Van An")    # True
SinhVien("S001", "An") == "S001"                               # False
ds = [SinhVien("S001", "An")]
them_neu_chua_co(ds, SinhVien("S001", "An"))                   # False, ds vẫn có 1 phần tử
them_neu_chua_co(ds, SinhVien("S002", "Binh"))                 # True,  ds có 2 phần tử
```

Gợi ý quan trọng: toán tử `in` của list so sánh từng phần tử bằng `==`, tức là dùng chính `__eq__`
bạn viết.
''',
             starter=r'''
class SinhVien:
    """Sinh viên có mã `ma` và tên `ten`. Hai sinh viên bằng nhau khi cùng mã."""

    def __init__(self, ma, ten):
        pass

    def __repr__(self):
        pass

    def __eq__(self, other):
        pass


def them_neu_chua_co(ds, sv):
    """Thêm sv vào cuối ds nếu ds chưa có sinh viên bằng sv. Trả về True nếu đã thêm."""
    # Viết code của bạn ở đây
    pass


def dem_khac_nhau(ds):
    """Trả về số sinh viên khác nhau trong ds."""
    # Viết code của bạn ở đây
    pass
''',
             solution=r'''
class SinhVien:
    """Sinh viên có mã `ma` và tên `ten`. Hai sinh viên bằng nhau khi cùng mã."""

    def __init__(self, ma, ten):
        self.ma = ma
        self.ten = ten

    def __repr__(self):
        return "SinhVien(" + self.ma + ", " + self.ten + ")"

    def __eq__(self, other):
        # Kiểm tra kiểu trước; nhờ `and` dừng sớm nên không đọc other.ma khi other không phải SinhVien
        return type(other) == SinhVien and self.ma == other.ma


def them_neu_chua_co(ds, sv):
    """Thêm sv vào cuối ds nếu ds chưa có sinh viên bằng sv. Trả về True nếu đã thêm."""
    if sv in ds:                # `in` dùng == nên dùng __eq__ ở trên
        return False
    ds.append(sv)
    return True


def dem_khac_nhau(ds):
    """Trả về số sinh viên khác nhau trong ds."""
    da_gap = []
    for sv in ds:
        if sv not in da_gap:
            da_gap.append(sv)
    return len(da_gap)
''',
             hints=["`__eq__` theo đúng mẫu của `Point3` trong slide: `return type(other) == SinhVien and self.ma == other.ma`.",
                    "`them_neu_chua_co`: kiểm tra `if sv in ds` trước; nếu chưa có thì `ds.append(sv)` và trả về `True`.",
                    "`dem_khac_nhau`: giữ một list `da_gap`, chỉ thêm sinh viên nào `not in da_gap`, cuối cùng trả về `len(da_gap)`. Không dùng `set` được vì lớp có `__eq__` tự viết thì không băm (hash) được."],
             tests=[dict(call="SinhVien('S001', 'An') == SinhVien('S001', 'Nguyen Van An')", expect="True"),
                    dict(call="SinhVien('S001', 'An') == SinhVien('S002', 'An')", expect="False"),
                    dict(call="SinhVien('S001', 'An') == 'S001'", expect="False"),
                    dict(call="repr(SinhVien('S001', 'An'))", expect="'SinhVien(S001, An)'"),
                    dict(call="SinhVien('S001', 'An') in [SinhVien('S002', 'Binh'), SinhVien('S001', 'A')]", expect="True"),
                    dict(setup="ds = [SinhVien('S001', 'An')]", call="them_neu_chua_co(ds, SinhVien('S001', 'An'))",
                         expect="False"),
                    dict(setup="ds = []", call="them_neu_chua_co(ds, SinhVien('S003', 'Chi'))", expect="True"),
                    dict(setup="ds = [SinhVien('S001', 'An')]\nthem_neu_chua_co(ds, SinhVien('S001', 'An'))\nthem_neu_chua_co(ds, SinhVien('S002', 'Binh'))",
                         call="[sv.ma for sv in ds]", expect="['S001', 'S002']"),
                    dict(call="dem_khac_nhau([SinhVien('S001', 'An'), SinhVien('S002', 'Binh'), SinhVien('S001', 'An'), SinhVien('S003', 'Chi'), SinhVien('S002', 'B')])",
                         expect="3"),
                    dict(call="dem_khac_nhau([])", expect="0")]),
    ],
)
