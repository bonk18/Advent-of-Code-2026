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
        if (xin == x) and (yin > y):
            side_length = yin-y
            cordinate_3 = (side_length+x,y)
            cordinate_4 = (side_length+x,yin)
            if cordinate_3 in data  and  cordinate_4 in data:
                count+=1
print(count)        