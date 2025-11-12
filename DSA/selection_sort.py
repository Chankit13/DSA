# Implementation of sroting technique- selection sort
 
nums = [1,4,2,7,3,8,5,9,6]


def selection_sort(nums):
    n = len(nums)
    for i in range(n):
        minimum_index= i
        for j in range(i+1,n):
            if nums[j]< nums[minimum_index]:
                minimum_index= j
        nums[i],nums[minimum_index]= nums[minimum_index], nums[i]
selection_sort(nums)
print(nums)
# time complexity = O(N(N+1)/2) = O(N^2)
 # space complexity = O(1)
