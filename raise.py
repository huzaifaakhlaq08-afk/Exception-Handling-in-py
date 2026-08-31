age = int(input("Enter your age: "))

try:
    if age < 10 or age > 18:
        raise ValueError("age must be between 10 and 18")

    else:
        print("you are eligible to play this game")

except Exception as err:
    print(f"There is an error as {err}")    
        

print("the game is starting now")    