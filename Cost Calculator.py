#Author: Jake Moynihan
#Date: 12/11/2025
#Version 1.0
def measurement_input_system(question):
    error = "Sorry, that is not a valid number above 0" #Displays error message if the number input is below 0.
    done = False
    while done == False:
        try:
            response = float(input(question))
            if response >0:
                break
            else:
                print(error)
        except ValueError:
            print(error)
    return response
keep_going = "" #Loop
while keep_going == "": #Loop
    width = measurement_input_system("Enter a number for width: ")
    height = measurement_input_system("Enter a number for height: ")
    costpermeter = measurement_input_system("Enter a number for the cost of your fencing per meter: ")
    perimeter = 2*(width+height)
    cost = costpermeter*perimeter
    print(f"The perimeter is {perimeter} the cost is {cost}") #Display the calculation results.
    keep_going = input ("Press <Enter> to continue or press any other key to quit.") #Asks the user if they want to continue the program or exit the program

