# import numpy as np
# import matplotlib.pyplot as plt
# x =np.arange(-3, 3, 0.25)
# y =np.arange(-2, 2, 0.25)
# a,b =np.meshgrid(x,y)
# z1 = np.exp((-2 *a **2) - (-2 * b ** 2))
# z2 = np.exp(-2 * ((a - 1) ** 2) - ((b -1)**2))
# z = (z1 - z2)**2
# print(z)
# fig =plt.figure()
# ax = plt.axes(projection= "3d")
# ax.plot_surface(a,b,z)
# plt.show()
# ===========================2===================================
# import numpy as np
# import matplotlib.pyplot as plt
# x =np.arange(-5, 5, 0.25)
# y =np.arange(-5, 5, 0.25)
# X,Y =np.meshgrid(x,y)
# r = np.sqrt(X ** 2 + Y ** 2)
# Z =np.sin(r)
# fig =plt.figure()
# ax =plt.axes(projection = "3d")
# ax.plot_surface(X,Y,Z)
# plt.show()

#================================================================


x = input("say")
if words := x.split():
    print(words)
    count = len(words)
    print(count)


    