#import reuired libraries
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


tips = sns.load_dataset('tips')
print(tips.head())

total_bill = tips['total_bill'].to_numpy()
tip_np = tips['tip'].to_numpy()
print("Numpy Array - total bill:\n", total_bill[:10])
print("Numpy Array - tip:\n" , tip_np[:10])

missing_total_bill = tips['total_bill'].isna().sum()
missing_tip = tips['tip'].isna().sum()

print("\n Missing total bill values:- ", missing_total_bill)
print("Missing tip values:", missing_tip)


median_tip = tips['tip'].median()
tips['tip'] = tips['tip'].fillna(median_tip)
print("\n Median tip: " , median_tip)
print('Missing tip values after filling : ', tips['tip'].isna())

# Rank customers by tip percentage
tips['tip_percent'] = (tips['tip'] / tips['total_bill']) * 100
tips['tip_rank'] = tips['tip_percent'].rank(ascending=False)

print("\n Top 5 ranked customers by tip percentage: ")
print(tips[['total_bill','tip','tip_percent','tip_rank']].head())

plt.figure(figsize=(8,6))
plt.scatter(tips['total_bill'],tips['tip'])
plt.xlabel('Total Bill ($)')
plt.ylabel('Tip ($)')
plt.title('Scatter PLot: total bill vs tip')
plt.grid(True)
plt.show()
