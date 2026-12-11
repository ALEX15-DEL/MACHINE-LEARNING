#UNDERSTAND IF STATEMENTS EASILY

#A simple program that will show the type of rental house a tenant resides based on the rent he or she is paying

#step 1 is to ask the user the amount he or she pays for rent per month
rent = int(input('Enter the amount of rent: '))

#step 2 is writing the conditions now
if rent <= 5000:
    print('Single Room')
elif rent <=10000:
    print('Bedsitter')
else:
    print("A rental with more than one Room.")

#step 3 is Running the program