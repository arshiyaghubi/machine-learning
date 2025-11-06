message = "hello , start the attack"

import numpy as np
key = np.array([[-2, -1, -3], [0,1,1], [4, 3, 4]])
n = len(key)
m = int(len(message)/n)
m = int(m+(len(message)-n * m))
mesnum = np.zeros((n,m))
k = 0


for i in range(n):
    for j in range(m):
        if k < len(message) :
            mesnum[i][j] = ord(message[k])
        else :
            mesnum[i][j] = ord(" ")
        k += 1

print(mesnum)
code = np.dot(key,mesnum)
print("message\n", mesnum)
print("-------------")
print("code\n",code)
