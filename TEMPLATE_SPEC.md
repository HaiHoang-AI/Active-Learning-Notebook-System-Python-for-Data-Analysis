# Active Learning Notebook — Template Specification

Tài liệu này mô tả chi tiết cách tạo mỗi notebook chương học.

## 1. Công cụ: notebook_helper.py

File `notebook_helper.py` nằm tại `c:\Users\ADMIN\Desktop\Python for DA\active_learning\notebook_helper.py`.

### Cách sử dụng cơ bản

```python
import sys
sys.path.insert(0, r"c:\Users\ADMIN\Desktop\Python for DA\active_learning")
from notebook_helper import NotebookBuilder

nb = NotebookBuilder()

# Markdown cell
nb.md("# Title\n\nContent here")

# Code cell
nb.code("import pandas as pd\ndf = pd.read_csv('data.csv')\ndf.head()")

# Tier header (tự động format)
nb.tier_header(1, "Tên phần")

# Interactive experiment (Tier 3)
nb.experiment(
    name="Tên thí nghiệm",
    task_desc="Mô tả nhiệm vụ",
    code_template="# TODO: Hoàn thành\nresult = ___",
    hint="Gợi ý nội dung",
    solution="result = df.groupby('col').mean()",
    assert_code='assert len(result) > 0, "Kiểm tra lại!"'
)

# Exercise (Tier 4)
nb.exercise(
    number=1,
    name="Tên bài",
    difficulty=2,
    dataset="Dataset name",
    requirements=["Yêu cầu 1", "Yêu cầu 2"],
    rubric=["Tiêu chí 1 (2đ)", "Tiêu chí 2 (3đ)"]
)

# Flashcard (Tier 5)
nb.flashcard(1, "Câu hỏi?", "Đáp án chi tiết")

# Checklist
nb.checklist("Tôi đã nắm được", ["Khái niệm A", "Kỹ thuật B"])

# Save
nb.save(r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\chXX_active.ipynb")
```

## 2. Cấu trúc nội dung bắt buộc

### Header (đầu notebook)
```python
nb.md("""# 📚 Chương XX: [Tiêu đề tiếng Việt]

**Nguồn:** Python for Data Analysis, 3rd Edition — Wes McKinney  
**Thời gian ước tính:** X buổi × 30-60 phút

---

## 🎯 Mục tiêu học tập

Sau chương này, bạn sẽ:
- Hiểu được ...
- Biết cách ...
- Có thể ...""")
```

### Tầng 1: 📖 Lý thuyết cốt lõi (~15% notebook)
- **KHÔNG dịch nguyên văn sách**. Tóm tắt cô đọng bằng lời riêng
- Sử dụng bảng so sánh khi có nhiều khái niệm tương tự
- Mỗi phần lý thuyết NGẮN (2-4 đoạn), theo sau bởi code minh họa
- Bảng thuật ngữ Việt-Anh cho mỗi section

### Tầng 2: 💻 Code minh họa (~20% notebook)
- Giữ code logic từ notebook gốc nhưng viết lại với comment tiếng Việt
- Comment giải thích "TẠI SAO" dùng kỹ thuật này, không chỉ mô tả code
- Xen kẽ markdown cell giữa các code cells để giải thích
- Tổ chức lại code theo luồng logic, nhóm các concept liên quan

### Tầng 3: 🧪 Thí nghiệm tương tác (~25% notebook)
- 5-8 thí nghiệm cho mỗi chương
- Dùng `nb.experiment()` helper
- Các dạng thí nghiệm:
  a) **Fill-in-the-blank**: Code có chỗ trống `___`
  b) **Dự đoán output**: Cho code, hỏi output là gì
  c) **Debug challenge**: Code có bug, tìm và sửa
  d) **Refactor**: Viết lại code hiệu quả hơn
- Mỗi thí nghiệm CÓ hint và đáp án

### Tầng 4: 🏋️ Bài tập thực chiến (~30% notebook)
- 3-5 bài tập, tăng dần độ khó (⭐ → ⭐⭐⭐)
- Sử dụng Kaggle dataset (path sẽ là: `../datasets/kaggle/[tên_file]`)
- Bài 1: luôn bắt đầu bằng load + khám phá data
- Bài cuối: đòi hỏi kết hợp nhiều kỹ thuật trong chương
- Mỗi bài có rubric tự chấm
- Dùng `nb.exercise()` helper, sau đó thêm code cell trống cho student

### Tầng 5: 📝 Flashcard & Tự đánh giá (~10% notebook)
- 10-15 câu hỏi (mix trắc nghiệm + đúng/sai + tự luận ngắn)
- Dùng `nb.flashcard()` helper
- Cuối cùng: checklist "Tôi đã nắm được" dùng `nb.checklist()`
- Gợi ý đọc thêm (nếu có)

## 3. Quy ước ngôn ngữ
- Viết bằng tiếng Việt, tự nhiên, dễ hiểu
- Giữ nguyên thuật ngữ kỹ thuật tiếng Anh: DataFrame, Series, ndarray, indexing, slicing, merge, join, groupby, pivot, reshape, boolean, integer, float, string, list, tuple, dict, set, function, method, module, library, import, etc.
- Tên hàm/method viết dạng code: `pd.read_csv()`, `df.groupby()`, `np.array()`
- Comment code bằng tiếng Việt

## 4. Quy ước đường dẫn dataset
- Dataset sách: `../pydata-book-3rd-edition/examples/` và `../pydata-book-3rd-edition/datasets/`
- Dataset Kaggle: `../datasets/kaggle/` (note: user cần tự tải)

## 5. Quy ước chất lượng
- Mỗi notebook phải có ít nhất 50 cells
- Code phải chạy được (trừ các TODO cells)
- Không có cell trống vô nghĩa
- Mỗi section có tiêu đề rõ ràng
- Consistency trong formatting xuyên suốt notebook

## 6. Thông tin từng chương

| Ch | Tiêu đề | Notebook gốc | Dataset Kaggle đề xuất |
|:--:|---------|:------------:|------------------------|
| 03 | Cấu trúc dữ liệu, Hàm và File | ch03.ipynb (123 cells) | Supermarket Sales |
| 04 | NumPy: Mảng và Tính toán Vector hóa | ch04.ipynb (114 cells) | House Prices |
| 05 | Bắt đầu với pandas | ch05.ipynb (142 cells) | World Happiness Report |
| 06 | Đọc, Lưu trữ và Định dạng Dữ liệu | ch06.ipynb (74 cells) | Fun Beginner-Friendly Datasets |
| 07 | Làm sạch và Chuẩn bị Dữ liệu | ch07.ipynb (123 cells) | Titanic |
| 08 | Data Wrangling: Join, Combine, Reshape | ch08.ipynb (76 cells) | E-Commerce Data |
| 09 | Vẽ biểu đồ và Trực quan hóa | ch09.ipynb (56 cells) | COVID-19 Data |
| 10 | Tổng hợp Dữ liệu và Thao tác Nhóm | ch10.ipynb (89 cells) | FIFA 23 Players |
| 11 | Chuỗi thời gian | ch11.ipynb (119 cells) | Bitcoin Historical Data |
| 12 | Giới thiệu Thư viện Modeling | ch12.ipynb (46 cells) | Heart Disease |
| 13 | Ví dụ Phân tích Dữ liệu (Case Studies) | ch13.ipynb (120 cells) | Dataset gốc trong sách |
