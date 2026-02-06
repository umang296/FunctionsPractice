"""
    Declare a function named sum_of_numbers. 
    It takes a number parameter and it adds all the numbers in that range.

    print(sum_of_numbers(5))  # 15
    print(sum_of_numbers(10)) # 55
    print(sum_of_numbers(100)) # 5050
"""
"""
added = 0
def sum_of_numbers(num: int):
    global added
    for i in range (0 , num ):
        i += 1
        added += i
    return added

print(sum_of_numbers(100))




def sumss(n : int):
    total = 0
    for i in range(0,n+1):
        
        total += i 
    return total

print(sumss(10))
"""
# Declare a function named sum_of_odds. It takes a number parameter and it adds all the odd numbers in that range.
def sum_of_odds(num : int):
    
    total = 0
    for i in range(1, num + 1, 2):
            
        total += i
    return total
    
print(sum_of_odds(10))


def sum_of_odds(num : int):
    
    total = 0
    for i in range(0, num + 1, 2):
            
        total += i
    return total
    
print(sum_of_odds(10))

"""

    Declare a function named evens_and_odds . It takes a positive integer as parameter and it counts number of evens and odds in the number.
    print(evens_and_odds(100))
    # The number of odds are 50.
    # The number of evens are 51.
"""

def evens_and_odds(num : int):
    count_even = 0
    count_odd = 0
    for i in range(0 , num + 1 ):
        if i % 2 == 0:
            count_even += 1
        
        if i % 2 == 1:
            count_odd += 1

    return f'The numbers of even are {count_even} \nThe numbers of odd are {count_odd}' 

print(evens_and_odds(100))

# Call your function factorial, it takes a whole number as a parameter and it return a factorial of the number
def factorial(num : int ):
    fact = 1
    for i in range (1 , num+1):
        fact *= i
    return fact

print(factorial(5))

# Call your function is_empty, it takes a parameter and it checks if it is empty or not
def is_empty(value ):
    if not value:
        return 'Empty'
    return 'Not Empty'
print(is_empty(True))