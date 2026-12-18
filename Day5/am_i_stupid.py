maybe = []

def recursive_thing():
    maybe.append(1)
    if len(maybe) > 10:
        return False
    else:
        return recursive_thing()

recursive_thing()
print(len(maybe))