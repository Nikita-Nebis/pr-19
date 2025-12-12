import pandas as pd
import numpy as np


df = pd.read_csv("points.csv")    

df_dist = pd.DataFrame()
df_dist["name"] = df["name"]
df_dist["distance"] = np.sqrt(df["x"]**2 + df["y"]**2 + df["z"]**2)

df_dist.to_csv("distance.csv", index=False)

print("Файл distance.csv створено.")
