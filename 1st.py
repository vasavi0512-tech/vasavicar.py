print("===== CAR SYSTEM =====")
car_status = input("Enter car status (ON/OFF): ")
if car_status == "ON":
    print("Beep Beep!!!")
    print("Car is already ON")
    again = input("Do you want to turn ON again? yes/no: ")
    if again == "yes":
        print("Warning: Vehicle is already in ON state")
    else:
        print("Car is continuing in ON state")
    headlight = input("Headlight status on/off: ")
    print("Headlights are " + ("ON" if headlight == "on" else "OFF"))
else:
    print("Car is OFF")
    start = input("Do you want to start the car? yes/no: ")
    if start == "yes":
        print("\nChecking doors")
        front_left = input("Front Left Door open/close: ")
        front_right = input("Front Right Door open/close: ")
        rear_left = input("Rear Left Door open/close: ")
        rear_right = input("Rear Right Door open/close: ")
        trunk_door = input("Trunk Door open/close: ")
        front_cover = input("Front Cover open/close: ")
        if front_left == "open":
            print("Front Left Door is open")
            print("Close Front Left Door. Vehicle cannot start")
        elif front_right == "open":
            print("Front Right Door is open")
            print("Close Front Right Door. Vehicle cannot start")
        elif rear_left == "open":
            print("Rear Left Door is open")
            print("Close Rear Left Door. Vehicle cannot start")
        elif rear_right == "open":
            print("Rear Right Door is open")
            print("Close Rear Right Door. Vehicle cannot start")
        elif trunk_door == "open":
            print("Trunk Door is open")
            print("Close Trunk Door. Vehicle cannot start")
        elif front_cover == "open":
            print("Front Cover is open")
            print("Close Front Cover. Vehicle cannot start")
        else:
            print("All doors are closed")
            print("Vehicle Started")
        headlight = input("Headlight status on/off: ")
        print("Headlights are " + ("ON" if headlight == "on" else "OFF"))
    else:
        print("Vehicle remains OFF")