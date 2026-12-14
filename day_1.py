

import numpy as np
import matplotlib.pyplot as plt
import math
from collections import Counter

#Consider
'''
with open(infile) as f:
    data = f.read().strip()
'''
#infile = 'test.txt'
infile = 'in_1.txt'
data = open(infile).read().strip()
lines = [int(x.strip()) for x in data.split('\n')]
 
#Find three most common numbers in the input file
print(lines)
print(type(lines[0]))

counter = Counter(lines) # Creates a dictionary with the times they shosw up {a:3, b:2,...}
most_common = counter.most_common()
most_common = most_common[-3:]

factors = [x[0] for x in most_common]
res = math.prod(factors)
print('Result:', res)
#Get the shape:
#arr = np.array(most_common)
#print('Data shape:', arr.shape)
#############







