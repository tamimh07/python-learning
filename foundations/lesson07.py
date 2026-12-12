ph_values = [7.0, 6.5, 7.5, 8.0, 6.5]
for value in ph_values:
    print(value) 

for value in ph_values:
    print(f'pH {value}: difference from 7 is {value - 7: .1f}')

total = 0
for value in ph_values:
    total = total + value
print (total)
print(total / len(ph_values))

readings = [7.2, 6.4, 7.5, 8.9, 6.9]
PH_MIN = 6.5
PH_MAX = 8.5
count_out = 0

for value in readings:
    if value < PH_MIN or value > PH_MAX:
        print (f'{value} is out of range')
        count_out = count_out + 1
print (f'{count_out} of {len(readings)} readings out of range')

#Part 5
for number in range (3):
    print(number)
print (list(range(5)))

# Task 1
temps = [29, 31, 28, 30, 33]
for temp in temps:
    print(f'Temperature: {temp} C')

#Task 2
for temp in temps:
    print(f'Temperature {temp} C = {temp*9/5+32: .1f} F ')

# Alternative
# temps = [29, 31, 28, 30, 33]
# for temp in temps:
#     fahrenheit = temp * 9/5 + 32
#     print (f'Temperature {temp} C = {fahrenheit} F')


# Task 3
total = 0
for temp in temps: 
    total = total + temp
print (total)
print (total/ len(temps))
print (sum(temps))

# Task 4
heat_limit = 32
hot_days = 0
for temp in temps:
    if temp > heat_limit:
        hot_days = hot_days + 1

print(f'{hot_days} of {(len(temps))} days above {heat_limit}')