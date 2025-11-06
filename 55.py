from sklearn.datasets import load_breast_cancer
breast_cancer = load_breast_cancer()
# print(breast_cancer)
# print(breast_cancer.data.shape)

datanew = breast_cancer.data
from sklearn.preprocessing import StandardScaler
normal_data = StandardScaler().fit_transform(datanew)


from sklearn.decomposition import PCA
for i in range(1,5) :
    pca = PCA(n_components = i)
    x_pca = pca.fit_transform(normal_data)
    vcs=pca.explained_variance_ratio_.cumsum()



import matplotlib.pyplot as plt
plt.plot(range(1,5), vcs)
plt.xlabel("n_")
plt.ylabel("vcs")
plt.show()

pca = PCA(n_components = 2)
x_pca = pca.fit_transform(normal_data)
plt.scatter(x_pca[: , 0], x_pca[: , 1], c = breast_cancer.target)
plt.show()