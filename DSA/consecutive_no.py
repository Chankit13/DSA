'''
find the most consecutive number in an array

'''

num = [1,1,0,1,0,1,1,1,1,0,1,1,1,1,1]

n= len(num)
count= 0
max_count=0
for i in range(0,n):
    if num[i]==1:
        count+=1
    else:
        max_count= max(max_count,count)
        count= 0
max_count = max(max_count,count)
print(max_count)
# time complexity = O(N)
#Space complexity = O(1)
