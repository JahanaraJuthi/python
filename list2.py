std_name_lst = []
std_roll_lst = []

for i in range(5):
    name = input("Enter std name: ")
    roll = input("Enter std roll: ")
    std_name_lst.append(name) 
    std_roll_lst.append(roll) 

print("Roll : Name")
for i in range(5):
    print(f"{std_roll_lst[i]}:{std_name_lst[i]}")