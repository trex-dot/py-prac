def counteR(words):
    words=words.lower()
    words="".join(sorted(words))
    wcounter={}
    for char in words:
        if char in wcounter:
            wcounter[char]=wcounter[char]+1
        else:
            wcounter[char]=1
    best_char = None
    best_count = 0
    for char, count in wcounter.items():
        if count > best_count:
            best_count = count
            best_char = char
    return best_char
    

def charc(sentence):
    klm={}
    for char in sentence.split():
        bmw=counteR(char)
        klm[char]=bmw
    return klm   

print(charc("hello world python"))
