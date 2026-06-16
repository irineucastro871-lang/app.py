import streamlit as st
from PIL import Image
import pandas as pd
import fitz  # PyMuPDF
import io

st.title("⚡ Analisador de Diagramas Unifilares")

file = st.file_uploader("Carrega imagem ou PDF")

def extrair_pdf(file):
    doc = fitz.open(stream=file.read(), filetype="pdf")
    imagens = []

    for pagina in doc:
        pix = pagina.get_pixmap()
        img_bytes = pix.tobytes("png")
        img = Image.open(io.BytesIO(img_bytes))
        imagens.append(img)

    return imagens

if file:
    imagens = []

    if file.name.endswith(".pdf"):
        imagens = extrair_pdf(file)
    else:
        imagens = [Image.open(file)]

    texto = """Transformador T1
Disjuntor Q1
Motor M1
Quadro QGBT
Cabo C1
UPS UPS1"""

    equipamentos = []
    keywords = ["transformador", "disjuntor", "motor", "ups", "cabo", "quadro"]

    for img in imagens:
        st.image(img, caption="Página")

    st.subheader("Texto (simulado)")
    st.text(texto)

    for linha in texto.split("\n"):
        for k in keywords:
            if k in linha.lower():
                equipamentos.append({
                    "nome": linha.strip(),
                    "tipo": k
                })

    df = pd.DataFrame(equipamentos)

    st.subheader("Equipamentos detectados")
    st.dataframe(df)

    st.download_button(
        "⬇️ Download Excel",
        df.to_csv(index=False),
        "equipamentos.csv"
    )
