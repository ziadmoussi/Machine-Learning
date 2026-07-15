import pandas as pd
import matplotlib.pyplot as plt

# Charger les données
df = pd.read_csv("data/students.csv")

# Créer une figure
plt.figure(figsize=(8,5))

# Créer l'histogramme
plt.hist(
    df["Note"],
    bins=3,
    color="skyblue",
    edgecolor="black"
)

# Ajouter un titre
plt.title("Distribution des notes", fontsize=16)

# Ajouter les noms des axes
plt.xlabel("Notes")
plt.ylabel("Nombre d'étudiants")

# Ajouter une grille
plt.grid(axis="y", linestyle="--", alpha=0.5)

# Afficher
plt.show()