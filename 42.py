# import pandas as pd
# data = {"gen" :[1,1,1,0,1,0,0,0,0,1,0,1,1,1,0,1,0,0,0,1,1,1,0,1],
#         "age" : [39, 40, 41, 42, 43, 43, 44, 44, 46, 47, 47, 47, 48,49,50,50,50,49,48,47,46,45,44,44],
#         "cig" : [0,1,1,1,0,0,1,0,1,1,0,1,1,1,1,1,0,1,0,1,0,1,1,0],
#         "can" :[0,0,0,1,0,1,0,0,1,1,0,0,0,0,0,0,0,0,1,1,0,1,0,0]}
# pf = pd.DataFrame(data)
# x = pf[["gen" , "age", "cig"]]
# y = pf["can"]
# from sklearn.linear_model import LogisticRegression
# model = LogisticRegression()
# model.fit(x,y)
# ypred = model.predict([[0,45,1]]) 
# print(ypred)
# ===================2===================================
import pandas as pd 
data = {"sar fasl" :[10, 20, 30, 30, 35, 35, 40, 45, 45, 45, 50, 50, 50,55, 55, 60, 60, 70, 70, 70, 75, 80, 85, 85, 90, 90, 95, 100, 65, 50, 50, 45, 40],
        "moror": [1,2,2,3,1,2,1,1,2,3,1,2,3,1,1,1,2,1,1,2,1,2,1,2,1,2,1,1,2,1,2,1,1],
        "natije" : [0,0,0,1,0,1,0,1,0,0,0,0,1,1,0,0,1,1,0,1,1,1,1,1,1,1,1,1,1,0,1,0,1]}
df = pd.DataFrame(data)
x = df[["sar fasl", "moror"]]
y = df["natije"]

from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test =train_test_split(x,y,test_size=0.2, random_state = 0)


from sklearn.linear_model import LogisticRegression
model = LogisticRegression()
model.fit(x_train,y_train)
ypred = model.predict(x_test)

df2 = pd.DataFrame({"y_t" :y_test, "y_pred" : ypred})
print(df2)
from sklearn import metrics
print(metrics.confusion_matrix(y_test,ypred))
print(metrics.classification_report(y_test,ypred))
print("acc", metrics.accuracy_score(y_test, ypred))
print("zazazaza", model.predict([[40,2]]))