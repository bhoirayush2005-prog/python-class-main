import numpy as np
import pandas as pd
import  seaborn as sns
import matplotlib.pyplot as plt

alcohol_related=pd.Series(crashes["alcohol"])
print("\n alcohol related crashes ",alcohol_related.head())

#check for missing values& fill misiing not_distracted with mean
missing_not_distracted = crashes["not_distracted"].isna().sum()
mean_not_distracted = crashes["not_distracted"].mean()

crashes["not distracted"] = crashes ["not_distracted"].fillna(mean_not_distracted)

print("3.missing values in 'not distracted':",missing_not_distracted)
print("filled missing values with mean:",mean_not_distracted)

#select rows where speeding rate is grater than meadian
median_speeding = crashes["speeding"].median()
high_speeding = crashes[crashes["speeding"]>median_speeding]
print("rows where speeding > median")
print(high_speeding.head(),"\n")


#scatter plot of alcohol vs speeding

print("scatter plot of alcohol vs speeding")
plt.figure(figsize=(8,6))
plt.scatter(crashes["alcohol"],crashes["speeding"])
plt.xlabel("alcohol related crashes(%)")
plt.ylabel("speeding rate (%)")
plt.title("scatter plot:alcohol vs speeding")
plt.grid(True)
plt.show()