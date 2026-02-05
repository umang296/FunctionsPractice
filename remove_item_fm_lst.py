"""  
    Declare a function named remove_item.
    It takes a list and an item parameters.
     It returns a list with the item removed from it.

    food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk']
    print(remove_item(food_stuff, 'Mango'))  # ['Potato', 'Tomato', 'Milk'];
    numbers = [2, 3, 7, 9]
    print(remove_item(numbers, 3))  # [2, 7, 9]

"""
'''
def remove_item(lst : list, item):
    lst.remove(item)
    return lst

print(remove_item(["Umang", "eggs", "meat", "bread"], "Umang"))

'''

def remove_item(lst : list, item):
    new_list = lst.copy()
    if item in new_list:
        new_list.remove(item)
    return new_list

print(remove_item(["Umang", "eggs", "meat", "bread"], "Umang"))
