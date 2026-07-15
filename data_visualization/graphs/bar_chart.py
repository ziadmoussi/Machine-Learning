import pandas as pd
import matplotlib.pyplot as plt

# Charger les données
df = pd.read_csv("data/students.csv")

# Créer une figure
plt.figure(figsize=(10, 5))

# Créer le diagramme en barres
bars = plt.bar(
    df["Nom"],
    df["Note"],
    color="steelblue",
    width=0.5
)

# Ajouter un titre et les noms des axes
plt.title("Notes des étudiants", fontsize=16)
plt.xlabel("Étudiants")
plt.ylabel("Notes")

# Ajouter une grille
plt.grid(axis="y", linestyle="--", alpha=0.5)

# Afficher les valeurs sur les barres
for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        f"{bar.get_height():.0f}",
        ha="center",
        va="bottom"
    )

# Afficher le graphique
plt.show()