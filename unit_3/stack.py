def reverse_str(word):
    # understanding ... given a string look for the last string 
    # if the string is empty just return the string..

    #plan
    # creating an empty list:
    #then appending the string from the last place to a list or concatinate the lsit ( but isnt the list immuatble)

    index = len(word)
    new_word = ""
    if index == 0:
        return word
    

    for i in range(index):
        new_word += word[index-1]
        print(new_word)
        # index -= 1
    
    return new_word
        



    # if word: # if the string is not empty:
    # else:
    #     return word

print(reverse_str("Lenish"))
print(reverse_str(''))
print(reverse_str('a'))



# check 

# for letter in word:
#     new_word += letter # so i can use this 

# print(new_word)
    
# splices 

# so this  thing goes from 0 but splices i need [:-1] os [:i+1]

# for i in range(len(word)):
#     new_word += word[:-i+1]

# print(new_word)
    






# c = ''
# if c:
#     print("Empty string is true")

# else:
#     print("Empty fasle")








