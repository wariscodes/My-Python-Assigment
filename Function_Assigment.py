# FUNCTION ASSIGMENT-

# 1. Take a number from the user and check whether it is positive or negative.
def pos_neg():
    user_num = int(input("Enter number :"))
    if user_num > 0:
        return True
    else:
        return False

if pos_neg():
    print("Number is positive..")
else:
    print("Number is negative..")

# 2. Take a number and check whether it is even or odd.
def even_odd():
    user_num = int(input("Enter number :"))
    if user_num % 2 == 0:
        return True
    else:
        return False

if even_odd():
    print("Even Number")
else:
    print("Odd number")

# 3. Take a number and check whether it is greater than 10 or not.
def greater_smaller():
    user_num = int(input("Enter a number :"))
    if user_num > 10:
        return True
    else:
        return False
    
if greater_smaller():
    print("Number is greater than 10")
else:
    print("Number is smaller that 10")

# 4. Take age as input and check whether the person is eligible to vote.
def voting_eligiblity():
    user_age = int(input("Enter your age :"))
    if user_age >= 18:
        return True
    else:
        return False
    
if voting_eligiblity():
    print("Eligible")
else:
    print("Not eligible")

# 5. Take marks as input and check whether the student passed or failed (passing marks = 40).
def pass_fail():
    marks = int(input("Enter your marks :"))
    if marks >= 40:
        return True
    else:
        return False
    
if pass_fail():
    print("Pass")
else:
    print("Fail")

# 6. Take two numbers and print which one is greater.
def comparison():
    num1 = int(input("Enter number 1 :"))
    num2 = int(input("Enter number 2 :"))
    if num1 > num2:
        return True
    else:
        return False
    
if comparison():
    print("Number 1 is greater")
else:
    print("Number 2 is greater")

# 7. Take a number and check whether it is divisible by 5.
def divisible_or_not():
    user_num = int(input("Enter number :"))
    
    if user_num % 5 == 0:
        return True
    else:
        return False
    
if divisible_or_not():
    print("Divisible by 5")
else:
    print("Not divisible by 5")

# 8. Take a number and check whether it is zero or not.
def Zero_or_not():
    user_num = int(input("Enter number :"))
    
    if user_num == 0:
        return True
    else:
        return False
    
if Zero_or_not():
    print("Number is 0")
else:
    print("Not 0")
    

# 9. Take three numbers and find the largest among them.
def largest():
    a = int(input("Enter number1 :"))
    b = int(input("Enter number2 :"))
    c = int(input("Enter number3 :"))
    
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    else:
        return c
    
print("Largest Number :",largest())

# 10. Take a year as input and check whether it is a leap year.
def leap_year():
    year = int(input("Enter year :"))

    if year % 400 == 0:
        return True

    elif year % 100 == 0:
        return False

    elif year % 4 == 0:
        return True

    else:
        return False


if leap_year():
    print("Leap Year")
else:
    print("Not a Leap Year")

# 11. Take marks and assign grade:
#  90 and above → A
#  75 to 89 → B
#  50 to 74 → C
#  Below 50 → Fail
def assign_grade():
    marks = int(input("Enter marks :"))
    
    if marks >= 90:
        return "A"
    elif marks <= 89 and marks >= 75:
        return "B"
    elif marks <= 74 and marks >= 50:
        return "C"
    else:
        return "Fail"

print(assign_grade())
    
# 12. Take a character as input and check whether it is a vowel or consonant.
def Vowel_or_consonent():
    char = input("Enter character :")
    
    if char in "aeiou":
        return True
    else:
        return False
    
if Vowel_or_consonent():
    print("Vowel")
else:
    print("Consonent")

# 13. Take two numbers and find the smallest among them.
def comparison():
    num1 = int(input("Enter number 1 :"))
    num2 = int(input("Enter number 2 :"))
    if num1 < num2:
        return True
    else:
        return False
    
if comparison():
    print("Number 1 is smallest")
else:
    print("Number 2 is smallest")
    
# # 14. Take a number and check whether it is a multiple of both 3 and 7.
def multiples():
    num = int(input("Enter Number :"))
    if num % 3 == 0 and num % 7 == 0:
        return True
    else:
        return False
    
if multiples():
    print("Multiples of both 3 and 7")
else:
    print("Not a multiples")


# 15. Create a simple calculator:

# . Take two numbers and an operator (+, -, *, /)
# . Perform operation based on user input.

def Calculator():
    num1 = int(input("Enter number 1 :"))
    num2 = int(input("Enter number 2 :"))
    operator = input("Enter operator : ")
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    else:
        return num1 / num2

print(Calculator())