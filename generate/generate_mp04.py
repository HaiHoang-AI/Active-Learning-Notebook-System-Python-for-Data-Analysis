import sys
import os
sys.path.insert(0, r"c:\Users\ADMIN\Desktop\Python for DA\active_learning")
from notebook_helper import NotebookBuilder

nb = NotebookBuilder()

nb.md("""# 📊 Mini Project 4: Visual Analytics Report (Báo cáo Phân tích Trực quan)

**Nguồn tham khảo:** Python for Data Analysis, 3rd Edition — Wes McKinney (Chương 9 & 10)  
**Thời gian ước tính:** 2-3 giờ

---

## 🎯 Mục tiêu dự án
Trong dự án này, bạn sẽ áp dụng kiến thức từ **Chương 9 (Visualization)** và **Chương 10 (Groupby/Aggregation)** để tạo một báo cáo phân tích dữ liệu chuyên nghiệp.

**Yêu cầu:**
1. Load và chuẩn bị dữ liệu (`tips.csv`).
2. Thực hiện các thao tác gom nhóm (`groupby`) và bảng chéo (`pivot_table`).
3. Tạo ít nhất 6 loại biểu đồ (line, bar, histogram, scatter, box, heatmap).
4. Thêm đầy đủ tiêu đề (titles), nhãn trục (labels), chú giải (legends), và chú thích (annotations).
5. Viết nhận xét phân tích cho từng biểu đồ.
6. Xây dựng một dashboard tổng hợp ở cuối dự án bằng subplots.

---
""")

nb.tier_header(1, "Phần 1: Chuẩn bị Dữ liệu (Data Preparation)")
nb.md("""
Đầu tiên, chúng ta cần import các thư viện cần thiết và load dữ liệu.
Hãy đảm bảo bạn khai báo `%matplotlib inline` để biểu đồ hiển thị ngay trong notebook.
""")

nb.code("""import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Thiết lập hiển thị biểu đồ trong notebook
%matplotlib inline

# Thiết lập style cho seaborn
sns.set_theme(style="whitegrid")
""")

nb.md("""
### Load dataset
Tập dữ liệu chúng ta sử dụng là `tips.csv` chứa thông tin về các bữa ăn tại một nhà hàng, bao gồm tổng hóa đơn, tiền tip, giới tính người trả tiền, có hút thuốc không, ngày trong tuần, thời gian (bữa trưa/tối), và số lượng người.
""")

nb.code("""# TODO: Đọc dữ liệu từ file tips.csv
# Gợi ý đường dẫn: '../../pydata-book-3rd-edition/examples/tips.csv'
# df_tips = pd.read_csv(...)
# df_tips.head()
""")

nb.md("""
### Tính toán các feature mới
Trước khi trực quan hóa, hãy tạo một cột mới tên là `tip_pct` (tỷ lệ tiền tip trên tổng hóa đơn).
""")

nb.code("""# TODO: Tạo cột 'tip_pct' = tip / total_bill
# df_tips['tip_pct'] = ...
""")


nb.tier_header(2, "Phần 2: Trực quan hóa Khám phá (Exploratory Visualizations)")
nb.md("""
Trong phần này, bạn sẽ tạo các biểu đồ đơn lẻ để khám phá các khía cạnh khác nhau của dữ liệu. Nhớ thêm title, labels và insights cho mỗi biểu đồ.
""")

nb.md("### 1. Histogram: Phân phối của tổng hóa đơn (total_bill)")
nb.code("""# TODO: Vẽ histogram cho cột total_bill sử dụng matplotlib hoặc seaborn
# Nhớ thêm plt.title(), plt.xlabel(), plt.ylabel()
""")
nb.md("**📝 Insight 1:** [Viết nhận xét của bạn về phân phối của total_bill ở đây. Ví dụ: Hóa đơn tập trung nhiều nhất ở khoảng nào? Có outliers không?]")

nb.md("### 2. Bar Chart: Tiền tip trung bình theo ngày trong tuần")
nb.code("""# TODO: Sử dụng groupby để tính trung bình tiền tip theo 'day' (ngày trong tuần)
# Vẽ bar chart hiển thị kết quả.
# Gợi ý: sns.barplot() có thể tự động tính trung bình, hoặc bạn vẽ từ series kết quả groupby.
""")
nb.md("**📝 Insight 2:** [Ngày nào có tiền tip trung bình cao nhất? Tại sao bạn nghĩ như vậy?]")

nb.md("### 3. Box Plot: Sự phân tán của tỷ lệ tiền tip (tip_pct) theo thời gian (time)")
nb.code("""# TODO: Vẽ box plot để so sánh tip_pct giữa bữa trưa (Lunch) và bữa tối (Dinner)
""")
nb.md("**📝 Insight 3:** [Sự khác biệt về tỷ lệ tip giữa bữa trưa và bữa tối là gì? Có nhiều outliers không?]")

nb.md("### 4. Scatter Plot: Mối quan hệ giữa total_bill và tip")
nb.code("""# TODO: Vẽ scatter plot giữa total_bill (trục x) và tip (trục y)
# Phân biệt màu sắc (hue) theo giới tính (sex) hoặc việc hút thuốc (smoker)
""")
nb.md("**📝 Insight 4:** [Mối quan hệ này có tuyến tính không? Có sự khác biệt rõ rệt nào giữa các nhóm màu sắc không?]")

nb.md("### 5. Line Chart: Sự thay đổi qua từng giao dịch")
nb.md("Dù tips.csv không phải là dữ liệu time-series thực sự, nhưng để thực hành, hãy giả sử các hàng được sắp xếp theo thời gian và vẽ biểu đồ đường cho 50 giao dịch đầu tiên.")
nb.code("""# TODO: Lấy 50 dòng đầu tiên và vẽ line chart cho cột total_bill
""")
nb.md("**📝 Insight 5:** [Biểu đồ có xu hướng gì không hay dao động ngẫu nhiên?]")

nb.md("### 6. Heatmap: Bảng chéo (Pivot Table) tiền tip trung bình")
nb.code("""# TODO: Tạo một pivot_table với index là 'day', columns là 'time', values là 'tip', aggfunc='mean'
# Sau đó vẽ heatmap cho bảng chéo này bằng sns.heatmap()
# Thêm tham số annot=True để hiển thị giá trị trên biểu đồ
""")
nb.md("**📝 Insight 6:** [Tổ hợp ngày và bữa ăn nào mang lại tiền tip trung bình cao nhất?]")


nb.tier_header(3, "Phần 3: Tổng hợp phân tích nâng cao (Advanced Aggregations)")
nb.md("""
Hãy sử dụng những kỹ năng từ Chương 10 để tính toán những thống kê phức tạp hơn trước khi đưa vào Dashboard.
""")

nb.code("""# TODO: Groupby theo 'day' và 'smoker'
# Tính các thống kê: mean, min, max, count cho cột 'tip_pct'
# Gợi ý: sử dụng phương thức .agg()
""")

nb.md("Bạn có thể thấy rõ hơn những phân khúc khách hàng nào hào phóng nhất dựa trên bảng tổng hợp này.")


nb.tier_header(4, "Phần 4: Dashboard Tổng hợp (Final Dashboard)")
nb.md("""
Sử dụng **Subplots** trong Matplotlib (`plt.subplots`) để kết hợp ít nhất 4 biểu đồ mà bạn thấy thú vị nhất vào chung một figure lớn (ví dụ: lưới 2x2).

Hãy coi đây là một báo cáo gửi cho Quản lý nhà hàng, do đó cần:
1. Title tổng thể cho toàn bộ figure (`fig.suptitle`).
2. Label và title rõ ràng cho từng subplot con.
3. Kích thước figure đủ lớn (`figsize=(15, 10)`).
4. Các biểu đồ không bị đè chữ lên nhau (`plt.tight_layout()`).
""")

nb.code("""# TODO: Tạo Dashboard lưới 2x2
fig, axes = plt.subplots(2, 2, figsize=(15, 10))
fig.suptitle('Báo cáo Phân tích Trực quan - Dữ liệu Nhà Hàng Tips', fontsize=18, fontweight='bold')

# Subplot 1 (Góc trên trái)
# ... code vẽ vào axes[0, 0] ...

# Subplot 2 (Góc trên phải)
# ... code vẽ vào axes[0, 1] ...

# Subplot 3 (Góc dưới trái)
# ... code vẽ vào axes[1, 0] ...

# Subplot 4 (Góc dưới phải)
# ... code vẽ vào axes[1, 1] ...

plt.tight_layout()
plt.show()
""")


nb.tier_header(5, "Phần 5: Đánh giá và Tự chấm điểm (Rubric)")
nb.md("""
Bạn hãy tự chấm điểm dự án của mình dựa trên Rubric sau (Tổng: 25 điểm):

| Tiêu chí | Điểm tối đa | Điểm tự chấm |
|----------|-------------|--------------|
| 1. Dữ liệu load thành công & tính toán feature mới chuẩn xác | 3đ | ___/3đ |
| 2. Histogram + Bar Chart hoàn thiện, có title/labels | 4đ | ___/4đ |
| 3. Box Plot + Scatter Plot hoàn thiện, sử dụng `hue` | 4đ | ___/4đ |
| 4. Line Chart + Heatmap hoàn thiện (heatmap có `annot=True`) | 4đ | ___/4đ |
| 5. Dashboard 2x2 sử dụng subplots, có `suptitle`, sắp xếp đẹp | 5đ | ___/5đ |
| 6. Đầy đủ các nhận xét (Insights) cho từng biểu đồ, phân tích hợp lý | 5đ | ___/5đ |

**Tổng kết (Feedback cho bản thân):**
- Điểm mạnh của tôi trong dự án này: ...
- Kỹ năng tôi cần cải thiện (matplotlib vs seaborn, groupby syntax, v.v.): ...
""")

os.makedirs(r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\mini_projects", exist_ok=True)
nb.save(r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\mini_projects\mp04_visual_analytics.ipynb")
nb.summary()
