Ticket_price = 500
age = int(input("Enter your age: "))
is_student = input("Are you a student? Yes/No: ")
if age < 10:
    final_price = Ticket_price * 0.50
    print("Your ticket price is:", final_price, "BDT")
elif age > 60:
    final_price = Ticket_price * 0.70
    print("Your ticket price is:", final_price, "BDT")
elif is_student.lower() == "yes":
    final_price = Ticket_price * 0.80
    print("Your ticket price is:", final_price, "BDT")
else:
    print("Your Ticket price:", Ticket_price, "BDT")
