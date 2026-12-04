favorite_languages = {
'jen': 'python',
'sarah': 'c',
'edward': 'ruby',
'phil': 'python',
}

friends = ["sarah", "jon"]

for name in friends:
    print(name.title())
    if name in favorite_languages:
        print(f"cяб паря что прошел ")
    else:
        print("ну ты и пидор")
