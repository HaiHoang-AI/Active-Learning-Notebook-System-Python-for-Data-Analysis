import sys
sys.path.insert(0, r"c:\Users\ADMIN\Desktop\Python for DA\active_learning")
from notebook_helper import NotebookBuilder

nb = NotebookBuilder()

# ==============================================================================
# HEADER
# ==============================================================================
nb.md("""# 📚 Chương 4: NumPy - Mảng và Tính toán Vector hóa

**Nguồn:** Python for Data Analysis, 3rd Edition — Wes McKinney  
**Thời gian ước tính:** 3 buổi × 60 phút

---

## 🎯 Mục tiêu học tập

Sau chương này, bạn sẽ:
- Hiểu được lợi thế hiệu suất của `ndarray` so với Python list thông thường.
- Biết cách tạo, thao tác và truy xuất dữ liệu từ mảng 1D, 2D, 3D.
- Sử dụng thành thạo các kỹ thuật Indexing: Slicing, Boolean Indexing, Fancy Indexing.
- Thực hiện các phép toán trên mảng (vectorization) mà không cần dùng vòng lặp `for`.
- Nắm vững các thao tác xử lý dữ liệu với `np.where`, các hàm thống kê và logic tập hợp.
- Có khả năng xử lý đại số tuyến tính cơ bản và mô phỏng (ví dụ: Random Walk).
""")

# ==============================================================================
# TIER 1: LÝ THUYẾT
# ==============================================================================
nb.tier_header(1, "Lý thuyết cốt lõi")

nb.md("""### 1. Tại sao lại là NumPy?
NumPy (Numerical Python) là xương sống của hệ sinh thái phân tích dữ liệu trong Python. Khái niệm cốt lõi của nó là **`ndarray`** (N-dimensional array) - một cấu trúc dữ liệu mảng đa chiều nhanh và linh hoạt.

**Sự khác biệt với Python List:**
| Đặc điểm | Python List | NumPy `ndarray` |
|----------|-------------|-----------------|
| Kiểu dữ liệu | Chứa bất kỳ kiểu nào (mixed) | Phải cùng một kiểu (homogeneous) |
| Hiệu suất | Chậm khi tính toán lớn | Rất nhanh (được viết bằng C) |
| Tính toán | Phải dùng vòng lặp `for` | Hỗ trợ tính toán vector hóa (Vectorization) |

### 2. Kỹ thuật Indexing (Trích xuất dữ liệu)
- **Slicing (`:`):** Tạo ra một *view* (góc nhìn) của dữ liệu. Nếu bạn thay đổi view, mảng gốc sẽ thay đổi (để tiết kiệm bộ nhớ).
- **Boolean Indexing:** Dùng mảng True/False để lọc dữ liệu. Rất mạnh mẽ khi kết hợp với các toán tử `&` (and), `|` (or), `~` (not).
- **Fancy Indexing:** Truyền một list các chỉ mục (index) để lấy ra các dòng/cột theo thứ tự mong muốn. Khác với slicing, nó luôn tạo ra một *bản sao* (copy).

### 3. Vectorization (Tính toán vector hóa)
Thay vì duyệt qua từng phần tử, bạn thực hiện phép toán trực tiếp trên toàn bộ mảng. NumPy sẽ chuyển việc duyệt phần tử xuống mức ngôn ngữ C, giúp mã ngắn gọn và chạy nhanh hơn hàng chục lần.

### 4. Bảng thuật ngữ
- **Vectorization:** Tính toán trực tiếp trên mảng thay vì dùng vòng lặp.
- **Broadcasting:** Cơ chế giúp NumPy tính toán các mảng có kích thước khác nhau.
- **ufunc (Universal function):** Các hàm thực hiện phép toán trên từng phần tử (ví dụ: `np.exp`, `np.sqrt`).
- **View vs Copy:** Slicing trả về view (chia sẻ bộ nhớ), Fancy indexing trả về copy (vùng nhớ mới).
""")

# ==============================================================================
# TIER 2: CODE MINH HỌA
# ==============================================================================
nb.tier_header(2, "Code minh họa")

nb.md("""### 1. So sánh tốc độ: NumPy vs Python List
Chúng ta sẽ xem NumPy nhanh hơn list thông thường như thế nào khi tính toán với 1 triệu phần tử.""")

nb.code("""import numpy as np

# Tạo dữ liệu
my_arr = np.arange(1_000_000)
my_list = list(range(1_000_000))

print("Thời gian nhân đôi NumPy array:")
%timeit my_arr2 = my_arr * 2

print("\\nThời gian nhân đôi Python list:")
%timeit my_list2 = [x * 2 for x in my_list]
""")

nb.md("""### 2. Khởi tạo mảng và các thuộc tính cơ bản
`ndarray` có các thuộc tính quan trọng: `shape` (kích thước), `ndim` (số chiều), và `dtype` (kiểu dữ liệu).""")

nb.code("""# Khởi tạo mảng từ list
data = [[1, 2, 3], [4, 5, 6]]
arr2d = np.array(data)

print("Mảng 2D:\\n", arr2d)
print("Số chiều (ndim):", arr2d.ndim)
print("Kích thước (shape):", arr2d.shape)
print("Kiểu dữ liệu (dtype):", arr2d.dtype)

# Các hàm khởi tạo thông dụng
print("\\nMảng toàn số 0:\\n", np.zeros((2, 3)))
print("Mảng rỗng (giá trị rác):\\n", np.empty((2, 2)))
print("Dãy số tương tự range:\\n", np.arange(5))
""")

nb.md("""### 3. Indexing & Slicing: Cẩn thận với View!
Khi bạn slice một mảng, dữ liệu không được copy. Thay đổi trên slice sẽ làm thay đổi mảng gốc. Nếu muốn copy, bạn phải dùng `.copy()`.""")

nb.code("""arr = np.arange(10)
print("Mảng gốc:", arr)

# Slice từ vị trí 5 đến 7
arr_slice = arr[5:8]
print("Slice:", arr_slice)

# Đổi giá trị trên slice
arr_slice[:] = 99
print("Mảng gốc sau khi đổi slice:", arr) # Mảng gốc ĐÃ BỊ THAY ĐỔI!

# Nếu muốn tách biệt, hãy dùng .copy()
arr_copy = arr[5:8].copy()
arr_copy[:] = 0
print("Mảng gốc sau khi đổi copy:", arr) # Mảng gốc giữ nguyên
""")

nb.md("""### 4. Boolean Indexing
Rất hữu ích để lọc dữ liệu dựa trên điều kiện của một mảng khác.""")

nb.code("""names = np.array(["Bob", "Joe", "Will", "Bob", "Will", "Joe", "Joe"])
# Dữ liệu ngẫu nhiên giả lập (7 dòng tương ứng với 7 cái tên, 4 cột)
rng = np.random.default_rng(seed=12345)
data = rng.standard_normal((7, 4))

print("Tên:", names)
print("Mảng boolean tìm Bob:", names == "Bob")

# Dùng mảng boolean để lấy ra các dòng của Bob
print("\\nDữ liệu của Bob:\\n", data[names == "Bob"])

# Kết hợp điều kiện bằng | (OR) hoặc & (AND)
mask = (names == "Bob") | (names == "Will")
print("\\nDữ liệu của Bob hoặc Will:\\n", data[mask])

# Lọc giá trị âm thành 0
data[data < 0] = 0
print("\\nSau khi thay số âm bằng 0:\\n", data)
""")

nb.md("""### 5. `np.where`: Thay thế if-else
Hàm `np.where(condition, x, y)` tương đương với `x if condition else y` nhưng hoạt động song song trên toàn mảng.""")

nb.code("""arr = rng.standard_normal((4, 4))
print("Mảng ban đầu:\\n", arr)

# Nếu phần tử > 0 thì đổi thành 1, ngược lại đổi thành -1
result = np.where(arr > 0, 1, -1)
print("\\nSau khi dùng np.where:\\n", result)
""")

nb.md("""### 6. Các phương thức toán học và thống kê
NumPy cung cấp các hàm thống kê tính trên toàn mảng hoặc theo từng trục (axis). `axis=0` là theo cột, `axis=1` là theo dòng.""")

nb.code("""arr = rng.standard_normal((5, 4))
print("Mean của toàn mảng:", arr.mean())
print("Tổng của toàn mảng:", arr.sum())

# Tính theo trục (axis)
print("Mean theo từng cột (axis=0):", arr.mean(axis=0))
print("Tổng theo từng dòng (axis=1):", arr.sum(axis=1))

# Cộng dồn (cumulative sum)
arr_1d = np.array([0, 1, 2, 3, 4, 5, 6, 7])
print("Cộng dồn:", arr_1d.cumsum())
""")

# ==============================================================================
# TIER 3: THÍ NGHIỆM TƯƠNG TÁC
# ==============================================================================
nb.tier_header(3, "Thí nghiệm tương tác")
nb.md("Hoàn thành các đoạn code sau để rèn luyện tư duy thao tác mảng.")

nb.experiment(
    name="1. Slicing Mảng 2D",
    task_desc="Lấy ra góc phần tư phía trên bên phải của mảng 2D kích thước 4x4.",
    code_template="""import numpy as np
arr2d = np.arange(16).reshape(4, 4)
# TODO: Lấy 2 dòng đầu và 2 cột cuối
top_right = ___
print(top_right)""",
    hint="Dùng cú pháp `arr2d[row_start:row_end, col_start:col_end]`",
    solution="top_right = arr2d[:2, 2:]",
    assert_code="assert top_right.shape == (2, 2) and top_right[0, 0] == 2"
)

nb.experiment(
    name="2. Dự đoán kích thước (shape)",
    task_desc="Bạn có mảng `arr` kích thước (3, 4, 5). Bạn tính `arr.sum(axis=1)`. Output shape sẽ là bao nhiêu?",
    code_template="""# Không cần code, chỉ cần điền vào chuỗi kết quả (ví dụ: "(3, 5)")
predicted_shape = "___" """,
    hint="Khi sum dọc theo `axis=1`, chiều số 1 (kích thước 4) sẽ bị triệt tiêu, giữ lại chiều 0 và 2.",
    solution='predicted_shape = "(3, 5)"',
    assert_code='assert predicted_shape.replace(" ", "") == "(3,5)"'
)

nb.experiment(
    name="3. Cấu trúc lại mảng (Refactor)",
    task_desc="Đoạn code sau tính tổng các phần tử dương dùng vòng lặp, chạy rất chậm trên mảng lớn. Hãy viết lại bằng NumPy vectorization.",
    code_template="""import numpy as np
arr = np.random.randn(1000)

# Code cũ (chậm)
total = 0
for x in arr:
    if x > 0:
        total += x
        
# TODO: Viết lại chỉ bằng 1 dòng dùng NumPy
total_fast = ___
""",
    hint="Kết hợp Boolean indexing `arr[arr > 0]` và phương thức `.sum()`",
    solution="total_fast = arr[arr > 0].sum()",
    assert_code="assert np.isclose(total, total_fast)"
)

nb.experiment(
    name="4. Fancy Indexing",
    task_desc="Hoán đổi cột 0 và cột 2 của một mảng 2D.",
    code_template="""import numpy as np
arr = np.arange(9).reshape(3, 3)
# TODO: Sử dụng Fancy Indexing để đổi chỗ cột 0 và 2. (Gợi ý: truyền list index các cột theo thứ tự [2, 1, 0])
swapped_arr = ___
print(swapped_arr)""",
    hint="Dùng cú pháp `arr[:, [col_idx1, col_idx2, col_idx3]]`",
    solution="swapped_arr = arr[:, [2, 1, 0]]",
    assert_code="assert swapped_arr[0, 0] == 2 and swapped_arr[0, 2] == 0"
)

nb.experiment(
    name="5. Logic Tập hợp (Set Logic)",
    task_desc="Tìm những giá trị chung giữa hai mảng `x` và `y`.",
    code_template="""import numpy as np
x = np.array([1, 2, 3, 4, 5])
y = np.array([3, 4, 5, 6, 7])
# TODO: Dùng hàm np.intersect1d để tìm phần giao
common_values = ___
print(common_values)""",
    hint="Xem tài liệu về `np.intersect1d(array1, array2)`",
    solution="common_values = np.intersect1d(x, y)",
    assert_code="assert list(common_values) == [3, 4, 5]"
)


# ==============================================================================
# TIER 4: BÀI TẬP THỰC CHIẾN
# ==============================================================================
nb.tier_header(4, "Bài tập thực chiến")
nb.md("""Trong phần này, chúng ta sẽ ứng dụng NumPy để xử lý tập dữ liệu **House Prices** (Giá nhà).
Mặc dù thông thường ta sẽ dùng pandas để đọc CSV, nhưng ở bài này ta sẽ thực hành load dữ liệu trực tiếp thành numpy array để hiểu rõ bản chất.

**Lưu ý:** Bạn cần tải file `train.csv` từ cuộc thi Kaggle [House Prices - Advanced Regression Techniques](https://www.kaggle.com/c/house-prices-advanced-regression-techniques/data) và đặt vào thư mục `../datasets/kaggle/`.
""")

nb.exercise(
    number=1,
    name="Đọc và làm sạch dữ liệu cơ bản",
    difficulty=2,
    dataset="Kaggle House Prices (train.csv)",
    requirements=[
        "Sử dụng numpy.genfromtxt để đọc cột 'LotArea' (cột số 4, 0-indexed) và 'SalePrice' (cột cuối cùng) từ file CSV. Bỏ qua dòng header.",
        "Xử lý các giá trị NaN (nếu có) bằng cách loại bỏ các dòng chứa NaN."
    ],
    rubric=[
        "Đọc đúng 2 cột bằng genfromtxt, skip_header=1 (3 điểm)",
        "Sử dụng boolean indexing với np.isnan để loại bỏ dữ liệu thiếu (2 điểm)"
    ]
)
nb.code("""import numpy as np
# TODO: Bài tập 1
# data = np.genfromtxt('../datasets/kaggle/train.csv', delimiter=',', skip_header=1, usecols=(4, -1))
# lot_area = data[:, 0]
# sale_price = data[:, 1]
# ...""")

nb.exercise(
    number=2,
    name="Phân tích thống kê giá nhà",
    difficulty=2,
    dataset="Kaggle House Prices",
    requirements=[
        "Tính giá nhà trung bình, trung vị (median), và độ lệch chuẩn (std).",
        "Có bao nhiêu căn nhà có giá lớn hơn mức giá trung bình?",
        "Tính tỷ lệ phần trăm (số lượng/tổng số) các căn nhà có giá lớn hơn giá trung bình."
    ],
    rubric=[
        "Sử dụng đúng các hàm .mean(), np.median(), .std() (2 điểm)",
        "Dùng boolean indexing để đếm (2 điểm)",
        "Tính tỷ lệ phần trăm đúng đắn (1 điểm)"
    ]
)
nb.code("# TODO: Bài tập 2\n")

nb.exercise(
    number=3,
    name="Phân loại diện tích (np.where)",
    difficulty=3,
    dataset="Kaggle House Prices",
    requirements=[
        "Tạo một mảng chuỗi (hoặc số) phân loại diện tích đất (LotArea):",
        "Nếu diện tích > 10000, gán là 'Large'",
        "Ngược lại, gán là 'Normal'",
        "Tính giá nhà trung bình cho nhóm 'Large' và nhóm 'Normal' xem nhóm nào đắt hơn."
    ],
    rubric=[
        "Sử dụng np.where đúng cú pháp (3 điểm)",
        "Dùng boolean indexing dựa trên mảng phân loại để tính mean (2 điểm)"
    ]
)
nb.code("# TODO: Bài tập 3\n")


# ==============================================================================
# TIER 5: FLASHCARDS
# ==============================================================================
nb.tier_header(5, "Kiểm tra kiến thức & Tổng kết")

nb.flashcard(1, "Slicing một mảng NumPy trả về một bản copy (bản sao) hay một view (góc nhìn)?", "Trả về một View. Điều này có nghĩa thay đổi trên slice sẽ làm thay đổi mảng gốc. Để tạo bản sao, phải gọi rõ hàm `.copy()`.")
nb.flashcard(2, "Khởi tạo mảng bằng `np.empty()` sẽ chứa những giá trị gì?", "Nó sẽ chứa các giá trị rác (garbage values) ngẫu nhiên đang tồn tại trên vùng nhớ đó, chứ không phải là mảng toàn số 0.")
nb.flashcard(3, "Để lấy ra các phần tử ở vị trí 1, 3, 5 của mảng 1D tên `arr`, ta viết code như thế nào?", "Dùng Fancy Indexing: `arr[[1, 3, 5]]`")
nb.flashcard(4, "Biểu thức `arr.shape` trả về kết quả kiểu dữ liệu gì?", "Trả về một tuple đại diện cho kích thước các chiều.")
nb.flashcard(5, "Để lọc các số âm trong mảng `arr` và thay chúng bằng 0, viết code thế nào?", "`arr[arr < 0] = 0` hoặc `np.where(arr < 0, 0, arr)`")
nb.flashcard(6, "Phương thức nào dùng để chuyển vị (transpose) một ma trận 2D?", "Dùng thuộc tính `.T` hoặc hàm `np.transpose()`")
nb.flashcard(7, "Toán tử `*` giữa 2 mảng NumPy cùng kích thước sẽ thực hiện phép nhân ma trận hay nhân từng phần tử (element-wise)?", "Sẽ thực hiện nhân từng phần tử (element-wise). Để nhân ma trận, cần dùng `np.dot(a, b)` hoặc toán tử `@`.")
nb.flashcard(8, "Nếu `a` có shape (4,3) và `b` có shape (4,3). `a > b` sẽ trả về cái gì?", "Trả về một mảng boolean kích thước (4,3) chứa kết quả so sánh tại từng vị trí tương ứng.")
nb.flashcard(9, "Toán tử logic nào tương ứng với AND, OR, NOT khi làm việc với mảng boolean NumPy?", "Sử dụng các toán tử bitwise: `&` (AND), `|` (OR), `~` (NOT). Không được dùng các từ khóa `and`, `or`, `not` của Python.")
nb.flashcard(10, "Làm thế nào để sinh một mảng 3x3 chứa các số thực ngẫu nhiên phân phối chuẩn?", "Dùng `np.random.default_rng().standard_normal((3, 3))` hoặc hàm cũ `np.random.randn(3, 3)`.")

nb.checklist("Tôi đã nắm vững các khái niệm", [
    "Sự khác biệt hiệu suất giữa list và ndarray",
    "Các cách khởi tạo mảng (array, arange, zeros, empty)",
    "Bản chất của Slicing (View) và Fancy Indexing (Copy)",
    "Cách dùng mảng Boolean để lọc dữ liệu (Boolean Indexing)",
    "Tính toán vector hóa thay vì vòng lặp for",
    "Sử dụng np.where để thay thế luồng if-else",
    "Sử dụng các hàm toán học, thống kê cơ bản"
])

nb.save(r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\ch04_active.ipynb")
nb.summary()
