import pandas as pd

data = {
    "players" :["ronaldo","messi","mbappe","healand"],
    "goals":[5,7,6,8]
}
df = pd.DataFrame(data)
print(df)
print("Total Goals",df["goals"].sum())
print("Average Goals",df["goals"].mean())
print("Highest  Goals",df["goals"].max())
#print("Total Goals",df["goals"].describe())
print("\nTop Scoore")
print([df["goals"]== df["goals"].max()])