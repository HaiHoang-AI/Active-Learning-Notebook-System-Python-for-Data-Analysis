# Chương 3: Cấu trúc dữ liệu tích hợp, Hàm và Tệp (Python Built-in)

## Hàm/Phương thức quan trọng

| Function/Method | Mô tả | Ví dụ |
|---|---|---|
| `tuple(x)` | Tạo tuple không thể thay đổi | `t = tuple([1, 2, 3])` |
| `list.append(x)` | Thêm phần tử vào cuối list | `l.append(4)` |
| `dict.keys()` / `values()` | Lấy danh sách khóa / giá trị của dictionary | `d.keys()` |
| `set.union(s)` / `\|` | Hợp của 2 tập hợp | `s1 \| s2` |
| `enumerate(seq)` | Lặp qua cấu trúc dữ liệu kèm theo chỉ số | `for i, val in enumerate(l):` |
| `zip(seq1, seq2)` | Ghép các iterable thành các cặp tuple | `for a, b in zip(l1, l2):` |
| `sorted(seq)` | Trả về một list mới đã được sắp xếp | `sorted([3, 1, 2])` |
| `open(path, mode)` | Mở tệp để đọc (`'r'`) hoặc ghi (`'w'`) | `f = open('data.txt', 'r')` |

## Các mẫu phổ biến (Common Patterns)
- **List Comprehension**: Tạo list mới một cách ngắn gọn.
  ```python
  [x**2 for x in arr if x > 0]
  ```
- **Dict Comprehension**: Tạo dictionary nhanh.
  ```python
  {key: val for key, val in zip(keys, values)}
  ```
- **Mở tệp an toàn**: Sử dụng `with` để đảm bảo tệp tự đóng.
  ```python
  with open('file.txt') as f:
      lines = f.readlines()
  ```

## Lỗi thường gặp (Common Mistakes to Avoid)
- **Thay đổi list khi đang lặp**: Tránh dùng `.remove()` trực tiếp trong vòng lặp `for x in list`. Dùng list comprehension để lọc thay thế.
- **Quên đóng tệp**: Nếu không dùng `with open(...)`, bạn có thể quên gọi `f.close()`, gây rò rỉ bộ nhớ hoặc khóa tệp.
- **Sử dụng list làm key cho dict**: Dictionary key phải là unhashable (không thay đổi được). Hãy dùng `tuple` thay vì `list`.
