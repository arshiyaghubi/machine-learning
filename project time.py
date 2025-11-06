import random
f1_g = 7
f1_b = 25

f2_g = 20
f2_b = 48

f3_g = 23
f3_b = 60

n = 1000
sf1 = 0
sf2 = 0
sf3 = 0
for i in range(n) :
    x = random.uniform(f1_g, f1_b)
    sf1 += x
    y = random.uniform(f2_g, f2_b)
    sf2 += y
    z = random.uniform(f3_g, f3_b)
    sf3 += z


mf1 = sf1 / n
mf2 = sf2 / n
mf3 = sf3 / n
total = mf1 + mf2 + mf3
print(mf1)
print(mf2)
print(mf3)
print(total)
