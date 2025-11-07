import pandas as pd
from zoneinfo import ZoneInfo
#import numpy as np

import streamlit as st
import requests

# Titre de l'application
st.title("🌤️ Météo en direct")

# Champ de saisie pour la ville
ville = st.text_input("Entrez le nom d'une ville")

# Clé API (à remplacer par ta propre clé)
API_KEY = "a8d5e3e26bbfdea1b39a5c5921e25bf1"  # Obtiens-la sur https://openweathermap.org/api

# Fonction pour récupérer les données météo
def get_weather(ville):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={ville}&appid={API_KEY}&units=metric&lang=fr"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        return None

# Bouton pour lancer la requête
if st.button("Afficher la météo"):
    if ville:
        data = get_weather(ville)
        if data:
            weather_main = data['weather'][0]['main']

            if weather_main == "Clear":
                bg_image = "https://cdn.pixabay.com/photo/2015/04/23/22/00/tree-736885_1280.jpg"
            elif weather_main == "Clouds":
                bg_image = "https://cdn.pixabay.com/photo/2012/04/18/13/22/cloud-37011_1280.png"
            elif weather_main == "Rain":
                bg_image = "https://cdn.pixabay.com/photo/2014/04/05/11/39/rain-316579_1280.jpg"
            else:
                bg_image = "https://cdn.pixabay.com/photo/2024/02/08/14/17/sky-8561171_1280.jpg"  # image par défaut

            st.markdown(
                f"""
                <style>
                .stApp {{
                    background-image: url("{bg_image}");
                    background-size: cover;
                    background-position: center;
                    background-repeat: no-repeat;
                }}
                </style>
                """,
                unsafe_allow_html=True
            )

            st.subheader(f"Météo à {ville.capitalize()}")
            st.write(f"🌡️ Température : {data['main']['temp']} °C")
            st.write(f"💧 Humidité : {data['main']['humidity']} %")
            st.write(f"📝 Description : {data['weather'][0]['description'].capitalize()}")
            icon_code = data['weather'][0]['icon']
            st.image(f"http://openweathermap.org/img/wn/{icon_code}@2x.png")

            lever = data['sys']['sunrise']
            coucher = data['sys']['sunset']
            lever_heure = pd.to_datetime(lever, unit='s', utc=True).tz_convert(ZoneInfo("Europe/Paris")).strftime('%H:%M:%S')
            coucher_heure = pd.to_datetime(coucher, unit='s', utc=True).tz_convert(ZoneInfo("Europe/Paris")).strftime('%H:%M:%S')
            st.write(f"🌅 Lever du soleil : {lever_heure}")
            st.write(f"🌇 Coucher du soleil : {coucher_heure}"  )

        else:
            st.error("Ville non trouvée ou problème avec l'API.")
    else:
        st.warning("Veuillez entrer une ville.")