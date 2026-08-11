import sys
import os

# Thêm đường dẫn để import notebook_helper
sys.path.insert(0, r"c:\Users\ADMIN\Desktop\Python for DA\active_learning")
from notebook_helper import NotebookBuilder

nb = NotebookBuilder()

# ----------------- INTRO -----------------
nb.md("""# 🚀 Mini Project 02: Data Explorer Dashboard (Trình khám phá Dữ liệu)

Chào mừng bạn đến với Mini Project thứ hai! Sau khi học xong Chương 5 (pandas cơ bản) và Chương 6 (đọc/ghi dữ liệu), bạn đã có đủ công cụ để xây dựng một quy trình khám phá dữ liệu toàn diện.

## Mục tiêu của dự án:
1. Load dữ liệu từ nhiều định dạng khác nhau (CSV, JSON).
2. Merge (kết hợp) các tập dữ liệu thành một `DataFrame` duy nhất bằng **pandas**.
3. Thực hiện Exploratory Data Analysis (EDA - Khám phá Dữ liệu).
4. Tạo ra các bảng tóm tắt thống kê, grouping và cross-tabulations.
5. Tổng hợp báo cáo các phát hiện (findings).

## Quy định đánh giá (Rubric): Tổng 20 điểm
- Bước 1 (4đ): Tải dữ liệu chính xác từ nhiều nguồn.
- Bước 2 (4đ): Kết hợp dữ liệu (merge/concat) thành công và xử lý được missing values cơ bản.
- Bước 3 (6đ): Trả lời đúng các câu hỏi EDA, sử dụng groupby/pivot_table hợp lý.
- Bước 4 (3đ): Tạo báo cáo thống kê cuối cùng rõ ràng.
- Bước 5 (3đ): Hoàn thành Bonus challenge.
""")

# ----------------- BƯỚC 1 -----------------
nb.tier_header(1, "Bước 1: Data Ingestion (Tải Dữ Liệu)")
nb.md("""Trong bước này, chúng ta sẽ tải hai tập dữ liệu:
1. **Dữ liệu Titanic** từ file CSV.
2. Bạn sẽ phải xử lý nó dưới dạng `DataFrame` của pandas.

**Yêu cầu:**
- Sử dụng `pd.read_csv` để đọc tập dữ liệu Titanic (chúng ta sẽ dùng dataset có sẵn hoặc từ file `train.csv` mẫu).
- Hiển thị 5 dòng đầu tiên.
""")

nb.code("""import pandas as pd
import numpy as np

# CODE CỦA BẠN Ở ĐÂY
# Gợi ý: file csv có thể lấy từ đường dẫn '../../pydata-book-3rd-edition/datasets/titanic/train.csv'
# df_csv = pd.read_csv('...')
""")

nb.md("""**Hint:** Kiểm tra đường dẫn cẩn thận. Bạn có thể dùng hàm `df.head()` để in 5 dòng đầu.""")
nb.code("""# (Kiểm tra lại shape và các cột của DataFrame)
# df_csv.shape
# df_csv.info()
""")

nb.md("""Bây giờ hãy thử tạo một mock dataset thứ 2 dạng dictionary và chuyển nó thành DataFrame để simulate dữ liệu JSON/API.""")
nb.code("""# Dữ liệu mô phỏng bổ sung thông tin cho Passenger
extra_data = {
    'PassengerId': [1, 2, 3, 4, 5],
    'Membership': ['Gold', 'Silver', 'Bronze', 'Gold', 'None'],
    'Discount_Code': ['DISC10', 'DISC05', None, 'DISC20', None]
}

# CODE CỦA BẠN: Chuyển dictionary này thành DataFrame `df_extra`
# df_extra = ...
""")

# ----------------- BƯỚC 2 -----------------
nb.tier_header(2, "Bước 2: Data Integration (Kết hợp Dữ liệu)")
nb.md("""Bây giờ bạn đã có `df_csv` (dữ liệu chính) và `df_extra` (dữ liệu bổ sung).
Hãy merge hai bảng này lại với nhau dựa trên cột `PassengerId`.

**Yêu cầu:**
- Dùng `pd.merge()` với kiểu join phù hợp (left join là an toàn nhất để không mất dữ liệu gốc).
- Gán kết quả vào biến `df_merged`.
""")

nb.code("""# CODE CỦA BẠN Ở ĐÂY
# df_merged = pd.merge(..., ..., on='...', how='...')
""")

nb.md("""Sau khi merge, hãy kiểm tra xem có bao nhiêu giá trị `NaN` trong từng cột của `df_merged`.""")
nb.code("""# CODE CỦA BẠN Ở ĐÂY
# Gợi ý: Dùng .isnull().sum()
""")

nb.md("""Điền các giá trị `NaN` trong cột `Membership` bằng chuỗi 'Unknown'.""")
nb.code("""# CODE CỦA BẠN Ở ĐÂY
# df_merged['Membership'] = df_merged['Membership'].fillna(...)
""")

# ----------------- BƯỚC 3 -----------------
nb.tier_header(3, "Bước 3: Exploratory Data Analysis (EDA)")
nb.md("""Chúng ta sẽ trả lời một số câu hỏi cơ bản về tập dữ liệu này.

**Câu hỏi 1:** Tỷ lệ sống sót (Survived) trung bình theo giới tính (Sex) là bao nhiêu?
Sử dụng `groupby`.
""")

nb.code("""# CODE CỦA BẠN Ở ĐÂY
# df_merged.groupby('...')['...'].mean()
""")

nb.md("""**Câu hỏi 2:** Số lượng hành khách trong mỗi hạng vé (Pclass) là bao nhiêu? Dùng `value_counts()`.""")
nb.code("""# CODE CỦA BẠN Ở ĐÂY
""")

nb.md("""**Câu hỏi 3:** Tìm độ tuổi (Age) trung bình của những người sống sót và những người không sống sót.""")
nb.code("""# CODE CỦA BẠN Ở ĐÂY
""")

nb.md("""**Câu hỏi 4:** Hãy tạo một `pivot_table` để xem tỷ lệ sống sót theo `Pclass` (hàng) và `Sex` (cột).""")
nb.code("""# CODE CỦA BẠN Ở ĐÂY
# pd.pivot_table(df_merged, values='...', index='...', columns='...', aggfunc='mean')
""")

# ----------------- BƯỚC 4 -----------------
nb.tier_header(4, "Bước 4: Báo cáo thống kê")
nb.md("""Tạo một DataFrame mới chứa thống kê tổng hợp (describe) cho các cột dạng số, và xuất nó ra file CSV mới.

**Yêu cầu:**
- Dùng `describe()` trên `df_merged`.
- Lưu kết quả ra file `titanic_summary.csv`.
""")

nb.code("""# CODE CỦA BẠN Ở ĐÂY
# summary_df = df_merged.describe()
# summary_df.to_csv(...)
""")

nb.md("""In ra `summary_df` để kiểm tra kết quả.""")
nb.code("""# CODE CỦA BẠN Ở ĐÂY
""")

# ----------------- BƯỚC 5 -----------------
nb.tier_header(5, "Bonus: Thử thách nâng cao")
nb.md("""**Thử thách:**
Hãy phân loại độ tuổi (Age) thành các nhóm (bins): 'Child' (0-12), 'Teen' (13-19), 'Adult' (20-59), 'Senior' (60+).
Gợi ý: Sử dụng `pd.cut()`.
""")

nb.code("""# CODE CỦA BẠN Ở ĐÂY
# bins = [0, 12, 19, 59, 100]
# labels = ['Child', 'Teen', 'Adult', 'Senior']
# df_merged['AgeGroup'] = pd.cut(..., bins=bins, labels=labels)
""")

nb.md("""Sau đó, tính tỷ lệ sống sót trung bình theo `AgeGroup`.""")
nb.code("""# CODE CỦA BẠN Ở ĐÂY
""")

nb.md("""## 🎉 Chúc mừng bạn đã hoàn thành Mini Project 02!
Hãy đối chiếu với Rubric ở đầu notebook để tự chấm điểm cho mình.
""")

# Tạo thư mục nếu chưa có
os.makedirs(r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\mini_projects", exist_ok=True)

# Lưu notebook
output_path = r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\mini_projects\mp02_data_explorer.ipynb"
nb.save(output_path)
print(f"Generated notebook at: {output_path}")
nb.summary()
