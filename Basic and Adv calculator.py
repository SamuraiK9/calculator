#(USER NOTES: THIS IS A BASIC PROGRAM SO PLEASE FOLLOW INSTRUCTIONS STRICTLY TO AVOID ERRORS, ENTER NUMBERS WHERE REQUIRED AND TEXT WHERE REQUIRED)

#basic program so no need to have contingency code for every user error like try, raise etc

import math

#def main function that calls both calculators
def main():
    print("Hello, welcome to your basic calculator")
    basic_cal()
    print()
    print("Welcome to your advanced calculator")
    adv_cal()
    print("Thank you and goodbye")
   
    
            
       
#define basic cal function    
def basic_cal():
    operators = ["+", "-", "*", "/"] #list of operators
    print(f"Your 4 operators will be {operators}, addition, subtraction, multiplication and division")
 

    x = int(input("Please enter your first number greater than 0: ")) #input into interger
    y = int(input("Pleaae enter your second number greater than 0: "))
    
    while True:        
        o = input(f"Please enter your operator of choice {operators}: ")
            
        if o == operators[0]: #operator index
            answer = x + y
            print(f"{x} add {y} = {answer}")
            break
        elif o == operators[1]:
            answer = x - y
            print(f"{x} minus {y} = {answer}")
            break
        elif o == operators[2]:
            answer = x * y
            print(f"{x} multiplied by {y} = {answer}")
            break
        elif o == operators[3]:
            answer = x / y
            print(x, "divided by", y, "=", round(answer, 2))#division using round function to 2 decimal numbers
            break
        else:
            print("You must enter valid whole numbers greater than 0 and a valid operator")


#define adv cal functions
def adv_cal():
    
    print("There are 3 calculations you can do, square root of a number, raise a number to an exponent and finally a logarithmic function where you can undo the power to see the exponent")
    #infinite loop to get correct input then proceed
    while True:
        f = input("Please type 's' for square root, 'r' to raise to a power and 'log' for logarithm(undoing the power): ")
        if f == "s":
            x = int(input("Pick a number greater than 0 that you would like to square root: "))
            answer = math.sqrt(x)
            print("The square root of your number", x, "is", round(answer, 3))
            break
        
        elif f == "r":
            print("Please choose 2 whole numbers, the first number as the base and the second as the one you would like to raise to(the exponent)")
            x = int(input("Please choose a whole number greater than 1 [the base]: "))
            y = int(input("Please choose a second number greater than 0 [the exponent]: "))
            answer = pow(x, y)
            print(f"{x} raised to the power of {y} is {answer}")
            break
        
        elif f == "log": 
            print("To find the exponent you must enter first a large whole number that was the answer of the second number being raised by the exponent")
            while True: #infinite loop to get right number
                x = int(input("Please enter a whole number greater than 1000 but less than 100000000: "))
                if not 1000 <= x <= 100000000:
                    continue #ask again
                while True: #loop for y
                    y = int(input("Please enter a whole number between 2 and 1000: "))
                    if not 2 <= y <= 1000:
                        continue #ask again
                    
                    break #1st break out of y loop
                
                break #2nd break out of x loop
            
            answer = math.log(x, y)
            print("The exponent that was used to raise", y, "to", x, "is", round(answer, 5))
            break #last break out of entire 1st while loop

        else:
            print("Invalid resonse, please type 's', 'r' or 'log'")
        

if __name__ == "__main__":
    main()


