import heapq
import random
import time


# 1.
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


# 2.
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

# Min heap keeps the k largest values so heap[0] is the kth largest in O(log k) time.


# 3.
def two_sum(nums, target):
    seen = {}
    for i in range(len(nums)):
        need = target - nums[i]
        if need in seen:
            return [seen[need], i]
        seen[nums[i]] = i
    return []

# Dictionary stores seen values for O(1) lookup, avoiding nested loops for O(n) time.


# 4.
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
        heapify(nums, n, 0)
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
