# Chương 6: Tải dữ liệu, Lưu trữ và Định dạng (Data I/O)

## Hàm/Phương thức quan trọng

| Function/Method | Mô tả | Ví dụ |
|---|---|---|
| `pd.read_csv(path)` | Đọc dữ liệu từ file CSV, text | `pd.read_csv('data.csv', sep=',')` |
| `df.to_csv(path)` | Ghi DataFrame ra file CSV | `df.to_csv('out.csv', index=False)` |
| `pd.read_excel(path)` | Đọc dữ liệu từ file Excel | `pd.read_excel('data.xlsx', sheet_name='Sheet1')` |
| `pd.read_json(path)` | Đọc chuỗi/file JSON thành DF | `pd.read_json('data.json')` |
| `pd.read_html(url)` | Parse các bảng HTML từ URL/file | `dfs = pd.read_html(url)` |
| `pd.read_parquet(path)` | Đọc định dạng file cột Parquet | `pd.read_parquet('data.parquet')` |
| `pd.read_sql(query, conn)`| Đọc dữ liệu từ CSDL quan hệ | `pd.read_sql('SELECT * FROM table', conn)` |
| `pd.to_pickle(obj, path)` | Lưu đối tượng pandas dưới dạng binary | `df.to_pickle('data.pkl')` |
| `HDFStore` / `to_hdf` | Lưu trữ dữ liệu lớn HDF5 | `df.to_hdf('mydata.h5', 'obj1')` |

## Các mẫu phổ biến (Common Patterns)
- **Xử lý tệp khổng lồ (Chunking)**:
  ```python
  chunker = pd.read_csv('huge.csv', chunksize=1000)
  for chunk in chunker:
      process(chunk)
  ```
- **Xử lý missing values ngay khi đọc**:
  ```python
  pd.read_csv('data.csv', na_values=['NULL', 'missing'])
  ```
- **Phân tích ngày tháng khi đọc**:
  ```python
  pd.read_csv('data.csv', parse_dates=['date_col'])
  ```

## Lỗi thường gặp (Common Mistakes to Avoid)
- **Quên `index=False` khi xuất CSV**: `df.to_csv()` mặc định sẽ ghi cả index ra file, tạo thêm một cột không có tên gây rắc rối khi đọc lại.
- **Vấn đề encoding**: Nếu gặp lỗi `UnicodeDecodeError` khi đọc CSV tiếng Việt, hãy thêm tham số `encoding='utf-8'` (hoặc `'utf-8-sig'`, `'cp1252'`).
- **Dùng pickle để lưu trữ lâu dài**: File `.pkl` chỉ dùng tốt cho tạm thời/nội bộ do phụ thuộc phiên bản thư viện; để lưu dài hạn nên dùng CSV, Parquet hoặc HDF5.
