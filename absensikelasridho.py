import streamlit as st
import pandas as pd

# 1. Konfigurasi Halaman Website
st.set_page_config(page_title="Absensi 11 PPLG 2", layout="wide")

# 2. Database Sementara
if 'db' not in st.session_state:
    st.session_state.db = {
        "Ajda Nailla Syafiqah": {"Hadir": 92, "Sakit": 1, "Izin": 0, "Alfa": 0, "Gender": "Perempuan"},
        "Aliyah Salsabilah": {"Hadir": 91, "Sakit": 2, "Izin": 0, "Alfa": 0, "Gender": "Perempuan"},
        "Apupah Syabaniah": {"Hadir": 89, "Sakit": 4, "Izin": 0, "Alfa": 0, "Gender": "Perempuan"},
        "Aqila Maulida Risma": {"Hadir": 91, "Sakit": 2, "Izin": 0, "Alfa": 0, "Gender": "Perempuan"},
        "Arkan Naufal Putu H": {"Hadir": 90, "Sakit": 1, "Izin": 2, "Alfa": 0, "Gender": "Laki Laki"},
        "Athallah Malik P": {"Hadir": 92, "Sakit": 1, "Izin": 0, "Alfa": 0, "Gender": "Laki Laki"},
        "Aufa Athallah N.M.I.L": {"Hadir": 91, "Sakit": 2, "Izin": 0, "Alfa": 0, "Gender": "Laki Laki"},
        "Aurel Maryce Inarkombu": {"Hadir": 85, "Sakit": 7, "Izin": 0, "Alfa": 1, "Gender": "Perempuan"},
        "Aurora Eka Marpaung": {"Hadir": 89, "Sakit": 4, "Izin": 0, "Alfa": 0, "Gender": "Perempuan"},
        "Brian Ralphael Tumiwa": {"Hadir": 89, "Sakit": 4, "Izin": 0, "Alfa": 0, "Gender": "Laki Laki"},
        "Desta Dwi Natta": {"Hadir": 86, "Sakit": 2, "Izin": 5, "Alfa": 0, "Gender": "Laki Laki"},
        "Dian Safitri": {"Hadir": 91, "Sakit": 2, "Izin": 0, "Alfa": 0, "Gender": "Perempuan"},
        "Erika Fitria": {"Hadir": 90, "Sakit": 1, "Izin": 2, "Alfa": 0, "Gender": "Perempuan"},
        "Farah Aulia": {"Hadir": 91, "Sakit": 2, "Izin": 0, "Alfa": 0, "Gender": "Perempuan"},
        "Fifi Aulia": {"Hadir": 90, "Sakit": 1, "Izin": 2, "Alfa": 0, "Gender": "Perempuan"},
        "Gilang Farel R.S": {"Hadir": 93, "Sakit": 0, "Izin": 0, "Alfa": 0, "Gender": "Laki Laki"},
        "Husein Syahputra": {"Hadir": 86, "Sakit": 5, "Izin": 2, "Alfa": 0, "Gender": "Laki Laki"},
        "Ibrahim Firdaus": {"Hadir": 86, "Sakit": 6, "Izin": 1, "Alfa": 0, "Gender": "Laki Laki"},
        "Khaniza Ipak Q.": {"Hadir": 92, "Sakit": 0, "Izin": 1, "Alfa": 0, "Gender": "Perempuan"},
        "Milani Janeeta A.": {"Hadir": 90, "Sakit": 2, "Izin": 1, "Alfa": 0, "Gender": "Perempuan"},
        "M.C ichsan": {"Hadir": 92, "Sakit": 0, "Izin": 1, "Alfa": 0, "Gender": "Laki Laki"},
        "M.Hazami Idris": {"Hadir": 91, "Sakit": 2, "Izin": 0, "Alfa": 0, "Gender": "Laki Laki"},
        "M.Raihan Mauliddan Budiman": {"Hadir": 89, "Sakit": 3, "Izin": 1, "Alfa": 0, "Gender": "Laki Laki"},
        "M.Zovanka Fadhillah": {"Hadir": 71, "Sakit": 9, "Izin": 10, "Alfa": 3, "Gender": "Laki Laki"},
        "Nuraini Hanny Azzahra": {"Hadir": 87, "Sakit": 5, "Izin": 0, "Alfa": 1, "Gender": "Perempuan"},
        "Putra Pratama": {"Hadir": 83, "Sakit": 7, "Izin": 2, "Alfa": 1, "Gender": "Laki Laki"},
        "Ridho Tri Maulana": {"Hadir": 86, "Sakit": 5, "Izin": 2, "Alfa": 0, "Gender": "Laki Laki"},
        "Rizki Ridho Arfandi": {"Hadir": 90, "Sakit": 3, "Izin": 0, "Alfa": 0, "Gender": "Laki Laki"},
        "Salma Utami": {"Hadir": 91, "Sakit": 1, "Izin": 1, "Alfa": 0, "Gender": "Perempuan"},
        "Saskiya Syafrina": {"Hadir": 92, "Sakit": 0, "Izin": 1, "Alfa": 0, "Gender": "Perempuan"},
        "Satrya Audioslave Lipenno": {"Hadir": 89, "Sakit": 4, "Izin": 0, "Alfa": 0, "Gender": "Laki Laki"},
        "Shalma Apriliani": {"Hadir": 93, "Sakit": 0, "Izin": 0, "Alfa": 0, "Gender": "Perempuan"},
        "Siti Nur Aisyah": {"Hadir": 91, "Sakit": 2, "Izin": 0, "Alfa": 0, "Gender": "Perempuan"},
        "Syalwa Rizki Haryanto": {"Hadir": 90, "Sakit": 3, "Izin": 0, "Alfa": 0, "Perempuan": "Perempuan"},
        "Yulia Rahmawati": {"Hadir": 92, "Sakit": 1, "Izin": 0, "Alfa": 0, "Gender": "Perempuan"},
        "Zhafran Zaka Lingga": {"Hadir": 90, "Sakit": 3, "Izin": 0, "Alfa": 0, "Gender": "Laki Laki"},
    }

st.title("📊 Absensi 11 PPLG 2")
st.write("Sistem Monitoring Absensi Kelas Tanpa Diagram")

# 3. Sidebar untuk Input Data Baru
with st.sidebar:
    st.header("➕ Tambah Data Siswa")
    new_nama = st.text_input("Nama Siswa")
    new_jk = st.selectbox("Jenis Kelamin", ["Laki-laki", "Perempuan"])
    h = st.number_input("Hadir", 0, 150, 0)
    s = st.number_input("Sakit", 0, 50, 0)
    i = st.number_input("Izin", 0, 50, 0)
    a = st.number_input("Alfa", 0, 50, 0)
    
    if st.button("Simpan Data"):
        if new_nama:
            st.session_state.db[new_nama.title()] = {
                "Hadir": h, "Sakit": s, "Izin": i, "Alfa": a, "Gender": new_jk
            }
            st.success(f"Data {new_nama} berhasil masuk!")
        else:
            st.warning("Nama tidak boleh kosong!")

# 4. Fitur Cari Satu Orang
st.subheader("🔍 Cek Detail Absensi Siswa")
nama_cari = st.selectbox("Pilih Nama Siswa:", [""] + list(st.session_state.db.keys()))

if nama_cari:
    data = st.session_state.db[nama_cari]
    
    # Menampilkan info dasar
    st.info(f"**Nama:** {nama_cari} | **Gender:** {data['Gender']}")
    
    # Menampilkan data dalam bentuk kolom metric (lebih bersih daripada tabel tunggal)
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Hadir", f"{data['Hadir']} Hari")
    m2.metric("Sakit", f"{data['Sakit']} Hari")
    m3.metric("Izin", f"{data['Izin']} Hari")
    m4.metric("Alfa", f"{data['Alfa']} Hari", delta_color="inverse")

    # Menampilkan data dalam bentuk tabel kecil (sesuai permintaan)
    st.write("---")
    st.write("**Ringkasan Tabel:**")
    df_single = pd.DataFrame([data], index=[nama_cari])
    st.table(df_single)

# 5. Fitur Rekap Seluruh Kelas
st.write("---")
if st.checkbox("📋 Tampilkan Seluruh Data Kelas (Tabel Rekap)"):
    st.subheader("Data Absensi Seluruh Siswa")
    df_all = pd.DataFrame(st.session_state.db).T
    
    # Mengatur urutan kolom agar lebih rapi
    df_all = df_all[['Gender', 'Hadir', 'Sakit', 'Izin', 'Alfa']]
    
    # Menampilkan tabel dengan gaya yang bisa di-scroll
    st.dataframe(df_all, use_container_width=True)