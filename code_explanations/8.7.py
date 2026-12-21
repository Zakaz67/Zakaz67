def make_album(name, song, zkz = None):
    muzon = {
        "имя певца": name, 
        "его музыка": song,
    }
    if zkz:
        muzon["количество дорожек :"] = zkz
    return muzon
a = make_album("Юрий Каплан", "92")
b = make_album("egor letov", "черный пн")
c = make_album("moon", "hydrogen")
print(a)
print(b)
print(c)