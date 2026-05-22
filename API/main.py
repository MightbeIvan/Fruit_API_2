#imports
import requests
import json
import os

os.system('clear||cls')

#Define the Fruit clasd
class Fruit:
    def __init__(self,name,calories,sugar,family):
        self.__name = name
        self.__family = family
        self.__sugar = sugar
        self.__calories = calories
    
    def getCalories(self):
        return self.__calories
    
    def __str__(self):
        return f"{self.__name}: \n familly {self.__family} \n calories: {self.__calories} \n Sugar: {self.__sugar}"
    
    def getSugar(self):
        return self.__sugar
    

    

#Fumctions to fetch from API
def fruitJSon(fruit):
        
        endpoint = url = f"http://www.fruityvice.com/api/fruit/{fruit}"

        response = requests.get(endpoint)

        fruit_data = response.json()

        return fruit_data

#List

fruits = []

#Welcome the user.

print("Welcome To Fruit Tracker")

#Ask the  user for the fruits:

gameRunning = True

while gameRunning == True:
    print("What fruit would you like to see?")
    
    userChoice = input(">")

    # call the API

    fruitJSon= fruitJSon(userChoice)

    #Create the fruit objects
    newFruit = Fruit(fruitJSon["name"],fruitJSon["nutritions"]["calories"], fruitJSon["nutritions"]["sugar"], fruitJSon["family"])
    print(f"\n{newFruit}\n")
    #add to list
    fruits.append(newFruit)

    #Adding More

    print("Do you want to add another fruit? (y/n)")

    runAgain = input(">").replace("Yes", "yes").replace("No","no").lower()

    if runAgain == "yes" or runAgain ==  "y":
        gameRunning == True
    
    elif runAgain == "no" or  runAgain == "n":
        break

    else:
        "Invalid Input, Ending the Program "
        break

# display all
totalCarbs = 0 
totalCals = 0
for item in fruits:
    totalCals += item.getCalories()
for item in fruits:
    totalCarbs += item.getSugar()
print(f"total Sugars: ", {totalCarbs})
print(f"total Calories: ", {totalCals})
#PlaceHOlder Display

print(fruits)

