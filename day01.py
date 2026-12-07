import numpy as np

arr = np.genfromtxt("inputs/day01.txt", delimiter="\n")

ids, counts = np.unique(arr, return_counts=True)

sorted_idx = np.argsort(counts)[:3]
sort_ids = ids[sorted_idx]

print(f"Most common IDs: {sort_ids}")
print(f"Product: {sort_ids.prod()}")