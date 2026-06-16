import matplotlib.pyplot as plt

players = ["ronaldo","messi","mbappe","healand"]
goals = [5,7,6,8]
plt.bar(players,goals)
plt.title("FIFA Goals")
plt.xlabel("Player")
plt.ylabel("Goals")
plt.show()

plt.plot(players,goals)
plt.show()