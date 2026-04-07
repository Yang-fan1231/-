import time
print('5')
time.sleep(1)
print('4')
time.sleep(1)
print('3')
time.sleep(1)
print('2')
time.sleep(1)
print('1')
time.sleep(1)
print("项目开始")
while True:
        print("按f后回车键退出")
        while True:
                a=input("请输入你的年龄：")
                if a=='f':
                        exit()
                else:
                        try:
                                a=int(a)
                                break
                        except:
                                print("数值错误，请输入整数。")
        while True:
                b=input("请输入你的体重数字（kg）：")
                if b=='f':
                        exit()
                else:
                        try:
                                b=float(b)
                                break
                        except:
                                print("数值错误，请输入数字。")
        while True:
                c=a*b*0.45
                if c<15:
                        print("你很瘦小")
                        break
                elif c>30:
                        print("你要减重")
                        break
                elif c>50:
                        print("你搞笑吧？")
                        break
                else:
                        print("你很健康")
                        break
