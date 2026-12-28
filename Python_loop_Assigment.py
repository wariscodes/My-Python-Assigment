# 1. Print number 1 to 10?
for i in range(1 , 11):
    print(i)

# 2. Print number 10 to 1 ?
for i in range(10 ,0 , -1):
    print(i)

# Q. Print a number between 1 to 20 which is divisible by 2?
for i in range(1 , 21):
    if i % 2 == 0:
        print(i)

# Q. Print your name 5 times?
name = "waris"
for i in range(1 , 6):
    print(name)

# Q. Write a table of 7 ?
num = int(input("Enter number :"))
for i in range(1 , 11):
    print(num, "*",i, "=",num*i)

# Q. Write the sum of number 1 to 50?
total =0
for i in range(1 , 51):
    total += i
print(total)

# Q. Write a factorial of given number ?
num = int(input("Enter number :"))
fact = 1
for i in range(1, num + 1):
    fact *= i
print(fact)

# Q. Pint the all number in given list?
list = [11 , 67 , 12 , 89 , 78]
for i in list:
    print(i)

# Q. Find the largest number in gven number ?  
list = [11 , 67 , 12 , 89 , 78]
largest = list[0]
for i in list:
    if i > largest:
        largest = i
print(largest)

# Q. write a program to count a number in given list ?
list = [11 ,1 , 1 , 1 , 1 ,1 ,1 ,1 ,3 ,4 , 7]
count = 0
for i in list:
    count += 1
print(count)

# Q. write a for loop to revrese a string?
string = "python"
rev = ""
for ch in string:
    rev = ch + rev
print(rev)

# 14. Write a for loop to count vowels in a string.
string = "Programming"
vowels = 0
for ch in string:
    if ch in "aeiou":
        vowels += 1
print(vowels)

# 15. Write a for loop to print numbers from 1 to 20 but stop when the number is 12 (use break).
for i in range(1 , 21):
    if i == 12:
        break
    print(i)
    
# 16. Write a for loop to print numbers from 1 to 20 but skip multiples of 4 (use continue).
for i in range(1 , 21):
    if i % 4 == 0:
        continue
    print(i)

# 17. Write a for loop to search for a number in a list and stop when it is found (use break).
list = [11 , 67 , 45 , 90 , 12 , 89 , 78]
num = 45
for i in list:
    if i == num:
        print("found")
        break

# 18. Write a for loop to print characters of a string but skip vowels (use continue).
string = "programming"
for ch in string:
    if ch in "aeiou":
        continue
    print(ch)
    
# 19. Write a for loop to print numbers from 1 to 50 and stop when a number divisible by 9
# is found (use break).
for i in range(1 , 51):
    if i % 9 == 0:
        break
    print(i)
