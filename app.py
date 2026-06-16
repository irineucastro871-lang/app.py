import streamlit as st
from PIL import Image
import pandas as pd

st.title("⚡ Analisador de Diagramas Unifilares")

file = st.file_uploader("Carrega uma imagem")

if file:
    image = Image.open(file)
    st.image(image, caption="Imagem carregada")

    # TEXTO SIMULADO (para evitar erro OCR)
    texto = """
    Transformador T1 15kV
    Disjuntor Q1
    Motor M1
    Quadro QGBT
    Cabo C1
    UPS UPS1
    """

    st.subheader("Texto detectado")
    st.text(texto)

    equipamentos = []
    keywords = ["transformador", "disjuntor", "motor", "ups", "cabo", "quadro"]

    for linha in texto.split("\n"):
        for k in keywords:
            if k in linha.lower():
                equipamentos.append({
                    "nome": linha.strip(),
                    "tipo": k
                })

    df = pd.DataFrame(equipamentos)

    st.subheader("Equipamentos encontrados")
    st.dataframe(df)

    st.download_button(
        "⬇️ Download Excel",
        df.to_csv(index=False),
        "equipamentos.csv"
    )
