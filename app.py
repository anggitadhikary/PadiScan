# app.py
import json
import time
from pathlib import Path

import numpy as np
import streamlit as st
import torch
import torch.nn as nn
from PIL import Image, ImageOps
from torchvision import models, transforms

from opt_knowledge import OPT_INFO

# ==========================================
# KONFIGURASI HALAMAN & KONSTANTA MODEL
# ==========================================
st.set_page_config(
    page_title="PaddyDoctor AI — Deteksi OPT Padi",
    page_icon="🌾",
    layout="centered",
    initial_sidebar_state="collapsed"
)

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "best_e4.pth"
MAPPING_PATH = BASE_DIR / "class_mapping.json"

CONFIDENCE_THRESHOLD = 0.75  # Dari kurva Accuracy–Coverage Val & uji OOD (E4)
IMAGENET_MEAN = [0.485, 0.456, 0.406]
IMAGENET_STD = [0.229, 0.224, 0.225]

# ==========================================
# CUSTOM CSS (TEMA HIJAU PERTANIAN & MOBILE-FRIENDLY)
# ==========================================
st.markdown(
    """
    <style>
        .main-header {
            background: linear-gradient(135deg, #1B5E20 0%, #2E7D32 60%, #43A047 100%);
            padding: 1.4rem 1.5rem;
            border-radius: 14px;
            color: #FFFFFF;
            margin-bottom: 1.1rem;
        }
        .main-header h1 {
            margin: 0;
            font-size: 1.65rem;
            font-weight: 700;
            color: #FFFFFF;
        }
        .main-header p {
            margin: 0.35rem 0 0 0;
            font-size: 0.95rem;
            color: #E8F5E9;
        }
        .result-card {
            background-color: #F4FAF5;
            border: 1px solid #C8E6C9;
            border-left: 6px solid #2E7D32;
            border-radius: 12px;
            padding: 1.15rem 1.25rem;
            margin-top: 0.8rem;
            margin-bottom: 1rem;
        }
        .result-card-alert {
            background-color: #FFFDF5;
            border: 1px solid #FFE082;
            border-left: 6px solid #EF6C00;
            border-radius: 12px;
            padding: 1.15rem 1.25rem;
            margin-top: 0.8rem;
            margin-bottom: 1rem;
        }
        .badge {
            display: inline-block;
            padding: 0.2rem 0.65rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
            margin-right: 0.35rem;
            margin-bottom: 0.35rem;
        }
        .badge-green { background-color: #C8E6C9; color: #1B5E20; }
        .badge-amber { background-color: #FFE0B2; color: #E65100; }
        .badge-gray  { background-color: #ECEFF1; color: #37474F; }
        .disclaimer-box {
            background-color: #F8F9FA;
            border: 1px solid #CFD8DC;
            border-radius: 10px;
            padding: 0.9rem 1.05rem;
            font-size: 0.85rem;
            color: #37474F;
            margin-top: 1.2rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# ==========================================
# LOAD MODEL & MAPPING (CACHE RESOURCE)
# ==========================================
@st.cache_resource
def load_assets():
    if not MAPPING_PATH.exists():
        raise FileNotFoundError(f"File '{MAPPING_PATH.name}' tidak ditemukan di folder aplikasi.")
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"File '{MODEL_PATH.name}' tidak ditemukan di folder aplikasi.")

    with open(MAPPING_PATH, "r", encoding="utf-8") as f:
        mapping = json.load(f)
    class_names = mapping["class_names"]

    # Bangun arsitektur EfficientNet-B0 (E4) tanpa mengunduh ulang bobot ImageNet
    model = models.efficientnet_b0(weights=None)
    model.classifier[1] = nn.Linear(model.classifier[1].in_features, len(class_names))

    try:
        state_dict = torch.load(MODEL_PATH, map_location="cpu", weights_only=True)
    except TypeError:
        state_dict = torch.load(MODEL_PATH, map_location="cpu")

    model.load_state_dict(state_dict)
    model.eval()

    preprocess = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(IMAGENET_MEAN, IMAGENET_STD),
    ])
    return model, class_names, preprocess


def predict_image(model, image: Image.Image, class_names, preprocess):
    # Koreksi orientasi EXIF dari kamera smartphone & konversi ke RGB
    img_rgb = ImageOps.exif_transpose(image).convert("RGB")
    tensor = preprocess(img_rgb).unsqueeze(0)  # Shape: (1, 3, 224, 224)

    t0 = time.perf_counter()
    with torch.no_grad():
        logits = model(tensor)
        probs = torch.softmax(logits, dim=1).squeeze(0).numpy()
    latency_ms = (time.perf_counter() - t0) * 1000.0

    top3_idx = np.argsort(probs)[::-1][:3]
    top3 = [(class_names[i], float(probs[i])) for i in top3_idx]
    return img_rgb, top3, latency_ms


# ==========================================
# SIDEBAR — INFORMASI MODEL & PROYEK
# ==========================================
with st.sidebar:
    st.markdown("### 🌾 Tentang Sistem")
    st.markdown(
        """
        **Final Project COMP6826001 — Deep Learning**  
        BINUS University Alam Sutera (2026/2027)

        **Model Deployment (Skenario E4):**
        - **Arsitektur:** EfficientNet-B0 (*Transfer Learning*)
        - **Parameter:** 4,02 Juta (`15,62 MB`)
        - **Test Macro F1:** `0,9492` (95% CI: `0,9363–0,9621`)
        - **Ambang Peringatan:** `75%` (*Accuracy–Coverage*)
        - **Uji OOD Non-Padi:** `90,9%` tertolak (`< 0,75`)
        """
    )
    st.divider()
    st.caption(
        "Sumber panduan statis terverifikasi: BBPOPT Kementan RI (2025), Ditjen TP Kementan RI (2018), "
        "IRRI Rice Knowledge Bank, CABI PlantwisePlus, LSU AgCenter, NSW DPI (2013), dan Univ. of Illinois Extension IPM."
    )


# ==========================================
# HEADER UTAMA
# ==========================================
st.markdown(
    """
    <div class="main-header">
        <h1>🌾 Deteksi Dini OPT Tanaman Padi</h1>
        <p>Klasifikasi 10 kelas penyakit & hama padi berbasis Deep Learning (EfficientNet-B0) dengan panduan penanganan awal.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Muat model sekali
try:
    model, class_names, preprocess = load_assets()
except FileNotFoundError as err:
    st.error(f"⚠️ Gagal memuat file model: {err}")
    st.info(
        "Pastikan file `best_e4.pth` dan `class_mapping.json` (dari Google Drive) "
        "sudah berada di folder yang sama dengan `app.py`."
    )
    st.stop()

# ==========================================
# PANDUAN PENGAMBILAN FOTO (BERDASARKAN UJI ROBUSTNESS & ERROR ANALYSIS)
# ==========================================
with st.expander("📸 Panduan Pengambilan Foto yang Baik (Klik untuk membaca)", expanded=False):
    st.markdown(
        """
        Agar hasil deteksi akurat, perhatikan tips berikut:
        1. **Pastikan fokus & tidak buram:** Foto yang sangat buram menghilangkan pola bercak daun dan menurunkan akurasi secara drastis.
        2. **Ambil jarak cukup dekat pada gejala:** Fokuskan kamera pada helai daun, malai, atau pucuk yang bergejala—hindari foto hamparan terlalu jauh.
        3. **Hindari silau matahari berlebih:** Pencahayaan alami yang merata (tidak *overexposed*) membantu model membaca warna klorosis dengan tepat.
        4. **Pastikan objek adalah tanaman padi:** Sistem hanya mengenali 10 kelas kondisi tanaman padi.
        """
    )

# ==========================================
# INPUT GAMBAR: UNGGAH ATAU KAMERA
# ==========================================
tab_upload, tab_camera = st.tabs(["📁 Unggah Foto", "📷 Ambil dari Kamera"])

uploaded_image = None
with tab_upload:
    file_img = st.file_uploader(
        "Pilih foto daun, malai, atau rumpun tanaman padi (JPG / PNG / WEBP)",
        type=["jpg", "jpeg", "png", "webp"],
    )
    if file_img is not None:
        uploaded_image = Image.open(file_img)

with tab_camera:
    cam_img = st.camera_input("Potret langsung bagian tanaman padi yang bergejala")
    if cam_img is not None:
        uploaded_image = Image.open(cam_img)

# ==========================================
# INFERENSI & TAMPILAN HASIL
# ==========================================
if uploaded_image is not None:
    with st.spinner("Menganalisis citra tanaman padi..."):
        img_rgb, top3, latency_ms = predict_image(model, uploaded_image, class_names, preprocess)

    top1_label, top1_conf = top3[0]
    info = OPT_INFO.get(top1_label, None)

    st.divider()
    col_img, col_meta = st.columns([1, 1.15], gap="medium")

    with col_img:
        st.image(img_rgb, caption="Citra yang Dianalisis", use_container_width=True)
        st.caption(f"⏱️ Waktu inferensi CPU: **{latency_ms:.1f} ms**")

    with col_meta:
        st.markdown("#### 📊 Hasil Prediksi Top-3")
        for rank, (lbl, prob) in enumerate(top3, start=1):
            lbl_id = OPT_INFO[lbl]["nama_id"] if lbl in OPT_INFO else lbl
            pct = prob * 100.0
            st.markdown(f"**{rank}. {lbl_id}** (`{lbl}`) — **{pct:.1f}%**")
            st.progress(min(max(prob, 0.0), 1.0))

    # Evaluasi ambang batas confidence (0.75)
    if top1_conf < CONFIDENCE_THRESHOLD:
        st.warning(
            f"⚠️ **Peringatan Tingkat Keyakinan Rendah ({top1_conf * 100:.1f}% < {CONFIDENCE_THRESHOLD * 100:.0f}%)**\n\n"
            "Model kurang yakin terhadap gambar ini. Kemungkinan penyebab:\n"
            "- Foto terlalu buram, terlalu jauh, atau pencahayaan terlalu silau/gelap.\n"
            "- Gejala masih sangat awal atau merupakan infeksi campuran.\n"
            "- Gambar bukan merupakan tanaman padi (di luar 10 kelas pelatihan).\n\n"
            "**Saran:** Silakan ambil ulang foto lebih dekat dan fokus, atau konsultasikan langsung dengan **PPL/POPT** setempat."
        )

        if info is not None:
            with st.expander(f"Lihat referensi awal kandidat teratas: {info['nama_id']} (hanya sebagai rujukan)"):
                st.markdown("**Gejala Khas:**")
                for g in info["gejala"]:
                    st.markdown(f"- {g}")
                st.markdown("**Saran Penanganan Awal:**")
                for p in info["penanganan_awal"]:
                    st.markdown(f"- {p}")
                st.caption(f"Rujukan: {info['rujukan']}")
    else:
        is_normal = (top1_label == "normal")
        card_class = "result-card" if is_normal else "result-card-alert"
        badge_cat_class = "badge-green" if is_normal else "badge-amber"
        status_icon = "✅" if is_normal else "🔍"

        st.markdown(
            f"""
            <div class="{card_class}">
                <div style="font-size: 0.85rem; color: #546E7A; font-weight: 600;">DIAGNOSIS TERATAS</div>
                <h3 style="margin: 0.15rem 0 0.45rem 0; color: #1B2631;">{status_icon} {info['nama_id']}</h3>
                <div>
                    <span class="badge {badge_cat_class}">{info['kategori']}</span>
                    <span class="badge badge-gray">Keyakinan: {top1_conf * 100:.1f}%</span>
                    <span class="badge badge-gray">Relevansi RI: {info['relevansi_ri']}</span>
                </div>
                <div style="margin-top: 0.45rem; font-size: 0.9rem; color: #37474F;">
                    <strong>Nama Inggris:</strong> {info['nama_en']} &nbsp;|&nbsp;
                    <strong>Penyebab:</strong> <em>{info['patogen']}</em>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        col_gejala, col_saran = st.columns(2, gap="medium")
        with col_gejala:
            st.markdown("##### 🩺 Gejala Khas")
            for g in info["gejala"]:
                st.markdown(f"- {g}")

        with col_saran:
            st.markdown("##### 🛡️ Saran Penanganan Awal")
            for p in info["penanganan_awal"]:
                st.markdown(f"- {p}")

        st.caption(f"📚 Sumber panduan: {info['rujukan']}")

    # Disclaimer wajib pada setiap hasil prediksi
    st.markdown(
        """
        <div class="disclaimer-box">
            <strong>⚠️ Disclaimer & Keterbatasan Sistem:</strong><br>
            Aplikasi ini merupakan <strong>alat bantu deteksi dini</strong> berbasis <em>Deep Learning</em> (dilatih pada dataset
            <em>Paddy Doctor</em> 10 kelas, klasifikasi <em>single-label</em>). Hasil prediksi belum dapat mendeteksi infeksi ganda
            dan tidak menggantikan pemeriksaan ahli. Untuk penentuan jenis maupun dosis pestisida/pengendalian di lapangan,
            harap selalu konfirmasi dengan <strong>Petugas Penyuluh Lapangan (PPL) atau POPT</strong> setempat.
        </div>
        """,
        unsafe_allow_html=True,
    )

else:
    st.info("👆 Silakan unggah foto atau gunakan kamera untuk mulai mendeteksi kondisi tanaman padi.")

# ==========================================
# DAFTAR 10 KELAS OPT YANG DIDUKUNG
# ==========================================
st.markdown("<br>", unsafe_allow_html=True)
with st.expander("📋 Daftar 10 Kelas OPT yang Dikenali Sistem"):
    rows = []
    for key in class_names:
        item = OPT_INFO[key]
        rows.append({
            "Kelas Dataset": key,
            "Nama Lokal Indonesia": item["nama_id"],
            "Kategori": item["kategori"],
            "Relevansi di Indonesia": item["relevansi_ri"],
        })
    st.table(rows)