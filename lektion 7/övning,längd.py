def langstaOrd(ord1, ord2):
    if len(ord1) > len(ord2):
        return ord1
    else:
        return ord2

print(langstaOrd("bok", "linjal"))

def langstaOrd(ord1, ord2):
    return max(ord1, ord2, key=len)

print(langstaOrd("bok", "linjal"))