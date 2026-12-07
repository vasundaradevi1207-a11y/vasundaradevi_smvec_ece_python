performance=int(input("Enter the performance:"))
match performance:
    case 1:
        print("Excellent")
    case 2:
        print("Good")
    case 3:
        print("nice")
    case 4:
        print("average")
    case 5:
        print("not good")
    case _:
        print("not a performace")
        
