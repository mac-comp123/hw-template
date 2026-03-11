usrNum = input("Enter size: ")
num = int(usrNum)
print("* " * num)
for i in range(1, num - 1):
    space = "  " * (num - 2)
    print("*" + space + " *")
print("* " * num)
