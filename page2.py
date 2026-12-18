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
st.header("📈 Apa yang Berhubungan dengan Apa?")
st.markdown("Pilih topik di bawah untuk melihat jawabannya. Hasil mengikuti filter di sidebar.")

# ── Analisis hubungan antarvariabel (untuk pembaca umum) ─────────
def angka(x, d=2):
    """Format angka gaya Indonesia: 1.234,56"""
    return f"{x:,.{d}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def run_regression(question, intro, y_col, y_name, y_unit, factors, data, dec=2, closing=None):
    """
    OLS dengan standard error robust (HC3) serta kontrol kategori penerima & klaster.
    factors: daftar (kolom, nama, kelipatan, teks kelipatan, arah dugaan: +1, -1, atau 0 jika tidak diduga)
    """
    st.subheader(question)
    st.markdown(intro)

    x_cols = [f[0] for f in factors]
    reg = data[x_cols + [y_col, "beneficiary_category", "regional_cluster"]].dropna()
    dummies = pd.get_dummies(reg[["beneficiary_category", "regional_cluster"]], drop_first=True, dtype=float)
    X = pd.concat([reg[x_cols].astype(float), dummies], axis=1)
    X = X.loc[:, X.nunique() > 1]  # buang kolom yang nilainya sama semua setelah difilter
    y = reg[y_col].astype(float)

    too_small = len(reg) < max(30, 5 * (X.shape[1] + 1)) or y.nunique() < 2
    if too_small or np.linalg.matrix_rank(((X - X.mean()) / X.std()).values) < X.shape[1]:
        st.info("Data pada filter ini terlalu sedikit untuk dianalisis. Coba longgarkan filter di sidebar.")
        return

    X_const = sm.add_constant(X)
    ols = sm.OLS(y, X_const).fit()
    rob = ols.get_robustcov_results(cov_type="HC3")
    names = list(X_const.columns)
    params, pvals = pd.Series(rob.params, index=names), pd.Series(rob.pvalues, index=names)
    ci = pd.DataFrame(rob.conf_int(), index=names)
    used = [f for f in factors if f[0] in X.columns]

    # --- Kesimpulan ---
    tested = [f for f in used if f[4] != 0]
    agree = [f for f in tested if pvals[f[0]] < 0.05 and np.sign(params[f[0]]) == f[4]]
    if tested and len(agree) == len(tested):
        verdict = "Data mendukung dugaan ini."
    elif agree:
        verdict = "Data mendukung sebagian dugaan ini."
    else:
        verdict = "Data tidak mendukung dugaan ini."
    lines = []
    for col, name, step, step_text, _ in used:
        eff = params[col] * step
        if pvals[col] < 0.05:
            arah = "lebih tinggi" if eff > 0 else "lebih rendah"
            besar = f"Rp{angka(abs(eff), 0)}" if y_unit == "Rp" else f"{angka(abs(eff), dec)} {y_unit}"
            lines.append(f"- **{name}:** setiap tambahan {step_text}, {y_name} rata-rata {arah} **{besar}**.")
        else:
            lines.append(f"- **{name}:** tidak terlihat hubungan yang jelas dengan {y_name}.")
    st.success(f"**Kesimpulan: {verdict}**\n\n" + "\n".join(lines) + (f"\n\n{closing}" if closing else ""))
    st.caption(
        f"Dihitung dari {angka(len(y), 0)} catatan, dengan membandingkan titik yang kategori penerima dan "
        f"klaster wilayahnya sama. Faktor di atas, ditambah kategori penerima dan klaster, menjelaskan {angka(ols.rsquared * 100, 0)}% "
        f"perbedaan {y_name}; sisanya dipengaruhi hal lain."
    )

    # --- Detail statistik (untuk yang ingin memeriksa) ---
    with st.expander("Lihat detail statistik"):
        vif = {c: variance_inflation_factor(X_const.values, i) for i, c in enumerate(names) if c != "const"}
        bp_p = het_breuschpagan(ols.resid, X_const)[1]
        p_text = lambda p: "< 0,001" if p < 0.001 else angka(p, 3)
        shown = ["const"] + [f[0] for f in used]
        st.dataframe(
            pd.DataFrame({
                "Variabel": ["Konstanta"] + [f[1] for f in used],
                "Koefisien (per 1 satuan)": [angka(params[c], 4) for c in shown],
                "p-value": [p_text(pvals[c]) for c in shown],
                "CI 95%": [f"{angka(ci.loc[c, 0], 4)} s.d. {angka(ci.loc[c, 1], 4)}" for c in shown],
                "VIF": ["–"] + [angka(vif[f[0]], 1) for f in used],
            }),
            width="stretch", hide_index=True,
        )
        st.markdown(
            f"- **Metode:** regresi linear berganda (OLS), standard error robust HC3, "
            f"dengan dummy kategori penerima dan klaster wilayah.\n"
            f"- **R²:** {angka(ols.rsquared, 3)}; **Adjusted R²:** {angka(ols.rsquared_adj, 3)}; "
            f"**RMSE:** {angka(np.sqrt(np.mean(ols.resid ** 2)), 2)}\n"
            f"- **Uji Breusch-Pagan:** p {'' if bp_p < 0.001 else '= '}{p_text(bp_p)}"
        )
        fitted = ols.fittedvalues
        fig = go.Figure(go.Scattergl(x=y, y=fitted, mode="markers", name="Catatan",
                                     marker=dict(size=4, opacity=0.4, color="#286B96")))
        lo, hi = min(y.min(), fitted.min()), max(y.max(), fitted.max())
        fig.add_trace(go.Scatter(x=[lo, hi], y=[lo, hi], mode="lines", name="Prediksi sempurna",
                                 line=dict(color="#B94A48", dash="dash", width=2)))
        fig.update_layout(title="Nilai sebenarnya vs prediksi model", height=380,
                          xaxis_title="Nilai sebenarnya", yaxis_title="Prediksi model")
        st.plotly_chart(fig, width="stretch")


tab1, tab2, tab3, tab4 = st.tabs(["🍽️ Sisa Makanan", "🎒 Kehadiran Siswa", "⚠️ Risiko Pembusukan", "💰 Biaya per Porsi"])

with tab1:
    run_regression(
        question="Apakah pengiriman yang lama membuat makanan lebih banyak tersisa?",
        intro="**Dugaan:** makin lama makanan di perjalanan, makin dingin saat tiba, sehingga makin banyak yang tidak dihabiskan.",
        y_col="plate_waste_percentage", y_name="sisa makanan", y_unit="poin persentase",
        factors=[
            ("transit_time_minutes", "Waktu transit", 10, "10 menit", 1),
            ("kitchen_daily_capacity_portions", "Kapasitas dapur", 1000, "1.000 porsi per hari", 0),
        ],
        data=filtered,
    )

with tab2:
    run_regression(
        question="Apakah gizi yang lebih baik diikuti kehadiran siswa yang lebih tinggi?",
        intro="**Dugaan:** menu dengan protein lebih tinggi membuat siswa lebih rajin hadir.",
        y_col="student_attendance_rate_pct", y_name="kehadiran siswa", y_unit="poin persentase",
        factors=[
            ("estimated_protein_grams", "Protein", 10, "10 gram per porsi", 1),
            ("plate_waste_percentage", "Sisa makanan", 10, "10 poin persentase", 0),
            ("total_meal_cost_idr", "Biaya per porsi", 1000, "Rp1.000", 0),
        ],
        data=filtered,
    )

with tab3:
    run_regression(
        question="Apakah pengiriman yang lama menaikkan risiko makanan basi?",
        intro="**Dugaan:** makin lama makanan di perjalanan, makin tinggi risiko pembusukannya (indeks 0–10).",
        y_col="spoilage_risk_index", y_name="indeks risiko pembusukan", y_unit="poin",
        factors=[
            ("transit_time_minutes", "Waktu transit", 10, "10 menit", 1),
            ("kitchen_daily_capacity_portions", "Kapasitas dapur", 1000, "1.000 porsi per hari", 0),
        ],
        data=filtered,
    )

with tab4:
    run_regression(
        question="Apa yang membuat biaya per porsi lebih mahal?",
        intro="**Dugaan:** biaya naik jika bahan baku lebih mahal dan sekolah lebih jauh dari dapur.",
        y_col="total_meal_cost_idr", y_name="biaya per porsi", y_unit="Rp",
        factors=[
            ("raw_ingredient_cost_per_portion_idr", "Harga bahan baku", 1000, "Rp1.000", 1),
            ("delivery_distance_km", "Jarak pengiriman", 10, "10 km", 1),
            ("local_farmer_sourcing_pct", "Serapan petani lokal", 10, "10 poin persentase", 0),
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
