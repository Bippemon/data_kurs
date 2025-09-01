import numpy as np

random_list = []
for i in range(10):
    random_list.append(np.random.randint(1, 100))

mean = np.mean(random_list)
print(f"median: {mean}")

floats = np.random.rand(3, 4)
print("----------------")
print(floats)
print("----------------")

multi = []
print(multi)
for i in range(3):
    new_list = []
    for x in range(4):
        new_list.append(np.random.randint(0, 2))
    multi.append(new_list)

print(f"multi : {multi}\n10 ran: {random_list}")
np.save("files_numpy/10.npy", random_list)
np.save("files_numpy/multi.npy", multi)

