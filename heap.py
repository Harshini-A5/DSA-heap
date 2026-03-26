#code for min heap tree
''' ex:10,4,1,15,20
(leaf > root)
       1
      / \
    4    5
    /\
   10 20
10>4-T
20>4-T
4>1-T
5>1-T '''

'''heapq:
import heapq
push
pop
peek 
heapify a list
heappushpop()'''

#code for heapq package operations
'''import heapq
heap=[]
heapq.heappush(heap,10)
heapq.heappush(heap,20)
heapq.heappush(heap,30)
heapq.heappush(heap,40)
heapq.heappush(heap,50)
print(heap)
p=heapq.heappop(heap)
print("removed element:",p)
print("the heap after poping:",heap)'''

#pushpop function in heapify
import heapq
arr=[20,5,10,7]
heapq.heapify(arr)
print(arr)
#print(heapq.heappushpop(arr,70))
#print(heapq.heappushpop(arr,12))
print(heapq.heappushpop(arr,12))
print(arr)




