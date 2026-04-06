phonebook={}

def add(name,number):
    if name in phonebook:
        print("name already in phonebook")
    else:
        phonebook[name]=number    
    return
def find(name):
    if name in phonebook:
        print(f'{name},{phonebook[name]}')
    else:
        print("name not in book")    
def delete(name):
    if name in phonebook:
        phonebook.pop(name,None)
        print("name deleted")
    else:
        print("name is not in phonebook")
    return        
def all_list():
    for i,j in phonebook.items():
        print(i,j)
    return    

while True:
    cmd=input("Enter the comand:")
    parts=cmd.split()
    if parts[0]=="quit":
        break
    if parts[0]=="add":
        add(parts[1],parts[-1])
    if parts[0]=="find":
        find(parts[1])
    if parts[0]=="delete":
        delete(parts[1])
    if  parts[0]=="list":
        all_list()               