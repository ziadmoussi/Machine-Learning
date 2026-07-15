import pandas as pd
import matplotlib.pyplot as plt

# Charger les données
df = pd.read_csv("data/students.csv")

# Créer une figure
plt.figure(figsize=(6,6))

# Créer le Box Plot
plt.boxplot(
    df["Note"],
    patch_artist=True
)

# Ajouter un titre
plt.title("Box Plot des notes", fontsize=16)

# Ajouter les axes
plt.ylabel("Notes")

# Ajouter une grille
plt.grid(axis="y", linestyle="--", alpha=0.5)

# Afficher
plt.show()