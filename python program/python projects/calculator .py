print("===== ALFAZ CALCULATOR =====")

print("1. addition")
print("2. subtraction")
print("3. multiplication")
print("4. division")

choice = int(input("choose your option: "))

num1 = int(input("enter first number: "))
num2 = int(input("enter second number: "))

if choice == 1:
    print("answer =", num1 + num2)

elif choice == 2:
    print("answer =", num1 - num2)

elif choice == 3:
    print("answer =", num1 * num2)

elif choice == 4:
    print("answer =", num1 / num2)

else:
    print("invalid choice")