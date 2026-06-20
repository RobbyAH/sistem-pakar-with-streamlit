import streamlit as st

st.title("Sistem Pakar Diagnosa Kerusakan")

# ======================
# PILIH DEVICE
# ======================
device = st.selectbox("Pilih perangkat:", ["Laptop", "HP"])

st.write("Jawab gejala berikut:")

# ======================
# INPUT GEJALA DINAMIS
# ======================
jawaban = {}

if device == "Laptop":
    gejala = [
        "Tidak menyala",
        "Layar gelap",
        "Cepat panas",
        "Sering restart",
        "Blue screen",
        "SSD tidak terbaca",
        "Tidak bisa di cas",
        "Baterai cepat habis",
        "Gagal booting"
    ]

elif device == "HP":
    gejala = [
        "Tidak menyala",
        "Layar blank",
        "Cepat panas",
        "Sering restart",
        "Tidak ada sinyal",
        "Tidak bisa di cas",
        "Baterai boros",
        "Bootloop"
    ]

for g in gejala:
    jawaban[g] = st.selectbox(g, ["YA", "TIDAK", "TIDAK TAHU"])

# ======================
# FORWARD CHAINING
# ======================
def forward_chaining():
    if device == "Laptop":
        if jawaban["Tidak menyala"] == "YA":
            return "Motherboard/Power Rusak"
        elif jawaban["Layar gelap"] == "YA":
            return "LCD/VGA Rusak"
        elif jawaban["Cepat panas"] == "YA":
            return "Overheating"
        elif jawaban["Sering restart"] == "YA":
            return "RAM Bermasalah"
        elif jawaban["Blue screen"] == "YA":
            return "RAM/OS Bermasalah"
        elif jawaban["SSD tidak terbaca"] == "YA":
            return "SSD Rusak"
        elif jawaban["Tidak bisa di cas"] == "YA":
            return "IC Power/Charger Rusak"
        elif jawaban["Baterai cepat habis"] == "YA":
            return "Baterai Rusak"
        elif jawaban["Gagal booting"] == "YA":
            return "BIOS/OS Error"

    elif device == "HP":
        if jawaban["Tidak menyala"] == "YA":
            return "IC Power Rusak"
        elif jawaban["Layar blank"] == "YA":
            return "LCD Rusak"
        elif jawaban["Cepat panas"] == "YA":
            return "Overheating"
        elif jawaban["Sering restart"] == "YA":
            return "Sistem/IC Bermasalah"
        elif jawaban["Tidak ada sinyal"] == "YA":
            return "Antena Rusak"
        elif jawaban["Tidak bisa di cas"] == "YA":
            return "Port Charger Rusak"
        elif jawaban["Baterai boros"] == "YA":
            return "Baterai Rusak"
        elif jawaban["Bootloop"] == "YA":
            return "Sistem Error"

    return "Tidak diketahui"

# ======================
# SARAN PERBAIKAN
# ======================
def saran(hasil):
    solusi = {
        "Motherboard/Power Rusak": "Periksa ke teknisi, kemungkinan perlu penggantian komponen.",
        "LCD/VGA Rusak": "Cek kabel fleksibel atau ganti layar.",
        "Overheating": "Bersihkan kipas dan ganti thermal paste.",
        "RAM Bermasalah": "Coba lepas dan pasang ulang RAM atau ganti.",
        "RAM/OS Bermasalah": "Install ulang OS atau cek RAM.",
        "SSD Rusak": "Cek koneksi atau ganti SSD.",
        "IC Power/Charger Rusak": "Gunakan charger lain atau servis IC.",
        "Baterai Rusak": "Ganti baterai.",
        "BIOS/OS Error": "Reset BIOS atau install ulang OS",

        "IC Power Rusak": "Perlu servis ke teknisi HP.",
        "LCD Rusak": "Ganti layar HP.",
        "Sistem/IC Bermasalah": "Reset atau servis.",
        "Antena Rusak": "Cek jaringan atau servis.",
        "Port Charger Rusak": "Bersihkan atau ganti port.",
        "Sistem Error": "Factory reset HP"
    }

    return solusi.get(hasil, "Konsultasikan ke teknisi lebih lanjut.")

# ======================
# BAYES (SIMPLE)
# ======================
def bayes():
    hasil = {}

    for g in jawaban:
        if jawaban[g] == "YA":
            hasil[g] = 0.8
        elif jawaban[g] == "TIDAK":
            hasil[g] = 0.2
        else:
            hasil[g] = 0.5

    return hasil

# ======================
# OUTPUT
# ======================
if st.button("Diagnosa"):
    hasil = forward_chaining()

    st.subheader("Hasil Diagnosa:")
    st.success(hasil)

    st.subheader("Saran:")
    st.info(saran(hasil))

    st.subheader("Probabilitas (Bayes):")
    hasil_bayes = bayes()
    for k, v in hasil_bayes.items():
        st.write(f"{k} : {v*100}%")