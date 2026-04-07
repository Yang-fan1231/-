print("The program is on.")
while True:
        print("Click 's' + 'Enter' for exiting the program")
        while True:
            a=input("Please give an int:")
            if a=='s':
                        exit()
            else:
                    try:
                            a=int(a)
                            break
                    except:
                            import time
                            print("Your number is not an int.\nPlease give an int after 5s.")
                            time.sleep(1)
                            print("4")
                            time.sleep(1)
                            print("3")
                            time.sleep(1)
                            print("2")
                            time.sleep(1)
                            print("1")
                            time.sleep(1)
        while True:
                    b=input("Please give a number:")
                    if b=='s':
                            exit()
                    else:
                            try:
                                b=float(b)
                                break
                            except:
                                print("You should give a number.")
        
        c=a+b*0.45
        print(c)
