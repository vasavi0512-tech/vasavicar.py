frontdoor1 = "closed"
frontdoor2 = "closed"
backdoor1 = "closed"
backdoor2 = "closed"
trunkdoor = "closed"
frunkdoor = "closed"
light1 = "off"
light2 = "off"
light3 = "off"
light4 = "off"
engine = "off"
while True:
    print("=====menu=====")
    print("1. doors status")
    print("2. lights status")
    print("3. start engine")
    print("4. stop engine")
    print("5. view status")
    print("6. exit")
    choice = input("enter your choice:")
    if choice == "1":
        doornumber = input("enter door number(1-6):")
        status = input("enter status(open/closed):")
        if doornumber == "1":
            frontdoor1 = status
        elif doornumber == "2":
            frontdoor2 = status
        elif doornumber == "3":
            backdoor1 = status
        elif doornumber == "4":
            backdoor2 = status
        elif doornumber == "5":
            trunkdoor = status
        elif doornumber == "6":
            frunkdoor = status
    elif choice == "2":
        lightnumber = input("enter light number(1-4):")
        status = input("enter status(on/off):")
        if lightnumber == "1":
            light1 = status
        elif lightnumber == "2":
            light2 = status
        elif lightnumber == "3":
            light3 = status
        elif lightnumber == "4":
            light4 = status
    elif choice == "3":
        if frontdoor1 == "open" or frontdoor2 == "open" or backdoor1 == "open" or backdoor2 == "open" or trunkdoor == "open" or frunkdoor == "open":
            print("door open")
        elif engine == "on":
            print("engine is already on")
        else:
            engine = "on"
            print("engine started")    
    elif choice == "4":
        if engine == "off":
            print("engine is already off")
        else:
            engine = "off"
            if light1 == "on" or light2 == "on" or light3 == "on" or light4 == "on":
                print("turn off the lights to stop the engine")
    elif choice == "5":
        print("front door 1:", frontdoor1)
        print("front door 2:", frontdoor2)
        print("back door 1:", backdoor1)
        print("back door 2:", backdoor2)
        print("trunk door:", trunkdoor)
        print("frunk door:", frunkdoor)
        print("light 1:", light1)
        print("light 2:", light2)
        print("light 3:", light3)
        print("light 4:", light4)
        print("engine status:", engine)
    elif choice == "6":
        break
    else:
        print("invalid choice")