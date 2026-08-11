import sys
sys.path.insert(0, r"c:\Users\ADMIN\Desktop\Python for DA\active_learning")
from notebook_helper import NotebookBuilder

nb = NotebookBuilder()

# ============================================================
# HEADER
# ============================================================
nb.md("""# 📊 Progress Tracker — Active Learning: Python for Data Analysis

Sử dụng notebook này để theo dõi tiến độ học tập của bạn qua từng chương và mini project.

**Cách sử dụng:**
- Chạy cell code bên dưới để xem biểu đồ tiến độ
- Cập nhật trạng thái trong dictionary `progress` mỗi khi hoàn thành 1 tầng
- Giá trị: `0` = Chưa bắt đầu, `1` = Đang làm, `2` = Hoàn thành

---""")

# ============================================================
# PROGRESS DATA
# ============================================================
nb.md("## 📝 Cập nhật tiến độ\n\nChỉnh sửa dictionary bên dưới để theo dõi tiến độ của bạn:")

nb.code("""# ====================================================
# 📝 CẬP NHẬT TIẾN ĐỘ CỦA BẠN TẠI ĐÂY
# Giá trị: 0 = Chưa bắt đầu, 1 = Đang làm, 2 = Hoàn thành
# ====================================================

progress = {
    "Ch03: Cấu trúc dữ liệu, Hàm và File": {
        "T1_Ly_thuyet": 0, "T2_Code": 0, "T3_Thi_nghiem": 0,
        "T4_Bai_tap": 0, "T5_Danh_gia": 0
    },
    "Ch04: NumPy cơ bản": {
        "T1_Ly_thuyet": 0, "T2_Code": 0, "T3_Thi_nghiem": 0,
        "T4_Bai_tap": 0, "T5_Danh_gia": 0
    },
    "Ch05: Bắt đầu với pandas": {
        "T1_Ly_thuyet": 0, "T2_Code": 0, "T3_Thi_nghiem": 0,
        "T4_Bai_tap": 0, "T5_Danh_gia": 0
    },
    "Ch06: Đọc/ghi dữ liệu": {
        "T1_Ly_thuyet": 0, "T2_Code": 0, "T3_Thi_nghiem": 0,
        "T4_Bai_tap": 0, "T5_Danh_gia": 0
    },
    "Ch07: Làm sạch dữ liệu": {
        "T1_Ly_thuyet": 0, "T2_Code": 0, "T3_Thi_nghiem": 0,
        "T4_Bai_tap": 0, "T5_Danh_gia": 0
    },
    "Ch08: Data Wrangling": {
        "T1_Ly_thuyet": 0, "T2_Code": 0, "T3_Thi_nghiem": 0,
        "T4_Bai_tap": 0, "T5_Danh_gia": 0
    },
    "Ch09: Visualization": {
        "T1_Ly_thuyet": 0, "T2_Code": 0, "T3_Thi_nghiem": 0,
        "T4_Bai_tap": 0, "T5_Danh_gia": 0
    },
    "Ch10: GroupBy & Aggregation": {
        "T1_Ly_thuyet": 0, "T2_Code": 0, "T3_Thi_nghiem": 0,
        "T4_Bai_tap": 0, "T5_Danh_gia": 0
    },
    "Ch11: Time Series": {
        "T1_Ly_thuyet": 0, "T2_Code": 0, "T3_Thi_nghiem": 0,
        "T4_Bai_tap": 0, "T5_Danh_gia": 0
    },
    "Ch12: Modeling Libraries": {
        "T1_Ly_thuyet": 0, "T2_Code": 0, "T3_Thi_nghiem": 0,
        "T4_Bai_tap": 0, "T5_Danh_gia": 0
    },
    "Ch13: Case Studies": {
        "T1_Ly_thuyet": 0, "T2_Code": 0, "T3_Thi_nghiem": 0,
        "T4_Bai_tap": 0, "T5_Danh_gia": 0
    },
}

mini_projects = {
    "MP01: NumPy Data Cruncher": 0,
    "MP02: Data Explorer Dashboard": 0,
    "MP03: Data Cleaning Pipeline": 0,
    "MP04: Visual Analytics Report": 0,
    "MP05: Capstone End-to-End": 0,
}

print("✅ Dữ liệu tiến độ đã được tải!")""")

# ============================================================
# VISUALIZATION CODE
# ============================================================
nb.md("## 📊 Biểu đồ tiến độ\n\nChạy cell bên dưới để xem biểu đồ tiến độ tổng quan:")

nb.code("""%matplotlib inline
import matplotlib.pyplot as plt
import numpy as np

# Tính phần trăm hoàn thành cho mỗi chương
chapters = list(progress.keys())
completion = []
for ch in chapters:
    tiers = progress[ch]
    total = sum(1 for v in tiers.values() if v == 2)
    completion.append(total / len(tiers) * 100)

# Tạo biểu đồ
fig, axes = plt.subplots(2, 1, figsize=(14, 10), gridspec_kw={'height_ratios': [3, 1]})

# --- Biểu đồ 1: Tiến độ từng chương ---
ax1 = axes[0]
colors = ['#e74c3c' if c == 0 else '#f39c12' if c < 100 else '#2ecc71' for c in completion]
bars = ax1.barh(range(len(chapters)), completion, color=colors, edgecolor='white', height=0.7)

# Thêm label cho mỗi bar
for i, (bar, pct) in enumerate(zip(bars, completion)):
    ax1.text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2,
             f'{pct:.0f}%', va='center', fontsize=10, fontweight='bold')

ax1.set_yticks(range(len(chapters)))
ax1.set_yticklabels(chapters, fontsize=10)
ax1.set_xlim(0, 110)
ax1.set_xlabel('Phần trăm hoàn thành (%)', fontsize=11)
ax1.set_title('📚 Tiến độ học tập theo chương', fontsize=14, fontweight='bold', pad=15)
ax1.invert_yaxis()
ax1.axvline(x=100, color='#2ecc71', linestyle='--', alpha=0.3)

# --- Biểu đồ 2: Mini Projects ---
ax2 = axes[1]
mp_names = [name.split(': ')[1] for name in mini_projects.keys()]
mp_status = list(mini_projects.values())
mp_colors = ['#e74c3c' if s == 0 else '#f39c12' if s == 1 else '#2ecc71' for s in mp_status]
ax2.barh(range(len(mp_names)), [100 if s == 2 else 50 if s == 1 else 0 for s in mp_status],
         color=mp_colors, edgecolor='white', height=0.6)
ax2.set_yticks(range(len(mp_names)))
ax2.set_yticklabels(mp_names, fontsize=10)
ax2.set_xlim(0, 110)
ax2.set_title('🏆 Mini Projects', fontsize=14, fontweight='bold', pad=15)
ax2.invert_yaxis()

plt.tight_layout(pad=3.0)
plt.show()

# Tổng kết
total_tiers = sum(len(v) for v in progress.values())
completed_tiers = sum(1 for ch in progress.values() for v in ch.values() if v == 2)
overall = completed_tiers / total_tiers * 100
print(f"\\n{'='*50}")
print(f"📈 TỔNG TIẾN ĐỘ: {completed_tiers}/{total_tiers} tầng ({overall:.1f}%)")
print(f"{'='*50}")""")

# ============================================================
# DETAILED VIEW
# ============================================================
nb.md("## 📋 Chi tiết từng chương\n\nChạy cell bên dưới để xem trạng thái chi tiết:")

nb.code("""# Hiển thị bảng chi tiết
status_icons = {0: "⬜", 1: "🟡", 2: "✅"}
tier_labels = {
    "T1_Ly_thuyet": "📖 Lý thuyết",
    "T2_Code": "💻 Code",
    "T3_Thi_nghiem": "🧪 Thí nghiệm",
    "T4_Bai_tap": "🏋️ Bài tập",
    "T5_Danh_gia": "📝 Đánh giá"
}

print("=" * 75)
print(f"{'CHƯƠNG':<35} {'📖':^5} {'💻':^5} {'🧪':^5} {'🏋️':^5} {'📝':^5}")
print("=" * 75)

for ch_name, tiers in progress.items():
    icons = " | ".join(status_icons[v] for v in tiers.values())
    completed = sum(1 for v in tiers.values() if v == 2)
    total = len(tiers)
    print(f"{ch_name:<35} {icons}  [{completed}/{total}]")

print("=" * 75)
print("\\nChú thích: ⬜ = Chưa bắt đầu | 🟡 = Đang làm | ✅ = Hoàn thành")
print()
print("Mini Projects:")
for mp_name, status in mini_projects.items():
    print(f"  {status_icons[status]} {mp_name}")""")

# ============================================================
# HEATMAP
# ============================================================
nb.md("## 🗺️ Heatmap tiến độ\n\nMột cách nhìn khác về tiến độ học tập:")

nb.code("""import matplotlib.pyplot as plt
import numpy as np

# Tạo ma trận tiến độ
chapters_short = [ch.split(': ')[0] for ch in progress.keys()]
tier_names = ['Lý thuyết', 'Code', 'Thí nghiệm', 'Bài tập', 'Đánh giá']
matrix = np.array([[v for v in ch.values()] for ch in progress.values()])

fig, ax = plt.subplots(figsize=(10, 7))

# Custom colormap: đỏ -> vàng -> xanh
from matplotlib.colors import ListedColormap
cmap = ListedColormap(['#ffcccc', '#fff3cd', '#d4edda'])

im = ax.imshow(matrix, cmap=cmap, aspect='auto', vmin=0, vmax=2)

# Labels
ax.set_xticks(range(len(tier_names)))
ax.set_xticklabels(tier_names, fontsize=11, rotation=30, ha='right')
ax.set_yticks(range(len(chapters_short)))
ax.set_yticklabels(chapters_short, fontsize=11)

# Thêm text vào mỗi ô
status_text = {0: "⬜", 1: "🟡", 2: "✅"}
for i in range(len(chapters_short)):
    for j in range(len(tier_names)):
        ax.text(j, i, status_text[matrix[i, j]], ha='center', va='center', fontsize=14)

ax.set_title('🗺️ Heatmap Tiến Độ Học Tập', fontsize=14, fontweight='bold', pad=15)
plt.tight_layout()
plt.show()""")

# ============================================================
# NOTES SECTION
# ============================================================
nb.md("""## 📓 Ghi chú cá nhân

Sử dụng phần này để ghi lại những điều bạn học được, câu hỏi cần tìm hiểu thêm, hoặc ý tưởng project.

---

### Chương đang học:
*Ghi chú tại đây...*

### Điều muốn tìm hiểu thêm:
*Ghi chú tại đây...*

### Ý tưởng project cá nhân:
*Ghi chú tại đây...*

---""")

# ============================================================
# STUDY SCHEDULE
# ============================================================
nb.md("""## 📅 Lịch học đề xuất

Với 30-60 phút mỗi ngày, lộ trình hoàn thành ước tính:

| Tuần | Nội dung | Ngày ước tính |
|:---:|---|:---:|
| 1-2 | Ch03 + Ch04 + **MP01** | 8 ngày |
| 3-4 | Ch05 + Ch06 + **MP02** | 8 ngày |
| 5-6 | Ch07 + Ch08 + **MP03** | 8 ngày |
| 7-8 | Ch09 + Ch10 + **MP04** | 8 ngày |
| 9-11 | Ch11 + Ch12 + Ch13 + **MP05** | 12 ngày |
| **Tổng** | | **~44 ngày (~6-7 tuần)** |

> 💡 Đây chỉ là ước tính. Hãy điều chỉnh tốc độ phù hợp với bạn!""")

# ============================================================
# SAVE
# ============================================================
nb.save(r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\progress_tracker.ipynb")
nb.summary()
