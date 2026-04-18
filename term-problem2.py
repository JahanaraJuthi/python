#problem-2
marks = float(input("Enter youe marks: "))
if marks > 100 or marks <0:
    print("Invalid Input")
elif marks >= 90:
    print("Letter Grade: A+")
    print("Grade point: 4.0")
elif marks >= 80:
    print("Letter Grade: A")
    print("Grade point: 3.5")
elif marks >= 70:
    print("Letter Grade: B")
    print("Grade point: 3.0")
elif marks >= 60:
    print("Letter Grade: C")
    print("Grade point: 2.5")
elif marks >= 40:
    print("Letter Grade: D")
    print("Grade point: 2.0")
else:
    print("Letter Grade: F")
    print("Grade point: 0.0")


