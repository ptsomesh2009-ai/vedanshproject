"""def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero"
    return x / y

print("Simple Calculator")
print("1. Add 2. Subtract 3. Multiply 4. Divide 5. pow 6.sqrt 7.sin 8.cos 9. tan 10. quit")
m= int(input("Enter how many digits do you want to add"))
n=m+1
k=list()
for i in n:
    l=float(input("Enter value"))
    k.append(l)
    

while True:
    choice = input("Enter choice (1-9): ")
    
    if choice == '10':
        print("Goodbye!")
        break
    
    if choice in ['1', '2', '3', '4','5','6','7','8','9']:
        try:
            num1 = float(input("First number: "))
            num2 = float(input("Second number: "))
            import math
            if choice == '1':
                result = add(num1, num2)
            elif choice == '2':
                result = subtract(num1, num2)
            elif choice == '3':
                result = multiply(num1, num2)
            elif choice == '4':
                result = divide(num1, num2)
            elif choice == '5':
                result = math.pow(num1,num2)
            elif choice == '6':
                result = math.sqrt(num1)  
            elif choice == '7':
                result = math.sin(num1)
            elif choice == '8':
                result = math.cos(num1)
            elif choice == '9':
                result = math.tan(num1)        
            print(f"Result: {result}")
        except ValueError:
            print("Enter valid numbers!")
    else:
        print("Invalid choice!")
    
    print()"""
"""import math

def add_many(numbers):
    return sum(numbers)

def multiply_many(numbers):
    result = 1
    for n in numbers:
        result *= n
    return result

def subtract(x, y):
    return x - y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero"
    return x / y


print("Simple Calculator")
print("1.Add (many numbers)")
print("2.Subtract")
print("3.Multiply (many numbers)")
print("4.Divide")
print("5.Power")
print("6.Sqrt")
print("7.Sin")
print("8.Cos")
print("9.Tan")
print("10.Quit")

while True:
    choice = input("Enter choice (1-10): ")

    if choice == '10':
        print("Goodbye!")
        break

    try:
        # MULTI NUMBER ADD & MULTIPLY
        if choice in ['1', '3']:
            count = int(input("How many numbers? "))
            nums = []

            for i in range(count):
                nums.append(float(input(f"Enter number {i+1}: ")))

            if choice == '1':
                result = add_many(nums)
            else:
                result = multiply_many(nums)

        # TWO NUMBER OPERATIONS
        elif choice in ['2', '4', '5']:
            num1 = float(input("First number: "))
            num2 = float(input("Second number: "))

            if choice == '2':
                result = subtract(num1, num2)
            elif choice == '4':
                result = divide(num1, num2)
            elif choice == '5':
                result = math.pow(num1, num2)

        # SINGLE NUMBER OPERATIONS
        elif choice in ['6', '7', '8', '9']:
            num = float(input("Enter number: "))

            if choice == '6':
                result = math.sqrt(num)
            elif choice == '7':
                result = math.sin(num)
            elif choice == '8':
                result = math.cos(num)
            elif choice == '9':
                result = math.tan(num)

        else:
            print("Invalid choice!")
            continue

        print("Result:", result)

    except ValueError:
        print("Please enter valid numbers!")

    print()"""
"""import math

print("Simple Scientific Calculator")
print("1.Add  2.Subtract  3.Multiply  4.Divide")
print("5.Power  6.Sqrt  7.Sin  8.Cos  9.Tan  10.Quit")

while True:
    choice = input("Enter choice (1-10): ")

    if choice == '10':
        print("Goodbye!")
        break

    try:
        count = int(input("How many numbers? "))
        nums = []

        for i in range(count):
            nums.append(float(input(f"Enter number {i+1}: ")))

        result = nums[0]   # start from first number

        if choice == '1':              # ADD
            result = sum(nums)

        elif choice == '2':            # SUBTRACT
            for n in nums[1:]:
                result -= n

        elif choice == '3':            # MULTIPLY
            result = 1
            for n in nums:
                result *= n

        elif choice == '4':            # DIVIDE
            for n in nums[1:]:
                if n == 0:
                    raise ZeroDivisionError
                result /= n

        elif choice == '5':            # POWER
            for n in nums[1:]:
                result = math.pow(result, n)

        elif choice == '6':            # SQRT (applies on each)
            result = [math.sqrt(n) for n in nums]

        elif choice == '7':            # SIN
            result = [math.sin(n) for n in nums]

        elif choice == '8':            # COS
            result = [math.cos(n) for n in nums]

        elif choice == '9':            # TAN
            result = [math.tan(n) for n in nums]

        else:
            print("Invalid choice!")
            continue

        print("Result:", result)

    except ValueError:
        print("Please enter valid numbers!")
    except ZeroDivisionError:
        print("Error: Division by zero!")

    print()"""
"""import math

print("Simple Calculator")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")
print("5.Power")
print("6.Sqrt")
print("7.Sin")
print("8.Cos")
print("9.Tan")
print("10.Quit")

while True:
    choice = input("Enter choice (1-10): ")

    if choice == '10':
        print("Goodbye!")
        break

    try:
        # MULTIPLE NUMBER OPERATIONS
        if choice in ['1', '2', '3', '4']:
            count = int(input("How many numbers? "))
            nums = []

            for i in range(count):
                nums.append(float(input(f"Enter number {i+1}: ")))

            result = nums[0]

            if choice == '1':        # ADD
                result = sum(nums)

            elif choice == '2':      # SUBTRACT
                for n in nums[1:]:
                    result -= n

            elif choice == '3':      # MULTIPLY
                result = 1
                for n in nums:
                    result *= n

            elif choice == '4':      # DIVIDE
                for n in nums[1:]:
                    if n == 0:
                        print("Error: Division by zero")
                        break
                    result /= n
                else:
                    print("Result:", result)
                    continue

            print("Result:", result)

        # TWO NUMBER OPERATION
        elif choice == '5':
            a = float(input("Enter base: "))
            b = float(input("Enter power: "))
            print("Result:", math.pow(a, b))

        # SINGLE NUMBER OPERATIONS
        elif choice in ['6', '7', '8', '9']:
            x = float(input("Enter number: "))

            if choice == '6':
                if x < 0:
                    print("Error: Negative number")
                else:
                    print("Result:", math.sqrt(x))

            elif choice == '7':
                print("Result:", math.sin(x))

            elif choice == '8':
                print("Result:", math.cos(x))

            elif choice == '9':
                print("Result:", math.tan(x))

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter valid numbers!")

    print()"""
"""from tkinter import *
expr = ""  # Global expression string

def press(key):
    global expr
    expr += str(key)
    display.set(expr)

def equal():
    global expr
    try:
        result = str(eval(expr))
        display.set(result)
        expr = ""
    except:
        display.set("error")
        expr = ""

def clear():
    global expr
    expr = ""
    display.set("")

if __name__ == "__main__":
    root = Tk()
    root.configure(bg="light green")
    root.title("Simple Calculator")
    root.geometry("270x150")

    display = StringVar()
    entry = Entry(root, textvariable=display)
    entry.grid(columnspan=4, ipadx=70)

    # Number buttons
    btn1 = Button(root, text='1', fg='black', bg='red', command=lambda: press(1), height=1, width=7)
    btn1.grid(row=2, column=0)
    btn2 = Button(root, text='2', fg='black', bg='red', command=lambda: press(2), height=1, width=7)
    btn2.grid(row=2, column=1)
    btn3 = Button(root, text='3', fg='black', bg='red', command=lambda: press(3), height=1, width=7)
    btn3.grid(row=2, column=2)
    btn4 = Button(root, text='4', fg='black', bg='red', command=lambda: press(4), height=1, width=7)
    btn4.grid(row=3, column=0)
    btn5 = Button(root, text='5', fg='black', bg='red', command=lambda: press(5), height=1, width=7)
    btn5.grid(row=3, column=1)
    btn6 = Button(root, text='6', fg='black', bg='red', command=lambda: press(6), height=1, width=7)
    btn6.grid(row=3, column=2)
    btn7 = Button(root, text='7', fg='black', bg='red', command=lambda: press(7), height=1, width=7)
    btn7.grid(row=4, column=0)
    btn8 = Button(root, text='8', fg='black', bg='red', command=lambda: press(8), height=1, width=7)
    btn8.grid(row=4, column=1)
    btn9 = Button(root, text='9', fg='black', bg='red', command=lambda: press(9), height=1, width=7)
    btn9.grid(row=4, column=2)
    btn0 = Button(root, text='0', fg='black', bg='red', command=lambda: press(0), height=1, width=7)
    btn0.grid(row=5, column=0)

    # Operator buttons
    plus = Button(root, text='+', fg='black', bg='red', command=lambda: press('+'), height=1, width=7)
    plus.grid(row=2, column=3)
    minus = Button(root, text='-', fg='black', bg='red', command=lambda: press('-'), height=1, width=7)
    minus.grid(row=3, column=3)
    mult = Button(root, text='*', fg='black', bg='red', command=lambda: press('*'), height=1, width=7)
    mult.grid(row=4, column=3)
    div = Button(root, text='/', fg='black', bg='red', command=lambda: press('/'), height=1, width=7)
    div.grid(row=5, column=3)

    # Other buttons
    eq = Button(root, text='=', fg='black', bg='red', command=equal, height=1, width=7)
    eq.grid(row=5, column=2)
    clr = Button(root, text='Clear', fg='black', bg='red', command=clear, height=1, width=7)
    clr.grid(row=5, column=1)
    dot = Button(root, text='.', fg='black', bg='red', command=lambda: press('.'), height=1, width=7)
    dot.grid(row=6, column=0)

    root.mainloop()"""
# Simple Calculator with Variable Input Options

def add(numbers):
    return sum(numbers)

def subtract(numbers):
    result = numbers[0]
    for num in numbers[1:]:
        result -= num
    return result

def multiply(numbers):
    result = 1
    for num in numbers:
        result *= num
    return result

def divide(numbers):
    result = numbers[0]
    for num in numbers[1:]:
        if num == 0:
            raise ZeroDivisionError("Division by zero is not allowed.")
        result /= num
    return result

def get_numbers():
    """Prompt user for numbers and return as a list of floats."""
    while True:
        try:
            nums = input("Enter numbers separated by spaces: ").strip().split()
            numbers = [float(n) for n in nums]
            if not numbers:
                raise ValueError("At least one number is required.")
            return numbers
        except ValueError as e:
            print(f"Invalid input: {e}. Please try again.")

def main():
    operations = {
        '1': ('Addition', add),
        '2': ('Subtraction', subtract),
        '3': ('Multiplication', multiply),
        '4': ('Division', divide)
    }

    while True:
        print("\n--- Simple Calculator ---")
        for key, (name, _) in operations.items():
            print(f"{key}. {name}")
        print("5. Exit")

        choice = input("Choose an operation (1-5): ").strip()

        if choice == '5':
            print("Exiting calculator. Goodbye!")
            break
        elif choice in operations:
            numbers = get_numbers()
            try:
                result = operations[choice][1](numbers)
                print(f"Result: {result}")
            except ZeroDivisionError as zde:
                print(f"Error: {zde}")
        else:
            print("Invalid choice. Please select a valid option.")

if __name__ == "__main__":
    main()



