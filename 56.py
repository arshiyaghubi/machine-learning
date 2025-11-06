from sklearn.datasets import load_wine as ld
wine = ld()
# print(wine)
x = wine.data
y = wine.target


from sklearn.model_selection import train_test_split
xtrain,xtest,ytrain,ytest = train_test_split(x,y,random_state = 0)

from sklearn.decomposition import PCA
pca = PCA(n_components = 12)
x_pca =pca.fit_transform(xtrain)
print(x_pca)

from sklearn.tree import DecisionTreeClassifier
dtc = DecisionTreeClassifier().fit(x_pca,ytrain)
ypred = dtc.predict(xtest)
print(ypred)

from sklearn.metrics import accuracy_score
print("acc :",accuracy_score(ytest,ypred))

# import matplotlib.pyplot as plt
# from sklearn.tree import plot_tree
# plot_tree(dtc)
# plt.show()