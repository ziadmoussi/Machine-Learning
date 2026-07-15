import pandas as pd
import matplotlib.pyplot as plt

# Charger les données
df = pd.read_csv("data/students.csv")

# Créer une figure
plt.figure(figsize=(8,5))

# Créer le nuage de points
plt.scatter(
    df["Age"],
    df["Note"],
    color="red",
    s=100
)

# Ajouter le nom de chaque étudiant
for i in range(len(df)):
    plt.text(
        df["Age"][i],
        df["Note"][i] + 0.2,
        df["Nom"][i],
        ha="center"
    )

# Ajouter un titre
plt.title("Relation entre l'âge et la note", fontsize=16)

# Ajouter les axes
plt.xlabel("Âge")
plt.ylabel("Note")

# Ajouter une grille
plt.grid(True)

# Afficher
plt.show()