"""  
    Declare a function named add_item. 
    It takes a list and an item parameters.
    It returns a list with the item added at the end.

    food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk'];
    print(add_item(food_stuff, 'Meat'))     # ['Potato', 'Tomato', 'Mango', 'Milk','Meat'];
    numbers = [2, 3, 7, 9];
    print(add_item(numbers, 5))      # [2, 3, 7, 9, 5]

"""

def add_item(food_stuff : list , item ):
    new_food = food_stuff.copy()
    food = new_food.append(item)
    return new_food

print(add_item(["Potato", "Mango"], "Meat"))
print(add_item(["1", "2", "5"], "9"))