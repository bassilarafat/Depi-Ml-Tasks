import pandas as pd  
مكتبة للتعامل مع البيانات في شكل جداول (Tables) مثل ملفات Excel أو CSV.

تستخدم في
قراءة البيانات
تعديل البيانات
حذف أو إضافة أعمدة
تصفية البيانات
حفظ البيانات
print(df.head())    head() displays the first 5 rows of the DataFrame by default.
----------------------------------------------------
import numpy as np
مكتبة للحسابات الرياضية والمصفوفات Arrays.\
np.mean(arr)
arr = np.array([1,2,3])
---------------------------------------------------
from sklearn.model_selection import train_test_split
تقسيم البيانات إلى

Training Data
Testing Data

حتى نختبر النموذج على بيانات لم يرها من قبل.
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,    Allocates exactly 20% of the original data rows to the testing
    random_state=42     : Acts as a pseudo-random seed to guarantee the exact same data 
    Reproducibility
    أي عدد صحيح ثابت يعمل.
    لكن 42 مشهور كمثال في البرمجة، وليس لأنه أفضل علميًا.
    لا تحسّن الموديل تلقائيًا، لكنها تجعل النتائج ثابتة وقابلة لإعادة التجربة.

    هو فقط يجعل نفس الركاب يدخلون التدريب والاختبار في كل تشغيل. تغيير الرقم يعطي تقسيمًا آخر ثابتً

    فقد تتغير مجموعة الاختبار في كل تشغيل، وبالتالي قد تتغير الـAccuracy.
    
    split every time you run the code
)

------------------------------------------------------
StandardScaler
from sklearn.preprocessing import StandardScaler
توحيد مقياس جميع الـ Features. == Feature Scaling 
مثلاً لدينا

Age	Salary
20	3000
25	7000

لاحظ

Age

من 20 إلى 25

بينما

Salary

من 3000 إلى 7000

الخوارزمية ستعتقد أن Salary أهم بكثير.

الحل

نجعل كل الأعمدة في نفس المقياس.
scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)

X_test = scaler.transform(X_test)
بعد التحويل تصبح البيانات تقريبًا بمتوسط (Mean) = 0 وانحراف معياري (Standard Deviation) = 1.
standarization 
----------------------------------------------------
LabelEncoder
from sklearn.preprocessing import LabelEncoder
تحويل النصوص إلى أرقام.
Male   → 1

Female → 0

encoder = LabelEncoder()

df["Gender"] = encoder.fit_transform(df["Gender"])
Male         1
Female       0
Male         1  
-----------------------------------
KMeans
from sklearn.cluster import KMeans
خوارزمية للتجميع (Clustering).

وهي من أشهر خوارزميات

Unsupervised Learning
تقوم بتقسيم البيانات إلى مجموعات بدون معرفة الإجابة الصحيحة.

kmeans = KMeans(n_clusters=3)

kmeans.fit(X)
-----------------------------------
accuracy_score
نسبة التوقعات الصحيحة من إجمالي التوقعات.
Accuracy=TP+TN ✅ / (FP+FN+TP+TN) All​

----------------------------------------------
precision_score
عندما يقول النموذج إن العينة إيجابية، كم مرة كان ذلك صحيحًا؟
Precision= TP ➕ + (FP+TP)​ ALl ➕
------------------------------------------------
recall_score
كم حالة إيجابية حقيقية استطاع النموذج اكتشافها؟
Recall=TP ➕ + (FN+TP)​ 
---------------------------------------------

f1_score  
يجمع بين

Precision
Recall

في رقم واحد.
F1= 2*Precision * Recall / Precision+Recall
-----------------------------------------------
silhouette_score
تستخدم مع Clustering (مثل K-Means) لتقييم جودة التجميع.
تعتمد على فكرتين:

تماسك المجموعة (Cohesion): هل النقاط داخل نفس المجموعة قريبة من بعضها؟
انفصال المجموعات (Separation): هل المجموعات بعيدة عن بعضها؟

القيمة تكون بين -1 و 1:

قريبة من 1: المجموعات واضحة ومنفصلة جيدًا (ممتاز).
قريبة من 0: المجموعات متداخلة.
أقل من 0: كثير من النقاط قد تكون في المجموعة الخطأ.

score = silhouette_score(X, labels)
print(score)  ->  0.82  =>  يدل على أن التجميع جيد جدًا.

| المكتبة            | الوظيفة                                        |
| ------------------ | ---------------------------------------------- |
| `pandas`           | قراءة ومعالجة البيانات في جداول                |
| `numpy`            | العمليات الرياضية والمصفوفات                   |
| `train_test_split` | تقسيم البيانات إلى تدريب واختبار               |
| `StandardScaler`   | توحيد مقياس البيانات (Feature Scaling)         |
| `LabelEncoder`     | تحويل القيم النصية إلى أرقام                   |
| `KMeans`           | تجميع البيانات إلى مجموعات (Clustering)        |
| `accuracy_score`   | حساب نسبة التوقعات الصحيحة                     |
| `precision_score`  | قياس دقة التوقعات الإيجابية                    |
| `recall_score`     | قياس قدرة النموذج على اكتشاف الحالات الإيجابية |
| `f1_score`         | مقياس يجمع بين Precision وRecall               |
| `confusion_matrix` | عرض تفاصيل نتائج التصنيف (TP, TN, FP, FN)      |
| `silhouette_score` | تقييم جودة التجميع في خوارزميات الـ Clustering |

df DataFrame  -=-> which is Pandas' table structure
CSV (Comma-Separated Values) file.

Why do we use head()?

When working with datasets, you usually want to:

* Check that the file loaded correctly.
* See the column names.
* Understand what the data looks like.
* Detect obvious problems (missing values, incorrect columns, etc.).
------------------------------------------------
Exploratory Data Analysis (EDA)
df.shape   --> number of rows and columns (features)in the dataset. (891, 12)

------------------------------------------------
df.info()   --> It gives a summary of the dataset.
Num of rows,Num of columns
Data type of each column
Missing values

=====================================================
3. Descriptive Statistics
It calculates statistical information for numerical columns.
count
Number of available values.

Example:
Age = 714
Only 714 passengers have an age recorded.

mean
Average value

std

Standard deviation.

Measures how spread out the values are.

Small → values are close together.
Large → values are more spread out.

min
Smallest value.

25%
First Quartile (Q1).
25% of passengers are younger than this age.

50%
**Median**.
Half of passengers are younger, and half are older.

| Code                    | Purpose                                              |
| ----------------------- | ---------------------------------------------------- |
| `df.shape`              | Returns the number of rows and columns.              |
| `df.info()`             | Shows data types, non-null counts, and memory usage. |
| `df.describe()`         | Displays summary statistics for numerical columns.   |
| `df.isnull().sum()`     | Counts missing values in each column.                |
| `df.duplicated().sum()` | Counts duplicate rows in the dataset.                |

كيف يفيدك في Machine Learning؟

قبل بناء أي نموذج، تسأل نفسك:

هل توجد Missing Values؟ → انظر إلى count.
هل توجد Outliers؟ → قارن بين max و75%.
هل البيانات متشتتة أم متقاربة؟ → انظر إلى std.
هل متوسط البيانات منطقي؟ → انظر إلى mean.
هل ستحتاج إلى Feature Scaling؟ إذا كانت بعض الأعمدة لها نطاقات مختلفة جدًا (مثل Age وFare)، فقد تحتاج إلى StandardScaler.

لذلك، يعد describe() من أول الأوامر التي يشغلها أي مهندس بيانات أو مهندس تعلم آلي لأنه يمنحه فهمًا سريعًا لطبيعة البيانات ويساعده على اتخاذ قرارات المعالجة المناسبة قبل تدريب النموذج.