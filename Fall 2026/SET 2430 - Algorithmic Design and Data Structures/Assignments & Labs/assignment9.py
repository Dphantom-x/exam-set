# Assignment 9 - Sorting Game Scores and Finding the K Smallest Values

# 1. Ranking Game Scores (Bubble Sort)
def bubble_sort(scores):
    arr = scores[:]
    swaps = 0
    n = len(arr)

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
                swapped = True
        if not swapped:
            break

    return arr, swaps


# 2. Finding the K Cheapest Products (Selection Sort)
def find_k_cheapest(prices, k):
    arr = prices[:]
    n = len(arr)
    limit = min(k, n)

    for i in range(limit):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr[:limit]


# 3. Processing Incoming Temperature Readings (Insertion Sort approach)
def insert_temperature(temperatures, new_temperature):
    arr = temperatures[:]
    arr.append(new_temperature)
    j = len(arr) - 2

    while j >= 0 and arr[j] > new_temperature:
        arr[j + 1] = arr[j]
        j -= 1

    arr[j + 1] = new_temperature
    return arr


# 4A. Quick Sort - Sorting Order Processing Times
def quick_sort(times):
    if len(times) <= 1:
        return times
    pivot = times[-1]
    left = []
    right = []
    for i in range(len(times) - 1):
        if times[i] <= pivot:
            left.append(times[i])
        else:
            right.append(times[i])
    return quick_sort(left) + [pivot] + quick_sort(right)


# 4B. Merge Sort - Sorting Customer Orders
def merge_sort(orders):
    if len(orders) <= 1:
        return orders
    mid = len(orders) // 2
    left = merge_sort(orders[:mid])
    right = merge_sort(orders[mid:])
    return merge(left, right)


def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i][1] <= right[j][1]:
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


# 5. Bonus - Sort Colors (in-place, one-pass)
def sort_colors(nums):
    low = 0
    mid = 0
    high = len(nums) - 1

    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1

    return nums


if __name__ == '__main__':
    print("--- 1. Bubble Sort ---")
    scores = [5, 1, 4, 2, 8]
    sorted_scores, total_swaps = bubble_sort(scores)
    print("Sorted scores:", sorted_scores)
    print("Total swaps:", total_swaps)

    print("\n--- 2. Find K Cheapest ---")
    prices = [45, 12, 78, 23, 8, 56, 15]
    print(find_k_cheapest(prices, 3))

    print("\n--- 3. Insert Temperature ---")
    print(insert_temperature([12, 18, 21, 25, 30], 20))
    print(insert_temperature([10, 15, 20, 25], 30))

    print("\n--- 4A. Quick Sort ---")
    times = [45, 12, 78, 23, 8, 56, 15]
    print(quick_sort(times))

    print("\n--- 4B. Merge Sort ---")
    orders = [
        ("A101", 45),
        ("A102", 12),
        ("A103", 78),
        ("A104", 23),
        ("A105", 8)
    ]
    print(merge_sort(orders))

    print("\n--- 5. Bonus: Sort Colors ---")
    nums1 = [2, 0, 2, 1, 1, 0]
    sort_colors(nums1)
    print(nums1)

    nums2 = [2, 0, 1]
    sort_colors(nums2)
    print(nums2)
