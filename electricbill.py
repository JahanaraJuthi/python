unit_consumed=float(input("Enter unit consumed: "))
if(unit_consumed<100):
    bill=unit_consumed*5
    print("your final bill is: ",bill)
elif(unit_consumed<300):
    bill=100*5+(unit_consumed-100)*7
    print("your final bill is: ",bill)
