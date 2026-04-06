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