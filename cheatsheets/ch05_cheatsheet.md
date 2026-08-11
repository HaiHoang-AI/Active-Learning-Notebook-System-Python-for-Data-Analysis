# Chương 5: Bắt đầu với pandas (pandas Basics)

## Hàm/Phương thức quan trọng

| Function/Method | Mô tả | Ví dụ |
|---|---|---|
| `pd.Series(data)` | Tạo Series (mảng 1 chiều có nhãn) | `s = pd.Series([1, 2], index=['a', 'b'])` |
| `pd.DataFrame(data)` | Tạo DataFrame (bảng dữ liệu 2 chiều) | `df = pd.DataFrame({'A': [1,2], 'B': [3,4]})` |
| `df.reindex(index)` | Tạo obj mới theo index (điền NaN nếu thiếu) | `df.reindex(['a', 'b', 'c'])` |
| `df.drop(labels, axis)` | Bỏ hàng (axis=0) hoặc cột (axis=1) | `df.drop('A', axis=1)` |
| `df.loc[row, col]` | Truy cập bằng nhãn (label) | `df.loc['row1', 'col1']` |
| `df.iloc[row, col]` | Truy cập bằng vị trí (integer) | `df.iloc[0, 1]` |
| `df.apply(func)` | Áp dụng hàm lên các cột hoặc hàng | `df.apply(lambda x: x.max())` |
| `df.sort_values(by)` | Sắp xếp theo giá trị cột | `df.sort_values(by='A')` |
| `df.describe()` | Tóm tắt thống kê mô tả | `df.describe()` |
| `s.value_counts()` | Đếm số lượng các giá trị duy nhất (Series) | `df['A'].value_counts()` |

## Các mẫu phổ biến (Common Patterns)
- **Arithmetic Data Alignment**: Khi cộng trừ, pandas tự động căn chỉnh theo Index.
  ```python
  df1 + df2  # Các index không trùng sẽ ra NaN
  df1.add(df2, fill_value=0) # Thay thế NaN bằng 0 trước khi cộng
  ```
- **Truy cập phần tử nhanh**:
  ```python
  df['A']       # Lấy cột A (Series)
  df[['A', 'B']]# Lấy cột A và B (DataFrame)
  df[:3]        # Lấy 3 hàng đầu
  ```
- **Hàm `applymap` (hiện là `map` trên DF)**: Áp dụng hàm lên toàn bộ ô dữ liệu.
  ```python
  df.map(lambda x: f"{x:.2f}")
  ```

## Lỗi thường gặp (Common Mistakes to Avoid)
- **Nhầm lẫn `loc` và `iloc`**: `loc` dùng label (đã bao gồm nhãn cuối trong slice, ví dụ `loc['a':'c']`), `iloc` dùng vị trí số nguyên (không bao gồm index cuối, ví dụ `iloc[0:3]`).
- **Chained Indexing (Chỉ số móc xích)**: Tránh ghi `df[df['A'] > 0]['B'] = 1` vì gây ra lỗi `SettingWithCopyWarning`. Hãy dùng `df.loc[df['A'] > 0, 'B'] = 1`.
- **Thay đổi DF gốc vô tình**: Hầu hết các phương thức Pandas trả về DataFrame mới. Phải gán lại `df = df.drop(...)` hoặc thêm `inplace=True`.
