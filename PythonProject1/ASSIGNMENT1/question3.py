fruits={"apple":5,"banana":7}

def lookup(dictionary,search_term):
    matches=[]
    for key in dictionary:
        if search_term.lower() in key.lower():
            matches.append(key)

    if len(matches)==1:
        print("found fruit")
    elif len(matches) >1:
        print("more than 1 keys")
    else:
        print("no fruit found")

lookup(fruits,"NANA")