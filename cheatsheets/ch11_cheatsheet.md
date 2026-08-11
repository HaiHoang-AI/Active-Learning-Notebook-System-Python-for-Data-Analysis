# Chương 11: Chuỗi thời gian (Time Series)

## Hàm/Phương thức quan trọng

| Function/Method | Mô tả | Ví dụ |
|---|---|---|
| `pd.to_datetime(arg)` | Chuyển chuỗi sang Timestamp | `pd.to_datetime('2023-01-01')` |
| `pd.date_range(...)` | Tạo chuỗi DatetimeIndex cố định (freq) | `pd.date_range('2023-01-01', periods=10, freq='D')` |
| `ts.shift(periods)` | Đẩy dữ liệu lùi (hoặc tiến) thời gian | `ts.shift(1)` (lấy giá trị ngày hôm trước) |
| `ts.tz_localize(tz)` | Gắn múi giờ cho TS chưa có timezone | `ts.tz_localize('UTC')` |
| `ts.tz_convert(tz)` | Chuyển đổi múi giờ | `ts.tz_convert('Asia/Ho_Chi_Minh')` |
| `pd.Period(val, freq)` | Khoảng thời gian cụ thể (tháng/năm) | `p = pd.Period('2023-01', freq='M')` |
| `ts.resample(freq)` | Tổng hợp lại chuỗi thời gian (Groupby time)| `ts.resample('M').mean()` (tổng hợp theo tháng) |
| `df.rolling(window)` | Tính toán trượt (moving windows) | `df.rolling(window=30).mean()` |
| `df.expanding()` | Tính toán tích lũy mở rộng | `df.expanding().sum()` |
| `df.ewm(span)` | Tính trung bình động hàm mũ (EWMA) | `df.ewm(span=30).mean()` |

## Các mẫu phổ biến (Common Patterns)
- **Lọc chuỗi thời gian (cần set DatetimeIndex)**:
  ```python
  df.set_index('date', inplace=True)
  df['2023-05':'2023-08']  # Slicing theo chuỗi chữ
  ```
- **Upsampling (tăng tần suất) & Forward Fill**:
  ```python
  ts.resample('D').ffill()
  ```
- **Xử lý ngày lễ, ngày làm việc (Business Days)**:
  Sử dụng `freq='B'` hoặc tuỳ chỉnh `CustomBusinessDay`.

## Lỗi thường gặp (Common Mistakes to Avoid)
- **Timezone Naive vs Aware**: Đừng trộn lẫn đối tượng thời gian không có timezone và có timezone, nó sẽ báo lỗi `TypeError`. Gắn timezone cho biến naive bằng `.tz_localize()` trước.
- **Quên Date/Time Index**: Hầu hết các tính năng mạnh mẽ (`resample`, `.shift()`, chuỗi cắt lát) yêu cầu DataFrame phải có index kiểu `DatetimeIndex`.
- **Resample nhầm hàm tập hợp**: Sau khi gọi `.resample()`, phải chắc chắn dùng `.mean()`, `.sum()`, v.v.. nếu downsample, hoặc `.ffill()`, `.bfill()` nếu upsample.
