import sys
import os

# Đảm bảo đường dẫn module được thêm vào
sys.path.insert(0, r"c:\Users\ADMIN\Desktop\Python for DA\active_learning")
from notebook_helper import NotebookBuilder

# Tạo thư mục nếu chưa có
os.makedirs(r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\mini_projects", exist_ok=True)

nb = NotebookBuilder()

# ---------------------------------------------------------------------
# INTRO
# ---------------------------------------------------------------------
nb.md("""# 🛠️ Mini Project 1: NumPy Data Cruncher

**Mục tiêu:** Vận dụng kiến thức từ Chương 3 (Python cơ bản) và Chương 4 (NumPy) để xử lý một tập dữ liệu thực tế mà KHÔNG sử dụng pandas. Dự án này giúp bạn rèn luyện tư duy xử lý mảng và hiểu cơ chế hoạt động của dữ liệu tabular (dạng bảng) từ mức cơ sở.

**Kỹ năng đạt được:**
- Đọc và xử lý file văn bản bằng Python thuần (built-in).
- Bóc tách, làm sạch và chuyển đổi dữ liệu list sang NumPy array.
- Tính toán thống kê và thực hiện các phép toán vector hóa trên mảng.
- Trích xuất dữ liệu có điều kiện (boolean indexing).
- Ghi kết quả ra file mới.

---

## 📋 Giới thiệu tập dữ liệu

Chúng ta sẽ làm việc với tập dữ liệu **Tips** (tiền boa), bao gồm thông tin về các hóa đơn tại một nhà hàng:
- `total_bill`: Tổng hóa đơn (đô la)
- `tip`: Tiền boa (đô la)
- `smoker`: Khách có hút thuốc không (Yes/No)
- `day`: Ngày trong tuần (Thur, Fri, Sat, Sun)
- `time`: Bữa ăn (Lunch/Dinner)
- `size`: Số người trong bàn

**Đường dẫn file gốc:** `../../pydata-book-3rd-edition/examples/tips.csv`
""")

nb.md("""
> 💡 **Lưu ý:** Đảm bảo bạn chạy dự án này trên cùng cấu trúc thư mục với mã nguồn gốc của sách, hoặc điều chỉnh lại đường dẫn cho phù hợp.
""")

# ---------------------------------------------------------------------
# STEP 1
# ---------------------------------------------------------------------
nb.tier_header(1, "Bước 1: Khởi động - Đọc file bằng Python thuần")
nb.md("""
Ở bước này, bạn cần sử dụng hàm `open()` của Python để đọc file CSV, bỏ qua dòng tiêu đề (header), và trích xuất các cột `total_bill` và `tip` ra thành hai list riêng biệt. 

**Tại sao phải làm vậy?** 
Trong thực tế, bạn không phải lúc nào cũng có sẵn thư viện ngoài. Hiểu cách parse file thô là kỹ năng debug rất tốt.
""")

nb.md("""
**Hướng dẫn:**
1. Dùng `with open(filepath, 'r') as f:` để mở file an toàn.
2. Dùng `.readline()` để đọc và bỏ qua header.
3. Dùng một vòng lặp `for line in f:` để duyệt qua phần còn lại.
4. `.strip()` để xóa ký tự xuống dòng và `.split(',')` để tách các giá trị.
5. `total_bill` nằm ở cột 0, `tip` nằm ở cột 1. Hãy nhớ ép kiểu sang `float`.
""")

nb.code("""# TODO: Hoàn thành đoạn code sau
filepath = '../../pydata-book-3rd-edition/examples/tips.csv'

bills_list = []
tips_list = []

# YOUR CODE HERE
# Mở file và xử lý từng dòng
""")

nb.md("""
Chạy ô code dưới đây để kiểm tra kết quả của bạn.
""")

nb.code("""# Kiểm tra nhanh
print(f"Số lượng bản ghi: {len(bills_list)}")
print(f"3 hóa đơn đầu tiên: {bills_list[:3]}")
print(f"3 tiền boa đầu tiên: {tips_list[:3]}")

# Kết quả kỳ vọng: 
# Số lượng bản ghi: 244
# 3 hóa đơn đầu tiên: [16.99, 10.34, 21.01]
""")

# ---------------------------------------------------------------------
# STEP 2
# ---------------------------------------------------------------------
nb.tier_header(2, "Bước 2: Nâng cấp - Chuyển đổi sang NumPy Array")
nb.md("""
List của Python rất linh hoạt nhưng tốc độ tính toán chậm vì lưu trữ phân tán trong bộ nhớ và mỗi phần tử là một đối tượng độc lập. 

NumPy Array lưu trữ dữ liệu liền kề (contiguous) và cùng một kiểu (homogeneous), giúp các phép toán nhanh hơn nhiều lần nhờ cơ chế **Vectorization**.
""")

nb.md("""
**Hướng dẫn:**
Sử dụng `np.array()` để chuyển đổi `bills_list` và `tips_list` thành `bills_arr` và `tips_arr`.
""")

nb.code("""import numpy as np

# TODO: Chuyển list sang numpy array 1D
# bills_arr = ...
# tips_arr = ...

# YOUR CODE HERE
""")

nb.md("""
Kiểm tra xem mảng đã chuyển đổi thành công chưa. Type của mảng phải là `numpy.ndarray` và kiểu dữ liệu phần tử (`dtype`) là `float64`.
""")

nb.code("""# Kiểm tra kiểu dữ liệu
print("Type of bills_arr:", type(bills_arr))
print("Data type:", bills_arr.dtype)
print("Shape:", bills_arr.shape)
""")

# ---------------------------------------------------------------------
# STEP 3
# ---------------------------------------------------------------------
nb.tier_header(3, "Bước 3: Phân tích - Thống kê mô tả (Descriptive Stats)")
nb.md("""
Bây giờ dữ liệu đã ở dạng mảng NumPy, hãy tính toán các giá trị thống kê quan trọng.

**Yêu cầu 1:**
Tính trung bình (mean), nhỏ nhất (min), và lớn nhất (max) của `total_bill`.
""")

nb.code("""# TODO: Tính toán thống kê hóa đơn
# avg_bill = ...
# max_bill = ...
# min_bill = ...

# YOUR CODE HERE

# print(f"Hóa đơn - Trung bình: ${avg_bill:.2f}, Lớn nhất: ${max_bill:.2f}, Nhỏ nhất: ${min_bill:.2f}")
""")

nb.md("""
**Yêu cầu 2:**
Tính toán tỷ lệ phần trăm tiền boa so với tổng hóa đơn (`tip / total_bill * 100`) cho mỗi bàn, sau đó tính trung bình của toàn bộ các phần trăm này.

Đây chính là sức mạnh của tính toán vector hóa trong NumPy: bạn không cần dùng vòng lặp `for`, chỉ cần lấy `mảng chia mảng`!
""")

nb.code("""# TODO: Tính mảng phần trăm tiền boa và lấy trung bình
# tip_percentage_arr = ...
# avg_tip_percentage = ...

# YOUR CODE HERE

# print(f"Tỷ lệ tiền boa trung bình: {avg_tip_percentage:.2f}%")
""")

# ---------------------------------------------------------------------
# STEP 4
# ---------------------------------------------------------------------
nb.tier_header(4, "Bước 4: Sàng lọc - Trích xuất dữ liệu có điều kiện")
nb.md("""
Trong quá trình làm Data Analysis, việc "lọc" ra các nhóm dữ liệu thỏa mãn điều kiện nhất định là thao tác được thực hiện nhiều nhất.

NumPy hỗ trợ **Boolean Indexing**. Khi bạn thực hiện phép toán so sánh trên mảng, nó trả về một mảng toàn giá trị `True` hoặc `False` (được gọi là boolean mask). Ta dùng mask này để lọc dữ liệu.
""")

nb.md("""
**Yêu cầu 1:**
Có bao nhiêu hóa đơn có giá trị lớn hơn $20?
""")

nb.code("""# TODO: Lọc hóa đơn > $20
# high_bill_mask = ...
# high_bill_count = ...

# YOUR CODE HERE

# print(f"Số hóa đơn > $20: {high_bill_count}")
""")

nb.md("""
**Yêu cầu 2:**
Hành vi cho tiền boa của những bàn ăn nhiều (hóa đơn > $20) có khác với những bàn ăn ít (<= $20) không?
Hãy tính tiền boa trung bình của hai nhóm này.
""")

nb.code("""# TODO: Lấy ra mảng tiền boa của 2 nhóm bằng boolean mask
# tips_high_bill = ...
# tips_low_bill = ...

# YOUR CODE HERE

# print(f"Tiền boa trung bình (hóa đơn > $20): ${np.mean(tips_high_bill):.2f}")
# print(f"Tiền boa trung bình (hóa đơn <= $20): ${np.mean(tips_low_bill):.2f}")
""")

# ---------------------------------------------------------------------
# STEP 5
# ---------------------------------------------------------------------
nb.tier_header(5, "Bước 5: Biến đổi - Ghép mảng và Sắp xếp")
nb.md("""
Để chuẩn bị xuất dữ liệu, bạn muốn gộp 2 cột lại với nhau.

**Hướng dẫn:**
Sử dụng `np.column_stack((arr1, arr2))` để ghép 2 mảng 1D thành một mảng 2D (mỗi mảng 1D trở thành 1 cột).
""")

nb.code("""# TODO: Ghép mảng bills_arr và tips_arr
# data_2d = ...

# YOUR CODE HERE
""")

nb.md("""
Tiếp theo, làm sao để tìm ra những bàn ăn chi nhiều tiền nhất? 
Ta cần sắp xếp mảng 2D vừa tạo theo cột đầu tiên (`total_bill`) theo thứ tự giảm dần.

**Gợi ý:**
- Dùng `np.argsort()` để lấy mảng chứa các chỉ số (index) sắp xếp tăng dần.
- Đảo ngược mảng chỉ số bằng `[::-1]` để có thứ tự giảm dần.
- Áp dụng các chỉ số đó vào `data_2d`.
""")

nb.code("""# TODO: Sắp xếp giảm dần và lấy 20 dòng đầu tiên
# sort_indices = ...
# sorted_data = ...
# top20_data = ...

# YOUR CODE HERE
""")

# ---------------------------------------------------------------------
# STEP 6
# ---------------------------------------------------------------------
nb.tier_header(6, "Bước 6: Xuất bản - Lưu kết quả ra file")
nb.md("""
Lưu kết quả của top 20 hóa đơn ra một file CSV mới có tên `top20_bills.csv`.

**Gợi ý:** Dùng `np.savetxt()`. Đừng quên tham số `delimiter=','`, `header='total_bill,tip'`, và `comments=''` để header không bị dính dấu `#` phía trước.
""")

nb.code("""# TODO: Lưu ra file top20_bills.csv
# YOUR CODE HERE
""")

nb.md("""
Kiểm tra xem file đã được lưu thành công hay chưa bằng lệnh magic của Jupyter.
""")

nb.code("""# Ở môi trường Linux/Mac có thể dùng !cat top20_bills.csv
# Ở Windows có thể dùng !type top20_bills.csv
!type top20_bills.csv
""")

# ---------------------------------------------------------------------
# RUBRIC
# ---------------------------------------------------------------------
nb.md("""---
## 🏆 Bảng chấm điểm (Rubric)

Sau khi hoàn thành, hãy tự đối chiếu và ghi nhận điểm của mình:

| Tiêu chí | Điểm tối đa | Đạt được |
|:---|:---:|:---:|
| 1. Đọc file CSV bằng hàm built-in thành công | 4 | |
| 2. Chuyển đổi list sang NumPy array hợp lệ | 3 | |
| 3. Tính toán đúng các giá trị thống kê cơ bản | 4 | |
| 4. Lọc dữ liệu chính xác bằng Boolean Indexing | 5 | |
| 5. Ghép mảng, sắp xếp và lưu file thành công | 4 | |
| **Tổng cộng** | **20** | |
""")

# ---------------------------------------------------------------------
# BONUS
# ---------------------------------------------------------------------
nb.md("""---
## 🌟 Thử thách nâng cao (Bonus)

Các nhà khoa học dữ liệu không chỉ dừng lại ở các con số thống kê cơ bản. Hãy khám phá sâu hơn:

### Thử thách 1: Tương quan tuyến tính
Giữa tổng hóa đơn và tiền boa có mối quan hệ đồng biến không (khách ăn nhiều thì cho tiền boa nhiều)?
Sử dụng `np.corrcoef(bills_arr, tips_arr)` để xem hệ số tương quan (Correlation Coefficient). Nó sẽ trả về một ma trận tương quan.
""")

nb.code("""# Thử thách 1: Tương quan
# YOUR CODE HERE
""")

nb.md("""
### Thử thách 2: Chuẩn hóa dữ liệu (Z-score Normalization)
Rất nhiều thuật toán Machine Learning yêu cầu dữ liệu phải được chuẩn hóa trước khi đưa vào mô hình. 
Hãy chuẩn hóa mảng `tips_arr` sao cho nó có **trung bình bằng 0** và **độ lệch chuẩn bằng 1**.

Công thức Z-score: $$ z = \\frac{(x - \\mu)}{\\sigma} $$
Với $\\mu$ là giá trị trung bình (mean) và $\\sigma$ là độ lệch chuẩn (std).
""")

nb.code("""# Thử thách 2: Z-score normalization
# YOUR CODE HERE
""")

# ---------------------------------------------------------------------
# TIER 5 (Flashcards - To satisfy minimum cell requirements & active recall)
# ---------------------------------------------------------------------
nb.tier_header(5, "📝 Ôn tập siêu tốc (Flashcards)")
nb.md("Hãy kiểm tra lại kiến thức của bạn trong project này.")

nb.flashcard(1, 
             "Làm sao để tạo một boolean mask từ NumPy array `arr` chứa các giá trị lớn hơn 10?",
             "Chỉ cần dùng phép toán so sánh: `mask = arr > 10`")

nb.flashcard(2,
             "Sự khác biệt về hiệu suất khi tính tổng của 1 triệu phần tử bằng vòng lặp `for` trên list và hàm `np.sum()` trên ndarray là gì?",
             "Hàm `np.sum()` của NumPy nhanh hơn rất nhiều (thường > 50-100 lần) nhờ tính năng vector hóa và mã C chạy ở backend.")

nb.flashcard(3,
             "Hàm nào trong NumPy giúp ghép 2 mảng 1D (độ dài n) thành 1 mảng 2D (kích thước n x 2)?",
             "`np.column_stack((arr1, arr2))` hoặc `np.vstack((arr1, arr2)).T`")

nb.flashcard(4,
             "`np.sort()` khác `np.argsort()` như thế nào?",
             "`np.sort()` trả về chính mảng chứa các giá trị đã được sắp xếp. Trong khi đó `np.argsort()` trả về mảng chứa các CHỈ SỐ (indices) của phần tử sau khi sắp xếp.")

nb.checklist("Dự án NumPy Cruncher", 
             ["Sử dụng thành thạo `open()` và `split()`",
              "Chuyển đổi dữ liệu sang ndarray",
              "Sử dụng Vectorization thay vì vòng lặp for",
              "Lọc mảng bằng Boolean Indexing",
              "Lưu mảng ra file CSV với `np.savetxt`"])

# Lưu file
out_path = r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\mini_projects\mp01_numpy_cruncher.ipynb"
nb.save(out_path)
nb.summary()
