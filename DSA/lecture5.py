# Implementation of frequenncy map using dictionay
# how to store frequency in form of key- value pair

# method 1 
num = [1,2,3,2,3,4,5,6,7,7,7,8,9]
freq_map = {}
for i in range(0,len(num)):
    if num[i] in freq_map:
        freq_map[num[i]] += 1
    else:
        freq_map[num[i]]= 1
print(freq_map[7])

# method 2 

num = [1,2,3,2,3,4,5,6,7,7,7,8,9]
hash_map = {}
for i in range(0,len(num)):
    hash_map[num[i]] = hash_map.get(num[i], 0)+ 1 
print(hash_map[7])