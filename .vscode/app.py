import streamlit as st
from cryptography.fernet import Fernet
import base64
import os

# --- Konfigurasi Halaman (untuk tampilan yang lebih baik) ---
st.set_page_config(
    page_title="AES Encryptor",
    page_icon="🔒",
    layout="wide", # Menggunakan layout lebar
    initial_sidebar_state="collapsed"
    
)

# --- Fungsi Inti Enkripsi dan Dekripsi (Tidak Berubah) ---

def generate_key_and_encrypt(data):
    """Menghasilkan kunci baru, mengenkripsi data, dan mengembalikan kunci & ciphertext."""
    key = Fernet.generate_key()
    f = Fernet(key)
    try:
        token = f.encrypt(data.encode())
        return key.decode(), token.decode()
    except Exception as e:
        st.error(f"Error saat enkripsi: {e}")
        return None, None

def decrypt_data(key, token):
    """Mendekripsi data menggunakan kunci yang diberikan."""
    try:
        f = Fernet(key.encode())
        decrypted_data = f.decrypt(token.encode())
        return decrypted_data.decode()
    except Exception as e:
        st.error(f"❌ Error Dekripsi: Pastikan Kunci dan Teks Terenkripsi sudah benar.")
        return None

st.markdown("""
    <style>
    .big-font {
        font-size:30px !important;
        font-weight: bold;
        color: #0E7F87; 
    }
    .stCode {
        background-color: #f0f2f6; /* Latar belakang untuk code block */
        border-radius: 20px;
        border: 1px solid #ddd;
    }
    </style>
    """, unsafe_allow_html=True)

st.markdown('<p class="big-font">🔐 AES Enkripsi & Dekripsi Data</p>', unsafe_allow_html=True)
st.markdown("Aplikasi ini menggunakan Algoritma Enkripsi **AES 128-bit** yang aman melalui library **Fernet**.")
st.markdown("---")

# Tab untuk Enkripsi dan Dekripsi
tab1, tab2 = st.tabs(["🔒 ENKRIPSI DATA BARU", "🔓 DEKRIPSI DATA TERENKRIPSI"])

# --- TAB ENKRIPSI ---
with tab1:
    st.subheader("📝 Plaintext ke Ciphertext")
    col_text, col_button = st.columns([3, 1])

    with col_text:
        plaintext = st.text_area("Masukkan Teks yang Ingin Dienkripsi:", height=150, key="plain_input")
    
    with col_button:
        st.markdown("<br>", unsafe_allow_html=True) # Jarak agar tombol sejajar
        if st.button("🚀 Enkripsi Sekarang", key="encrypt_btn", use_container_width=True):
            if plaintext:
                with st.spinner('Memproses enkripsi dengan AES...'):
                    # Kunci dan ciphertext dihasilkan
                    generated_key, ciphertext = generate_key_and_encrypt(plaintext)
                
                if generated_key and ciphertext:
                    st.success("🎉 **ENKRIPSI BERHASIL!** Data Anda kini aman.")
                    st.balloons() # Animasi Balon saat berhasil
                    
                    st.markdown("### Hasil Enkripsi")
                    
                    st.caption("🔑 **Kunci Rahasia (Key):** *Wajib disimpan dengan aman! Digunakan untuk dekripsi.*")
                    st.code(generated_key, language='text')
                    
                    # Kolom untuk tombol unduh
                    col_key_download, col_cipher_download = st.columns(2)
                    
                    with col_key_download:
                        st.download_button(
                            label="⬇️ Unduh Kunci (secret_key.txt)",
                            data=generated_key,
                            file_name="secret_key.txt",
                            mime="text/plain",
                            use_container_width=True
                        )
                    
                    st.caption("📜 **Teks Terenkripsi (Ciphertext):**")
                    st.code(ciphertext, language='text')
                    
                    with col_cipher_download:
                         st.download_button(
                            label="⬇️ Unduh Ciphertext (ciphertext.txt)",
                            data=ciphertext,
                            file_name="ciphertext.txt",
                            mime="text/plain",
                            use_container_width=True
                        )
            else:
                st.warning("Silakan masukkan teks sebelum menekan tombol Enkripsi.")

# --- TAB DEKRIPSI ---
with tab2:
    st.subheader("🔓 Ciphertext ke Plaintext")
    
    cipher_key = st.text_input("🔑 Masukkan Kunci Rahasia (Key):", key="key_input")
    cipher_text = st.text_area("📜 Masukkan Teks Terenkripsi (Ciphertext):", height=150, key="cipher_input")
    
    if st.button("🔑 Dekripsi Data", key="decrypt_btn", use_container_width=True):
        if cipher_key and cipher_text:
            with st.spinner('Memproses dekripsi...'):
                decrypted_text = decrypt_data(cipher_key, cipher_text)
            
            if decrypted_text:
                st.balloons() # Animasi Balon
                st.success("✅ **DEKRIPSI BERHASIL!** Teks asli telah ditemukan.")
                st.markdown("### Teks Asli (Plaintext):")
                st.code(decrypted_text, language='text')
            else:
                # Error sudah ditangani di fungsi decrypt_data
                pass 
        else:
            st.warning("Mohon masukkan Kunci dan Teks Terenkripsi untuk dekripsi.")