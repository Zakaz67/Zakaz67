def make_album(name, song, zkz = None):
    muzon = {
        "имя певца": name, 
        "его музыка": song,
    }
    if zkz:
        muzon["количество дорожек :"] = zkz
    return muzon
while True:
    k = input("напиши q чтоб выйти" +"\nимя испольнителя : " )
    if k == "q":
        break

    d = input("напиши q чтоб выйти" + "\nего музон : ")
    if d == "q":
        break
    a = make_album(k, d)
    print(a)