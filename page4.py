"""
Page 4: Profil Tim — Anggota Kelompok 007
"""

import streamlit as st

# ── Custom CSS Bertema MBG (Hijau Gizi & Kuning Hangat) ─────────
st.markdown(
    """
    <style>
    .mbg-banner {
        background: linear-gradient(135deg, #1b5e20 0%, #2e7d32 60%, #43a047 100%);
        padding: 1.6rem 2rem;
        border-radius: 14px;
        color: #ffffff;
        margin-bottom: 1.5rem;
        border-left: 8px solid #fbc02d;
    }
    .mbg-banner h1 {
        color: #ffffff !important;
        margin: 0 0 0.3rem 0;
        font-size: 1.9rem;
    }
    .mbg-banner p {
        color: #e8f5e9;
        margin: 0;
        font-size: 1rem;
    }
    .member-card {
        background-color: #f9fbf9;
        border: 1px solid #dcedc8;
        border-top: 5px solid #2e7d32;
        border-radius: 12px;
        padding: 1.3rem;
        height: 100%;
        box-shadow: 0 2px 6px rgba(0,0,0,0.04);
    }
    .role-badge {
        display: inline-block;
        background-color: #fff8e1;
        color: #e65100;
        border: 1px solid #ffe082;
        padding: 0.2rem 0.65rem;
        border-radius: 20px;
        font-size: 0.82rem;
        font-weight: 600;
        margin-bottom: 0.8rem;
    }
    .tool-tag {
        display: inline-block;
        background-color: #e8f5e9;
        color: #1b5e20;
        padding: 0.15rem 0.55rem;
        border-radius: 6px;
        font-size: 0.78rem;
        font-weight: 600;
        margin-right: 4px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Header Banner ──────────────────────────────────────────────
st.markdown(
    """
    <div class="mbg-banner">
        <h1>🥗 Profil Tim — Kelompok 007</h1>
        <p>Tim Pengembang Dashboard Analisis Program Makan Bergizi Gratis (MBG) Indonesia 2026</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Team Members ───────────────────────────────────────────────
col1, col2, col3 = st.columns(3, gap="medium")

with col1:
    st.markdown(
        """
        <div class="member-card">
            <h3>🧑‍💻 Danang</h3>
            <div class="role-badge">📊 Data Analyst & Backend</div>
            <p><strong>Kontribusi Utama:</strong></p>
            <ul>
                <li>Pengolahan & pembersihan dataset MBG</li>
                <li>Pengembangan halaman Data Explorer</li>
                <li>Analisis statistik deskriptif</li>
            </ul>
            <div style="margin-top: 0.8rem;">
                <span class="tool-tag">Python</span>
                <span class="tool-tag">Pandas</span>
                <span class="tool-tag">Git</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col2:
    st.markdown(
        """
        <div class="member-card">
            <h3>👩‍💻 Nurul</h3>
            <div class="role-badge">🧭 Project Lead & Frontend</div>
            <p><strong>Kontribusi Utama:</strong></p>
            <ul>
                <li>Inisialisasi repository GitHub</li>
                <li>Pengembangan halaman Beranda & Dashboard</li>
                <li>Desain layout & navigasi aplikasi</li>
            </ul>
            <div style="margin-top: 0.8rem;">
                <span class="tool-tag">Streamlit</span>
                <span class="tool-tag">Plotly</span>
                <span class="tool-tag">GitHub</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col3:
    st.markdown(
        """
        <div class="member-card">
            <h3>👩‍💻 Diyah</h3>
            <div class="role-badge">📈 Visualization Specialist</div>
            <p><strong>Kontribusi Utama:</strong></p>
            <ul>
                <li>Perancangan visualisasi data interaktif</li>
                <li>Pengembangan halaman Visualisasi</li>
                <li>Deployment ke Streamlit Cloud</li>
            </ul>
            <div style="margin-top: 0.8rem;">
                <span class="tool-tag">Plotly</span>
                <span class="tool-tag">Matplotlib</span>
                <span class="tool-tag">Streamlit Cloud</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("<br>", unsafe_allow_html=True)

# ── Project Info ───────────────────────────────────────────────
st.subheader("🍱 Informasi Proyek & Cakupan Data")

info_col1, info_col2 = st.columns([2, 1], gap="medium")

with info_col1:
    st.markdown(
        """
| Komponen | Keterangan |
| :--- | :--- |
| **Mata Kuliah** | Big Data Analisis (ELA6105) |
| **Kelompok** | Kelompok 007 — Semester Ganjil 2026/2027 |
| **Fokus Program** | Evaluasi Distribusi, Biaya, Nutrisi & Serapan Lokal MBG |
| **Repository** | [github.com/nurulqurannn/Big-Data-Kuy](https://github.com/nurulqurannn/Big-Data-Kuy) |
        """
    )

with info_col2:
    st.info(
        "**Skala Dataset MBG 2026**\n\n"
        "• **13.000** titik distribusi\n"
        "• **38** provinsi tercakup\n"
        "• **4** tier kepatuhan BGN"
    )

st.markdown("---")

# ── Tech Stack ─────────────────────────────────────────────────
st.subheader("🛠️ Ekosistem Teknologi")

col_t1, col_t2, col_t3, col_t4 = st.columns(4)

with col_t1:
    with st.container(border=True):
        st.markdown("**🐍 Python**\n\nPengolahan data tabular dan logika analitik.")

with col_t2:
    with st.container(border=True):
        st.markdown("**📊 Plotly**\n\nGrafik interaktif distribusi, biaya, dan nutrisi.")

with col_t3:
    with st.container(border=True):
        st.markdown("**🌊 Streamlit**\n\nAntarmuka web dashboard multi-halaman.")

with col_t4:
    with st.container(border=True):
        st.markdown("**🐙 GitHub**\n\nKolaborasi kode sumber dan versi proyek tim.")

st.markdown("---")
st.caption("🥗 © 2026 Kelompok 007 — Dashboard Analisis Program Makan Bergizi Gratis (MBG)")
