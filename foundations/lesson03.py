site = 'Karnaphuli River' # store text; the quotes are required and must match
print (len(site))         # len () counts the items in a value; for text, the characters

print (site.upper())
print(site.lower())

print ('Site: ' + site)

# print ('Temperature: ' + 29) # will show an error
#Fixing methods are below

print('Temperature: ' + str(29)) # str() turns the number into the text first
#str() is a built in function that converts a value to text

print (f'Temperature: {29}')

ph = 7.4
print (site + ': pH = ' + str(ph))
print (site + ': pH = ' + str(ph))

print(f'{site}: pH = {ph}')

# Task 1
river = 'Karnaphuli River'
pH = 7.4 
print(f'{river} has a ph of {pH} ')

#Task 2
city = 'dhaka'
print(city.upper())
print(len(city))

#Task 3
print ('Site ' + 'A')

#Task 4
#print ('Temperature: ' + 29)  # Showed an erro
#Fixes are below

print('Temperature: ' + str(29))
print(f'Temperature: {29}')


