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

"""


def sumss(n : int):
    total = 0
    for i in range(0,n+1):
        
        total += i 
    return total

print(sumss(10))