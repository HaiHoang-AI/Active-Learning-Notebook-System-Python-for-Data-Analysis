import sys
sys.path.insert(0, r"c:\Users\ADMIN\Desktop\Python for DA\active_learning")
from notebook_helper import NotebookBuilder

nb = NotebookBuilder()

# Header
nb.md("""# 📚 Chương 10: Tổng hợp Dữ liệu và Thao tác Nhóm

**Nguồn:** Python for Data Analysis, 3rd Edition — Wes McKinney  
**Thời gian ước tính:** 3 buổi × 60 phút

---

## 🎯 Mục tiêu học tập

Sau chương này, bạn sẽ:
- Hiểu và áp dụng được cơ chế GroupBy (split-apply-combine).
- Biết cách tổng hợp dữ liệu (Aggregation) với nhiều hàm khác nhau.
- Có thể sử dụng `apply` và `transform` để xử lý dữ liệu theo nhóm phức tạp.
- Thành thạo việc tạo Pivot Table và Cross-Tabulation để tóm tắt dữ liệu.
""")

nb.code("""import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(12345)
plt.rc("figure", figsize=(10, 6))
np.set_printoptions(precision=4, suppress=True)""")

# Tầng 1: Lý thuyết cốt lõi
nb.tier_header(1, "Lý thuyết cốt lõi")

nb.md("""### 1. Cơ chế GroupBy (Split-Apply-Combine)

Quá trình thao tác nhóm trong pandas thường tuân theo mô hình **Split-Apply-Combine** (Chia tách - Áp dụng - Kết hợp):
1. **Split**: Chia DataFrame/Series thành các nhóm nhỏ dựa trên một hoặc nhiều keys (cột, index, array, function).
2. **Apply**: Áp dụng một hàm số lên từng nhóm (ví dụ: tính tổng, tính trung bình, hoặc hàm tùy chỉnh).
3. **Combine**: Kết hợp kết quả của các nhóm thành một cấu trúc dữ liệu mới.

### 2. Các phương thức thao tác nhóm chính

| Phương thức | Chức năng | Trả về (thường) | Ví dụ |
|:---|:---|:---|:---|
| `agg()` / `aggregate()` | Tổng hợp dữ liệu (tính mean, sum, count, ...) | Scalar (1 giá trị trên mỗi nhóm) | `df.groupby('A').agg(['mean', 'sum'])` |
| `transform()` | Chuyển đổi dữ liệu, giữ nguyên hình dạng ban đầu | Cùng kích thước với data ban đầu | `df.groupby('A').transform(lambda x: x - x.mean())` |
| `apply()` | Hàm đa năng, áp dụng tùy ý | Tùy thuộc vào hàm truyền vào | `df.groupby('A').apply(top_n)` |

### 3. Bảng thuật ngữ (Glossary)
- **Aggregation**: Sự tổng hợp, tóm tắt dữ liệu (thành 1 giá trị đại diện).
- **Pivot Table**: Bảng tổng hợp dữ liệu linh hoạt, phân chia theo dòng và cột.
- **Cross-tabulation (crosstab)**: Bảng tần số chéo, đếm số lượng xuất hiện giữa các nhóm.
- **Split-Apply-Combine**: Quy trình cốt lõi của GroupBy.
""")

# Tầng 2: Code minh họa
nb.tier_header(2, "Code minh họa")

nb.md("### 2.1 Cơ chế GroupBy cơ bản")
nb.code("""# Tạo một DataFrame mẫu để minh họa
df = pd.DataFrame({
    "key1": ["a", "a", None, "b", "b", "a", None],
    "key2": pd.Series([1, 2, 1, 2, 1, None, 1], dtype="Int64"),
    "data1": np.random.standard_normal(7),
    "data2": np.random.standard_normal(7)
})
df""")

nb.code("""# 1. Split (Chia tách): Groupby theo cột key1
# Lưu ý: Các giá trị NA (None) sẽ bị loại bỏ mặc định trong nhóm
grouped = df["data1"].groupby(df["key1"])

# 2. Apply & Combine (Áp dụng và Kết hợp): Tính trung bình
grouped.mean()""")

nb.code("""# Groupby với nhiều keys truyền vào dưới dạng list
# Sẽ tạo ra MultiIndex cho kết quả
means = df["data1"].groupby([df["key1"], df["key2"]]).mean()
print("Kết quả groupby MultiIndex:\\n", means)

# Dùng unstack() để chuyển MultiIndex thành dạng bảng (pivot) dễ nhìn hơn
means.unstack()""")

nb.md("### 2.2 Lặp qua các nhóm (Iterating over groups)")
nb.code("""# groupby trả về các tuple (tên_nhóm, dữ_liệu_nhóm)
for name, group in df.groupby("key1"):
    print(f"Nhóm: {name}")
    print(group, "\\n")""")

nb.md("### 2.3 Data Aggregation (Tổng hợp dữ liệu)")
nb.code("""# Load dataset tips từ sách
tips = pd.read_csv("../pydata-book-3rd-edition/examples/tips.csv")
# Thêm cột tỷ lệ tip
tips["tip_pct"] = tips["tip"] / tips["total_bill"]
tips.head()""")

nb.code("""grouped = tips.groupby(["day", "smoker"])

# Tính nhiều aggregation cùng lúc bằng list các hàm hoặc tên hàm (string)
# Lưu ý: np.max, np.mean có thể viết là "max", "mean"
result = grouped[["tip_pct", "total_bill"]].agg(["count", "mean", "max"])
result""")

nb.code("""# Có thể dùng list các tuples để đặt tên tùy chỉnh cho cột kết quả
# Format: (Tên_cột_mới, hàm_tính_toán)
ftuples = [("Average", "mean"), ("Variance", np.var)]
grouped[["tip_pct", "total_bill"]].agg(ftuples)""")

nb.code("""# Truyền dict vào agg() để tính các hàm khác nhau cho các cột khác nhau
grouped.agg({
    "tip": np.max, 
    "size": "sum",
    "tip_pct": ["min", "max", "mean", "std"]
})""")

nb.code("""# Mẹo: as_index=False giúp kết quả trả về dạng DataFrame phẳng (không dùng group keys làm index)
# Rất hữu ích khi cần nối bảng (merge) sau này
tips.groupby(["day", "smoker"], as_index=False).mean(numeric_only=True)""")

nb.md("### 2.4 Apply - Kỹ thuật linh hoạt nhất")
nb.code("""# Định nghĩa hàm lấy top n dòng có cột chỉ định lớn nhất
def top(df, n=5, column="tip_pct"):
    return df.sort_values(column, ascending=False)[:n]

# Lấy top 6 hóa đơn có tỷ lệ tip cao nhất trên toàn tập dữ liệu
top(tips, n=6)""")

nb.code("""# Dùng apply để lấy top hóa đơn theo từng nhóm người hút thuốc
# apply sẽ thực hiện hàm top() cho từng nhóm nhỏ (smoker=Yes, smoker=No)
tips.groupby("smoker").apply(top)""")

nb.code("""# Có thể truyền thêm các tham số của hàm top() thông qua apply()
# Ở đây ta lấy top 1 (n=1) hóa đơn có tổng tiền lớn nhất (column="total_bill") theo ngày và hút thuốc
tips.groupby(["smoker", "day"]).apply(top, n=1, column="total_bill")""")

nb.md("### 2.5 Transform - Chuyển đổi dữ liệu giữ nguyên số dòng")
nb.code("""# Tạo DataFrame nhỏ để demo
frame = pd.DataFrame({'key': ['a', 'b', 'c'] * 4,
                      'value': np.arange(12.)})
g = frame.groupby('key')['value']

# transform('mean') trả về 1 Series có cùng số lượng phần tử với 'value' ban đầu
# Giá trị ở mỗi dòng là giá trị trung bình của nhóm tương ứng
frame['mean_by_key'] = g.transform('mean')
frame""")

nb.code("""# Ứng dụng phổ biến: Chuẩn hóa dữ liệu (Normalization) theo nhóm
def normalize(x):
    return (x - x.mean()) / x.std()

# Chuẩn hóa giá trị theo từng nhóm 'key'
frame['normalized_value'] = g.transform(normalize)
frame""")

nb.md("### 2.6 Pivot Tables & Cross-Tabulation")
nb.code("""# Pivot table tính trung bình (mặc định)
# margin=True thêm cột/dòng tổng cộng (All)
tips.pivot_table(index=["day", "smoker"], 
                 values=["size", "tip", "tip_pct", "total_bill"],
                 margins=True)""")

nb.code("""# Thay đổi hàm tính tổng thành 'count' (đếm) và 'sum' (tính tổng) thay vì mean
tips.pivot_table(index=["day", "smoker"], 
                 values=["tip_pct"], 
                 aggfunc=len, # đếm số lượng
                 margins=True)""")

nb.code("""# Cross-tabulation (Bảng tần số chéo)
# Dùng để đếm tần số xuất hiện giữa 2 hay nhiều nhóm phân loại
pd.crosstab(tips["time"], tips["day"], margins=True)""")

# Tầng 3: Thí nghiệm tương tác
nb.tier_header(3, "Thí nghiệm tương tác")

nb.experiment(
    name="1. Fill-in-the-blank: Điền khuyết dữ liệu NA bằng mean của nhóm",
    task_desc="Cho dữ liệu có giá trị NA. Hãy dùng Groupby và transform để điền NA bằng giá trị trung bình của NHÓM thay vì trung bình toàn cục.",
    code_template="""s = pd.Series([1, np.nan, 3, 5, np.nan, 7])
group_key = ['A', 'A', 'A', 'B', 'B', 'B']

# TODO: Tính giá trị trung bình của mỗi nhóm
group_means = s.groupby(group_key).___('mean')

# TODO: Dùng fillna kết hợp group_means để điền giá trị
s_filled = s.___(___)
s_filled""",
    hint="Dùng transform để tạo một series cùng chiều với s chứa trung bình của nhóm, sau đó dùng fillna",
    solution="""group_means = s.groupby(group_key).transform('mean')
s_filled = s.fillna(group_means)""",
    assert_code="""assert s_filled[1] == 2.0, 'NA ở nhóm A phải được điền là (1+3)/2 = 2.0'
assert s_filled[4] == 6.0, 'NA ở nhóm B phải được điền là (5+7)/2 = 6.0'"""
)

nb.experiment(
    name="2. Dự đoán output: groupby với as_index",
    task_desc="Quan sát đoạn code dưới đây và dự đoán kiểu dữ liệu của index trong df_a và df_b.",
    code_template="""df_test = pd.DataFrame({'X': ['A', 'A', 'B', 'B'], 'Y': [1, 2, 3, 4]})
df_a = df_test.groupby('X').sum()
df_b = df_test.groupby('X', as_index=False).sum()

# Dự đoán df_a.index là loại gì? df_b.index là loại gì?
# df_a_index_type = ___
# df_b_index_type = ___""",
    hint="Khi as_index=False, cột 'X' sẽ là một cột bình thường, index sẽ là RangeIndex chuẩn từ 0, 1...",
    solution="""df_a_index_type = 'Index hoặc categorical chứa X' 
df_b_index_type = 'RangeIndex (0, 1, 2...)'""",
    assert_code="""assert 'X' in df_b.columns, 'Khi as_index=False, X phải là một cột'
assert df_a.index.name == 'X', 'Khi as_index mặc định (True), X trở thành index'"""
)

nb.experiment(
    name="3. Chuyển đổi từ Groupby sang Pivot_table",
    task_desc="Đoạn code dùng groupby() và unstack() để tạo bảng hai chiều. Hãy viết lại nó dùng pivot_table() cho ngắn gọn hơn.",
    code_template="""# Code dùng groupby:
# result1 = tips.groupby(['day', 'smoker'])['tip_pct'].mean().unstack()

# TODO: Viết lại dùng pivot_table
result2 = tips.___(___)
result2""",
    hint="pivot_table nhận index='day', columns='smoker', values='tip_pct' và aggfunc='mean' (hoặc mặc định đã là mean)",
    solution="""result2 = tips.pivot_table(index='day', columns='smoker', values='tip_pct')""",
    assert_code="""assert result2.shape == (4, 2), 'Shape không đúng'
assert 'Yes' in result2.columns and 'No' in result2.columns, 'Thiếu cột smoker'"""
)

nb.experiment(
    name="4. Debug: Apply function trả về DataFrame",
    task_desc="Đoạn code dùng apply gặp lỗi (hoặc cho kết quả không mong muốn) vì hàm tính toán thiếu một return thích hợp. Sửa lại hàm.",
    code_template="""df_debug = pd.DataFrame({'category': ['A', 'A', 'B', 'B'], 'val': [10, 20, 100, 200]})

def my_func(group):
    # Ý định: tính val trung bình trừ đi tổng val
    mean_val = group['val'].mean()
    sum_val = group['val'].sum()
    # BUG ở đây
    group['new_metric'] = mean_val - sum_val
    # TODO: Sửa lại hàm để apply chạy đúng

df_fixed = df_debug.groupby('category').apply(my_func)
df_fixed""",
    hint="Khi dùng apply để thêm cột, hàm my_func phải return group (trả về cả DataFrame nhỏ đã được sửa đổi)",
    solution="""def my_func(group):
    mean_val = group['val'].mean()
    sum_val = group['val'].sum()
    group['new_metric'] = mean_val - sum_val
    return group""",
    assert_code="""assert 'new_metric' in df_fixed.columns, 'Hàm apply phải trả về DataFrame chứa cột mới'"""
)

nb.experiment(
    name="5. Tinh chỉnh (Refactor): Dictionary mapping trong GroupBy",
    task_desc="Thay vì tạo một Series từ dictionary để group_by, ta có thể truyền thẳng dictionary. Refactor lại code.",
    code_template="""people = pd.DataFrame(np.random.randn(5, 5), 
                      columns=['a', 'b', 'c', 'd', 'e'], 
                      index=['Joe', 'Steve', 'Wanda', 'Jill', 'Trey'])
mapping = {'a': 'red', 'b': 'red', 'c': 'blue', 'd': 'blue', 'e': 'red'}

# Code cũ (rườm rà):
# map_series = pd.Series(mapping)
# result_old = people.groupby(map_series, axis=1).sum()

# TODO: Truyền thẳng mapping vào groupby
result_new = people.groupby(___, axis=___).sum()
result_new""",
    hint="Truyền thẳng mapping (kiểu dict) và set axis=1 hoặc axis='columns'",
    solution="""result_new = people.groupby(mapping, axis='columns').sum()""",
    assert_code="""assert 'red' in result_new.columns and 'blue' in result_new.columns, 'Chưa group đúng'"""
)


# Tầng 4: Bài tập thực chiến
nb.tier_header(4, "Bài tập thực chiến")

nb.md("""### Hướng dẫn Bài tập
Dataset đề xuất: **FIFA 23 Players Dataset** (tự tải từ Kaggle).
Nếu không có dataset, bạn có thể tự thay bằng bộ dữ liệu phân tích nhân sự hoặc thể thao tương tự.""")

nb.exercise(
    number=1,
    name="Khám phá và Tổng hợp Cơ bản",
    difficulty=1,
    dataset="FIFA 23 Players (hoặc tips.csv)",
    requirements=[
        "Load dữ liệu và hiển thị 5 dòng đầu.",
        "Sử dụng `groupby` để đếm số lượng cầu thủ của từng Quốc gia (Nationality). In ra top 10 quốc gia đông nhất.",
        "Tính tuổi trung bình và chỉ số rating (Overall) trung bình của cầu thủ theo từng Câu lạc bộ (Club)."
    ],
    rubric=[
        "Load thành công (2đ)",
        "Đếm và lấy top 10 quốc gia đúng (4đ)",
        "Dùng agg để tính mean cho 2 cột Age và Overall (4đ)"
    ]
)
nb.code("# Viết code của bạn ở đây")

nb.exercise(
    number=2,
    name="Phân tích nâng cao với Pivot Table",
    difficulty=2,
    dataset="FIFA 23 Players",
    requirements=[
        "Tạo một cột mới 'Age_Group' chia cầu thủ thành các nhóm tuổi: <20, 20-25, 26-30, >30. (Gợi ý dùng pd.cut)",
        "Tạo pivot_table thể hiện giá trị trung bình (Value) và lương trung bình (Wage) của cầu thủ theo 'Age_Group' (index) và 'Preferred Foot' (columns).",
        "Thêm dòng tổng cộng (margins=True) vào pivot table."
    ],
    rubric=[
        "Cắt đúng Age_Group bằng pd.cut (3đ)",
        "Thiết lập đúng pivot_table với index, columns, values (5đ)",
        "Có tham số margins=True (2đ)"
    ]
)
nb.code("# Viết code của bạn ở đây")

nb.exercise(
    number=3,
    name="Tùy biến với Apply",
    difficulty=3,
    dataset="FIFA 23 Players",
    requirements=[
        "Viết hàm `get_top_potential` để nhận vào một DataFrame của 1 nhóm, trả về 2 cầu thủ có chỉ số 'Potential' cao nhất trong nhóm đó.",
        "Sử dụng `apply` để áp dụng hàm trên cho mỗi 'League Name' (hoặc Quốc gia nếu không có League).",
        "Đảm bảo loại bỏ group keys dư thừa trong index (gợi ý: group_keys=False trong groupby)."
    ],
    rubric=[
        "Viết hàm tùy chỉnh chính xác (4đ)",
        "Dùng groupby().apply() đúng (4đ)",
        "Xử lý tốt index với group_keys=False (2đ)"
    ]
)
nb.code("# Viết code của bạn ở đây")

# Tầng 5: Flashcard & Tự đánh giá
nb.tier_header(5, "Flashcard & Tự đánh giá")

nb.flashcard(1, "Quá trình 3 bước cốt lõi của GroupBy là gì?", "Split (Chia tách) - Apply (Áp dụng) - Combine (Kết hợp).")
nb.flashcard(2, "Hàm `agg()` thường trả về kết quả có số lượng dòng như thế nào?", "Số lượng dòng bằng số lượng nhóm (groups). Mỗi nhóm được đại diện bởi một dòng chứa các giá trị tổng hợp (scalar).")
nb.flashcard(3, "Hàm `transform()` khác `agg()` ở điểm chính nào?", "`transform()` trả về một cấu trúc dữ liệu có kích thước (số dòng) y hệt như dữ liệu ban đầu, phát tán giá trị của nhóm cho mọi phần tử trong nhóm đó.")
nb.flashcard(4, "Làm sao để loại bỏ (flatten) index dạng MultiIndex khi dùng groupby?", "Sử dụng tham số `as_index=False` trong `groupby()`, ví dụ: `df.groupby(['A', 'B'], as_index=False).sum()`")
nb.flashcard(5, "Phương thức nào dùng để đếm số lượng giao nhau (tần số xuất hiện chéo) giữa 2 biến phân loại dễ nhất?", "`pd.crosstab(index, columns)`")
nb.flashcard(6, "Ý nghĩa của tham số `margins=True` trong `pivot_table` là gì?", "Nó sẽ tính thêm giá trị tổng (All) cho cả dòng và cột.")
nb.flashcard(7, "Có thể truyền một dictionary vào `groupby` để gom nhóm các cột được không?", "Có. Ví dụ: `df.groupby(mapping_dict, axis=1)` sẽ gom nhóm các cột theo giá trị của dictionary (key là tên cột).")
nb.flashcard(8, "Sự khác nhau giữa `df.groupby('A').sum()` và `df.groupby('A').apply(sum)`?", "Kết quả giống nhau nhưng `sum()` chạy tối ưu hóa bằng C (rất nhanh), còn `apply()` gọi vòng lặp Python chậm hơn. Chỉ nên dùng `apply()` cho các logic phức tạp mà `agg/transform` không có sẵn.")
nb.flashcard(9, "Trong hàm `apply()`, nếu hàm tùy chỉnh trả về DataFrame có nhiều dòng, kết quả cuối sẽ ra sao?", "Kết quả sẽ tự động kết hợp lại (Combine) thông qua `pd.concat`, tạo ra một cấu trúc có index lồng (MultiIndex) chứa tên nhóm ở cấp ngoài cùng.")
nb.flashcard(10, "Làm sao tính các hàm khác nhau cho các cột khác nhau trong cùng 1 lần groupby?", "Truyền một dictionary vào `agg()`. Ví dụ: `df.groupby('A').agg({'B': 'sum', 'C': 'mean'})`")

nb.checklist("Tôi đã nắm vững", [
    "Khái niệm Split-Apply-Combine.",
    "Cách dùng groupby với cột, mảng, hoặc hàm số.",
    "Tính toán thống kê với agg() bằng nhiều cách (danh sách hàm, từ điển mapping).",
    "Áp dụng transform() để điền giá trị khuyết hoặc chuẩn hóa.",
    "Viết hàm custom và kết hợp với apply().",
    "Biến đổi dữ liệu qua lại với pivot_table và crosstab."
])

nb.save(r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\ch10_active.ipynb")
nb.summary()
