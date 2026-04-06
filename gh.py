def encode(text):
    lister = []
    var1 = text[0]      # outside loop
    counter = 1         # outside loop

    for i in range(1, len(text)):
        if var1 == text[i]:
            counter += 1
        else:
            lister.append(str(counter) + var1)
            var1 = text[i]
            counter = 1

    lister.append(str(counter) + var1)   # add last group

    return "".join(lister)