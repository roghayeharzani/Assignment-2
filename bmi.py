weight = (input("vazan ra vard konid"))
height = (input("ghad ra vard konid"))

bmi = weight * 1000 / height**2 (100**2)

if bmi < 18.50:

    print (" underweight")

elif 18.50 > bmi  >= 24.9 :

    print ("normal weight")

elif 25 > bmi >= 29.9:

    print ("overweight")

elif 30 > bmi >= 34.9 :

    print ("obesity")

elif 35 > bmi >= 39.9 :

    print ("Extreme Obesity")