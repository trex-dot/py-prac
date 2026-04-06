def encode(letter,num):
    lister=[]
    num=num%26
    for char in letter:
        target=ord(char)+num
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
def decode(letter, num):
    return encode(letter, -num)

print(encode("Hello, World!", 3))   # Khoor, Zruog!
print(decode("Khoor, Zruog!", 3))   # Hello, World!        
print(encode("hello", 3))   
print(encode("xyz", 3))             
print(encode("hello", 3))         # khoor
print(encode("xyz", 3))           # abc
print(encode("Hello, World!", 3)) # Khoor, Zruog!
print(decode("Khoor, Zruog!", 3))  # works — no letters near A or a
print(decode("abc", 3))            # should be "xyz" — does it work?
print(decode("aaa", 1))  # should be "zzz"