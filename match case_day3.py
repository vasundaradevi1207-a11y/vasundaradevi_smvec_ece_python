screen=str(input("Enter screen name:"))
match screen:
    case "home":
        print("opening home screen")
    case "profile":
        print("opening profile screen")
    case "search":
        print("opening search screen")
    case _:
        print("default")
