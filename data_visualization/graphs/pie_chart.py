import pandas as pd
import matplotlib.pyplot as plt

# Charger les données
df = pd.read_csv("data/students.csv")

# Compter les étudiants par filière
filieres = df["Filiere"].value_counts()

# Créer une figure
plt.figure(figsize=(7,7))

# Créer le diagramme circulaire
plt.pie(
    filieres,
    labels=filieres.index,
    autopct="%1.1f%%",
    startangle=90,
    shadow=True
)

# Ajouter un titre
plt.title("Répartition des étudiants par filière", fontsize=16)

# Afficher
plt.show()