import streamlit as st
import urllib.parse

# Sayfa Ayarları
st.set_page_config(page_title="Fiyat Radarı | Pro", page_icon="🎯", layout="wide")

# --- MOBİL UYUMLU VE MERKEZİ TASARIM ---
st.markdown("""
    <style>
    /* Arka Plan */
    .stApp {
        background-color: #0E1117;
        background-image: radial-gradient(circle at 50% 50%, #1e3a8a 0%, #0E1117 100%);
    }

    /* Başlık ve Merkeze Alma */
    .main-header {
        text-align: center;
        padding-top: 50px;
        padding-bottom: 20px;
    }

    .hero-text {
        font-family: 'Inter', sans-serif;
        background: linear-gradient(to right, #60A5FA, #A78BFA);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 50px;
        font-weight: 900;
        margin-bottom: 0px;
    }

    /* Arama Kutusu Stili */
    .stTextInput > div > div > input {
        background-color: rgba(255, 255, 255, 0.05) !important;
        color: white !important;
        border: 2px solid #60A5FA !important;
        border-radius: 15px !important;
        height: 60px !important;
        font-size: 20px !important;
        text-align: center !important;
    }

    /* Mağaza Kartları */
    .store-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        padding: 20px;
        text-align: center;
        margin-bottom: 10px;
    }

    /* Butonlar */
    div.stButton > button {
        background: linear-gradient(135deg, #2563EB 0%, #7C3AED 100%);
        color: white;
        border: none;
        padding: 10px;
        border-radius: 10px;
        width: 100%;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

# --- ANA EKRAN ÜST KISIM ---
st.markdown('<div class="main-header"><p class="hero-text">FİYAT RADARI</p></div>', unsafe_allow_html=True)

# Arama Kutusunu Tam Ortaya Alıyoruz (3 sütun kullanarak orta sütuna koyuyoruz)
col_left, col_mid, col_right = st.columns([1, 2, 1])

with col_mid:
    # Telefonlarda ilk görünecek yer burası
    search_query = st.text_input("", placeholder="🔍 Ürün adını buraya yazın...", key="main_search")
    st.markdown("<p style='text-align:center; color:#8B949E;'>Trendyol, Amazon, Hepsiburada ve daha fazlası...</p>",
                unsafe_allow_html=True)

st.divider()

# --- SONUÇLAR ---
if search_query:
    encoded_query = urllib.parse.quote(search_query)

    stores = {
        "Trendyol": f"https://www.trendyol.com/sr?q={encoded_query}",
        "Hepsiburada": f"https://www.hepsiburada.com/ara?q={encoded_query}",
        "Amazon TR": f"https://www.amazon.com.tr/s?k={encoded_query}",
        "N11": f"https://www.n11.com/arama?q={encoded_query}",
        "Pazarama": f"https://www.pazarama.com/arama?q={encoded_query}",
        "Çiçeksepeti": f"https://www.ciceksepeti.com/arama?query={encoded_query}",
        "Akakçe": f"https://www.akakce.com/arama/?q={encoded_query}",
        "Cimri": f"https://www.cimri.com/arama?q={encoded_query}"
    }

    # Mobil uyumlu görünüm (Telefonlarda alt alta, PC'de yan yana)
    # Streamlit otomatik olarak sütunları mobilde alt alta getirir.
    cols = st.columns(2 if st.session_state.get('is_mobile') else 4)

    # PC/Mobil ayrımı yerine genel 4 sütun (mobilde otomatik alt alta iner)
    cols = st.columns(4)
    store_names = list(stores.keys())

    for i, name in enumerate(store_names):
        with cols[i % 4]:
            st.markdown(f'<div class="store-card"><b>{name}</b></div>', unsafe_allow_html=True)
            st.link_button(f"Fiyatı Gör", stores[name], use_container_width=True)
            st.write("")

else:
    # Arama yapılmadığında gösterilecek bilgi kartları
    c1, c2, c3 = st.columns(3)
    with c1:
        st.info("🚀 **Hızlı:** Tek tıkla 8 mağaza.")
    with c2:
        st.success("💎 **Gerçek:** Fiyatlar manipüle edilmez.")
    with c3:
        st.warning("📱 **Mobil:** Her cihazda tam uyumlu.")

# Sayfa Altı
st.markdown("<br><p style='text-align: center; opacity: 0.5; font-size: 12px;'>Fiyat Radarı © 2026</p>",
            unsafe_allow_html=True)