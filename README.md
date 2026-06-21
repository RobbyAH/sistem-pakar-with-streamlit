<div align="center">

# 🛠️ TechDoc AI

### 🤖 Sistem Pakar Diagnosa Kerusakan Laptop & Handphone Berbasis Streamlit

<img src="https://img.shields.io/badge/AI-Expert%20System-6EE7B7?style=for-the-badge&logo=openai&logoColor=white">
<br><br>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Bayes-Probability-F59E0B?style=for-the-badge)
![Expert System](https://img.shields.io/badge/Forward-Chaining-38BDF8?style=for-the-badge)

### 💻📱 Mendeteksi kerusakan perangkat berdasarkan gejala yang dialami pengguna

</div>

---

## 📌 Tentang Project

**TechDoc AI** adalah aplikasi **Sistem Pakar** berbasis web yang dibuat menggunakan **Python dan Streamlit** untuk membantu pengguna dalam melakukan diagnosis awal terhadap kerusakan **Laptop** dan **Handphone (HP)**.

Aplikasi bekerja dengan meminta pengguna memilih perangkat serta menjawab beberapa pertanyaan mengenai gejala kerusakan yang muncul.

Hasil diagnosis diperoleh dengan menerapkan metode:

- 🔎 **Forward Chaining** → Menentukan jenis kerusakan berdasarkan aturan (rule) dari gejala yang dipilih.
- 📊 **Metode Bayes** → Menghitung tingkat probabilitas berdasarkan jawaban pengguna.

Aplikasi juga memberikan:
- ✅ Hasil diagnosa kerusakan
- 📖 Penjelasan mengenai penyebab masalah
- 💡 Rekomendasi atau solusi perbaikan
- 📊 Visualisasi tingkat probabilitas setiap gejala

---

# ✨ Fitur Utama

| Fitur | Keterangan |
|---|---|
| 💻 Diagnosa Laptop | Mendeteksi berbagai kerusakan perangkat laptop |
| 📱 Diagnosa HP | Mendeteksi kerusakan smartphone |
| 🧠 Expert System | Menggunakan rule berbasis Forward Chaining |
| 📈 Probabilitas Bayes | Menampilkan tingkat keyakinan dari gejala |
| 🎨 Modern UI | Tampilan dark mode dengan desain futuristik |
| 💡 Solusi Perbaikan | Memberikan saran penanganan kerusakan |

---

# 🖥️ Tampilan Aplikasi

```
┌───────────────────────────────────┐
        🛠️ TechDoc AI
 Sistem Pakar Diagnosa Laptop & HP
───────────────────────────────────
    
 💻 Pilih Perangkat
 📋 Isi Gejala Kerusakan
 🔍 Klik Diagnosa

 ┌──────────── Hasil ──────────────┐
  Kerusakan:
  Motherboard / IC Power Rusak

  Tingkat:
  🔴 Kritis

  Solusi:
  Bawa ke teknisi profesional
 └─────────────────────────────────┘

 📊 Probabilitas Bayes
 ████████████ 85%
 
└───────────────────────────────────┘
```

---

# 🧠 Metode Sistem Pakar

## 1. Forward Chaining

Forward Chaining merupakan teknik pencarian yang dimulai dari **fakta atau gejala** yang diberikan pengguna, kemudian sistem mencocokkan fakta tersebut dengan kumpulan **aturan (rule)** hingga diperoleh sebuah kesimpulan berupa jenis kerusakan.

Contoh aturan:

```
IF Laptop tidak menyala
THEN Motherboard / IC Power Rusak
```

---

## 2. Metode Bayes

Metode Bayes digunakan untuk memberikan nilai probabilitas terhadap gejala yang dipilih pengguna.

Contoh perhitungan sederhana:

```
YA          = 85%
TIDAK TAHU  = 45%
TIDAK       = 10%
```

Sehingga pengguna mendapatkan gambaran tingkat kemungkinan dari setiap kondisi yang dipilih.

---

# 📂 Struktur Project

```bash
📦 TechDoc-AI
│
├── 🐍 diagnosa.py     # Aplikasi utama Streamlit dengan UI modern
├── 🐍 app.py          # Versi dasar sistem pakar diagnosa
│
├── 📄 README.md       # Dokumentasi project
│
└── ⚙️ requirements.txt # Library yang dibutuhkan
```

---

# 🛠️ Teknologi yang Digunakan

| Teknologi | Fungsi |
|---|---|
| 🐍 Python | Bahasa pemrograman utama |
| 🚀 Streamlit | Framework aplikasi web interaktif |
| 🧠 Forward Chaining | Mesin inferensi sistem pakar |
| 📊 Bayes | Perhitungan probabilitas gejala |
| 🎨 HTML & CSS | Membuat tampilan antarmuka modern |

---

# ⚙️ Instalasi

## 1. Clone Repository

```bash
git clone https://github.com/username/TechDoc-AI.git
```

Masuk ke folder project:

```bash
cd TechDoc-AI
```

---

## 2. Install Library

Pastikan Python sudah terinstall, lalu jalankan:

```bash
pip install streamlit
```

atau menggunakan file requirements:

```bash
pip install -r requirements.txt
```

---

# 🚀 Menjalankan Aplikasi

Jalankan aplikasi Streamlit dengan perintah:

```bash
streamlit run diagnosa.py
```

Setelah berhasil berjalan, buka browser:

```
http://localhost:8501
```

---

# 📋 Contoh Diagnosa

### Input Gejala Laptop:

```
✔ Tidak menyala
✔ Layar gelap
✔ Tidak bisa di cas
```

### Output Sistem:

```
Diagnosa:
Motherboard / IC Power Rusak

Tingkat Kerusakan:
🔴 Kritis

Saran:
Bawa perangkat ke teknisi profesional
untuk pemeriksaan lebih lanjut.
```

---

# 🎯 Tujuan Pengembangan

Proyek ini dibuat sebagai implementasi mata kuliah **Sistem Berbasis Pengetahuan / Sistem Pakar** dengan tujuan:

- Menerapkan konsep kecerdasan buatan dalam bidang teknisi perangkat elektronik.
- Mengimplementasikan metode **Forward Chaining** dan **Bayes**.
- Membantu pengguna melakukan diagnosis awal terhadap kerusakan perangkat.
- Membuat aplikasi sistem pakar berbasis web yang interaktif dan mudah digunakan.

---

# 🔮 Pengembangan Selanjutnya

Beberapa fitur yang dapat dikembangkan:

- 🔐 Sistem login pengguna
- 💾 Penyimpanan riwayat diagnosa
- 🗃️ Database gejala dan aturan
- 🤖 Integrasi AI Chat Assistant
- 📱 Tampilan responsive untuk smartphone
- 📊 Dashboard data hasil diagnosa

---

<div align="center">

## ⭐ TechDoc AI

### "Smart Diagnosis for Your Digital Devices"

**Dibuat untuk Praktikum Sistem Pakar  
Program Studi Sistem Informasi - Semester 5**

💻 🧠 📱

Jika project ini bermanfaat, jangan lupa berikan ⭐ pada repository.

</div>
