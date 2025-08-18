a=int(input("Enter 1 to check if a number is even or odd, or 2 to see sum of 1st 50 integers"))
total=0
if a == 1:
    num = int(input("Enter a number: "))
    if num % 2 == 0:
        print(f"{num} is even.")
    else:
        print(f"{num} is odd.")
elif a == 2:
    for i in range(1, 51):
        total = total+i

    print(f"The sum of integers from 1 to 50 is: {total}")
else:
    print("INVALID CHOICE")
