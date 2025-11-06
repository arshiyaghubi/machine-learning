# import numpy as np
# data = np.array([[80,10],[90,12],[95,14],[95,16],[160,44],[155,46],[175,65],[178,82],[185,75]])
# x =data[:,:2]
# import matplotlib.pyplot as plt
# plt.scatter(x[:,0],x[:,1])
# # plt.show()
# from scipy.cluster.hierarchy import dendrogram,linkage
# linked = linkage(x,"single")
# labellist = range(1,10)
# dendrogram(linked, labels = labellist)
# plt.show()

# from sklearn.cluster import AgglomerativeClustering
# model = AgglomerativeClustering(n_clusters=2, linkage="single")
# model.fit_predict(x)
# print(model.labels_)
# plt.scatter(x[:,0],x[:,1],c = model.labels_)
# plt.show()

# ===============2=============================
import numpy as np
x = np.array([[43,48],[44,29],[45,46],[45,73],[55,69],[57,51],[58,38],[58,54],[65,64],[68,60],[81,99],[82,99]])

import matplotlib.pyplot as plt 
plt.scatter(x[:,0],x[:,1])
# plt.show()

from scipy.cluster.hierarchy import dendrogram,linkage
linked =linkage(x,"single")
labellist = range(1,13)
dendrogram(linked, labels= labellist)
plt.show()

from sklearn.cluster import AgglomerativeClustering
model = AgglomerativeClustering(n_clusters= 2,linkage="single")
model.fit_predict(x)
print(model.labels_)
plt.scatter(x[:,0],x[:,1], c = model.labels_)
plt.show()