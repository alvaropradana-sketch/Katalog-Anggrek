import streamlit as st
import pandas as pd
import os

# =========================
# KONFIGURASI HALAMAN
# =========================
st.set_page_config(page_title="Katalog Anggrek", layout="wide")

# =========================
# DATA CARA PERAWATAN (Manual di Kode)
# =========================
cara_perawatan = {
    "Anggrek Bulan": "Siram 2x seminggu, hindari sinar matahari langsung, dan beri pupuk khusus anggrek setiap 2 minggu.",
    "Anggrek Golden tiger": "Merawat anggrek Cymbidium agar subur dan rajin berbunga memerlukan lingkungan sejuk dengan cahaya terang tapi tidak langsung (belang-belang). Gunakan media tanam berpori (campuran kulit kayu, perlit, gambut). Jaga kelembaban media secara konsisten, siram saat media agak kering, dan beri pupuk secara teratur, terutama selama masa pertumbuhan. ",
}

# =========================
# BANNER
# =========================
if os.path.exists("anggrekku.jpg"):
    st.image("anggrekku.jpg", use_container_width=True)

st.title("🌸 Koleksi Anggrek Berdasarkan Kategori")
st.divider()

# =========================
# DATA KATALOG
# =========================
try:
    if os.path.exists("data_anggrek1.csv"):

        df = pd.read_csv("data_anggrek1.csv")
        df = df.dropna(subset=["foto"])

        daftar_kategori = df["kategori"].unique()

        for kat in daftar_kategori:
            st.header(f"🌺 Anggrek Jenis {kat.capitalize()}")
            data_per_kat = df[df["kategori"] == kat]

            cols = st.columns(4)

            for index, row in data_per_kat.reset_index().iterrows():
                nama_foto = str(row["foto"]).strip()

                with cols[index % 4]:
                    if os.path.exists(nama_foto):
                        st.image(nama_foto, use_container_width=True)
                        st.subheader(row["nama"])

                        # Harga & Status
                        st.markdown(f"### **Rp {row['harga']:,}**")
                        st.markdown(f"**Status:** {row['status']}")

                        # Cara Perawatan (Manual dari Dictionary)
                        with st.expander("🌿 Cara Perawatan"):
                            nama_bunga = row["nama"]
                            if nama_bunga in cara_perawatan:
                                st.write(cara_perawatan[nama_bunga])
                            else:
                                st.write("Cara perawatan belum tersedia.")

                    else:
                        st.warning(f"Foto {nama_foto} tidak ditemukan")

            st.divider()

    else:
        st.error("File 'data_anggrek1.csv' tidak ditemukan!")

except Exception as e:
    st.error(f"Terjadi kesalahan: {e}")

# =========================
# FOOTER / KONTAK
# =========================
st.write("")
st.write("")
st.divider()

st.subheader("📞 Hubungi Kami")
col_info1, col_info2 = st.columns(2)

with col_info1:
    st.markdown("""
    **Alamat Galeri:**  
    Jl. C. Simanjuntak No.60, Terban, Kec. Gondokusuman, 
    Kota Yogyakarta, 
    Daerah Istimewa Yogyakarta 55223
    """)

with col_info2:
    no_hp = "6289652994616"
    pesan_wa = "Halo, saya tertarik memesan anggrek di katalog Anda."
    link_wa = f"https://wa.me/{no_hp}?text={pesan_wa.replace(' ', '%20')}"

    st.markdown("**WhatsApp:**")
    st.link_button("💬 Pesan Sekarang via WhatsApp", link_wa)

st.caption("© 2026 Toko Anggrek Digital - Semua Hak Dilindungi")
