signal = input("Enter traffic signal: ").lower()

if signal == "red":
    print("STOP")

elif signal == "yellow":
    print("GET READY")

elif signal == "green":
    print("GO")

else:
    print("Invalid Traffic Signal")
