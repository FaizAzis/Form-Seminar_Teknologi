import pandas as pd
import streamlit as st

st.title("Form Pendaftaran Seminar Teknologi")
st.write("Lengkapi data di bawah ini, lalu tekan daftar")

if "peserta" not in st.session_state:
    st.session_state.peserta = []

with st.form("form_seminar"):
    nama = st.text_input("Nama Lengkap")
    nim = st.text_input("NIM")
    email = st.text_input("Email")
    prodi = st.selectbox("Program Studi", [
        "Sistem Informasi",
        "Teknik Informatika",
        "Manajemen Informatika",
    ])
    semester = st.number_input("Semester", min_value=1, max_value=14, step=1)
    gender = st.radio("Jenis Kelamin", ["Laki-laki", "Perempuan"])
    sesi = st.multiselect("Sesi yang diikuti", [
        "Sesi 1: AI untuk Pemula",
        "Sesi 2: Web Development",
        "Sesi 3: Data Science",
    ])
    alasan = st.text_area("Alasan mengikuti seminar")
    setuju = st.checkbox("Saya menyetujui syarat dan ketentuan")
    daftar = st.form_submit_button("Daftar")

if daftar:
    errors = []
    if not nama.strip():
        errors.append("Nama lengkap harus diisi.")
    if not (nim.isdigit() and len(nim) == 10):
        errors.append("NIM harus berupa 10 digit angka.")
    if "@" not in email or "." not in email:
        errors.append("Email harus mengandung '@' dan '.'.")
    if not sesi:
        errors.append("Pilih minimal satu sesi yang diikuti.")
    if not setuju:
        errors.append("Pernyataan data benar harus dicentang.")
    if errors:
        for pesan in errors:
            st.error(pesan)
    else:
        st.session_state.peserta.append({
            "Nama": nama,
            "NIM": nim,
            "Email": email,
            "Program Studi": prodi,
            "Semester": semester,
            "Jenis Kelamin": gender,
            "Sesi": sesi,
            "Alasan": alasan
        })
        st.success(f"Terima kasih {nama}, Anda berhasil mendaftar untuk seminar teknologi.")

st.subheader("Daftar Peserta Seminar")
if st.session_state.peserta:
    df = pd.DataFrame(st.session_state.peserta)
    st.dataframe(df)
    st.metric("Jumlah Pendaftar", len(df))
    st.download_button(
        "Unduh CSV",
        data=df.to_csv(index=False),
        file_name="daftar_peserta.csv",
        mime="text/csv"
    )
else:
    st.info("Belum ada peserta yang mendaftar.")