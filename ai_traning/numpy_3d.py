import numpy as np

multi = []

for i in range(2):
    arr = []
    for x in range(3):
        arr2 = []
        for y in range(4):
            arr2.append(np.random.randint(1, 10))
            
        arr.append(arr2)
    
    multi.append(arr)

for i in multi:
    for x in i:
        print(f"median {np.median(x)}")

print(np.mean(multi, axis=1))

