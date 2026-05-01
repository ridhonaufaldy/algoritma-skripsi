import os
import json
from flask import Flask, jsonify
from flask_cors import CORS
import firebase_admin
from firebase_admin import credentials, db
# Import pustaka K-Means Anda di sini (sklearn, numpy, dll)

app = Flask(__name__)
CORS(app) # Mengizinkan React Native mengakses API ini

# --- INISIALISASI FIREBASE ---
# Kita mengambil isi JSON kredensial dari Environment Variable agar rahasia aman
firebase_env = os.environ.get("FIREBASE_CREDENTIALS")
if firebase_env and not firebase_admin._apps:
    cred_dict = json.loads(firebase_env)
    cred = credentials.Certificate(cred_dict)
    firebase_admin.initialize_app(cred, {
        # GANTI DENGAN URL DATABASE FIREBASE ANDA
        'databaseURL': 'https://[NAMA-PROJECT-ANDA][-default-rtdb.firebaseio.com/](https://-default-rtdb.firebaseio.com/)' 
    })

# --- ENDPOINT UTAMA ---
@app.route('/jalankan-kmeans', methods=['GET'])
def run_kmeans():
    try:
        if not firebase_admin._apps:
             return jsonify({"status": "error", "pesan": "Koneksi Firebase gagal"}), 500

        # ========================================================
        # MASUKKAN LOGIKA K-MEANS ANDA DI SINI
        # 1. Tarik data dari db.reference('/')
        # 2. Proses Elbow & K-Means
        # 3. Bentuk dictionary 'data_rekomendasi' (seperti contoh sebelumnya)
        # ========================================================
        
        # Contoh simulasi jika hasil sudah didapat:
        # ref = db.reference('/rekomendasi_gerobak')
        # ref.set(data_rekomendasi)

        return jsonify({
            "status": "sukses", 
            "pesan": "Perhitungan Python selesai, 11 titik gerobak terupdate!"
        }), 200
        
    except Exception as e:
        return jsonify({"status": "error", "pesan": str(e)}), 500

# Endpoint untuk mengecek server hidup atau mati
@app.route('/', methods=['GET'])
def ping():
    return "API Papikopi K-Means Aktif 24 Jam!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)