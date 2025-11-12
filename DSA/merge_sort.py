# work on divide and merge technique 
'''
step 1: divide the array
step 2 : sort the divided array
step 3: merge the sorted array 

'''

arr = [1,4,2,7,3,8,5,9,6]

def divide_array(arr):
    if len(arr)<=1:
        return arr
    mid = len(arr)//2
    left_array= arr[:mid]
    right_array = arr[mid:]
    left = divide_array(left_array)
    right = divide_array(right_array)
    return merge_array(left,right)


def merge_array(left_array, right_array):
    result= []
    i, j =0,0
    n= len(left_array)
    m = len(right_array)
    while i<n and j<m:
        if left_array[i]<= right_array[j]:
            result.append(left_array[i])
            i+=1
        else:
            result.append(right_array[j])
            j+=1
    if i<n:
        while i<n:
            result.append(left_array[i])
            i+=1
    if j<m:
        while j<m:
            result.append(right_array[j])
            j+=1
    return result

print(divide_array(arr))

# time complexity = O(NlogN)
# space complexity= o(N)