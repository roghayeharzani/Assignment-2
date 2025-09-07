

import time
print ("choose one of the options below")
print ("1. convert hours to minutes and seconds :")
print ("2. convert secinds th hours: ")

choice = int(input ("choose optin one or two :"))

hours = float (input("enter the hours: "))
minutes = float (input("enter the minutes: "))
ceconds = float (input("enter the ceconds: "))


if choice ==1:
    

    convert_to_ceconds = (hours * 3600) + (minutes *60 ) + ceconds

    print (convert_to_ceconds)

elif choice == 2:
    
    
    hours = ceconds /3600
    minutes = ceconds /60
    ceconds = ceconds % ceconds
    
    print (hours , minutes ,ceconds)

