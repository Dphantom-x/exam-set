#Searching Algorithms:
       #       #1 linear search

numbers=[1,2,4,10]
target=11
#O(n)

for i in range(len(numbers)):
    print('checking:', numbers[i])
    if numbers[i]==target:
        print('Found at index: ', i)
        break
    else:
        print('NOT FOUND')
print('-----Random search: ')
   #  2. random search
import random
while True:
     index=random.randint(0,len(numbers)-1)
     guess=numbers[index]
     print('------checking:', numbers[index])
     if guess==target:
           print('-----Found at index: ', index)
           break
      #else:
      #  print('-----NOT Found --')


  
       

#add 'NOT FOUND' case
# track on number of comparison
# avoid checking on the same value
      random.sample(range(numbers),len(numbers))
      #or #use checked=[]
count=0
indices= random.sample(range(0,len(numbers)),len(numbers))
for i in indices:
    count=+=1
    pirnt('checking: ',nummbers[i])

    if nummbers[i]==target:
           print('-----Found at index: ', i)
           break
else:
    print('Not Found')
print('counter....')


      # 3. binary search
         #practice compelte binary seach solution, you may also create a function/class
              # add a counter tracks how many elements have been checked
numbers=[1,2,4,10]
target=11
left=0
right=len(numbers)-1

while left<=right:
    mid=(left+right)//2
    print('checking on: ', numbers[mid])
    if numders[mid]==target:
        print('FOUND at:')
        break
    elif: numbers[mid]<target:
        left=mid+1
    else:
        right=mid-1
print('') 
   

 --------------------------Sorting Algorithms
 
def bubblesort():
    arr=[11,10,8,2]
    comparions=0

    for i in range(len(arr)):
        for j in range(0,len(arr)-i-1):
            comparions+=1
            if arr[j]<arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[i]
            




