a = int(input("Enter a number: "))

try:
    print(10/a)

except Exception as err:
    print(f"There is an error as {err}")

else:
    print("Good job! you have entered a valid number")  

finally:
    print("i will always execute this block of code")  

