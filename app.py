import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

st.title("🌤️ 6 Ay Sonrası Hava Tahmini (NASA Verisine Hazır)")
st.write("Bu uygulama örnek bir hava tahmini simülasyonudur. Gelecekte NASA verileriyle güncellenecektir.")

city = st.text_input("Şehir adı girin:", "İstanbul")
date_input = st.date_input("Başlangıç tarihi seçin (bugünden itibaren):", datetime.today())

if st.button("Tahmini Göster"):
    days = [date_input + timedelta(days=i) for i in range(7)]
    temps = np.random.randint(10, 35, size=7)
    rain = np.random.choice(["Güneşli", "Yağmurlu", "Bulutlu", "Rüzgarlı"], size=7)

    df = pd.DataFrame({
        "Tarih": days,
        "Sıcaklık (°C)": temps,
        "Durum": rain
    })

    st.subheader(f"{city} için 7 Günlük Tahmin:")
    st.dataframe(df)
    st.line_chart(df.set_index("Tarih")["Sıcaklık (°C)"])

st.caption("🔹 Bu uygulama örnektir, NASA verileri eklenecektir.")
