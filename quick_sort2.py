#!/usr/bin/env python3
"""Quick sort — average O(n log n) with median-of-three pivot."""
import sys, random, time
comps = 0
def quicksort(arr, lo=0, hi=None):
    global comps
    if hi is None: hi = len(arr)-1
    if lo >= hi: return
    # median of three
    mid = (lo+hi)//2
    if arr[lo] > arr[mid]: arr[lo], arr[mid] = arr[mid], arr[lo]
    if arr[lo] > arr[hi]: arr[lo], arr[hi] = arr[hi], arr[lo]
    if arr[mid] > arr[hi]: arr[mid], arr[hi] = arr[hi], arr[mid]
    arr[mid], arr[hi-1] = arr[hi-1], arr[mid]
    pivot = arr[hi-1]; i = lo; j = hi-1
    while True:
        i += 1; comps += 1
        while arr[i] < pivot: i += 1; comps += 1
        j -= 1
        while arr[j] > pivot: j -= 1; comps += 1
        if i >= j: break
        arr[i], arr[j] = arr[j], arr[i]
    arr[i], arr[hi-1] = arr[hi-1], arr[i]
    quicksort(arr, lo, i-1); quicksort(arr, i+1, hi)
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    arr = random.sample(range(n*10), n)
    print(f"Input:  {arr[:20]}")
    t = time.time(); quicksort(arr); t = time.time()-t
    print(f"Sorted: {arr[:20]}")
    print(f"N={n}, comparisons={comps}, time={t:.4f}s")
