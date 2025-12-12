import pandas as pd
from sqlalchemy import create_engine

# Contoh data hasil transformasi (dummy)
data = pd.DataFrame({
    'tanggal': ['2025-11-01', '2025-11-02', '2025-11-03'],
    'produk': ['Laptop', 'Mouse', 'Keyboard'],
    'harga': [8500000, 150000, 350000],
    'jumlah': [2, 5, 3]
})

# Membuat kolom total (hasil transformasi)
data['total'] = data['harga'] * data['jumlah']

# Konversi kolom tanggal ke format datetime
data['tanggal'] = pd.to_datetime(data['tanggal'])

print("Data yang akan dimuat ke database:")
print(data)

# Membuat koneksi ke database MySQL
# Format koneksi: mysql+pymysql://<user>:<password>@<host>/<nama_database>
engine = create_engine("mysql+pymysql://root:@localhost/db_datawarehouse")

# Proses Load: Memuat data ke tabel MySQL
# if_exists: 'replace' (hapus tabel lama, buat ulang) atau 'append' (tambahkan data)
data.to_sql('tabel_penjualan', con=engine, if_exists='replace', index=False)

print("Data berhasil dimuat ke tabel 'tabel_penjualan' di database 'db_datawarehouse'.")