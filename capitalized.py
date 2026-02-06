"""
Declare a function named capitalize_list_items. 
It takes a list as a parameter and it returns a
capitalized list of items

"""

def capitalized_list_items(lst : list):
    ls = []
    for word in lst:
        ls.append(str(word).capitalize())

    return ls

print(capitalized_list_items(["umang", "peski", "sujata"]))

