import random

secret = random.randint(1, 100)
print('Welcome to digit guess')


def is_valid(s):
    return s.isdigit() and 1 <= int(s) <= 100


def compare_num():
    total: int = 0
    while True:
        s = input('Enter digit from 1 to 100: ')
        if not is_valid(s):
            print('Try again. From 1 to 100')
            continue
        num = int(s)
        if num < secret:
            total += 1
            print('Your number is lower, try again')
        elif num > secret:
            total += 1
            print('Your number is higher, try again')
        else:
            print(f'Correct, congratulations. You needed only {total} tries.')
            break


compare_num()
