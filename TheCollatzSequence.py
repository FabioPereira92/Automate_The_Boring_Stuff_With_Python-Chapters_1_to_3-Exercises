# This program does The Collatz Sequence starting on an integer typed by the user

# Definition of the collatz() function
def collatz(number):
    if number % 2 == 0:
        return number//2
    else:
        return 3*number+1

# Asking the user for input    
print('Enter number:')

# Error handling if the user types a non integer
while True:
    try: 
        number = int(input())
        break
    except ValueError:
        print('You must enter an integer:')

# Printing The Collatz Sequence    
while True:
    if collatz(number) != 1:
        print(str(collatz(number)))
        number = collatz(number)
    else:
        print(str(collatz(number)))
        break
        
    
