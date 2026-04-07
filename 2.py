import time
print('2')
time.sleep(1)
print('1')
time.sleep(1)
print("start.")
while True:
                print("s+enter=exit")
                while True:
                                a=input('Give an integer:')
                                if a == 's' :
                                                exit()
                                else:
                                        try:
                                                a=int(a)
                                                break
                                        except:
                                                print("please")
                while True:
                                b=input("Give a name:")
                                if b == 's' :
                                                exit()
                                else:
                                        break
                                
                c=f"{a} is {b}'s age."
                print(c)
