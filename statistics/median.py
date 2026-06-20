import numpy as np
import pandas as pd
import matplotlib.pyplot as plt 
import seaborn as sns 
dataset=pd.read_excel("detail.csv.xlsx")
mn=np.median(dataset["age"])
print(mn)
print(dataset["age"].mode()[0])
print(dataset["age"].value_counts())
