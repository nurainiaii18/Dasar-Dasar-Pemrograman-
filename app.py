import streamlit as st
import pandas as pd

# Membuat tampilan halaman lebih lebar dan rapi
st.set_page_config(page_title="Dashboard Tiket Bioskop", layout="wide")

st.title("🎬 Dashboard Penjualan Tiket Bioskop")

# Unggah file CSV di sidebar
file = st.sidebar.file_uploader("Unggah CSV", type="csv")

if file is not None:
    df = pd.read_csv(file)
    
    # Filter Genre dengan tambahan opsi "Semua"
    daftar_genre = ["Semua"] + list(df["genre"].unique())
    genre = st.sidebar.selectbox("Genre", daftar_genre)
    
    # Menyaring data berdasarkan pilihan genre
    if genre == "Semua":
        data = df.copy()
    else:
        data = df[df["genre"] == genre].copy()

    # Mengatur ulang nomor urut agar rapi mulai dari 1
    data.index = range(1, len(data) + 1)

    # Menampilkan 2 Metric utama
    kol1, kol2 = st.columns(2)
    kol1.metric("Total tiket terjual", f"{data['tiket_terjual'].sum()} Tiket")
    rata = round(data["tiket_terjual"].mean(), 1)
    kol2.metric("Rata-rata tiket", f"{rata} Tiket")

    # Membagi tampilan menjadi Tab Tabel dan Tab Grafik
    tab1, tab2 = st.tabs(["📋 Tabel", "📊 Grafik"])
    
    # Menghitung tinggi tabel otomatis agar tampil penuh tanpa scroll
    tinggi_tabel = (len(data) + 1) * 35 + 3
    tab1.dataframe(data, height=tinggi_tabel, width="stretch")
    
    # Menampilkan grafik batang
    tab2.bar_chart(data, x="judul_film", y="tiket_terjual")

else:
    st.info("Silakan unggah file CSV melalui sidebar (kolom: hari, judul_film, genre, studio, tiket_terjual).")
