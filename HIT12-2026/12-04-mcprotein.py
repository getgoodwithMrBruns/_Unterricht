#12-04-mcprotein.py

import pandas as pd
import streamlit as st

dfPreise = pd.read_csv("mcdonalds_preise.csv", delimiter=";")
dfSpeisen = pd.read_csv("mcdonalds_new.csv")

st.title("McProtein")


gewicht = st.number_input("Dein Gewicht", min_value=45, max_value=120)
sportziel = st.radio("Sportziel wählen", ["Keins", "Wenig", "Muskelerhalt", "Muskelaufbau", "Mr/Mrs Olympia"])

produkt = st.selectbox("Produkt wählen", dfSpeisen.Produkt.unique())

if produkt:
    st.write(dfSpeisen[dfSpeisen.Produkt == produkt])
    st.write(dfSpeisen[dfSpeisen.Produkt == produkt]["E(g)"].item())

# Mit gewicht und sportziel Eiweiß pro Tag kalkulieren (z.B. 70kg bei 2g/Körpergewicht = 140g)
# dann Produkt auswählen und kalkulieren, wie viel man davon essen muss für das Eiweißziel
# dann die Gesamtwerte ausgeben, also kcal, EW, Kohlenhydrate und Fett