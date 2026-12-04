import numpy as np

data = np.loadtxt("./data/input_1.txt", dtype=int).tolist()

data_dict = {}

for num in data:
    data_dict[num] = data_dict.get(num, 0) + 1

sorted_desc = dict(sorted(data_dict.items(), key=lambda item: item[1], reverse=True))

top3 = list(sorted_desc.keys())[:3]

result = top3[0] * top3[1] * top3[2]

print(f"Result for the three most common: {result}")

sorted_asc = dict(sorted(data_dict.items(), key=lambda item: item[1]))

top3 = list(sorted_asc.keys())[:3]

result = top3[0] * top3[1] * top3[2]

print(f"Result for the three least common: {result}")