<div align="center">
  <h1>Pipeline ETL Penjualan, Web Scraping & API Sederhana dengan Python</h1>
</div>
<div align="center">

  <h3><i>Transform Data, Unlock Insights, Drive Innovation</i></h3>
  <img src="https://img.shields.io/github/last-commit/RakhaRabbani/DataWrangling-AGREGASI_DAN_TRANSFORMASI_STRUKTURAL?style=flat-square&color=blue" alt="Last Commit">
  <img src="https://img.shields.io/github/languages/top/RakhaRabbani/DataWrangling-AGREGASI_DAN_TRANSFORMASI_STRUKTURAL?style=flat-square&color=blue" alt="Top Language">
  <img src="https://img.shields.io/github/languages/count/RakhaRabbani/DataWrangling-AGREGASI_DAN_TRANSFORMASI_STRUKTURAL?style=flat-square&color=blue" alt="Language Count">
  <br><br>
  <h3><i>Built with the tools and technologies:</i></h3>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">

</div>

Repository ini berisi :

- **ETL (Extract – Transform – Load)** data penjualan ke database MySQL  
- **Web scraping** dari situs publik dan menyimpan hasilnya ke file  
- **REST API sederhana** menggunakan Flask  

## Instalasi

### Versi Python

Direkomendasikan:

- **Python 3.9+**  

### Library yang Digunakan

- `pandas` – manipulasi data (ETL)
- `SQLAlchemy` – koneksi ke database (MySQL)
- `pymysql` – driver MySQL
- `requests` – HTTP request untuk web scraping
- `beautifulsoup4` – parsing HTML
- `flask` – membuat REST API sederhana

Install semua dependensi:

```bash
pip install pandas sqlalchemy pymysql requests beautifulsoup4 flask
```

Atau dengan `conda`:

```bash
conda install pandas sqlalchemy pymysql requests beautifulsoup4 flask
```

---


## Gambaran Besar

Secara garis besar, isi repo ini terbagi menjadi tiga bagian utama:

1. **ETL Penjualan (CSV → transform → MySQL)**  
   - `Kode_tahap_ekstrak.py`  
   - `Kode_tahap_transform.py`  
   - `Kode_tahap_load.py`  

2. **Web Scraping (HTML → teks)**  
   - `Web_Scraping_Dengan_Python.py`  
   - output: `hasil_scraping.txt`  

3. **REST API Sederhana (Flask)**  
   - `Membuat_API_Serdehana_Menggunakan_Flask.py`  

Bagian berikut menjelaskan tiap skrip lebih detail.

---

## Penjelasan Setiap Skrip

### `Kode_tahap_ekstrak.py` – Tahap **Extract**

**Tujuan:**  
Membaca data penjualan dari file CSV sebagai tahap **E (Extract)** pada proses ETL.

**Isi utama skrip:**

- Mengimpor `pandas`
- Membaca data dari `data_penjualan.csv`:

  ```python
  import pandas as pd

  # Membaca data penjualan dari file CSV
  data = pd.read_csv('data_penjualan.csv')

  # Menampilkan 5 data pertama
  print(data.head())
  ```fileciteturn1file1  

**Hasil**
![Kode tahap ekstrak](Hasil/Kode_tahap_ekstrak.png)

**Konsep yang dipelajari:**

- Membaca data dari CSV dengan `pandas`
- Melihat sampel data dengan `.head()`

---

### `Kode_tahap_transform.py` – Tahap **Transform**

**Tujuan:**  
Mendemonstrasikan proses **Transform** (T) dalam ETL, yaitu mengolah data mentah menjadi data yang sudah dibersihkan/ditambah informasi.

**Isi utama skrip:**

- Membuat contoh `DataFrame` penjualan dengan kolom:

  - `tanggal`
  - `produk`
  - `harga`
  - `jumlah`

- Mengonversi kolom `tanggal` ke tipe `datetime`:

  ```python
  data['tanggal'] = pd.to_datetime(data['tanggal'])
  ```

- Membuat kolom baru `total` sebagai hasil `harga * jumlah`:

  ```python
  data['total'] = data['harga'] * data['jumlah']
  ```

- Menampilkan hasil akhir dan menyimpan ke file baru:

  ```python
  print("Data Penjualan Setelah Diproses: \n")
  print(data)

  data.to_csv('data_penjualan_hasil.csv', index=False)
  print("\nData berhasil disimpan ke 'data_penjualan_hasil.csv'")
  ```fileciteturn1file3  

**Hasil**
![Kode hasil transform](Hasil/Kode_tahap_transform.png)

**Konsep yang dipelajari:**

- Menambah kolom baru hasil perhitungan
- Konversi tanggal menjadi `datetime`
- Menyimpan hasil transformasi ke CSV baru

---

### `Kode_tahap_load.py` – Tahap **Load**

**Tujuan:**  
Mengilustrasikan tahap **Load (L)**, yaitu memuat data hasil transformasi ke dalam database MySQL.

**Isi utama skrip:**

- Membuat `DataFrame` dummy yang mirip hasil transformasi:

  ```python
  data = pd.DataFrame({
      'tanggal': ['2025-11-01', '2025-11-02', '2025-11-03'],
      'produk': ['Laptop', 'Mouse', 'Keyboard'],
      'harga': [8500000, 150000, 350000],
      'jumlah': [2, 5, 3]
  })

  # Tambahkan kolom total & ubah tanggal
  data['total'] = data['harga'] * data['jumlah']
  data['tanggal'] = pd.to_datetime(data['tanggal'])
  ```

- Membuat koneksi ke database MySQL menggunakan SQLAlchemy:

  ```python
  from sqlalchemy import create_engine

  engine = create_engine("mysql+pymysql://root:@localhost/db_datawarehouse")
  ```

  > Format koneksi umum:  
  > `mysql+pymysql://<user>:<password>@<host>/<nama_database>`

- Menyimpan `DataFrame` ke tabel MySQL:

  ```python
  data.to_sql('tabel_penjualan', con=engine, if_exists='replace', index=False)
  print("Data berhasil dimuat ke tabel 'tabel_penjualan' di database 'db_datawarehouse'.")
  ```fileciteturn1file2  


**Hasil**
![Kode hasil load](Hasil/Kode_tahap_load.png)


**Konsep yang dipelajari:**

- Membuat koneksi ke MySQL dengan `SQLAlchemy`
- Menggunakan `to_sql` untuk load data dari `pandas` ke tabel database
- Parameter `if_exists` (`replace` vs `append`)

**Persiapan sebelum menjalankan:**

1. Pastikan MySQL sudah terinstal & berjalan.
2. Buat database:

   ```sql
   CREATE DATABASE db_datawarehouse;
   ```

3. Sesuaikan:
   - `user` (mis. `root`)
   - `password` (jika ada)
   - `host` (default `localhost`)
   - nama database (di sini: `db_datawarehouse`)

---

### `Web_Scraping_Dengan_Python.py` – Web Scraping

**Tujuan:**  
Menunjukkan cara mengambil data dari web (HTML) dan menyimpannya ke file teks.

**Isi utama skrip:**

- Menggunakan `requests` untuk mengambil konten HTML dari:

  ```python
  url = 'https://quotes.toscrape.com/'
  response = requests.get(url)
  print("Status:", response.status_code)  # 200 = berhasil
  ```

- Parsing HTML dengan `BeautifulSoup`:

  ```python
  from bs4 import BeautifulSoup

  soup = BeautifulSoup(response.text, 'html.parser')
  ```

- Mengambil elemen kutipan dan penulis:

  ```python
  quotes = soup.find_all('span', class_='text')
  authors = soup.find_all('small', class_='author')
  ```

- Mencetak hasil ke terminal dan menyimpan ke `hasil_scraping.txt`:

  ```python
  with open('hasil_scraping.txt', 'w', encoding='utf-8') as f:
      for i in range(len(quotes)):
          f.write(f"{i+1}. {quotes[i].text} - {authors[i].text}\n")
  ```fileciteturn1file5  

**Hasil**
![Web_Scraping_Dengan_Python](Hasil/Web_Scraping_Dengan_Python)

**Konsep yang dipelajari:**

- HTTP GET request dengan `requests`
- Parsing HTML dengan `BeautifulSoup`
- Mencari elemen tertentu dengan `.find_all`
- Menyimpan hasil ke file teks

---

### `Membuat_API_Serdehana_Menggunakan_Flask.py` – REST API Sederhana

**Tujuan:**  
Membuat **REST API** sederhana yang dapat:

- Menampilkan semua data mahasiswa
- Menampilkan data mahasiswa berdasarkan `id`
- Menambahkan data mahasiswa baru dengan metode `POST`

**Isi utama skrip:**

- Membuat objek Flask:

  ```python
  from flask import Flask, jsonify, request
  app = Flask(__name__)
  ```

- Data dummy (seolah-olah dari database):

  ```python
  data_mahasiswa = [
      {"id": 1, "nama": "Dimas", "prodi": "Sains Data"},
      {"id": 2, "nama": "Aulia", "prodi": "Sistem Informasi"},
      {"id": 3, "nama": "Budi", "prodi": "Teknik Informatika"}
  ]
  ```

- Endpoint GET untuk semua mahasiswa:

  ```python
  @app.route('/api/mahasiswa', methods=['GET'])
  def get_all_mahasiswa():
      return jsonify({
          "status": "success",
          "jumlah": len(data_mahasiswa),
          "data": data_mahasiswa
      })
  ```

- Endpoint GET berdasarkan ID:

  ```python
  @app.route('/api/mahasiswa/<int:id>', methods=['GET'])
  def get_mahasiswa_by_id(id):
      hasil = next((m for m in data_mahasiswa if m['id'] == id), None)
      ...
  ```

- Endpoint POST untuk menambah mahasiswa baru, dengan validasi sederhana:

  ```python
  @app.route('/api/mahasiswa', methods=['POST'])
  def tambah_mahasiswa():
      new_data = request.get_json()
      # cek id, nama, prodi, dst.
  ```

- Menjalankan server Flask:

  ```python
  if __name__ == '__main__':
      app.run(debug=True)
  ```fileciteturn1file4  

**Konsep yang dipelajari:**

- Dasar penggunaan Flask
- Definisi endpoint dengan `@app.route`
- Metode HTTP `GET` dan `POST`
- Penggunaan `jsonify` dan `request.get_json()`
- Penanganan error sederhana (404, 400)

**Cara menguji API:**

1. Jalankan skrip:

   ```bash
   python Membuat_API_Serdehana_Menggunakan_Flask.py
   ```

2. Buka browser / Postman / curl:

   - `GET http://127.0.0.1:5000/api/mahasiswa`
   - `GET http://127.0.0.1:5000/api/mahasiswa/1`
   - `POST http://127.0.0.1:5000/api/mahasiswa`  
     dengan body JSON, misalnya:

     ```json
     {
       "id": 4,
       "nama": "Sari",
       "prodi": "Sistem Informasi"
     }
     ```

**Hasil**
![Membuat API Serdehana Menggunakan Flask](Hasil/Membuat_API_Serdehana_Menggunakan_Flask.png)

---

## 6. Alur ETL Singkat

Untuk bagian ETL, alurnya kurang lebih seperti ini:

1. **Extract** (`Kode_tahap_ekstrak.py`)  
   - Membaca data dari `data_penjualan.csv` ke objek `DataFrame` pandas.fileciteturn1file1  

2. **Transform** (`Kode_tahap_transform.py`)  
   - Mengolah data (konversi tanggal, menambahkan kolom `total`, dll).  
   - Menyimpan hasil ke `data_penjualan_hasil.csv`.fileciteturn1file3  

3. **Load** (`Kode_tahap_load.py`)  
   - Mengambil data hasil transformasi (atau data dummy yang sudah diproses).  
   - Mengirim data ke database MySQL ke tabel `tabel_penjualan` di `db_datawarehouse`.fileciteturn1file2  

---
