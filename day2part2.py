from collections import Counter
path =[]
with open ('day2_input.txt') as f: 
    for x in f : 
        for i in x:
            if i !='\n':
                    path.append(i)
waypoints = ['r','o','y','g','b','v']
distance = 0 
frequency = Counter(path)
for color in waypoints:
    for k,v in frequency.items():
        if color == k:
            distance += (v-1)*6

distance = distance + 6+5+5+5+4
print(distance)