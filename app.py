import streamlit as st
import numpy as np
from PIL import Image
from io import BytesIO

from utils import Util
from pipeline import Pipeline

st.set_page_config(page_title="Editor de Imagens (Protótipo)", layout="wide")
st.title("Protótipo de Edição de Imagens")

util = Util()
pipe = Pipeline()

st.sidebar.header("Fonte da imagem")
origem = st.sidebar.radio("Escolha", ["Upload", "Webcam"], horizontal=True)

img_rgb = None
if origem == "Upload":
    arq = st.file_uploader("Envie uma imagem", type=["png", "jpg", "jpeg"])
    if arq is not None:
        try:
            img_rgb = np.array(Image.open(arq).convert("RGB"))
        except Exception as e:
            st.error(f"Falha ao abrir imagem: {e}")
else:
    foto = st.camera_input("Capturar foto")
    if foto is not None:
        img_rgb = np.array(Image.open(foto).convert("RGB"))

if img_rgb is None:
    st.info("Carregue uma imagem ou use a webcam para começar.")
    st.stop()

img_bgr = util.para_bgr(img_rgb)

st.sidebar.header("Ajustes Geométricos")
angulo = st.sidebar.slider("Rotação (graus)", -180, 180, 0, step=1)
escala = st.sidebar.slider("Escala (fator)", 0.10, 3.0, 1.0, step=0.05)
shx = st.sidebar.slider("Cisalhamento X", -1.0, 1.0, 0.0, step=0.01)
shy = st.sidebar.slider("Cisalhamento Y", -1.0, 1.0, 0.0, step=0.01)

st.sidebar.header("Ajustes de Intensidade")
beta = st.sidebar.slider("Brilho (β)", -100, 100, 0, step=1)
alpha = st.sidebar.slider("Contraste (α)", 0.1, 3.0, 1.0, step=0.1)
gamma_val = st.sidebar.slider("Gama (γ)", 0.10, 3.0, 1.0, step=0.05)

st.sidebar.header("Outros")
usar_log = st.sidebar.checkbox("Transformação logarítmica")
usar_negativo = st.sidebar.checkbox("Filtro negativo")

processada_bgr = pipe.aplicar(
    img_bgr=img_bgr,
    angulo=angulo,
    escala=escala,
    shx=shx,
    shy=shy,
    beta=beta,
    alpha=alpha,
    gamma_val=gamma_val,
    usar_log=usar_log,
    usar_negativo=usar_negativo
)

col1, col2 = st.columns(2)
with col1:
    st.image(img_rgb, caption="Original", use_column_width=True)
with col2:
    legenda = (
        f"rot={angulo}°, esc={escala:.2f}, sh=({shx:.2f},{shy:.2f}), "
        f"β={beta}, α={alpha:.2f}, γ={gamma_val:.2f}"
    )
    if usar_log:
        legenda += " | log"
    if usar_negativo:
        legenda += " | negativo"
    st.image(Util.para_rgb(processada_bgr), caption=legenda, use_column_width=True)


proc_rgb = Util.para_rgb(processada_bgr)
pil_img = Image.fromarray(proc_rgb)
buf = BytesIO()
pil_img.save(buf, format="PNG")
buf.seek(0)

st.download_button(
    label="Baixar imagem editada (PNG)",
    data=buf,
    file_name="imagem_editada.png",
    mime="image/png"
)
