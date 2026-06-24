car=input("enter the car status(on/off):")
if car=="on":
    print("car is on")
    start=input("press start button(yes/no):")
    if start=="yes":
        print("car is already on")
        front_right=input("front right door is open or close:")
        front_left=input("front left door is open or close:")
        rear_right=input("rear right door is open or close:")
        rear_left=input("rear left door is open or close:")
        boot=input("boot is open or close:")
        bonnet=input("bonnet is open or close:")
        lights=input("lights are on or off:")
        if front_right=="open":
            print("stupid you close the front right door")
            if front_left=="open":
                print("stupid you close the front left door")
                if rear_right=="open":
                    print("stupid you close the rear right door")
                    if rear_left=="open":
                        print("stupid you close the rear left door")
                        if boot=="open":
                            print("stupid you close the boot")
                            if bonnet=="open":
                                print("stupid you close the bonnet")
                                if lights=="on":
                                    print("lights are on")
                                else:
                                    print("lights are off")
                                    print("car can't start because one or more doors are open if door-open else car will start")
                                    if lights=="on":
                                        print("lights are on turn off the lights to start the car")
                                    else:
                                        print("vehilce is off")