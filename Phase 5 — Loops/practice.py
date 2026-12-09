
# ==========================================
# Python While Loop
# File: 31-python-while-loop.py
# Company: Xenoriq Labs
# ==========================================


# ------------------------------------------
# 1. Basic While Loop
# ------------------------------------------

print("BASIC WHILE LOOP")

number = 1

while number <= 5:
    print(number)
    number += 1

print()


# ------------------------------------------
# 2. Print Numbers from 1 to 10
# ------------------------------------------

print("NUMBERS FROM 1 TO 10")

number = 1

while number <= 10:
    print(number)
    number += 1

print()


# ------------------------------------------
# 3. Countdown
# ------------------------------------------

print("COUNTDOWN")

count = 10

while count >= 1:
    print(count)
    count -= 1

print("Countdown completed!")

print()


# ------------------------------------------
# 4. While Loop with Comparison Operators
# ------------------------------------------

print("COMPARISON OPERATORS")

number = 1

while number != 6:
    print("Number:", number)
    number += 1

print()


# ------------------------------------------
# 5. While Loop with User Input
# ------------------------------------------

print("USER INPUT")

number = int(input("Enter a number: "))

while number <= 5:
    print("Current number:", number)
    number += 1

print("Loop completed!")

print()


# ------------------------------------------
# 6. Calculate Sum from 1 to 100
# ------------------------------------------

print("SUM OF NUMBERS")

number = 1
total = 0

while number <= 100:
    total += number
    number += 1

print("Total Sum:", total)

print()


# ------------------------------------------
# 7. Multiplication Table
# ------------------------------------------

print("MULTIPLICATION TABLE")

number = 5
counter = 1

while counter <= 10:
    print(number, "x", counter, "=", number * counter)
    counter += 1

print()


# ------------------------------------------
# 8. Display Xenoriq Labs Services
# ------------------------------------------

print("XENORIQ LABS SERVICES")

services = [
    "Web Development",
    "Full Stack Development",
    "AI and Machine Learning",
    "Flutter App Development"
]

index = 0

while index < len(services):
    print(services[index])
    index += 1

print()


# ------------------------------------------
# 9. Calculate Average Marks
# ------------------------------------------

print("STUDENT MARKS")

marks = [85, 90, 78, 92, 88]

index = 0
total_marks = 0

while index < len(marks):
    total_marks += marks[index]
    index += 1

average = total_marks / len(marks)

print("Total Marks:", total_marks)
print("Average Marks:", average)

print()


# ------------------------------------------
# 10. Simple Password Attempt Example
# ------------------------------------------

print("PASSWORD CHECK")

correct_password = "python123"
password = ""


while password != correct_password:
    password = input("Enter password: ")

print("Access Granted!")

print()


# ------------------------------------------
# 11. Final Example
# ------------------------------------------

print("PYTHON WHILE LOOP LESSON COMPLETED!")