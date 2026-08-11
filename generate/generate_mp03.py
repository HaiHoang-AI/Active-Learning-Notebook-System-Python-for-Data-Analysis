import sys
import os
sys.path.insert(0, r"c:\Users\ADMIN\Desktop\Python for DA\active_learning")
from notebook_helper import NotebookBuilder

# Ensure the output directory exists
os.makedirs(r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\mini_projects", exist_ok=True)

nb = NotebookBuilder()

nb.md("""# 🛠️ Mini Project 3: Data Cleaning Pipeline

**Mục tiêu:** Áp dụng các kỹ thuật từ Chương 7 (Làm sạch dữ liệu) và Chương 8 (Data Wrangling) để xây dựng một data pipeline hoàn chỉnh bằng Pandas.

---

## 🎯 Kịch bản (Scenario)
Bạn vừa nhận được một dataset chứa thông tin khách hàng và giao dịch từ một hệ thống cũ. Dữ liệu này rất "bẩn" (dirty) do lỗi nhập liệu, lỗi hệ thống, và định dạng không đồng nhất. Nhiệm vụ của bạn là dọn dẹp dữ liệu này để team Analytics có thể sử dụng trơn tru.
""")

nb.tier_header(1, "Chuẩn bị Dữ liệu (Mock Data)")
nb.md("""Trong thực tế, bạn sẽ load dữ liệu từ file CSV hoặc database. Nhưng để tiện cho bài tập này, chúng ta sẽ tạo một dataset "giả" (synthetic dataset) cố tình chứa nhiều lỗi thường gặp trong thực tế.

**Hãy chạy cell dưới đây để tạo dữ liệu.**""")

nb.code("""import pandas as pd
import numpy as np

# Tạo dữ liệu khách hàng (cố tình thêm lỗi)
customers_data = {
    'customer_id': ['C001', 'C002', 'C003', 'c004', 'C005', 'C001', 'C006', 'C007', 'C008', 'C009'],
    'name': ['John Doe', ' Jane Smith ', 'BOB johnson', 'Alice', 'Charlie', 'John Doe', 'Eve', 'Frank', 'Grace', np.nan],
    'age': ['25', '30', '150', '28', 'unknown', '25', '-5', '40', '35', '22'],
    'email': ['john@email.com', 'jane@email.com', 'bob@', 'alice@email.com', 'charlie@email.com', 'john@email.com', 'eve@email.com', 'frank@email.com', 'grace@email.com', 'test@email.com'],
    'signup_date': ['2023-01-01', '01-15-2023', '2023/02/01', '2023-02-15', '2023-03-01', '2023-01-01', '2023-03-15', '2023-04-01', '2023/04/15', '2023-05-01']
}
df_customers = pd.DataFrame(customers_data)

# Tạo dữ liệu giao dịch (có missing và outlier)
transactions_data = {
    'txn_id': ['T1', 'T2', 'T3', 'T4', 'T5', 'T6', 'T7'],
    'cust_id': ['C001', 'C002', 'C003', 'C004', 'C999', 'C006', 'C008'],
    'amount': [100.5, 200.0, np.nan, 50.0, 300.0, 150.0, 999999.0], # C999 không có trong bảng khách, 999999.0 là outlier
    'category': ['Electronics', 'Clothing', 'Electronics', 'Books', 'Clothing', 'Books', 'Electronics']
}
df_transactions = pd.DataFrame(transactions_data)

print("Bảng Khách Hàng (Raw):")
display(df_customers)

print("Bảng Giao Dịch (Raw):")
display(df_transactions)""")

nb.tier_header(2, "Bước 1: Chuẩn hóa Định dạng (Formatting)")
nb.md("""**Nhiệm vụ:**
1. Chuẩn hóa `customer_id` (chuyển về in hoa, loại bỏ khoảng trắng nếu có).
2. Chuẩn hóa cột `name` (xóa khoảng trắng thừa ở 2 đầu, viết hoa chữ cái đầu mỗi từ - Title Case).
3. Đưa cột `signup_date` về định dạng `datetime`. Chú ý format đang lộn xộn, dùng tham số phù hợp để Pandas tự nhận diện.""")

nb.code("""# TODO: Chuẩn hóa df_customers theo yêu cầu Bước 1
# Gợi ý: dùng .str.upper(), .str.strip(), .str.title() và pd.to_datetime(..., errors='coerce')

# df_customers['customer_id'] = ...
# df_customers['name'] = ...
# df_customers['signup_date'] = ...

# Kiểm tra lại
# display(df_customers)
""")

nb.tier_header(2, "Bước 2: Xử lý Duplicates (Trùng lặp)")
nb.md("""**Nhiệm vụ:** 
Tìm và xóa các dòng dữ liệu bị trùng lặp hoàn toàn trong `df_customers`. Hãy giữ lại bản ghi đầu tiên.""")

nb.code("""# TODO: Xóa bản ghi trùng lặp
# Gợi ý: dùng duplicated() để xem, drop_duplicates() để xóa

# df_customers = ...

# Kiểm tra số lượng dòng
# print("Số dòng sau khi xóa duplicates:", len(df_customers))
""")

nb.tier_header(2, "Bước 3: Xử lý Kiểu dữ liệu và Outliers (Ngoại lệ)")
nb.md("""**Nhiệm vụ trên `df_customers`:**
1. Chuyển cột `age` sang kiểu số (`numeric`). Những giá trị không thể chuyển thành số (như 'unknown') sẽ biến thành `NaN`.
2. Lọc bỏ hoặc gán thành `NaN` các giá trị tuổi bất hợp lý (ví dụ: tuổi < 0 hoặc tuổi > 120).

**Nhiệm vụ trên `df_transactions`:**
3. Cột `amount` có một giao dịch outlier là 999999.0. Hãy thay thế giá trị lớn bất thường này bằng giá trị trung vị (`median`) của cột `amount` (tính trên các giá trị hợp lý).""")

nb.code("""# TODO: Xử lý df_customers['age']
# df_customers['age'] = pd.to_numeric(..., errors='coerce')
# Xử lý tuổi bất hợp lý:
# df_customers.loc[(df_customers['age'] < 0) | (df_customers['age'] > 120), 'age'] = np.nan

# TODO: Xử lý outlier của df_transactions['amount']
# median_amount = ...
# df_transactions.loc[df_transactions['amount'] > 100000, 'amount'] = median_amount

""")

nb.tier_header(2, "Bước 4: Xử lý Missing Values (Giá trị thiếu)")
nb.md("""**Nhiệm vụ:**
1. Kiểm tra tổng số `NaN` ở mỗi cột trong cả 2 DataFrame.
2. Với cột `age` trong `df_customers`, điền `NaN` bằng giá trị trung bình (mean) của cột tuổi (nhớ làm tròn thành số nguyên).
3. Với `name` bị thiếu, điền là "Unknown Customer".
4. Trong `df_transactions`, loại bỏ hoàn toàn các dòng nếu `amount` bị thiếu (`NaN`).""")

nb.code("""# TODO: Kiểm tra missing
# print(df_customers.isna().sum())

# TODO: Điền missing df_customers
# mean_age = ...
# df_customers['age'] = df_customers['age'].fillna(mean_age)
# df_customers['name'] = ...

# TODO: Drop missing df_transactions
# df_transactions = ...

""")

nb.tier_header(2, "Bước 5: Merge và Join Data")
nb.md("""**Nhiệm vụ:**
Bây giờ dữ liệu đã sạch sẽ hơn. Hãy `merge` bảng `df_transactions` với bảng `df_customers` dựa trên ID khách hàng.
Yêu cầu:
- Sử dụng `left join` với bảng gốc bên trái là `df_transactions` (chúng ta muốn giữ tất cả các giao dịch, và đính kèm thông tin khách hàng nếu có).
- Chú ý tên cột chứa ID ở 2 bảng là khác nhau (`cust_id` và `customer_id`).""")

nb.code("""# TODO: Merge 2 DataFrame
# df_merged = pd.merge(...)
# display(df_merged)
""")

nb.tier_header(2, "Bước 6: Reshape Dữ liệu (Báo cáo tổng hợp)")
nb.md("""**Nhiệm vụ:**
Team Analytics muốn một bảng báo cáo: "Tổng số tiền mỗi khách hàng chi tiêu cho từng danh mục sản phẩm".
Hãy dùng `pivot_table` trên `df_merged` để tạo báo cáo này.
- Index: Tên khách hàng (`name`)
- Columns: Danh mục (`category`)
- Values: `amount`
- Hàm tổng hợp: Tổng (`sum`)
- Điền số 0 cho những danh mục mà khách hàng không mua (`fill_value=0`).""")

nb.code("""# TODO: Tạo Pivot Table
# report_df = df_merged.pivot_table(...)
# display(report_df)
""")

nb.tier_header(3, "Bonus: Xây dựng Hàm Pipeline")
nb.md("""Việc làm sạch dữ liệu hiếm khi làm một lần rồi bỏ. Khi có file data của tháng sau, bạn sẽ phải chạy lại toàn bộ quy trình này. 
Thực hành tốt (Best Practice) là đóng gói tất cả các bước làm sạch thành các **hàm (functions)**.""")

nb.code("""def clean_customers(df):
    # Dùng .copy() để không làm thay đổi dữ liệu gốc truyền vào hàm
    df_clean = df.copy()
    
    # 1. Formatting
    # df_clean['customer_id'] = ...
    
    # 2. Duplicates
    # df_clean = ...
    
    # 3. Age dtype & outliers
    
    # 4. Missing values
    
    return df_clean

def clean_transactions(df):
    df_clean = df.copy()
    
    # Xử lý outlier & missing amount
    
    return df_clean

# ---- CHẠY THỬ PIPELINE ----
# Khởi tạo lại data thô để test
# df_cust_raw = pd.DataFrame(customers_data)
# df_trans_raw = pd.DataFrame(transactions_data)

# Chạy qua pipeline
# df_cust_clean = clean_customers(df_cust_raw)
# df_trans_clean = clean_transactions(df_trans_raw)

# Kết hợp
# final_df = pd.merge(df_trans_clean, df_cust_clean, left_on='cust_id', right_on='customer_id', how='left')
# display(final_df)
""")

nb.tier_header(4, "Tự Đánh Giá (Rubric)")
nb.md("""
Hãy tự đối chiếu kết quả của bạn với các mục tiêu sau. Tổng điểm: **25đ**.

- [ ] Hoàn thành Bước 1 (Formatting): **4đ**
- [ ] Hoàn thành Bước 2 (Duplicates): **3đ**
- [ ] Hoàn thành Bước 3 (Age & Outliers): **5đ**
- [ ] Hoàn thành Bước 4 (Missing values): **4đ**
- [ ] Hoàn thành Bước 5 (Merge): **4đ**
- [ ] Hoàn thành Bước 6 (Pivot): **5đ**
- [ ] (Bonus) Viết được hàm Pipeline chuẩn chỉnh: **+5đ điểm thưởng**
""")

nb.tier_header(5, "📝 Tổng kết và Checklist")
nb.md("""Dưới đây là một số câu hỏi ôn tập nhỏ để củng cố kiến thức:""")

nb.flashcard(1, "Sự khác biệt giữa `dropna()` và `fillna()` là gì?", "dropna() xóa bỏ các hàng/cột chứa giá trị bị thiếu (NaN). fillna() điền các giá trị thay thế (ví dụ: trung bình, trung vị, 0) vào các vị trí bị thiếu.")
nb.flashcard(2, "Khi sử dụng `.copy()` trên DataFrame, điều gì sẽ xảy ra?", "Pandas tạo ra một bản sao độc lập của DataFrame trong bộ nhớ, để khi bạn chỉnh sửa trên bản sao, DataFrame gốc không bị ảnh hưởng.")

nb.checklist("Tôi đã nắm vững", ["Cách xác định và xử lý dữ liệu bị thiếu", "Cách chuẩn hóa dữ liệu Text (chuỗi)", "Cách chuyển đổi kiểu dữ liệu", "Cách tìm và xóa dữ liệu trùng lặp", "Cách kết hợp dữ liệu từ nhiều bảng bằng merge", "Cách tổng hợp dữ liệu với pivot_table"])

nb.save(r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\mini_projects\mp03_cleaning_pipeline.ipynb")
nb.summary()

