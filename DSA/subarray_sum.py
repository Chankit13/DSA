# find the maximum subarray sum
# kadane algorithm 

nums= [-2,1,-3,4,-1,2,1,-5,4]

def maximum_subarray(nums):
    pass

p= int(input("enter number"))
q= int(input("enter number"))
r=int(input("enter a number"))
iteration = 0

def find_iteration(p,q,r,iteration):
    if p==q and p==r:
        return iteration
    if p > q or p > r:
        print(" They will never meet (values crossed each other)")
        return None
    else:
        return find_iteration(p+1,q-1,r-1,iteration+1)

print(find_iteration(p,q,r,iteration))
    