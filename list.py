size=int(input("Enter the size of the list: "))
Age=[]
for i in range(size):
    element=int(input("Enter the element: "))
    Age.append(element)
print("The list is: ", Age)
for i in Age:
    if(i>=1 and i<=100):
        if(i<12):
            print(f"{i}-------------> $10")
        elif(i>=12 and i<20):
            print(f"{i}-------------> $15")
        else:
            print(f"{i}-------------> $12")