# # ------------------------------------------
# # 1. Basic range()
# # ------------------------------------------

# print("BASIC RANGE")

# for number in range(5):
#     print(number)

# print()


# # ------------------------------------------
# # 2. Range with Start and Stop
# # ------------------------------------------

# print("START AND STOP")

# for number in range(1, 11):
#     print(number)

# print()


# # ------------------------------------------
# # 3. Range with Different Values
# # ------------------------------------------

# print("RANGE FROM 10 TO 20")

# for number in range(10, 21):
#     print(number)

# print()


# # ------------------------------------------
# # 4. Range with Step
# # ------------------------------------------

# print("STEP OF 2")

# for number in range(1, 11, 2):
#     print(number)

# print()


# # ------------------------------------------
# # 5. Even Numbers
# # ------------------------------------------

# print("EVEN NUMBERS FROM 2 TO 20")

# for number in range(2, 21, 2):
#     print(number)

# print()


# # ------------------------------------------
# # 6. Odd Numbers
# # ------------------------------------------

# print("ODD NUMBERS FROM 1 TO 19")

# for number in range(1, 20, 2):
#     print(number)

# print()


# # ------------------------------------------
# # 7. Step of 5
# # ------------------------------------------

# print("STEP OF 5")

# for number in range(5, 51, 5):
#     print(number)

# print()


# # ------------------------------------------
# # 8. Reverse Counting
# # ------------------------------------------

# print("REVERSE COUNTING")

# for number in range(10, 0, -1):
#     print(number)

# print()


# # ------------------------------------------
# # 9. Multiplication Table
# # ------------------------------------------

# print("MULTIPLICATION TABLE")

# number = 5

# for multiplier in range(1, 11):
#     print(number, "x", multiplier, "=", number * multiplier)

# print()


# # ------------------------------------------
# # 10. Sum of Numbers
# # ------------------------------------------

# print("SUM OF NUMBERS FROM 1 TO 100")

# total = 0

# for number in range(1, 101):
#     total += number

# print("Total:", total)

# print()


# ------------------------------------------
# 11. Display Xenoriq Labs Services
# ------------------------------------------

print("XENORIQ LABS SERVICES")

services = [
    "Web Development",
    "Full Stack Development",
    "AI and Machine Learning",
    "Flutter App Development",
    "Software Development"
]

for index in range(len(services)):
    print(index + 1, '-', services[index])

print()


# ------------------------------------------
# 12. Nested Range Example
# ------------------------------------------

print("NESTED RANGE")

for row in range(1, 4):
    for column in range(1, 4):
        print("*", end=" ")

    print()

print()