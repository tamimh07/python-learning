#part 1
ph = 7.4
print (ph > 7)
print (ph < 7)
print (ph >= 6.5)
print (ph <= 8.5)
print (ph == 7.4)
print (ph !=7.4)

print(type(ph > 7))

#part 2

do_mg_l = 6.2  # store dissolved oxygen
print (ph >= 6.5 and ph <= 8.5)
print (do_mg_l < 5 or ph > 9 )
print (not (do_mg_l < 5))
print (6.5 <= ph <=8.5)

# Part 3: storing an answer
is_in_range = 6.5 <= ph <= 8.5
print (is_in_range)


# Part 4: comparing text
city = 'Dhaka'  #store text
print(city == 'Dhaka')
print(city == 'dhaka')
print(city.lower() == 'dhaka')

# Task 1
pH = 6.2
print ( pH < 6.5)
print ( 6.5 <= pH <= 8.5)

# Task 2
DO = 4.8
print ( DO < 5.0)

# Task 3
PH = 7.1
DO = 5.5

is_safe = (6.5<= PH <= 8.5 and DO>=5.5)
print (is_safe)

PH = 7.1
DO = 4.2

is_safe = (6.5<= PH <= 8.5 and DO>=5.5)
print (is_safe)

# Task 4
city = 'Dhaka'
print (city == 'dhaka')
print (city.lower() == 'dhaka')

# Task 5
# print (ph =  7.4) # showed error
# fixing

print ( ph == 7.4)


