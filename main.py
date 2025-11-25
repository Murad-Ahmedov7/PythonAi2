import numpy as np
import pandas as pd

# Matrix əməliyyatları (ikiölçülü array) aparmaq istəyirsən,
#
# Element-wise riyazi əməliyyatları rahat etmək istəyirsən,
#
# Daha sürətli və səliqəli kod yazmaq istəyirsən,
#
# onda NumPy array (np.array) istifadə etmək vacibdir.
#
# Məsələn:


# NumPy istifadə edəndə ikiölçülü array matris kimi işləyir və element-wise əməliyyatlar çox rahat olur:
#
# import numpy as np
#
# matrix = np.array([
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ])
#
# print(matrix * 2)  # Hər elementi 2 ilə vurur



df=pd.DataFrame({
   "City":["Baku","Ganja","Sumqayit"],
   "Population":[2300000,330000,340000],
})


# print(df)
# print(df.head(2))
# print(df.tail(1))
# print(df.sample())


# print(df.info())
# print(df.describe())
# df["Population"]=df["Population"].astype("int64")
# df["Density_guess"]=df["Population"]/100
# print(df)


data={
   "Area_m2":[50,60,80,100,120,200],
   "Rooms":[1,2,2,3,3,5],
   "District":["Yasamal","Nizami","Nizami","Sebayil","Nerimanov","Sebayil"],
   "Price_AZN":[60000,75000,95000,120000,150000,500000]
}


# houses=pd.DataFrame(data)
#print(houses)
# print(houses[['Area_m2','Price_AZN']])
# print(houses[houses['Rooms']>=3])
# print(houses.sort_values(by="Price_AZN",ascending=False))
# print(houses["District"].value_counts())


# prices=np.array([60000,75000,95000,120000,150000,500000])
# print("Mean : ",np.mean(prices)) #ortalama tapir
# print("Median : ",np.median(prices)) # azdan choxa siralayir ve ortadaki element tapir
#
# from statistics import mode,variance
#
# print("Mode : ",mode(houses["Rooms"])) # en chox olan elementi tapir
# print("Variance : ",variance(houses["Price_AZN"]))
# print("STD : ",np.std(houses["Price_AZN"]))




a=np.random.randint(1,10,size=[3,4])
# print(a)
print("----------")
# print(a.shape) matrix-in olcusune gosterir.
# print(a.T) matrixi tersine cevirir.
# print(a[0,1])
# print(a[:,2])
# print(a[1:3,1:3])


# b=np.array([1,2,3,4])
# print(b+5)
# print(b*5)
# print(b**2)


# normal=np.random.normal(0,5,20)
# uniform=np.random.uniform(0,10,20)
# print(normal)
# print(uniform)


# 1️⃣ np.random.normal(0,5,20)
#
# np.random.normal(mean, std, size) funksiyası normal paylanmış (Gauss dağılımı) təsadüfi ədədlər yaradır.
#
# Parametrlər:
#
# 0 → orta qiymət (mean)
#
# 5 → standart sapma (standard deviation)
#
# 20 → neçə ədəd yaratmaq istədiyin (size)
#
# Nəticə: 20 ədəd təsadüfi ədədlər, əsasən 0 ətrafında, çox vaxt -15 ilə 15 arasında olacaq (çox uzaq dəyərlər nadirdir).
#
# Məsələn:
#
# [ 3.1, -2.7, 0.5, 7.8, ... ]
#
# 2️⃣ np.random.uniform(0,10,20)
#
# np.random.uniform(low, high, size) funksiyası bərabər paylanmış (uniform) təsadüfi ədədlər yaradır.
#
# Parametrlər:
#
# 0 → minimum dəyər
#
# 10 → maksimum dəyər
#
# 20 → neçə ədəd yaratmaq istədiyin
#
# Nəticə: 20 ədəd təsadüfi ədəd, hər birinin 0 ilə 10 arasında ehtimalı bərabərdir.
#
# Məsələn:
#
# [1.2, 9.8, 4.5, 0.3, ... ]
# #
# | Xüsusiyyət     | Normal (Gaussian)                      | Uniform (Bərabər)               |
# | -------------- | -------------------------------------- | ------------------------------- |
# | Forma          | Zəng (bell-shaped)                     | Düzbucaqlı (flat)               |
# | Orta dəyər     | Ədədlərin çoxu ortada                  | Ehtimal hər yerdə eynidir       |
# | Kənar dəyərlər | Nadirdir                               | Eyni ehtimalla ola bilər        |
# | İstifadəsi     | Statistik analiz, real həyat modelləri | Sadə təsadüfi seçim, simulasiya |
# | Misal          | Nümunələr: boy, ağırlıq, səhvlər       | Nümunələr: rulet, random seçim  |

import pandas as pd
# s=pd.Series([5,10,15,20],index=['A','B','C','D'])
# print(s)
# print(s.mean(),s.median())


# houses=pd.read_excel("houses_day1.xlsx")
# print(houses)
# print(houses.head(5))
# print(houses.shape)
# print(houses.columns)


# houses["Price_per_m2"]=houses["Price_AZN"].astype(float)/houses["Area_m2"]
# houses.to_excel("houses_day1.xlsx",index=False)


# houses['Price_AZN'].fillna(houses['Price_AZN'].median(),inplace=True) #fill not available
# houses.to_excel("houses_day1.xlsx",index=False)


# print("Mean : ",houses['Price_AZN'].mean())
# print("Median : ",houses['Price_AZN'].median())
# print("Mode : ",houses["Rooms"].mode()[0])


# print(houses[["Area_m2","Price_AZN"]].cov())

# Bu iki sətir Python-da pandas kitabxanası ilə DataFrame-də statistik əlaqəni öyrənmək üçün istifadə olunur. Gəlin addım-addım izah edim:
#
# 1️⃣ cov() — Kovariasiya
# houses[["Area_m2","Price_AZN"]].cov()
#
#
# cov() funksiyası iki dəyişənin kovariasiyasını hesablayır.
#
# Kovariasiya göstərir ki, iki dəyişən birlikdə necə hərəkət edir:
#
# Müsbət dəyər → bir dəyişən artanda digəri də artır.
#
# Mənfi dəyər → bir dəyişən artanda digəri azalır.
#
# Dəyərin ölçüsü dəyişənlərin ölçülərinə bağlıdır, yəni müqayisə etmək çətindir.
#
# Nümunə çıxış:
#
# 	Area_m2	Price_AZN
# Area_m2	25.0	1200.0
# Price_AZN	1200.0	80000.0
#
# Burada 1200.0 Area və Price arasındakı kovariasiyadır.


# | Xüsusiyyət        | `cov()` (Covariance)                                       | `corr()` (Correlation)                                                 |
# | ----------------- | ---------------------------------------------------------- | ---------------------------------------------------------------------- |
# | Nə ölçür          | İki dəyişənin birlikdə necə dəyişdiyini                    | İki dəyişənin xətti əlaqəsinin gücünü və istiqamətini                  |
# | Dəyər aralığı     | -∞ … +∞ (heç bir standart ölçü yoxdur)                     | -1 … +1 (standart ölçüdə)                                              |
# | Müsbət/ mənfi     | Müsbət → birlikdə artır, Mənfi → bir artanda digəri azalır | Müsbət → birlikdə artır, Mənfi → bir artanda digəri azalır             |
# | Ölçülərə bağlılıq | Bəli, dəyişənlərin vahidinə bağlıdır                       | Xeyr, vahiddən asılı deyil                                             |
# | İzahat            | Sadəcə birlikdə necə hərəkət etdiklərini göstərir          | Hərəkətin gücünü və istiqamətini göstərir, müqayisə etmək daha asandır |




# print(houses[["Area_m2","Price_AZN"]].corr())




# print(houses[["Area_m2","Price_AZN","Rooms"]].corr())


# # import matplotlib.pyplot as plt
# # plt.hist(houses['Price_AZN'],bins=20)
# # plt.title("Price Distribution")
# # plt.xlabel("Price")
# # plt.ylabel("Count")
# # plt.show()
# #
# #
# # import seaborn as sns
# # import matplotlib.pyplot as plt
# # sns.heatmap(houses.corr(numeric_only=True),annot=True,cmap="coolwarm")
# # plt.title("Correlation Heatmap")
# # plt.show()
# #
# #
# #
# #
# # by_district=houses.groupby("District")['Price_AZN'].mean().sort_values(ascending=False)
# # print(by_district)
# #
# #
# # q1=houses['Price_AZN'].quantile(0.25)
# # q3=houses['Price_AZN'].quantile(0.75)
# #
# # iqr=q3-q1
# # lower,upper=q1-1.5*iqr,q3+1.5*iqr
# # iqr_outliers=houses[(houses['Price_AZN']<lower) | (houses['Price_AZN']>upper)]
# # print(iqr_outliers[['District','Area_m2','Price_AZN']])
# #
# #
# # import seaborn as sns
# # import matplotlib.pyplot as plt
# #
# #
# # sns.lmplot(data=houses,x="Area_m2",y="Price_AZN",line_kws={"color":"red"})
# # plt.title("Area and Price trend line")
# # plt.show()
#
#
#
#
#
# 1️⃣ Qiymətlərin paylanması (Histogram)
# import matplotlib.pyplot as plt
# plt.hist(houses['Price_AZN'], bins=20)
# plt.title("Price Distribution")
# plt.xlabel("Price")
# plt.ylabel("Count")
# plt.show()
#
#
# plt.hist() → verilən sütunun paylanmasını (histogram) göstərir.
#
# houses['Price_AZN'] → qiymət sütunu (AZN ilə).
#
# bins=20 → qiymətləri 20 intervala bölür.
#
# plt.title, plt.xlabel, plt.ylabel → qrafikə başlıq və ox adları əlavə edir.
#
# plt.show() → qrafiki ekranda göstərir.
#
# Nəticə: Qiymətlərin neçə dəfə təkrarlanmasını vizual görəcəksən.
#
# 2️⃣ Korrelyasiya istilik xəritəsi (Heatmap)
# import seaborn as sns
# import matplotlib.pyplot as plt
# sns.heatmap(houses.corr(numeric_only=True), annot=True, cmap="coolwarm")
# plt.title("Correlation Heatmap")
# plt.show()
#
#
# houses.corr(numeric_only=True) → bütün ədədi sütunlar arasındakı korrelyasiyanı hesablayır.
#
# sns.heatmap(..., annot=True) → nəticələri rəngli cədvəl (heatmap) şəklində göstərir və rəqəmləri annotasiya edir.
#
# cmap="coolwarm" → rəng sxemi (mavi-qırmızı) istifadə olunur.
#
# Nəticə: Hansı dəyişənlərin bir-biri ilə güclü əlaqəsi olduğunu vizual olaraq görəcəksən.
#
# 3️⃣ Rayon üzrə orta qiymətlər
# by_district = houses.groupby("District")['Price_AZN'].mean().sort_values(ascending=False)
# print(by_district)
#
#
# groupby("District") → məlumatları rayonlara görə qruplaşdırır.
#
# ['Price_AZN'].mean() → hər rayondakı orta qiyməti hesablayır.
#
# sort_values(ascending=False) → nəticəni böyükdən kiçiyə sıralayır.
#
# Nəticə: Hansı rayonlarda evlərin daha bahalı olduğunu görə bilərsən.
#
# 4️⃣ Outlier-lərin tapılması (IQR metodu)
# q1 = houses['Price_AZN'].quantile(0.25)
# q3 = houses['Price_AZN'].quantile(0.75)
# iqr = q3 - q1
# lower, upper = q1 - 1.5*iqr, q3 + 1.5*iqr
# iqr_outliers = houses[(houses['Price_AZN'] < lower) | (houses['Price_AZN'] > upper)]
# print(iqr_outliers[['District','Area_m2','Price_AZN']])
#
#
# quantile(0.25) və quantile(0.75) → qiymətlərin 1-ci və 3-cü kvartillərini tapır.
#
# iqr = q3 - q1 → kvartillər arasındakı fərq (Interquartile Range).
#
# lower, upper → normal qiymətlərin aşağı və yuxarı sərhədi.
#
# iqr_outliers → sərhəd xaricində olan outlier qiymətləri seçir.
#
# Nəticə: Hansı evlərin qiymətinin digərlərindən kənarda olduğunu görə bilərsən.
#
# 5️⃣ Area və Price əlaqəsi (Trend line ilə scatter plot)
# import seaborn as sns
# import matplotlib.pyplot as plt
#
# sns.lmplot(data=houses, x="Area_m2", y="Price_AZN", line_kws={"color":"red"})
# plt.title("Area and Price trend line")
# plt.show()
#
#
# sns.lmplot() → scatter plot + xətti trend (linear regression) göstərir.
#
# x="Area_m2", y="Price_AZN" → horizontal oxda sahə, vertikal oxda qiymət.
#
# line_kws={"color":"red"} → trend xəttinin rəngini qırmızı edir.
#
# Nəticə: Ev sahəsi ilə qiymət arasındakı əlaqəni vizual və trend xətti ilə görəcəksən.



#Lesson 2 Qaydalariin qisa sekilde yaz.


students = pd.read_excel('students_performance.xlsx')

# 1️⃣ Sürətli baxış:
# head(5), tail(5) və sample(3) ilə datasetə bax.
#  Sual: Tələbələrin hansı qeydləri maraqlı görünür (çox yüksək / çox aşağı GPA və ya fərqli department)?

# print(students.head(5))
# print(students.tail(5))
# print(students.sample((3)))

#
# 2️⃣ Struktur yoxlaması:
# info() nəticəsinə bax və hansı sütunlarda boş dəyər varsa qeyd et.
#  Hər sütunun dtype-ını yaz.
#  Sual: hansı sütunlar ədədi, hansılar kateqorikdir

# print(students.info())


#
# 3️⃣ Statistik icmal:
# describe() nəticəsinə bax, GPA və MathScore üçün mean, median, std müqayisə et.
#  Yekun: GPA paylanması simmetrikdirmi?

# print(students.describe())
#
# 4️⃣ Tip düzəlişi:
# Əgər HasScholarship və AttendanceRate sütunları “object” kimi oxunubsa,
#  onları uyğun tiplərə çevir (bool, float).
#  Sual: Niyə tip uyğunluğu statistik analizdə vacibdir?

# students['HasScholarship'] = students['HasScholarship'].astype(bool)
# students['AttendanceRate']=students['AttendanceRate']
#
# print(students['HasScholarship'])


# 5️⃣ Boş dəyərləri analiz et:
# isnull().sum() ilə yoxla.
#  Boş dəyərlər varsa — GPA üçün median, Department üçün ən çox rast gəlinəni ilə doldur.
#  Sual: niyə median mean-dən daha sabit seçimdir?

# print("Boş dəyərlərin sayı:")
# print(students.isnull().sum())
#
# students['GPA'] = students['GPA'].fillna(students['GPA'].median())
#
# students['Department'] = students['Department'].fillna(students['Department'].mode()[0])
#
# print("\nDoldurulduqdan sonra boş dəyərlərin sayı:")
# print(students.isnull().sum())


#
# 6️⃣ Departament üzrə tələbə sayı:
# Department.value_counts() çıxar.
#  Sual: hansı fakültə daha çox tələbəyə malikdir və bu balanssızlıq nəyə səbəb ola bilər?

# print("\nDepartament üzrə tələbə sayı:")
# print(students['Department'].value_counts())
#
# 7️⃣ Mean vs Median (MathScore):
# MathScore üçün mean və median müqayisə et.
#  Sual: fərq varsa, outlier təsirindən qaynaqlanırmı?
# mean_math = students['MathScore'].mean()
# median_math = students['MathScore'].median()
#
# print(f"\nMathScore mean: {mean_math:.2f}")
# print(f"MathScore median: {median_math:.2f}")
# #
# 8️⃣ Scholarship təsiri:
# Təqaüd alan və almayan tələbələrin orta GPA-sını müqayisə et.
#  Sual: Təqaüdün tədris nəticəsinə real təsiri varmı?
# gpa_scholar = students.groupby('HasScholarship')['GPA'].mean()
# print("\nTəqaüdə görə GPA ortalaması:")
# print(gpa_scholar)

#
# 9️⃣ Korelyasiya:
# GPA, MathScore, ReadingScore, WritingScore, AttendanceRate arasında korelyasiya matrisini çıxar.
#  Sual: hansılar bir-biri ilə daha güclü əlaqədədir?

corr = students[['GPA','MathScore','ReadingScore','WritingScore','AttendanceRate']].corr()
print("\nKorelyasiya matris:")
print(corr)

#
# 🔟 Outlier (IQR metodu):
# MathScore üçün Q1, Q3, IQR hesabla.
#  Ən aşağı və ən yüksək outlier-ləri tap.
#  Sual: bu dəyərlər hansı tələbələrdədir və niyə fərqlənirlər?


# Q1 = students['MathScore'].quantile(0.25)
# Q3 = students['MathScore'].quantile(0.75)
# IQR = Q3 - Q1
#
# lower_bound = Q1 - 1.5 * IQR
# upper_bound = Q3 + 1.5 * IQR
#
# outliers_iqr = students[(students['MathScore'] < lower_bound) | (students['MathScore'] > upper_bound)]
# print("\nIQR outlier-lər:")
# print(outliers_iqr[['StudentID', 'MathScore']])
#
# 1️⃣1️⃣ Outlier (Z-score metodu):
# MathScore və GPA üçün z-score hesabla.
#  |z| > 3 dəyərləri tap.
#  Sual: IQR və Z-score fərqli nəticə verir? Niyə?


# from scipy import stats
#
# students['z_math'] = stats.zscore(students['MathScore'])
# students['z_gpa'] = stats.zscore(students['GPA'])
#
# outliers_z = students[(abs(students['z_math']) > 3) | (abs(students['z_gpa']) > 3)]
# print("\nZ-score outlier-lər:")
# print(outliers_z[['StudentID','GPA','MathScore','z_math','z_gpa']])



#
# 1️⃣2️⃣ Departament üzrə GPA müqayisəsi:
# groupby("Department")["GPA"].agg(["mean","median","count"]) çıxar.
#  Sual: Hər fakültənin GPA səviyyəsi bir-birindən fərqlidirmi?
# dept_gpa = students.groupby('Department')['GPA'].agg(['mean','median','count'])
# print("\nDepartament üzrə GPA müqayisəsi:")
# print(dept_gpa)

# 1️⃣3️⃣ Gender fərqləri:
# Gender üzrə GPA və MathScore medianlarını müqayisə et.
#  Sual: fərq böyükdürmü? Əgər varsa, səbəb nə ola bilər?

# gender_stats = students.groupby('Gender')[['GPA','MathScore']].median()
# print("\nGender üzrə GPA və MathScore medianları:")
# print(gender_stats)
#
# 1️⃣4️⃣ Vizual analiz:--------------------------------------------
# Histogram: GPA və MathScore üçün paylanma
#
#
# Boxplot: fakültələr üzrə GPA
#
#
# Scatterplot: AttendanceRate vs GPA (rəngləndirmə HasScholarship-a görə)
#  Sual: hansı vizualizasiyadan ən çox nəticə çıxarmaq olur?
#
#
#
# 1️⃣5️⃣ Mini nəticə hesabatı:
# Aşağıdakıları yaz:
# Dataset ölçüsü və struktur xülasəsi
#
#
# Əsas statistik müşahidələr (mean, median, std)
#
#
# Outlier-lər və onların təsiri
#
#
# Korelyasiya və paylanma nəticəsi
#
#
# “Nəticə”: hansı amillər tələbənin performansını ən çox təsir edir?
print("\n--- Mini Hesabat ---")

# Dataset ölçüsü və struktur
# print(f"Dataset ölçüsü: {students.shape}")
# print("\nÜmumi təsvir:")
# print(students.describe())
#
# # Əsas müşahidələr
# print("\nƏsas statistik müşahidələr:")
# print("Mean GPA:", students['GPA'].mean())
# print("Median GPA:", students['GPA'].median())
#
# # Korelyasiya nəticələri
# print("\nKorelyasiya:")
#
# corr = students[['GPA','MathScore','ReadingScore','WritingScore','AttendanceRate']].corr()
#
# # Sonra çap et
# print(corr)






