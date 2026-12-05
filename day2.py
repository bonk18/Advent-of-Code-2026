path =[]
with open ('day2_input.txt') as f: 
    for x in f : 
        for i in x:
            if i !='\n':
                    path.append(i)
waypoints = ['r','o','y','g','b','v']
distance = 0
current_pos = waypoints[0]

for pos in path:
        next_pos = pos
        if waypoints.index(next_pos) > waypoints.index(current_pos):
            distance += waypoints.index(next_pos)- waypoints.index(current_pos)
        elif waypoints.index(next_pos) <= waypoints.index(current_pos):
            distance += len(waypoints) - (waypoints.index(current_pos) - waypoints.index(next_pos))
        current_pos = pos
        
print(distance)

