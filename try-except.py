a = int(input("Enter a number: "))

try:
    print(10/a)

except Exception as err:
    print(f"There is an error as {err}")

print("i have done my calculation")    
