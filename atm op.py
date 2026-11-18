opt = int(input('select desired no'))
match opt:
    case 1:
        print('total amount in account is 10000')
    case 2:
        amount = int(input('select desired amount'))
        if amount >10000:
            print('amount limit is exceed')
        else:
            print('request processed')
            print('remaining amount is:',10000-amount)
    case _:
        print('entered invalid details')

