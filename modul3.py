import os
os.system("cls")

# BMI_kg = float(input("hur mycket väger du i KG?: "))

# name = input("Vad heter du?: ")

# age = int(input("Hur gammal är du?: "))

# längd = float(input("Hur lång är du i meter?: "))

# try:
#     print("hej",name, "du är",age,"år gammal och",längd,"meter lång")

# except:
#     print("du måste skriva ditt namn med bokstäver, ålder i siffror och längd i cm!!")    

# if age >= 12 and längd>=1.4:
#     print("du får åka monster!")
     
# else:
#     print("du får tyvär inte åka monster")

# z = längd ** 2 

# diff = BMI_kg / z

# try:
#     print("ditt bmi är: ",diff)

# except:
#     print("du måste skriva läng i meter och din vikt i kg annars funkar inte bmi calculator")    

# clear = input("pressa knapp för att fortsätta")
# os.system("cls")
# import math

# print("beräkna en cirkels area")

# r = int(input("ange radie: "))
# unit = input("välj enhet: ")
# r2 = r * r
# print("area på cirkeln =  ", r2 * math.pi,unit)

print("Tärning kastare")

import random
print(random.randint(1, 6))

while True:
    
    try:
      kast = int(input("ange hur många tärningar du vill kasta: "))
      break
    except: 
        print("Du måste skriva siffror!!")

for _ in range(kast):
    print(random.randint(1, 6))