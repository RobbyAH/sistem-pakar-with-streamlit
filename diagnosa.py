import streamlit as st

st.set_page_config(page_title="TechDoc AI", page_icon="🛠️", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&display=swap');
* { font-family: 'Space Grotesk', sans-serif; }
.stApp { background: #0F172A; color: #F1F5F9; }
h1 { background: linear-gradient(90deg,#6EE7B7,#38BDF8); -webkit-background-clip:text;
     -webkit-text-fill-color:transparent; font-size:2.2rem !important; }
.stSelectbox > div > div { background:#1E293B !important; border:1px solid #334155 !important; color:#F1F5F9 !important; }
label { color:#94A3B8 !important; font-size:0.85rem !important; }
.stButton > button { background:linear-gradient(135deg,#6EE7B7,#38BDF8) !important;
    color:#0F172A !important; font-weight:700 !important; border:none !important;
    border-radius:10px !important; width:100%; padding:0.6rem !important; }
.box { border-radius:12px; padding:1.2rem; margin:0.5rem 0; }
.box-green { background:rgba(16,185,129,0.1); border:1px solid rgba(16,185,129,0.4); }
.box-blue  { background:rgba(56,189,248,0.1);  border:1px solid rgba(56,189,248,0.4);  }
.box-gray  { background:#1E293B; border:1px solid #334155; }
.tag { display:inline-block; border-radius:999px; padding:0.15rem 0.7rem;
       font-size:0.72rem; font-weight:700; border:1px solid; margin-top:0.4rem; }
.bar-wrap { background:rgba(255,255,255,0.07); border-radius:999px; height:7px; flex:1; overflow:hidden; }
.bar-fill { height:100%; border-radius:999px; }
</style>
""", unsafe_allow_html=True)

st.markdown("# 🛠️ TechDoc AI")
st.markdown("<p style='color:#94A3B8;margin-top:-0.5rem'>Sistem Pakar Diagnosa Kerusakan Laptop & HP — Forward Chaining + Bayes</p>", unsafe_allow_html=True)
st.divider()

# ── DATA GEJALA ──
GEJALA = {
    "Laptop": {
        "tidak_menyala":       "Perangkat tidak menyala sama sekali",
        "layar_gelap":         "Layar gelap / blank saat dinyalakan",
        "cepat_panas":         "Cepat panas / kipas berisik",
        "sering_restart":      "Sering restart sendiri",
        "blue_screen":         "Muncul layar biru (BSOD)",
        "ssd_tidak_terbaca":   "SSD / HDD tidak terbaca",
        "tidak_bisa_cas":      "Tidak bisa diisi daya",
        "baterai_cepat_habis": "Baterai cepat habis",
        "gagal_booting":       "Gagal booting / stuck di logo",
        "wifi_error":          "WiFi tidak bisa terhubung",
        "performa_lambat":     "Performa sangat lambat",
    },
    "HP": {
        "tidak_menyala":    "HP tidak menyala sama sekali",
        "bootloop":         "HP bootloop / restart terus",
        "layar_blank":      "Layar hitam saat dinyalakan",
        "cepat_panas":      "HP cepat panas saat digunakan",
        "sering_restart":   "Sering mati / restart sendiri",
        "tidak_ada_sinyal": "Tidak ada sinyal / SIM tidak terbaca",
        "tidak_bisa_cas":   "Tidak bisa diisi daya",
        "baterai_boros":    "Baterai sangat cepat habis",
        "layar_sentuh":     "Layar sentuh tidak responsif",
        "kamera_rusak":     "Kamera tidak bisa dibuka / blur",
        "hp_hang":          "HP sering hang / freeze",
    }
}

# ── RULES FORWARD CHAINING ──
RULES = {
    "Laptop": [
        {"cek": lambda j: j["tidak_menyala"]=="YA",
         "hasil": "Motherboard / IC Power Rusak", "level": "Kritis",
         "penjelasan": "Perangkat tidak menyala mengindikasikan kerusakan serius pada motherboard atau IC power yang mendistribusikan daya.",
         "saran": "Bawa ke teknisi profesional. Hindari mencoba perbaikan sendiri karena berisiko kerusakan lebih lanjut."},
        {"cek": lambda j: j["layar_gelap"]=="YA",
         "hasil": "LCD / VGA / Kabel Fleksibel Rusak", "level": "Tinggi",
         "penjelasan": "Layar gelap saat perangkat menyala menandakan masalah pada panel LCD, kabel fleksibel, atau chip VGA.",
         "saran": "Hubungkan ke monitor eksternal. Jika tampil normal, masalah ada di layar atau kabelnya. Ganti kabel fleksibel atau panel LCD."},
        {"cek": lambda j: j["cepat_panas"]=="YA",
         "hasil": "Overheating — Sistem Pendingin Bermasalah", "level": "Sedang",
         "penjelasan": "Panas berlebihan terjadi karena debu menumpuk di kipas, thermal paste kering, atau kipas mulai rusak.",
         "saran": "Bersihkan ventilasi dan kipas dari debu. Ganti thermal paste processor."},
        {"cek": lambda j: j["blue_screen"]=="YA",
         "hasil": "RAM / Driver / OS Bermasalah (BSOD)", "level": "Tinggi",
         "penjelasan": "BSOD dipicu konflik driver, RAM bermasalah, atau file sistem operasi yang korup.",
         "saran": "Catat kode error BSOD. Jalankan 'sfc /scannow'. Update atau rollback driver. Pertimbangkan install ulang OS."},
        {"cek": lambda j: j["sering_restart"]=="YA",
         "hasil": "RAM Bermasalah / Overheat", "level": "Sedang",
         "penjelasan": "Restart mendadak sering disebabkan RAM tidak stabil, slot kotor, atau overheat memicu proteksi termal.",
         "saran": "Cabut dan pasang ulang RAM, bersihkan slot. Jalankan MemTest86. Periksa suhu CPU dengan HWMonitor."},
        {"cek": lambda j: j["ssd_tidak_terbaca"]=="YA",
         "hasil": "SSD / HDD Rusak atau Longgar", "level": "Tinggi",
         "penjelasan": "Storage tidak terbaca karena koneksi longgar, bad sector, atau port SATA/M.2 bermasalah.",
         "saran": "Periksa koneksi kabel atau slot M.2. Jalankan CrystalDiskInfo. Backup data segera."},
        {"cek": lambda j: j["tidak_bisa_cas"]=="YA",
         "hasil": "Charger / Port Charging / IC Power Rusak", "level": "Sedang",
         "penjelasan": "Masalah charging bisa dari charger rusak, port kotor/bengkok, atau IC power management bermasalah.",
         "saran": "Coba charger lain. Bersihkan port charging. Jika masalah berlanjut, servis IC power ke teknisi."},
        {"cek": lambda j: j["baterai_cepat_habis"]=="YA",
         "hasil": "Baterai Aus / Degradasi Kapasitas", "level": "Rendah",
         "penjelasan": "Baterai cepat habis menandakan sel baterai mengalami degradasi (normal setelah 300-500 siklus pengisian).",
         "saran": "Cek kesehatan baterai via 'powercfg /batteryreport'. Ganti baterai jika kapasitas di bawah 60%."},
        {"cek": lambda j: j["gagal_booting"]=="YA",
         "hasil": "BIOS Error / OS Corrupt / Boot Sector Rusak", "level": "Tinggi",
         "penjelasan": "Gagal booting menandakan masalah BIOS, boot sector rusak, atau file OS korup akibat shutdown mendadak.",
         "saran": "Pastikan urutan boot di BIOS benar. Gunakan Windows Recovery untuk Startup Repair. Jika gagal, install ulang OS."},
        {"cek": lambda j: j["wifi_error"]=="YA",
         "hasil": "Driver WiFi / Kartu Jaringan Bermasalah", "level": "Rendah",
         "penjelasan": "WiFi bermasalah disebabkan driver korup, kartu WiFi rusak, atau pengaturan jaringan salah.",
         "saran": "Reinstall driver WiFi dari situs resmi produsen. Nonaktifkan dan aktifkan kembali adaptor di Device Manager."},
        {"cek": lambda j: j["performa_lambat"]=="YA",
         "hasil": "Overload RAM / Malware / Storage Hampir Penuh", "level": "Rendah",
         "penjelasan": "Performa lambat disebabkan RAM kurang, infeksi malware, storage hampir penuh, atau terlalu banyak startup program.",
         "saran": "Scan antivirus. Bersihkan file sampah. Kurangi program startup. Pertimbangkan upgrade RAM atau ganti ke SSD."},
        {"cek": lambda j: True,
         "hasil": "Tidak Dapat Diidentifikasi", "level": "—",
         "penjelasan": "Gejala tidak cukup spesifik untuk menentukan diagnosa.",
         "saran": "Konsultasikan langsung ke teknisi untuk pemeriksaan lebih mendalam."},
    ],
    "HP": [
        {"cek": lambda j: j["tidak_menyala"]=="YA",
         "hasil": "IC Power / Baterai / Motherboard Rusak", "level": "Kritis",
         "penjelasan": "HP tidak menyala mengindikasikan kerusakan IC power, baterai mati total, atau motherboard bermasalah.",
         "saran": "Cas HP selama 30 menit lalu coba nyalakan. Jika tetap tidak menyala, bawa ke service center."},
        {"cek": lambda j: j["bootloop"]=="YA",
         "hasil": "Sistem Android Corrupt (Bootloop)", "level": "Kritis",
         "penjelasan": "Bootloop terjadi saat OS tidak bisa menyelesaikan proses boot akibat update gagal atau ROM rusak.",
         "saran": "Masuk Recovery Mode dan lakukan Factory Reset. Backup data terlebih dahulu jika masih memungkinkan."},
        {"cek": lambda j: j["layar_blank"]=="YA",
         "hasil": "LCD / Konektor Layar Rusak", "level": "Tinggi",
         "penjelasan": "Layar blank saat HP menyala menandakan panel LCD rusak atau konektor layar ke motherboard longgar.",
         "saran": "Ganti panel LCD atau periksa konektor layar di service center."},
        {"cek": lambda j: j["cepat_panas"]=="YA",
         "hasil": "Overheating — Baterai / Prosesor Bermasalah", "level": "Sedang",
         "penjelasan": "HP cepat panas akibat terlalu banyak aplikasi berjalan, baterai mulai rusak, atau ventilasi tersumbat.",
         "saran": "Tutup aplikasi background. Hindari cas sambil main game berat. Ganti baterai jika panas saat idle."},
        {"cek": lambda j: j["tidak_ada_sinyal"]=="YA",
         "hasil": "Antena / IC RF / SIM Card Bermasalah", "level": "Sedang",
         "penjelasan": "Tidak ada sinyal disebabkan SIM rusak, IC RF bermasalah, antena putus, atau pengaturan jaringan salah.",
         "saran": "Coba SIM di HP lain. Reset pengaturan jaringan. Bawa ke service center untuk cek IC RF."},
        {"cek": lambda j: j["sering_restart"]=="YA",
         "hasil": "RAM / Baterai / Sistem Tidak Stabil", "level": "Sedang",
         "penjelasan": "Restart mendadak disebabkan RAM kurang, baterai tidak stabil, atau bug pada sistem operasi.",
         "saran": "Hapus aplikasi yang tidak perlu. Lakukan factory reset jika masalah berlanjut."},
        {"cek": lambda j: j["tidak_bisa_cas"]=="YA",
         "hasil": "Port Charging / IC Charger Rusak", "level": "Sedang",
         "penjelasan": "Port USB kotor/rusak, kabel/adaptor charger rusak, atau IC charger pada motherboard bermasalah.",
         "saran": "Bersihkan port charging. Coba kabel dan adaptor lain. Servis port ke teknisi jika masih gagal."},
        {"cek": lambda j: j["baterai_boros"]=="YA",
         "hasil": "Baterai Aus / Aplikasi Boros Daya", "level": "Rendah",
         "penjelasan": "Baterai aus (umumnya setelah 2 tahun) atau terlalu banyak aplikasi berjalan di background.",
         "saran": "Cek battery usage di Settings. Aktifkan Battery Saver. Ganti baterai jika kapasitas di bawah 60%."},
        {"cek": lambda j: j["layar_sentuh"]=="YA",
         "hasil": "Digitizer / IC Touch Bermasalah", "level": "Sedang",
         "penjelasan": "Layar sentuh tidak responsif disebabkan digitizer rusak, retakan tersembunyi, atau IC touch bermasalah.",
         "saran": "Bersihkan layar. Coba factory reset. Ganti digitizer di service center jika perlu."},
        {"cek": lambda j: j["kamera_rusak"]=="YA",
         "hasil": "Modul Kamera Rusak / Driver Error", "level": "Sedang",
         "penjelasan": "Kamera tidak bisa dibuka atau blur mengindikasikan modul kamera rusak atau driver bermasalah.",
         "saran": "Clear cache aplikasi kamera. Restart HP. Cek modul kamera di service center jika berlanjut."},
        {"cek": lambda j: j["hp_hang"]=="YA",
         "hasil": "RAM / Storage Tidak Mencukupi", "level": "Rendah",
         "penjelasan": "HP sering hang karena RAM atau storage hampir penuh, atau terlalu banyak aplikasi terinstall.",
         "saran": "Hapus aplikasi jarang dipakai. Pindahkan file ke cloud atau kartu memori. Factory reset jika perlu."},
        {"cek": lambda j: True,
         "hasil": "Tidak Dapat Diidentifikasi", "level": "—",
         "penjelasan": "Gejala tidak cukup spesifik untuk menentukan diagnosa yang akurat.",
         "saran": "Konsultasikan langsung ke service center resmi HP kamu."},
    ]
}

# ── FUNGSI ──
def forward_chaining(jawaban, rules):
    for r in rules:
        if r["cek"](jawaban):
            return r

def bayes(jawaban):
    lk = {"YA": 0.85, "TIDAK": 0.10, "TIDAK TAHU": 0.45}
    prior = 0.4
    hasil = {}
    for k, v in jawaban.items():
        p = lk.get(v, 0.45)
        num = p * prior
        hasil[k] = round(num / (num + (1 - p) * (1 - prior)) * 100, 1)
    return hasil

WARNA_LEVEL = {
    "Kritis": "#EF4444", "Tinggi": "#F97316",
    "Sedang": "#F59E0B", "Rendah": "#10B981", "—": "#94A3B8"
}

# ── LAYOUT ──
kiri, kanan = st.columns([1, 1], gap="large")

with kiri:
    device = st.selectbox("Pilih Perangkat", ["💻 Laptop", "📱 Handphone (HP)"])
    nama = "Laptop" if "Laptop" in device else "HP"
    gejala_map = GEJALA[nama]

    st.markdown(f"**🩺 Gejala {nama}** — jawab setiap pertanyaan di bawah:")
    jawaban = {}
    for gid, glabel in gejala_map.items():
        jawaban[gid] = st.selectbox(glabel, ["TIDAK TAHU", "YA", "TIDAK"], key=f"{nama}_{gid}")

    tombol = st.button("🔍 Diagnosa Sekarang")

with kanan:
    if tombol:
        hasil = forward_chaining(jawaban, RULES[nama])
        warna = WARNA_LEVEL.get(hasil["level"], "#94A3B8")

        st.markdown(f"""
        <div class="box box-green">
            <div style="font-size:0.7rem;color:#6EE7B7;font-weight:700;letter-spacing:2px;text-transform:uppercase">🔬 Hasil Diagnosa</div>
            <div style="font-size:1.5rem;font-weight:700;color:#F1F5F9;margin:0.3rem 0">{hasil['hasil']}</div>
            <span class="tag" style="color:{warna};border-color:{warna}">● Tingkat Keparahan: {hasil['level']}</span>
        </div>
        <div class="box box-gray">
            <div style="font-size:0.7rem;color:#94A3B8;font-weight:700;letter-spacing:2px;text-transform:uppercase;margin-bottom:0.4rem">📖 Penjelasan</div>
            <div style="color:#F1F5F9;font-size:0.88rem;line-height:1.6">{hasil['penjelasan']}</div>
        </div>
        <div class="box box-blue">
            <div style="font-size:0.7rem;color:#38BDF8;font-weight:700;letter-spacing:2px;text-transform:uppercase;margin-bottom:0.4rem">💡 Saran Perbaikan</div>
            <div style="color:#F1F5F9;font-size:0.88rem;line-height:1.6">{hasil['saran']}</div>
        </div>
        """, unsafe_allow_html=True)

        st.divider()
        st.markdown("**📊 Probabilitas Bayes per Gejala**")
        for gid, prob in sorted(bayes(jawaban).items(), key=lambda x: -x[1]):
            val = jawaban[gid]
            warna_bar = "#6EE7B7" if val=="YA" else ("#EF4444" if val=="TIDAK" else "#F59E0B")
            st.markdown(f"""
            <div style="display:flex;align-items:center;gap:0.6rem;margin-bottom:0.45rem">
                <div style="width:200px;font-size:0.78rem;color:#94A3B8;white-space:nowrap;overflow:hidden;text-overflow:ellipsis"
                     title="{gejala_map[gid]}">● {gejala_map[gid]}</div>
                <div class="bar-wrap">
                    <div class="bar-fill" style="width:{prob}%;background:{warna_bar}"></div>
                </div>
                <div style="font-size:0.78rem;color:#F1F5F9;width:38px;text-align:right">{prob}%</div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="box box-gray" style="text-align:center;padding:3rem 1.5rem">
            <div style="font-size:3rem">🛠️</div>
            <div style="color:#F1F5F9;font-weight:600;margin:0.5rem 0">Siap Mendiagnosa</div>
            <div style="color:#94A3B8;font-size:0.85rem">Pilih perangkat, isi gejala, lalu klik <b style="color:#6EE7B7">Diagnosa Sekarang</b></div>
        </div>
        """, unsafe_allow_html=True)