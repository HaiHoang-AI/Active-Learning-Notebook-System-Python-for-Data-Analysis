# Chương 10: Phân nhóm (Data Aggregation and Group Operations)

## Hàm/Phương thức quan trọng

| Function/Method | Mô tả | Ví dụ |
|---|---|---|
| `df.groupby(keys)` | Nhóm dữ liệu theo cột, series hoặc dict | `grouped = df.groupby('category')` |
| `grouped.agg(func)` | Áp dụng hàm tổng hợp (sum, mean,...) | `grouped.agg(['mean', 'std'])` |
| `grouped.apply(func)` | Áp dụng hàm tùy chỉnh lên từng nhóm | `grouped.apply(top_n_func)` |
| `grouped.transform(func)`| Biến đổi giá trị, giữ nguyên shape gốc của df | `grouped['val'].transform('mean')` |
| `df.pivot_table(...)` | Lập bảng tổng hợp linh hoạt | `df.pivot_table(values='price', index='month', columns='year', aggfunc='sum')` |
| `pd.crosstab(s1, s2)` | Bảng đếm tần suất giữa 2 hoặc nhiều nhóm | `pd.crosstab(df['gender'], df['smoker'])` |

## Các mẫu phổ biến (Common Patterns)
- **Áp dụng nhiều hàm khác nhau cho các cột khác nhau**:
  ```python
  df.groupby('key').agg({'A': 'sum', 'B': ['mean', 'max']})
  ```
- **Tính toán tỷ lệ phần trăm trong nhóm bằng Transform**:
  ```python
  df['group_pct'] = df['val'] / df.groupby('group')['val'].transform('sum')
  ```
- **Tắt index khi GroupBy (tăng hiệu suất)**:
  ```python
  df.groupby('category', as_index=False).sum()
  ```

## Lỗi thường gặp (Common Mistakes to Avoid)
- **Quên rằng GroupBy là đối tượng lười (Lazy Evaluation)**: Phép gán `df.groupby('A')` chỉ trả về `DataFrameGroupBy` object, chưa tính toán gì cho đến khi bạn gọi `.mean()` hay `.agg()`.
- **Lạm dụng `apply`**: Nếu có thể dùng các hàm built-in của `.agg()` hoặc tính năng vector của Pandas, hãy dùng chúng vì `apply()` chậm hơn rất nhiều do dùng vòng lặp Python bên dưới.
- **Trùng lặp Index khi Apply**: Khi `apply()` trả về DataFrame, index của nó sẽ tự kết hợp sinh ra MultiIndex. Dùng `group_keys=False` nếu muốn tránh việc này: `df.groupby('key', group_keys=False).apply(...)`
