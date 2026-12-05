from collections import Counter
import math 
with open('day1_input.txt') as f:
    frequency = Counter(int(x) for x in f)
bottom_3 = [element for element,count in frequency.most_common()[-3:]] 
top_3 = [element for element,count in frequency.most_common(3)] 
print(f'Product of top 3 elements {math.prod(top_3)}')
print(f'Product of bottom 3 elements {math.prod(top_3)}')
