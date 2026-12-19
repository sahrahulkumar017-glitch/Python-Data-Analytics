num = int(input("enter a number:"))

if num % 2 == 0:
    if num % 3 == 0:
        print("Division by 3 and 2")
    else:
        print("Division by 2 but not division by 3")
else:
    if num % 3 == 0:
        print("Division by 3 but not divisible 2")
    else:
         print("Not Division by 2 but not division by 3")
            
