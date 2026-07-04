# Calculator

#Function to run the calculator
def Calcultor():

    #Infinite loop to keep the calculator running
    while True:

        #Take the first number from the user
        input1 = int(input("Type here a number: "))

        # Take the second number from the user
        input2 = int(input("Type here a number: "))
        Opertors = input("Type here a opertors (+,-,/,*,%): ")

        # Perform addition
        if Opertors == "+":
            print(f"Answer is {input1+input2}")

        # Perform subtraction    
        elif Opertors == "-":
            print(f"Answer is {input1-input2}")

        # Perform multiply    
        elif Opertors == "*":
            print(f"Answer is {input1*input2}")

        # Perform division    
        elif Opertors == "/":

            # Prevent division by zero
            if input2 == 0:
                print("0 is not divisible")

            # Display division result
            else:
                print(f"Answer is {input1/input2}")

        # Perform modulus operation
        elif Opertors == "%":
            print(f"Answer is {input1%input2}")

        # Perform exit    
        elif Opertors == "E":
            print("Exit")
            break

        # Handle invalid operator input
        else:
            print("Wrong opertor!!!")



#Start the calculator
Calcultor()# call function