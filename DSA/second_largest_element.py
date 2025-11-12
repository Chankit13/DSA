# goal is to find second largest element in an array/list



nums= [-92,14,57,91,67]

def second_largest_element(nums):
    n= len(nums)
    largest= float("-inf")
    second_largest= float("-inf")
    for i in range(0,n):
        if nums[i]> largest:
            largest=nums[i]
    for i in range(0,n):
        if nums[i]> second_largest and nums[i] != largest:
            second_largest= nums[i] 
    return second_largest
output = second_largest_element(nums)
print(output)       
# time complexity = O(N+N) = O(2N) which is almost similar to O(N) but not equal to O(N)
# two iteration required

'''
Now this is the optimal solution
'''
arr= [-92,14,57,91,67]
def second_largest_optimal(arr):
    first_largest= float("-inf")
    second_largest= float("-inf")
    n = len(arr)
    for i in range(0,n):
        if arr[i]> first_largest:
            second_largest =first_largest 
            first_largest= arr[i]
        if arr[i]<first_largest and arr[i]>second_largest:
            second_largest= arr[i]
    return second_largest

print(second_largest_optimal(arr))
# time complexity is O(N)
# only single iteration is required