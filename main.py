contacts = {}

while True:
    print("\n1. Kontakt qo'shish")
    print("2. Kontakt qidirish")
    print("3. Barcha kontaktlar")
    print("4. Chiqish")

    choice = input("Tanlang: ")

    if choice == "1":
        name = input("Ism: ")
        phone = input("Telefon: ")
        contacts[name] = phone

    elif choice == "2":
        name = input("Qidirilayotgan ism: ")

        if name in contacts:
            print("Telefon:", contacts[name])
        else:
            print("Topilmadi")

    elif choice == "3":
        for name, phone in contacts.items():
            print(name, "-", phone)

    elif choice == "4":
        break
