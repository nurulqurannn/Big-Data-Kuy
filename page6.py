"""
Page 6: Temuan & Rekomendasi + Simulasi Pengurangan Sisa Makanan
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

BLUE, RED, GREY, TEXT = "#286B96", "#B94A48", "#B8C4CE", "#243447"


@st.cache_data
def load_data():
    d = pd.read_csv("bigdata_kelompok.csv")
    tier = d["bgn_program_compliance_tier"]
    d["non_compliant"] = tier.eq("Non-Compliant-Intervention-Required") * 100.0
    d["marginal"] = tier.eq("Marginal-Quality-At-Risk") * 100.0
    d["transit_bin"] = pd.cut(
        d["transit_time_minutes"], [0, 15, 30, 45, 60, float("inf")],
        labels=["≤ 15", "16–30", "31–45", "46–60", "> 60"],
    ).astype(str)
    return d


df = load_data()


def bar(data, x, y, highlight, suffix="%", height=280):
    """Bar horizontal: kategori yang dibahas diberi warna merah."""
    fig = px.bar(data, x=x, y=y, orientation="h", text=data[x].map(lambda v: f"{v:.1f}{suffix}"))
    fig.update_traces(
        marker_color=[RED if v in highlight else GREY for v in data[y]],
        textposition="outside", cliponaxis=False, textfont=dict(color=TEXT),
    )
    fig.update_layout(
        template="plotly_white", height=height, font=dict(color=TEXT),
        margin=dict(l=10, r=55, t=10, b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    )
    fig.update_xaxes(visible=False)
    fig.update_yaxes(title="", automargin=True, type="category")
    st.plotly_chart(fig, width="stretch")


st.title("💡 Temuan & Rekomendasi")
st.markdown("Ringkasan pola terpenting dari 13.000 catatan dan tindak lanjut yang bisa dipertimbangkan. "
            "Semua angka dihitung langsung dari dataset.")
st.info("Temuan ini menggambarkan pola dalam dataset, yang terindikasi sintetis. "
        "Verifikasi dengan data resmi sebelum dipakai untuk kesimpulan tentang MBG di lapangan.", icon="ℹ️")

# ── Temuan 1: klaster ─────────────────────────────────────────
cl = df.groupby("regional_cluster")["non_compliant"].mean().sort_values().reset_index()
hi, lo = cl.iloc[-1], cl.iloc[0]
st.subheader("1. Ketidakpatuhan terpusat di wilayah 3T")
a, b = st.columns([2, 3])
with a:
    st.markdown(f"Di **{hi['regional_cluster']}**, {hi['non_compliant']:.1f}% catatan berstatus non-compliant. "
                f"Di **{lo['regional_cluster']}** hanya {lo['non_compliant']:.1f}%.")
    st.success("**Rekomendasi:** dahulukan pengawasan dan perbaikan logistik di klaster 3T, "
               "bukan membagi rata ke semua wilayah.")
with b:
    st.caption("Catatan non-compliant per klaster")
    bar(cl, "non_compliant", "regional_cluster", [hi["regional_cluster"]])

# ── Temuan 2: waktu transit ───────────────────────────────────
order = ["> 60", "46–60", "31–45", "16–30", "≤ 15"]
tr = df.groupby("transit_bin")["non_compliant"].mean().reindex(order).reset_index()
short = df.loc[df["transit_time_minutes"] <= 45, "non_compliant"].mean()
long_ = df.loc[df["transit_time_minutes"] > 45, "non_compliant"].mean()
st.subheader("2. Risiko melonjak setelah transit lewat 45 menit")
a, b = st.columns([2, 3])
with a:
    st.markdown(f"Pada transit sampai 45 menit, non-compliant hanya **{short:.1f}%**. "
                f"Di atas 45 menit naik menjadi **{long_:.1f}%**. Semakin lama di jalan, "
                "semakin dingin makanan saat tiba.")
    st.success("**Rekomendasi:** jadikan 45 menit sebagai batas transit. Untuk titik yang melebihinya, "
               "pertimbangkan dapur yang lebih dekat.")
with b:
    st.caption("Catatan non-compliant menurut waktu transit (menit)")
    bar(tr, "non_compliant", "transit_bin", ["> 60", "46–60"])

# ── Temuan 3: moda, dibandingkan dalam klaster yang sama ──────
c3t = df[df["regional_cluster"].str.contains("3T")]
md = c3t.groupby("delivery_transport_mode")["non_compliant"].mean().sort_values().reset_index()
best, worst = md.iloc[0], md.iloc[-1]
st.subheader("3. Moda pengiriman tetap membedakan, bahkan di sesama wilayah 3T")
a, b = st.columns([2, 3])
with a:
    st.markdown(f"Di klaster 3T saja, **{worst['delivery_transport_mode']}** mencatat "
                f"{worst['non_compliant']:.1f}% non-compliant, sedangkan **{best['delivery_transport_mode']}** "
                f"{best['non_compliant']:.1f}%.")
    st.success("**Rekomendasi:** pakai pikap termal di rute darat yang memungkinkan, "
               "dan wadah penahan panas di rute sungai atau laut.")
with b:
    st.caption("Catatan non-compliant per moda, khusus klaster 3T")
    bar(md, "non_compliant", "delivery_transport_mode", [worst["delivery_transport_mode"]])

# ── Temuan 4: sisa makanan ────────────────────────────────────
ws = df.groupby("beneficiary_category")["plate_waste_percentage"].mean().sort_values().reset_index()
hi = ws.iloc[-1]
big = df.loc[df["beneficiary_category"] == hi["beneficiary_category"], "primary_food_waste_driver"]
big = big.eq("Excessive-Portion-Size").mean() * 100
st.subheader("4. Sisa makanan terbesar ada di siswa SD")
a, b = st.columns([2, 3])
with a:
    st.markdown(f"**{hi['beneficiary_category']}** menyisakan rata-rata {hi['plate_waste_percentage']:.1f}%, "
                f"dan pada {big:.0f}% catatannya pemicu utamanya adalah porsi yang terlalu besar.")
    st.success("**Rekomendasi:** uji coba ukuran porsi bertingkat untuk kelas rendah dan kelas tinggi SD, "
               "dengan kecukupan gizi tetap dipenuhi.")
with b:
    st.caption("Rata-rata sisa makanan per kategori penerima")
    bar(ws, "plate_waste_percentage", "beneficiary_category", [hi["beneficiary_category"]], height=310)

# ── Temuan 5: protein ─────────────────────────────────────────
pr = (df.groupby("protein_type").agg(marginal=("marginal", "mean"), biaya=("total_meal_cost_idr", "mean"))
      .sort_values("marginal").reset_index())
hi = pr.iloc[-1]
st.subheader("5. Menu daging sapi paling sering masuk kategori berisiko")
a, b = st.columns([2, 3])
with a:
    st.markdown(f"**{hi['protein_type']}** masuk tier marginal pada {hi['marginal']:.1f}% catatan. "
                f"Biaya rata-ratanya Rp{hi['biaya']:,.0f} per porsi, hampir menyentuh nilai maksimum "
                f"di dataset (Rp{df['total_meal_cost_idr'].max():,.0f}).")
    st.success("**Rekomendasi:** kurangi frekuensi menu sapi dan selingi dengan telur, ikan, atau ayam "
               "yang biayanya lebih rendah.")
with b:
    st.caption("Catatan tier marginal per jenis protein")
    bar(pr, "marginal", "protein_type", [hi["protein_type"]])

st.markdown("---")

# ══════════════════════════════════════════════════════════════
# SIMULASI
# ══════════════════════════════════════════════════════════════
st.header("🧮 Simulasi: bagaimana kalau sisa makanan berkurang?")
st.markdown("Memakai rumus di dataset: **biaya efektif = total biaya per porsi ÷ (1 − % sisa makanan)**.")

s1, s2, s3 = st.columns(3)
cut = s1.slider("Sisa makanan berkurang sebesar (%)", 0, 100, 25, step=5,
                help="Penurunan relatif. Contoh: sisa 16% yang berkurang 25% menjadi 12%.")
group = s2.selectbox("Kategori penerima", ["Semua"] + sorted(df["beneficiary_category"].unique()))
portions = s3.number_input("Porsi per hari", min_value=100, max_value=100_000_000, value=1_000, step=100)

sim = df if group == "Semua" else df[df["beneficiary_category"] == group]
w0 = sim["plate_waste_percentage"] / 100
w1 = w0 * (1 - cut / 100)
before = (sim["total_meal_cost_idr"] / (1 - w0)).mean()
after = (sim["total_meal_cost_idr"] / (1 - w1)).mean()
saved_portions = portions * (w0.mean() - w1.mean())

m1, m2, m3 = st.columns(3)
m1.metric("Rata-rata sisa makanan", f"{w1.mean() * 100:.1f}%",
          f"{(w1.mean() - w0.mean()) * 100:.1f} poin", delta_color="inverse")
m2.metric("Biaya efektif per porsi", f"Rp{after:,.0f}", f"{after - before:,.0f}", delta_color="inverse")
m3.metric("Makanan tidak terbuang", f"{saved_portions:,.0f} porsi/hari")

xs = list(range(0, 101, 5))
ys = [(sim["total_meal_cost_idr"] / (1 - w0 * (1 - x / 100))).mean() for x in xs]
fig = go.Figure(go.Scatter(x=xs, y=ys, mode="lines", line=dict(color=BLUE, width=3), name="",
                           hovertemplate="Berkurang %{x}%<br>Rp%{y:,.0f} per porsi<extra></extra>"))
fig.add_trace(go.Scatter(x=[cut], y=[after], mode="markers", marker=dict(color=RED, size=13),
                         hovertemplate="Pilihanmu: Rp%{y:,.0f}<extra></extra>"))
fig.update_layout(
    template="plotly_white", height=340, showlegend=False, font=dict(color=TEXT),
    xaxis_title="Penurunan sisa makanan (%)", yaxis_title="Biaya efektif per porsi (Rp)",
    margin=dict(l=10, r=20, t=20, b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
)
st.plotly_chart(fig, width="stretch")
st.caption("Biaya efektif adalah biaya per porsi yang benar-benar dimakan. Penurunannya bukan penghematan kas, "
           "karena biaya memasak per porsi tetap sama. Simulasi menganggap biaya penurunan sisa makanan nol.")
