# Hashing using List

n = [1,5,3,3,6,6,6,10,8,9]
m = [10,110,1,9,5,67,2]

# create a hash list with all element 0
hash_list = [0]* 11
 # step 1 : iterate through n and update hash_list
for i in n:
    hash_list[i] += 1

for i in m:
    if i>10 or i<1:
        print(f" {i} is present 0 times")
    else:
        print(f" {i} is present {hash_list[i]} times ")