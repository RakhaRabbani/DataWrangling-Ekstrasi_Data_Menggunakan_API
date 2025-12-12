import pandas as pd

# Contoh data (bisa juga dari file CSV)
data = pd.DataFrame({
    'tanggal': ['2025-11-01', '2025-11-02', '2025-11-03'],
    'produk': ['Laptop', 'Mouse', 'Keyboard'],
    'harga': [8500000, 150000, 350000],
    'jumlah': [2, 5, 3]
})

# Mengonversi kolom tanggal ke format datetime
data['tanggal'] = pd.to_datetime(data['tanggal'])

# Membuat kolom total sebagai hasil perkalian harga * jumlah
data['total'] = data['harga'] * data['jumlah']

# Menampilkan hasil akhir
print("Data Penjualan Setelah Diproses: \n")
print(data)

# (Opsional) Menyimpan ke file CSV baru
data.to_csv('data_penjualan_hasil.csv', index=False)
print("\nData berhasil disimpan ke 'data_penjualan_hasil.csv'")