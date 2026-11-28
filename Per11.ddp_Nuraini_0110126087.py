import streamlit as st

def hitung_total(harga, jumlah, diskon, bayar):
    subtotal = harga * jumlah
    total = subtotal - (subtotal * diskon / 100)
    kembali = bayar - total

    if bayar >= total:
        status = "Lunas"
    else:
        status = "Kurang"

    return {"subtotal": subtotal, "total": total, "kembali": kembali, "status": status}

st.title("🧋 Thai-min")

menu_list = ["Matcha", "Thaitea", "Butterscotch", "Milk Tea Boba"]
harga_dict = {"Matcha": 18000, "Thaitea": 15000, "Butterscotch": 20000, "Milk Tea Boba": 22000}
diskon_dict = {"Matcha": 10, "Thaitea": 5, "Butterscotch": 15, "Milk Tea Boba": 20}
kata_unik = {"Matcha": "HIJAU", "Thaitea": "SENJA", "Butterscotch": "KARAMEL", "Milk Tea Boba": "KENYAL"}

menu = st.selectbox("Menu", menu_list)
jumlah = st.number_input("Jumlah", min_value=1, value=1)
bayar = st.number_input("Bayar (Rp)", min_value=0, value=50000, step=5000)
aktifkan_promo = st.checkbox("Aktifkan Diskon Minuman", value=True)

# Loop untuk ambil harga, diskon, dan 1 kata unik minuman terpilih
harga = 0
diskon = 0
kode = ""
for m in menu_list:
    if m == menu:
        harga = harga_dict[m]
        kode = kata_unik[m]
        if aktifkan_promo:
            diskon = diskon_dict[m]
        else:
            diskon = 0

st.write(f"Kode Diskon: **{kode}** ({diskon}%)")

hasil = hitung_total(harga, jumlah, diskon, bayar)

st.metric("Total Bayar", f"Rp {hasil['total']:,.0f}", f"Kembali: Rp {hasil['kembali']:,.0f}")

if hasil["status"] == "Lunas":
    st.success(f"Pembayaran Lunas - Promo {kode}")
else:
    st.error("Uang Kurang")

st.bar_chart({"Subtotal": hasil["subtotal"], "Total Bayar": hasil["total"]})