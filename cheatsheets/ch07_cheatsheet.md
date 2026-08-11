# Chương 7: Làm sạch dữ liệu (Data Cleaning and Preparation)

## Hàm/Phương thức quan trọng

| Function/Method | Mô tả | Ví dụ |
|---|---|---|
| `df.dropna()` | Loại bỏ hàng/cột chứa giá trị NaN | `df.dropna(how='all')` |
| `df.fillna(value)` | Điền giá trị vào ô NaN | `df.fillna(0)` hoặc `df.fillna({'A': 0, 'B': 1})` |
| `df.duplicated()` | Trả về Series boolean đánh dấu dòng trùng | `df.duplicated()` |
| `df.drop_duplicates()` | Loại bỏ các dòng trùng lặp | `df.drop_duplicates(['col1'])` |
| `s.map(dict/func)` | Biến đổi giá trị Series theo dict/hàm | `df['col'].map({'a': 1, 'b': 2})` |
| `df.replace(old, new)` | Thay thế giá trị cụ thể | `df.replace(-999, np.nan)` |
| `df.rename(columns=...)` | Đổi tên cột hoặc index | `df.rename(columns={'old': 'new'})` |
| `pd.cut(x, bins)` | Phân nhóm dữ liệu liên tục thành bins (tuyệt đối) | `pd.cut(ages, bins=[0, 18, 35, 60])` |
| `pd.qcut(x, q)` | Phân nhóm dựa trên phân vị (bằng nhau về số lượng) | `pd.qcut(data, 4)` (chia 4 quartiles) |
| `pd.get_dummies(df)` | Tạo ma trận biến giả (One-Hot Encoding) | `pd.get_dummies(df['category'])` |
| `s.str.*` | Các thao tác xử lý chuỗi trên Series | `df['text'].str.lower()` |

## Các mẫu phổ biến (Common Patterns)
- **Kiểm tra tổng số NaN mỗi cột**:
  ```python
  df.isnull().sum()
  ```
- **Làm sạch bằng RegEx**: Dùng `.str.extract()`, `.str.replace()` kết hợp regex.
  ```python
  df['email'].str.extract(r'([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+)')
  ```
- **Biến đổi kiểu dữ liệu**: Dùng `.astype()` hoặc `pd.Categorical`.
  ```python
  df['size'] = df['size'].astype('category')
  ```

## Lỗi thường gặp (Common Mistakes to Avoid)
- **`.fillna()` mặc định không lưu**: Đừng quên gán lại biến `df = df.fillna(0)` hoặc dùng `inplace=True`.
- **Lạm dụng Forward Fill/Back Fill**: `df.fillna(method='ffill')` có thể truyền dữ liệu sai lan rộng nếu không kiểm soát tốt nhóm hoặc index.
- **Regex thiếu kiểm soát**: Khi dùng `str.contains(pat)`, lưu ý các ký tự đặc biệt của regex. Nếu chỉ tìm chuỗi bình thường, thêm `regex=False`.
