class HashTable:
    def __init__(self, size):
        self.table = [[] for _ in range(size)]

    def hash_function(self, key):
        return key % len(self.table)

    def insert(self, key):
        index = self.hash_function(key)
        self.table[index].append(key)

    def search(self, key):
        index = self.hash_function(key)

        for value in self.table[index]:
            if value == key:
                return True

        return False


Practice – Calculate Hash Values

Using the hash function:
h(k)=k\%7

Insert the following values:
10, 22, 31, 4, 15


-------------how to use heapify() from imported heapq when you need largest 3 values-------------------

import heapq
scores = [75, 92, 88, 65, 99, 81, 95, 70]

# Convert scores to negative values
heap = [-score for score in scores]
heapq.heapify(heap)

# Extract the largest 3 scores
result = []

for _ in range(3):
    result.append(-heapq.heappop(heap))

print(result)
