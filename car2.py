print("""
 VEHICLE SAFETY CHECK SYSTEM        
 1. Set Door Status                       
 2. Set Headlight Status                  
 3. Start Engine                          
 4. Stop Engine                           
 5. View Vehicle Status                   
 6. Exit Application                     
""")
driverDoor = False
passengerDoor = False
rearLeftDoor = False
rearRightDoor = False
trunk = False
frunk = False
headLight = False
tailLights = False
fogLights = False
ledLights = False
engine = False
while True:
    choice = input("Enter your choice (1-6): ")
    match choice:
        case '1':
            print("Set Door Status")
            door = input("Enter door name (driver/passenger/rearleft/rearright/trunk/frunk): ")
            status = input("Enter open/close: ")
            if door == "driver":
                if status == "open":
                    driverDoor = True
                else:
                    driverDoor = False
            elif door == "passenger":
                if status == "open":
                    passengerDoor = True
                else:
                    passengerDoor = False
            elif door == "rearleft":
                if status == "open":
                    rearLeftDoor = True
                else:
                    rearLeftDoor = False
            elif door == "rearright":
                if status == "open":
                    rearRightDoor = True
                else:
                    rearRightDoor = False
            elif door == "trunk":
                if status == "open":
                    trunk = True
                else:
                    trunk = False
            elif door == "frunk":
                if status == "open":
                    frunk = True
                else:
                    frunk = False
            print("Door status updated")
        case '2':
            print("Set Light Status")
            light = input("Enter light name: ")
            status = input("Enter on/off: ")
            if light == "head":
                if status == "on":
                    headLight = True
                else:
                    headLight = False
            elif light == "tail":
                if status == "on":
                    tailLights = True
                else:
                    tailLights = False
            elif light == "fog":
                if status == "on":
                    fogLights = True
                else:
                    fogLights = False
            elif light == "led":
                if status == "on":
                    ledLights = True
                else:
                    ledLights = False
            print("Light status updated")
        case '3':
            if engine == True:
                print("Engine already running")
            elif driverDoor or passengerDoor or rearLeftDoor or rearRightDoor or trunk or frunk:
                print("Cannot start engine. Close all doors")
            else:
                engine = True
                print("Engine started successfully")
        case '4':
            if engine == False:
                print("Engine already OFF")
            else:
                engine = False
                if headLight or tailLights or fogLights or ledLights:
                    print("Engine stopped")
                    print("Lights are ON")
                else:
                    print("Engine stopped successfully")
        case '5':
            print("\nENGINE:", engine)
            print("Driver Door:", driverDoor)
            print("Passenger Door:", passengerDoor)
            print("Rear Left Door:", rearLeftDoor)
            print("Rear Right Door:", rearRightDoor)
            print("Trunk:", trunk)
            print("Frunk:", frunk)
            print("Head Light:", headLight)
            print("Tail Light:", tailLights)
            print("Fog Light:", fogLights)
            print("LED Light:", ledLights)
        case '6':
            print("Thank you. Drive safe")
        case _:
            print("Invalid choice")