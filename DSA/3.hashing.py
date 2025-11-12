# hashing of characters
m = ["a", "b","c","d","d","d"]
n = ["d"]
hash_list= [0]*26

# pre store the value in hash_list
for ch in m :
    ascii_val= ord(ch)
    value = ascii_val-97
    hash_list[value] +=1
print(hash_list)

# fetch the value 
for ch in n:
    ascii_val = ord(ch)
    value= ascii_val-97
    print(hash_list[value])