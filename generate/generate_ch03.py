import sys
import os
sys.path.insert(0, r"c:\Users\ADMIN\Desktop\Python for DA\active_learning")
from notebook_helper import NotebookBuilder

nb = NotebookBuilder()

nb.md("""# 📚 Chương 3: Cấu trúc Dữ liệu Tích hợp, Hàm và Xử lý File

**Nguồn:** Python for Data Analysis, 3rd Edition — Wes McKinney  
**Thời gian ước tính:** 4 buổi × 60 phút

---

## 🎯 Mục tiêu học tập

Sau chương này, bạn sẽ:
- Nắm vững và sử dụng thành thạo các cấu trúc dữ liệu tích hợp của Python: `tuple`, `list`, `dict`, `set`.
- Áp dụng các hàm xử lý sequence mạnh mẽ như `enumerate`, `zip`, `sorted`, và `reversed`.
- Viết code ngắn gọn, chuẩn Pythonic bằng Comprehensions (list/set/dict comprehensions).
- Hiểu rõ cách định nghĩa và gọi Hàm (đối số vị trí/từ khóa, args/kwargs, hàm vô danh lambda, generators).
- Xử lý lỗi an toàn với khối `try/except`.
- Thao tác cơ bản với File và hệ điều hành trong Python (đọc/ghi file text).
""")

# =====================================================================
# TẦNG 1 & 2: LÝ THUYẾT VÀ CODE MINH HỌA
# =====================================================================
nb.tier_header(1, "Lý thuyết cốt lõi & Code minh họa")

# 1. Tuples
nb.md("""### 1. Tuples (Cấu trúc dữ liệu bất biến)

`tuple` là một chuỗi các phần tử (sequence) có chiều dài cố định và **không thể thay đổi (immutable)**. Khi một `tuple` đã được tạo ra, bạn không thể thay đổi nội dung bên trong các slot của nó.

**Ứng dụng chính:**
- Lưu trữ dữ liệu cố định không nên bị thay đổi.
- Trả về nhiều giá trị từ một hàm.
- Làm key cho `dict` (vì immutable có thể băm - hashable).

**Thuật ngữ:**
- *Immutable*: Bất biến (không thay đổi được sau khi tạo).
- *Packing / Unpacking*: Đóng gói / Mở gói dữ liệu.
""")

nb.code("""# Tạo tuple cơ bản
tup = (4, 5, 6)
tup_no_paren = 4, 5, 6  # Dấu ngoặc đơn () thường có thể bỏ qua

# Unpacking (Mở gói)
a, b, c = tup
print(f"a={a}, b={b}, c={c}")

# Dùng unpacking để hoán đổi (swap) biến dễ dàng
b, a = a, b

# Dùng *rest để lấy phần còn lại
values = (1, 2, 3, 4, 5)
first, second, *rest = values
print(f"first: {first}, rest: {rest}")

# Hàm tuple() chuyển đổi sequence khác thành tuple
nested_tup = tuple([1, 2, 3])
print(nested_tup)
""")

# 2. Lists
nb.md("""### 2. Lists (Cấu trúc dữ liệu có thể thay đổi)

Khác với `tuple`, `list` có độ dài thay đổi được (variable-length) và các phần tử bên trong **có thể thay đổi (mutable)**. Bạn có thể thêm, xóa, hoặc sửa các phần tử tại bất kỳ vị trí nào.

**Thao tác cơ bản:**
- Thêm: `append()` (cuối), `insert()` (vị trí cụ thể)
- Xóa: `pop()`, `remove()`
- Gộp: `extend()` hoặc toán tử `+`
- Trích xuất (Slicing): `[start:stop:step]`
""")

nb.code("""a_list = [2, 3, 7, None]

# Thêm và sửa
a_list.append(4)         # Thêm vào cuối
a_list.insert(1, "red")  # Chèn "red" vào index 1
print("Sau khi chèn:", a_list)

# Bỏ phần tử
popped = a_list.pop(2)   # Lấy và xóa phần tử ở index 2
a_list.remove(None)      # Tìm và xóa phần tử có giá trị None đầu tiên
print("Sau khi xóa:", a_list)

# Slicing (Cắt list)
seq = [7, 2, 3, 6, 3, 5, 6, 0, 1]
print("seq[1:5]:", seq[1:5])      # Từ index 1 đến 4
print("seq[::2]:", seq[::2])      # Lấy mỗi phần tử cách nhau 2 bước
print("seq[::-1]:", seq[::-1])    # Đảo ngược list cực nhanh!
""")

# 3. Dictionaries
nb.md("""### 3. Dictionaries (Từ điển)

`dict` là cấu trúc dữ liệu rất quan trọng, lưu trữ các cặp **key-value (khóa - giá trị)**. Nó giống như bảng băm (hash map) trong các ngôn ngữ khác.

- Keys (Khóa): Phải là các đối tượng *immutable* (như scalar types (int, float, string) hoặc tuple).
- Values (Giá trị): Có thể là bất kỳ đối tượng Python nào.
""")

nb.code("""# Khởi tạo dict
empty_dict = {}
d1 = {'a': 'some value', 'b': [1, 2, 3, 4]}

# Truy cập và cập nhật
d1[7] = 'an integer'  # Thêm cặp key-value mới
print("Value của key 'b':", d1['b'])

# Kiểm tra key có tồn tại không
print("'b' in d1:", 'b' in d1)

# Xóa key-value
del d1['a']
ret = d1.pop(7) # Trả về value của key 7 và xóa cặp đó đi

# Phương thức phổ biến
print("Keys:", list(d1.keys()))
print("Values:", list(d1.values()))
print("Items:", list(d1.items()))  # Trả về list các tuples (key, value)
""")

# 4. Sets
nb.md("""### 4. Sets (Tập hợp)

`set` là một tập hợp **không có thứ tự** chứa các phần tử **duy nhất**. Giống như keys trong `dict` nhưng không có values. Hữu ích khi cần loại bỏ các phần tử trùng lặp và thực hiện các phép toán tập hợp toán học (union, intersection, difference, symmetric difference).
""")

nb.code("""a = {1, 2, 3, 4, 5}
b = {3, 4, 5, 6, 7, 8}

print("Hợp (Union - Lấy tất cả):", a | b)          # hoặc a.union(b)
print("Giao (Intersection - Lấy chung):", a & b)   # hoặc a.intersection(b)
print("Hiệu (Difference - Có ở a, không ở b):", a - b)  # hoặc a.difference(b)
print("Hiệu đối xứng (XOR):", a ^ b)               # Có ở a hoặc b nhưng không phải cả hai
""")

# 5. Built-in Sequence Functions
nb.md("""### 5. Các hàm xử lý chuỗi hữu ích (Built-in Sequence Functions)

Python cung cấp một số hàm cực kỳ tiện lợi để xử lý `list`, `tuple`, v.v.

1. **`enumerate()`**: Trả về một chuỗi các tuple `(index, value)`. Thường dùng trong vòng lặp `for` để có được cả vị trí và giá trị.
2. **`sorted()`**: Trả về một list ĐÃ ĐƯỢC SẮP XẾP từ các phần tử của một sequence.
3. **`zip()`**: Ghép (pair up) các phần tử của nhiều sequences thành các tuples.
4. **`reversed()`**: Duyệt ngược qua một sequence.
""")

nb.code("""# 1. enumerate
some_list = ['foo', 'bar', 'baz']
for index, value in enumerate(some_list):
    print(f"Index {index}: {value}")

# 2. sorted
print("\nSorted:", sorted([7, 1, 2, 6, 0, 3, 2]))
print("Sorted string:", sorted('horse race'))

# 3. zip
seq1 = ['foo', 'bar', 'baz']
seq2 = ['one', 'two', 'three']
zipped = zip(seq1, seq2)
print("\nZipped:", list(zipped))

# Unzip bằng cách dùng * và zip
pitchers = [('Nolan', 'Ryan'), ('Roger', 'Clemens'), ('Schilling', 'Curt')]
first_names, last_names = zip(*pitchers)
print("\nFirst names:", first_names)
""")

# 6. Comprehensions
nb.md("""### 6. List, Set, và Dict Comprehensions

Comprehensions là tính năng mạnh mẽ và đặc trưng của Python, cho phép tạo một collection mới từ một collection cũ một cách ngắn gọn chỉ trong 1 dòng.

Cú pháp List Comprehension:
`[expr for val in collection if condition]`

Tương đương với:
```python
result = []
for val in collection:
    if condition:
        result.append(expr)
```
""")

nb.code("""strings = ['a', 'as', 'bat', 'car', 'dove', 'python']

# List comprehension: Cắt các string có độ dài > 2 và chuyển thành in hoa
upper_strings = [x.upper() for x in strings if len(x) > 2]
print("List Comprehension:", upper_strings)

# Set comprehension: Tập hợp độ dài của các chuỗi
lengths_set = {len(x) for x in strings}
print("Set Comprehension:", lengths_set)

# Dict comprehension: Lưu vị trí (index) của chuỗi trong list
loc_mapping = {val: index for index, val in enumerate(strings)}
print("Dict Comprehension:", loc_mapping)
""")

# 7. Functions
nb.md("""### 7. Hàm (Functions)

Hàm trong Python được định nghĩa bằng từ khóa `def`. Một hàm có thể trả về nhiều giá trị (dưới dạng một tuple).

**Khái niệm quan trọng:**
- **Positional arguments (Đối số vị trí)**: Các đối số truyền vào theo đúng thứ tự.
- **Keyword arguments (Đối số từ khóa)**: Truyền vào theo tên, thường được dùng để định nghĩa giá trị mặc định. Các keyword args PHẢI luôn theo sau positional args.
- **`*args` và `**kwargs`**: Truyền số lượng args và kwargs tùy ý.
- **Lambda functions (Hàm vô danh)**: Hàm ngắn gọn viết trong 1 dòng bằng từ khóa `lambda`.
- **Generators**: Hàm dùng `yield` thay vì `return` để tạo ra một chuỗi kết quả lười (lazy evaluation).
""")

nb.code("""# Hàm trả về nhiều giá trị
def my_function(x, y, z=1.5): # x, y là positional; z là keyword
    if z > 1:
        return z * (x + y)
    else:
        return z / (x + y)

# Lambda function (Thường dùng trong các hàm sort, map, filter)
def apply_to_list(some_list, f):
    return [f(x) for x in some_list]

ints = [4, 0, 1, 5, 6]
# Gấp đôi mỗi số chẵn, giữ nguyên số lẻ
res = apply_to_list(ints, lambda x: x * 2 if x % 2 == 0 else x)
print("Sau khi apply lambda:", res)

# Sắp xếp chuỗi dựa trên số lượng ký tự phân biệt trong chuỗi
strings = ['foo', 'card', 'bar', 'aaaa', 'abab']
strings.sort(key=lambda x: len(set(list(x))))
print("Sort bằng lambda key:", strings)
""")

# 8. Xử lý Lỗi & File
nb.md("""### 8. Xử lý ngoại lệ (Exception Handling) và Files

- **`try/except`**: Ngăn chặn chương trình sập khi gặp lỗi. Đặc biệt hữu ích khi xử lý dữ liệu thực tế nhiều rác.
- **Files**: Dùng `open(path, mode)` để mở file. **Khuyến nghị luôn dùng khối `with open(...) as f:`** để file được tự động đóng kể cả khi có lỗi xảy ra.
""")

nb.code("""# --- Xử lý ngoại lệ ---
def attempt_float(x):
    try:
        return float(x)
    except ValueError:
        return x # Trả về giá trị ban đầu nếu không thể convert sang float

print("Float success:", attempt_float('1.2345'))
print("Float fail:", attempt_float('something'))

# --- Xử lý File ---
# Giả lập ghi và đọc file
path = 'test_file.txt'

# Ghi file
with open(path, 'w', encoding='utf-8') as f:
    f.write("Dòng 1\\nDòng 2\\n")
    f.writelines(["Dòng 3\\n", "Dòng 4\\n"])

# Đọc file
with open(path, 'r', encoding='utf-8') as f:
    lines = [x.rstrip() for x in f] # rstrip() để xóa ký tự newline \\n ở cuối
    
print("Nội dung file:", lines)

# Cleanup (Xóa file giả lập)
import os
os.remove(path)
""")

# =====================================================================
# TẦNG 3: THÍ NGHIỆM TƯƠNG TÁC (Tối thiểu 5)
# =====================================================================
nb.tier_header(3, "Thí nghiệm tương tác")
nb.md("Trong phần này, bạn sẽ làm các bài tập ngắn, hoàn thành đoạn code hoặc sửa lỗi (debug) để kiểm chứng kiến thức.")

nb.experiment(
    name="Thí nghiệm 1: Slicing List",
    task_desc="Lấy 3 phần tử cuối cùng của list `my_list` theo thứ tự đảo ngược. Hãy điền slicing thích hợp vào chỗ trống.",
    code_template="""my_list = [10, 20, 30, 40, 50, 60, 70, 80]
# TODO: Điền công thức slicing thích hợp
result = my_list[___]
print(result)""",
    hint="Bạn có thể lấy 3 phần tử cuối bằng `[-3:]`, sau đó để đảo ngược một list bạn có thể dùng `[::-1]`. Liệu có thể kết hợp cả hai thành `[:-4:-1]` hoặc lấy từng bước không?",
    solution="""my_list = [10, 20, 30, 40, 50, 60, 70, 80]
result = my_list[::-1][:3] # Hoặc my_list[-1:-4:-1]
print(result)""",
    assert_code="assert result == [80, 70, 60], 'Chưa đúng, kết quả cần là [80, 70, 60]'"
)

nb.experiment(
    name="Thí nghiệm 2: Dict Comprehension",
    task_desc="Cho trước một list các từ. Hãy tạo ra một dictionary mapping mỗi từ đến độ dài của từ đó (len), nhưng chỉ cho những từ có độ dài lớn hơn 3.",
    code_template="""words = ['apple', 'bat', 'car', 'banana', 'cat', 'elephant']
# TODO: Hoàn thành dict comprehension
word_lengths = {___: ___ for ___ in words if ___}
print(word_lengths)""",
    hint="Cú pháp: `{key: value for key in collection if condition}`. Ở đây key là từ, value là độ dài, điều kiện là len() > 3.",
    solution="""words = ['apple', 'bat', 'car', 'banana', 'cat', 'elephant']
word_lengths = {word: len(word) for word in words if len(word) > 3}
print(word_lengths)""",
    assert_code="assert word_lengths == {'apple': 5, 'banana': 6, 'elephant': 8}, 'Kết quả không đúng!'"
)

nb.experiment(
    name="Thí nghiệm 3: Dùng set để tìm giao",
    task_desc="Cho danh sách khách hàng mua hàng ngày thứ 1 và ngày thứ 2. Tìm danh sách những khách hàng (không trùng lặp) đã mua ở CẢ HAI NGÀY.",
    code_template="""day1 = ['Alice', 'Bob', 'Charlie', 'Alice', 'David']
day2 = ['Charlie', 'Eve', 'Alice', 'Frank', 'Bob']

# TODO: Tìm những khách hàng mua trong cả hai ngày (dùng set và phép toán giao)
# 1. Chuyển list thành set
# 2. Tìm phần giao của 2 tập hợp
common_customers = ___
print(common_customers)""",
    hint="Dùng `set(list_name)` để tạo tập hợp, sau đó dùng toán tử `&` để lấy giao (intersection).",
    solution="""day1 = ['Alice', 'Bob', 'Charlie', 'Alice', 'David']
day2 = ['Charlie', 'Eve', 'Alice', 'Frank', 'Bob']

common_customers = set(day1) & set(day2)
print(common_customers)""",
    assert_code="assert set(common_customers) == {'Alice', 'Bob', 'Charlie'}, 'Chưa đúng, khách mua cả hai ngày là Alice, Bob, và Charlie'"
)

nb.experiment(
    name="Thí nghiệm 4: Sửa lỗi (Debug) hàm Lambda và Sort",
    task_desc="Đoạn code sau nhằm mục đích sắp xếp một danh sách các tuple `(Tên, Tuổi)` dựa trên TUỔI (tức là phần tử thứ 2). Tuy nhiên, nó đang bị lỗi hoặc chạy sai. Hãy sửa lại.",
    code_template="""people = [('John', 25), ('Jane', 32), ('Dave', 19), ('Alice', 22)]

# TODO: Sửa lại tham số key của hàm sort
people.sort(key=lambda x: x[0]) 
print(people)""",
    hint="`x[0]` đang chỉ đến 'Tên'. Làm sao để chỉ đến 'Tuổi' trong tuple `(Tên, Tuổi)`?",
    solution="""people = [('John', 25), ('Jane', 32), ('Dave', 19), ('Alice', 22)]

people.sort(key=lambda x: x[1]) 
print(people)""",
    assert_code="assert people[0] == ('Dave', 19) and people[-1] == ('Jane', 32), 'Sắp xếp chưa đúng theo tuổi!'"
)

nb.experiment(
    name="Thí nghiệm 5: Hàm với *args",
    task_desc="Viết một hàm `average(*args)` tính trung bình cộng của số lượng bất kỳ các số được truyền vào. Nếu không có số nào, trả về 0.",
    code_template="""# TODO: Định nghĩa hàm average
def average(___):
    if not ___:
        return 0
    return sum(___) / len(___)

print(average(10, 20, 30)) # Kì vọng: 20.0
print(average())           # Kì vọng: 0""",
    hint="Dùng `*args` trong phần định nghĩa tham số. Lúc này `args` sẽ là một tuple bên trong hàm. Tính tổng và chia cho len().",
    solution="""def average(*args):
    if not args:
        return 0
    return sum(args) / len(args)

print(average(10, 20, 30))
print(average())""",
    assert_code="assert average(10, 20, 30) == 20.0 and average() == 0 and average(5) == 5.0, 'Hàm average tính chưa chuẩn'"
)

# =====================================================================
# TẦNG 4: BÀI TẬP THỰC CHIẾN (Tối thiểu 3)
# =====================================================================
nb.tier_header(4, "Bài tập thực chiến")
nb.md("Sử dụng các kiến thức về structures, dicts, lists, comprehensions, và hàm để giải quyết các vấn đề sau. Hãy tự viết code vào các ô bên dưới.")

nb.exercise(
    number=1,
    name="Khởi động: Chuẩn hóa danh sách tên",
    difficulty=1,
    dataset="Không có",
    requirements=[
        "Cho một list tên có chứa nhiều khoảng trắng thừa, viết hoa viết thường lộn xộn, và chứa ký tự lạ (#, ?, !).",
        "Hãy viết một list comprehension (hoặc hàm kết hợp list comprehension) làm sạch danh sách: loại bỏ ký tự đặc biệt, strip() khoảng trắng, và chuyển thành Title Case (chữ cái đầu viết hoa)."
    ],
    rubric=[
        "Chuyển đổi được Title Case đúng (ví dụ: ALICE -> Alice) (2đ)",
        "Loại bỏ được khoảng trắng thừa đầu/cuối chuỗi (1đ)",
        "Loại bỏ các ký tự #, ?, ! thành công (2đ)"
    ]
)
nb.code("""messy_names = ["   alice ", "bOb?!", "  CHARLIE#  ", "dAvid"]
# TODO: Xử lý dữ liệu
import re # Gọi ý: có thể dùng hàm re.sub('[#?!]', '', string) để bỏ ký tự

clean_names = []
print(clean_names)
""")

nb.exercise(
    number=2,
    name="Phân nhóm dữ liệu với Dictionary",
    difficulty=2,
    dataset="Không có",
    requirements=[
        "Bạn có một list các từ. Hãy tạo một dictionary nhóm các từ này theo ĐỘ DÀI của chúng.",
        "Key: Độ dài của từ (int)",
        "Value: List các từ có độ dài bằng Key đó."
    ],
    rubric=[
        "Khởi tạo dictionary chính xác và logic nhóm hoạt động (2đ)",
        "Value trong dict là list các từ (không phải 1 từ duy nhất) (2đ)",
        "Sử dụng `setdefault` hoặc `collections.defaultdict` để làm code ngắn gọn (1đ)"
    ]
)
nb.code("""words_list = ["apple", "bat", "bar", "atom", "book", "car", "elephant", "cat"]
# TODO: Nhóm các từ theo độ dài
# Kỳ vọng kết quả tương tự: {5: ['apple'], 3: ['bat', 'bar', 'car', 'cat'], 4: ['atom', 'book'], 8: ['elephant']}

grouped_words = {}
print(grouped_words)
""")

nb.exercise(
    number=3,
    name="Xử lý dữ liệu văn bản từ File",
    difficulty=3,
    dataset="../pydata-book-3rd-edition/examples/segismundo.txt (giả lập)",
    requirements=[
        "Dùng hàm Python tự động tạo một file văn bản chứa 4-5 dòng thơ hoặc chữ.",
        "Mở file vừa tạo ra để đọc bằng block `with open(...)`.",
        "Sử dụng generator hoặc list comprehension, đọc từng dòng, đếm xem tổng số CÁC TỪ khác nhau (unique words) xuất hiện trong toàn bộ file (không phân biệt hoa/thường).",
        "Gợi ý: Dùng `split()` để tách từ, chuyển `.lower()`, và đẩy vào `set`."
    ],
    rubric=[
        "Đọc file đúng cách với `with open` (1đ)",
        "Tách được từ trên mỗi dòng và chuẩn hóa `.lower()` (2đ)",
        "Dùng cấu trúc `set` hợp lý để đếm số từ unique (2đ)"
    ]
)
nb.code("""# 1. Tạo file text giả lập
import os
file_path = "sample_text.txt"
with open(file_path, "w", encoding="utf-8") as f:
    f.write("Hello world\\n")
    f.write("Python is awesome\\n")
    f.write("Hello Python\\n")

# TODO: 2. Đọc file và tính toán số từ unique

unique_words_count = 0

# Cleanup
if os.path.exists(file_path):
    os.remove(file_path)
""")

# =====================================================================
# TẦNG 5: FLASHCARDS VÀ ĐÁNH GIÁ (Tối thiểu 10)
# =====================================================================
nb.tier_header(5, "Flashcards & Tự đánh giá")

nb.flashcard(1, "List và Tuple khác nhau lớn nhất ở điểm nào?", "List có thể thay đổi (mutable - có thể thêm, sửa, xóa phần tử), Tuple thì không thể thay đổi sau khi tạo (immutable).")
nb.flashcard(2, "Muốn kiểm tra phần tử `x` có trong `list_A` hay không ta dùng toán tử gì? Tốc độ kiểm tra này trong list khác gì trong set/dict?", "Toán tử `x in list_A`. Kiểm tra `in` trên list mất thời gian O(N) (phải duyệt tuần tự), trên set/dict là O(1) (rất nhanh nhờ hash map).")
nb.flashcard(3, "Hàm `zip()` dùng để làm gì?", "Ghép cặp các phần tử của nhiều sequences. Trả về một iterator chứa các tuple. Số tuple tạo ra bằng độ dài của sequence ngắn nhất truyền vào zip.")
nb.flashcard(4, "`dict.keys()` hoặc `dict.values()` trả về list hay trả về một đối tượng view (iterator-like)?", "Chúng trả về dict_keys hoặc dict_values object (view), bạn cần dùng `list(dict.keys())` nếu muốn thực sự có một danh sách cố định.")
nb.flashcard(5, "Nếu muốn cập nhật một dict `A` bằng các cặp key-value từ dict `B`, phương thức nào là tiện nhất?", "`A.update(B)`")
nb.flashcard(6, "Comprehension `[x**2 for x in arr if x % 2 == 0]` làm nhiệm vụ gì?", "Tạo một list mới chứa bình phương của các số *chẵn* có trong mảng `arr`.")
nb.flashcard(7, "Từ khóa `yield` làm gì trong hàm?", "Biến hàm đó thành một Generator. Thay vì return toàn bộ dữ liệu 1 lần, hàm sinh ra (yield) từng giá trị một (lazy), giúp tiết kiệm bộ nhớ khi làm việc với chuỗi dữ liệu lớn.")
nb.flashcard(8, "Biến local và global. Nếu định nghĩa biến trong hàm, biến đó có tồn tại sau khi hàm chạy xong không?", "Không, các biến định nghĩa trong hàm (local variable) sẽ bị hủy sau khi hàm thực thi xong (trừ khi dùng từ khóa global).")
nb.flashcard(9, "Toán tử bóc tách `*` trong function args (ví dụ `*args`) dùng để làm gì?", "Nó gộp tất cả các đối số vị trí dư thừa (positional arguments) lại vào chung 1 Tuple tên là `args`.")
nb.flashcard(10, "Tại sao nên dùng `with open(...)` thay vì tự gọi `f.open()` rồi `f.close()`?", "Khối `with` bảo đảm tài nguyên file (file handle) sẽ LUÔN ĐƯỢC TỰ ĐỘNG ĐÓNG an toàn sau khi ra khỏi khối lệnh, ngay cả khi xảy ra Exception bên trong khối. Giúp tránh leak tài nguyên.")

nb.checklist("Tôi đã nắm được", [
    "Khác biệt giữa cấu trúc dữ liệu Mutable (list, dict, set) và Immutable (tuple, string, int)",
    "Các hàm tích hợp như enumerate(), zip(), sorted()",
    "Viết List / Set / Dict Comprehensions cơ bản",
    "Định nghĩa hàm, xử lý tham số *args, **kwargs và hàm vô danh lambda",
    "Sử dụng try / except để bắt lỗi cơ bản",
    "Đọc ghi file an toàn với khối `with`"
])

nb.save(r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\ch03_active.ipynb")
nb.summary()
