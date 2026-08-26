# 📚 Active Learning: Python for Data Analysis

Hệ thống notebook học tập tương tác cho cuốn **"Python for Data Analysis" 3rd Edition** của Wes McKinney.

---

## 🎯 Triết lý học tập

Hệ thống này áp dụng phương pháp **Active Learning 5 tầng** — thay vì chỉ đọc sách rồi chạy code (passive learning), bạn sẽ được thử thách ở nhiều mức độ để ghi nhớ sâu và ứng dụng được ngay.

---

## 🏗️ Cấu trúc mỗi chương

Mỗi notebook `chXX_active.ipynb` gồm 5 tầng:

| Tầng | Biểu tượng | Nội dung | Bạn sẽ làm gì |
|:---:|:---:|---|---|
| 1 | 📖 | **Lý thuyết cốt lõi** | Đọc tóm tắt, xem bảng so sánh, nắm thuật ngữ |
| 2 | 💻 | **Code minh họa** | Chạy code, đọc comment tiếng Việt, quan sát output |
| 3 | 🧪 | **Thí nghiệm tương tác** | Tự viết code hoàn thiện, dự đoán output |
| 4 | 🏋️ | **Bài tập thực chiến** | Phân tích dataset Kaggle thực tế |
| 5 | 📝 | **Flashcard & Tự đánh giá** | Trả lời câu hỏi ôn tập, check kiến thức |

---

## ⏰ Lộ trình học đề xuất (30-60 phút/ngày)

Mỗi chương nên được chia thành **3-4 buổi học**:

```
📅 Ngày 1: Đọc lý thuyết + chạy code minh họa (Tầng 1-2)
📅 Ngày 2: Làm thí nghiệm tương tác (Tầng 3)
📅 Ngày 3: Làm bài tập thực chiến (Tầng 4)
📅 Ngày 4: Tự đánh giá + ôn lại (Tầng 5)
```

> 💡 **Mẹo:** Mở `progress_tracker.ipynb` để theo dõi tiến độ qua từng chương!

---

## 📁 Cấu trúc thư mục

```
active_learning/
├── ch03_active.ipynb        ← Chương học (3→13)
├── ch04_active.ipynb
├── ...
├── ch13_active.ipynb
│
├── mini_projects/           ← Dự án tổng hợp sau mỗi cụm chương
│   ├── mp01_numpy_cruncher.ipynb
│   └── ...
│
├── cheatsheets/             ← Bảng tra cứu nhanh
│   ├── ch03_cheatsheet.md
│   └── ...
│
├── generate/                ← Mã nguồn Python sinh notebook tự động (notebook generator)
│   ├── notebook_helper.py
│   ├── generate_ch03.py
│   └── ...
│
├── datasets/
│   └── kaggle/              ← Dataset Kaggle (cần tải về)
│
└── progress_tracker.ipynb   ← Theo dõi tiến độ
```

---

## 🗺️ Lộ trình các chương + Mini Projects

```
Ch03 (Python cơ bản) ─┐
                       ├──▶ 🏆 Mini Project 1: NumPy Data Cruncher
Ch04 (NumPy)         ─┘

Ch05 (pandas)        ─┐
                       ├──▶ 🏆 Mini Project 2: Data Explorer Dashboard
Ch06 (Đọc/ghi data) ─┘

Ch07 (Làm sạch)     ─┐
                       ├──▶ 🏆 Mini Project 3: Data Cleaning Pipeline
Ch08 (Wrangling)     ─┘

Ch09 (Visualization) ─┐
                       ├──▶ 🏆 Mini Project 4: Visual Analytics Report
Ch10 (GroupBy)       ─┘

Ch11 (Time Series)   ─┐
Ch12 (Modeling)       ├──▶ 🏆 Mini Project 5: Capstone End-to-End
Ch13 (Case Studies)  ─┘
```

---

## 🚀 Bắt đầu

1. Đảm bảo đã cài Python 3.10+ và Jupyter Notebook/Lab
2. Cài các thư viện cần thiết:
   ```bash
   pip install numpy pandas matplotlib seaborn statsmodels scikit-learn lxml openpyxl tables
   ```
3. Tải dataset Kaggle cần thiết (xem hướng dẫn trong từng chương)
4. Mở `ch03_active.ipynb` và bắt đầu học!

---

## ☁️ Thực hành trực tuyến trên Google Colab

Bạn có thể mở trực tiếp các chương học trên Google Colab bằng cách click vào nút dưới đây (không cần cài đặt môi trường trên máy):

| Chương | Tên chương | Trạng thái / Link |
|:---:|---|---|
| **Ch03** | Cấu trúc dữ liệu, Hàm và File | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HaiHoang-AI/Active-Learning-Notebook-System-Python-for-Data-Analysis/blob/main/ch03_active.ipynb) |
| **Ch04** | NumPy cơ bản | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HaiHoang-AI/Active-Learning-Notebook-System-Python-for-Data-Analysis/blob/main/ch04_active.ipynb) |
| **Ch05** | Bắt đầu với pandas | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HaiHoang-AI/Active-Learning-Notebook-System-Python-for-Data-Analysis/blob/main/ch05_active.ipynb) |
| **Ch06** | Đọc/ghi dữ liệu | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HaiHoang-AI/Active-Learning-Notebook-System-Python-for-Data-Analysis/blob/main/ch06_active.ipynb) |
| **Ch07** | Làm sạch dữ liệu | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HaiHoang-AI/Active-Learning-Notebook-System-Python-for-Data-Analysis/blob/main/ch07_active.ipynb) |
| **Ch08** | Data Wrangling: Join, Combine, Reshape | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HaiHoang-AI/Active-Learning-Notebook-System-Python-for-Data-Analysis/blob/main/ch08_active.ipynb) |
| **Ch09** | Plotting & Visualization | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HaiHoang-AI/Active-Learning-Notebook-System-Python-for-Data-Analysis/blob/main/ch09_active.ipynb) |
| **Ch10** | Data Aggregation & Group Operations | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HaiHoang-AI/Active-Learning-Notebook-System-Python-for-Data-Analysis/blob/main/ch10_active.ipynb) |
| **Ch11** | Time Series | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HaiHoang-AI/Active-Learning-Notebook-System-Python-for-Data-Analysis/blob/main/ch11_active.ipynb) |
| **Ch12** | Modeling Libraries | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HaiHoang-AI/Active-Learning-Notebook-System-Python-for-Data-Analysis/blob/main/ch12_active.ipynb) |
| **Ch13** | Case Studies | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/HaiHoang-AI/Active-Learning-Notebook-System-Python-for-Data-Analysis/blob/main/ch13_active.ipynb) |

---

## 📖 Quy ước trong notebook

- **Thuật ngữ kỹ thuật** được giữ nguyên tiếng Anh: DataFrame, Series, indexing, merge, groupby...
- **Giải thích** bằng tiếng Việt
- **`# TODO:`** = chỗ bạn cần tự viết code
- **`<details>`** = click để xem gợi ý / đáp án (trong Jupyter, render khi chuyển sang Markdown mode)
- **⭐⭐⭐** = độ khó bài tập (1-3 sao)

---

*Được tạo bởi Active Learning System — biến đọc sách thành trải nghiệm thực hành.*
