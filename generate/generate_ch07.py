import sys
import os

sys.path.insert(0, r"c:\Users\ADMIN\Desktop\Python for DA\active_learning")
from notebook_helper import NotebookBuilder

nb = NotebookBuilder()

# ==========================================
# HEADER
# ==========================================
nb.md("""# 📚 Chương 7: Làm sạch và Chuẩn bị Dữ liệu (Data Cleaning and Preparation)

**Nguồn:** Python for Data Analysis, 3rd Edition — Wes McKinney  
**Thời gian ước tính:** 3 buổi × 60 phút

---

## 🎯 Mục tiêu học tập

Sau chương này, bạn sẽ:
- Hiểu được cách xử lý dữ liệu bị thiếu (missing data) hiệu quả.
- Biết cách chuyển đổi dữ liệu: loại bỏ trùng lặp, ánh xạ, thay thế, đổi tên và rời rạc hóa.
- Làm quen với các kiểu dữ liệu mở rộng (Extension Data Types) trong pandas.
- Thao tác thành thạo với chuỗi (string) bằng các phương thức của Python, Regex và các hàm chuỗi trong pandas (vectorized string functions).
- Áp dụng các kỹ thuật trên vào bộ dữ liệu thực tế (như Titanic).""")


# ==========================================
# TẦNG 1 & 2: LÝ THUYẾT VÀ CODE MINH HỌA
# ==========================================

# 1. Xử lý Dữ liệu bị thiếu (Handling Missing Data)
nb.tier_header(1, "1. Xử lý Dữ liệu bị thiếu (Handling Missing Data)")
nb.md("""### 1.1 Nhận diện và Loại bỏ dữ liệu thiếu
Dữ liệu thực tế thường xuyên bị khuyết. pandas sử dụng `NaN` (Not a Number) hoặc `None` để biểu diễn dữ liệu thiếu đối với kiểu float/object. Gần đây, pandas bổ sung `pd.NA` cho các kiểu dữ liệu mở rộng.

- `isna()`, `notna()`: Nhận diện dữ liệu thiếu.
- `dropna()`: Loại bỏ các dòng (hoặc cột) chứa giá trị thiếu. 
  - Tham số `how='all'`: chỉ xóa nếu TẤT CẢ giá trị đều thiếu.
  - Tham số `thresh=N`: giữ lại dòng nếu có ít nhất N giá trị hợp lệ.""")

nb.code("""import pandas as pd
import numpy as np

# Tạo một DataFrame chứa dữ liệu thiếu
df = pd.DataFrame([[1., 6.5, 3.], 
                   [1., np.nan, np.nan],
                   [np.nan, np.nan, np.nan], 
                   [np.nan, 6.5, 3.]])

print("DataFrame ban đầu:")
display(df)

# Xóa các dòng có CHỨA bất kỳ giá trị NaN nào (mặc định)
print("\\n1. dropna() mặc định:")
display(df.dropna())

# Chỉ xóa dòng nếu TẤT CẢ các cột đều là NaN
print("\\n2. dropna(how='all'):")
display(df.dropna(how='all'))

# Giữ lại dòng nếu có ít nhất 2 giá trị KHÔNG phải NaN
print("\\n3. dropna(thresh=2):")
display(df.dropna(thresh=2))""")

nb.md("""### 1.2 Điền dữ liệu thiếu (Filling Missing Data)
Thay vì xóa, ta có thể "điền" (impute) dữ liệu bị thiếu bằng `fillna()`.
- Điền một hằng số (vd: 0).
- Điền bằng một dictionary (mỗi cột một giá trị khác nhau).
- Điền bằng phương pháp `ffill` (forward fill - lấy giá trị liền trước) hoặc `bfill` (backward fill - lấy giá trị liền sau).
- Điền bằng giá trị trung bình (`mean()`), trung vị (`median()`).""")

nb.code("""# Điền bằng hằng số 0
print("1. Điền bằng 0:")
display(df.fillna(0))

# Điền các cột khác nhau với các giá trị khác nhau
print("\\n2. Điền cột 1 là 0.5, cột 2 là 0:")
display(df.fillna({1: 0.5, 2: 0}))

# Dùng mean của mỗi cột để điền
print("\\n3. Điền bằng giá trị trung bình của từng cột:")
display(df.fillna(df.mean()))""")


# 2. Data Transformation
nb.tier_header(1, "2. Chuyển đổi Dữ liệu (Data Transformation)")
nb.md("""### 2.1 Loại bỏ dữ liệu trùng lặp
Sử dụng `duplicated()` để trả về một boolean Series cho biết dòng có trùng không, và `drop_duplicates()` để trả về DataFrame đã xóa dòng trùng. Ta có thể chỉ định kiểm tra trùng trên một nhóm cột cụ thể (`subset`).""")

nb.code("""data = pd.DataFrame({"k1": ["one", "two"] * 3 + ["two"],
                     "k2": [1, 1, 2, 3, 3, 4, 4]})
display(data)

# Kiểm tra dòng trùng lặp (trùng hoàn toàn cả 2 cột)
print("Dòng trùng lặp:\\n", data.duplicated().values)

# Xóa dòng trùng lặp
print("\\nSau khi drop_duplicates():")
display(data.drop_duplicates())

# Chỉ xét trùng trên cột 'k1' và giữ lại giá trị xuất hiện cuối cùng
print("\\nTrùng trên cột 'k1', giữ dòng cuối:")
display(data.drop_duplicates(subset=["k1"], keep="last"))""")

nb.md("""### 2.2 Biến đổi qua ánh xạ (map) và Thay thế (replace)
- **`map()`**: Thường dùng trên một Series để biến đổi giá trị dựa trên một dictionary hoặc một function.
- **`replace()`**: Tiện lợi hơn khi muốn thay thế các giá trị cụ thể (thường dùng cho data cleaning như thay `-999` bằng `NaN`).""")

nb.code("""# Sử dụng map để tạo cột mới
data = pd.DataFrame({
    "food": ["bacon", "pulled pork", "pastrami", "nova lox"],
    "ounces": [4, 3, 6, 6]
})
meat_to_animal = {
  "bacon": "pig", "pulled pork": "pig", 
  "pastrami": "cow", "nova lox": "salmon"
}

# TẠI SAO: Rất hữu ích để nhóm/phân loại dữ liệu thành cấp bậc cao hơn
data["animal"] = data["food"].map(meat_to_animal)
display(data)

# Sử dụng replace để xử lý outlier/dữ liệu rác
s = pd.Series([1., -999., 2., -999., -1000., 3.])
# Thay -999 và -1000 thành NaN
s_clean = s.replace([-999, -1000], np.nan)
print("\\nSeries sau khi replace:\\n", s_clean.values)""")

nb.md("""### 2.3 Rời rạc hóa (Discretization) và Binning
Khi có biến liên tục (như tuổi, thu nhập), ta thường muốn chia chúng thành các "thùng" (bins).
- **`pd.cut`**: Chia bin dựa trên các mốc (edges) cho trước.
- **`pd.qcut`**: Chia bin dựa trên phân vị (quantiles) - đảm bảo mỗi bin có số lượng phần tử tương đương nhau.""")

nb.code("""ages = [20, 22, 25, 27, 21, 23, 37, 31, 61, 45, 41, 32]
# Định nghĩa các mốc chia bin
bins = [18, 25, 35, 60, 100]
group_names = ["Youth", "YoungAdult", "MiddleAged", "Senior"]

# TẠI SAO: Giúp nhóm dữ liệu liên tục thành phân khúc để phân tích (vd: tuổi -> độ tuổi)
age_categories = pd.cut(ages, bins, labels=group_names)
print("Kết quả chia bin (pd.cut):")
print(age_categories.value_counts())

# pd.qcut: Chia thành 4 phần tư (quartiles), mỗi phần có số lượng gần bằng nhau
data = np.random.standard_normal(1000)
quartiles = pd.qcut(data, 4, precision=2)
print("\\nKết quả chia theo phân vị (pd.qcut):")
print(quartiles.value_counts())""")

# 3. Extension Data Types
nb.tier_header(1, "3. Các Kiểu dữ liệu Mở rộng (Extension Data Types)")
nb.md("""Lịch sử của pandas dùng kiểu dữ liệu NumPy (`float64`, `int64`, `object`). Tuy nhiên, NumPy không hỗ trợ tốt giá trị khuyết (missing) cho kiểu integer và boolean (ép kiểu int thành float).
pandas ra mắt Extension Types:
- `Int64`, `Float64`, `boolean`, `string`: Hỗ trợ `pd.NA`.
Chú ý: Chữ cái đầu viết hoa (vd: `Int64` khác `int64`).""")

nb.code("""# Series kiểu int thông thường sẽ thành float nếu có None
s_old = pd.Series([1, 2, 3, None])
print("Kiểu cũ:\\n", s_old.dtype)

# Dùng Extension type 'Int64'
s_new = pd.Series([1, 2, 3, None], dtype="Int64")
print("\\nKiểu mới:\\n", s_new)
print("Khuyết dùng kí hiệu:", s_new[3])""")

# 4. String Manipulation
nb.tier_header(1, "4. Thao tác Chuỗi (String Manipulation)")
nb.md("""Làm sạch dữ liệu text là bước không thể thiếu. pandas cung cấp vectorization cho các hàm chuỗi thông qua `.str.`.
Thay vì phải dùng vòng lặp, ta có thể thao tác trên toàn bộ cột:
- `.str.contains()`: Kiểm tra chứa chuỗi/regex.
- `.str.extract()`: Trích xuất dựa trên regex.
- `.str.upper()`, `.str.lower()`, `.str.strip()`...""")

nb.code("""data = pd.Series(["Dave_dave@google.com", "Steve_steve@gmail.com", 
                  "Rob_rob@gmail.com", pd.NA], dtype="string")

# TẠI SAO: Vectorized string functions tự động bỏ qua (xử lý an toàn) các giá trị NaN/NA
print("Có chứa 'gmail' không?")
display(data.str.contains("gmail"))

# Tách chuỗi
print("\\nTách chuỗi theo dấu '_':")
display(data.str.split("_", expand=True))""")

nb.md("""### 4.1 Regular Expressions (Biểu thức chính quy)
Python có module `re` tích hợp sẵn dùng cho pattern matching, chia cắt, và tìm kiếm.
- `re.split`: Cắt chuỗi theo mẫu.
- `re.findall`: Tìm tất cả các đoạn khớp mẫu.
Khi kết hợp regex với `.str` của pandas, hiệu năng làm sạch văn bản sẽ cực kỳ mạnh mẽ.""")

nb.code("""import re

text = "foo    bar\\t baz  \\tqux"
# TẠI SAO: Đôi khi khoảng trắng không đều đặn (gồm cả dấu cách, tab), 
# regex '\\s+' giúp cắt chuỗi theo một hoặc nhiều khoảng trắng bất kỳ.
print("Cắt bằng regex:")
print(re.split(r"\s+", text))

# Sử dụng regex với pandas str
data_str = pd.Series(["apple", "banana", "cherry123"])
print("\\nTrích xuất các số trong chuỗi:")
display(data_str.str.extract(r'(\d+)'))""")


# ==========================================
# TẦNG 3: THÍ NGHIỆM TƯƠNG TÁC
# ==========================================
nb.tier_header(2, "🧪 Thí nghiệm Tương tác")

nb.experiment(
    name="Thí nghiệm 1: Điền dữ liệu thiếu có chọn lọc (Fill-in-the-blank)",
    task_desc="Điền giá trị bị thiếu. Với cột 'A', điền bằng trung bình cột. Với cột 'B', điền bằng hằng số 0.",
    code_template="""import pandas as pd
import numpy as np

df = pd.DataFrame({'A': [1, np.nan, 3, 5], 'B': [np.nan, 2, 2, np.nan]})
# TODO: Điền vào chỗ trống ___
fill_values = {___: ___, ___: ___}
result = df.fillna(fill_values)
print(result)""",
    hint="Tạo dictionary chứa tên cột làm key và giá trị cần điền làm value.",
    solution="""fill_values = {'A': df['A'].mean(), 'B': 0}
result = df.fillna(fill_values)""",
    assert_code="assert result.loc[1, 'A'] == 3.0 and result.loc[0, 'B'] == 0.0"
)

nb.experiment(
    name="Thí nghiệm 2: Lọc ngoại lai (Outliers) (Debug Challenge)",
    task_desc="Đoạn code sau cố gắng lọc các dòng có giá trị tuyệt đối > 3 trên BẤT KỲ cột nào, nhưng đang bị lỗi. Hãy tìm và sửa.",
    code_template="""df = pd.DataFrame(np.random.randn(1000, 3))
df.iloc[5, 0] = 5.5
df.iloc[10, 1] = -4.2

# BUG: Đoạn code này chỉ trả về True/False mask chứ không phải DataFrame đã lọc
# result = (df.abs() > 3).any(1)

# TODO: Sửa lại để lấy ra DataFrame chứa các dòng ngoại lai
result = ___
print(result)""",
    hint="Hãy dùng Boolean indexing: df[mask]",
    solution="""result = df[(df.abs() > 3).any(axis=1)]""",
    assert_code="assert len(result) >= 2"
)

nb.experiment(
    name="Thí nghiệm 3: Rời rạc hóa (Predict Output)",
    task_desc="Dự đoán số lượng phần tử thuộc bin 'Medium' trong đoạn code sau.",
    code_template="""s = pd.Series([5, 15, 25, 35, 45, 55])
bins = [0, 20, 40, 60]
labels = ['Low', 'Medium', 'High']
categories = pd.cut(s, bins, labels=labels)

# Dự đoán số đếm của 'Medium'?
prediction = ___  # Điền số nguyên vào đây
""",
    hint="'Medium' là khoảng từ 20 đến 40. Các số nào trong Series rơi vào khoảng này?",
    solution="""prediction = 2""",
    assert_code="assert prediction == 2"
)

nb.experiment(
    name="Thí nghiệm 4: Làm sạch chuỗi (Refactor)",
    task_desc="Viết lại đoạn code dùng vòng lặp sau bằng `.str` (Vectorized String) của pandas.",
    code_template="""s = pd.Series(['  Apple ', ' Banana ', 'Cherry  '])
# Code cũ:
old_result = s.apply(lambda x: x.strip().upper())

# TODO: Dùng .str của Series
new_result = ___
""",
    hint="Bạn có thể nối tiếp các hàm (method chaining) như .str.strip().str.upper()",
    solution="""new_result = s.str.strip().str.upper()""",
    assert_code="assert (new_result == old_result).all()"
)

nb.experiment(
    name="Thí nghiệm 5: Dummy Variables (Fill-in-the-blank)",
    task_desc="Tạo biến giả (one-hot encoding) cho cột 'Color', và nối vào dataframe ban đầu.",
    code_template="""df = pd.DataFrame({'ID': [1, 2, 3], 'Color': ['Red', 'Blue', 'Red']})

# TODO: Hoàn thành code
dummies = pd.get_dummies(___, prefix='Col')
result = df[['ID']].join(___)
print(result)""",
    hint="Hàm get_dummies dùng trên cột 'Color'. Sau đó nối df[['ID']] với dummies.",
    solution="""dummies = pd.get_dummies(df['Color'], prefix='Col')
result = df[['ID']].join(dummies)""",
    assert_code="assert 'Col_Red' in result.columns"
)


# ==========================================
# TẦNG 4: BÀI TẬP THỰC CHIẾN
# ==========================================
nb.tier_header(2, "🏋️ Bài tập Thực chiến")

nb.exercise(
    number=1,
    name="Làm sạch dữ liệu cơ bản",
    difficulty=1,
    dataset="Titanic",
    requirements=[
        "Tạo một DataFrame với các cột Age bị thiếu vài chỗ, và Sex.",
        "Điền giá trị thiếu của Age bằng trung vị (median).",
        "Thay thế giá trị cột Sex ('male', 'female') thành (1, 0)."
    ],
    rubric=[
        "Điền NA chính xác bằng median (5đ)",
        "Dùng replace/map đúng cho cột Sex (5đ)"
    ]
)
nb.code("""# TODO: Viết code cho Bài tập 1 tại đây
import pandas as pd
import numpy as np

# Mock data
df = pd.DataFrame({
    'Age': [22, np.nan, 28, np.nan, 35],
    'Sex': ['male', 'female', 'female', 'male', 'male']
})
""")

nb.exercise(
    number=2,
    name="Rút trích thông tin từ chuỗi",
    difficulty=2,
    dataset="Titanic (Name column)",
    requirements=[
        "Cột Name trong Titanic có dạng 'Braund, Mr. Owen Harris'.",
        "Dùng pandas `.str.extract()` với regex để trích xuất Title (Mr, Mrs, Miss, Master...) vào một cột mới 'Title'.",
        "Gợi ý regex: `([A-Za-z]+)\\.` (Lấy các chữ cái liên tiếp trước dấu chấm)."
    ],
    rubric=[
        "Viết đúng regex (5đ)",
        "Sử dụng thành công str.extract và tạo cột mới (5đ)"
    ]
)
nb.code("""# TODO: Viết code cho Bài tập 2 tại đây
df_names = pd.DataFrame({
    'Name': ['Braund, Mr. Owen Harris', 
             'Cumings, Mrs. John Bradley (Florence Briggs Thayer)', 
             'Heikkinen, Miss. Laina']
})
""")

nb.exercise(
    number=3,
    name="Kết hợp nhiều kỹ thuật (Mastery)",
    difficulty=3,
    dataset="Tổng hợp",
    requirements=[
        "Bạn có một Series điểm thi của sinh viên: [45, 85, 92, np.nan, 76, 59, np.nan].",
        "Bước 1: Bỏ các giá trị NaN.",
        "Bước 2: Chia bin điểm thành: Fail (0-50), Pass (51-70), Good (71-85), Excellent (86-100).",
        "Bước 3: Trả về số lượng sinh viên trong từng nhóm (dùng value_counts)."
    ],
    rubric=[
        "Xóa NaN đúng cách (2đ)",
        "Cài đặt bins và labels cho pd.cut chính xác (5đ)",
        "Tính value_counts đúng (3đ)"
    ]
)
nb.code("""# TODO: Viết code cho Bài tập 3 tại đây
scores = pd.Series([45, 85, 92, np.nan, 76, 59, np.nan])
""")


# ==========================================
# TẦNG 5: FLASHCARD & TỰ ĐÁNH GIÁ
# ==========================================
nb.tier_header(2, "📝 Flashcard & Tự đánh giá")

nb.flashcard(1, "`dropna(thresh=2)` thực hiện hành động gì?", "Giữ lại dòng nếu dòng đó có ÍT NHẤT 2 giá trị hợp lệ (không phải NaN).")
nb.flashcard(2, "Khác biệt chính giữa `pd.cut` và `pd.qcut` là gì?", "`pd.cut` chia dựa trên giá trị tuyệt đối (độ rộng bin có thể bằng hoặc được chỉ định), còn `pd.qcut` chia theo phân vị (số lượng phần tử trong mỗi bin gần bằng nhau).")
nb.flashcard(3, "Tại sao nên dùng `pd.NA` thay vì `np.nan` cho số nguyên?", "Vì `np.nan` là kiểu float, buộc pandas phải ép kiểu cột integer thành float. `pd.NA` kết hợp với kiểu `Int64` cho phép duy trì kiểu số nguyên đồng thời chứa dữ liệu thiếu.")
nb.flashcard(4, "Làm sao để loại bỏ các dòng có giá trị bị trùng lặp trên một tập cột cụ thể?", "Dùng `df.drop_duplicates(subset=['col1', 'col2'])`.")
nb.flashcard(5, "Làm thế nào để áp dụng đồng loạt một biểu thức chính quy (regex) lên một cột dữ liệu văn bản?", "Sử dụng các phương thức `.str` như `df['col'].str.extract()` hoặc `df['col'].str.contains()` kết hợp với regex.")
nb.flashcard(6, "Ý nghĩa của `expand=True` khi dùng `.str.split()` là gì?", "Nó sẽ tách danh sách các chuỗi con thành các cột riêng biệt (DataFrame) thay vì để chúng dưới dạng một list trong một cột.")
nb.flashcard(7, "Phương thức nào cho phép điền giá trị thiếu bằng giá trị liền trước của nó?", "Dùng `fillna(method='ffill')` hoặc gọi trực tiếp `ffill()`.")

nb.checklist("Tôi đã nắm vững các kỹ thuật Data Cleaning", [
    "Cách tìm, xóa, và điền dữ liệu thiếu (dropna, fillna).",
    "Loại bỏ dữ liệu trùng lặp (drop_duplicates).",
    "Sử dụng map, replace để thay thế và chuẩn hóa giá trị.",
    "Biết cách chia bin dữ liệu liên tục bằng cut/qcut.",
    "Hiểu lợi ích của Extension Data Types (Int64, string).",
    "Thao tác chuỗi linh hoạt bằng .str.* methods."
])

nb.save(r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\ch07_active.ipynb")
nb.summary()
