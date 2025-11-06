# import numpy as np
# data=np.array([[18,1,1,250,0],[20,0,1,150,0],[22,0,2,150,1],[23,1,2,250,1],
# [24,1,3,150,0],[24,0,2,250,0],[24,0,3,150,1],[25,0,2,250,0],
# [25,0,1,150,0],[25,1,3,150,1],[25,1,5,250,1],[25,0,5,250,1],
# [26,0,1,150,0],[26,0,2,250,0],[26,0,3,150,1],[27,1,3,250,1],
# [27,1,5,250,1],[27,1,7,250,1],[27,0,5,150,1],[27,0,7,250,1],
# [27,0,7,150,1],[28,1,3,250,0],[28,1,5,250,1],[28,1,7,250,1],
# [28,1,10,250,1],[29,0,10,250,1],[30,1,5,150,1],[30,0,7,250,1]])
# x =data[:,:-1]
# y =data[:,-1]
# from sklearn.tree import DecisionTreeClassifier
# model =DecisionTreeClassifier()
# model.fit(x,y)
# ypred =model.predict([[26,1,5,250]])
# print(ypred)
# import matplotlib.pyplot as plt
# from sklearn.tree import plot_tree
# plot_tree(model)
# plt.show()


# ====================2====================================
# import pandas as pd
# data = {"gen" :[1,1,1,0,1,0,0,0,0,1,0,1,1,1,0,1,0,0,0,1,1,1,0,1],
#         "age" : [39, 40, 41, 42, 43, 43, 44, 44, 46, 47, 47, 47, 48,49,50,50,50,49,48,47,46,45,44,44],
#         "cig" : [0,1,1,1,0,0,1,0,1,1,0,1,1,1,1,1,0,1,0,1,0,1,1,0],
#         "can" :[0,0,0,1,0,1,0,0,1,1,0,0,0,0,0,0,0,0,1,1,0,1,0,0]}
# df = pd.DataFrame(data)
# x =df[["gen", "age", "cig"]]
# y = df["can"]

# from sklearn.tree import DecisionTreeClassifier
# model =DecisionTreeClassifier()
# model.fit(x,y)
# ypred =model.predict([[0,45,1]])
# print(ypred)
# import matplotlib.pyplot as plt
# from sklearn.tree import plot_tree
# plot_tree(model)
# plt.show()

# =============3==============================
import pandas as pd 
data = {"sar fasl" :[10, 20, 30, 30, 35, 35, 40, 45, 45, 45, 50, 50, 50,55, 55, 60, 60, 70, 70, 70, 75, 80, 85, 85, 90, 90, 95, 100, 65, 50, 50, 45, 40],
        "moror": [1,2,2,3,1,2,1,1,2,3,1,2,3,1,1,1,2,1,1,2,1,2,1,2,1,2,1,1,2,1,2,1,1],
        "natije" : [0,0,0,1,0,1,0,1,0,0,0,0,1,1,0,0,1,1,0,1,1,1,1,1,1,1,1,1,1,0,1,0,1]}
df =pd.DataFrame(data)
x = df[["sar fasl", "moror"]]
y = df["natije"]
# from sklearn.tree import DecisionTreeClassifier
# model = DecisionTreeClassifier()
# model.fit(x,y)
# ypred = model.predict([[40, 2]])
# print(ypred)
# from sklearn.tree import plot_tree
# import matplotlib.pyplot as plt
# plot_tree(model)
# plt.show()


from sklearn.tree import DecisionTreeClassifier
data = DecisionTreeClassifier()
data.fit(x,y)
ypred =data.predict([[30 , 2]])
print(ypred)
from matplotlib import pyplot as plt
from sklearn.tree import plot_tree
plot_tree(data)
plt.show()