import numpy as np

arr = np.genfromtxt("inputs/day01.txt", delimiter="\n")

ids, counts = np.unique(arr, return_counts=True)

sorted_idx_hi = np.argsort(-counts)[:3]
sorted_idx_lo = np.argsort(counts)[:3]

sort_ids_hi = ids[sorted_idx_hi]
sort_ids_lo = ids[sorted_idx_lo]

print(f"Most common IDs: {sort_ids_hi}")
print(f"\tProduct: {sort_ids_hi.prod()}")

print(f"Least common IDs: {sort_ids_lo}")
print(f"\tProduct: {sort_ids_lo.prod()}")