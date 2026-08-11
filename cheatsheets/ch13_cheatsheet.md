# Chương 13: Bài tập thực hành (Data Analysis Examples)

## Công cụ & Mẫu (Patterns) thường dùng trong thực tế

| Function/Pattern | Mô tả | 
|---|---|
| Phân tích file JSON/Log | Dùng list comprehension để load từng dòng JSON: `[json.loads(line) for line in file]` |
| `collections.Counter` | Đếm nhanh các phần tử trong 1 list dài. `Counter(list_items).most_common(10)` |
| `s.value_counts()` | Pandas tương đương với Counter, rất thường dùng ở đầu giai đoạn EDA |
| Bảng tổng hợp chéo | `df.pivot_table(index='time', columns='gender', aggfunc='size')` để tìm mối quan hệ phân bố |
| `df.explode(col)` | Chuyển cột chứa danh sách (list) thành nhiều hàng riêng biệt |
| Phân nhóm dữ liệu | `pd.cut(df['age'], bins, labels=...)` tạo nhóm tuổi để so sánh nhóm |
| Gom nhiều file | Lấy danh sách tệp `glob.glob()`, dùng list comprehension `[pd.read_csv(f) for f in files]`, rồi `pd.concat()` |

## Các mô hình và tư duy phân tích (Analytical Idioms)
- **Làm sạch và Chuẩn hóa trước**: 
  Thường dùng `.dropna()` hoặc gỡ các quan sát lỗi bằng boolean indexing trước khi bắt đầu đếm hay thống kê.
- **Trích xuất thông tin ẩn**:
  Ví dụ, từ cột chuỗi "Hệ điều hành / Trình duyệt", dùng regex hoặc vòng lặp tách riêng (ví dụ "Windows", "Mac") để tạo 1 cột tính năng (feature) mới rồi mới groupby theo tính năng đó.
- **Gộp cấp bậc (Top N và "Khác")**:
  Thường các biến phân loại có quá nhiều giá trị (đuôi dài). Sử dụng `.value_counts()` lấy top N, sau đó sử dụng `.where` hoặc map đổi tên các phần tử còn lại thành `Others`.

## Lỗi thường gặp (Common Mistakes to Avoid)
- **Vội vàng phân tích khi dữ liệu quá lớn**: Hãy thử parse và làm quy trình (EDA, cleaning) trên một lượng nhỏ dữ liệu (sample, `.head(1000)`) để viết code và test, trước khi chạy trên cả tập lớn.
- **Bỏ qua kiểm tra cấu trúc lồng nhau**: Dữ liệu JSON hoặc Web API thường có nhiều cấp. Cần flatten (trải phẳng) hoặc dùng `pd.json_normalize()` thay vì ép trực tiếp vào DataFrame.
- **Không kiểm tra sau khi Join/Concat**: Dữ liệu thực tế hay bị phình to bất thường sau `pd.merge()` do lặp khóa (many-to-many match). Luôn xem số dòng `df.shape` trước và sau.
