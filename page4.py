"""
Page 4: Profil Tim — Anggota Kelompok 1
"""

import streamlit as st

# ── Custom CSS Halaman Profil Tim Bergaya Ilustrasi MBG 2026 ───
st.markdown(
    """
    <style>
    /* Hero Header Card dengan Siluet Monas & Langit Biru Cerah */
    .hero-mbg {
        position: relative;
        background: linear-gradient(120deg, #eef6ff 0%, #d8ecff 55%, #b8dcff 100%);
        border: 1px solid #cfe3fa;
        border-radius: 16px;
        padding: 1.8rem 2.2rem;
        margin-bottom: 1.2rem;
        overflow: hidden;
        box-shadow: 0 4px 14px rgba(11, 36, 71, 0.06);
    }
    .hero-flex {
        display: flex;
        align-items: flex-start;
        gap: 1.1rem;
        position: relative;
        z-index: 2;
    }
    .hero-icon-circle {
        flex-shrink: 0;
        width: 58px;
        height: 58px;
        border-radius: 50%;
        background: #fef3c7;
        border: 2px solid #f59e0b;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.75rem;
        box-shadow: 0 3px 8px rgba(245, 158, 11, 0.22);
    }
    .hero-title {
        color: #0b2447 !important;
        font-size: 1.95rem;
        font-weight: 800;
        line-height: 1.2;
        margin: 0 0 0.35rem 0;
    }
    .hero-subtitle {
        color: #1e3a5f;
        font-size: 1.02rem;
        font-weight: 700;
        margin: 0 0 0.25rem 0;
    }
    .hero-desc {
        color: #475569;
        font-size: 0.9rem;
        margin: 0 0 0.8rem 0;
        max-width: 720px;
    }
    .hero-accent-line {
        width: 90px;
        height: 4px;
        border-radius: 4px;
        background: linear-gradient(90deg, #f59e0b 0%, #1d4ed8 100%);
    }
    .hero-skyline {
        position: absolute;
        right: 18px;
        bottom: -4px;
        opacity: 0.26;
        pointer-events: none;
        z-index: 1;
    }

    /* 4 KPI Summary Cards (Gaya Ilustrasi) */
    .kpi-card {
        background: #ffffff;
        border-radius: 14px;
        padding: 1rem 1.15rem;
        border: 1px solid #e2e8f0;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
        display: flex;
        align-items: center;
        gap: 0.85rem;
        height: 100%;
    }
    .kpi-blue   { background: linear-gradient(135deg, #ffffff 60%, #eff6ff 100%); border-color: #dbeafe; }
    .kpi-amber  { background: linear-gradient(135deg, #ffffff 60%, #fffbeb 100%); border-color: #fef3c7; }
    .kpi-green  { background: linear-gradient(135deg, #ffffff 60%, #f0fdf4 100%); border-color: #dcfce7; }
    .kpi-rose   { background: linear-gradient(135deg, #ffffff 60%, #fff1f2 100%); border-color: #ffe4e6; }

    .kpi-icon {
        width: 44px;
        height: 44px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.3rem;
        flex-shrink: 0;
    }
    .kpi-value {
        font-size: 1.45rem;
        font-weight: 800;
        color: #0f172a;
        line-height: 1.15;
    }
    .kpi-label {
        font-size: 0.82rem;
        color: #64748b;
        font-weight: 600;
    }

    /* Banner Kampanye Merah-Putih & Nusantara */
    .campaign-banner {
        position: relative;
        background: linear-gradient(105deg, #e0f2fe 0%, #bae6fd 50%, #7dd3fc 100%);
        border: 1px solid #bae6fd;
        border-radius: 16px;
        padding: 1.4rem 2rem;
        margin: 1.1rem 0 1.4rem 0;
        overflow: hidden;
        box-shadow: 0 4px 12px rgba(14, 116, 144, 0.08);
    }
    .ribbon-id {
        position: absolute;
        top: 0;
        left: 0;
        width: 140px;
        height: 14px;
        background: linear-gradient(180deg, #dc2626 50%, #ffffff 50%);
        border-bottom-right-radius: 12px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.08);
    }
    .campaign-title {
        color: #0b2447;
        font-size: 1.55rem;
        font-weight: 900;
        font-style: italic;
        margin: 0.2rem 0 0.45rem 0;
    }
    .campaign-pill {
        display: inline-block;
        background: #facc15;
        color: #0b2447;
        font-weight: 800;
        font-size: 0.86rem;
        padding: 0.3rem 1rem;
        border-radius: 999px;
        box-shadow: 0 2px 6px rgba(202, 138, 4, 0.25);
    }

    /* Kartu Profil Anggota Tim */
    .team-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-top: 5px solid #0b2447;
        border-radius: 14px;
        padding: 1.35rem;
        height: 100%;
        box-shadow: 0 3px 10px rgba(15, 23, 42, 0.04);
    }
    .team-role {
        display: inline-block;
        background: #eff6ff;
        color: #1d4ed8;
        border: 1px solid #bfdbfe;
        border-radius: 999px;
        padding: 0.2rem 0.7rem;
        font-size: 0.8rem;
        font-weight: 700;
        margin-bottom: 0.75rem;
    }
    .stack-chip {
        display: inline-block;
        background: #fef3c7;
        color: #92400e;
        border: 1px solid #fde68a;
        border-radius: 6px;
        padding: 0.15rem 0.55rem;
        font-size: 0.76rem;
        font-weight: 700;
        margin-right: 4px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── 1. Hero Header Banner ──────────────────────────────────────
st.markdown(
    """
    <div class="hero-mbg">
        <div class="hero-flex">
            <div class="hero-icon-circle">🍴</div>
            <div>
                <div class="hero-title">Profil Tim — Kelompok 1<br>Program Makan Bergizi Gratis (MBG) 2026</div>
                <div class="hero-subtitle">Tim Pengembang Dashboard Analisis Distribusi Makanan Bergizi Gratis Nasional Indonesia 2026</div>
                <div class="hero-desc">
                    Menyajikan analisis komprehensif terhadap 13.000 titik distribusi di 38 provinsi seluruh Indonesia,
                    disusun untuk memenuhi tugas Praktikum Analisa Big Data Ekonomika (ELA6105).
                </div>
                <div class="hero-accent-line"></div>
            </div>
        </div>
        <svg class="hero-skyline" width="260" height="145" viewBox="0 0 260 145" fill="none" xmlns="http://www.w3.org/2000/svg">
            <rect x="20" y="65" width="22" height="80" fill="#1e3a8a"/>
            <rect x="48" y="45" width="28" height="100" fill="#1d4ed8"/>
            <rect x="84" y="75" width="24" height="70" fill="#2563eb"/>
            <rect x="190" y="55" width="26" height="90" fill="#1e3a8a"/>
            <rect x="222" y="70" width="22" height="75" fill="#1d4ed8"/>
            <!-- Siluet Tugu Monas -->
            <polygon points="145,18 150,18 153,108 142,108" fill="#0b2447"/>
            <polygon points="130,108 165,108 172,122 123,122" fill="#1e3a8a"/>
            <rect x="135" y="122" width="25" height="23" fill="#0b2447"/>
            <circle cx="147.5" cy="13" r="4.5" fill="#f59e0b"/>
        </svg>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── 2. 4 Kartu Sorotan Program & Tim ───────────────────────────
k1, k2, k3, k4 = st.columns(4, gap="medium")

with k1:
    st.markdown(
        """
        <div class="kpi-card kpi-blue">
            <div class="kpi-icon" style="background:#dbeafe; color:#1d4ed8;">👥</div>
            <div>
                <div class="kpi-value">13.000</div>
                <div class="kpi-label">Titik Distribusi</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with k2:
    st.markdown(
        """
        <div class="kpi-card kpi-amber">
            <div class="kpi-icon" style="background:#fef3c7; color:#d97706;">📍</div>
            <div>
                <div class="kpi-value">38</div>
                <div class="kpi-label">Provinsi Tercakup</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with k3:
    st.markdown(
        """
        <div class="kpi-card kpi-green">
            <div class="kpi-icon" style="background:#dcfce7; color:#15803d;">🍱</div>
            <div>
                <div class="kpi-value">100%</div>
                <div class="kpi-label">Cakupan Analisis</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with k4:
    st.markdown(
        """
        <div class="kpi-card kpi-rose">
            <div class="kpi-icon" style="background:#ffe4e6; color:#e11d48;">❤️</div>
            <div>
                <div class="kpi-value" style="font-size:1.15rem;">Generasi Sehat</div>
                <div class="kpi-label">Indonesia Kuat</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ── 3. Banner Kampanye MBG 2026 ────────────────────────────────
st.markdown(
    """
    <div class="campaign-banner">
        <div class="ribbon-id"></div>
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:1rem;">
            <div>
                <div class="campaign-title">Program Makan Bergizi Gratis 2026</div>
                <div class="campaign-pill">Mencetak Generasi Emas Indonesia • Kelompok 1</div>
            </div>
            <div style="font-size:2.3rem; letter-spacing:6px;">
                🧒🍱👧🍱👦🗺️
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── 4. Kartu Anggota Kelompok 1 ──────────────────────────────
st.subheader("👨‍💻 Anggota Pengembang — Kelompok 1")

c1, c2, c3 = st.columns(3, gap="medium")

with c1:
    st.markdown(
        """
        <div class="team-card">
            <h3 style="margin-top:0; color:#0b2447;">🧑‍💻 Danang</h3>
            <div class="team-role">Data Analyst &amp; Backend Developer</div>
            <p style="margin-bottom:0.4rem; font-weight:700; color:#334155;">Kontribusi:</p>
            <ul style="color:#475569; padding-left:1.2rem;">
                <li>Pengolahan dan pembersihan dataset MBG</li>
                <li>Pengembangan halaman Data Explorer</li>
                <li>Analisis statistik deskriptif</li>
            </ul>
            <div style="margin-top:0.8rem;">
                <span class="stack-chip">Python</span>
                <span class="stack-chip">Pandas</span>
                <span class="stack-chip">Git</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with c2:
    st.markdown(
        """
        <div class="team-card" style="border-top-color:#1d4ed8;">
            <h3 style="margin-top:0; color:#0b2447;">👩‍💻 Nurul</h3>
            <div class="team-role">Project Lead &amp; Frontend Developer</div>
            <p style="margin-bottom:0.4rem; font-weight:700; color:#334155;">Kontribusi:</p>
            <ul style="color:#475569; padding-left:1.2rem;">
                <li>Inisialisasi repository GitHub</li>
                <li>Pengembangan halaman Beranda &amp; Dashboard</li>
                <li>Desain layout dan navigasi aplikasi</li>
            </ul>
            <div style="margin-top:0.8rem;">
                <span class="stack-chip">Streamlit</span>
                <span class="stack-chip">Plotly</span>
                <span class="stack-chip">GitHub</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with c3:
    st.markdown(
        """
        <div class="team-card" style="border-top-color:#f59e0b;">
            <h3 style="margin-top:0; color:#0b2447;">👩‍💻 Diyah</h3>
            <div class="team-role">Visualization Specialist</div>
            <p style="margin-bottom:0.4rem; font-weight:700; color:#334155;">Kontribusi:</p>
            <ul style="color:#475569; padding-left:1.2rem;">
                <li>Perancangan visualisasi data interaktif</li>
                <li>Pengembangan halaman Visualisasi</li>
                <li>Deployment ke Streamlit Cloud</li>
            </ul>
            <div style="margin-top:0.8rem;">
                <span class="stack-chip">Plotly</span>
                <span class="stack-chip">Matplotlib</span>
                <span class="stack-chip">Streamlit Cloud</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("<br>", unsafe_allow_html=True)

# ── 5. Informasi Proyek & Ekosistem Teknologi ──────────────────
st.subheader("📋 Ringkasan Proyek & Teknologi")

info_left, info_right = st.columns([3, 2], gap="medium")

with info_left:
    st.markdown(
        """
| Item | Detail |
| :--- | :--- |
| **Mata Kuliah** | Praktikum Analisa Big Data Ekonomika (ELA6105) |
| **Kelompok / Semester** | Kelompok 1 — Ganjil 2026/2027 |
| **Dataset** | Distribusi Program Makan Bergizi Gratis (MBG) Indonesia 2026 |
| **Cakupan Data** | 13.000 titik distribusi di 38 provinsi |
| **Repository GitHub** | [github.com/nurulqurannn/Big-Data-Kuy](https://github.com/nurulqurannn/Big-Data-Kuy) |
        """
    )

with info_right:
    t1, t2 = st.columns(2)
    with t1:
        with st.container(border=True):
            st.markdown("**🐍 Python**\n\nPengolahan data & pemodelan analitik.")
        with st.container(border=True):
            st.markdown("**🌊 Streamlit**\n\nAntarmuka dashboard interaktif.")
    with t2:
        with st.container(border=True):
            st.markdown("**📊 Plotly**\n\nGrafik interaktif distribusi & gizi.")
        with st.container(border=True):
            st.markdown("**🐙 GitHub**\n\nKolaborasi kode & version control.")

st.markdown("---")
st.caption("© 2026 Kelompok 1 — Dashboard Program Makan Bergizi Gratis (MBG) Indonesia")