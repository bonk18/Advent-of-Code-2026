count =0
side_length = 0
line_number = 0  #change when encountering a new line to increase the row count 
item_number = 0 #goes to 0 whenever a new line is encountered
data=[]
with open ('day3_input.txt') as f:
    for x in f: 
        for i in x:
            if i != '\n':
                if i =='#':
                    data.append((line_number,item_number))
                item_number+= 1
        line_number +=1
        item_number = 0
for pos in data:
    x,y = pos 
    for i in range (data.index(pos)+1, len(data)):
        xin, yin = data[i]
        delta_x = xin-x
        delta_y=yin-y
        perpendicular_1 = (delta_y, -delta_x )
        perpendicular_2 = (-delta_y,delta_x)

        cordinate_3_1 = (x+perpendicular_1[0],y+perpendicular_1[1])
        cordinate_4_1 = (xin+perpendicular_1[0],yin+perpendicular_1[1])
        cordinate_3_2 = (x+perpendicular_2[0],y+perpendicular_2[1])
        cordinate_4_2 = (xin+perpendicular_2[0],yin+perpendicular_2[1])
        
        if (cordinate_3_1 in data  and  cordinate_4_1 in data):  
            count+=1

        if (cordinate_3_2 in data  and  cordinate_4_2 in data):
            count+=1
print(count//4)