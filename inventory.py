inventory = {"apple": 10, "banana": 5, "orange": 3}

def restock(item, qty):
    # add qty to inventory[item]
    if item in inventory:
        inventory[item]=inventory[item]+qty
    else:
        inventory[item]=qty    

def sell(item, qty):
    if item not in inventory:
        print("Item not found")
        return
    if (inventory[item]-qty)<0:
        print('Not enough quantity')
    else:
        inventory[item]=inventory[item]-qty    
    # subtract qty from inventory[item]
    # but check if enough stock first

def low_stock():
    lister=[]
    for i,j in inventory.items():
        if inventory[i]<3:
            lister.append(i)
    return lister
    # find items where inventory[item] < 3

def total_items():
    # sum all values in inventory
    total=0
    for i,j in inventory.items():
        total=total+inventory[i]
    return total    

restock("apple", 5)
print(inventory["apple"])   # 15

sell("banana", 3)
print(inventory["banana"])  # 2

sell("banana", 10)          # Not enough quantity

print(low_stock())          # ["orange", "banana"]
print(total_items())        # total count    