# HASHING USIGN DICTONARY
 
num = [1,2,3,2,3,4,5,6,7,7,7,8,9]
hash_map = {}
for i in range(0,len(num)):
    hash_map[num[i]] = hash_map.get(num[i], 0)+ 1 
print(hash_map[7])