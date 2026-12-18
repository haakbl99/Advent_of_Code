from collections import Counter
from idlelib.browser import file_open
from itertools import product
ids = []
with open("IDs", "r") as f:
    for line in f:
        ids.append(int(line))
counts = Counter(ids)
print(counts)


firsts = [sublist[0] for sublist in counts.most_common()[-3:]]
print(firsts)
import math
product = math.prod(firsts)
print(product)
