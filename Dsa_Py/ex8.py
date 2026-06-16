import seaborn as sns
import pandas as pd
import matplotlib.pylab as plt

# data = {
#     "players" :["ronaldo","messi","mbappe","healand"],
#     "goals":[5,7,6,8]
# }
# df = pd.DataFrame(data)
# sns.barplot(x = "players",y = "goals", data = df)
# plt.show()


data = [
    [10,20,30],
    [40,50,60],
    [70,80,90]
]
sns.heatmap(data, annot= True)
plt.title("Student Marks Heatmap")
plt.show()


