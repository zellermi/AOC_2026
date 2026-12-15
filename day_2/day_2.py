
import numpy as np

infile = 'in_2.txt'
with open(infile) as f: 
    data = f.read().strip()
lines = [x.strip() for x in data.split('\n')]

#Example Robot commands
test = [['obbvb',16], ['roygbv',11], ['vbgyor',30], ['vvvvvv',35]]


print('puzzle input:', data)
print('data type:', type(data))

#Robot tracking structured as: 'roygbvr'
#red (r), orange (o), yellow (y), green (g), blue (b), and violet (v)
order = 'roygbvr'
sum = 0; all_sums = []
current = 'r'
current_index = order.index(current)
#command = test[3][0] #Testing samples
command = data
for i in range(len(command)):
    print(order[current_index], command[i])
    if (order[current_index] == command[i]):
        sum += 6
        print('added 6 to the sum')
    else:
        if (order.index(command[i]) < current_index): #Overflow case
            res = 6 - current_index + order.index(command[i])
            sum += res
        else:    
            res = abs( order.index(command[i]) - current_index )
            sum += res
        print('order.index:', order.index(command[i]), '\n current index:', order.index(current))
        print('sum:', sum)
        current = command[i]
        current_index = order.index(current)
all_sums.append(sum)

print('all results:', all_sums)




