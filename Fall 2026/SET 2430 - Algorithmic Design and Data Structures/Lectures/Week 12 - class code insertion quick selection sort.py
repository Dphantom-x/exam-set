def insertion_sort(arr):
    # Start from index 1 (second element)
    for i in range(1, len(arr)):
        current = arr[i]      # Element to insert
        j = i - 1             # Start comparing from previous element
        
        # Shift elements right until correct position found
        while j >= 0 and arr[j] > current:
            arr[j + 1] = arr[j]   # Shift right
            j -= 1                # Move left
        
        # Insert current element into correct position
        arr[j + 1] = current
    
    return arr

# Test it
print(insertion_sort([5, 2, 4, 6, 1, 3]))



class ListNode:
    def __init__(self, val=0, next=None):
        self.val=val
        self.next=next

class Solution:
    def insertionSortList(self, head: ListNode) ->ListNode:
        dummy=ListNode(0)
        curr=head

        while curr:
            prev=dummy
            next_temp=curr.next
        #insert current node

        #move to the next original node
            
        return dummy.next

#completed code:


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def insertionSortList(self, head: ListNode) -> ListNode:
        dummy = ListNode(0)
        curr = head

        while curr:
            prev = dummy
            next_temp = curr.next

            # Find the correct insertion position
            while prev.next and prev.next.val < curr.val:
                prev = prev.next

            # Insert current node
            curr.next = prev.next
            prev.next = curr

            # Move to the next original node
            curr = next_temp

        return dummy.next


#quick sort-------------------------------------------------------------------------

def quick_sort(arr):
    if len(arr)<=1:
        return arr
    pivot=arr[-1]
    left=[]
    right=[]
    for  i in range(len(arr)-1):  #exclude the pivot
     # your code goes here
        if arr[i]<pivot:
             left.append(arr[i])
        else:
            right.append(arr[i])
    return quick_sort(left)+[pivot]+quick_sort(right)



#This is Quick Sort, a sorting algorithm that uses the Divide and Conquer strategy.
#Divide into left and right


[5384271]

Divide into left and right
Our pivot is 1.

The result:

LEFT
Numbers smaller than 1
Empty []

PIVOT
1

RIGHT
Numbers greater than or equal to 1
538427

Recursion (the most important part)
return quick_sort(left) + [pivot] + quick_sort(right)
This means:
- Sort the left side.
- Put the pivot in the middle.
- Sort the right side.


-----------------------------------------------------------------------------
Selection Sort is a sorting algorithm that repeatedly finds the smallest element in the unsorted portion of an array 
and moves it to the beginning.


def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        min_index = i

        # Find the smallest element
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        # Swap the smallest element with arr[i]
        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


arr = [6, 3, 8, 2, 7]
print(selection_sort(arr))



Task:
Selection Sort vs. Bubble Sort   
