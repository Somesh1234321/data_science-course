import numpy as np
import pandas as pd
import matplotlib.pyplot as plt 
import seaborn as sns 

# ar = np.array([4,5,6,7,8,4,5,5,6])    

# print("Sum =", np.sum(ar))
# print("Length =", len(ar))
# print("Mean =", np.mean(ar))
# print(np.sort(ar))
dataset=pd.read_excel("detail.csv.xlsx")
# print(dataset.head(3))
# print("the mean of age is:",dataset["age"].mean())
mn=np.mean(dataset["age"])

# important point : they are used to plot the graph of mean mode median and label show the graph at the right top
# sns.histplot(x="age",data=dataset,bins=[i for i in range(0,60,10)])
# print(plt.plot([mn for i in range (0,60)],[i for i in range(0,60)]),c="red",label="mean")
# print(plt.plot([mn for i in range (0,60)],[i for i in range(0,60)]),c="green",label="meadian")
# print(plt.plot([mn for i in range (0,60)],[i for i in range(0,60)]),c="blue",label="mode")
# print(plt.legend())
# print(plt.show())

  
