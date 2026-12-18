"""
Big-Data-Kuy — Dashboard Analisis Program Makan Bergizi Gratis (MBG) Indonesia 2026
Kelompok 1 • Mata Kuliah Praktikum Analisa Big Data Ekonomika
"""

import os
import streamlit as st

st.set_page_config(
    page_title="Dashboard MBG Indonesia 2026",
    page_icon="🍽️",
    layout="wide",
)

# ── Deteksi Otomatis File Logo Universitas Trisakti ─────────────
LOGO_CANDIDATES = [
    "logo_trisakti.png",
    "logo_trisakti.jpg",
    "logo_trisakti.jpeg",
    "trisakti.png",
    "trisakti.jpg",
    "logo.png",
    "logo.jpg",
]
logo_path = next((f for f in LOGO_CANDIDATES if os.path.exists(f)), None)

if logo_path:
    st.logo(logo_path, size="large")

# ── Global Custom CSS: Sidebar Navy, Logo Sejajar Kiri & Garuda ──
st.markdown(
    """
    <style>
    /* Latar utama aplikasi */
    .stApp {
        background-color: #f4f7fb;
    }

    /* Sidebar Navy Gelap */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0b2447 0%, #102e5a 84%, #b71c1c 96%, #ffffff 100%);
        border-right: 1px solid #1d3e6e;
    }

    /* Warna teks & ikon di dalam sidebar */
    [data-testid="stSidebar"] * {
        color: #f8fafc !important;
    }

    /* Area Logo Trisakti di Puncak Sidebar — Sejajar Kiri dengan Menu Beranda */
    [data-testid="stSidebarHeader"] {
        padding: 1rem 1rem 0.4rem 1.25rem !important;
        justify-content: space-between !important;
        align-items: center !important;
    }
    [data-testid="stSidebarHeader"] img {
        height: 68px !important;
        width: auto !important;
        margin-left: 0 !important;
        margin-right: auto !important;
        background-color: #ffffff;
        padding: 6px 10px;
        border-radius: 12px;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.25);
    }

    /* Item navigasi sidebar aktif & hover */
    [data-testid="stSidebarNav"] {
        padding-top: 0.4rem !important;
        border-top: 1px solid rgba(255, 255, 255, 0.16);
        margin-top: 0.4rem !important;
    }
    [data-testid="stSidebarNav"] a {
        border-radius: 10px;
        margin: 3px 10px;
        padding: 8px 12px;
        transition: all 0.2s ease;
    }
    [data-testid="stSidebarNav"] a:hover {
        background-color: rgba(255, 255, 255, 0.14) !important;
    }
    [data-testid="stSidebarNav"] a[aria-current="page"] {
        background: linear-gradient(90deg, #1d5ba8 0%, #2b6cb0 100%) !important;
        box-shadow: 0 3px 8px rgba(0, 0, 0, 0.22);
        font-weight: 700 !important;
    }

    /* Emblem Garuda & Identitas Program */
    .sidebar-garuda-box {
        text-align: center;
        padding: 0.5rem 0.4rem 0.75rem 0.4rem;
        border-bottom: 1px solid rgba(255, 255, 255, 0.18);
        margin-bottom: 0.65rem;
    }
    .sidebar-emblem {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 54px;
        height: 54px;
        border-radius: 50%;
        background: radial-gradient(circle, #ffd54f 0%, #f59e0b 100%);
        color: #0b2447 !important;
        font-size: 1.7rem;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.25);
        margin-bottom: 0.45rem;
    }
    .sidebar-brand-title {
        font-size: 1.02rem;
        font-weight: 800;
        line-height: 1.25;
        color: #ffffff !important;
        margin: 0;
    }
    .sidebar-brand-sub {
        font-size: 0.74rem;
        font-style: italic;
        color: #fde68a !important;
        margin-top: 0.25rem;
    }

    /* Kotak Info Bawah Sidebar */
    .sidebar-footer-card {
        background-color: rgba(255, 255, 255, 0.10);
        border: 1px solid rgba(255, 255, 255, 0.18);
        border-radius: 10px;
        padding: 0.75rem 0.85rem;
        margin-top: 0.5rem;
        font-size: 0.78rem;
    }
    .sidebar-slogan {
        text-align: center;
        font-weight: 700;
        font-style: italic;
        color: #fcd34d !important;
        font-size: 0.88rem;
        margin-top: 0.75rem;
        letter-spacing: 0.2px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

pages = [
    st.Page("page1.py", title="Beranda",       icon="🏠"),
    st.Page("page2.py", title="Data Explorer", icon="🔍"),
    st.Page("page3.py", title="Visualisasi",   icon="📊"),
    st.Page("page5.py", title="Peta Provinsi", icon="🗺️"),
    st.Page("page6.py", title="Temuan & Rekomendasi", icon="💡"),
    st.Page("page4.py", title="Profil Tim",    icon="👥"),
]

pg = st.navigation(pages, position="sidebar", expanded=True)

# --- Branding Garuda & Info Kelompok di Bawah Menu Navigasi ---
with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-garuda-box">
            <div class="sidebar-emblem">🦅</div>
            <div class="sidebar-brand-title">Program<br>Makan Bergizi Gratis</div>
            <div class="sidebar-brand-sub">Bersama untuk Generasi Sehat Indonesia</div>
        </div>
        <div class="sidebar-footer-card">
            <div style="font-weight: 700; color: #fde68a !important; margin-bottom: 4px;">
                📁 Dashboard MBG 2026
            </div>
            <div style="color: #e2e8f0 !important; line-height: 1.35;">
                Analisis Gizi, Biaya &amp; Distribusi Nasional<br>
                <strong>Kelompok 1:</strong> Danang · Nurul · Diyah
            </div>
        </div>
        <div class="sidebar-slogan">
            Makan Bergizi,<br>Indonesia Maju
        </div>
        """,
        unsafe_allow_html=True,
    )

pg.run()
