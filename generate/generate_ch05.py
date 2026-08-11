import sys
sys.path.insert(0, r"c:\Users\ADMIN\Desktop\Python for DA\active_learning")
from notebook_helper import NotebookBuilder
import numpy as np

nb = NotebookBuilder()

# Header
nb.md("""# 📚 Chương 05: Bắt đầu với pandas

**Nguồn:** Python for Data Analysis, 3rd Edition — Wes McKinney  
**Thời gian ước tính:** 3 buổi × 60 phút

---

## 🎯 Mục tiêu học tập

Sau chương này, bạn sẽ:
- Hiểu và thao tác thành thạo với hai cấu trúc dữ liệu cốt lõi của pandas: `Series` và `DataFrame`.
- Nắm vững các kỹ thuật index, chọn lọc (selection) và lọc dữ liệu cơ bản.
- Biết cách xử lý dữ liệu thiếu (missing data) ở mức cơ bản.
- Áp dụng các hàm thống kê mô tả để tóm tắt dữ liệu.
""")

# Tầng 1: Lý thuyết
nb.tier_header(1, "Lý thuyết cốt lõi")
nb.md("""### 1. pandas Data Structures: Series và DataFrame

`pandas` cung cấp hai cấu trúc dữ liệu chính yếu giúp việc xử lý dữ liệu dạng bảng trở nên dễ dàng:

- **Series**: Là mảng một chiều (1D) chứa dữ liệu thuộc bất kỳ kiểu nào (int, string, float, object...) đi kèm với một mảng các nhãn (labels) gọi là *index*.
- **DataFrame**: Là cấu trúc dữ liệu hai chiều (2D), giống như một bảng tính hoặc một bảng trong cơ sở dữ liệu SQL. Nó chứa các cột có thể có nhiều kiểu dữ liệu khác nhau. Cả hàng và cột đều có index.

| Đặc điểm | Series | DataFrame |
|---|---|---|
| Số chiều | 1 | 2 |
| Dữ liệu | Đồng nhất (thường là vậy) | Đa dạng (mỗi cột một kiểu) |
| Index | Có (Row index) | Có cả Row index và Column index |

### Thuật ngữ cần nhớ
- **Index**: Nhãn của hàng hoặc cột, dùng để tra cứu dữ liệu nhanh chóng.
- **Missing Data (NaN/NA)**: Dữ liệu bị thiếu, pandas có sẵn các hàm để nhận diện và xử lý.
- **Data Alignment**: Tính năng tự động căn chỉnh dữ liệu dựa trên index khi thực hiện các phép toán.
""")

# Tầng 2: Code minh họa
nb.tier_header(2, "Code minh họa")

nb.md("""### 2.1 Làm việc với Series
`Series` có thể được tạo từ list, array, hoặc dictionary. Điểm khác biệt lớn nhất so với mảng NumPy thông thường là nó có `index` do người dùng định nghĩa hoặc tự động tạo ra.
""")

nb.code("""import numpy as np
import pandas as pd

# Tạo Series từ một list, index tự động từ 0
obj = pd.Series([4, 7, -5, 3])
print("Series mặc định:\\n", obj)

# Tạo Series với index tuỳ chỉnh
obj2 = pd.Series([4, 7, -5, 3], index=["d", "b", "a", "c"])
print("\\nSeries với custom index:\\n", obj2)

# Truy xuất thông tin
print("\\nDữ liệu (array):", obj2.array)
print("Index:", obj2.index)

# Lọc dữ liệu bằng boolean array
print("\\nLọc các giá trị > 0:\\n", obj2[obj2 > 0])
""")

nb.md("""### 2.2 Tạo và thao tác với DataFrame
DataFrame là công cụ bạn sẽ dùng nhiều nhất. Có nhiều cách để tạo một DataFrame, thông dụng nhất là từ một dictionary của các list có cùng độ dài.
""")

nb.code("""# Tạo DataFrame từ dictionary
data = {
    "state": ["Ohio", "Ohio", "Ohio", "Nevada", "Nevada", "Nevada"],
    "year": [2000, 2001, 2002, 2001, 2002, 2003],
    "pop": [1.5, 1.7, 3.6, 2.4, 2.9, 3.2]
}
frame = pd.DataFrame(data)

# Hiển thị vài dòng đầu
print(frame.head())

# Chọn một cột (sẽ trả về một Series)
print("\\nCột 'state':\\n", frame["state"])

# Thêm một cột mới
frame["eastern"] = frame["state"] == "Ohio"
print("\\nSau khi thêm cột 'eastern':\\n", frame.head())

# Xoá một cột
del frame["eastern"]
""")

nb.md("""### 2.3 Indexing, Selection và Filtering
Pandas cung cấp `.loc` (dựa trên nhãn - label) và `.iloc` (dựa trên vị trí số - integer position) để truy xuất tập con của DataFrame một cách an toàn và rõ ràng.
""")

nb.code("""# Tạo DataFrame với custom index
data = pd.DataFrame(np.arange(16).reshape((4, 4)),
                    index=["Ohio", "Colorado", "Utah", "New York"],
                    columns=["one", "two", "three", "four"])

# Dùng .loc để lấy dữ liệu bằng nhãn (label)
# Cú pháp: df.loc[hàng, cột]
print("Truy xuất bằng .loc (Colorado, ['two', 'three']):\\n", 
      data.loc["Colorado", ["two", "three"]])

# Dùng .iloc để lấy dữ liệu bằng vị trí (integer position)
print("\\nTruy xuất bằng .iloc (Hàng thứ 2, cột 3, 2, 1):\\n", 
      data.iloc[2, [3, 0, 1]])

# Kết hợp slicing và filtering
print("\\nLấy các hàng từ 'Colorado' đến 'Utah' và cột 'two':\\n",
      data.loc["Colorado":"Utah", "two"])
""")

nb.md("""### 2.4 Thống kê mô tả (Summarizing & Statistics)
Các phương thức toán học và thống kê tích hợp sẵn giúp ta nhanh chóng hiểu được tính chất của dữ liệu. Các phương thức này tự động bỏ qua các giá trị thiếu (NaN).
""")

nb.code("""df = pd.DataFrame([[1.4, np.nan], [7.1, -4.5],
                   [np.nan, np.nan], [0.75, -1.3]],
                  index=["a", "b", "c", "d"],
                  columns=["one", "two"])

print("Dữ liệu gốc:\\n", df)

# Tính tổng theo từng cột (bỏ qua NaN)
print("\\nTổng từng cột:\\n", df.sum())

# Tính tổng theo từng hàng (trục 1)
print("\\nTổng từng hàng:\\n", df.sum(axis="columns"))

# Hàm describe() tóm tắt nhanh thống kê toàn diện
print("\\nTóm tắt thống kê:\\n", df.describe())
""")

# Tầng 3: Thí nghiệm
nb.tier_header(3, "Thí nghiệm tương tác")
nb.md("Hãy thử sức với các bài tập nhỏ sau để củng cố kiến thức nhé.")

nb.experiment(
    name="Thí nghiệm 1: Slicing với Series",
    task_desc="Dùng slicing để lấy các phần tử từ vị trí thứ 1 đến thứ 3 (không bao gồm 3) của Series sau.",
    code_template="""import pandas as pd
s = pd.Series([10, 20, 30, 40, 50], index=['a', 'b', 'c', 'd', 'e'])
# TODO: Trích xuất phần tử ở vị trí 1 và 2 (giá trị 20, 30)
result = ___
print(result)""",
    hint="Nhớ rằng index số nguyên trong Python bắt đầu từ 0. Cú pháp slicing là [start:stop].",
    solution="result = s.iloc[1:3]",
    assert_code="assert (result.values == [20, 30]).all(), 'Chưa đúng, thử lại nhé!'"
)

nb.experiment(
    name="Thí nghiệm 2: Sự khác biệt giữa .loc và .iloc",
    task_desc="Dùng .loc để lấy dòng có nhãn là 'b' và cột 'col2'.",
    code_template="""df_test = pd.DataFrame({'col1': [1, 2, 3], 'col2': [4, 5, 6]}, index=['a', 'b', 'c'])
# TODO: Điền vào chỗ trống
result = df_test.___
print(result)""",
    hint="Cú pháp: df.loc[nhãn_hàng, nhãn_cột]",
    solution="result = df_test.loc['b', 'col2']",
    assert_code="assert result == 5, 'Giá trị đúng phải là 5!'"
)

nb.experiment(
    name="Thí nghiệm 3: Lọc dữ liệu",
    task_desc="Hãy lọc ra các hàng trong DataFrame mà giá trị cột 'A' lớn hơn 2.",
    code_template="""df_filter = pd.DataFrame({'A': [1, 2, 3, 4], 'B': [10, 20, 30, 40]})
# TODO: Lọc dữ liệu
result = df_filter[___]
print(result)""",
    hint="Sử dụng phép so sánh trực tiếp trên cột df_filter['A'] > 2 để tạo mảng boolean.",
    solution="result = df_filter[df_filter['A'] > 2]",
    assert_code="assert len(result) == 2 and result.iloc[0]['A'] == 3, 'Kết quả chưa chính xác!'"
)

nb.experiment(
    name="Thí nghiệm 4: Xử lý Missing Data",
    task_desc="Dùng hàm của pandas để kiểm tra xem mỗi phần tử trong Series có phải là giá trị thiếu hay không.",
    code_template="""import numpy as np
s_na = pd.Series([1, np.nan, 3, np.nan, 5])
# TODO: Trả về một Series boolean, True nếu là NaN
result = ___
print(result)""",
    hint="Sử dụng phương thức .isna() của Series.",
    solution="result = s_na.isna()",
    assert_code="assert result.iloc[1] == True and result.iloc[0] == False, 'Hãy dùng .isna() hoặc pd.isna()'"
)

nb.experiment(
    name="Thí nghiệm 5: Unique và Value Counts",
    task_desc="Đếm số lần xuất hiện của mỗi giá trị trong Series.",
    code_template="""s_counts = pd.Series(['apple', 'banana', 'apple', 'orange', 'banana', 'apple'])
# TODO: Đếm số lượng mỗi loại trái cây
result = ___
print(result)""",
    hint="Hàm value_counts() rất hữu ích trong trường hợp này.",
    solution="result = s_counts.value_counts()",
    assert_code="assert result['apple'] == 3 and result['banana'] == 2, 'Cần dùng value_counts()'"
)

nb.experiment(
    name="Thí nghiệm 6: Tính toán và Data Alignment",
    task_desc="Cộng 2 Series sau đây và quan sát kết quả đối với các index không khớp.",
    code_template="""s1 = pd.Series([1.5, -2.5, 0], index=['a', 'c', 'e'])
s2 = pd.Series([-1.5, 3.5, 2.0, 1.0], index=['a', 'b', 'c', 'd'])
# TODO: Cộng s1 và s2
result = ___
print(result)""",
    hint="Chỉ cần dùng toán tử + giữa hai biến Series.",
    solution="result = s1 + s2",
    assert_code="assert result.isna().sum() == 3, 'Kết quả chưa đúng, hãy cộng trực tiếp!'"
)

# Tầng 4: Bài tập
nb.tier_header(4, "Bài tập thực chiến")
nb.md("Chúng ta sẽ sử dụng bộ dữ liệu **World Happiness Report** để thực hành. (Bạn cần tải từ Kaggle về thư mục `../datasets/kaggle/world_happiness.csv`)")

nb.exercise(
    number=1,
    name="Khám phá dữ liệu Cơ bản",
    difficulty=1,
    dataset="World Happiness Report",
    requirements=[
        "Đọc file world_happiness.csv vào DataFrame.",
        "Hiển thị 5 dòng đầu tiên và 5 dòng cuối cùng.",
        "Kiểm tra kích thước của DataFrame (số hàng, số cột).",
        "Sử dụng `.describe()` để xem thống kê nhanh các cột số."
    ],
    rubric=[
        "Đọc đúng file csv (2đ)",
        "Dùng head(), tail(), shape (4đ)",
        "Dùng describe() thành công (4đ)"
    ]
)
nb.code("# TODO: Viết code cho Bài tập 1 ở đây\nimport pandas as pd\n# df = pd.read_csv('../datasets/kaggle/world_happiness.csv')")

nb.exercise(
    number=2,
    name="Trích xuất và Lọc thông tin",
    difficulty=2,
    dataset="World Happiness Report",
    requirements=[
        "Chỉ lấy các cột: 'Country', 'Region', 'Happiness Score'.",
        "Lọc ra những quốc gia có 'Happiness Score' lớn hơn 7.0.",
        "Gán kết quả lọc vào một biến mới (ví dụ: `happy_countries`) và hiển thị."
    ],
    rubric=[
        "Trích xuất đúng các cột yêu cầu (3đ)",
        "Viết đúng điều kiện lọc (4đ)",
        "Gán biến và hiển thị kết quả đúng (3đ)"
    ]
)
nb.code("# TODO: Viết code cho Bài tập 2 ở đây")

nb.exercise(
    number=3,
    name="Đếm tần suất và Sắp xếp",
    difficulty=3,
    dataset="World Happiness Report",
    requirements=[
        "Dùng `value_counts()` để đếm xem mỗi 'Region' có bao nhiêu quốc gia trong dataset.",
        "Sắp xếp DataFrame gốc theo 'Happiness Score' giảm dần (dùng `.sort_values()`).",
        "Lấy ra tên của 10 quốc gia đứng đầu."
    ],
    rubric=[
        "Sử dụng value_counts() đúng trên cột Region (3đ)",
        "Sắp xếp đúng theo score giảm dần (4đ)",
        "Trích xuất đúng top 10 quốc gia (3đ)"
    ]
)
nb.code("# TODO: Viết code cho Bài tập 3 ở đây")

nb.exercise(
    number=4,
    name="Tổng hợp nhiều kỹ năng",
    difficulty=3,
    dataset="World Happiness Report",
    requirements=[
        "Xoá cột 'Generosity' khỏi DataFrame.",
        "Đổi tên cột 'Happiness Score' thành 'Score'.",
        "Tính giá trị trung bình của 'Score' cho toàn bộ dataset."
    ],
    rubric=[
        "Xoá cột thành công (3đ)",
        "Đổi tên cột thành công (3đ)",
        "Tính trung bình đúng (4đ)"
    ]
)
nb.code("# TODO: Viết code cho Bài tập 4 ở đây")

# Tầng 5: Flashcard
nb.tier_header(5, "Flashcards & Tự đánh giá")

nb.flashcard(1, "Sự khác biệt chính giữa Series và DataFrame là gì?", "Series là mảng 1 chiều (có index), trong khi DataFrame là cấu trúc dữ liệu 2 chiều dạng bảng (gồm nhiều Series ghép lại).")
nb.flashcard(2, "Khác biệt giữa .loc và .iloc là gì?", ".loc truy xuất dựa trên NHÃN (label) của index, còn .iloc truy xuất dựa trên VỊ TRÍ SỐ NGUYÊN (integer position).")
nb.flashcard(3, "Làm sao để lấy ra các cột 'A' và 'B' từ DataFrame df?", "Dùng danh sách (list): df[['A', 'B']]")
nb.flashcard(4, "Phương thức nào dùng để tóm tắt các giá trị thống kê (mean, std, min, max...) của DataFrame?", "df.describe()")
nb.flashcard(5, "Để xóa một cột tên là 'col_name' khỏi DataFrame, ta dùng cách nào?", "Dùng từ khóa del (del df['col_name']) hoặc phương thức .drop('col_name', axis=1)")
nb.flashcard(6, "Hàm nào trả về True tại các vị trí có dữ liệu bị thiếu (NaN)?", "isna() hoặc isnull()")
nb.flashcard(7, "Để đếm số lần xuất hiện của các giá trị phân biệt trong một Series, ta dùng hàm gì?", "value_counts()")
nb.flashcard(8, "Data Alignment trong pandas có nghĩa là gì?", "Khi thực hiện phép toán giữa 2 object, pandas sẽ tự động gióng hàng các dữ liệu dựa trên index chung của chúng. Các index không khớp sẽ trả về NaN.")
nb.flashcard(9, "Để đổi tên các cột (hoặc index), ta có thể sử dụng phương thức nào?", "Sử dụng thuộc tính .columns hoặc phương thức .rename()")
nb.flashcard(10, "Làm sao để lọc các hàng trong DataFrame df mà cột 'Age' > 30?", "df[df['Age'] > 30]")
nb.flashcard(11, "Khi tính toán giữa 2 Series, nếu index không khớp nhau hoàn toàn, chuyện gì sẽ xảy ra?", "pandas sẽ tự động căn chỉnh (data alignment). Các index xuất hiện ở cả hai sẽ được tính toán, các index chỉ có ở một bên sẽ nhận giá trị NaN.")
nb.flashcard(12, "Làm sao để loại bỏ (drop) một cột khỏi DataFrame mà không tạo ra bản sao mới (làm trực tiếp trên df gốc)?", "Sử dụng tham số inplace=True trong hàm drop: df.drop('col_name', axis=1, inplace=True)")

nb.checklist("Tôi đã nắm được:", [
    "Khái niệm Series và DataFrame",
    "Cách tạo Series và DataFrame từ các cấu trúc dữ liệu Python",
    "Phân biệt rõ ràng giữa .loc và .iloc",
    "Thực hiện slicing và filtering dữ liệu",
    "Sử dụng các hàm thống kê cơ bản như sum, mean, describe",
    "Phát hiện và xử lý cơ bản với dữ liệu thiếu (NaN)",
    "Khái niệm về Data Alignment trong pandas"
])

nb.save(r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\ch05_active.ipynb")
nb.summary()
