def encode(input):
    characters=input
    lister=[]
    var1=characters[0]
    counter=1
    for i in range(1,len(characters)):
        
        if(var1==characters[i]):
            counter+=1

        else:
            lister.append(str(counter)+var1)
            var1=characters[i]
            counter=1
    lister.append(str(counter) + var1)
    answer="".join(lister)
    return answer
test="aaafffhgiiii"
print(encode(test))

def decode(text):
    lister=[]
    for i in range(0,(len(text)-1),2):
        var1=int(text[i])
        var2=text[i+1]
        kimmy=var1*var2
        lister.append(kimmy)
        
    jimmyBrown="".join(lister)
    return jimmyBrown        
texter="2b6f3n"
print(decode(texter))    

original = "aaafffhgiiii"
encoded = encode(original)
decoded = decode(encoded)

print(encoded)              
print(decoded)              
print(decoded == original) 
        