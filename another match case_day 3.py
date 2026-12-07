doctor=str(input("Enter the name:"))
match doctor:
    case "accident":
        print("critical")
    case "viral fewer":
        print("high priority or normal")
    case "nothing":
        print("general")
    case _:
        print("Enter the correct of gateway of category")
