def print_function(x: int, character: str) -> str:
    result = ''
    if x ==0:
        result = 'banana'
        print(result)

    else:
        result = x* character + ' ' +'banana'
        print(result)

    # print(f'{character*x} batman')



# character = 'na'
# print(f'{character*4} batman')

print_function(1, 'na')

