print("===== CAR SYSTEM =====")

car_status = input("Enter car status (ON/OFF): ").lower()


if car_status == "on":

    print("Beep Beep!!!")
    print("Car is already ON")
    
    again = input("Do you want to turn ON again? yes/no: ").lower()

    if again == "yes":
        print("Warning: Vehicle is already in ON state")
    else:
        print("Car is continuing in ON state")


    # check lights
    headlight = input("Headlight status (on/off): ").lower()

    print("Headlights are " + ("ON" if headlight == "on" else "OFF"))


else:

    print("Car is OFF")

    start = input("Do you want to start the car? yes/no: ").lower()


    if start == "yes":

        print("\nChecking doors...")


        front_left = input("Front Left Door open/close: ")
        front_right = input("Front Right Door open/close: ").lower()
        rear_left = input("Rear Left Door open/close: ").lower()
        rear_right = input("Rear Right Door open/close: ").lower()
        boot = input("Boot Door open/close: ").lower()
        bonnet = input("Bonnet Door open/close: ").lower()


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

        elif boot == "open":
            print("Boot Door is open")
            print("Close Boot Door. Vehicle cannot start")

        elif bonnet == "open":
            print("Bonnet Door is open")
            print("Close Bonnet Door. Vehicle cannot start")

        else:
            print("All doors are closed")
            print("Vehicle Started")


        headlight = input("Headlight status on/off: ").lower()

        print("Headlights are " + ("ON" if headlight == "on" else "OFF"))


    else:
        print("Vehicle remains OFF")