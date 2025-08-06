#problem 1

def reverse_sentence(sentence):
    #understand: 
    # using split function to tokenize the sentence 

    words = sentence.split()
    reversed_words = ''
    for word in words[::-1]:
        reversed_words += word + " "

        # print(word)
    print(reversed_words)


sentence = "tubby little cubby all stuffed with fluff"
reverse_sentence(sentence)

# sentence = "Pooh"
# reverse_sentence(sentence)


#problem 2: 


def goldilocks_approved(nums):
    for n in num:
        if n != max(nums) and n != min(num):
            return n


num = [1, 2, 3, 4]
print(goldilocks_approved(num))


#problem 3:

def delete_minimum_elements(hunny_jar_sizes):
    result = []

    while hunny_jar_sizes:
        result.append(min(hunny_jar_sizes))
        hunny_jar_sizes.remove(min(hunny_jar_sizes))

    return result



	


hunny_jar_sizes = [5, 3, 2, 4, 1]
print(delete_minimum_elements(hunny_jar_sizes))

hunny_jar_sizes = [5, 2, 1, 8, 2]
print(delete_minimum_elements(hunny_jar_sizes))


#problem 4:

def sum_of_digits(num):
    number = 0
    for i in range(len(str(num))):
       number += num % 10
    return number

def sum_of_digits_2(num):
    num = str(num)
    result = 0

    for i in num:
        print("Debugg" + i)
        result += int(i)

    return result
    

num = 423
print(sum_of_digits_2(num))

num = 4
print(sum_of_digits_2(num))
