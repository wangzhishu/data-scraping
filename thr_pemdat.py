""""
#2. penanganan data duplikat
#a
import pandas as pd

df = pd.read_csv("D:/Folder Izzah/PENS/pemdat/data_transaksi_dummy.csv")

# hapus duplikat, simpan yang pertama
df_clean = df.drop_duplicates(keep='first')

print(df_clean)

#b
# Template script untuk mengidentifikasi outlier menggunakan Mahalanobis Distance dengan ,→ scipy

import pandas as pd
import numpy as np
from scipy.stats import chi2

# Misalkan df adalah dataframe Anda dan 'columns' adalah list kolom yang dianalisis
def mahalanobis_distance(df, columns):
x = df[columns].values
mean = np.mean(x, axis=0)
cov = np.cov(x, rowvar=False)
inv_cov = np.linalg.inv(cov)
md = []
for row in x:
d = row - mean
md.append(np.sqrt(np.dot(np.dot(d, inv_cov), d.T)))
return md

columns = ['column1', 'column2']
df['mahalanobis_distance'] = mahalanobis_distance(df, columns)
threshold = chi2.ppf((1-0.01), df=len(columns))
outliers = df[df['mahalanobis_distance'] > np.sqrt(threshold)]

print(f"Jumlah outlier: {outliers.shape[0]}")
print(outliers)

"""

#1. Penanganan data hilang
#a
import pandas as pd
from sklearn.impute import KNNImputer

# 1. Membaca data dummy yang baru dibuat
df = pd.read_csv('dummy_data_knn.csv')

# 2. Inisialisasi KNNImputer (gunakan n_neighbors=2 untuk dataset kecil ini)
imputer = KNNImputer(n_neighbors=2)

# 3. Mengisi nilai yang hilang (Imputasi)
df_imputed = pd.DataFrame(imputer.fit_transform(df), columns=df.columns)

# 4. Menampilkan hasil
print("--- Data Sebelum Imputasi ---")
print(df)
print("\n--- Data Sesudah Imputasi KNN ---")
print(df_imputed)

