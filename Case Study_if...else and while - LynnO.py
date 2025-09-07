'''
Lynn Oranday
GPA Evaluator
My app asks for a student's first and last name along with their current GPA and will estimate if made it to the Dean's list or Honor roll
'''

while True:
    fname = input("Your first name: ")
    lname = input("Your last name [ZZZ to quit]: ")
    if lname == "ZZZ":
        break
    gpa = float(input("Your GPA: "))
    print(fname, lname)
    if 3.25 <= gpa >= 3.50:
        print("Congradulations %s %s, you made it to the Dean's list!" % (fname, lname))
        break
    if 3.25 <= gpa:
        print("Congradulations %s %s, you made it to Honor roll!" % (fname, lname))
        break
    else:
        print("Hi %s %s, your GPA is %s" % (fname, lname, gpa))
        break
#3.50 > 3.25