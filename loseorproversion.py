sp = int(input('enter selling price'))
cp = int(input('enter cost price'))

if sp==cp:
         print('no profit, no loss')
else:
    if sp > cp:
            profit = sp - cp
            p=(profit/cp)*100
            print('profit is:',profit)
            print('profit percantage is',p)
    else:
        loss = cp - sp
        l=(loss/cp)*100
        print('loss is:',loss)
        print('loss percantage is',l)
