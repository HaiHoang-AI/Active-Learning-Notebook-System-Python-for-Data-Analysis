import sys
sys.path.insert(0, r"c:\Users\ADMIN\Desktop\Python for DA\active_learning")
from notebook_helper import NotebookBuilder

nb = NotebookBuilder()

nb.md("""# 📚 Chương 12: Giới thiệu Thư viện Modeling trong Python

**Nguồn:** Python for Data Analysis, 3rd Edition — Wes McKinney  
**Thời gian ước tính:** 2 buổi × 60 phút

---

## 🎯 Mục tiêu học tập

Sau chương này, bạn sẽ:
- Hiểu cách kết nối dữ liệu từ `pandas` sang các thư viện mô hình hóa (modeling libraries).
- Biết cách sử dụng `patsy` để tạo ma trận thiết kế (design matrices) từ công thức (formulas).
- Làm quen với `statsmodels` cho các mô hình thống kê suy luận (inferential statistics).
- Làm quen với `scikit-learn` cho các tác vụ học máy (machine learning) cơ bản như hồi quy logistic và cross-validation.
- Hiểu được sự khác biệt về mục đích sử dụng giữa `statsmodels` và `scikit-learn`.
""")

# ==============================================================================
# TIER 1: LÝ THUYẾT
# ==============================================================================
nb.tier_header(1, "Lý thuyết cốt lõi")

nb.md("""### 1.1. Hệ sinh thái Modeling trong Python

Trong phân tích dữ liệu bằng Python, việc chuyển từ khâu làm sạch dữ liệu (data wrangling) sang mô hình hóa (modeling) là một bước chuyển đổi quan trọng. `pandas` thường là công cụ chính để chuẩn bị dữ liệu, trong khi các thư viện khác đảm nhận việc xây dựng mô hình.

| Thư viện | Mục đích chính | Phong cách API | Đối tượng sử dụng |
|:---|:---|:---|:---|
| **pandas** | Làm sạch, khám phá, biến đổi dữ liệu (ETL) | DataFrame, Series | Data Analyst, Data Scientist |
| **statsmodels** | Thống kê cổ điển, kiểm định giả thuyết, chuỗi thời gian | R-like formulas (patsy), mô tả chi tiết | Nhà thống kê, kinh tế lượng |
| **scikit-learn** | Machine Learning, dự đoán (predictive modeling) | `fit()`, `predict()`, pipeline | Kỹ sư Machine Learning, Data Scientist |

### 1.2. Giao tiếp giữa pandas và các thư viện khác

Hầu hết các thư viện modeling (như scikit-learn) không hiểu trực tiếp cấu trúc DataFrame của pandas (mặc dù dạo gần đây scikit-learn đã hỗ trợ tốt hơn). Chúng thường yêu cầu dữ liệu ở dạng mảng NumPy (NumPy arrays) nhiều chiều.
- **Biến đổi sang NumPy**: Sử dụng phương thức `.to_numpy()` trên DataFrame hoặc Series.
- **Biến phân loại (Categorical variables)**: Các mô hình toán học cần số, không cần chữ. Ta phải chuyển đổi biến phân loại thành các "biến giả" (dummy variables / one-hot encoding) sử dụng `pd.get_dummies()`.

### 1.3. Bảng thuật ngữ

- **Design Matrix (Ma trận thiết kế)**: Ma trận chứa các biến độc lập (features/predictors) được định dạng sẵn để đưa vào mô hình. Ký hiệu thường dùng là `X`.
- **Target Variable (Biến mục tiêu)**: Biến phụ thuộc cần dự đoán. Ký hiệu thường dùng là `y`.
- **Formula (Công thức)**: Cú pháp dạng chuỗi (vd: `y ~ x1 + x2`) để mô tả mối quan hệ giữa các biến, tương tự như ngôn ngữ R. Thư viện `patsy` xử lý việc này trong Python.
- **Cross-validation (Xác thực chéo)**: Kỹ thuật chia dữ liệu thành nhiều phần để huấn luyện và kiểm tra mô hình nhiều lần, giúp đánh giá độ chính xác thực tế một cách đáng tin cậy.
""")

# ==============================================================================
# TIER 2: CODE MINH HỌA
# ==============================================================================
nb.tier_header(2, "Code minh họa")

nb.md("""### 2.1. Giao tiếp giữa pandas và Model (to_numpy, get_dummies)
Cách đơn giản nhất để đưa dữ liệu từ pandas vào mô hình là chuyển DataFrame thành mảng NumPy.
""")

nb.code("""import pandas as pd
import numpy as np

# Tạo một DataFrame mẫu
data = pd.DataFrame({
    'x0': [1, 2, 3, 4, 5],
    'x1': [0.01, -0.01, 0.25, -4.1, 0.],
    'y': [-1.5, 0., 3.6, 1.3, -2.]
})

# CHÚ Ý: Chuyển đổi toàn bộ DataFrame thành mảng NumPy 2 chiều
# TẠI SAO: Scikit-learn tính toán dựa trên cấu trúc mảng của NumPy hiệu quả hơn
df_array = data.to_numpy()
print("Dạng NumPy:\\n", df_array)
print("Kiểu dữ liệu:", type(df_array))
""")

nb.md("""Khi làm việc với các cột có kiểu dữ liệu khác nhau (ví dụ: số và chuỗi), `to_numpy()` sẽ ép kiểu toàn bộ mảng về dạng `object` (kiểu dữ liệu chung nhất), điều này có thể gây khó khăn cho các mô hình toán học. Hãy chỉ chọn các cột dạng số trước khi chuyển đổi.""")

nb.code("""# Chỉ lấy các biến độc lập dạng số
model_cols = ['x0', 'x1']
X = data.loc[:, model_cols].to_numpy()
y = data['y'].to_numpy()

print("Ma trận đặc trưng X:\\n", X)
""")

nb.md("""Đối với biến phân loại (categorical), ta cần tạo **biến giả (dummy variables)** trước khi đưa vào mô hình.""")

nb.code("""# Thêm một cột categorical
data['category'] = pd.Categorical(['a', 'b', 'a', 'a', 'b'],
                                  categories=['a', 'b'])

# TẠI SAO: Đổi cột category thành 2 cột: category_a và category_b (0 hoặc 1)
# Vì mô hình tuyến tính cần các giá trị số để nhân với trọng số
dummies = pd.get_dummies(data.category, prefix='category', dtype=float)
print("Các biến giả:\\n", dummies)

# Kết hợp lại với dữ liệu gốc (bỏ cột category ban đầu)
data_with_dummies = data.drop('category', axis=1).join(dummies)
print("\\nDữ liệu sẵn sàng cho mô hình:\\n", data_with_dummies)
""")

nb.md("""### 2.2. Khởi tạo mô hình bằng Patsy (Formulas)
Patsy là thư viện giúp tạo ma trận `X` và `y` bằng công thức dạng chuỗi. Rất hữu ích khi kết hợp với `statsmodels`.
""")

nb.code("""import patsy

# Cú pháp 'y ~ x0 + x1' có nghĩa là: Dự đoán y dựa trên sự kết hợp tuyến tính của x0 và x1
# Patsy tự động tách ra biến mục tiêu y và ma trận thiết kế X
y_patsy, X_patsy = patsy.dmatrices('y ~ x0 + x1', data)

print("Biến y:\\n", np.asarray(y_patsy))
print("\\nMa trận X (tự động thêm cột Intercept = 1):\\n", np.asarray(X_patsy))
""")

nb.md("""Patsy có thể tự động biến đổi (transform) dữ liệu ngay trong công thức, hoặc tự động nhận diện biến phân loại (dùng `C()`).""")

nb.code("""# Thêm cột key có chữ cái
data['key1'] = ['a', 'a', 'b', 'b', 'a']
data['v2'] = [1, 2, 3, 4, 5]

# TẠI SAO: Không cần tự gọi pd.get_dummies()
# Patsy nhận ra key1 là biến phân loại (vì dạng chuỗi) và tự tạo dummy variable
y_cat, X_cat = patsy.dmatrices('v2 ~ key1 + 0', data) # +0 để bỏ cột Intercept
print("X với biến phân loại:\\n", np.asarray(X_cat))
print("Tên cột:\\n", X_cat.design_info.column_names)
""")

nb.md("""### 2.3. Giới thiệu statsmodels
`statsmodels` tập trung vào phân tích thống kê truyền thống, kiểm định giả thuyết và khám phá dữ liệu. Output của nó rất chi tiết, giống hệt phần mềm R hoặc Stata.
""")

nb.code("""import statsmodels.api as sm
import statsmodels.formula.api as smf

# Xây dựng mô hình OLS (Hồi quy tuyến tính bình phương tối thiểu)
# Sử dụng API dựa trên mảng numpy
X_model = sm.add_constant(X) # Phải tự thêm hằng số (intercept) vào
model = sm.OLS(y, X_model)
results = model.fit()

# TẠI SAO: statsmodels mạnh ở khả năng giải thích (interpretability)
# results.summary() cung cấp bảng báo cáo thống kê cực kỳ chi tiết
print(results.summary())
""")

nb.code("""# Cách 2: Sử dụng Formula API của statsmodels (tích hợp sẵn Patsy)
# Cách này code gọn hơn, giống R hơn
results_formula = smf.ols('y ~ x0 + x1', data=data).fit()
print("Hệ số hồi quy:\\n", results_formula.params)
""")

nb.md("""### 2.4. Giới thiệu scikit-learn
`scikit-learn` là thư viện phổ biến nhất cho Machine Learning thông thường. Nó có API đồng nhất và đơn giản: `fit` để huấn luyện, và `predict` để dự đoán.
Dưới đây, ta dùng bộ dữ liệu Titanic thu gọn.
""")

nb.code("""# Giả lập nhanh bộ dữ liệu Titanic train/test
titanic_train = pd.DataFrame({
    'Survived': [0, 1, 1, 0, 0, 1],
    'Pclass': [3, 1, 3, 1, 3, 2],
    'Sex': ['male', 'female', 'female', 'male', 'male', 'female'],
    'Age': [22, 38, 26, 35, np.nan, 28]
})

# 1. Điền giá trị thiếu (Imputation)
impute_value = titanic_train['Age'].median()
titanic_train['Age'] = titanic_train['Age'].fillna(impute_value)

# 2. Tạo biến giả (dummy) cho giới tính
titanic_train['IsFemale'] = (titanic_train['Sex'] == 'female').astype(int)

# 3. Chuẩn bị X và y
predictors = ['Pclass', 'IsFemale', 'Age']
X_train = titanic_train[predictors].to_numpy()
y_train = titanic_train['Survived'].to_numpy()

from sklearn.linear_model import LogisticRegression

# 4. Khởi tạo và huấn luyện mô hình
# TẠI SAO: scikit-learn theo chuẩn chung: Khởi tạo Object -> Gọi fit(X, y) -> Gọi predict(X_new)
model = LogisticRegression(solver='lbfgs')
model.fit(X_train, y_train)

# 5. Dự đoán trên tập dữ liệu mới (để đơn giản ta lấy lại chính X_train làm ví dụ)
y_predict = model.predict(X_train)
print("Dự đoán:", y_predict)
print("Thực tế :", y_train)
""")

nb.md("""Một ưu điểm lớn của scikit-learn là các công cụ đánh giá mô hình, ví dụ như **Cross Validation (Xác thực chéo)**.""")

nb.code("""from sklearn.model_selection import cross_val_score

# TẠI SAO: cross_val_score tự động chia dữ liệu thành k phần (cv=3), 
# luân phiên dùng 1 phần để test và k-1 phần để train. 
# Giúp ta có cái nhìn khách quan hơn về độ chính xác của mô hình.
scores = cross_val_score(model, X_train, y_train, cv=3)

print("Độ chính xác từng fold:", scores)
print("Độ chính xác trung bình:", scores.mean())
""")

# ==============================================================================
# TIER 3: THÍ NGHIỆM
# ==============================================================================
nb.tier_header(3, "Thí nghiệm tương tác")

nb.experiment(
    name="Thí nghiệm 1: Biến đổi Data sang NumPy",
    task_desc="Cho DataFrame `df_exp`. Hãy trích xuất cột `feature_1` và `feature_2` thành ma trận numpy `X_exp`.",
    code_template="""df_exp = pd.DataFrame({'feature_1': [10, 20], 'feature_2': [30, 40], 'target': [1, 0]})
# TODO: Hoàn thành
X_exp = ___""",
    hint="Dùng .loc[:, danh_sách_cột] và gọi .to_numpy()",
    solution="""X_exp = df_exp.loc[:, ['feature_1', 'feature_2']].to_numpy()""",
    assert_code="""assert X_exp.shape == (2, 2)
assert type(X_exp).__name__ == 'ndarray'
print("Chính xác!")"""
)

nb.experiment(
    name="Thí nghiệm 2: Categorical to Dummies",
    task_desc="Dùng pandas để biến cột `color` thành các biến giả với tiền tố (prefix) là 'color'. Gán kết quả vào `dummies_exp`.",
    code_template="""df_color = pd.DataFrame({'id': [1, 2, 3], 'color': ['red', 'blue', 'red']})
# TODO: Hoàn thành
dummies_exp = pd.___""",
    hint="Dùng hàm pd.get_dummies()",
    solution="""dummies_exp = pd.get_dummies(df_color['color'], prefix='color')""",
    assert_code="""assert 'color_red' in dummies_exp.columns
assert 'color_blue' in dummies_exp.columns
print("Chính xác!")"""
)

nb.experiment(
    name="Thí nghiệm 3: Dùng Patsy Formula",
    task_desc="Dùng `patsy.dmatrices` để tạo `y` (từ cột `revenue`) và `X` (từ cột `ads` và `price`). Nhớ loại bỏ cột Intercept bằng `+ 0` hoặc `- 1`.",
    code_template="""import patsy
df_sales = pd.DataFrame({'revenue': [100, 150], 'ads': [10, 20], 'price': [5, 4]})
# TODO: Điền chuỗi công thức thích hợp
y, X = patsy.dmatrices('___', df_sales)""",
    hint="Công thức có dạng 'revenue ~ ads + price + 0'",
    solution="""y, X = patsy.dmatrices('revenue ~ ads + price + 0', df_sales)""",
    assert_code="""assert X.shape == (2, 2)
assert 'Intercept' not in X.design_info.column_names
print("Chính xác!")"""
)

nb.experiment(
    name="Thí nghiệm 4: Sử dụng statsmodels Formula",
    task_desc="Xây dựng mô hình OLS bằng `smf.ols` dựa trên công thức dự đoán `score` dựa vào `hours`. Đừng quên gọi `.fit()`.",
    code_template="""df_study = pd.DataFrame({'score': [5, 7, 8, 9], 'hours': [2, 4, 5, 6]})
import statsmodels.formula.api as smf
# TODO: Khởi tạo và huấn luyện mô hình
res = smf.ols('___', data=___).___""",
    hint="Công thức 'score ~ hours', gọi phương thức fit()",
    solution="""res = smf.ols('score ~ hours', data=df_study).fit()""",
    assert_code="""assert hasattr(res, 'params')
assert 'hours' in res.params.index
print("Chính xác!")"""
)

nb.experiment(
    name="Thí nghiệm 5: Scikit-learn cơ bản",
    task_desc="Sử dụng mô hình LogisticRegression của scikit-learn để fit dữ liệu X, y đã cho. Sau đó dự đoán trên chính X và lưu vào biến `y_pred`.",
    code_template="""from sklearn.linear_model import LogisticRegression
X_demo = np.array([[1], [2], [8], [9]])
y_demo = np.array([0, 0, 1, 1])

# TODO: Khởi tạo mô hình
model_lr = ___
# TODO: Huấn luyện
model_lr.___
# TODO: Dự đoán
y_pred = ___""",
    hint="LogisticRegression(), dùng .fit(X, y) và .predict(X)",
    solution="""model_lr = LogisticRegression()
model_lr.fit(X_demo, y_demo)
y_pred = model_lr.predict(X_demo)""",
    assert_code="""assert len(y_pred) == 4
assert (y_pred == [0, 0, 1, 1]).all()
print("Chính xác!")"""
)

# ==============================================================================
# TIER 4: BÀI TẬP THỰC CHIẾN
# ==============================================================================
nb.tier_header(4, "Bài tập thực chiến")

nb.md("""### 🚀 Bài tập: Dự đoán Bệnh Tim (Heart Disease)

**Dataset tham khảo:** [Kaggle Heart Disease Dataset](https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset)
*Lưu ý: Nếu không có file csv, bạn có thể tạo một dataframe giả lập nhanh hoặc sử dụng dataset có sẵn trong scikit-learn (`from sklearn.datasets import load_breast_cancer`). Trong bài tập này, ta giả định bạn đang làm việc với một tập dữ liệu bệnh tim gồm các biến như `age`, `chol` (cholesterol), `sex` (giới tính, 0/1) và biến mục tiêu `target` (có bệnh tim hay không).*
""")

nb.exercise(
    number=1,
    name="Chuẩn bị dữ liệu (Data Preparation)",
    difficulty=1,
    dataset="Heart Disease",
    requirements=[
        "Tạo một DataFrame mock-up 5 dòng (nếu không có file thật) có các cột: `age`, `chol`, `sex`, `cp` (chest pain type, dạng chuỗi 'A', 'B', 'C'), và `target` (0 hoặc 1).",
        "Sử dụng `pd.get_dummies` để biến đổi cột `cp` thành biến giả.",
        "Lưu kết quả thành ma trận đặc trưng NumPy `X` và mảng mục tiêu `y`."
    ],
    rubric=[
        "Tạo được dataframe hợp lệ hoặc load được file (2đ)",
        "Biến đổi biến phân loại `cp` thành công không lỗi (4đ)",
        "Tách riêng X và y dạng NumPy thành công (4đ)"
    ]
)
nb.code("# Viết code của bạn ở đây")

nb.exercise(
    number=2,
    name="Phân tích thống kê bằng statsmodels",
    difficulty=2,
    dataset="Heart Disease",
    requirements=[
        "Từ dữ liệu của bài 1, chuyển đổi lại thành DataFrame để dùng statsmodels formula.",
        "Sử dụng `smf.ols` hoặc `smf.logit` (Logistic Regression trong sm) để xây dựng mô hình dự đoán `target` dựa trên `age` và `chol`.",
        "In ra bảng tóm tắt (`summary()`) của mô hình."
    ],
    rubric=[
        "Import đúng thư viện smf (2đ)",
        "Viết đúng formula 'target ~ age + chol' (4đ)",
        "In ra bảng kết quả summary và có giải thích ngắn (4đ)"
    ]
)
nb.code("# Viết code của bạn ở đây")

nb.exercise(
    number=3,
    name="Dự đoán bằng scikit-learn",
    difficulty=3,
    dataset="Heart Disease",
    requirements=[
        "Sử dụng mảng `X` và `y` từ Bài 1.",
        "Khởi tạo mô hình `LogisticRegression` từ `sklearn.linear_model`.",
        "Sử dụng `cross_val_score` với tham số `cv=3` để đánh giá độ chính xác (accuracy).",
        "In ra trung bình các điểm số (mean score)."
    ],
    rubric=[
        "Import thư viện chuẩn xác (2đ)",
        "Khởi tạo đúng mô hình hồi quy logistic (3đ)",
        "Sử dụng được hàm cross_val_score chạy thành công (3đ)",
        "In ra độ chính xác trung bình (2đ)"
    ]
)
nb.code("# Viết code của bạn ở đây")


# ==============================================================================
# TIER 5: ÔN TẬP & ĐÁNH GIÁ (FLASHCARDS)
# ==============================================================================
nb.tier_header(5, "Ôn tập & Đánh giá (Flashcards)")

nb.flashcard(1, 
    "Sự khác biệt chính về triết lý giữa statsmodels và scikit-learn là gì?",
    "`statsmodels` tập trung vào phân tích thống kê truyền thống, kiểm định giả thuyết và giải thích mô hình (thông qua bảng summary). `scikit-learn` tập trung vào khả năng dự đoán của machine learning, cung cấp API đồng nhất cho fit/predict.")

nb.flashcard(2,
    "Lệnh `df.to_numpy()` có tác dụng gì khi chuẩn bị dữ liệu cho modeling?",
    "Nó chuyển đổi toàn bộ DataFrame thành một mảng ndarray 2 chiều của NumPy. Hầu hết các thư viện modeling xử lý trên mảng NumPy nhanh và hiệu quả hơn so với DataFrame.")

nb.flashcard(3,
    "Dummy variable (biến giả) là gì? Hàm pandas nào được dùng để tạo biến giả?",
    "Biến giả là cách chuyển đổi biến phân loại dạng chữ/nhóm (categorical) thành các cột chỉ chứa số 0 và 1, giúp mô hình toán học có thể tính toán được. Hàm `pd.get_dummies()` đảm nhận việc này.")

nb.flashcard(4,
    "Thư viện Patsy dùng để làm gì trong hệ sinh thái này?",
    "Patsy giúp mô tả và xây dựng các ma trận thiết kế (design matrices X và y) từ các công thức dạng chuỗi (formulas, ví dụ: 'y ~ x1 + x2'), tương tự như trong ngôn ngữ R.")

nb.flashcard(5,
    "Trong công thức patsy, `+ 0` (ví dụ: 'y ~ x1 + x2 + 0') có ý nghĩa gì?",
    "Nó chỉ định mô hình KHÔNG thêm cột hằng số (Intercept/bias - toàn số 1) vào ma trận X.")

nb.flashcard(6,
    "Tại sao lại cần Cross-Validation (Xác thực chéo)?",
    "Để đánh giá khả năng tổng quát hóa (generalization) của mô hình. Thay vì chỉ đánh giá trên 1 tập test cố định, nó chia dữ liệu thành k phần, lặp lại việc huấn luyện và kiểm tra k lần, cho ra điểm số trung bình đáng tin cậy hơn.")

nb.flashcard(7,
    "Cú pháp cơ bản của hầu hết các mô hình trong scikit-learn gồm các bước nào?",
    "1. Khởi tạo (vd: `model = LogisticRegression()`) \\n2. Huấn luyện (vd: `model.fit(X_train, y_train)`) \\n3. Dự đoán (vd: `predictions = model.predict(X_test)`)")

nb.flashcard(8,
    "Nếu DataFrame có các cột dạng chuỗi xen lẫn dạng số, khi gọi `to_numpy()` thì mảng sinh ra có dtype là gì?",
    "Nó sẽ có dtype chung nhất là `object`. Điều này thường gây lỗi trong scikit-learn. Cần lọc các cột số hoặc biến đổi các cột chuỗi trước khi dùng to_numpy.")

nb.flashcard(9,
    "Làm sao để xem bảng tóm tắt thông số thống kê chi tiết của một mô hình trong statsmodels?",
    "Gọi phương thức `.summary()` trên kết quả sau khi `fit()`. Ví dụ: `results = model.fit()`; `print(results.summary())`.")

nb.flashcard(10,
    "Trong API formula của statsmodels, ví dụ: `smf.ols('y ~ x', data=df)`, biến `df` là kiểu dữ liệu gì?",
    "Là một DataFrame của pandas. API này tích hợp sẵn patsy để tự động lấy các cột 'y' và 'x' từ DataFrame mà không cần ta tách thủ công ra mảng NumPy.")

nb.checklist("Tôi đã nắm vững", [
    "Sự khác biệt giữa pandas, statsmodels và scikit-learn",
    "Cách chuyển DataFrame thành mảng NumPy",
    "Cách tạo Dummy variables với pd.get_dummies()",
    "Sử dụng Patsy formulas để tạo ma trận X, y",
    "Xây dựng và in báo cáo thống kê bằng statsmodels (OLS)",
    "Xây dựng mô hình Logistic Regression bằng scikit-learn",
    "Sử dụng hàm cross_val_score để đánh giá mô hình"
])

nb.save(r"c:\Users\ADMIN\Desktop\Python for DA\active_learning\ch12_active.ipynb")
nb.summary()
