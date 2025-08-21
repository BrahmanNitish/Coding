def calc():
    a = int(input("Enter a number: "))
    b = int(input("Enter another number: "))

    print(f"Addition:{a+b}")
    print(f"Subtraction:{a-b}")
    print(f"Multiplication:{a*b}")
    print(f"Division:{a/b}")

def welcome():
    f_name = input("Enter your first name: ")
    l_name = input("Enter your last name: ")
    name = f_name + " " + l_name
    print(f"Welcome {name} to the Python programming world!")

choice=input("Enter 1 to calculate, 2 to welcome: ")
if choice == '1':
    calc()
elif choice == '2':
    welcome()   
else:
    print("Invalid choice. Please enter 1 or 2.")