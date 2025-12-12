import pandas as pd
import random


data = []

with open("temp.txt", "r") as f:
    for line in f:
        nums = line.split()
        data.extend(map(int, nums))  

s = pd.Series(data)


s = s.drop_duplicates().reset_index(drop=True)


random_nums = [random.randint(0, 25) for _ in range(6)]
s = pd.concat([s, pd.Series(random_nums)], ignore_index=True)


s.to_csv("fin.txt", index=False, header=False)

print("Масив збережено у fin.txt")
