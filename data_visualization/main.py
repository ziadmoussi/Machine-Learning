import pandas as pd
import matplotlib.pyplot as plt

# Charger les données
df = pd.read_csv("data/sales.csv")

# Créer une figure
plt.figure(figsize=(10,5))

# Créer le graphique en courbe
plt.plot(
    df["Mois"],
    df["Ventes"],
    marker="o",
    linewidth=2,
    color="royalblue"
)

# Ajouter le titre et les axes
plt.title("Évolution des ventes")
plt.xlabel("Mois")
plt.ylabel("Ventes")

# Ajouter une grille
plt.grid(True)

# Afficher le graphique
plt.show()