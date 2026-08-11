import sys
import os
sys.path.insert(0, r"c:\Users\ADMIN\Desktop\Python for DA\active_learning")
from notebook_helper import NotebookBuilder

nb = NotebookBuilder()

nb.md("""# 🏆 Mini Project 5: Capstone - End-to-End Data Analysis

**Nguồn dữ liệu:** `stock_px.csv` và `macrodata.csv` (Từ sách Python for Data Analysis)
**Mục tiêu:** Vận dụng toàn bộ kiến thức từ việc làm sạch, biến đổi dữ liệu, phân tích chuỗi thời gian, trực quan hóa đến xây dựng mô hình cơ bản.

---

## 🎯 Mục tiêu học tập
- Kết hợp nhiều kỹ năng phân tích dữ liệu trên một bài toán thực tế.
- Xử lý và phân tích chuỗi thời gian (Time Series).
- Khám phá mối quan hệ giữa các biến số kinh tế vĩ mô và giá cổ phiếu.
- Trực quan hóa dữ liệu nâng cao.
- Xây dựng mô hình hồi quy tuyến tính cơ bản để dự đoán.
""")

nb.tier_header(1, "Phase 1: Data Acquisition & Cleaning")

nb.md("""### 1.1 Khởi tạo và Tải dữ liệu
Đầu tiên, chúng ta sẽ import các thư viện cần thiết và tải hai tập dữ liệu: `stock_px.csv` (giá cổ phiếu) và `macrodata.csv` (dữ liệu vĩ mô).""")

nb.code("""import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm

# Đặt style cho biểu đồ
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_theme(style="whitegrid")

# Tải dữ liệu
# Lưu ý: Cập nhật đường dẫn tùy theo vị trí lưu file của bạn
stock_path = '../../pydata-book-3rd-edition/examples/stock_px.csv'
macro_path = '../../pydata-book-3rd-edition/examples/macrodata.csv'

try:
    stock_df = pd.read_csv(stock_path, parse_dates=True, index_col=0)
    macro_df = pd.read_csv(macro_path)
    print("Tải dữ liệu thành công!")
except FileNotFoundError:
    print("Vui lòng kiểm tra lại đường dẫn file.")
""")

nb.md("""### 1.2 Khám phá nhanh và Làm sạch dữ liệu (Data Cleaning)
Kiểm tra thông tin cơ bản, kiểu dữ liệu, và các giá trị bị thiếu (missing values). Đối với dữ liệu vĩ mô, chúng ta cần tạo một index thời gian (DatetimeIndex) từ các cột `year` và `quarter`.""")

nb.code("""# TODO: Hiển thị 5 dòng đầu tiên của stock_df và macro_df
print("Stock Data:")
display(stock_df.head())

print("\nMacro Data:")
display(macro_df.head())

# TODO: Kiểm tra thông tin missing values
print("\nThông tin missing values - Stock:")
print(stock_df.info())

print("\nThông tin missing values - Macro:")
print(macro_df.info())
""")

nb.md("""**Xử lý dữ liệu thời gian cho Macro Data:**
Tập dữ liệu `macrodata` có các cột `year` và `quarter`. Chúng ta sẽ chuyển đổi chúng thành kiểu `PeriodIndex` và sau đó thành `DatetimeIndex` để dễ dàng kết hợp (merge) với dữ liệu cổ phiếu.""")

nb.code("""# Chuyển đổi year và quarter thành DatetimeIndex
index = pd.PeriodIndex(year=macro_df['year'], quarter=macro_df['quarter'], freq='Q-DEC')
macro_df.index = index.to_timestamp('D', 'end')

# Xóa các cột không cần thiết
macro_df = macro_df.drop(['year', 'quarter'], axis=1)

print("Macro Data sau khi xử lý thời gian:")
display(macro_df.head())
""")


nb.tier_header(2, "Phase 2: Exploratory Data Analysis (EDA)")

nb.md("""### 2.1 Phân tích tổng quan (Overview Analysis)
Sử dụng `.describe()` để có cái nhìn thống kê tổng quan về phân phối của giá cổ phiếu và các chỉ số kinh tế vĩ mô.""")

nb.code("""# TODO: Sử dụng describe() cho cả hai dataset
print("Thống kê mô tả - Stock:")
display(stock_df.describe())

print("\nThống kê mô tả - Macro:")
display(macro_df.describe())
""")

nb.md("""### 2.2 Biểu đồ giá cổ phiếu qua thời gian
Vẽ biểu đồ giá đóng cửa của các mã cổ phiếu trong `stock_df` (ví dụ: AAPL, MSFT, XOM, SPX).""")

nb.code("""# Vẽ biểu đồ giá cổ phiếu
fig, ax = plt.subplots(figsize=(12, 6))
stock_df.plot(ax=ax)
ax.set_title('Giá Cổ Phiếu và Chỉ số SPX qua các năm', fontsize=16)
ax.set_xlabel('Thời gian (Năm)')
ax.set_ylabel('Giá (USD)')
plt.legend(title='Ticker')
plt.tight_layout()
plt.show()
""")


nb.tier_header(3, "Phase 3: Time Series Analysis")

nb.md("""### 3.1 Tính toán Lợi nhuận (Returns)
Lợi nhuận theo ngày (daily returns) là một chỉ số quan trọng trong tài chính. Thường được tính bằng phần trăm thay đổi (`pct_change()`).""")

nb.code("""# Tính daily returns cho stock_df
# Dùng pct_change() và bỏ đi dòng đầu tiên (NaN)
returns = stock_df.pct_change().dropna()

print("Daily Returns (Lợi nhuận theo ngày):")
display(returns.head())
""")

nb.md("""### 3.2 Đường trung bình động (Rolling Moving Averages)
Đường trung bình động giúp làm mượt (smooth) chuỗi thời gian và xác định xu hướng (trend). Tính Moving Average (MA) 50 ngày và 200 ngày cho cổ phiếu AAPL.""")

nb.code("""# Tính MA 50 và 200 ngày cho AAPL
aapl_px = stock_df['AAPL']
ma50 = aapl_px.rolling(window=50, min_periods=20).mean()
ma200 = aapl_px.rolling(window=200, min_periods=50).mean()

# Vẽ biểu đồ
plt.figure(figsize=(12, 6))
aapl_px.plot(label='AAPL Close')
ma50.plot(label='MA 50 Days', linestyle='--')
ma200.plot(label='MA 200 Days', linestyle='-.')
plt.title('Apple (AAPL) - Giá Đóng Cửa và Đường Trung Bình Động', fontsize=16)
plt.legend()
plt.show()
""")

nb.md("""### 3.3 Resampling
Chuyển đổi tần suất dữ liệu cổ phiếu từ ngày (daily) sang tháng (monthly) bằng cách lấy giá trị trung bình hoặc giá trị cuối tháng.""")

nb.code("""# Resample dữ liệu cổ phiếu theo tháng (Month End - 'M' hoặc 'ME')
# Lấy giá đóng cửa cuối tháng
monthly_stock = stock_df.resample('ME').last()

print("Dữ liệu giá cổ phiếu theo tháng:")
display(monthly_stock.head())
""")


nb.tier_header(4, "Phase 4: Group Analysis & Correlation")

nb.md("""### 4.1 Tính toán Tương quan (Correlation)
Sử dụng hàm `.corr()` để xem mối tương quan giữa lợi nhuận của các cổ phiếu với nhau và với chỉ số thị trường (SPX).""")

nb.code("""# Tính ma trận tương quan của daily returns
corr_matrix = returns.corr()

print("Ma trận tương quan:")
display(corr_matrix)

# Trực quan hóa bằng Heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", vmin=-1, vmax=1)
plt.title('Heatmap Tương Quan Lợi Nhuận Cổ Phiếu')
plt.show()
""")

nb.md("""### 4.2 Hợp nhất dữ liệu (Merge Data)
Hợp nhất lợi nhuận tháng (monthly returns) của `SPX` với dữ liệu vĩ mô `macro_df` (như lạm phát `infl`, tăng trưởng `realgdp`) để phân tích.""")

nb.code("""# Tính monthly returns
monthly_returns = monthly_stock.pct_change().dropna()

# Resample macro_df sang tháng (Forward Fill vì macro thường là quý)
macro_monthly = macro_df.resample('ME').ffill()

# Merge (Join) 2 DataFrame dựa trên index
combined_data = pd.merge(monthly_returns[['SPX']], macro_monthly[['infl', 'realgdp', 'unemp']], left_index=True, right_index=True, how='inner')

print("Dữ liệu sau khi merge (SPX Returns và Macro Variables):")
display(combined_data.head())
""")


nb.tier_header(5, "Phase 5: Statistical Modeling")

nb.md("""### 5.1 Hồi quy tuyến tính (Linear Regression)
Chúng ta sẽ dùng thư viện `statsmodels` để xây dựng mô hình hồi quy tuyến tính. Mục tiêu: Xem tỷ lệ thất nghiệp (`unemp`) và lạm phát (`infl`) ảnh hưởng thế nào đến lợi nhuận của `SPX`.""")

nb.code("""# Chuẩn bị dữ liệu cho mô hình (X và y)
# Biến phụ thuộc (y)
y = combined_data['SPX']
# Các biến độc lập (X)
X = combined_data[['infl', 'unemp']]
# Thêm hằng số (intercept) vào X
X = sm.add_constant(X)

# Xây dựng và huấn luyện mô hình OLS (Ordinary Least Squares)
model = sm.OLS(y, X)
results = model.fit()

# Hiển thị tóm tắt kết quả
print(results.summary())
""")

nb.md("""### 5.2 Dự đoán đơn giản (Simple Predictions)
Sử dụng mô hình vừa xây dựng để dự đoán lợi nhuận SPX dựa trên tập dữ liệu `X` hiện tại và so sánh với thực tế qua biểu đồ Scatter.""")

nb.code("""# Dự đoán
combined_data['SPX_Pred'] = results.predict(X)

# Vẽ biểu đồ so sánh Thực tế vs Dự đoán
plt.figure(figsize=(8, 8))
plt.scatter(combined_data['SPX'], combined_data['SPX_Pred'], alpha=0.6)
plt.plot([-0.2, 0.2], [-0.2, 0.2], color='red', linestyle='--') # Đường hoàn hảo
plt.xlabel('Thực tế (SPX Returns)')
plt.ylabel('Dự đoán (SPX_Pred)')
plt.title('Hồi quy: Lợi nhuận SPX Thực tế vs Dự đoán')
plt.grid(True)
plt.show()
""")


nb.tier_header(6, "Experiments & Exercises")

nb.experiment(
    name="1. Xử lý Missing Values Kỹ Hơn",
    task_desc="Thay vì chỉ `.dropna()` khi tính returns, hãy thử fill missing values bằng phương pháp `ffill` trước khi tính returns. Kiểm tra xem điều này có thay đổi số lượng dòng của `returns` không.",
    code_template="""# TODO: Xử lý missing values bằng ffill trước khi tính returns
stock_filled = stock_df._____
returns_experiment = stock_filled._____
print("Số dòng sau ffill:", len(returns_experiment))
""",
    hint="Sử dụng hàm `.ffill()` cho DataFrame.",
    solution="""stock_filled = stock_df.ffill()
returns_experiment = stock_filled.pct_change().dropna()
print("Số dòng sau ffill:", len(returns_experiment))""",
    assert_code="assert 'returns_experiment' in locals(), 'Bạn chưa tạo biến returns_experiment'"
)

nb.experiment(
    name="2. Rolling Correlation",
    task_desc="Tính tương quan trượt (rolling correlation) 60 ngày giữa lợi nhuận của AAPL và SPX.",
    code_template="""# TODO: Tính Rolling Correlation window=60
corr_aapl_spx = returns['AAPL'].____(window=____).corr(returns['____'])

# Trực quan hóa
corr_aapl_spx.plot(title='Rolling 60-day Correlation: AAPL vs SPX')
""",
    hint="Dùng phương thức `.rolling(window=...).corr(...)`",
    solution="""corr_aapl_spx = returns['AAPL'].rolling(window=60).corr(returns['SPX'])
corr_aapl_spx.plot(title='Rolling 60-day Correlation: AAPL vs SPX')""",
    assert_code="assert 'corr_aapl_spx' in locals()"
)

nb.experiment(
    name="3. Modeling Tinh Chỉnh",
    task_desc="Hãy xây dựng lại mô hình Hồi quy ở Phase 5 nhưng lần này biến phụ thuộc (y) là lợi nhuận của AAPL thay vì SPX.",
    code_template="""# TODO: Modeling với y = AAPL Returns
y_aapl = _____
X_macro = sm.add_constant(combined_data[['infl', 'unemp']])

model_aapl = sm.OLS(y_aapl, X_macro)
results_aapl = model_aapl._____()
print(results_aapl.summary())
""",
    hint="Cần lấy lợi nhuận tháng của AAPL tương tự như cách lấy SPX (từ `monthly_returns`)",
    solution="""y_aapl = monthly_returns['AAPL'].loc[combined_data.index]
X_macro = sm.add_constant(combined_data[['infl', 'unemp']])
model_aapl = sm.OLS(y_aapl, X_macro)
results_aapl = model_aapl.fit()
print(results_aapl.summary())""",
    assert_code="assert 'results_aapl' in locals()"
)


nb.exercise(
    number=1,
    name="Phân tích Chuỗi thời gian chuyên sâu",
    difficulty=2,
    dataset="stock_px.csv",
    requirements=[
        "Tính toán MACD (Moving Average Convergence Divergence) cơ bản cho cổ phiếu MSFT.",
        "MACD Line = 12-day EMA - 26-day EMA.",
        "Signal Line = 9-day EMA của MACD Line.",
        "Vẽ biểu đồ thể hiện Giá, MACD Line và Signal Line."
    ],
    rubric=[
        "Tính đúng EMA 12 và 26 (3đ)",
        "Tính đúng MACD Line và Signal Line (4đ)",
        "Vẽ biểu đồ hiển thị rõ ràng, có legend và title (3đ)"
    ]
)

nb.code("""# TODO: Viết code cho Exercise 1 ở đây
""")

nb.exercise(
    number=2,
    name="Phân tích Vĩ mô Nâng cao",
    difficulty=3,
    dataset="macrodata.csv",
    requirements=[
        "Tính sự thay đổi phần trăm (tốc độ tăng trưởng) của `realgdp` theo từng quý.",
        "Xác định các giai đoạn suy thoái (Recession): 2 quý liên tiếp có tốc độ tăng trưởng GDP âm.",
        "In ra các thời điểm (Năm-Quý) xảy ra suy thoái."
    ],
    rubric=[
        "Tính đúng phần trăm thay đổi GDP (3đ)",
        "Sử dụng logic hợp lý (ví dụ: shift, so sánh điều kiện) để tìm suy thoái (5đ)",
        "In ra kết quả chính xác, định dạng dễ đọc (2đ)"
    ]
)

nb.code("""# TODO: Viết code cho Exercise 2 ở đây
""")

nb.exercise(
    number=3,
    name="Capstone Final Report",
    difficulty=3,
    dataset="Cả 2 datasets",
    requirements=[
        "Viết một báo cáo ngắn gọn (bằng Markdown) kết luận về dự án này.",
        "Dựa vào phân tích mô hình hồi quy ở Phase 5: Nhận xét mức độ ảnh hưởng của lạm phát và thất nghiệp đến SPX.",
        "Chỉ ra những hạn chế của mô hình đơn giản này."
    ],
    rubric=[
        "Trình bày rõ ràng, cấu trúc mạch lạc (4đ)",
        "Nhận xét chính xác dựa trên p-value và coefficient từ bảng summary (4đ)",
        "Nêu được ít nhất 2 hạn chế (2đ)"
    ]
)

nb.md("""### Báo cáo Capstone của bạn:
(Viết markdown vào đây)
""")


nb.tier_header(7, "Phase 6: Flashcards & Tự đánh giá")

nb.flashcard(1, "Để resample dữ liệu theo ngày cuối tháng, ta dùng frequency string nào?", "`'ME'` hoặc `'M'`.")
nb.flashcard(2, "Hàm nào trong pandas được dùng để tính phần trăm thay đổi giữa dòng hiện tại và dòng trước đó?", "`pct_change()`")
nb.flashcard(3, "Để nối hai DataFrame theo thời gian (dựa trên index), phương thức nào thường được ưu tiên nhất?", "`pd.merge(df1, df2, left_index=True, right_index=True)` hoặc `df1.join(df2)`.")
nb.flashcard(4, "Trong thư viện `statsmodels`, hàm nào dùng để thêm hằng số (intercept) vào mảng biến độc lập X?", "`sm.add_constant(X)`")
nb.flashcard(5, "R-squared trong bảng kết quả hồi quy (OLS summary) biểu thị điều gì?", "Tỷ lệ phần trăm sự biến thiên của biến phụ thuộc (y) có thể được giải thích bởi các biến độc lập (X).")
nb.flashcard(6, "Khi `p-value` của một biến lớn hơn 0.05, điều này có ý nghĩa gì trong kiểm định giả thuyết hồi quy?", "Không đủ bằng chứng thống kê để bác bỏ giả thuyết H0; biến đó có thể không có ảnh hưởng ý nghĩa lên biến phụ thuộc.")
nb.flashcard(7, "Sự khác nhau cơ bản giữa `ffill()` và `bfill()` trong xử lý missing values của chuỗi thời gian là gì?", "`ffill()` điền bằng giá trị TRƯỚC đó (Forward fill), `bfill()` điền bằng giá trị SAU đó (Backward fill).")
nb.flashcard(8, "Một chiến lược phổ biến để làm mượt nhiễu trong biểu đồ giá chứng khoán là gì?", "Sử dụng đường trung bình động (Rolling Moving Average).")
nb.flashcard(9, "Kiểu dữ liệu nào trong Pandas tốt nhất để biểu diễn các quý trong năm (ví dụ: Q1 2009)?", "`Period` và `PeriodIndex`.")
nb.flashcard(10, "Lệnh nào để huấn luyện mô hình OLS sau khi đã khởi tạo `model = sm.OLS(y, X)`?", "`results = model.fit()`")

nb.checklist("Capstone Completion Checklist", [
    "Tôi đã biết cách làm sạch và ghép nối (merge) các tập dữ liệu có index thời gian.",
    "Tôi hiểu cách tính lợi nhuận chứng khoán và các chỉ số moving average.",
    "Tôi biết dùng `resample` để chuyển đổi tần suất dữ liệu.",
    "Tôi có thể tự chạy một mô hình hồi quy tuyến tính đơn giản bằng `statsmodels`.",
    "Tôi biết cách đọc và đánh giá các chỉ số từ bảng `summary()` của mô hình hồi quy."
])

import os
os.makedirs(r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\mini_projects", exist_ok=True)
nb.save(r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\mini_projects\mp05_capstone.ipynb")
nb.summary()
