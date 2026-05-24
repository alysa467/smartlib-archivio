import streamlit as st

# DATABASE BUKU
database_buku = [
    "Harry Potter",
    "Atomic Habits",
    "Laskar Pelangi",
    "Bumi",
    "Python Dasar",
    "The Hobbit",
    "Dilan 1990",
    "Naruto",
    "One Piece",
    "Sherlock Holmes"
]

# SESSION STATE
if "keranjang" not in st.session_state:
    st.session_state.keranjang = []

# JUDUL APP
st.title("📚 SmartLib Archivio")
st.subheader("Sistem Pencarian Buku Digital")

# INPUT USER
buku_kamu = st.text_input("Masukkan kata kunci buku:")

# TOMBOL CARI
if st.button("Cari Buku"):

    # CEK BATAS PINJAMAN
    if len(st.session_state.keranjang) >= 3:
        st.error("Pencarian dihentikan. Batas pinjaman tercapai.")
    
    else:

        ketemu = False

        # LOOPING DATABASE
        for buku in database_buku:

            # JIKA BUKU DITEMUKAN
            if buku.lower() == buku_kamu.lower():
                ketemu = True

                st.success("Buku ditemukan!")
                st.write(f"📖 Judul Buku: {buku}")

                # TAMBAH KE KERANJANG
                st.session_state.keranjang.append(buku)

                st.info("Buku ditambahkan ke keranjang.")
                st.warning("Pencarian berhenti segera.")

                # BREAK SESUAI NARASI
                break

        # JIKA TIDAK DITEMUKAN
        if ketemu == False:
            st.error("Buku tidak ditemukan.")

# TAMPILKAN KERANJANG
st.subheader("🛒 Keranjang Pinjaman")

if len(st.session_state.keranjang) == 0:
    st.write("Belum ada buku dipinjam.")
else:
    for item in st.session_state.keranjang:
        st.write(f"✅ {item}")

st.write(f"Total Buku Dipinjam: {len(st.session_state.keranjang)}/3")