sp = int(input('Enter selling price: '))
bp = int(input('Enter buying price: '))

if sp != bp:
    
    if sp > bp:
        profit = sp - bp
        pro = (profit / bp) * 100
        print('Profit amount is:', profit)
        print('Profit percentage:', pro, '%')
        
    else:
        lose = bp - sp
        l = (lose / bp) * 100
        print('Loss amount is:', lose)
        print('Loss percentage:', l, '%')

else:
    print('Selling price and buying price are equal (No profit, no loss).')
