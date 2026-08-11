# Chương 12: Cơ sở Mô hình hóa với Pandas (Introduction to Modeling Libraries)

## Hàm/Phương thức quan trọng

| Function/Method | Mô tả | Ví dụ |
|---|---|---|
| `df.to_numpy()` | Chuyển DF thành mảng numpy (thường cho ML) | `X = df.to_numpy()` |
| `pd.get_dummies()` | Chuyển đổi biến hạng mục thành biến One-Hot | `X = pd.get_dummies(df['category'])` |
| `patsy.dmatrices(...)` | Xây dựng ma trận thiết kế (design matrices) | `y, X = dmatrices('y ~ x1 + x2', data)` |
| `sm.OLS(y, X).fit()` | Hồi quy tuyến tính (Statsmodels - Mảng NumPy) | `model = sm.OLS(y, X).fit()` |
| `smf.ols('eq', data).fit()`| Hồi quy tuyến tính (Statsmodels - Công thức) | `model = smf.ols('y ~ x1 + x2', data=df).fit()` |
| `LogisticRegression()` | Khởi tạo mô hình scikit-learn | `model = LogisticRegression()` |
| `model.fit(X, y)` | Huấn luyện mô hình (scikit-learn) | `model.fit(X_train, y_train)` |
| `cross_val_score(...)` | Đánh giá chéo (Cross-Validation) scikit-learn| `cross_val_score(model, X, y, cv=4)` |

## Các mẫu phổ biến (Common Patterns)
- **Kết nối Pandas với Scikit-Learn**: 
  Scikit-Learn chủ yếu nhận mảng numpy 2 chiều, DataFrame có thể truyền trực tiếp.
  ```python
  X = df[['col1', 'col2']]
  y = df['target']
  model.fit(X, y)
  ```
- **Sử dụng Công thức (Patsy)**: Dễ dàng thêm biến tương tác (interaction terms).
  ```python
  y, X = dmatrices('y ~ x1 + x1:x2', data=df, return_type='dataframe')
  ```
- **Trích xuất thông số từ Statsmodels**:
  ```python
  result = model.fit()
  print(result.summary())
  ```

## Lỗi thường gặp (Common Mistakes to Avoid)
- **Quên thêm cột hệ số chặn (Intercept) trong Statsmodels**: Khác với R hoặc scikit-learn, `sm.OLS` không tự thêm intercept. Bạn phải gọi `sm.add_constant(X)` trước. Ngược lại, công thức Patsy (`smf.ols`) tự động bao gồm chặn.
- **Data Leakage (Rò rỉ dữ liệu)**: Áp dụng `StandardScaler()` hoặc `pd.get_dummies()` trên toàn bộ dữ liệu trước khi cắt Train/Test set. Hãy chia dữ liệu (Train/Test) trước rồi fit biến đổi trên tập Train.
- **Không quy chuẩn hóa trước khi dùng LR / SVM**: Các mô hình trong scikit-learn (như hồi quy Logistic có penalty) nhạy cảm với thang đo của dữ liệu. Cần scale (chuẩn hóa) biến số.
