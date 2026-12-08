"""
Big-Data-Kuy — Dashboard Analisis Program Makan Bergizi Gratis (MBG) Indonesia 2026
Kelompok 007 • Matakuliah Big Data Analisis
"""

import streamlit as st

st.set_page_config(
    page_title="Dashboard MBG Indonesia 2026",
    page_icon="🥗",
    layout="wide",
)

# Styling ringan untuk sidebar bertema MBG
st.markdown(
    """
    <style>
    [data-testid="stSidebar"] {
        background-color: #f4f9f4;
        border-right: 1px solid #dcedc8;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

pages = [
    st.Page("page1.py", title="Beranda",       icon="🏠"),
    st.Page("page2.py", title="Data Explorer", icon="🔍"),
    st.Page("page3.py", title="Visualisasi",   icon="📊"),
    st.Page("page4.py", title="Profil Tim",    icon="👥"),
]

pg = st.navigation(pages, position="sidebar", expanded=True)

# --- Sidebar branding ---
with st.sidebar:
    st.markdown("---")
    st.success(
        "🥗 **Dashboard MBG 2026**\n\n"
        "Analisis Gizi, Biaya & Distribusi Nasional\n\n"
        "👥 *Kelompok 007: Danang · Nurul · Diyah*"
    )

pg.run()
