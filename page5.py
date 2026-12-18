"""
Page 5: Peta Provinsi — Choropleth 38 Provinsi
"""

import json
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.colors import sample_colorscale

BLUE_SCALE = ["#EFF6FB", "#C9DFEF", "#91BDDA", "#4F91BC", "#1D5F89"]
RED_SCALE = ["#FBF1EF", "#F0CBC5", "#DE9A92", "#C76560", "#963432"]


@st.cache_data
def load_data():
    return pd.read_csv("bigdata_kelompok.csv")


@st.cache_data
def load_outlines():
    """Ubah GeoJSON menjadi garis batas (x, y) per provinsi; None memisahkan antarpulau."""
    with open("indonesia_38_provinsi.geojson", encoding="utf-8") as f:
        features = json.load(f)["features"]
    outlines = {}
    for feat in features:
        xs, ys = [], []
        for polygon in feat["geometry"]["coordinates"]:
            for ring in polygon:
                xs += [p[0] for p in ring] + [None]
                ys += [p[1] for p in ring] + [None]
        outlines[feat["properties"]["provinsi"]] = (xs, ys)
    return outlines


df = load_data().assign(
    non_compliant=lambda d: d["bgn_program_compliance_tier"].eq("Non-Compliant-Intervention-Required") * 100.0
)

# label: (kolom, format angka, skala warna)
INDICATORS = {
    "Non-compliant (%)": ("non_compliant", ".1f", RED_SCALE),
    "Sisa makanan (%)": ("plate_waste_percentage", ".1f", RED_SCALE),
    "Indeks risiko pembusukan (0–10)": ("spoilage_risk_index", ".2f", RED_SCALE),
    "Waktu transit (menit)": ("transit_time_minutes", ".1f", RED_SCALE),
    "Biaya per porsi (Rp)": ("total_meal_cost_idr", ",.0f", BLUE_SCALE),
    "Suhu tiba makanan (°C)": ("food_arrival_temperature_celsius", ".1f", BLUE_SCALE),
    "Kehadiran siswa (%)": ("student_attendance_rate_pct", ".1f", BLUE_SCALE),
    "Serapan petani lokal (%)": ("local_farmer_sourcing_pct", ".1f", BLUE_SCALE),
}

st.title("🗺️ Peta Provinsi")
st.markdown("Bandingkan 38 provinsi menurut indikator yang dipilih. "
            "Angkanya berupa rata-rata atau persentase per provinsi, bukan jumlah catatan.")

indicator = st.selectbox("Indikator", list(INDICATORS))
col, fmt, scale = INDICATORS[indicator]

prov = (
    df.groupby("province")
    .agg(nilai=(col, "mean"), n=("distribution_id", "count"))
    .reset_index()
    .sort_values("nilai", ascending=False)
)

# Peta digambar langsung dari GeoJSON lokal, jadi tidak bergantung pada server peta luar
outlines = load_outlines()
vmin, vmax = prov["nilai"].min(), prov["nilai"].max()
fig = go.Figure()
for row in prov.itertuples():
    xs, ys = outlines[row.province]
    posisi = (row.nilai - vmin) / (vmax - vmin) if vmax > vmin else 0.5
    fig.add_trace(go.Scatter(
        x=xs, y=ys, mode="lines", fill="toself",
        fillcolor=sample_colorscale(scale, [posisi])[0],
        line=dict(color="#7C8B99", width=0.6),
        hoveron="fills", hoverinfo="text", showlegend=False,
        text=f"<b>{row.province}</b><br>{indicator}: {row.nilai:{fmt}}<br>Jumlah catatan: {row.n:,}",
    ))
# Titik tak terlihat, hanya untuk memunculkan skala warna
fig.add_trace(go.Scatter(
    x=[None], y=[None], mode="markers", showlegend=False, hoverinfo="skip",
    marker=dict(color=[vmin], cmin=vmin, cmax=vmax, colorscale=scale, showscale=True,
                colorbar=dict(orientation="h", y=-0.12, thickness=12, len=0.5)),
))
fig.update_xaxes(visible=False)
fig.update_yaxes(visible=False, scaleanchor="x", scaleratio=1)
fig.update_layout(height=440, margin=dict(l=0, r=0, t=0, b=0),
                  paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
st.plotly_chart(fig, width="stretch")

top, low = prov.iloc[0], prov.iloc[-1]
st.markdown(f"**{top['province']}** paling tinggi ({top['nilai']:{fmt}}) dan "
            f"**{low['province']}** paling rendah ({low['nilai']:{fmt}}).")

left, right = st.columns(2)
for box, judul, data in [
    (left, "5 provinsi tertinggi", prov.head(5)),
    (right, "5 provinsi terendah", prov.tail(5).iloc[::-1]),
]:
    with box:
        st.markdown(f"**{judul}**")
        st.dataframe(
            pd.DataFrame({
                "Provinsi": data["province"],
                indicator: data["nilai"].map(lambda v: f"{v:{fmt}}"),
                "Jumlah catatan": data["n"],
            }),
            width="stretch", hide_index=True,
        )

st.caption(
    f"Jumlah catatan per provinsi berkisar {prov['n'].min():,}–{prov['n'].max():,}. "
    "Untuk provinsi dengan catatan sedikit, selisih kecil antarprovinsi belum tentu berarti. "
    "Batas wilayah: denyherianto (GitHub), CC BY 4.0, dimodifikasi."
)
