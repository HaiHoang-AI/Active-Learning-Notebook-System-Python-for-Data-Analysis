# Chương 9: Trực quan hóa (Plotting and Visualization)

## Hàm/Phương thức quan trọng (Matplotlib & Seaborn)

| Function/Method | Mô tả | Ví dụ |
|---|---|---|
| `plt.subplots(r, c)` | Tạo Figure và lưới các Axes (subplot) | `fig, axes = plt.subplots(2, 2)` |
| `df.plot()` | Phương thức vẽ đồ thị nhanh của Pandas | `df.plot(kind='line', ax=axes[0,0])` |
| `plt.bar(x, y)` | Vẽ biểu đồ cột | `ax.bar(x, y, color='k')` |
| `plt.hist(x, bins)` | Vẽ biểu đồ phân phối histogram | `ax.hist(data, bins=50)` |
| `plt.scatter(x, y)` | Vẽ biểu đồ phân tán | `ax.scatter(x, y, alpha=0.5)` |
| `ax.annotate()` | Ghi chú văn bản lên điểm dữ liệu | `ax.annotate('Max', xy=(1, 5))` |
| `sns.barplot(data, x, y)` | Vẽ biểu đồ cột bằng seaborn (có error bars) | `sns.barplot(x='day', y='tip', data=tips)` |
| `sns.histplot(...)` | Vẽ histogram với đường cong KDE (seaborn) | `sns.histplot(data, kde=True)` |
| `sns.pairplot(df)` | Ma trận biểu đồ phân tán giữa các biến | `sns.pairplot(df, hue='species')` |

## Các mẫu phổ biến (Common Patterns)
- **Tinh chỉnh giao diện Matplotlib**:
  ```python
  ax.set_title("My Plot")
  ax.set_xlabel("X Label")
  ax.legend(loc='best')
  ```
- **Seaborn Facet Grid (Catplot)**: Phân chia đồ thị thành lưới theo một biến phân loại.
  ```python
  sns.catplot(x='day', y='total_bill', hue='smoker', col='time', data=tips, kind='box')
  ```
- **Lưu đồ thị ra tệp**:
  ```python
  plt.savefig('fig.png', dpi=400, bbox_inches='tight')
  ```

## Lỗi thường gặp (Common Mistakes to Avoid)
- **Thiếu `plt.show()`**: Ở môi trường script bình thường (không phải Jupyter), đồ thị sẽ không hiện nếu quên gọi `plt.show()`.
- **Rối rắm cấu hình đồ thị Pandas**: Đôi khi tinh chỉnh đồ thị gọi từ `df.plot()` khó khăn, tốt nhất nên tạo `fig, ax = plt.subplots()` và truyền `ax=ax` vào `df.plot(ax=ax)`.
- **Dữ liệu Seaborn phải đúng dạng**: Seaborn hoạt động tốt nhất với "Tidy Data" (Dữ liệu dạng dài - long format). Nếu vẽ lỗi, hãy thử `pd.melt()` dữ liệu trước.
