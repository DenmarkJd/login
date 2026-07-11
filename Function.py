# Function 1
def input_number():
    num = int(input("Enter a number: "))
    return num


# Function 2
def multiply_table(num):
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")


# Function 3 (Main Function)
def main():
    number = input_number()
    multiply_table(number)


# Program Start
if __name__ == "__main__":
    main()