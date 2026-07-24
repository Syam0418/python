a = int(input('enter a number'))
if a%5 == 0 and a%11 == 0:
    print('given no divided by 11 and 5')
else:
    if a%5 == 0:
        print('given no divided by 5')
    else:
        if a%11 == 0:
            print('given no divided by 11')
        else:
            print('given no is not divisable by 11 and 5')
