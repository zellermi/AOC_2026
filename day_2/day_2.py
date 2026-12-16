
import numpy as np


infile_1 = 'in_2.txt'
with open(infile_1) as f: 
    data_1 = f.read().strip()
lines_1 = [x.strip() for x in data_1.split('\n')]

#Example Robot commands
test = [['obbvb',16], ['roygbv',11], ['vbgyor',30], ['vvvvvv',35]]


print('puzzle input:', data_1)
print('data type:', type(data_1))

#Robot tracking structured as: 'roygbvr'
#red (r), orange (o), yellow (y), green (g), blue (b), and violet (v)
#------------------------------------Part 1------------------------------------
print('\n ------------------------------------Part 1------------------------------------')
order = 'roygbvr'
sum = 0; all_sums = []
current = 'r'
current_index = order.index(current)
#command = test[3][0] #Testing samples
command = data_1
for i in range(len(command)):
    #print(order[current_index], command[i])
    if (order[current_index] == command[i]):
        sum += 6
        #print('added 6 to the sum')
    else:
        if (order.index(command[i]) < current_index): #Overflow case
            res = 6 - current_index + order.index(command[i])
            sum += res
        else:    
            res = abs( order.index(command[i]) - current_index )
            sum += res
        #print('order.index:', order.index(command[i]), '\n current index:', order.index(current))
        #print('sum:', sum)
        current = command[i]
        current_index = order.index(current)
all_sums.append(sum)

print('all results:', all_sums)

#------------------------------------Part 2------------------------------------
print('\n ------------------------------------Part 2------------------------------------')
from collections import Counter

def order_command(counter, key, command):
    for i in range(counter[key]):
        command.append(key)
    return command

#Robot tracking structured as: 'roygbvr'
infile_2 = 'in_2.txt'
with open(infile_2) as f: 
    data_2 = f.read().strip()
#lines_2 = [x.strip() for x in data_2.split('\n')]

data_2 = [char for char in data_2]#separated by each caracter
#print('data_2:', data_2)

counter = Counter(data_2) # Creates a dictionary with the times they shosw up {a:3, b:2,...}
#keys = counter.keys()
#keys = ['r', 'o', 'y', 'g', 'b', 'v'] #Ordered keys
keys = ['r', 'v', 'b', 'g', 'y', 'o'] #Optimaly ordered keys
command = []
for c in keys:
    command = order_command(counter, key=c, command=command)

order = 'roygbvr'
sum = 0; all_sums = []
current = 'r'
current_index = order.index(current)

for i in range(len(command)):
    if (order[current_index] == command[i]):
        sum += 6
        #print('added 6 to the sum')
    else:
        res = abs( order.index(command[i]) - current_index )
        sum += res
    current = command[i]
    current_index = order.index(current)

all_sums.append(sum)
print('all results:', all_sums)





