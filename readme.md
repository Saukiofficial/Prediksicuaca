🌦️ Sistem Klasifikasi Cuaca Harian Berbasis Web

Metode: Algoritma Decision Tree

Dokumen ini berisi panduan lengkap instalasi, penggunaan, dan penjelasan alur sistem untuk aplikasi prediksi cuaca harian. Aplikasi ini dikembangkan menggunakan Python (Flask) dan Machine Learning.

📋 1. Alur Kerja Sistem (Bagaimana Sistem Bekerja)

Sistem ini berfungsi untuk mengklasifikasikan status cuaca berdasarkan data iklim harian. Berikut adalah logika di balik layar:

Input Data: Pengguna memasukkan 3 parameter utama:

Curah Hujan (mm): Jumlah air hujan yang turun.

Kelembapan (%): Tingkat kebasahan udara.

Penyinaran Matahari (Jam): Durasi matahari bersinar dalam sehari.

Pemrosesan (AI): Data dikirim ke "otak" sistem (model_hujan.pkl) yang sudah dilatih menggunakan algoritma Decision Tree.

Klasifikasi: Model mencocokkan input dengan pola yang sudah dipelajari, lalu menentukan kategori cuaca:

☀️ Cerah / Berawan (0 mm)

☁️ Hujan Ringan (0.1 - 20 mm)

🌧️ Hujan Sedang (21 - 50 mm)

⛈️ Hujan Lebat (51 - 100 mm)

🌊 Hujan Sangat Lebat (101 - 150 mm)

🌪️ Hujan Ekstrem (> 150 mm)

Output: Hasil ditampilkan di website dengan warna dan ikon yang sesuai (Misal: Merah Gelap untuk bahaya banjir).

📂 2. Struktur Folder

ProyekCuaca/
│
├── app.py                <-- (Mesin utama website / Backend)
├── model_hujan.pkl       <-- (File Model AI yang sudah dilatih)
├── data.xlsx             <-- (Data mentah untuk training ulang - Opsional)
│
└── templates/            <-- (WAJIB: Folder untuk tampilan)
    └── index.html        <-- (Tampilan antarmuka website)

⚙️ 3. Panduan Instalasi (Pertama Kali)

Langkah A: Install Python

Pastikan komputer sudah terinstall Python. Jika belum, download di python.org.
Saat instalasi, centang opsi: "Add Python to PATH".

Langkah B: Install Library Pendukung

Buka Command Prompt (CMD) atau Terminal, lalu ketik perintah berikut dan tekan Enter:

pip install flask pandas scikit-learn joblib openpyxl


Tunggu hingga proses instalasi selesai (muncul tulisan Successfully installed).

🚀 4. Cara Menjalankan Aplikasi

Setiap kali ingin membuka website, ikuti langkah ini:

Buka Command Prompt (CMD).

Arahkan ke folder proyek Anda.

Contoh (jika folder ada di Desktop):

cd Desktop/ProyekCuaca


Jalankan aplikasi dengan mengetik:

python app.py


Jika berhasil, akan muncul tulisan:
Running on http://127.0.0.1:5000

Buka browser (Google Chrome / Edge), lalu ketik alamat tersebut:
http://127.0.0.1:5000

📝 5. Cara Menggunakan Website

Isi Form: Masukkan angka pada kolom yang tersedia.

Curah Hujan: Gunakan titik untuk desimal (contoh: 25.5). Isi 0 jika tidak hujan.

Kelembapan: Nilai persen (0-100).

Penyinaran: Durasi jam (0-12).

Klik Tombol: Tekan tombol "Analisis Cuaca" atau "Prediksi".

Lihat Hasil:

Sistem akan menampilkan status cuaca.


