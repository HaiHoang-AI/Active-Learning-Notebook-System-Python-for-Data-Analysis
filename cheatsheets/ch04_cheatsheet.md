# Chương 4: NumPy Cơ bản (NumPy Basics)

## Hàm/Phương thức quan trọng

| Function/Method | Mô tả | Ví dụ |
|---|---|---|
| `np.array(list)` | Tạo mảng ndarray từ list | `arr = np.array([1, 2, 3])` |
| `np.arange(start, stop)` | Tạo mảng với dải giá trị tương tự range() | `np.arange(0, 10, 2)` |
| `np.zeros(shape)` | Tạo mảng chứa toàn số 0 | `np.zeros((2, 3))` |
| `arr.reshape(shape)` | Thay đổi chiều của mảng | `arr.reshape((3, 4))` |
| `np.where(cond, x, y)` | Trả về x nếu cond True, ngược lại y | `np.where(arr > 0, 1, -1)` |
| `arr.mean(axis)` | Tính trung bình (toàn mảng hoặc theo trục) | `arr.mean(axis=1)` |
| `arr.sort(axis)` | Sắp xếp mảng tại chỗ (in-place) | `arr.sort(1)` |
| `arr.T` hoặc `transpose()`| Chuyển vị mảng | `arr.T` |
| `np.dot(A, B)` / `A @ B` | Nhân ma trận | `A.dot(B)` |
| `np.random.randn(shape)` | Tạo mảng ngẫu nhiên phân phối chuẩn | `np.random.randn(2, 3)` |

## Các mẫu phổ biến (Common Patterns)
- **Boolean Indexing**: Chọn các phần tử thỏa mãn điều kiện.
  ```python
  arr[arr > 5]  # Lấy các phần tử lớn hơn 5
  ```
- **Slicing đa chiều**: Lấy tập con của mảng nhiều chiều.
  ```python
  arr[:2, 1:]  # Lấy 2 hàng đầu, từ cột 1 trở đi
  ```
- **Universal Functions (ufuncs)**: Các thao tác tính toán nhanh trên từng phần tử.
  ```python
  np.sqrt(arr)
  np.exp(arr)
  ```

## Lỗi thường gặp (Common Mistakes to Avoid)
- **Copy vs View**: Slicing trong NumPy trả về "view" chứ không copy. Đổi giá trị view sẽ đổi cả mảng gốc. Dùng `arr[:2].copy()` nếu muốn tạo bản sao độc lập.
- **Phép nhân ma trận vs phép nhân phần tử**: Dùng `*` là nhân từng vị trí tương ứng (element-wise), dùng `@` hoặc `np.dot()` để nhân ma trận (matrix multiplication).
- **Mảng không đồng nhất (dtype = object)**: Nếu danh sách đưa vào `np.array` có độ dài không đều, mảng sẽ bị chuyển thành dạng object, mất đi lợi thế tính toán vector của NumPy.
