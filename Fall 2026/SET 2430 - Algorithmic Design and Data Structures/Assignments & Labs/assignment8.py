# Assignment 8 - Searching Algorithms and Bubble Sort
import random


# 1. Random Search
def random_search(numbers, target):
    count = 0
    indices = random.sample(range(len(numbers)), len(numbers))
    for i in indices:
        count += 1
        print("checking:", numbers[i])
        if numbers[i] == target:
            print("Found at index:", i)
            print("Total comparisons:", count)
            return i
    print("NOT FOUND")
    print("Total comparisons:", count)
    return -1


# 2. Binary Search
def binary_search(student_ids, target):
    left = 0
    right = len(student_ids) - 1
    count = 0

    while left <= right:
        mid = (left + right) // 2
        count += 1
        print(f"left={left}, right={right}, mid={mid}, checking={student_ids[mid]}")
        if student_ids[mid] == target:
            print("Found at index:", mid)
            print("Total comparisons:", count)
            return mid
        elif student_ids[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    print("NOT FOUND")
    print("Total comparisons:", count)
    return -1


# 3. Bubble Sort (Optimized)
def bubble_sort(arr):
    nums = arr[:]
    swaps = 0
    n = len(nums)

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
                swaps += 1
                swapped = True
        print(f"Pass {i + 1}: {nums}")
        if not swapped:
            break

    print("Sorted list:", nums)
    print("Total swaps:", swaps)
    return nums


# Bonus: Find First and Last Position of Element in Sorted Array
def searchRange(nums, target):
    def find_first():
        left = 0
        right = len(nums) - 1
        pos = -1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                pos = mid
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return pos

    def find_last():
        left = 0
        right = len(nums) - 1
        pos = -1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                pos = mid
                left = mid + 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return pos

    return [find_first(), find_last()]


if __name__ == '__main__':
    print("--- 1. Random Search ---")
    numbers = [12, 3, 10, 20, 100, 23, 45, 8, 56, 30]
    for t in [100, 12, 99]:
        print(f"\nTarget = {t}")
        random_search(numbers, t)

    print("\n--- 2. Binary Search ---")
    student_ids = [
        102, 108, 115, 121, 130,
        142, 155, 163, 178, 185,
        192, 205, 218, 230, 245,
        260, 275, 288, 301, 315
    ]
    for t in [178, 102, 315, 200]:
        print(f"\nTarget = {t}")
        binary_search(student_ids, t)

    print("\n--- 3. Bubble Sort ---")
    test_lists = [
        [85, 42, 96, 58, 73, 31, 90, 65],
        [1, 2, 3, 4, 5, 6],
        [9, 8, 7, 6, 5, 4]
    ]
    for lst in test_lists:
        print(f"\nInput: {lst}")
        bubble_sort(lst)

    print("\n--- Bonus: searchRange ---")
    print(searchRange([5, 7, 7, 8, 8, 10], 8))
    print(searchRange([5, 7, 7, 8, 8, 10], 6))
    print(searchRange([], 0))
    print(searchRange([2, 2, 2, 2, 2], 2))
    print(searchRange([1, 2, 3, 4, 5], 3))
