ph_values = [7.0, 6.5, 7.5, 8.0, 6.5]
print (ph_values)
print (type(ph_values))
print(len(ph_values))
print(ph_values[0])
print(ph_values[1])
print(ph_values[-1])


print(max(ph_values))
print(min(ph_values))
print(sum(ph_values))
mean_ph = sum(ph_values) / len(ph_values)
print(mean_ph)
print(sorted(ph_values))
print(sorted(ph_values, reverse=True))

ph_values.append(8.5)
ph_values[0] = 7.2
print (ph_values)
print(len(ph_values))

print(7.5 in ph_values)
print(9.0 in ph_values)

# Task 1
temps =  [29, 31, 28, 30]
print (temps)
print(len(temps))

print(temps[0])
print(temps[-1])

#Task 2
print(max(temps))
print(min(temps))
temp_mean = sum(temps)/ len(temps)
print(temp_mean)

#Task 3
temps.append(33)
print(temps)
temps[0] = 27
print(temps)
print(len(temps))

# Task 4
print (31 in temps)
print (40 in temps)

heat_limit = 32
if max(temps) > heat_limit:
    print('Heat warning')
else: 
    print ('No heat warning')


# Task 5: 
# print (temps[10])

