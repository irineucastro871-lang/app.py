import streamlit as st
from PIL import Image
import pandas as pd
"Transformador T1\nDisjuntor Q1\nMotor M1"

st.title("⚡ Analisador de Diagramas Unifilares")

file = st.file_uploader("Carrega uma imagem ou PDF")

if file:
    image = Image.open(file)

    st.image(image, caption="Imagem carregada", use_column_width=True)

    texto = pytesseract.image_to_string(image)

    st.subheader("Texto detectado")
    st.text(texto)

    equipamentos = []
    keywords = ["transformador", "disjuntor", "motor", "ups", "cabo", "barramento"]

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
