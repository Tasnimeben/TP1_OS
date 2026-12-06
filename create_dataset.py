import numpy as np
import pandas as pd

donnees_foret = {
    "ID_Echantillon": ["E01", "E02", "E03", "E04", "E05", "E06", "E07", "E08"],
    "Station": ["Nord", "Nord", "Sud", "Sud", "Est", "Est", "Nord", "Sud"],
    "Espece": [
        "Pinus halepensis",
        "Quercus ilex",
        "Pinus halepensis",
        "Cedrus atlantica",
        "Quercus ilex",
        "Cedrus atlantica",
        "Pinus halepensis",
        "Quercus ilex",
    ],
    "Hauteur_m": [8.5, 4.2, 6.1, 14.3, np.nan, 15.8, 9.2, 3.9],
    "Biomasse_kg": [120.5, 45.0, 82.3, 310.0, 52.4, 340.2, 135.0, 41.8],
    "Humidite_Sol_pct": [32.1, 30.5, 18.4, 40.2, 28.9, 42.1, 33.8, 19.5],
}

df_brut = pd.DataFrame(donnees_foret)
df_brut.to_csv("echantillons_foret_brut.csv", index=False)
print("Fichier CSV brut cree avec succes !")
