[38,12,11,10]       
[38,12]      [11,10]
[38] [12]    [11][10]    ---------  [12 38  ]     [10 11]
def merge_sort(arr):
    if len[arr]<=1:
        return arr
    mid=len(arr)//2
    left=arr[:mid]
    right=arr[mid:]
    left=merge_sort(left)
    right=merge_sort(right)
    retrun merge(left, right)

def merge(left,right):
      result=[]
      i=0  #index from left array
      j=0 #index from right array
      while i <len(left) and j<len(right):
          if left[i]<=right[j]:
              result.append(left[i]):
              i+=1
         else:
              result.append(right[j]):
              j+=1
      while i<len(left):
          result.append(left[i])
          i+=1
      while i<len(right):
          result.append(right[j])
          j+=1
     return result

           
              


      

     class will resume at 10:05am
        
