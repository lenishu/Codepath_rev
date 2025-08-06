def welcome() -> None:
    print('Welcome to The Hundred Acre Wood!')

def greeting(name:str) -> str:
    print(f'Welcome to The Hundred Acre Wood {name} the Pooh! My name is Christopher Robin.')

def print_catchphrase(character: str) -> str:
    if character == 'Pooh':
        print(' Ohbother')
    elif character == 'Tigger':
        print('TTFN: Ta-ta for now!')
    else:
        print(f"Sorry! I don't know {character}'s catchphrase!")


def main():
    print_catchphrase('Lenish')

if __name__ == '__main__':
    main()