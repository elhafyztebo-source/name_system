admins = ["Tebo", "Ahmad", "DTUBILO", "Admin"]

name = input("Please Enter Your Name: ").strip()

if name in admins:
    print(f"Hello {name} WelcomeBack")

    option = input("Delete or Update your Name? ").strip().lower()

    if option == "update" or option == "u":
        theNewName = input("Enter the new name: ").strip().capitalize()
        admins[admins.index(name)] = theNewName
        print("The new name updated!!")
        print(admins)

    elif option == "delete" or option == "d":
        admins.remove(name)
        print("Name Deleted!")
        print(admins)

    else:
        print("Wrong Option Choice")

else:
   status = input("Not Admin, Add You Y,N?").strip().capitalize()

   if status == "Yes" or status == "Y" :
    print("You Have Been Added")

    admins.append(name)
    print(admins)       

   else:
    print("You are not Added")
  