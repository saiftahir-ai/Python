# Example 1: Basic For...Else

for number in range(1, 6):

    print(number)

else:
    print("For loop completed successfully!")


# Example 2: For...Else with Break

for number in range(1, 6):

    if number == 3:
        break

    print(number)

else:
    print("Loop completed!")


# Example 3: For...Else with Continue

for number in range(1, 6):

    if number == 3:
        continue

    print(number)

else:
    print("Loop completed successfully!")


# Example 4: Basic While...Else

count = 1

while count <= 5:

    print(count)
    count += 1

else:
    print("While loop completed successfully!")


# Example 5: While...Else with Break

count = 1

while count <= 5:

    if count == 3:
        break

    print(count)
    count += 1

else:
    print("Loop completed!")


# Example 6: While...Else with Continue

count = 0

while count < 5:

    count += 1

    if count == 3:
        continue

    print(count)

else:
    print("While loop completed!")


# Example 7: Searching a Number Using For...Else

numbers = [10, 20, 30, 40, 50]

search_number = 30

for number in numbers:

    if number == search_number:
        print("Number found!")
        break

else:
    print("Number not found!")


# Example 8: Searching a Number That Does Not Exist

numbers = [10, 20, 30, 40, 50]

search_number = 100

for number in numbers:

    if number == search_number:
        print("Number found!")
        break

else:
    print("Number not found!")


print("\nProgram Completed Successfully!")