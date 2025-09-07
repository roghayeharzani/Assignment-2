sum_grades = 0
count = 0

while True:
    grade = input ("student score ra varad koned")

    if grade == "exit":
        break
    else:
        grade = float(grade)
        sum_grades += grade
        count += 1
        print ("please enter a number or the word exit ")
    if count > 0:
        averange = sum_grades / count
        print ("student's GPA:  ", averange)

    else:
         print("no score entered")


    
