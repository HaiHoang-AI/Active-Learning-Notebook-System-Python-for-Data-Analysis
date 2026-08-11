import sys
sys.path.insert(0, r"c:\Users\ADMIN\Desktop\Python for DA\active_learning")
from notebook_helper import NotebookBuilder

nb = NotebookBuilder()

nb.md("""# 📚 Chương 6: Đọc, Lưu trữ và Định dạng Dữ liệu

**Nguồn:** Python for Data Analysis, 3rd Edition — Wes McKinney  
**Thời gian ước tính:** 2 buổi × 60 phút

---

## 🎯 Mục tiêu học tập

Sau chương này, bạn sẽ:
- Hiểu được các định dạng dữ liệu phổ biến (CSV, JSON, XML, Parquet).
- Biết cách đọc dữ liệu vào DataFrame và xử lý các vấn đề thường gặp (thiếu dữ liệu, không có header, custom delimiter).
- Có thể lưu trữ dữ liệu từ DataFrame ra các định dạng tương ứng.
- Có thể tương tác với Web APIs và Cơ sở dữ liệu (SQLite).
""")

nb.tier_header(1, "1. Đọc và Ghi Dữ liệu Văn bản (Text Data)")
nb.md("""
Pandas cung cấp một tập hợp các hàm để đọc dữ liệu dạng bảng (tabular data) vào các đối tượng DataFrame. Hàm phổ biến nhất là `read_csv`.

### Các hàm đọc dữ liệu chính
- `read_csv`: Đọc dữ liệu từ file phân cách bằng dấu phẩy (CSV).
- `read_table`: Đọc dữ liệu phân cách bằng tab (`\\t`) hoặc custom delimiter.
- `read_clipboard`: Đọc dữ liệu từ clipboard (rất tiện khi copy bảng từ web).

### Xử lý các tình huống thực tế
- **Không có header**: Dùng `header=None` hoặc truyền tên cột qua tham số `names`.
- **Cột làm index**: Dùng tham số `index_col`.
- **Bỏ qua dòng**: Dùng `skiprows`.
- **Dữ liệu khuyết thiếu (Missing data)**: Pandas tự động nhận diện các giá trị như `NA`, `NULL`. Ta có thể tuỳ chỉnh bằng `na_values`.
""")

nb.code("""
import pandas as pd
import numpy as np

# Đọc file CSV cơ bản
df = pd.read_csv("../pydata-book-3rd-edition/examples/ex1.csv")
df
""")

nb.md("""
Đôi khi file không có dòng header. Ta có thể chỉ định `header=None` hoặc tự đặt tên cột.
""")
nb.code("""
# Tự đặt tên cột khi file không có header
names = ["a", "b", "c", "d", "message"]
# Chỉ định cột 'message' làm index của DataFrame
df2 = pd.read_csv("../pydata-book-3rd-edition/examples/ex2.csv", names=names, index_col="message")
df2
""")

nb.md("""
**Ghi dữ liệu ra file**  
Dùng method `to_csv()` của DataFrame để xuất dữ liệu ra file CSV.
""")
nb.code("""
# Ghi dữ liệu ra file CSV, sử dụng ký tự phân cách là dấu '|'
df.to_csv("out.csv", sep="|")

# Đọc lại để kiểm tra
pd.read_csv("out.csv", sep="|")
""")

nb.tier_header(1, "2. Định dạng JSON, XML và HTML")
nb.md("""
### JSON (JavaScript Object Notation)
JSON là định dạng phổ biến để truyền dữ liệu qua HTTP. Nó rất giống cấu trúc dictionary và list của Python.
- Dùng `json.loads()` và `json.dumps()` trong thư viện `json` để parse/tạo JSON.
- Pandas có `pd.read_json()` để đọc tự động JSON array thành DataFrame.

### HTML và XML
- `pd.read_html()`: Tìm và parse tất cả các thẻ `<table>` trong file HTML thành danh sách các DataFrame.
- `pd.read_xml()`: Đọc dữ liệu từ file XML.
""")

nb.code("""
# Đọc dữ liệu JSON
df_json = pd.read_json("../pydata-book-3rd-edition/examples/example.json")
df_json
""")

nb.code("""
# Đọc các bảng từ file HTML
# Trả về list các DataFrames
tables = pd.read_html("../pydata-book-3rd-edition/examples/fdic_failed_bank_list.html")
# Lấy DataFrame đầu tiên
failures = tables[0]
failures.head()
""")


nb.tier_header(1, "3. Định dạng Nhị phân (Binary Formats)")
nb.md("""
Để lưu trữ dữ liệu lớn hiệu quả hơn text (CSV), ta dùng các định dạng nhị phân:
- **Pickle**: Định dạng mặc định của Python, serialize đối tượng Python ra file. (Lưu ý: Không an toàn nếu đọc file pickle từ nguồn không tin cậy). Dùng `to_pickle()` và `pd.read_pickle()`.
- **Parquet**: Định dạng cột (columnar) rất phổ biến trong Big Data (Hadoop, Spark). Hỗ trợ nén tốt. Dùng `to_parquet()` và `pd.read_parquet()`.
- **HDF5**: Phù hợp cho dữ liệu khoa học siêu lớn, hỗ trợ truy cập ngẫu nhiên.
- **Excel**: Phổ biến trong văn phòng. Dùng `pd.read_excel()` và `to_excel()`.
""")

nb.code("""
# Ghi và đọc dữ liệu bằng Pickle
df.to_pickle("frame_pickle")
df_pickle = pd.read_pickle("frame_pickle")
df_pickle
""")

nb.code("""
# Làm việc với file Excel
# Cần cài đặt openpyxl: pip install openpyxl
xlsx = pd.ExcelFile("../pydata-book-3rd-edition/examples/ex1.xlsx")
# Đọc sheet cụ thể
df_excel = pd.read_excel(xlsx, sheet_name="Sheet1")
df_excel
""")

nb.tier_header(1, "4. Tương tác với Web APIs và Cơ sở dữ liệu")
nb.md("""
### Web APIs
Rất nhiều trang web cung cấp dữ liệu qua public APIs (thường trả về JSON).
Ta dùng thư viện `requests` để gửi HTTP GET request.

### Cơ sở dữ liệu (Databases)
Phân tích dữ liệu thường cần lấy dữ liệu từ SQL databases (PostgreSQL, MySQL, SQLite).
Pandas cung cấp `pd.read_sql()` để truy vấn trực tiếp từ connection của SQLAlchemy hoặc sqlite3.
""")

nb.code("""
import requests

# Lấy dữ liệu 30 issues mới nhất từ repo pandas trên GitHub
url = "https://api.github.com/repos/pandas-dev/pandas/issues"
resp = requests.get(url)
data = resp.json()

# Lấy các trường cần thiết tạo DataFrame
issues = pd.DataFrame(data, columns=["number", "title", "labels", "state"])
issues.head(3)
""")

nb.code("""
import sqlite3

# Tạo CSDL SQLite trên RAM và một bảng test
query = '''
CREATE TABLE test (
    a VARCHAR(20), 
    b VARCHAR(20),
    c REAL,        
    d INTEGER
);
'''
con = sqlite3.connect(":memory:")
con.execute(query)
con.commit()

# Thêm dữ liệu
data = [("Atlanta", "Georgia", 1.25, 6),
        ("Tallahassee", "Florida", 2.6, 3),
        ("Sacramento", "California", 1.7, 5)]
stmt = "INSERT INTO test VALUES(?, ?, ?, ?)"
con.executemany(stmt, data)
con.commit()

# Đọc từ SQL vào Pandas DataFrame
df_sql = pd.read_sql("SELECT * FROM test", con)
df_sql
""")


nb.tier_header(3, "Thực hành & Thử nghiệm")
nb.experiment(
    name="1. Tùy chỉnh tham số read_csv",
    task_desc="Đọc file CSV nhưng bỏ qua 2 dòng đầu tiên và chỉ định cột đầu làm index.",
    code_template='''# TODO: Sử dụng skiprows và index_col
# Giả sử file có tại "../pydata-book-3rd-edition/examples/ex4.csv"
df_test = pd.read_csv("___", skiprows=___, index_col=___)
df_test''',
    hint="Dùng skiprows=2 hoặc skiprows=[0, 1] nếu muốn bỏ dòng. Cột đầu tiên là index_col=0.",
    solution='''df_test = pd.read_csv("../pydata-book-3rd-edition/examples/ex4.csv", skiprows=2, index_col=0)
df_test''',
    assert_code='assert df_test is not None, "Chưa hoàn thành!"'
)

nb.experiment(
    name="2. Xử lý giá trị NA tùy chỉnh",
    task_desc="Đọc file CSV và coi các chuỗi 'foo' và 'NA' trong tất cả các cột là missing value.",
    code_template='''# TODO: Khai báo tham số na_values
df_na = pd.read_csv("../pydata-book-3rd-edition/examples/ex5.csv", na_values=___)
df_na''',
    hint="Truyền một list các chuỗi vào na_values.",
    solution='''df_na = pd.read_csv("../pydata-book-3rd-edition/examples/ex5.csv", na_values=["foo", "NA"])
df_na''',
    assert_code='assert "foo" not in df_na.values, "Kiểm tra lại na_values"'
)

nb.experiment(
    name="3. Đọc dữ liệu theo từng phần (Chunking)",
    task_desc="Mở file ex6.csv và duyệt qua theo từng chunk (mỗi chunk 1000 dòng). Tính tổng số dòng.",
    code_template='''chunker = pd.read_csv("../pydata-book-3rd-edition/examples/ex6.csv", chunksize=___)
total_rows = 0
for chunk in chunker:
    total_rows += ___
total_rows''',
    hint="chunksize=1000, và độ dài của mỗi chunk là len(chunk)",
    solution='''chunker = pd.read_csv("../pydata-book-3rd-edition/examples/ex6.csv", chunksize=1000)
total_rows = 0
for chunk in chunker:
    total_rows += len(chunk)
print("Tổng số dòng:", total_rows)''',
    assert_code='assert total_rows == 10000, "Tổng số dòng không đúng"'
)

nb.experiment(
    name="4. Parse ngày tháng (Datetime parsing)",
    task_desc="Khi đọc CSV, ta muốn pandas tự động parse một cột thành datetime. Sử dụng tham số parse_dates.",
    code_template='''# Đọc file csv_mindex.csv và parse cột 'key1' thành datetime (giả sử key1 là ngày tháng, dù thực tế nó chỉ là 'one', 'two')
# Trong thực tế, dùng parse_dates=['tên_cột']
df_date = pd.read_csv("../pydata-book-3rd-edition/examples/csv_mindex.csv", parse_dates=___)
df_date.info()''',
    hint="parse_dates=['key1']",
    solution='''df_date = pd.read_csv("../pydata-book-3rd-edition/examples/csv_mindex.csv", parse_dates=['key1'])
df_date.info()''',
    assert_code='assert df_date is not None, "Chưa hoàn thành"'
)

nb.experiment(
    name="5. Trích xuất dữ liệu từ JSON lồng nhau",
    task_desc="Dùng list comprehension để lấy ra thuộc tính 'name' từ list các JSON objects.",
    code_template='''import json
data = '[{"name": "Alice", "age": 25}, {"name": "Bob", "age": 30}]'
parsed_data = json.loads(data)
# TODO: Trích xuất danh sách tên
names = [___ for obj in parsed_data]
names''',
    hint="obj['name']",
    solution='''import json
data = '[{"name": "Alice", "age": 25}, {"name": "Bob", "age": 30}]'
parsed_data = json.loads(data)
names = [obj['name'] for obj in parsed_data]
names''',
    assert_code='assert names == ["Alice", "Bob"], "Sai kết quả"'
)

nb.tier_header(4, "Bài tập thực chiến")
nb.exercise(
    number=1,
    name="Đọc và làm sạch dữ liệu cơ bản",
    difficulty=1,
    dataset="Fun Beginner-Friendly Datasets",
    requirements=[
        "Tải một dataset CSV đơn giản từ Kaggle (ví dụ: danh sách sách, phim).",
        "Đọc file bằng pd.read_csv.",
        "Hiển thị 5 dòng đầu và info của bảng.",
        "Xác định và xử lý các giá trị khuyết thiếu (nếu có)."
    ],
    rubric=[
        "Đọc thành công CSV (3đ)",
        "Dùng info() và head() (3đ)",
        "Phát hiện và fill/drop NA (4đ)"
    ]
)
nb.code("# Code bài tập 1 của bạn ở đây")

nb.exercise(
    number=2,
    name="Làm việc với file Excel",
    difficulty=2,
    dataset="Bất kỳ file Excel nào có nhiều sheet",
    requirements=[
        "Sử dụng pd.ExcelFile để load một file Excel.",
        "Lấy danh sách các sheet trong file (dùng thuộc tính sheet_names).",
        "Đọc một sheet cụ thể vào DataFrame.",
        "Ghi DataFrame đó ra định dạng Parquet."
    ],
    rubric=[
        "Đọc được file Excel và liệt kê sheet_names (4đ)",
        "Load sheet vào DataFrame (3đ)",
        "Ghi ra file Parquet thành công (3đ)"
    ]
)
nb.code("# Code bài tập 2 của bạn ở đây")

nb.exercise(
    number=3,
    name="Tổng hợp dữ liệu từ Web API và SQL",
    difficulty=3,
    dataset="Public API (VD: JSONPlaceholder hoặc GitHub API)",
    requirements=[
        "Dùng requests để lấy dữ liệu JSON từ một API công khai.",
        "Chuyển đổi dữ liệu JSON đó thành pandas DataFrame.",
        "Tạo một in-memory SQLite database và lưu DataFrame vào một bảng bằng to_sql().",
        "Viết câu lệnh SQL lấy ra 5 dòng dữ liệu đầu tiên từ bảng đó thông qua pd.read_sql()."
    ],
    rubric=[
        "Gọi API và tạo DataFrame thành công (3đ)",
        "Lưu DataFrame vào SQLite (4đ)",
        "Truy vấn SQL và trả về kết quả đúng (3đ)"
    ]
)
nb.code("# Code bài tập 3 của bạn ở đây")

nb.tier_header(5, "Flashcards & Tổng kết")

nb.flashcard(1, "Hàm nào trong pandas dùng để đọc file dữ liệu phân cách bằng dấu phẩy?", "pd.read_csv()")
nb.flashcard(2, "Tham số nào trong read_csv dùng để chỉ định cột làm chỉ mục (index)?", "index_col")
nb.flashcard(3, "Làm thế nào để bỏ qua 3 dòng đầu tiên khi đọc file bằng read_csv?", "Sử dụng tham số skiprows=3 hoặc skiprows=[0,1,2]")
nb.flashcard(4, "Định dạng dữ liệu nào tương tự như cấu trúc dictionary trong Python, thường dùng trong Web APIs?", "JSON (JavaScript Object Notation)")
nb.flashcard(5, "Hàm pandas nào tự động tìm và parse các thẻ <table> trong file HTML?", "pd.read_html()")
nb.flashcard(6, "Định dạng lưu trữ nhị phân nào tối ưu cho Big Data (dạng cột) mà pandas hỗ trợ?", "Parquet")
nb.flashcard(7, "Để ghi một DataFrame ra file CSV, ta dùng phương thức nào?", "df.to_csv()")
nb.flashcard(8, "Tham số nào trong to_csv() dùng để thay đổi ký tự phân cách (ví dụ từ dấu phẩy sang dấu chấm phẩy)?", "sep (ví dụ: sep=';')")
nb.flashcard(9, "Làm thế nào để đọc dữ liệu từng phần (chunk) đối với file quá lớn?", "Sử dụng tham số chunksize trong read_csv()")
nb.flashcard(10, "Làm sao để lưu một DataFrame vào database SQL?", "Sử dụng phương thức df.to_sql()")


nb.checklist("Tôi đã nắm được", [
    "Các hàm đọc dữ liệu phổ biến: read_csv, read_json, read_excel",
    "Cách xử lý thiếu dữ liệu và bỏ qua dòng khi load data",
    "Sự khác biệt và cách sử dụng các định dạng nhị phân (Pickle, Parquet)",
    "Cách lấy dữ liệu từ Web API và chuyển vào DataFrame",
    "Cách đọc/ghi dữ liệu với cơ sở dữ liệu SQL thông qua SQLite"
])

nb.save(r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\ch06_active.ipynb")
nb.summary()
