import pandas as pd

df = pd.read_csv("echantillons_foret_brut.csv")

print("--- Apercu des 5 premieres lignes ---")
print(df.head())

print("\n--- Nombre de valeurs manquantes par colonne ---")
print(df.isnull().sum())

moyenne_hauteur = df["Hauteur_m"].mean()
df["Hauteur_m"] = df["Hauteur_m"].fillna(moyenne_hauteur)

df["Ratio_Biomasse_Hauteur"] = (df["Biomasse_kg"] / df["Hauteur_m"]).round(2)

resume_especes = (
    df.groupby("Espece")[["Hauteur_m", "Biomasse_kg", "Humidite_Sol_pct"]]
    .mean()
    .round(2)
)
print("\n--- Bilan moyen par espece vegetale ---")
print(resume_especes)

df.to_csv("echantillons_foret_nettoye.csv", index=False)
resume_especes.to_csv("resume_par_espece.csv")
