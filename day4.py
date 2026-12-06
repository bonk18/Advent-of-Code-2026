data =[]
with open('day4_input.txt') as f:
    for x in f:
        data.append(x.split('\n')[0])
cost = 0
for barcode in data:
    for length in range(1,len(barcode)+1):
        instruction = {} # color_id : color
        valid = True

        for index,color in enumerate(barcode):
            if color == "?":
                continue

            color_id = index%length
            if color_id not in instruction:
                instruction[color_id] = color
            elif instruction[color_id] !=color:
                valid = False 
                break
        if valid: 
            cost+=length
            break

print(f'Total cost : {cost}')
