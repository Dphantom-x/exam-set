# Assignment 10 - Sorting, Min Heap, Hash Table, and Performance Comparison
import heapq
import random
import time


# 1. Sorting an Array in O(n log n) Time (Merge Sort)
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


def merge(left, right):
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    while i < len(left):
        result.append(left[i])
        i += 1
    while j < len(right):
        result.append(right[j])
        j += 1
    return result


# 2. Kth Largest Element in a Stream (Min Heap)
class KthLargest:
    def __init__(self, k, nums):
        self.k = k
        self.heap = nums[:]
        heapq.heapify(self.heap)
        while len(self.heap) > self.k:
            heapq.heappop(self.heap)

    def add(self, val):
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]

# Why a Min Heap is suitable:
# By keeping only the k largest elements in a Min Heap, the smallest of those k
# elements sits at the root (heap[0]), which is the kth largest overall.
# Each add() takes O(log k) time and O(k) space instead of re-sorting.


# 3. Two Sum (Hash Table / Dictionary)
def two_sum(nums, target):
    seen = {}
    for i in range(len(nums)):
        need = target - nums[i]
        if need in seen:
            return [seen[need], i]
        seen[nums[i]] = i
    return []

# How the hash table helps:
# Instead of checking every pair with a nested loop in O(n^2) time,
# we store each visited number and its index in a dictionary.
# Checking if (target - nums[i]) is in the dictionary takes O(1) average time,
# so the whole search finishes in O(n) time.


# 4. Bonus: Sorting Algorithm Performance Comparison
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]
    left = []
    right = []
    for i in range(len(arr) - 1):
        if arr[i] <= pivot:
            left.append(arr[i])
        else:
            right.append(arr[i])
    return quick_sort(left) + [pivot] + quick_sort(right)


def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


def heap_sort(arr):
    nums = arr[:]
    n = len(nums)
    for i in range(n // 2 - 1, -1, -1):
        heapify(nums, n, i)
    for i in range(n - 1, 0, -1):
        nums[0], nums[i] = nums[i], nums[0]
        heapify(nums, i, 0)
    return nums


def compare_sorting_algorithms():
    algorithms = {
        "Merge Sort": merge_sort,
        "Quick Sort": quick_sort,
        "Heap Sort": heap_sort
    }
    sizes = [100, 1000, 10000]

    print(f"{'Algorithm':<14} {'n=100 (s)':<14} {'n=1000 (s)':<14} {'n=10000 (s)':<14}")
    print("-" * 56)

    datasets = {}
    for size in sizes:
        datasets[size] = [random.randint(1, 100000) for _ in range(size)]

    for name, sort_func in algorithms.items():
        times = []
        for size in sizes:
            data = datasets[size][:]
            start = time.perf_counter()
            sort_func(data)
            end = time.perf_counter()
            times.append(f"{end - start:.6f}")
        print(f"{name:<14} {times[0]:<14} {times[1]:<14} {times[2]:<14}")


if __name__ == '__main__':
    print("--- 1. Merge Sort ---")
    nums1 = [38, 12, 11, 10, 5, 27]
    print("Input:", nums1)
    print("Sorted:", merge_sort(nums1))

    print("\n--- 2. KthLargest ---")
    kth = KthLargest(3, [4, 5, 8, 2])
    print("add(3):", kth.add(3))
    print("add(5):", kth.add(5))
    print("add(10):", kth.add(10))
    print("add(9):", kth.add(9))
    print("add(4):", kth.add(4))

    print("\n--- 3. Two Sum ---")
    print("Result:", two_sum([2, 7, 11, 15], 9))

    print("\n--- 4. Bonus: Sorting Performance Comparison ---")
    compare_sorting_algorithms()
