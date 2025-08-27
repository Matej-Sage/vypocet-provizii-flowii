import streamlit as st
import easyocr
from PIL import Image
import re

st.set_page_config(page_title="Výpočet cien", page_icon="💰")

st.title("📷 Výpočet z ceny")
st.write("Nahraj screenshot s tromi riadkami cien (formát: `45,65 €`).")

uploaded_file = st.file_uploader("Vyber súbor (obrázok)", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Nahraný obrázok", use_column_width=True)

    # Inicializácia OCR
    reader = easyocr.Reader(['sk', 'cs', 'en'], gpu=False)
    result = reader.readtext(uploaded_file)

    # Zobraz OCR text na kontrolu
    st.write("### OCR Výstup:")
    st.write([item[1] for item in result])

    # Extrahujeme všetky ceny (formát XX,XX)
    text_data = [item[1] for item in result]
    prices = []
    for t in text_data:
        match = re.search(r"\d+,\d+", t)
        if match:
            prices.append(match.group().replace(",", "."))

    if len(prices) >= 2:
        try:
            first = float(prices[0])
            second = float(prices[1])
            res1 = round(first * 0.05, 2)
            res2 = round(second * 0.4, 2)

            st.success(f"✅ Výsledky:")
            st.write(f"Prvý riadok × 0,05 = **{res1}**")
            st.write(f"Druhý riadok × 0,4 = **{res2}**")
        except ValueError:
            st.error("Nepodarilo sa prepočítať čísla.")
    else:
        st.warning("OCR nenašlo dostatok cien (potrebujem aspoň 2).")
