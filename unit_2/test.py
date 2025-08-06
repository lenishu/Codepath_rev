# def find_min_index_of_repeating(arr):
#     dictionary = {}
#     for i, item in enumerate(arr[:-1]):
#         dictionary[i] = 


lst = [1,2,3,4,2]
dictionary = {}

for i, item in enumerate(lst):
    # print(item)
    if item not in dictionary:
          dictionary[item] = i 
    else:
         print(dictionary[item])


# print(dictionary)
# print(dictionary.get(1))

# fruits_quantity = {'apple': 2, 'banana' : 3}
# print(fruits_quantity.get('banana'))


