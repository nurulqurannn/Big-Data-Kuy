"""
Page 2: Data Explorer — Tabel Interaktif dengan Filter + Analisis Regresi
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import statsmodels.api as sm
from statsmodels.stats.diagnostic import het_breuschpagan
from statsmodels.stats.outliers_influence import variance_inflation_factor

# ── Load data ──────────────────────────────────────────────────
FILE_PATH = "bigdata_kelompok.csv"

@st.cache_data
def load_data():
    return pd.read_csv(FILE_PATH)

df = load_data()

st.title("🔍 Data Explorer")
st.markdown("Jelajahi data distribusi MBG secara interaktif. Gunakan filter di sidebar untuk menyaring data.")

# ── Sidebar Filters ────────────────────────────────────────────
st.sidebar.markdown("### 🎛️ Filter Data")

# Province filter
all_provinces = sorted(df["province"].unique())
selected_provinces = st.sidebar.multiselect(
    "Provinsi",
    options=all_provinces,
    default=[],
    placeholder="Semua provinsi",
)

# Beneficiary category filter
all_beneficiaries = sorted(df["beneficiary_category"].unique())
selected_beneficiaries = st.sidebar.multiselect(
    "Kategori Penerima",
    options=all_beneficiaries,
    default=[],
    placeholder="Semua kategori",
)

# Compliance tier filter
all_tiers = sorted(df["bgn_program_compliance_tier"].unique())
selected_tiers = st.sidebar.multiselect(
    "Tier Kepatuhan",
    options=all_tiers,
    default=[],
    placeholder="Semua tier",
)

# Protein type filter
all_proteins = sorted(df["protein_type"].unique())
selected_proteins = st.sidebar.multiselect(
    "Jenis Protein",
    options=all_proteins,
    default=[],
    placeholder="Semua jenis",
)

# Regional cluster filter
all_clusters = sorted(df["regional_cluster"].unique())
selected_clusters = st.sidebar.multiselect(
    "Klaster Wilayah",
    options=all_clusters,
    default=[],
    placeholder="Semua klaster",
)

# ── Apply Filters ──────────────────────────────────────────────
filtered = df.copy()

if selected_provinces:
    filtered = filtered[filtered["province"].isin(selected_provinces)]
if selected_beneficiaries:
    filtered = filtered[filtered["beneficiary_category"].isin(selected_beneficiaries)]
if selected_tiers:
    filtered = filtered[filtered["bgn_program_compliance_tier"].isin(selected_tiers)]
if selected_proteins:
    filtered = filtered[filtered["protein_type"].isin(selected_proteins)]
if selected_clusters:
    filtered = filtered[filtered["regional_cluster"].isin(selected_clusters)]

# ── Summary of filter ─────────────────────────────────────────
st.markdown(f"**Menampilkan {len(filtered):,} dari {len(df):,} data** "
            f"({len(filtered)/len(df)*100:.1f}%)")

# ── Quick Stats for Filtered Data ──────────────────────────────
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric("Jumlah Data", f"{len(filtered):,}")
with col2:
    st.metric("Provinsi", f"{filtered['province'].nunique()}")
with col3:
    st.metric("Avg Biaya/Porsi", f"Rp{filtered['total_meal_cost_idr'].mean():,.0f}")
with col4:
    st.metric("Avg Kalori", f"{filtered['estimated_calories_kcal'].mean():,.0f} kkal")
with col5:
    st.metric("Avg Sisa Makanan", f"{filtered['plate_waste_percentage'].mean():.1f}%")

st.markdown("---")

# ══════════════════════════════════════════════════════════════════
# ── ANALISIS REGRESI ─────────────────────────────────────────────
# ══════════════════════════════════════════════════════════════════
st.header("📈 Analisis Regresi Linear Berganda")
st.markdown(
    "Analisis regresi untuk mengidentifikasi faktor-faktor yang berasosiasi "
    "dengan variabel kunci dalam program MBG. Data yang digunakan sesuai filter di atas."
)

# --- Opsi variabel kontrol ---
use_controls = st.checkbox(
    "Tambahkan variabel kontrol: kategori penerima & klaster wilayah (dummy)",
    value=True,
    help="Mengontrol perbedaan rata-rata antar kategori penerima dan antar klaster wilayah.",
)


# --- Helper function: regresi OLS (statsmodels) + uji diagnostik ---
def run_regression(title, description, hypothesis, y_col, y_label, x_cols, x_labels, data, note=None):
    """OLS dengan standard error robust (HC3), VIF, dan uji Breusch-Pagan."""

    st.subheader(title)
    st.markdown(f"**Deskripsi:** {description}")
    st.markdown(f"**Hipotesis:** _{hypothesis}_")
    if note:
        st.warning(note, icon="⚠️")

    control_cols = ["beneficiary_category", "regional_cluster"] if use_controls else []
    reg_data = data[x_cols + [y_col] + control_cols].dropna()

    X = reg_data[x_cols].astype(float)
    if control_cols:
        dummies = pd.get_dummies(reg_data[control_cols], drop_first=True, dtype=float)
        X = pd.concat([X, dummies], axis=1)
    # Buang kolom yang nilainya sama semua (bisa terjadi setelah difilter)
    X = X.loc[:, X.nunique() > 1]
    y = reg_data[y_col].astype(float)

    if len(reg_data) < max(30, 5 * (X.shape[1] + 1)):
        st.warning("Data terlalu sedikit untuk regresi. Coba longgarkan filter.")
        return
    Z = (X - X.mean()) / X.std()
    if y.nunique() < 2 or np.linalg.matrix_rank(Z.values) < X.shape[1]:
        st.warning("Model tidak bisa diestimasi pada data terfilter ini (kolinearitas sempurna).")
        return

    X_const = sm.add_constant(X)
    ols = sm.OLS(y, X_const).fit()
    model = ols.get_robustcov_results(cov_type="HC3")
    names = list(X_const.columns)
    params = pd.Series(model.params, index=names)
    pvals = pd.Series(model.pvalues, index=names)
    ci = pd.DataFrame(model.conf_int(), index=names)
    vif = {c: variance_inflation_factor(X_const.values, i)
           for i, c in enumerate(names) if c != "const"}
    bp_p = het_breuschpagan(ols.resid, X_const)[1]

    y_pred = ols.fittedvalues
    rmse = np.sqrt(np.mean((y - y_pred) ** 2))
    cv_rmse = rmse / y.mean() * 100 if y.mean() != 0 else 0

    # --- Ringkasan model ---
    met1, met2, met3, met4, met5 = st.columns(5)
    met1.metric("R²", f"{ols.rsquared:.4f}")
    met2.metric("Adjusted R²", f"{ols.rsquared_adj:.4f}")
    met3.metric("RMSE", f"{rmse:,.2f}")
    met4.metric("CV-RMSE", f"{cv_rmse:.2f}%")
    met5.metric("N Observasi", f"{len(y):,}")

    # --- Tabel koefisien ---
    label_map = dict(zip(x_cols, x_labels))
    main = [c for c in x_cols if c in X.columns]
    shown = ["const"] + main

    def stars(p):
        return "***" if p < 0.01 else "**" if p < 0.05 else "*" if p < 0.10 else ""

    coef_df = pd.DataFrame({
        "Variabel": ["(Intercept)"] + [label_map[c] for c in main],
        "Koefisien": [f"{params[c]:.4f}{stars(pvals[c])}" for c in shown],
        "p-value": ["< 0,001" if pvals[c] < 0.001 else f"{pvals[c]:.3f}".replace(".", ",") for c in shown],
        "CI 95% bawah": [f"{ci.loc[c, 0]:.4f}" for c in shown],
        "CI 95% atas": [f"{ci.loc[c, 1]:.4f}" for c in shown],
        "VIF": ["–"] + [f"{vif[c]:.1f}" for c in main],
    })
    st.markdown("**Koefisien Regresi:**")
    st.dataframe(coef_df, width="stretch", hide_index=True)
    st.caption(
        "*** p < 0,01; ** p < 0,05; * p < 0,10. Standard error robust (HC3)."
        + (" Dummy kategori penerima & klaster wilayah ikut dimasukkan tetapi tidak ditampilkan."
           if control_cols else "")
    )

    # --- Uji diagnostik ---
    st.markdown("**Uji Diagnostik:**")
    high_vif = [label_map[c] for c in main if vif[c] > 10]
    if high_vif:
        st.markdown(f"- **Multikolinearitas:** VIF > 10 pada {', '.join(high_vif)}. "
                    "Koefisiennya tidak stabil, jadi jangan ditafsirkan sendiri-sendiri.")
    else:
        st.markdown("- **Multikolinearitas:** semua VIF variabel utama ≤ 10.")
    bp_text = "< 0,001" if bp_p < 0.001 else f"= {bp_p:.3f}".replace(".", ",")
    if bp_p < 0.05:
        st.markdown(f"- **Breusch-Pagan:** p {bp_text}, ada heteroskedastisitas. "
                    "Karena itu p-value dan CI memakai standard error robust.")
    else:
        st.markdown(f"- **Breusch-Pagan:** p {bp_text}, tidak terdeteksi heteroskedastisitas.")

    # --- Interpretasi ---
    st.markdown("**Interpretasi Singkat:**")
    for c in main:
        if pvals[c] < 0.05:
            arah = "lebih tinggi" if params[c] > 0 else "lebih rendah"
            st.markdown(f"- **{label_map[c]}**: kenaikan 1 satuan berasosiasi dengan {y_label} "
                        f"yang {arah} **{abs(params[c]):.4f}**, dengan variabel lain tetap.")
        else:
            st.markdown(f"- **{label_map[c]}**: tidak signifikan pada taraf 5%.")
    st.caption(
        f"Model menjelaskan {ols.rsquared * 100:.1f}% variasi {y_label}. Dengan sampel besar, "
        "pengaruh yang sangat kecil pun bisa signifikan, jadi lihat juga besar koefisiennya. "
        "Asosiasi tidak berarti sebab-akibat."
    )

    # --- Scatter: Actual vs Predicted ---
    fig = go.Figure()
    fig.add_trace(go.Scattergl(
        x=y, y=y_pred, mode="markers",
        marker=dict(size=4, opacity=0.4, color="#286B96"), name="Data",
    ))
    lo, hi = min(y.min(), y_pred.min()), max(y.max(), y_pred.max())
    fig.add_trace(go.Scatter(
        x=[lo, hi], y=[lo, hi], mode="lines",
        line=dict(color="#B94A48", dash="dash", width=2), name="Prediksi sempurna",
    ))
    fig.update_layout(
        title=f"Aktual vs Prediksi: {y_label}",
        xaxis_title=f"{y_label} aktual", yaxis_title=f"{y_label} prediksi", height=400,
    )
    st.plotly_chart(fig, width="stretch")
    st.markdown("---")


# ── Pilih model regresi ──────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs([
    "🍽️ Model 1: Food Waste",
    "🎒 Model 2: Kehadiran Siswa",
    "⚠️ Model 3: Risiko Pembusukan",
    "💰 Model 4: Biaya Efektif",
])

# ── MODEL 1: Food Waste ─────────────────────────────────────────
with tab1:
    run_regression(
        title="Model 1: Faktor-Faktor yang Mempengaruhi Sisa Makanan (Food Waste)",
        description="Menganalisis pengaruh jarak pengiriman, waktu transit, suhu tiba makanan, "
                    "dan kapasitas dapur terhadap persentase sisa makanan.",
        hypothesis="Semakin jauh jarak & lama waktu pengiriman → suhu makanan turun → sisa makanan meningkat",
        y_col="plate_waste_percentage",
        y_label="Plate Waste (%)",
        x_cols=[
            "delivery_distance_km",
            "transit_time_minutes",
            "food_arrival_temperature_celsius",
            "kitchen_daily_capacity_portions",
        ],
        x_labels=[
            "Jarak Pengiriman (km)",
            "Waktu Transit (menit)",
            "Suhu Tiba Makanan (°C)",
            "Kapasitas Dapur (porsi/hari)",
        ],
        data=filtered,
    )

# ── MODEL 2: Kehadiran Siswa ─────────────────────────────────────
with tab2:
    run_regression(
        title="Model 2: Faktor-Faktor yang Mempengaruhi Kehadiran Siswa",
        description="Menganalisis pengaruh kualitas gizi (kalori, protein), sisa makanan, "
                    "dan biaya porsi terhadap tingkat kehadiran siswa.",
        hypothesis="Kualitas gizi yang lebih baik (kalori & protein tinggi) → kehadiran siswa meningkat",
        y_col="student_attendance_rate_pct",
        y_label="Kehadiran Siswa (%)",
        x_cols=[
            "estimated_calories_kcal",
            "estimated_protein_grams",
            "plate_waste_percentage",
            "total_meal_cost_idr",
        ],
        x_labels=[
            "Kalori per Porsi (kkal)",
            "Protein per Porsi (gram)",
            "Sisa Makanan (%)",
            "Total Biaya per Porsi (Rp)",
        ],
        data=filtered,
    )

# ── MODEL 3: Risiko Pembusukan ───────────────────────────────────
with tab3:
    run_regression(
        title="Model 3: Faktor-Faktor yang Mempengaruhi Risiko Pembusukan",
        description="Menganalisis pengaruh jarak, laju pendinginan, waktu transit, "
                    "dan suhu tiba terhadap indeks risiko pembusukan makanan.",
        hypothesis="Logistik yang buruk (jarak jauh, pendinginan cepat, transit lama) → risiko pembusukan naik",
        y_col="spoilage_risk_index",
        y_label="Spoilage Risk Index",
        note="Laju pendinginan di dataset ini dihitung dari suhu tiba dan waktu transit "
             "(± (75 − suhu tiba) ÷ waktu transit), jadi variabel X saling terkait. "
             "Baca koefisien masing-masing variabel dengan hati-hati.",
        x_cols=[
            "delivery_distance_km",
            "transit_cooling_rate_c_per_min",
            "transit_time_minutes",
            "food_arrival_temperature_celsius",
        ],
        x_labels=[
            "Jarak Pengiriman (km)",
            "Laju Pendinginan (°C/menit)",
            "Waktu Transit (menit)",
            "Suhu Tiba Makanan (°C)",
        ],
        data=filtered,
    )

# ── MODEL 4: Biaya Efektif ───────────────────────────────────────
with tab4:
    run_regression(
        title="Model 4: Faktor-Faktor yang Mempengaruhi Biaya Efektif",
        description="Menganalisis pengaruh biaya bahan baku, jarak pengiriman, persentase waste, "
                    "dan serapan petani lokal terhadap biaya efektif setelah waste.",
        hypothesis="Waste tinggi + jarak jauh + biaya bahan tinggi → biaya efektif per porsi membengkak",
        y_col="waste_adjusted_effective_cost_idr",
        y_label="Biaya Efektif (Rp)",
        note="Di dataset ini, biaya efektif dihitung dengan rumus: total biaya ÷ (1 − % sisa makanan). "
             "Karena % sisa makanan ada di rumus Y sekaligus menjadi variabel X, R² yang tinggi "
             "adalah akibat rumus, bukan temuan empiris.",
        x_cols=[
            "raw_ingredient_cost_per_portion_idr",
            "delivery_distance_km",
            "plate_waste_percentage",
            "local_farmer_sourcing_pct",
        ],
        x_labels=[
            "Biaya Bahan Baku (Rp)",
            "Jarak Pengiriman (km)",
            "Sisa Makanan (%)",
            "Serapan Petani Lokal (%)",
        ],
        data=filtered,
    )

st.markdown("---")

# ══════════════════════════════════════════════════════════════════
# ── TABEL DATA ───────────────────────────────────────────────────
# ══════════════════════════════════════════════════════════════════

# ── Column Selection ───────────────────────────────────────────
st.subheader("📋 Tabel Data")

# Columns to display (exclude the very long rationale column by default)
display_cols_default = [
    "distribution_id", "province", "regional_cluster", "beneficiary_category",
    "protein_type", "total_meal_cost_idr", "estimated_calories_kcal",
    "estimated_protein_grams", "plate_waste_percentage",
    "student_attendance_rate_pct", "local_farmer_sourcing_pct",
    "bgn_program_compliance_tier", "primary_food_waste_driver",
]

available_cols = list(filtered.columns)
selected_cols = st.multiselect(
    "Pilih kolom yang ditampilkan:",
    options=available_cols,
    default=display_cols_default,
)

if selected_cols:
    st.dataframe(
        filtered[selected_cols],
        width="stretch",
        height=500,
    )
else:
    st.warning("Pilih minimal satu kolom untuk ditampilkan.")

st.markdown("---")

# ── Descriptive Statistics ─────────────────────────────────────
st.subheader("📊 Statistik Deskriptif")

numeric_cols = filtered.select_dtypes(include="number").columns.tolist()
# Remove 'confidence_score' as it's not very informative
if "confidence_score" in numeric_cols:
    numeric_cols.remove("confidence_score")

st.dataframe(
    filtered[numeric_cols].describe().round(2).T,
    width="stretch",
)

st.markdown("---")

# ── Download ───────────────────────────────────────────────────
st.subheader("⬇️ Unduh Data")
st.markdown("Unduh data yang sudah difilter dalam format CSV.")

csv_data = filtered.to_csv(index=False).encode("utf-8")
st.download_button(
    label="📥 Download CSV",
    data=csv_data,
    file_name="mbg_filtered_data.csv",
    mime="text/csv",
)
