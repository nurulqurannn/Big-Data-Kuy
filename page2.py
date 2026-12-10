"""
Page 2: Data Explorer — Tabel Interaktif dengan Filter + Analisis Regresi
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error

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
    "Analisis regresi untuk mengidentifikasi faktor-faktor yang mempengaruhi "
    "variabel kunci dalam program MBG. Data yang digunakan sesuai filter di atas."
)

# --- Helper function: run OLS regression and display results ---
def run_regression(title, description, hypothesis, y_col, y_label, x_cols, x_labels, data, color_col=None):
    """Run OLS regression with sklearn, display summary and CV-RMSE."""

    st.subheader(title)
    st.markdown(f"**Deskripsi:** {description}")
    st.markdown(f"**Hipotesis:** _{hypothesis}_")

    # Prepare data — drop NaN
    reg_data = data[x_cols + [y_col]].dropna()

    if len(reg_data) < 10:
        st.warning("Data terlalu sedikit untuk regresi (< 10 baris). Coba ubah filter.")
        return

    X = reg_data[x_cols].values
    y = reg_data[y_col].values

    # Fit model
    model = LinearRegression()
    model.fit(X, y)
    y_pred = model.predict(X)

    r2 = r2_score(y, y_pred)
    adj_r2 = 1 - (1 - r2) * (len(y) - 1) / (len(y) - len(x_cols) - 1)
    rmse = np.sqrt(mean_squared_error(y, y_pred))
    mean_y = np.mean(y)
    cv_rmse = (rmse / mean_y) * 100 if mean_y != 0 else 0

    # --- Model summary metrics ---
    met1, met2, met3, met4, met5 = st.columns(5)
    with met1:
        st.metric("R²", f"{r2:.4f}")
    with met2:
        st.metric("Adjusted R²", f"{adj_r2:.4f}")
    with met3:
        st.metric("RMSE", f"{rmse:,.2f}")
    with met4:
        if cv_rmse < 10:
            cv_label = "CV-RMSE ✅"
        elif cv_rmse < 20:
            cv_label = "CV-RMSE 👍"
        elif cv_rmse < 30:
            cv_label = "CV-RMSE ⚠️"
        else:
            cv_label = "CV-RMSE ❌"
        st.metric(cv_label, f"{cv_rmse:.2f}%")
    with met5:
        st.metric("N Observasi", f"{len(y):,}")

    st.caption("CV-RMSE: < 10% sangat baik | 10–20% baik | 20–30% moderat | > 30% lemah")

    # --- Coefficients table ---
    coef_df = pd.DataFrame({
        "Variabel": ["(Intercept)"] + x_labels,
        "Koefisien": [model.intercept_] + list(model.coef_),
    })
    coef_df["Koefisien"] = coef_df["Koefisien"].map(lambda x: f"{x:.4f}")

    st.markdown("**Koefisien Regresi:**")
    st.dataframe(coef_df, use_container_width=True, hide_index=True)

    # --- Interpretation ---
    st.markdown("**Interpretasi Singkat:**")
    for i, (label, coef) in enumerate(zip(x_labels, model.coef_)):
        direction = "↑ meningkatkan" if coef > 0 else "↓ menurunkan"
        st.markdown(f"- **{label}**: setiap kenaikan 1 satuan {direction} {y_label} sebesar **{abs(coef):.4f}**")

    # --- Scatter: Actual vs Predicted ---
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=y, y=y_pred,
        mode="markers",
        marker=dict(size=4, opacity=0.4, color="#636EFA"),
        name="Data",
    ))
    # Perfect prediction line
    min_val = min(y.min(), y_pred.min())
    max_val = max(y.max(), y_pred.max())
    fig.add_trace(go.Scatter(
        x=[min_val, max_val], y=[min_val, max_val],
        mode="lines",
        line=dict(color="red", dash="dash", width=2),
        name="Perfect Fit",
    ))
    fig.update_layout(
        title=f"Actual vs Predicted — {y_label}",
        xaxis_title=f"Actual {y_label}",
        yaxis_title=f"Predicted {y_label}",
        height=400,
        showlegend=True,
    )
    st.plotly_chart(fig, use_container_width=True)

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
        use_container_width=True,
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
    use_container_width=True,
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
