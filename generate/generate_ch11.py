import sys
sys.path.insert(0, r"c:\Users\ADMIN\Desktop\Python for DA\active_learning")
from notebook_helper import NotebookBuilder

nb = NotebookBuilder()

nb.md("""# 📚 Chương 11: Chuỗi thời gian (Time Series)

**Nguồn:** Python for Data Analysis, 3rd Edition — Wes McKinney  
**Thời gian ước tính:** 3 buổi × 60 phút

---

## 🎯 Mục tiêu học tập

Sau chương này, bạn sẽ:
- Hiểu và làm việc thành thạo với kiểu dữ liệu ngày giờ (`datetime`, `Timestamp`).
- Xây dựng, lập chỉ mục và cắt (slice) dữ liệu chuỗi thời gian bằng pandas.
- Xử lý tần suất, dịch chuyển thời gian (shifting) và các ngày làm việc (business days).
- Làm việc với múi giờ (time zones).
- Hiểu về chu kỳ (`Period`) và toán tử trên chu kỳ.
- Chuyển đổi tần suất dữ liệu (Resampling) và sử dụng các hàm cửa sổ di động (Moving Window Functions) để phân tích xu hướng.
""")

# =====================================================================
# TIER 1: LÝ THUYẾT CỐT LÕI
# =====================================================================
nb.tier_header(1, "Lý thuyết cốt lõi")

nb.md("""### 1.1 Các kiểu dữ liệu thời gian cơ bản

Phân tích chuỗi thời gian (Time Series) liên quan đến dữ liệu được lập chỉ mục theo thời gian.
Pandas cung cấp hệ thống mạnh mẽ để xử lý các khái niệm này:

| Kiểu / Khái niệm | Giải thích | Module / Lớp tương ứng |
|:---|:---|:---|
| **Timestamp** | Một thời điểm cụ thể (ví dụ: `2023-01-01 12:00:00`) | `datetime`, `pd.Timestamp` |
| **DatetimeIndex** | Chỉ mục cho một chuỗi các `Timestamp` | `pd.DatetimeIndex` |
| **Period** | Một khoảng thời gian cụ thể (ví dụ: tháng 1 năm 2023, cả năm 2023) | `pd.Period` |
| **Timedelta** | Khoảng cách tuyệt đối giữa 2 thời điểm (ví dụ: 5 ngày, 3 giờ) | `datetime.timedelta`, `pd.Timedelta` |

### 1.2 Resampling & Window Functions
- **Resampling**: Quá trình chuyển đổi chuỗi thời gian từ tần suất này sang tần suất khác.
  - *Downsampling*: Từ tần suất cao (vd: ngày) xuống tần suất thấp (vd: tháng), thường đi kèm với các hàm tính tổng hợp (mean, sum).
  - *Upsampling*: Từ tần suất thấp lên tần suất cao, thường đi kèm với nội suy (interpolation).
- **Moving Window (Cửa sổ di động)**: Áp dụng các phép tính (mean, std) trượt qua dữ liệu theo một kích thước cửa sổ nhất định để làm mượt dữ liệu và tìm ra xu hướng.
""")

nb.md("""### Bảng thuật ngữ (Glossary)
- **Time Series**: Chuỗi thời gian
- **Frequency**: Tần suất (ví dụ: hàng ngày, hàng tháng)
- **Shift / Lag**: Dịch chuyển dữ liệu tiến hoặc lùi theo thời gian
- **Time Zone**: Múi giờ
- **Resampling**: Đổi tần suất (Lấy mẫu lại)
- **Rolling Window**: Cửa sổ trượt
""")

# =====================================================================
# TIER 2: CODE MINH HỌA
# =====================================================================
nb.tier_header(2, "Code minh họa")

nb.md("### 2.1 Date and Time Tools (Công cụ ngày giờ)")
nb.code("""import numpy as np
import pandas as pd
from datetime import datetime, timedelta

# Tạo một thời điểm hiện tại
now = datetime.now()
print(f"Bây giờ là: {now}")
print(f"Năm: {now.year}, Tháng: {now.month}, Ngày: {now.day}")

# Tính khoảng cách giữa 2 thời điểm (Timedelta)
delta = datetime(2011, 1, 7) - datetime(2008, 6, 24, 8, 15)
print(f"Khoảng cách: {delta.days} ngày và {delta.seconds} giây")

# Cộng trừ ngày giờ
start = datetime(2011, 1, 7)
print(f"Sau 12 ngày: {start + timedelta(12)}")

# Chuyển string thành datetime và ngược lại
stamp = datetime(2011, 1, 3)
print("Chuyển datetime sang string:", stamp.strftime("%Y-%m-%d"))

value = "2011-01-03"
print("Chuyển string sang datetime:", datetime.strptime(value, "%Y-%m-%d"))

# Sử dụng pandas to_datetime cho việc chuyển đổi nhanh (rất phổ biến)
datestrs = ["2011-07-06 12:00:00", "2011-08-06 00:00:00", None]
idx = pd.to_datetime(datestrs)
print("\\nPandas to_datetime xử lý được cả giá trị thiếu (NaT - Not a Time):")
print(idx)
""")

nb.md("### 2.2 Time Series Basics (Cơ bản về chuỗi thời gian pandas)")
nb.code("""# Tạo một Time Series với DatetimeIndex
dates = [datetime(2011, 1, 2), datetime(2011, 1, 5),
         datetime(2011, 1, 7), datetime(2011, 1, 8),
         datetime(2011, 1, 10), datetime(2011, 1, 12)]
ts = pd.Series(np.random.standard_normal(6), index=dates)

print("Series với DatetimeIndex:")
print(ts)

# Lập chỉ mục và Slicing
print("\\nLấy dữ liệu ngày 10/01/2011 (dùng string):")
print(ts["2011-01-10"])

# Bạn có thể cắt dữ liệu bằng chuỗi datetime
print("\\nSlicing từ 07/01/2011:")
print(ts["2011-01-07":])
""")

nb.md("### 2.3 Date Ranges, Frequencies, and Shifting (Tạo chuỗi ngày, Tần suất và Dịch chuyển)")
nb.code("""# Dùng pd.date_range để tạo danh sách ngày tự động
# Mặc định freq='D' (ngày)
index = pd.date_range("2012-04-01", "2012-05-01")
print("Tạo chuỗi ngày từ 01/04/2012 đến 01/05/2012:")
print(index)

# Tần suất BM (Business Month End - ngày làm việc cuối cùng của tháng)
print("\\nNgày làm việc cuối tháng trong năm 2000:")
print(pd.date_range("2000-01-01", "2000-12-01", freq="BM"))

# Shifting (Dịch chuyển dữ liệu)
# Thường dùng để tính toán phần trăm thay đổi (tỷ suất sinh lời)
ts = pd.Series(np.random.standard_normal(4),
               index=pd.date_range("2000-01-01", periods=4, freq="M"))
print("\\nSeries gốc:")
print(ts)

print("\\nDịch dữ liệu xuống 2 dòng (giữ nguyên index):")
print(ts.shift(2))

print("\\nDịch chuyển index theo tần suất (thêm 2 tháng):")
print(ts.shift(2, freq="M"))
""")

nb.md("### 2.4 Time Zone Handling (Xử lý múi giờ)")
nb.code("""# Mặc định DatetimeIndex trong pandas là tz-naive (không có thông tin múi giờ)
dates = pd.date_range("2012-03-09 09:30", periods=6)
ts = pd.Series(np.random.standard_normal(len(dates)), index=dates)
print(f"Múi giờ mặc định: {ts.index.tz}")

# Gán múi giờ (Localize)
ts_utc = ts.tz_localize("UTC")
print(f"Sau khi gán múi giờ: {ts_utc.index.tz}")

# Chuyển đổi múi giờ (Convert)
ts_eastern = ts_utc.tz_convert("America/New_York")
print("\\nChuyển sang giờ New York (UTC-5/UTC-4 tùy DST):")
print(ts_eastern.index)
""")

nb.md("### 2.5 Resampling and Frequency Conversion (Đổi tần suất)")
nb.code("""# Tạo dữ liệu ngẫu nhiên mỗi phút
rng = pd.date_range("2000-01-01", periods=100, freq="min")
ts = pd.Series(np.random.standard_normal(len(rng)), index=rng)
print("Series gốc (mỗi phút):")
print(ts.head())

# Downsampling: Gộp dữ liệu từ phút thành nhóm 5 phút (tính tổng)
# label='right': Lấy mốc thời gian bên phải làm nhãn
print("\\nResample thành mỗi 5 phút (sum):")
print(ts.resample("5min", closed="right", label="right").sum().head())

# Sử dụng pd.Grouper khi làm việc với DataFrame (rất hữu ích!)
# df.groupby(pd.Grouper(freq="M")).mean() # (Code giả định)
""")

nb.md("### 2.6 Moving Window Functions (Các hàm cửa sổ di động)")
nb.code("""# Load dữ liệu mẫu cổ phiếu (ví dụ giả lập)
close_px_all = pd.DataFrame(
    np.random.standard_normal((1000, 3)).cumsum(axis=0),
    columns=["AAPL", "MSFT", "XOM"],
    index=pd.date_range("2003-01-01", periods=1000, freq="B")
)

aapl_px = close_px_all["AAPL"]

# Tính trung bình động 250 ngày (Rolling Mean)
# Giống như đường SMA250 trong biểu đồ chứng khoán
rolling_mean = aapl_px.rolling(250).mean()

# Biểu đồ hiển thị
import matplotlib.pyplot as plt
plt.figure(figsize=(10, 5))
aapl_px.plot(label="Gốc")
rolling_mean.plot(label="Trung bình động 250 ngày", color='r')
plt.legend()
plt.title("Giá cổ phiếu và Trung bình động")
plt.show()
""")

# =====================================================================
# TIER 3: THÍ NGHIỆM TƯƠNG TÁC
# =====================================================================
nb.tier_header(3, "Thí nghiệm tương tác")

nb.experiment(
    name="1. Thao tác Datetime cơ bản",
    task_desc="Hoàn thành code để tính toán số ngày giữa ngày 14/02/2024 và 01/01/2024.",
    code_template="""from datetime import datetime
d1 = datetime(2024, 2, 14)
d2 = datetime(2024, 1, 1)

# TODO: Tính khoảng cách giữa d1 và d2 (tính bằng số ngày)
days_diff = ___
print("Số ngày chênh lệch:", days_diff)""",
    hint="Dùng phép trừ d1 - d2 sẽ ra một đối tượng timedelta. Sử dụng thuộc tính `.days` của nó.",
    solution="""from datetime import datetime
d1 = datetime(2024, 2, 14)
d2 = datetime(2024, 1, 1)
days_diff = (d1 - d2).days
print("Số ngày chênh lệch:", days_diff)""",
    assert_code="assert days_diff == 44, 'Chưa đúng, hãy thử lại!'"
)

nb.experiment(
    name="2. Tạo chỉ mục thời gian",
    task_desc="Tạo một DatetimeIndex bằng `pd.date_range` bắt đầu từ 01/01/2023, có 10 phần tử với tần suất mỗi tuần vào thứ Hai ('W-MON').",
    code_template="""import pandas as pd
# TODO: Điền các tham số phù hợp
idx = pd.date_range(start=___, periods=___, freq=___)
print(idx)""",
    hint="start='2023-01-01', periods=10, freq='W-MON'",
    solution="""import pandas as pd
idx = pd.date_range(start='2023-01-01', periods=10, freq='W-MON')
print(idx)""",
    assert_code="""assert len(idx) == 10
assert idx[0].dayofweek == 0 # Thứ Hai
assert idx[0].year == 2023"""
)

nb.experiment(
    name="3. Resampling (Downsampling)",
    task_desc="Cho một chuỗi thời gian dữ liệu từng ngày. Hãy nhóm chúng lại thành tần suất hàng tháng (tính trung bình).",
    code_template="""import numpy as np
import pandas as pd
rng = pd.date_range('2023-01-01', periods=100, freq='D')
ts = pd.Series(np.random.randint(0, 100, len(rng)), index=rng)

# TODO: Tính trung bình theo mỗi tháng (dùng resample)
monthly_mean = ts.resample(___).___()
print(monthly_mean)""",
    hint="Tần suất tháng ký hiệu là 'M'. Hàm tính trung bình là `.mean()`.",
    solution="""import numpy as np
import pandas as pd
rng = pd.date_range('2023-01-01', periods=100, freq='D')
ts = pd.Series(np.random.randint(0, 100, len(rng)), index=rng)
monthly_mean = ts.resample('M').mean()
print(monthly_mean)""",
    assert_code="""assert len(monthly_mean) == 4 # Tháng 1,2,3,4"""
)

nb.experiment(
    name="4. Dịch chuyển dữ liệu (Shift)",
    task_desc="Tính phần trăm thay đổi của giá trị trong Series so với ngày trước đó. (Giá trị hôm nay - Giá trị hôm qua) / Giá trị hôm qua.",
    code_template="""import pandas as pd
ts = pd.Series([100, 105, 102, 110, 115], index=pd.date_range('2023-01-01', periods=5))

# TODO: Tính % thay đổi. Gợi ý: dùng ts.shift(1) để lấy giá trị hôm qua.
# Công thức: (Hôm nay / Hôm qua) - 1
pct_change = ___
print(pct_change)""",
    hint="pct_change = (ts / ts.shift(1)) - 1. Lưu ý pandas có sẵn hàm `ts.pct_change()`",
    solution="""import pandas as pd
ts = pd.Series([100, 105, 102, 110, 115], index=pd.date_range('2023-01-01', periods=5))
pct_change = (ts / ts.shift(1)) - 1
print(pct_change)""",
    assert_code="""import numpy as np
assert np.isclose(pct_change.iloc[1], 0.05)"""
)

nb.experiment(
    name="5. Xử lý múi giờ",
    task_desc="Chuyển một DatetimeIndex từ tz-naive sang UTC, sau đó đổi sang múi giờ 'Asia/Ho_Chi_Minh'.",
    code_template="""import pandas as pd
rng = pd.date_range('2023-01-01 12:00', periods=3)

# TODO: Gán múi giờ UTC, sau đó convert sang 'Asia/Ho_Chi_Minh'
rng_vn = rng.tz_localize(___).tz_convert(___)
print(rng_vn)""",
    hint="Sử dụng tz_localize('UTC') rồi tz_convert('Asia/Ho_Chi_Minh')",
    solution="""import pandas as pd
rng = pd.date_range('2023-01-01 12:00', periods=3)
rng_vn = rng.tz_localize('UTC').tz_convert('Asia/Ho_Chi_Minh')
print(rng_vn)""",
    assert_code="""assert rng_vn.tz.zone == 'Asia/Ho_Chi_Minh'"""
)


# =====================================================================
# TIER 4: BÀI TẬP THỰC CHIẾN
# =====================================================================
nb.tier_header(4, "Bài tập thực chiến")
nb.md("Tải dataset: [Bitcoin Historical Data trên Kaggle](https://www.kaggle.com/mczielinski/bitcoin-historical-data) (file `bitstampUSD_1-min_data_2012-01-01_to_2021-03-31.csv`) lưu vào thư mục `../datasets/kaggle/`.")

nb.exercise(
    number=1,
    name="Khám phá và chuẩn bị dữ liệu Bitcoin (⭐)",
    difficulty=1,
    dataset="Bitcoin Historical Data",
    requirements=[
        "Đọc file CSV. Lưu ý dữ liệu chứa cột Timestamp dạng Unix time (giây).",
        "Tạo cột 'Datetime' từ cột Timestamp bằng `pd.to_datetime(df['Timestamp'], unit='s')`.",
        "Thiết lập cột 'Datetime' làm index.",
        "Drop các dòng chứa NaN ở cột Close.",
        "Hiển thị 5 dòng dữ liệu đầu tiên và kiểu của Index."
    ],
    rubric=[
        "Chuyển đổi Unix timestamp đúng (2đ)",
        "Thiết lập Index thành công (1đ)",
        "Xử lý NaN hợp lý (2đ)"
    ]
)
nb.code("# Code của bạn ở đây\nimport pandas as pd\n# df = pd.read_csv('../datasets/kaggle/bitstampUSD_1-min_data_2012-01-01_to_2021-03-31.csv')")

nb.exercise(
    number=2,
    name="Phân tích Xu hướng dài hạn với Resampling (⭐⭐)",
    difficulty=2,
    dataset="Bitcoin Historical Data",
    requirements=[
        "Dữ liệu ban đầu đang ở tần suất từng phút (rất lớn).",
        "Hãy chuyển đổi (resample) dữ liệu về dạng hằng tháng ('M').",
        "Tính giá đóng cửa (Close) trung bình mỗi tháng.",
        "Tính tổng khối lượng giao dịch (Volume_(BTC)) mỗi tháng.",
        "Vẽ biểu đồ đường thể hiện giá đóng cửa trung bình theo tháng."
    ],
    rubric=[
        "Sử dụng đúng hàm resample('M') (2đ)",
        "Tính toán được mean() cho Close và sum() cho Volume (2đ)",
        "Vẽ biểu đồ thành công với trục X là thời gian (1đ)"
    ]
)
nb.code("# Code của bạn ở đây")

nb.exercise(
    number=3,
    name="Moving Windows và Tỷ suất sinh lời (⭐⭐⭐)",
    difficulty=3,
    dataset="Bitcoin Historical Data",
    requirements=[
        "Resample dữ liệu gốc về mức hàng ngày ('D'), dùng giá trị cuối cùng (last) làm giá đóng cửa của ngày.",
        "Tính đường trung bình động (Rolling Mean) 30 ngày và 90 ngày của giá đóng cửa.",
        "Tính phần trăm thay đổi hàng ngày (Daily Return) dùng `pct_change()`.",
        "Vẽ biểu đồ hiển thị giá đóng cửa hàng ngày cùng với đường MA30 và MA90."
    ],
    rubric=[
        "Resample về 'D' dùng .last() đúng (2đ)",
        "Tính toán rolling mean 30 và 90 ngày đúng (1đ)",
        "Tính daily return thành công (1đ)",
        "Vẽ biểu đồ minh họa rõ ràng 3 đường giá trị (1đ)"
    ]
)
nb.code("# Code của bạn ở đây")


# =====================================================================
# TIER 5: FLASHCARD & TỰ ĐÁNH GIÁ
# =====================================================================
nb.tier_header(5, "Flashcard & Tự đánh giá")

nb.flashcard(1, "Hàm nào của pandas dùng để chuyển một chuỗi văn bản (string) thành đối tượng ngày giờ?", "`pd.to_datetime()`")
nb.flashcard(2, "Khác biệt giữa `pd.date_range` và `pd.period_range` là gì?", "`date_range` tạo danh sách các thời điểm cụ thể (Timestamp), trong khi `period_range` tạo danh sách các khoảng thời gian (Period).")
nb.flashcard(3, "Resampling từ dữ liệu ngày thành dữ liệu tháng gọi là gì?", "Downsampling (giảm tần suất, gộp dữ liệu).")
nb.flashcard(4, "Để xử lý dữ liệu bị mất múi giờ, hàm nào dùng để gán múi giờ lần đầu tiên?", "`.tz_localize()`")
nb.flashcard(5, "Để tính đường trung bình trượt 50 ngày trong pandas, bạn dùng lệnh gì?", "`df.rolling(50).mean()`")
nb.flashcard(6, "Tần suất 'BM' trong `date_range` có ý nghĩa gì?", "Business Month End - Ngày làm việc cuối cùng của tháng.")
nb.flashcard(7, "Sự khác biệt giữa `shift()` và `shift(freq=...)`?", "`shift()` di chuyển giá trị (value) xuống các dòng theo index hiện tại. `shift(freq=...)` thay đổi giá trị index (dời nhãn thời gian đi), giữ nguyên dữ liệu.")
nb.flashcard(8, "Cách trích xuất dữ liệu của toàn bộ năm 2021 từ chuỗi thời gian `ts`?", "Cắt chuỗi bằng chỉ mục: `ts['2021']`")
nb.flashcard(9, "`NaT` trong pandas đại diện cho điều gì?", "Not a Time - Giá trị rỗng hoặc không hợp lệ cho dữ liệu ngày giờ.")
nb.flashcard(10, "Làm thế nào để lấy ngày trong tuần (thứ) từ một Timestamp?", "Dùng thuộc tính `.dayofweek` (0 là Thứ Hai, 6 là Chủ Nhật) hoặc `.day_name()`.")

nb.checklist("Tôi đã nắm vững", [
    "Phân biệt được Timestamp, Period, Timedelta.",
    "Tạo và chuyển đổi dạng văn bản sang thời gian với `pd.to_datetime`.",
    "Hiểu khái niệm DatetimeIndex và cách slicing dữ liệu thời gian.",
    "Thực hiện resample dữ liệu (upsampling, downsampling).",
    "Gán và chuyển đổi các múi giờ (time zone).",
    "Áp dụng các cửa sổ di động (rolling) để phân tích xu hướng."
])

nb.save(r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\ch11_active.ipynb")
print("Đã tạo thành công ch11_active.ipynb")
