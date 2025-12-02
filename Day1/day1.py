current_position = 50  
code = 0
last_starting_position = current_position


with open("day1.txt","r") as file:
        for line in file:
            direction, amount = line[0], int(line[1:])
            before_amount = amount
            number_of_passes = 0
            if amount > 100:
                number_of_passes = int(amount/100)
                code += number_of_passes
                amount -= (100 * number_of_passes)

                        
            if "L" == direction:
                current_position -= amount
            elif "R" == direction:
                current_position += amount

            if current_position >= 100 or current_position <= 0 :
                if last_starting_position != 0:
                    code += 1

            if current_position >= 100:
                current_position -= 100
            elif current_position < 0:
                current_position += 100

            last_starting_position = current_position

        
print(code)