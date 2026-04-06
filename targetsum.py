def targetindex(numbers,target):
    setter={}
    for i,num in enumerate(numbers):
        comp=target-num
        if comp in setter:
            return (setter[comp],i)
        setter[num]=i    
        

print(targetindex([2,7,11,15],9))
