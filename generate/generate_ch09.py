import sys
sys.path.insert(0, r"c:\Users\ADMIN\Desktop\Python for DA\active_learning")
from notebook_helper import NotebookBuilder
import numpy as np

nb = NotebookBuilder()

# Header
nb.md("""# 📚 Chương 09: Vẽ biểu đồ và Trực quan hóa

**Nguồn:** Python for Data Analysis, 3rd Edition — Wes McKinney  
**Thời gian ước tính:** 2 buổi × 60 phút

---

## 🎯 Mục tiêu học tập

Sau chương này, bạn sẽ:
- Nắm vững các khái niệm cốt lõi của thư viện matplotlib (Figure, Axes/Subplot).
- Tùy chỉnh màu sắc, đường nét, điểm đánh dấu và chú thích trên biểu đồ.
- Sử dụng các hàm vẽ biểu đồ tích hợp sẵn của pandas cho Series và DataFrame.
- Tạo các biểu đồ thống kê chuyên nghiệp, hấp dẫn bằng seaborn.
- Ứng dụng trực quan hoá dữ liệu vào quá trình EDA (Exploratory Data Analysis).
""")

nb.code("""%matplotlib inline
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

plt.rc("figure", figsize=(10, 6))
np.random.seed(12345)
np.set_printoptions(precision=4, suppress=True)""")

# TIER 1
nb.tier_header(1, "Lý thuyết cốt lõi")
nb.md("""### 1.1. Matplotlib: Nền tảng của trực quan hóa

Matplotlib là thư viện nền tảng để vẽ biểu đồ trong Python. Cấu trúc của nó xoay quanh hai khái niệm chính:
- **Figure**: Toàn bộ bức tranh/khung hình chứa các biểu đồ. Một Figure có thể chứa nhiều Axes.
- **Axes (Subplot)**: Một hệ trục toạ độ đơn lẻ (nơi dữ liệu được vẽ lên). Mỗi Axes có các đối tượng phụ như tiêu đề (title), nhãn (label), và trục (x-axis, y-axis).

**Quy trình thông thường**: Tạo Figure -> Tạo Axes -> Vẽ dữ liệu lên Axes -> Tùy chỉnh (màu sắc, ticks, labels, legend) -> Hiển thị/Lưu.

### 1.2. Vẽ biểu đồ với pandas

Pandas tích hợp sẵn các phương thức `.plot()` giúp vẽ biểu đồ nhanh chóng trực tiếp từ Series và DataFrame. Các loại biểu đồ phổ biến:
- `plot.line()` (mặc định): Biểu đồ đường (Line plot)
- `plot.bar()`, `plot.barh()`: Biểu đồ cột/ngang (Bar plot)
- `plot.hist()`, `plot.density()`: Biểu đồ phân phối

### 1.3. Trực quan hóa thống kê với Seaborn

Seaborn xây dựng trên nền matplotlib, nhưng có giao diện đẹp hơn và chuyên dùng cho dữ liệu thống kê. Seaborn làm việc cực tốt với pandas DataFrame.
- `sns.barplot()`: Vẽ cột tính giá trị trung bình kèm khoảng tin cậy.
- `sns.histplot()`: Vẽ phân phối.
- `sns.regplot()`: Vẽ biểu đồ tán xạ kèm đường hồi quy.
- `sns.pairplot()`: Vẽ lưới các biểu đồ phân tán cho tất cả các cặp biến.
- `sns.catplot()`: Biểu đồ đa diện (facet grid) phân tách theo các biến phân loại.
""")

# TIER 2
nb.tier_header(2, "Code minh họa")

nb.md("### 2.1. Khởi tạo Figure và Subplots trong Matplotlib\nChúng ta thường dùng `plt.subplots()` để tạo cùng lúc một Figure và một (hoặc nhiều) Axes.")
nb.code("""# Tạo một Figure chứa 4 subplots (2 hàng x 2 cột)
fig, axes = plt.subplots(2, 2, sharex=True, sharey=True, figsize=(10, 6))

# Vẽ biểu đồ phân phối ngẫu nhiên lên từng subplot
for i in range(2):
    for j in range(2):
        axes[i, j].hist(np.random.standard_normal(500), bins=50, color="black", alpha=0.5)

# Tùy chỉnh khoảng cách giữa các subplots
fig.subplots_adjust(wspace=0, hspace=0)""")

nb.md("### 2.2. Màu sắc, Điểm đánh dấu (Markers) và Kiểu đường (Line Styles)\nBạn có thể tuỳ chỉnh đường vẽ để dễ phân biệt hơn.")
nb.code("""fig, ax = plt.subplots(figsize=(8, 5))
data = np.random.standard_normal(30).cumsum()

# Vẽ cùng một dữ liệu nhưng với các định dạng khác nhau
# marker='o': điểm tròn, linestyle='dashed': nét đứt
ax.plot(data, color="black", linestyle="dashed", marker="o", label="Default")
# drawstyle='steps-post': vẽ dạng bậc thang
ax.plot(data, color="blue", linestyle="dashed", drawstyle="steps-post", label="Steps-post")

# Hiển thị chú thích (Legend)
ax.legend()""")

nb.md("### 2.3. Cài đặt Ticks, Labels và Annotations\nĐiều chỉnh các điểm đánh dấu trên trục (ticks) và thêm text/mũi tên (annotations) vào đồ thị.")
nb.code("""fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(np.random.randn(1000).cumsum(), color="green", label="Random Walk")

# Cài đặt vị trí các ticks và thay đổi nhãn (labels)
ax.set_xticks([0, 250, 500, 750, 1000])
ax.set_xticklabels(["Bắt đầu", "Q1", "Q2", "Q3", "Kết thúc"], rotation=30, fontsize=10)

# Cài đặt tiêu đề trục và tiêu đề biểu đồ
ax.set_xlabel("Các giai đoạn")
ax.set_ylabel("Giá trị")
ax.set_title("Biểu đồ quá trình Random Walk")

# Thêm Annotation (chú thích bằng văn bản và mũi tên)
ax.annotate('Đỉnh giả định', xy=(250, 10), xytext=(350, 20),
            arrowprops=dict(facecolor='black', headwidth=4, width=2, headlength=4),
            horizontalalignment='left', verticalalignment='top')
ax.legend()""")

nb.md("### 2.4. Vẽ biểu đồ bằng pandas\nSử dụng pandas để vẽ biểu đồ trực tiếp từ DataFrame.")
nb.code("""# Tạo dữ liệu ngẫu nhiên
df = pd.DataFrame(np.random.uniform(size=(6, 4)),
                  index=["Một", "Hai", "Ba", "Bốn", "Năm", "Sáu"],
                  columns=pd.Index(["A", "B", "C", "D"], name="Nhóm"))

# Tạo biểu đồ cột ngang xếp chồng (Stacked Horizontal Bar Plot)
df.plot.barh(stacked=True, alpha=0.7, figsize=(8, 6), title="Biểu đồ cột xếp chồng từ DataFrame")""")

nb.md("### 2.5. Trực quan hóa dữ liệu với Seaborn\nSeaborn mạnh mẽ trong việc trực quan hoá các dữ liệu thống kê và mối quan hệ giữa các biến.")
nb.code("""# Đọc dataset ví dụ
tips = pd.read_csv("../pydata-book-3rd-edition/examples/tips.csv")
# Tính tỷ lệ tiền tip
tips["tip_pct"] = tips["tip"] / (tips["total_bill"] - tips["tip"])

# Cài đặt style trắng có lưới của seaborn
sns.set_style("whitegrid")

# sns.catplot: Biểu đồ phân loại đa diện
# Tách ra nhiều biểu đồ con (col="smoker", row="time") dựa trên các biến phân loại
sns.catplot(x="day", y="tip_pct", hue="time", col="smoker",
            kind="bar", data=tips[tips.tip_pct < 1])""")


# TIER 3
nb.tier_header(3, "Thí nghiệm tương tác")

nb.experiment(
    name="Thí nghiệm 1: Sắp xếp các Subplots",
    task_desc="Tạo một lưới subplot 2 hàng 1 cột (2x1). Vẽ một đường nét đứt màu đỏ trên subplot thứ nhất và một biểu đồ cột (histogram) màu xanh lá trên subplot thứ hai.",
    code_template='''fig, axes = plt.subplots(___, ___, figsize=(8, 6))
axes[0].plot(np.random.randn(50).cumsum(), color=___, linestyle=___)
axes[1].hist(np.random.randn(100), bins=20, color=___)
plt.show()''',
    hint="Sử dụng plt.subplots(2, 1). Màu đỏ là 'red', đường đứt là 'dashed' hoặc '--'. Màu xanh lá là 'green'.",
    solution='''fig, axes = plt.subplots(2, 1, figsize=(8, 6))
axes[0].plot(np.random.randn(50).cumsum(), color='red', linestyle='dashed')
axes[1].hist(np.random.randn(100), bins=20, color='green')
plt.show()''',
    assert_code='assert "fig" in locals(), "Chưa định nghĩa biến fig"'
)

nb.experiment(
    name="Thí nghiệm 2: Cài đặt Labels và Ticks",
    task_desc="Thay đổi tên trục X thành 'Chỉ số', trục Y thành 'Doanh thu' và tiêu đề đồ thị thành 'Báo cáo năm'.",
    code_template='''fig, ax = plt.subplots()
ax.plot([1, 2, 3, 4], [10, 20, 25, 30])
ax.set_xlabel(___)
ax.set_ylabel(___)
ax.set_title(___)
plt.show()''',
    hint="Dùng ax.set_xlabel('Chỉ số'), ax.set_ylabel('Doanh thu'), và ax.set_title('Báo cáo năm')",
    solution='''fig, ax = plt.subplots()
ax.plot([1, 2, 3, 4], [10, 20, 25, 30])
ax.set_xlabel('Chỉ số')
ax.set_ylabel('Doanh thu')
ax.set_title('Báo cáo năm')
plt.show()''',
    assert_code='assert "ax" in locals(), "Chưa khởi tạo trục ax"'
)

nb.experiment(
    name="Thí nghiệm 3: Dùng pandas vẽ biểu đồ",
    task_desc="Dùng phương thức `.plot.line()` của Series để vẽ biểu đồ đường ngẫu nhiên.",
    code_template='''s = pd.Series(np.random.randn(100).cumsum())
# TODO: Vẽ biểu đồ đường với tiêu đề "Pandas Line Plot"
s.plot.___(___)
plt.show()''',
    hint="s.plot.line(title='Pandas Line Plot')",
    solution='''s = pd.Series(np.random.randn(100).cumsum())
s.plot.line(title="Pandas Line Plot")
plt.show()''',
    assert_code='assert len(s) == 100, "Series có độ dài sai"'
)

nb.experiment(
    name="Thí nghiệm 4: Biểu đồ tán xạ Seaborn",
    task_desc="Sử dụng seaborn để vẽ biểu đồ hồi quy (regplot) giữa 'total_bill' và 'tip' từ dataframe `tips`.",
    code_template='''# tips dataframe đã được load ở trên
import seaborn as sns
sns.___(x=___, y=___, data=___)
plt.show()''',
    hint="Sử dụng sns.regplot với x='total_bill', y='tip', data=tips",
    solution='''import seaborn as sns
sns.regplot(x="total_bill", y="tip", data=tips)
plt.show()''',
    assert_code='assert "tips" in globals(), "Không tìm thấy dữ liệu tips"'
)

nb.experiment(
    name="Thí nghiệm 5: Refactor với seaborn",
    task_desc="Viết lại đoạn code tạo phân phối mật độ. Đổi từ pandas `.plot.density()` sang seaborn `kdeplot()` hoặc `histplot(kde=True)`.",
    code_template='''# Đoạn code cũ
# tips["total_bill"].plot.density()

# Viết lại bằng seaborn:
sns.___(data=tips, x=___, kde=___)
plt.show()''',
    hint="Sử dụng sns.histplot(data=tips, x='total_bill', kde=True)",
    solution='''sns.histplot(data=tips, x='total_bill', kde=True)
plt.show()''',
    assert_code='assert True'
)

# TIER 4
nb.tier_header(4, "Bài tập thực chiến")

nb.md("""Sử dụng tập dữ liệu **COVID-19 Data** hoặc một dataset bạn thích từ Kaggle. Dưới đây dùng một dataset giả lập về đại dịch.""")

nb.exercise(
    number=1,
    name="Khám phá dữ liệu Cơ bản",
    difficulty=1,
    dataset="COVID-19 Cases (Giả lập)",
    requirements=["Tạo một chuỗi thời gian ngẫu nhiên đại diện cho số ca nhiễm mới mỗi ngày (100 ngày).", "Vẽ biểu đồ đường (line plot).", "Thêm title, x-label, y-label."],
    rubric=["Tạo dữ liệu chuẩn (2đ)", "Vẽ được line plot (2đ)", "Thêm đủ title và labels (1đ)"]
)
nb.code("# Code bài tập 1 của bạn ở đây\n")

nb.exercise(
    number=2,
    name="So sánh các nhóm bằng Bar plot",
    difficulty=2,
    dataset="COVID-19 Cases theo Vùng",
    requirements=["Tạo DataFrame gồm 4 Vùng (Bắc, Trung, Nam, Tây) và 3 giai đoạn (Đợt 1, Đợt 2, Đợt 3) chứa số ca nhiễm.", "Dùng pandas vẽ biểu đồ cột (bar plot).", "Vẽ dưới dạng biểu đồ cột xếp chồng (stacked=True)."],
    rubric=["Tạo DataFrame thành công (2đ)", "Vẽ bar plot cơ bản (2đ)", "Áp dụng xếp chồng (stacked) chính xác (1đ)"]
)
nb.code("# Code bài tập 2 của bạn ở đây\n")

nb.exercise(
    number=3,
    name="Phân tích chuyên sâu với Seaborn",
    difficulty=3,
    dataset="tips.csv (sẵn có trong pandas/seaborn)",
    requirements=["Dùng `tips` dataset, vẽ biểu đồ dạng lưới (catplot hoặc pairplot) để đánh giá mối quan hệ giữa 'total_bill' và 'tip'.", "Phân tách màu (hue) theo giới tính ('sex').", "Chia cột (col) theo trạng thái hút thuốc ('smoker')."],
    rubric=["Chọn đúng hàm Seaborn (Ví dụ sns.relplot, sns.catplot) (2đ)", "Thiết lập đúng `hue='sex'` (1đ)", "Thiết lập đúng `col='smoker'` (2đ)"]
)
nb.code("# Code bài tập 3 của bạn ở đây\n")


# TIER 5
nb.tier_header(5, "Flashcard & Tự đánh giá")

nb.flashcard(1, "Sự khác biệt chính giữa Figure và Axes trong matplotlib là gì?", "Figure là khung vẽ tổng thể (cửa sổ), có thể chứa nhiều Axes. Axes là một đồ thị cụ thể gồm trục toạ độ (x, y), dữ liệu và các nhãn.")
nb.flashcard(2, "Làm thế nào để tạo một lưới 3 hàng, 2 cột các đồ thị con?", "Sử dụng `fig, axes = plt.subplots(3, 2)`")
nb.flashcard(3, "Tham số nào trong `plot.bar()` giúp vẽ các cột chồng lên nhau?", "Tham số `stacked=True`")
nb.flashcard(4, "Phương thức nào trong Seaborn thích hợp nhất để vẽ nhiều biến số đôi một?", "`sns.pairplot()`")
nb.flashcard(5, "Làm sao để vẽ một đồ thị phân phối (histogram) kết hợp với đường mật độ ước lượng (KDE) bằng Seaborn?", "Sử dụng `sns.histplot(data, kde=True)`")
nb.flashcard(6, "Cú pháp để thay đổi nhãn cho trục x trên 1 axes (ax) là gì?", "`ax.set_xlabel('Tên nhãn')`")
nb.flashcard(7, "Chức năng của tham số `alpha` trong vẽ đồ thị là gì?", "Điều chỉnh độ trong suốt của các yếu tố trên đồ thị (0 là hoàn toàn trong suốt, 1 là hoàn toàn đục).")
nb.flashcard(8, "Phương thức `.plot()` của pandas Series mặc định vẽ loại biểu đồ gì?", "Biểu đồ đường (Line plot).")
nb.flashcard(9, "Để thêm các chú thích (chữ và mũi tên chỉ vào biểu đồ), ta dùng phương thức nào của matplotlib Axes?", "`ax.annotate()`")
nb.flashcard(10, "Làm sao để đồ thị tự động hiển thị trong Jupyter Notebook mà không cần plt.show() (đối với backend mặc định)?", "Sử dụng magic command `%matplotlib inline` ở đầu notebook.")
nb.flashcard(11, "Khi vẽ biểu đồ cột bằng pandas, tham số nào đổi hướng từ cột dọc sang ngang?", "Sử dụng phương thức `plot.barh()` thay vì `plot.bar()`.")

nb.checklist("Tôi đã nắm được", [
    "Cấu trúc Figure và Axes của Matplotlib",
    "Tạo nhiều đồ thị con (subplots)",
    "Tinh chỉnh màu sắc, đường nét, và nhãn trên Matplotlib",
    "Thêm annotations (chữ, mũi tên) vào biểu đồ",
    "Vẽ line plot, bar plot, histogram bằng thư viện pandas",
    "Sử dụng Seaborn để trực quan hoá các mẫu dữ liệu phức tạp",
    "Biết dùng các hàm seaborn như barplot, histplot, regplot, pairplot, catplot"
])

nb.save(r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\ch09_active.ipynb")
nb.summary()
