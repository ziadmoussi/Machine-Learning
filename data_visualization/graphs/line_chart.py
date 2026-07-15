import pandas as pd
import matplotlib.pyplot as plt

# Charger les données
df = pd.read_csv("data/sales.csv")

# Créer une figure
plt.figure(figsize=(10, 5))

# Créer le graphique en courbe
plt.plot(
    df["Mois"],
    df["Ventes"],
    marker="o",
    linewidth=2,
    color="royalblue"
)

# Ajouter un titre et les noms des axes
plt.title("Évolution des ventes", fontsize=16)
plt.xlabel("Mois")
plt.ylabel("Ventes")

# Ajouter une grille
plt.grid(True)

# Afficher les valeurs sur chaque point
for x, y in zip(df["Mois"], df["Ventes"]):
    plt.text(
        x,
        y + 3,
        str(y),
        ha="center"
    )

# Afficher le graphique
plt.show()