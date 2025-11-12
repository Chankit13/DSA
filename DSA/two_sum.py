# two sum problem
'''
task is to find two number whise sum is equal to target number
'''
# only use element once
# only one solution exists

nums= [5,9,1,2,4,15,6,3]
target = 13

def two_sum(nums,target):
    hash_map={}
    for i  in range(0,len(nums)):
        remaining= target-nums[i]
        if remaining in hash_map:
            return hash_map[remaining],i
        hash_map[nums[i]]=i

# time complexity= O(N)
#space complexity= O(N)