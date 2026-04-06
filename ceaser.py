def decode(letter,num):
    lister=[]
    num=num%26
    for char in letter:
        target=ord(char)-num
        if(char.islower() and target<123):
            jujubi=chr(target)
            lister.append(jujubi)
        elif(char.islower() and target>122):
            lalaland=target-122
            sheldon=chr(96+lalaland)
            lister.append(sheldon)
        elif(char.isupper() and target<91):
            jujubi=chr(target)
            lister.append(jujubi)
        elif(char.isupper() and target>90):
            lalaland=target-90
            sheldon=chr(64+lalaland)
            lister.append(sheldon)    
        else:
            lister.append(char)
    shakila="".join(lister)
    return shakila 

print(decode("Khoor, Zruog!", 3))   # Hello, World!    
print(decode("aaa", 1))  # should be "zzz"
print(decode("aaa", 1))  # should be zzz