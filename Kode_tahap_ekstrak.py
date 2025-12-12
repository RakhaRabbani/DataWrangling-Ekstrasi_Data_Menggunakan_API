import pandas as pd

# Membaca data penjualan dari file CSV
data = pd.read_csv('data_penjualan.csv')

# Menampilkan 5 data pertama
print(data.head())