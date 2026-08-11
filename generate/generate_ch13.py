import sys
sys.path.insert(0, r"c:\Users\ADMIN\Desktop\Python for DA\active_learning")
from notebook_helper import NotebookBuilder

nb = NotebookBuilder()

nb.md("""# 📚 Chương 13: Ví dụ Phân tích Dữ liệu (Case Studies)

**Nguồn:** Python for Data Analysis, 3rd Edition — Wes McKinney  
**Thời gian ước tính:** 5 buổi × 60 phút

---

## 🎯 Mục tiêu học tập

Sau chương này, bạn sẽ:
- Hiểu được cách áp dụng các công cụ Pandas, NumPy, và Matplotlib/Seaborn vào các bài toán thực tế.
- Biết cách xử lý nhiều định dạng dữ liệu (JSON, CSV, txt).
- Có thể phân tích, nhóm, và trực quan hóa các tập dữ liệu đa dạng.
- Rèn luyện kỹ năng giải quyết vấn đề với dữ liệu thực.""")


# =====================================================================
# TIER 1: LÝ THUYẾT VÀ CASE STUDY 1
# =====================================================================

nb.tier_header(1, "Lý thuyết cốt lõi & Các Case Study")
nb.md("""Trong chương này, chúng ta không học thêm thư viện mới mà sẽ ứng dụng những gì đã học vào 5 bộ dữ liệu thực tế:

1. **Dữ liệu Bitly từ USA.gov**: Phân tích log dữ liệu định dạng JSON, trích xuất thông tin múi giờ, hệ điều hành và trình duyệt.
2. **Dữ liệu MovieLens 1M**: Phân tích đánh giá phim, kết hợp (merge) nhiều bảng dữ liệu và sử dụng `pivot_table` để tìm sự khác biệt sở thích theo giới tính.
3. **Tên trẻ em ở Mỹ (1880-2010)**: Phân tích xu hướng đặt tên theo thời gian, kết hợp hàng trăm tệp CSV thành một DataFrame duy nhất.
4. **Cơ sở dữ liệu Thực phẩm USDA**: Xử lý dữ liệu JSON lồng nhau (nested JSON), phân tích thành phần dinh dưỡng.
5. **Đóng góp chiến dịch tranh cử FEC 2012**: Phân tích dữ liệu đóng góp chính trị, chia nhóm (binning) và phân tích theo đảng phái/nghề nghiệp.

### 📖 Bảng Thuật Ngữ
- **JSON (JavaScript Object Notation)**: Định dạng dữ liệu phổ biến trên web, cấu trúc tương tự từ điển (dictionary) trong Python.
- **Merge/Join**: Gộp các bảng dữ liệu có chung một hoặc nhiều cột chìa khóa.
- **Pivot Table**: Bảng tổng hợp dữ liệu đa chiều, thường dùng để tính trung bình, tổng... theo các nhóm.
- **Nested Data**: Dữ liệu lồng nhau (ví dụ: một danh sách bên trong một từ điển).
""")

nb.tier_header(2, "Case Study 1: Dữ liệu Bitly từ USA.gov")
nb.md("""Bộ dữ liệu này chứa thông tin người dùng rút gọn link dạng `.gov` qua dịch vụ Bitly. Dữ liệu được lưu dưới dạng chuỗi JSON trên mỗi dòng.""")

nb.code("""import json
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Đọc file dữ liệu JSON, mỗi dòng là một JSON object
path = "../pydata-book-3rd-edition/datasets/bitly_usagov/example.txt"
with open(path) as f:
    records = [json.loads(line) for line in f]

# Chuyển đổi list of dictionaries thành DataFrame
frame = pd.DataFrame(records)
frame.info()
""")

nb.md("""**Phân tích Múi giờ (Time Zones):** Chúng ta sẽ đếm số lượng người dùng theo từng múi giờ và vẽ biểu đồ.""")

nb.code("""# Điền các giá trị NA bằng 'Missing' và các chuỗi rỗng bằng 'Unknown'
clean_tz = frame["tz"].fillna("Missing")
clean_tz[clean_tz == ""] = "Unknown"

# Đếm tần suất mỗi múi giờ
tz_counts = clean_tz.value_counts()

# Trực quan hóa 10 múi giờ phổ biến nhất
plt.figure(figsize=(10, 4))
subset = tz_counts.head(10)
sns.barplot(y=subset.index, x=subset.to_numpy())
plt.title("Top 10 Múi giờ trong tập dữ liệu USA.gov")
plt.show()
""")

# =====================================================================
# TIER 2: CASE STUDY 2
# =====================================================================

nb.tier_header(2, "Case Study 2: Dữ liệu MovieLens 1M")
nb.md("""Bộ dữ liệu này gồm 3 bảng: users (người dùng), ratings (đánh giá), movies (phim). Chúng ta cần kết hợp chúng lại.""")

nb.code("""# Đọc 3 bảng dữ liệu
unames = ["user_id", "gender", "age", "occupation", "zip"]
users = pd.read_table("../pydata-book-3rd-edition/datasets/movielens/users.dat", sep="::",
                      header=None, names=unames, engine="python")

rnames = ["user_id", "movie_id", "rating", "timestamp"]
ratings = pd.read_table("../pydata-book-3rd-edition/datasets/movielens/ratings.dat", sep="::",
                        header=None, names=rnames, engine="python")

mnames = ["movie_id", "title", "genres"]
movies = pd.read_table("../pydata-book-3rd-edition/datasets/movielens/movies.dat", sep="::",
                       header=None, names=mnames, engine="python")

# Gộp (merge) cả 3 bảng lại thành một DataFrame duy nhất
data = pd.merge(pd.merge(ratings, users), movies)

# Xem qua một dòng dữ liệu sau khi merge
data.iloc[0]
""")

nb.md("""**Phân tích sự khác biệt đánh giá giữa Nam và Nữ:**""")
nb.code("""# Tạo bảng pivot tính điểm trung bình (rating) theo tên phim (title) và giới tính (gender)
mean_ratings = data.pivot_table("rating", index="title",
                                columns="gender", aggfunc="mean")

# Chỉ xét các phim có ít nhất 250 lượt đánh giá
ratings_by_title = data.groupby("title").size()
active_titles = ratings_by_title.index[ratings_by_title >= 250]
mean_ratings = mean_ratings.loc[active_titles]

# Tìm các phim có sự chênh lệch điểm lớn nhất giữa Nam và Nữ
mean_ratings["diff"] = mean_ratings["M"] - mean_ratings["F"]
sorted_by_diff = mean_ratings.sort_values("diff")

# Phim Nữ thích hơn Nam
print("Top phim Nữ thích hơn Nam:")
print(sorted_by_diff.head())
""")

# =====================================================================
# TIER 2: CASE STUDY 3
# =====================================================================

nb.tier_header(2, "Case Study 3: Tên trẻ em ở Mỹ (1880-2010)")
nb.md("""Dữ liệu được chia thành 131 file tương ứng với 131 năm. Ta sẽ dùng vòng lặp để gộp tất cả lại.""")

nb.code("""pieces = []
for year in range(1880, 2011):
    path = f"../pydata-book-3rd-edition/datasets/babynames/yob{year}.txt"
    frame = pd.read_csv(path, names=["name", "sex", "births"])
    
    # Thêm cột năm
    frame["year"] = year
    pieces.append(frame)

# Nối tất cả các DataFrame lại thành một
names = pd.concat(pieces, ignore_index=True)

# Xem tổng số trẻ em sinh ra theo năm và giới tính
total_births = names.pivot_table("births", index="year",
                                 columns="sex", aggfunc=sum)
total_births.plot(title="Tổng số trẻ sơ sinh theo giới tính và năm")
plt.show()
""")

# =====================================================================
# TIER 2: CASE STUDY 4
# =====================================================================

nb.tier_header(2, "Case Study 4: Cơ sở dữ liệu Thực phẩm USDA")
nb.md("""Dữ liệu USDA được lưu dưới dạng danh sách các JSON object lồng nhau.""")

nb.code("""import json
db = json.load(open("../pydata-book-3rd-edition/datasets/usda_food/database.json"))

# Trích xuất thông tin cơ bản của các loại thực phẩm
info_keys = ["description", "group", "id", "manufacturer"]
info = pd.DataFrame(db, columns=info_keys)

# Phân tích sự phân bố của các nhóm thực phẩm
plt.figure(figsize=(10, 6))
info.group.value_counts().head(10).plot(kind="barh")
plt.title("Top 10 nhóm thực phẩm")
plt.show()
""")

# =====================================================================
# TIER 2: CASE STUDY 5
# =====================================================================

nb.tier_header(2, "Case Study 5: Dữ liệu Đóng góp FEC 2012")
nb.md("""Dữ liệu đóng góp tài chính cho các ứng viên Tổng thống năm 2012.""")

nb.code("""fec = pd.read_csv("../pydata-book-3rd-edition/datasets/fec/P00000001-ALL.csv", low_memory=False)

# Xem qua các cột
print(fec.info())

# Xem đóng góp theo ứng viên
print(fec["cand_nm"].value_counts().head())
""")

# =====================================================================
# TIER 3: THÍ NGHIỆM TƯƠNG TÁC
# =====================================================================
nb.tier_header(3, "Thí nghiệm tương tác")

nb.experiment(
    name="Thí nghiệm 1: Trích xuất trình duyệt từ trường 'a'",
    task_desc="Trường 'a' (agent) chứa thông tin trình duyệt. Hãy tạo một Series chứa từ đầu tiên của trường 'a' (thường là tên trình duyệt), bỏ qua các giá trị NA.",
    code_template="""# frame đã được định nghĩa ở trên
# TODO: Hoàn thành code
results = pd.Series([x.split()[0] for x in frame["a"].___])
results.value_counts().head(5)""",
    hint="Dùng phương thức loại bỏ giá trị rỗng của pandas (dropna)",
    solution="results = pd.Series([x.split()[0] for x in frame['a'].dropna()])\nresults.value_counts().head(5)",
    assert_code='assert "results" in locals(), "Chưa tạo biến results!"'
)

nb.experiment(
    name="Thí nghiệm 2: Lọc các bộ phim",
    task_desc="Trong tập MovieLens, tìm danh sách các bộ phim có CHÍNH XÁC từ 100 đến 150 lượt đánh giá.",
    code_template="""# ratings_by_title là Series đếm số lượt đánh giá
# TODO: Lọc các bộ phim (index) có số đánh giá từ 100 đến 150
medium_titles = ratings_by_title[(ratings_by_title >= ___) & (ratings_by_title <= ___)]
medium_titles.head()""",
    hint="Dùng toán tử so sánh >= và <= cùng với &",
    solution="medium_titles = ratings_by_title[(ratings_by_title >= 100) & (ratings_by_title <= 150)]",
    assert_code='assert len(medium_titles) > 0, "Kết quả không đúng!"'
)

nb.experiment(
    name="Thí nghiệm 3: Thêm cột tỷ lệ (prop) cho Baby Names",
    task_desc="Viết hàm để tính tỷ lệ (prop) số lượng của mỗi cái tên so với tổng số tên trong cùng một nhóm (cùng năm, cùng giới tính).",
    code_template="""def add_prop(group):
    # TODO: Thêm cột prop = births / tổng births của nhóm
    group["prop"] = group["births"] / ___
    return group

# names_with_prop = names.groupby(["year", "sex"], group_keys=False).apply(add_prop)""",
    hint="Tính tổng của cột births trong group bằng group['births'].sum()",
    solution="group['prop'] = group['births'] / group['births'].sum()",
    assert_code='True'
)

nb.experiment(
    name="Thí nghiệm 4: Tìm tên phổ biến nhất năm 2010",
    task_desc="Tìm cái tên cho bé gái (F) phổ biến nhất năm 2010.",
    code_template="""# names là DataFrame chứa tất cả dữ liệu
# TODO: Lọc dữ liệu năm 2010, giới tính F và sắp xếp giảm dần theo births
girls_2010 = names[(names["year"] == ___) & (names["sex"] == "___")]
top_girl = girls_2010.sort_values(by="births", ascending=___).head(1)
top_girl""",
    hint="Lọc year == 2010, sex == 'F', sắp xếp ascending=False",
    solution="""girls_2010 = names[(names["year"] == 2010) & (names["sex"] == "F")]
top_girl = girls_2010.sort_values(by="births", ascending=False).head(1)""",
    assert_code='assert "Isabella" in top_girl["name"].values, "Sai tên rồi!"'
)

nb.experiment(
    name="Thí nghiệm 5: Refactor Code Đếm",
    task_desc="Sử dụng `collections.Counter` để đếm tần suất múi giờ thay vì dùng vòng lặp thông thường.",
    code_template="""from collections import Counter
time_zones = [rec["tz"] for rec in records if "tz" in rec]

# TODO: Dùng Counter để đếm time_zones và lấy top 10
counts = Counter(___)
top_10 = counts.___(___)
top_10""",
    hint="Truyền time_zones vào Counter, dùng phương thức most_common(10)",
    solution="counts = Counter(time_zones)\ntop_10 = counts.most_common(10)",
    assert_code='assert len(top_10) == 10, "Phải trả về 10 kết quả!"'
)

# =====================================================================
# TIER 4: BÀI TẬP THỰC CHIẾN
# =====================================================================
nb.tier_header(4, "Bài tập thực chiến")

nb.exercise(
    number=1,
    name="Phân tích HĐH của người dùng từ Bitly (⭐)",
    difficulty=1,
    dataset="datasets/bitly_usagov/example.txt",
    requirements=[
        "Sử dụng DataFrame `cframe` (đã loại bỏ NA của trường 'a').",
        "Tạo cột 'os' mới, chứa giá trị 'Windows' nếu trường 'a' có chứa từ 'Windows', ngược lại là 'Not Windows'.",
        "Nhóm theo múi giờ 'tz' và hệ điều hành 'os', đếm số lượng."
    ],
    rubric=[
        "Tạo đúng cột 'os' (4đ)",
        "Dùng groupby('tz', 'os') và size() hoặc count() để đếm (6đ)"
    ]
)
nb.code("""# Viết code của bạn ở đây
cframe = frame[frame["a"].notna()].copy()
""")

nb.exercise(
    number=2,
    name="Sự phân hóa sở thích phim theo thể loại (⭐⭐)",
    difficulty=2,
    dataset="datasets/movielens/movies.dat và ratings.dat",
    requirements=[
        "Dùng bảng `movies`, tách cột `genres` (đang ngăn cách bằng dấu `|`) thành một list các thể loại.",
        "Dùng hàm `.explode()` để biến mỗi thể loại thành một dòng riêng biệt.",
        "Kết hợp bảng vừa tạo với `ratings` và `users`.",
        "Tính điểm đánh giá trung bình theo thể loại (genre) và giới tính (gender)."
    ],
    rubric=[
        "Tách genres đúng cách bằng str.split('|') (2đ)",
        "Sử dụng explode() hợp lý (3đ)",
        "Merge dữ liệu thành công (2đ)",
        "Dùng pivot_table() hoặc groupby() để tính điểm trung bình (3đ)"
    ]
)
nb.code("""# Viết code của bạn ở đây
""")

nb.exercise(
    number=3,
    name="Phân tích xu hướng chữ cái cuối của tên (⭐⭐⭐)",
    difficulty=3,
    dataset="datasets/babynames/*",
    requirements=[
        "Sử dụng DataFrame `names` chứa tất cả dữ liệu tên trẻ em.",
        "Tạo một Series chứa chữ cái cuối cùng của mỗi tên.",
        "Sử dụng `pivot_table` để tính tổng số ca sinh theo năm và chữ cái cuối cùng.",
        "Tính tỷ lệ phần trăm (proportion) theo tổng số ca sinh của mỗi năm.",
        "Vẽ biểu đồ xu hướng (plot) tỷ lệ sử dụng của các chữ cái 'd', 'n', 'y' cho tên bé trai theo thời gian."
    ],
    rubric=[
        "Trích xuất chữ cái cuối cùng chính xác (Ví dụ: name[-1]) (2đ)",
        "Tạo pivot table đếm số sinh theo năm và chữ cái (2đ)",
        "Tính đúng tỷ lệ phần trăm (prop) (3đ)",
        "Trực quan hóa thành công xu hướng của 'd', 'n', 'y' (3đ)"
    ]
)
nb.code("""# Viết code của bạn ở đây
""")

# =====================================================================
# TIER 5: FLASHCARD & CHECKLIST
# =====================================================================
nb.tier_header(5, "Flashcard & Tự đánh giá")

nb.flashcard(1, "Phương thức nào trong pandas giúp biến đổi các phần tử dạng list trong cột thành các dòng riêng biệt?", "Phương thức `explode()`.")
nb.flashcard(2, "Để tạo một bảng tổng hợp nhiều chiều (ví dụ: trung bình rating theo phim và giới tính), ta thường dùng hàm gì?", "`pivot_table()`")
nb.flashcard(3, "Để lấy n phần tử lớn nhất trong một Series, hàm nào của pandas tối ưu hơn `sort_values().head(n)`?", "Hàm `nlargest(n)`.")
nb.flashcard(4, "JSON là viết tắt của gì?", "JavaScript Object Notation - Định dạng đối tượng JavaScript.")
nb.flashcard(5, "Làm sao để loại bỏ (drop) các dòng có giá trị NA trong một Series?", "Dùng phương thức `.dropna()`")
nb.flashcard(6, "Trong biểu thức chính quy (regular expressions) của pandas, làm sao để kiểm tra một cột chuỗi có chứa từ 'Windows' hay không?", "Dùng `.str.contains('Windows')`")
nb.flashcard(7, "Hàm nào của `collections` giúp đếm số lần xuất hiện của các phần tử trong list một cách nhanh chóng?", "`collections.Counter`")
nb.flashcard(8, "Tham số nào trong `pd.concat` dùng để bỏ qua các chỉ số index cũ và tạo index mới tuần tự?", "`ignore_index=True`")
nb.flashcard(9, "Toán tử `&` trong việc lọc DataFrame của pandas đóng vai trò gì?", "Là toán tử AND logic, phải dùng ngoặc tròn cho từng điều kiện.")
nb.flashcard(10, "Tập dữ liệu quá lớn (ví dụ FEC) có thể gây ra cảnh báo `DtypeWarning`. Làm sao để tắt cảnh báo này khi dùng `read_csv`?", "Thiết lập `low_memory=False`.")

nb.checklist("Tôi đã nắm vững", [
    "Cách phân tích dữ liệu JSON dạng chuỗi (log files)",
    "Kỹ năng gộp nhiều bảng dữ liệu với `pd.merge()`",
    "Sử dụng `pivot_table` để tính toán số liệu đa chiều",
    "Đọc và kết nối hàng loạt file CSV bằng `pd.concat()`",
    "Trích xuất dữ liệu và làm sạch dữ liệu chuỗi (`str.split`, `str.contains`)",
    "Thực hiện các phân tích thực tế và giải quyết bài toán phức tạp"
])

nb.save(r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\ch13_active.ipynb")
nb.summary()
