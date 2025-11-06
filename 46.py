import numpy as np
x = ([[120,50,1],[60,20,2],[145,65,1],[130,45,3],[50,15,2]])
from sklearn.cluster import KMeans
se = []
for i in range (1,5) :
    model =KMeans(n_clusters = i, max_iter = 300)
    model.fit(x)
    se.append(model.inertia_)

import matplotlib.pyplot as plt
plt.plot(range(1,5),se)
plt.xlabel =("n")
plt.ylabel = ("elbow")
plt.show()
from sklearn.metrics import silhouette_score
s = []
for j in range(2,5) :
    model1 =KMeans(n_clusters = j)
    model1.fit(x)
    z = silhouette_score(x, model1.labels_)
    s.append(z)

plt.plot(range(2,5),s)


plt.show()