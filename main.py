#This program is a basic calculator. Its functions are to perform operations until the user quits.
print("Welcome to the Basic Calculator!")
print("")

end_program = False
user_data = ""

while end_program is False:
    result = 0
    while True:
        try:
            num_one = int(input("Please enter an integer: "))
            break  #Exit loop only if input is valid
        except ValueError:
            print("You can ONLY enter numbers.")
    while True:
        try:
            num_two = int(input("Enter another integer: "))
            break #Must break for valid input
        except ValueError:
            print("You can ONLY enter numbers.")

    while True:
        operator = input("Enter the operator (*,/,+,-): ")
        if operator in ('*', '/', '+', '-'):
            break  #valid input, exit loop
        else:
            print("Invalid operator, try again using (*,/,+,-).")

    if operator == '/' and num_two == 0:
        print("You cannot divide by zero, please try again.")
        continue
    elif operator == '*':
        result = num_one * num_two
    elif operator == '/':
        result = num_one / num_two
    elif operator == '+':
        result = num_one + num_two
    elif operator == '-':
        result = num_one - num_two

    print("The answer is: " + str(result))

    while True:
        user_data = input("Press 'q' to quit or 'c' to continue: ").strip().lower()
        if user_data in ('q', 'c'):
            break
        print("Please enter 'q' or 'c'.")
    if user_data == 'q':
        end_program = True
        print("Thank you for trying the Basic Calculator!")