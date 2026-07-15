import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/students.csv")

plt.figure(figsize=(10,5))

bars = plt.bar(
    df["Nom"],
    df["Note"],
    color="steelblue",
    width=0.5
)

plt.title("Notes des étudiants", fontsize=16)
plt.xlabel("Étudiants")
plt.ylabel("Notes")

plt.grid(axis="y", linestyle="--", alpha=0.5)

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height(),
        f"{bar.get_height():.0f}",
        ha="center",
        va="bottom"
    )

plt.show()