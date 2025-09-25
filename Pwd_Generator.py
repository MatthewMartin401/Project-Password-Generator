#  Project: Password Generator
#  Status: Complete
#  Creator: Me

import random
import datetime
random.seed = int(datetime.datetime.now().timestamp())

Lenth = int(input("Pasword Length: "))

UpCase = False if str(input("Include Upper-case?")) in ["N", "n", "no", "No", "False", "F"] else True
LowCase = False if str(input("Include Lower-case?")) in ["N", "n", "no", "No", "False", "F"] else True
Numeric = False if str(input("Include Numeric?")) in ["N", "n", "no", "No", "False", "F"] else True
Symbols = False if str(input("Include Symbols?")) in ["N", "n", "no", "No", "False", "F"] else True
SymbolList = """()[]}{<>,.\|?/@~#:;+=-*&^%$£"'!`¬"""

psw = ""

while True:
    rdm = random.randint(33, 126)
    temp = str(chr(rdm))
    # print(temp)
    # print(temp.isdigit() == Numeric)
    # print(temp.upper() == UpCase)
    # print(temp.islower() == LowCase)
    # print(temp.isascii() == Symbol)

    print(len(psw))
    if (temp in SymbolList and Symbols):
        psw += temp
    elif (temp.isupper() != False and temp.isupper() == UpCase):
        psw += temp
    elif (temp.islower() != False and temp.islower() == LowCase):
        psw += temp
    elif (temp.isdigit() != False and temp.isdigit() == Numeric):
        psw += temp
    if len(psw) == Lenth:
        break
print(psw)