# Here is the code to find the largest element in list/array


nums= [-92,14,57,91,67]

def largest_element(nums):
    largest= nums[0] # can use -inf as well
    n = len(nums)
    for i in range(0,n):
        if nums[i]> largest:
            largest= nums[i]
    return largest
a= largest_element(nums)
print(a)

# time complexity = O(N) [for loop]
# space complexity = O(1) [constant number of variables]