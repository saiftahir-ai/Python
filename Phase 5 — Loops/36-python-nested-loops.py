# Example 1: Basic Nested For Loop

for i in range(1, 4):

    for j in range(1, 4):
        print(i, j)


# Example 2: Nested For Loop with Messages

for i in range(1, 4):

    print("Outer Loop:", i)

    for j in range(1, 4):
        print("Inner Loop:", j)


# Example 3: Multiplication Tables

for i in range(1, 4):

    print("\nTable of", i)

    for j in range(1, 11):
        print(i, "x", j, "=", i * j)


# Example 4: Star Pattern

for i in range(1, 6):

    for j in range(i):
        print("*", end=" ")

    print()


# Example 5: Nested While Loop

i = 1

while i <= 3:

    j = 1

    while j <= 3:
        print(i, j)
        j += 1

    i += 1


# Example 6: While Loop Star Pattern

row = 1

while row <= 5:

    column = 1

    while column <= row:
        print("*", end=" ")
        column += 1

    print()
    row += 1


# Example 7: Class and Student Example

for class_number in range(1, 4):

    print("\nClass:", class_number)

    for student in range(1, 5):
        print("Student:", student)


print("\nProgram Completed Successfully!")