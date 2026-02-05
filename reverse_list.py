"""
    Declare a function named reverse_list. 
    It takes an array as a parameter and it returns the reverse of the array (use loops).

    print(reverse_list([1, 2, 3, 4, 5]))
    [5, 4, 3, 2, 1]
    print(reverse_list(["A", "B", "C"])) 
    ["C", "B", "A"]
    
"""


def reverse_list(array = []):
    
    lst =[]
    i = len(array) - 1 
    while i >= 0:
        lst.append(array[i])
        i -= 1
    return lst

print(reverse_list([1,2,3,4,5,6]))

