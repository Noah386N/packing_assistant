packing_list_1 = []
list_of_trips = []
filled_trip = None
#importing python math package in order to calculate rounding up/down etc
import math                                             
from General_Data import Beach_Trip, Skiing_Trip
#importing deepcopy so when creating packing lists the original version isnt changed
from copy import deepcopy
import json

#Festlegen des Current trips (trip der durhc selection kreeirt wird, ist immer der current trip, so können wir später evtl. erweitern falls wir mehrere trips haben wollen)
Function_1= None #Function_1 = unser aktueller trip, wir müssen Variable schon hier definieren, damit man zb Funktion 2 nicht aufrufen kann, ohne das Function_1 etwas enthält (Würde sonst abstürzen weil trip leer = Show Items funktioniert nicht)

#Calculating the amount of items needed for duration
def calculate_quantity(item, duration):
    if item["Per Day"] is None:
        return 1
    else:
        return math.ceil(item["Per Day"] * duration)

#Creating copy of trip and assigning previously calculated quantity
def fill_packing_list(trip, duration):
    custom_trip = deepcopy(trip)
    custom_trip["Duration"] = duration
    for item in custom_trip["packing_list"]:
        item["Quantity"] = calculate_quantity(item, duration) 
    return custom_trip
        
#10 Generate the trip calling user input and putting it through predefined functions
def Generate_Trip():
    global filled_trip
    location = input("Chose your Trip: Beach or Skiing? ")
    if location.strip() == (""):        #Acceptance Criteria: Empty Destinations are not accepted
        print("No Trip was entered!")
        return None
    if location.lower().strip() == "beach":
        chosen_trip = Beach_Trip      
    elif location.lower().strip() == "skiing":
        chosen_trip = Skiing_Trip    
    else:
        print("No Predefined Trip exists! / Check your spelling!")
        return None         #Fixes problem with wrong input
    while True:         #Acceptance Criteria: Duration must be a positive number (0 or below prevented)
        try:
            duration = int(input("How many days is your Trip? "))
            if duration <= 0:
                print("Please enter a valid number. ")
            else:
                break
        except ValueError:      #Acceptance Criteria: Duration must be a positive number ("seven" instead of 7 prevented)
            print("Please enter a valid number. ")
    filled_trip = fill_packing_list(chosen_trip, duration)
    while True:
        name = (input("Name your trip. "))
        if name.strip() == "":
            print("No name was entered. Please name your trip.")
            continue
        name_taken = False
        for trip in list_of_trips:
            if name.lower().strip() == trip["Name"].lower().strip():
                name_taken = True
        if name_taken:
            print("The chosen name is already taken. Please choose a different name")
        else:
            break
    filled_trip["Name"] = name
    list_of_trips.append(filled_trip)       #Trip gets added to the list of trips for choose_packinglist choice
    return filled_trip
#Is it possible it runs into an error if you first type in a wrong input so ex. misspelled "Skiing" and then try again? 

def choose_packinglist() : 
    global filled_trip
    for trip in list_of_trips:
        print("- ", trip["Name"])
    while True:
        packinglist_choice = input("Which trips packing-list would you like to select? ")  
        for trips in list_of_trips:
            if trips["Name"].lower().strip() == packinglist_choice.lower().strip():
                filled_trip = trips
                return filled_trip
        print("Trip is not defined! / Check your spelling!")      

def get_status_text(item) : #Hilfsfunktion, damit wir packing status nicht einfach True oder False haben sondern False = Unpacked True = Packed (Schönere klarere Darstellung)
    if item ["Packing Status"] == True : 
        return "packed"
    else : 
        return "unpacked"

def show_items(trip):
    if len(trip) == 0:
       print("Packing list is empty.")

    else :
       
       print("-----------------------------------------------------------------------------------------------")
       print(f"{'Name':<35} | {'Quantity':<10} | {'Category':<30} | {'Status':<10}|")
       print("-----------------------------------------------------------------------------------------------")
       for item in trip:

           status = get_status_text(item)

           print(
            f"{item['Name']:<35} | "
            f"{item['Quantity']:<10} | "
            f"{item['Category']:<30} | "
            f"{status:<10}|"
            )
    print("-----------------------------------------------------------------------------------------------")

               
def show_unpacked_items(trip):

    if trip == "No Trips defined!" or trip == "Trip is not defined! / Check your spelling!":
        print(trip)
        return

    if len(trip) == 0:
        print("Packing list is empty.")

    else:

        unpacked_found = False

        for item in trip:

            if item["Packing Status"] == False:
                unpacked_found = True

        if unpacked_found == False:
            print("All items are packed.")
            return

        print("-----------------------------------------------------------------------------------------------")
        print(f"{'Name':<35} | {'Quantity':<10} | {'Category':<30} | {'Status':<10}|")
        print("-----------------------------------------------------------------------------------------------")

        for item in trip:

            if item["Packing Status"] == False:

                status = get_status_text(item)

                print(
                    f"{item['Name']:<35} | "
                    f"{item['Quantity']:<10} | "
                    f"{item['Category']:<30} | "
                    f"{status:<10}|"
                )

        print("-----------------------------------------------------------------------------------------------")

def search_item(trip):
    if trip == "No Trips defined!" or trip == "Trip is not defined! / Check your spelling!":
        print(trip)
        return

    if len(trip) == 0:
        print("Packing list is empty.")
        return

    search_name = input("Enter item name: ").lower().strip()
    if search_name == "":
        print("Error: Please enter an item name.")
        return

    found = False

    for item in trip:
        item_name = item["Name"].lower().strip()

        if search_name in item_name:
            
            if found == False:
                print("-----------------------------------------------------------------------------------------------")
                print(f"{'Name':<35} | {'Quantity':<10} | {'Category':<30} | {'Status':<10}|")
                print("-----------------------------------------------------------------------------------------------")
                found = True

            status = get_status_text(item)

            print(
                f"{item['Name']:<35} | "
                f"{item['Quantity']:<10} | "
                f"{item['Category']:<30} | "
                f"{status:<10}|"
            )

    if found == True:
        print("-----------------------------------------------------------------------------------------------")
    else:
        print("No Item found.")

    


# User_story_7
def Mark_Item_As_Packed(trip):
    packing_list = trip
    item_name = input("Which item do you want to mark as packed? ")
    found = False

    for item in packing_list:
        if item["Name"].lower().strip() == item_name.lower().strip():
            found = True
            if item["Packing Status"] == False:
                item["Packing Status"] = True
                print(item["Name"], "has been marked as packed.")
            else:
                print(item["Name"], "is already packed.")
            break

    if found == False:
        print("Error: Item does not exist.")

# User_story_8
def Mark_Item_As_Unpacked(trip):
    packing_list = trip
    item_name = input("Which item do you want to mark as unpacked? ")
    found = False

    for item in packing_list:
        if item["Name"].lower().strip() == item_name.lower().strip():
            found = True
            if item["Packing Status"] == True:
                item["Packing Status"] = False
                print(item["Name"], "has been marked as unpacked.")
            else:
                print(item["Name"], "is already unpacked.")

            break

    if found == False:
        print("Error: Item does not exist.")

#User_story_9
def Show_Packing_Progress(trip):
    packing_list = trip

    if len(packing_list) == 0:
        print("Error: Packing list is empty.")
        return

    total_items = len(packing_list)
    packed_items = 0

    for item in packing_list:
        if item["Packing Status"] == True:
            packed_items = packed_items + 1

    percentage = packed_items / total_items * 100
    percentage = round(percentage)

<<<<<<< HEAD
    if packed_items == total_items:
        color = "\033[92m"
    else:
        color = "\033[91m"

    print(f"{color}{packed_items} of {total_items} items packed - {percentage}%\033[0m")

=======
    print(f"\033[92m{packed_items} of {total_items} items packed - {percentage}%\033[0m")
>>>>>>> d7472936666318961dab598755cdda231c92c374
 
def add_item(trip):
    new_item = input("What new item would you like to add? ")
    while True:
        try:
            new_item_amount = int(input("How much/many would you like to add? "))
            if new_item_amount <= 0:
                print("Please enter a Number bigger than 0. ")
            else:
                break
        except ValueError:      #Acceptance Criteria: Duration must be a positive number ("seven" instead of 7 prevented)
            print("Please enter a valid number. ")
    new_item_category = input("What is the items Category? ")        
    if new_item.strip() == "":
        print("No item definded/no amount specified")
    elif new_item_amount <= 0:
        print("Quantity cannot be 0 or lower")
    
    else:
        if new_item_category.strip() == "":
            new_item_category = "Undefined"
            return new_item_category
        trip.append({"Name" : new_item, "Quantity" : new_item_amount, "Category" : new_item_category, "Packing Status" : False})
        return show_items(trip)
       
       
def edit_item(trip):
    packing_list = trip
    item_choice = input("Name Item to edit: ")    
    for items in packing_list:
        if items["Name"].lower().strip() == item_choice.lower().strip():
            while True:
                    try:
                        updated_quantity = int(input("What is the new Amount/Quantity "))
                        if updated_ <= 0:
                            print("Please enter a Number bigger than 0. ")
                        else:
                            break
                    except ValueError:      #Acceptance Criteria: Duration must be a positive number ("seven" instead of 7 prevented)
                        print("Please enter a valid number. ")
            if updated_quantity <= 0:
                print("Quantity cannot be 0 or lower")
            else:
                items["Quantity"] = updated_quantity
            updated_category = input("What is the Item's new Category? ")
            if updated_category.strip() == "":
                pass
            else:
                items["Category"] = updated_category
            return show_items(packing_list)
        
    print("Item is not in the packing List")

def delete_item(trip):
    packing_list = trip
    item_choice = input("Choose Item to delete: ")    
    for items in packing_list:
        if items["Name"].lower().strip() == item_choice.lower().strip():
            packing_list.remove(items)
            return show_items(packing_list)
        
    print("Item is not in the packing List")
            
#User Story 11 - AF
#Saving the list of generated packing lists
def Save_Data():
    with open("list_of_trips.json", "w", encoding="utf-8") as file:
        json.dump(list_of_trips, file)
    print("Your list of trips was saved successfully.")

#User Story 12 - AF
#Loading the saved list of generated packing lists 
def Load_Data():
    try:
        with open("list_of_trips.json", "r", encoding="utf-8") as file:
            loaded_trips = json.load(file)
    except FileNotFoundError:
        print("No saved file found. Please generate a trip.")
        return
    except json.JSONDecodeError:
        print("The save file is empty or damaged and could not be loaded.")
        return
    list_of_trips.clear()
    list_of_trips.extend(loaded_trips)
    print (len(list_of_trips), "trip(s) loaded.")
    if len(list_of_trips) > 0:
        choose_packinglist()
    else:
        print("No Data to save. Please generate Trip.")
        
def selection():
    while True:
        print("===============================================================================================")
        if filled_trip is None:
            print("Current Packing-List: None (please generate a trip first).")
        else:
            print(f"Current Packing-List: {filled_trip["Name"]}")
        print("===============================================================================================")

        print("1   Generate Trip")
        print("2   Choose Packing-List")
        print("3   Show Items")
        print("4   Show unpacked Items")
        print("5   Add Item")
        print("6   Delete Item")
        print("7   Edit Item")
        print("8   Mark Item as packed")
        print("9   Mark Item as unpacked")
        print("10  Show packing progress")
        print("11  Search Item")
        print("12  Save Data")
        print("13  Load Data")
        print("14  Exit")
        

        Choice = input("Choose Function ")
        if Choice == "1":
            Generate_Trip()
        elif Choice == "2":
            if list_of_trips:
                choose_packinglist()
            else:
                print("No Trips defined. Please generate Trip.")
        elif Choice == "3":   
            if list_of_trips:
                show_items(filled_trip["packing_list"])
            else:
                print("No Trips defined. Please generate Trip.")
        elif Choice == "4":
            if list_of_trips:
                show_unpacked_items(filled_trip["packing_list"])
            else:
                print("No Trips defined. Please generate Trip.")
        elif Choice == "5":
            if list_of_trips:    
                add_item(filled_trip["packing_list"])
            else:
                print("No Trips defined. Please generate Trip.")    
        elif Choice == "6":
            if list_of_trips:
                delete_item(filled_trip["packing_list"])    
            else:
                print("No Trips defined. Please generate Trip.")       
        elif Choice == "7":
            if list_of_trips:
                edit_item(filled_trip["packing_list"])
            else:
                print("No Trips defined. Please generate Trip.")    
        elif Choice == "8":
            if list_of_trips:
                Mark_Item_As_Packed(filled_trip["packing_list"])
            else:
                print("No Trips defined. Please generate Trip.")
        elif Choice == "9":
            if list_of_trips:
                Mark_Item_As_Unpacked(filled_trip["packing_list"])
            else:
                print("No Trips defined. Please generate Trip.")    
        elif Choice == "10":
            if list_of_trips:
                Show_Packing_Progress(filled_trip["packing_list"])
            else:
                print("No Trips defined. Please generate Trip.")    
        elif Choice == "11": 
            if list_of_trips:
                search_item(filled_trip["packing_list"])
            else:
                print("No Trips defined. Please generate Trip.")
        elif Choice == "12":
            if list_of_trips:
                Save_Data()
            else:
                print("No Data to save. Please generate Trip.")
        elif Choice == "13":
            Load_Data()
        elif Choice == "14":
            break
        else:
            print("Function not definded!")


#Function_1 = selection() #Function 1 = Aktueller Trip, könnten wir umbennennen (Zugriffspunkt für alle Funktionen)
#function only runs if started in this file

selection()
