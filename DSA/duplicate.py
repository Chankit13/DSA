'''
task is to remove duplicate from sorted array

'''

arr= [-92,14,14,57,91,67]

def remove_duplicate(arr):
    n = len(arr)
    freq_map = {}
    for i in range(0,n):
        freq_map[arr[i]]=0
    j = 0
    for k in freq_map:
        arr[j]= k
        j+=1
    return j

print(remove_duplicate(arr))
print(arr)
    
'''
but this is not the optimal solution as two iteration are htere
time complexity is O(2N) which is similar to O(N) but not equal to n

'''

# optimal solution

arr= [-92,-92,14,14,57,91,67]
def optimal_sol(arr):
    n = len(arr)
    if n==1:
        return 1
    i = 0
    j= i+1
    while j<n:
        if arr[i]!=arr[j]:
            i+=1
            arr[i],arr[j]= arr[j],arr[i]
        j+=1
    return i+1

print(optimal_sol(arr))

# time complexity is O(N)
# task is performed in single iteration