import numpy as np
import pandas as pd
import matplotlib.pylab as plt

Players = {
    "player" :["ronaldo","messi","mbappe","healand","kane"],
    "goals" : [5,7,6,4,3],
    "Assist": [3,2,4,1,2]
}

df = pd.DataFrame(Players)
print(df)
print("Total Goals",df["goals"].sum())
print("Average Goals",df["goals"].mean())
print("Highest  Goals",df["goals"].max())
print("Lowest  Goals",df["goals"].min())

top_score = df[df["goals"] == df["goals"].max()]
print("\nTop Score")
print(top_score)

plt.bar(df["player"],df["goals"])
plt.title("FIFA Goals")
plt.xlabel("Players")
plt.ylabel("Goals")
plt.show()