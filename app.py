from flask import Flask, render_template, request
import pandas as pd
import joblib
import json
import os

app = Flask(__name__)

# ==========================================
# 1. LOAD DATA (Model & Akurasi)
# ==========================================

# Load Model 
model_path = 'model_hujan.pkl'
if os.path.exists(model_path):
    try:
        model = joblib.load(model_path)
        print(" [INFO] Model berhasil dimuat.")
    except Exception as e:
        print(f" [ERROR] Gagal memuat model: {e}")
        model = None
else:
    print(" [WARNING] File 'model_hujan.pkl' tidak ditemukan!")
    model = None

# Load Info Akurasi (dari training di Colab)
accuracy_path = 'model_info.json'
akurasi_model = "N/A" 

if os.path.exists(accuracy_path):
    try:
        with open(accuracy_path, 'r') as f:
            info = json.load(f)
            # Mengambil nilai accuracy,
            acc_val = info.get('accuracy', 0)
            akurasi_model = str(acc_val) # Ubah jadi string biar aman di HTML
        print(f" [INFO] Akurasi model: {akurasi_model}%")
    except Exception as e:
        print(f" [ERROR] Gagal membaca info akurasi: {e}")
else:
    print(" [WARNING] File 'model_info.json' tidak ditemukan.")


# ==========================================
# 2. RUTE WEBSITE
# ==========================================

@app.route('/', methods=['GET', 'POST'])
def home():
    # Inisialisasi variabel kosong
    hasil = None
    warna_box = None
    pesan_saran = None
    icon_cuaca = None
    
    # Nilai default form agar tidak error saat load awal
    rr = 0
    rh = 80
    ss = 5

    if request.method == 'POST':
        try:
            # 1. Ambil Input User
            rr = float(request.form.get('hujan_input', 0))
            rh = float(request.form.get('lembab_input', 80))
            ss = float(request.form.get('sinar_input', 5))

            if model:
                # 2. Siapkan Data Input (Format harus SAMA PERSIS dengan Training)
                # Urutan: RR (Hujan), RH_AVG (Kelembapan), SS (Penyinaran)
                data_input = pd.DataFrame([[rr, rh, ss]], columns=['RR', 'RH_AVG', 'SS'])

                # 3. Prediksi
                prediksi = model.predict(data_input)[0]
                hasil = prediksi
                
                # 4. Logika Tampilan (Warna & Ikon untuk Desain Baru)
                # Mencocokkan hasil prediksi dengan class CSS di index.html
                
                if 'Cerah' in prediksi:
                    warna_box = 'success-gradient'     
                    pesan_saran = "Cuaca cerah dan kondusif. Waktu yang tepat untuk aktivitas luar ruangan."
                    icon_cuaca = "fas fa-sun"
                    
                elif 'Ringan' in prediksi:
                    warna_box = 'info-gradient'         
                    pesan_saran = "Turun hujan ringan. Disarankan membawa payung atau jas hujan."
                    icon_cuaca = "fas fa-cloud-rain"
                    
                elif 'Sedang' in prediksi:
                    warna_box = 'warning-gradient'      
                    pesan_saran = "Hujan intensitas sedang. Jalanan basah, harap berhati-hati saat berkendara."
                    icon_cuaca = "fas fa-cloud-showers-heavy"
                    
                elif 'Sangat Lebat' in prediksi:
                    warna_box = 'danger-gradient'       
                    pesan_saran = "BAHAYA: Curah hujan sangat tinggi (100-150mm). Waspada potensi banjir!"
                    icon_cuaca = "fas fa-house-tsunami"
                    
                elif 'Ekstrem' in prediksi:
                    warna_box = 'dark-gradient'        
                    pesan_saran = "PERINGATAN BADAI: Curah hujan ekstrem (>150mm). Hindari keluar rumah!"
                    icon_cuaca = "fas fa-bolt"
                    
                elif 'Lebat' in prediksi:               
                    pesan_saran = "Hujan lebat. Waspada potensi genangan air di area rendah."
                    icon_cuaca = "fas fa-cloud-showers-water"
                    
                else:
                    warna_box = 'secondary-gradient'
                    pesan_saran = "Status cuaca tidak teridentifikasi."
                    icon_cuaca = "fas fa-question-circle"
            
            else:
                hasil = "Error Model"
                pesan_saran = "File model tidak ditemukan di server."
                warna_box = "danger-gradient"
                icon_cuaca = "fas fa-exclamation-triangle"

        except Exception as e:
            hasil = "Error Input"
            pesan_saran = f"Terjadi kesalahan: {e}"
            warna_box = "danger-gradient"
            icon_cuaca = "fas fa-times-circle"

    # Kirim semua data ke index.html
    return render_template('index.html', 
                           hasil_prediksi=hasil, 
                           pesan_saran=pesan_saran,
                           warna_box=warna_box,
                           icon_cuaca=icon_cuaca,
                           accuracy=akurasi_model,  # Mengirim nilai akurasi
                           v_rr=rr, v_rh=rh, v_ss=ss)

if __name__ == '__main__':
    app.run(debug=True)