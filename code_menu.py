print ("welcome to the Fundamentals of programming Menu")
Name = input("What is your name?  ")
print ("hi, {Name} ! let's start shall we?")
continue_program = input ("let's start shall we? (True/False): ")
True == "true" 
if continue_program == "false or continue_program == False":
    print ("thank for using this menu!!")
    print ("buh bye!!")
    exit()

#1st
def print_examples():
    while True:
        print ("\n*** Variables ***")
        print ("1. Common Print Statement")
        print ("2. Mutiple Print Statements")
        print ("3. Print with Variables")
        print ("0. Return to menu")
        choice = input("enter choice:  ")    
        if choice == "1":
            print("\"helo world\" this is the first program in python." )
        elif choice == "2":
            print("Welome to python it time to learn the basics.")
            print("Learning python is fun") 
        elif choice == "3":
            name = "student"
            print ("hi! welcome to programming, what is your name?", name)
        elif choice == "0":
            break
        else:
            print("choose the 1-3 or 0 option please")
 #2nd

def variable_examples():
    while True:
        print("\n*** Variables ***")
        print("1. string Variables")
        print("2. Integer Variable")
        print("3. Multiple Variable")
        print("0. return to menu")
        choice = input("enter your choice: ")
        if choice == "1":
            name = "Bob"
            print ("Name:", name)
        elif choice == "2":
            age = "18"
             print ("Age:", age)
        elif choice == "3":
            name = "jhon"
            age = "18"
            course = "BSIT"
             print ("Name:", name)
             print ("Age:", age)
             print ("Course:", course)
        elif choice == "0":
            break
        else:
            print("choose the 1-3 or 0 option please")

#3rd
def operator_examples():
    while True:
        print("\n*** Operators ***")
        print("1. Aditton")
        print("2. Subtracion")
        print("3. Multipli")
        print("4. Divide")
        print("5. Comparison")
        print("0. return to menu")
        choice = input (" enter your choice: ")
        if choice == "0":
            break
        elif choice in ["1", "2", "3", "4", "5"]:
            try: 
                num1 = float(input("enter ur first number"))
                num2 = float(input("enter ur second number"))
                if choice == "1":
                    print("to find the sum of the two numbers, we need to add the first number to the second")
                    print("result:", num1 + num2)
                elif choice == "2":
                    print("to find the sum of the two numbers, we need to subtract the first number to the second")
                    print("result:", num1 - num2)
                elif choice == "3":
                    print("to find the sum of the two numbers, we need to multiply the first number to the second")
                    print("result:", num1 * num2)
                elif choice == "4":
                    if num2 != 0:
                        print("to find the sum of the two numbers, we need to devide the first number to the second")
                        print("result:", num1 / num2)
                    else:
                        print("sorry it connot devided by zero")
                elif choice == "5":  
                    print("to compare two numbers, we need to check their relationship")       
                    print("first number is greater:," num1 > num2)  
                    print("numbers are equal:," num1 == num2) 
            except ValueError:
                print("enter a valid numbers choose 1-5 or 0")
        else:
            print ("invalid choice choose the number 1-5 or 0")  

#4th
def conditional_examples():
    while True:
        print("\n*** Conditional statements ***")
        print("1. positive & negative")
        print("2. even & odd")      
        print("3. Grade evaluation")
        print("0. return to menu")
        choice = input("enter your choice:")      
        if choice == "1": 
            try:
                number = float(input("enter a number: "))

                if number > 0:
                    print("the number is grater than zero, that means its positive")
                elif number < 0:
                    print("the number is less than zero, meaning its negative")
                else:
                    print("the number is zero, meaning is neither positive or negative")
            except ValueError:
                print("invlid number")

        elif choice == "2":
            try:
                number = float(input("enter integer: "))
                
                if number % 2 = 0:
                    print("the number is even")
                else:
                    print("the number is odd")
            except ValueError:
                print("please enter a whole number ")

        elif choice == "3":
            try:
                grade = float(input("enter your grade:"))
                if grade > 95:
                    print("outstanding")
                elif grade >= 90:
                    print("exellent")
                elif grade >= 85:
                    print("very good")
                elif grade >= 80:
                    print("good")
                elif grade >= 75:
                    print("passed")
                elif grade >= 0:
                    print("failed") 
                else:
                    print("invalid grade")
            except ValueError:
                print("please enter a valid grade")
        
        elif choice == "0":
            break
        else:
             print ("invalid choice choose the number 1-3 or 0")  

#5
def loop_examples():
    while True:
        print("\n*** Loops ***")
        print("1. loop")
        print("2. while loop")
        print("3. multiplication table")
        print("0. return to menu")
        choice = input("enter your choice: ")
        if choice == "1":
            for x in range(6):
                print(x)
        elif choice == "2":
            number = 1
            while number <= 5:
                print(number)
                number = 1
        elif choice == "3":
            try:
                number = int(input("enter a number: "))
                for x in range(1, 11):
                    print(number, "x", x, "x", number * x)
            except ValueError:
                print("enter a whole number")
        
        elif choice == "0":
            break
        else:
            print ("invalid choice choose the number 1-3 or 0")

#6
def list_examples():
    fruits = ("apple", "banana", "mango", "grapes", "melon", "watermelon", "applemango", "blueberry", "strawberry", "pineapple")
    while True:
        print("\n*** List ***")
        print("1. display list")
        print("2. add an item on the list")
        print("3. remove an item on the list")
        print("4. access an item by index")
        print("0. return to menu")
        choice = input("enter your choice : ")
        if choice == "1":
            print ("Fruits:", fruits)
        elif choice == "2":
            item = input("enter a fruit to add: ")
            fruits.append(item)
            print ("updated lsit:", fruits)

        elif choice == "3":
            print("current list:", fruits)
            item = input("enter a fruit to remove: ")
            if item in fruits:
                fruits.remove(item)
                print("updated list:" fruits)
            else:
                print("item not found")

        elif choice == "4":
            print("currnet list:", fruits)
            try:
                index = int(input("enter index (0-9): "))
                print ("selected item:", fruits[index])
            except (ValueError, IndexError):
                print("invalid index")
        elif choice == "0":
            break
        else:
            print ("invalid choice choose the number 1-4 or 0")

#7th
def greet(name):
    print("hello", name)
    print("welcome to python programming")
def add_numbers(a, b):
    return a + b
def function_examples():
    while True:
        print("\n*** Functions ***")
        print("1. greeting function")
        print("2. additional function")
        print("0. return to menu")
        choice = input("enter your choice: ")
        if choice == "1":
            name = input("enter your name: ")
            greet (name)
        elif choice == "2":
            try:
                num1 = float(input("enter first number: "))
                num2 = float(input("enter second number: "))
                result = add_numbers(num1, num2)
                print("sum:", result)
            except ValueError:
                print("enter a valid number")
        elif choice == "0":
            break
        else:
            print ("invalid choice choose the number 1-2 or 0")

#8th
def user_program():
    print("\n*** Run your own program ***")
    print("enter your python code")
    print("type END or end when finished")
    print("\nexample: ")
    print("name = input('enter your name: ')")
    print("print('hello', name)")
    code_lines = []
    while True:
        line = input(">>> ")
        if line.strip().upper() == "END":
            if line.strip().lower() == "end":
                break        
        code_lines.append(line)
    code = "\n".join(code_lines)
    if not code.strip():
        print("no code was entered")
        return
    try:
        exec(code)
        print("program executed successfully")
    except exception as error:
        print("Error:", error)   

#main menu
def main_menu():
    while True:
        print("|                    FUNDAMENTALS OF PYTHON PROGRAMING                |")
        print("-----------------------------------------------------------------------")
        print("to access the following topics select one of the numbers 1-8, 0 to exit")
        print("-----------------------------------------------------------------------")
        print("1. print statements")
        print("2. variales")
        print("3. operators")
        print("4. conditionals")
        print("5. loops")
        print("6. lists")
        print("7. functions")
        print("8. run yout own python program")
        print("0. exit")
        print("-----------------------------------------------------------------------")
        choice = input("select a topic (0-8): ")
        if choice == "1":
            print_examples()
        elif choice == "2":
            variable_examples()
        elif choice == "3":
            operator_examples()
        elif choice == "4":
            conditional_examples()
        elif choice == "5":
            loop_examples()
        elif choice == "6":
            list_examples()
        elif choice == "7":
            function_examples()
        elif choice == "8":
            user_program()
        elif choice == "0":
            print("\n thank you for using")
            print("fundementals of python menu")
            print("good bye friend")
            break
        else:
            print("invalid choice")


if __name__ == "__main__":
    main_menu() 