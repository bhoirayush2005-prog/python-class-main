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
