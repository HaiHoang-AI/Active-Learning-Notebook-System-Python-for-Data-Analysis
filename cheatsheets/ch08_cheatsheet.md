# Chương 8: Chế biến dữ liệu (Data Wrangling: Join, Combine, and Reshape)

## Hàm/Phương thức quan trọng

| Function/Method | Mô tả | Ví dụ |
|---|---|---|
| `pd.merge(df1, df2)` | Nối DataFrame theo phong cách SQL database | `pd.merge(df1, df2, on='key', how='left')` |
| `df1.join(df2)` | Nối dựa trên index | `df1.join(df2, how='outer')` |
| `pd.concat(objs)` | Nối/chồng các DataFrame dọc hoặc ngang | `pd.concat([df1, df2], axis=0)` |
| `df1.combine_first(df2)`| Cập nhật NaN ở df1 bằng giá trị tương ứng ở df2 | `df1.combine_first(df2)` |
| `df.stack()` | Xoay các cột thành multi-index (từ rộng sang dài)| `df.stack()` |
| `df.unstack()` | Xoay multi-index thành các cột (từ dài sang rộng)| `df.unstack()` |
| `df.pivot(index, col, val)`| Tái cấu trúc dữ liệu theo format chéo | `df.pivot(index='date', columns='item', values='price')` |
| `pd.melt(df)` | Chuyển DF từ dạng rộng sang dạng dài | `pd.melt(df, id_vars=['key'], value_vars=['A', 'B'])` |

## Các mẫu phổ biến (Common Patterns)
- **MultiIndex (Hierarchical Indexing)**:
  ```python
  df.loc[('Level1_Val', 'Level2_Val')] # Truy cập tầng sâu
  ```
- **Xử lý trùng cột khi Merge**:
  ```python
  pd.merge(df1, df2, on='key', suffixes=('_left', '_right'))
  ```
- **Reset Index sau khi cấu trúc lại**:
  ```python
  df = df.unstack().reset_index()
  ```

## Lỗi thường gặp (Common Mistakes to Avoid)
- **Sai lệch `axis` trong `concat`**: Nhớ `axis=0` là nối dài thêm dòng (mặc định), `axis=1` là thêm cột kế bên nhau.
- **Lỗi duplicates khi `pivot`**: Nếu có nhiều giá trị bị trùng cho một cặp (index, column), `pivot()` sẽ báo lỗi. Lúc này phải dùng `pivot_table()` để nhóm (aggregate) chúng lại.
- **Mất dữ liệu do Inner Join mặc định**: Hàm `merge` mặc định là `how='inner'`. Nếu muốn giữ toàn bộ dữ liệu ở bảng trái, phải đặt `how='left'`.
