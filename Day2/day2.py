import time

start_time = time.time()
total_key = 0

def split_and_check(item):
    midpoint = len(item) // 2
    first_half,second_half = item[:midpoint],item[midpoint:]
    if first_half == second_half:
        global total_key
        total_key += int(item)

def check_repeating(item):
    for i in range(1,(len(item)//2)+1):
        sub_string = item[:i]
        number_of_times =  item.count(sub_string)
        if i*number_of_times == len(item):
            global total_key
            total_key += int(item)
            break
    

with open("day2.txt","r") as file:
    for line in file:
        items = line.split(",")
        
for item in items:
    first_item, second_item = item.split("-")
    for i in range(int(first_item),int(second_item)+1):
        split_and_check(str(i))
        check_repeating(str(i))

print(time.time() - start_time)