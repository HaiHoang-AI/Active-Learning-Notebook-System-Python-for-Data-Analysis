import sys
sys.path.insert(0, r"c:\Users\ADMIN\Desktop\Python for DA\active_learning")
from notebook_helper import NotebookBuilder

nb = NotebookBuilder()

# Header
nb.md("""# 📚 Chương 8: Data Wrangling: Join, Combine, and Reshape

**Nguồn:** Python for Data Analysis, 3rd Edition — Wes McKinney  
**Thời gian ước tính:** 3 buổi × 45 phút

---

## 🎯 Mục tiêu học tập

Sau chương này, bạn sẽ:
- Hiểu được cách tạo và thao tác với Hierarchical Indexing (MultiIndex) để làm việc với dữ liệu nhiều chiều trong cấu trúc 2 chiều.
- Biết cách kết hợp và gộp các tập dữ liệu bằng `pd.merge`, `pd.concat`, và `combine_first`.
- Có thể xoay (reshape/pivot) dữ liệu từ dạng dài (long) sang dạng rộng (wide) và ngược lại bằng `stack`, `unstack`, `pivot`, và `melt`.
""")

# Tier 1: Theory
nb.tier_header(1, "Lý thuyết cốt lõi")
nb.md("""### 1. Hierarchical Indexing (MultiIndex)
Hierarchical indexing cho phép bạn có nhiều hơn một "cấp độ" (level) index trên một trục (axis). Điều này giúp làm việc với dữ liệu có số chiều cao hơn trong một định dạng 2 chiều (như Series hoặc DataFrame).

### 2. Kết hợp và Gộp dữ liệu (Combining & Merging)
- **`pd.merge`**: Kết nối các hàng trong DataFrames dựa trên một hoặc nhiều keys. Tương tự như thao tác JOIN trong SQL. Các kiểu join phổ biến: `inner` (mặc định), `outer`, `left`, `right`.
- **`pd.concat`**: Gắn (concatenate) hoặc "xếp chồng" các objects dọc theo một trục (axis=0 cho hàng, axis=1 cho cột).
- **`combine_first`**: Cập nhật các giá trị bị thiếu (NaN) trong một object bằng các giá trị tương ứng từ một object khác.

### 3. Reshaping và Pivoting
- **`stack`**: "Xoay" dữ liệu từ các cột thành các hàng (tạo ra MultiIndex Series từ DataFrame).
- **`unstack`**: Ngược lại với stack, "xoay" dữ liệu từ hàng thành các cột.
- **`pivot`**: Chuyển đổi dữ liệu từ định dạng "dài" (long) sang định dạng "rộng" (wide) dựa trên các cột được chỉ định làm index, columns, và values.
- **`melt`**: Ngược lại với pivot, gộp nhiều cột thành một cột duy nhất, chuyển từ "rộng" sang "dài".

### Bảng thuật ngữ
| Thuật ngữ | Ý nghĩa |
|-----------|---------|
| **MultiIndex** | Index có cấu trúc phân cấp, nhiều level. |
| **Join/Merge** | Gộp dữ liệu theo key. |
| **Concatenate** | Gắn dữ liệu theo một trục. |
| **Pivot/Reshape** | Định dạng lại cấu trúc bảng dữ liệu. |
""")

# Tier 2: Code
nb.tier_header(2, "Code minh họa")

nb.md("### 2.1 Hierarchical Indexing")
nb.code("""import numpy as np
import pandas as pd

# Tạo Series với MultiIndex
# Tại sao: Để biểu diễn dữ liệu phân cấp (vd: a, b, c, d chia thành các sub-category 1, 2, 3)
data = pd.Series(np.random.uniform(size=9),
                 index=[["a", "a", "a", "b", "b", "c", "c", "d", "d"],
                        [1, 2, 3, 1, 3, 1, 2, 2, 3]])
print("Series với MultiIndex:\\n", data)

# Indexing với MultiIndex
print("\\nLấy dữ liệu của nhóm 'b':\\n", data["b"])
print("\\nLấy dữ liệu của level trong 'b' đến 'c':\\n", data["b":"c"])
print("\\nLấy dữ liệu từ level trong (sub-index = 2):\\n", data.loc[:, 2])

# Chuyển đổi giữa Series MultiIndex và DataFrame
# Tại sao: unstack() trải MultiIndex ra thành các cột của DataFrame
print("\\nUnstack:\\n", data.unstack())
print("\\nStack ngược lại:\\n", data.unstack().stack())
""")

nb.md("### DataFrame với MultiIndex ở cả hàng và cột")
nb.code("""frame = pd.DataFrame(np.arange(12).reshape((4, 3)),
                     index=[["a", "a", "b", "b"], [1, 2, 1, 2]],
                     columns=[["Ohio", "Ohio", "Colorado"],
                              ["Green", "Red", "Green"]])
frame.index.names = ["key1", "key2"]
frame.columns.names = ["state", "color"]
print("DataFrame với MultiIndex:\\n", frame)

# Swap level và Sort index
# Tại sao: Có những lúc cần nhóm dữ liệu theo level 2 thay vì level 1
frame_swapped = frame.swaplevel("key1", "key2")
print("\\nSwap level:\\n", frame_swapped)

# Sắp xếp theo một level cụ thể để tối ưu truy xuất
print("\\nSort theo level 1:\\n", frame.sort_index(level=1))

# Tổng hợp dữ liệu theo level
print("\\nSum theo key2:\\n", frame.groupby(level="key2").sum())
""")

nb.md("### 2.2 Combining & Merging")
nb.code("""# pd.merge() - Tương tự SQL JOIN
df1 = pd.DataFrame({"key": ["b", "b", "a", "c", "a", "a", "b"],
                    "data1": pd.Series(range(7), dtype="Int64")})
df2 = pd.DataFrame({"key": ["a", "b", "d"],
                    "data2": pd.Series(range(3), dtype="Int64")})

# Inner join mặc định (chỉ lấy các key chung)
# Tại sao: Kết hợp dữ liệu khi key tồn tại ở cả 2 dataframe
print("Inner Merge:\\n", pd.merge(df1, df2, on="key"))

# Outer join (lấy tất cả key, điền NaN nếu thiếu)
print("\\nOuter Merge:\\n", pd.merge(df1, df2, how="outer"))

# Lấy key khác tên: left_on, right_on
df3 = pd.DataFrame({"lkey": ["b", "b", "a", "c", "a", "a", "b"], "data1": range(7)})
df4 = pd.DataFrame({"rkey": ["a", "b", "d"], "data2": range(3)})
print("\\nMerge với left_on và right_on:\\n", pd.merge(df3, df4, left_on="lkey", right_on="rkey"))
""")

nb.code("""# pd.concat() - Nối dữ liệu
s1 = pd.Series([0, 1], index=["a", "b"])
s2 = pd.Series([2, 3, 4], index=["c", "d", "e"])
s3 = pd.Series([5, 6], index=["f", "g"])

# Nối theo hàng (axis=0 mặc định)
# Tại sao: Dùng khi có thêm các bản ghi dữ liệu mới
print("Concat dọc (axis=0):\\n", pd.concat([s1, s2, s3]))

# Nối theo cột (axis=1)
# Tại sao: Dùng khi thêm các thuộc tính/cột mới cho các index hiện có
print("\\nConcat ngang (axis=1):\\n", pd.concat([s1, s2, s3], axis=1))

# Dùng keys để tạo MultiIndex, giúp phân biệt nguồn dữ liệu
print("\\nConcat với keys:\\n", pd.concat([s1, s1, s3], keys=["one", "two", "three"]))
""")

nb.md("### 2.3 Reshaping & Pivoting")
nb.md("Chúng ta thường lưu dữ liệu dưới dạng 'long' (mỗi quan sát là một hàng) nhưng lại cần dạng 'wide' (mỗi cột là một biến) để phân tích.")
nb.code("""# pivot() - Từ Long sang Wide
long_data = pd.DataFrame({
    "date": ["2020-01", "2020-01", "2020-01", "2020-02", "2020-02", "2020-02"],
    "item": ["realgdp", "infl", "unemp", "realgdp", "infl", "unemp"],
    "value": [2710.3, 0.0, 5.8, 2778.8, 2.34, 5.1]
})
print("Long data:\\n", long_data)

pivoted = long_data.pivot(index="date", columns="item", values="value")
print("\\nPivoted (Wide data):\\n", pivoted)
""")

nb.md("Ngược lại, `melt()` giúp chúng ta gộp nhiều cột thành một cột duy nhất, chuyển từ wide sang long.")
nb.code("""# melt() - Từ Wide sang Long
df = pd.DataFrame({"key": ["foo", "bar", "baz"],
                   "A": [1, 2, 3],
                   "B": [4, 5, 6],
                   "C": [7, 8, 9]})
print("Wide data:\\n", df)

melted = pd.melt(df, id_vars="key", value_vars=["A", "B", "C"])
print("\\nMelted (Long data):\\n", melted)
""")

# Tier 3: Experiments
nb.tier_header(3, "Thí nghiệm tương tác")

nb.experiment(
    name="1. Fill-in-the-blank: Set và Reset Index",
    task_desc="Cho DataFrame, hãy thiết lập cột 'c' và 'd' làm MultiIndex, sau đó đưa nó trở lại thành các cột bình thường.",
    code_template="""frame = pd.DataFrame({'a': range(7), 'b': range(7, 0, -1),
                      'c': ['one', 'one', 'one', 'two', 'two', 'two', 'two'],
                      'd': [0, 1, 2, 0, 1, 2, 3]})

# TODO: Set index sử dụng cột 'c' và 'd'
frame_indexed = frame.___

# TODO: Đưa index trở về dạng cột bình thường
frame_reset = frame_indexed.___
""",
    hint="Dùng `set_index` với một list các cột, và `reset_index` để khôi phục.",
    solution="""frame_indexed = frame.set_index(['c', 'd'])
frame_reset = frame_indexed.reset_index()""",
    assert_code="assert isinstance(frame_indexed.index, pd.MultiIndex) and 'c' in frame_reset.columns, 'Kiểm tra lại cách set và reset index!'"
)

nb.experiment(
    name="2. Dự đoán output: Merge Types",
    task_desc="Dự đoán số dòng kết quả của các loại merge khác nhau.",
    code_template="""df_a = pd.DataFrame({'id': [1, 2, 3], 'val': ['a', 'b', 'c']})
df_b = pd.DataFrame({'id': [2, 3, 4], 'val': ['x', 'y', 'z']})

# Dự đoán số dòng
inner_len = ___ # pd.merge(df_a, df_b, how='inner')
outer_len = ___ # pd.merge(df_a, df_b, how='outer')
left_len = ___  # pd.merge(df_a, df_b, how='left')
""",
    hint="Inner lấy điểm chung (2, 3). Outer lấy tất cả (1, 2, 3, 4). Left lấy theo df_a (1, 2, 3).",
    solution="""inner_len = 2
outer_len = 4
left_len = 3""",
    assert_code="assert inner_len == 2 and outer_len == 4 and left_len == 3, 'Sai số lượng!'"
)

nb.experiment(
    name="3. Debug: Lỗi Merge trên cột khác tên",
    task_desc="Sửa lỗi đoạn code sau để merge thành công.",
    code_template="""d1 = pd.DataFrame({'emp_id': [1, 2], 'name': ['Alice', 'Bob']})
d2 = pd.DataFrame({'id': [1, 2], 'salary': [5000, 6000]})

# Code đang lỗi vì không có cột chung
# merged = pd.merge(d1, d2)

# TODO: Sửa lại code merge
merged = pd.merge(d1, d2, ___)
""",
    hint="Sử dụng tham số `left_on` và `right_on` để chỉ định cột key ở mỗi dataframe.",
    solution="merged = pd.merge(d1, d2, left_on='emp_id', right_on='id')",
    assert_code="assert 'salary' in merged.columns and len(merged) == 2, 'Merge chưa đúng!'"
)

nb.experiment(
    name="4. Refactor: Tránh bị trùng lặp cột khi concat",
    task_desc="Dùng concat với axis=1 sẽ tạo ra các cột trùng tên nếu DataFrames có cùng tên cột. Hãy dùng tham số `keys` để tạo ra MultiIndex trên columns để phân biệt nguồn.",
    code_template="""df1 = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
df2 = pd.DataFrame({'A': [5, 6], 'B': [7, 8]})

# Cách cũ gây khó phân biệt
# bad_concat = pd.concat([df1, df2], axis=1)

# TODO: Concat ngang nhưng thêm key 'source1' và 'source2'
better_concat = pd.concat([df1, df2], ___)
""",
    hint="Thiết lập axis=1 và cung cấp một list cho tham số `keys`.",
    solution="better_concat = pd.concat([df1, df2], axis=1, keys=['source1', 'source2'])",
    assert_code="assert isinstance(better_concat.columns, pd.MultiIndex), 'Chưa tạo được MultiIndex trên columns!'"
)

nb.experiment(
    name="5. Fill-in-the-blank: Combine First",
    task_desc="Điền dữ liệu NaN ở `df_main` bằng dữ liệu từ `df_backup`.",
    code_template="""df_main = pd.Series([np.nan, 2.5, np.nan, 3.5, 4.5, np.nan], index=['f', 'e', 'd', 'c', 'b', 'a'])
df_backup = pd.Series([0., np.nan, 2., np.nan, np.nan, 5.], index=['a', 'b', 'c', 'd', 'e', 'f'])

# TODO: Cập nhật df_main bằng df_backup
result = df_main.___
""",
    hint="Dùng phương thức `combine_first()`.",
    solution="result = df_main.combine_first(df_backup)",
    assert_code="assert result.isna().sum() == 0, 'Vẫn còn giá trị NaN!'"
)


# Tier 4: Exercises
nb.tier_header(4, "Bài tập thực chiến")
nb.md("""**Dataset đề xuất:** E-Commerce Data (Kaggle)
Path: `../datasets/kaggle/ecommerce_data.csv` (Bạn cần tải dữ liệu từ Kaggle hoặc tạo dummy data để làm bài).
""")

nb.exercise(
    number=1,
    name="Khám phá và Chuẩn bị dữ liệu",
    difficulty=1,
    dataset="E-Commerce Data",
    requirements=[
        "Đọc file CSV và xem 5 dòng đầu tiên.",
        "Thiết lập MultiIndex gồm `Country` và `InvoiceNo`.",
        "Sắp xếp index theo level `Country`."
    ],
    rubric=[
        "Đọc được data thành công (2đ)",
        "Tạo MultiIndex đúng (4đ)",
        "Sort index theo Country (4đ)"
    ]
)
nb.code("# Viết code của bạn ở đây")

nb.exercise(
    number=2,
    name="Tổng hợp và Gộp dữ liệu (Merge)",
    difficulty=2,
    dataset="E-Commerce Data (Mô phỏng)",
    requirements=[
        "Tạo 2 DataFrame: `df_sales` chứa [InvoiceNo, StockCode, Quantity] và `df_products` chứa [StockCode, Description, UnitPrice].",
        "Merge 2 DataFrame này dựa trên cột `StockCode`.",
        "Tính tổng doanh thu (Quantity * UnitPrice) cho mỗi hóa đơn (InvoiceNo)."
    ],
    rubric=[
        "Tạo data mẫu (2đ)",
        "Merge chính xác với pd.merge (4đ)",
        "Tính được tổng doanh thu (4đ)"
    ]
)
nb.code("# Viết code của bạn ở đây")

nb.exercise(
    number=3,
    name="Reshape báo cáo doanh thu",
    difficulty=3,
    dataset="E-Commerce Data",
    requirements=[
        "Từ dữ liệu ở Bài 2, trích xuất Tháng từ InvoiceDate.",
        "Tạo một bảng tính tổng Quantity bán được với Index là `Country`, Columns là `Tháng` (dùng `pivot` hoặc `unstack`).",
        "Thay thế NaN bằng 0 đối với các tháng không có sales ở quốc gia đó."
    ],
    rubric=[
        "Lấy được Tháng (2đ)",
        "Xoay dữ liệu (pivot/unstack) chính xác (5đ)",
        "Xử lý NaN (3đ)"
    ]
)
nb.code("# Viết code của bạn ở đây")

# Tier 5: Flashcards
nb.tier_header(5, "Flashcards & Ôn tập")

nb.flashcard(1, "Làm thế nào để tạo MultiIndex từ các cột hiện có trong DataFrame?", "Sử dụng `df.set_index(['col1', 'col2'])`.")
nb.flashcard(2, "Khác biệt giữa `pd.merge` và `pd.concat`?", "`pd.merge` nối dựa trên keys (như SQL JOIN), còn `pd.concat` gắn các đối tượng dọc theo một trục cụ thể (axis 0 hoặc 1).")
nb.flashcard(3, "`unstack()` dùng để làm gì?", "Xoay dữ liệu từ hàng thành cột (đẩy index level thấp nhất thành column).")
nb.flashcard(4, "Làm sao để thực hiện một outer join trong `pd.merge`?", "Truyền tham số `how='outer'`.")
nb.flashcard(5, "Nếu hai DataFrame muốn merge không có cột chung mà khác tên, ta dùng tham số gì?", "Sử dụng `left_on` và `right_on`.")
nb.flashcard(6, "Phương thức nào chuyển đổi từ định dạng 'wide' sang 'long'?", "`pd.melt()`")
nb.flashcard(7, "Phương thức nào dùng để lấp đầy NaN ở Series này bằng giá trị ở Series khác?", "`s1.combine_first(s2)`")
nb.flashcard(8, "Chuyển index level lên thành column gọi là thao tác gì?", "unstack()")
nb.flashcard(9, "Thuộc tính nào của `pd.concat` giúp đánh dấu nguồn dữ liệu (tạo MultiIndex)?", "Tham số `keys=['A', 'B']`")
nb.flashcard(10, "Làm sao để đổi chỗ 2 levels trong một MultiIndex?", "Sử dụng `df.swaplevel('level1', 'level2')`")

nb.checklist("Tôi đã nắm được", [
    "Khái niệm MultiIndex và cách tạo, truy xuất",
    "Cách swaplevel và sort_index",
    "Phân biệt merge() và concat()",
    "Các kiểu Join (inner, outer, left, right)",
    "Sử dụng stack() và unstack() để reshape data",
    "Sử dụng pivot() và melt() cho dữ liệu long/wide"
])

nb.save(r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\ch08_active.ipynb")
nb.summary()
