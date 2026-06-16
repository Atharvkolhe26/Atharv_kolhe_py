import numpy as np
import pandas as pd
import matplotlib.pylab as plt

movies = {
    "Movie": ["Avatar", "Inception", "Jawan", "3 Idiots", "Interstellar"],
    "Rating": [8.2, 8.8, 7.5, 8.4, 8.7],
    "Views_Million": [12, 15, 10, 18, 14]
}

# Tasks

# 1. Create a Pandas DataFrame.
df = pd.DataFrame(movies)
print(df)
# 2. Display the complete DataFrame.
# 3. Convert the Rating column into a NumPy array.
print(df["Rating"])
# 4. Find:
#     * Average Rating
#     * Highest Rating
#     * Lowest Rating
#     * Total Views
print("Total Rating",df["Rating"].sum())
print("Average Rating",df["Rating"].mean())
print("Highest  Rating",df["Rating"].max())
print("Lowest  Rating",df["Rating"].min())
# 5. Find the highest-rated movie.
print(df[df["Rating"] == df["Rating"].max()])
# 6. Find the most viewed movie.
print(df[df["Views_Million"] == df["Views_Million"].max()])
# 7. Display movies with rating greater than 8.
print(df[df["Rating"] > 8])
# 8. Sort movies by rating in descending order.
print(df.sort_values(by="Rating", ascending=False))
# 9. Create a new column: