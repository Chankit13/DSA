'''
right rotate an array by k places

'''
" bruteforce approach "
arr= [1,2,3,4,5,6,7,8,9]
k= int(input("enter number of rotation"))
n = len(arr)
rotation= k%n

for _ in range(0,rotation): # Time complexity = O(r)
    e= arr.pop() # time complexity = O(1)
    arr.insert(0,e) # Time complexity O(n)
print(arr) 

# Total time complexity O(n*r)
# space complexity = O(1)

''' 
using slicing

'''
arr= [1,2,3,4,5,6,7,8,9]
n= len(arr)
k = int(input("enter number of ratation"))
k = k%n
arr[:]= arr[n-k:] + arr[:n-k]
print(arr)
# time complexity = O(N)
# space complexity = O(1)

'''
without slicing approach
'''

arr= [1,2,3,4,5,6,7,8]
n= len(arr)
k = int(input("enter number of rotate"))
def reverse_array_right(arr,left, right):
    while left<right:
        arr[left],arr[right]= arr[right],arr[left]
        left+=1
        right-=1

reverse_array_right(arr,n-k,n-1) # reverse last k element
reverse_array_right(arr,0,n-k-1) # reverse remaining first element
reverse_array_right(arr,0,n-1) # reverse whole array
print(arr)

# time complexity = k/2 + n-k/2 + n/2= O(N)
# Space complexity = O(N)
