from flask import Flask, jsonify, request

# Membuat objek Flask
app = Flask(__name__)

# Contoh data dummy (seolah berasal dari database)
data_mahasiswa = [
    {"id": 1, "nama": "Dimas", "prodi": "Sains Data"},
    {"id": 2, "nama": "Aulia", "prodi": "Sistem Informasi"},
    {"id": 3, "nama": "Budi", "prodi": "Teknik Informatika"}
]

# Endpoint 1: Menampilkan semua data mahasiswa
@app.route('/api/mahasiswa', methods=['GET'])
def get_all_mahasiswa():
    return jsonify({
        "status": "success",
        "jumlah": len(data_mahasiswa),
        "data": data_mahasiswa
    })

# Endpoint 2: Menampilkan data berdasarkan ID
@app.route('/api/mahasiswa/<int:id>', methods=['GET'])
def get_mahasiswa_by_id(id):
    hasil = next((m for m in data_mahasiswa if m['id'] == id), None)
    if hasil:
        return jsonify({
            "status": "success",
            "data": hasil
        })
    else:
        return jsonify({
            "status": "error",
            "message": "Mahasiswa tidak ditemukan"
        }), 404

# Endpoint 3: Menambahkan data mahasiswa baru (POST)
@app.route('/api/mahasiswa', methods=['POST'])
def tambah_mahasiswa():
    new_data = request.get_json()
    
    # Validasi sederhana
    if not new_data or 'id' not in new_data or 'nama' not in new_data or 'prodi' not in new_data:
        return jsonify({
            "status": "error",
            "message": "Data tidak lengkap! Harus ada id, nama, dan prodi."
        }), 400
    
    # Tambahkan data baru ke dalam List
    data_mahasiswa.append(new_data)
    
    return jsonify({
        "status": "success",
        "data": new_data
    }), 201

# Menjalankan server Flask
if __name__ == '__main__':
    app.run(debug=True)