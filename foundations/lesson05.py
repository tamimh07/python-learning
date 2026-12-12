# Part 01
ph = 7.4
PH_MIN = 6.5
PH_MAX = 8.5

if ph < PH_MIN:
    print('Acidic')
elif ph > PH_MAX:
    print ('Alkaline')
else:
    print('Within range')

# Part 02
do_mg_l = 4.8
DO_MIN = 5.0
if do_mg_l < DO_MIN:
    print('Low oxygen')
print('Check finished')

# practice
# do_mg_l = 6.0
# DO_MIN = 5.0
# if do_mg_l < DO_MIN:
#     print('Low oxygen')
# print ('Check finished')

# Part 3
if 6.5 <= ph <= 8.5 and do_mg_l <= DO_MIN:
    print('Safe')
else:
    print('Check this sample')

#Task 1 and 2
ph1=7.4
PH_MIN1 = 6.0
PH_MAX1 = 8.0

if ph1 < PH_MIN1:
    print('Acidic')
elif ph1 > PH_MAX1:
    print('Alkaline')
else:
    print('Within range')

#Task 3
ph2 = 7.4
do_mg_l2 = 5.2
DO_MIN2 = 4.5

if ph2 > 7.0 and do_mg_l2 > DO_MIN2:
    print('Safe')
else: 
    print('Check this sample')

