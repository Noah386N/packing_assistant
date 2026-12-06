# 🧳 Packing Assistant – Travel Packing Planner (Console)

Programming Foundations | FHNW | BSc BIT | Group H

Project by Martin Merzaie, Balthasar Weber, Aleksandar Filipovic and Noah Kleiner

---

## 📝 Analysis

### Problem

Before a trip, people have to remember many things: what to bring, how many pieces of each item they need, and what is already in the suitcase. How much is needed depends on the type of trip (a beach holiday needs different things than a ski trip) and on its length (one wallet is enough for any trip, but socks and underpants scale with the number of days). Doing this in your head or on loose notes leads to forgotten items, wrong quantities and no overview of the packing progress.

### Scenario

A traveler plans a beach or ski trip. They start the application, create a trip by choosing the trip type, entering the number of days and giving the trip a name. The application fills in a suitable packing list automatically, including the right quantity for every item. The traveler then adjusts the list (add, edit, delete items), searches it, marks items as packed while packing, and checks the packing progress. Before closing the program, the traveler saves all trips to a file and can load them again the next time.

### 👤 User Roles

| Role | Description |
|---|---|
| Traveler | Prepares a trip, manages packing lists, tracks the packing progress and saves/loads trips. |

The application has only this one role. Where a story says "user", it means the traveler.

### Definitions

- **Item:** A dictionary with the key-value pairs *name*, *quantity*, *category* and *packing status*. The default packing status is **unpacked** (`False`). Predefined items additionally contain a hidden `Per Day` rate that is used to calculate the quantity (see "How quantities are calculated").
- **Packing list:** A list of items.
- **Item selection:** An item is selected by its **name**. Upper/lower case and surrounding spaces are ignored. The search additionally finds partial names. Item names may appear more than once in a list (duplicates are not prevented); in that case the first matching item is used.
- **Trip:** A dictionary with a unique *name*, a *location* (Beach or Skiing), a *duration* in days and its own packing list. The packing list is preconfigured per location. The duration changes the quantity of the items. Several trips can exist at the same time, and exactly one of them is the *current trip* on which all item functions operate.

### Rules for input validation

These rules apply across all user stories:

- Trip duration: a whole number greater than 0 (unit: days).
- Item quantity: a whole number greater than 0 (when adding or editing).
- Empty item names, empty trip types and empty trip names are rejected.
- Trip names are unique (upper/lower case and surrounding spaces ignored).
- Only the predefined trip types **Beach** and **Skiing** are supported.

---

## 📖 User Stories

The stories below are the finalized version of the stories we wrote before implementation. After the lecturer's feedback, we clarified the definition of an item, the item selection, the default packing status, the validation rules, the trip functionality (story 10) and the saved data (story 11). Messages in `code format` are the exact texts shown by the program.

### Balthasar Weber

**US-01: Add an item**
As a traveler, I want to add an item to my packing list, so that I remember what I need to bring.

Acceptance criteria
- The traveler enters a name, a quantity and a category for the new item, and the item is added to the packing list of the current trip.
- The new item has the packing status unpacked.
- An empty item name is rejected with `No item definded/no amount specified`, and nothing is added.
- A quantity that is 0, negative or not a whole number is rejected (`Please enter a Number bigger than 0.` or `Please enter a valid number.`) and the traveler is asked again.
- An empty category is replaced by `Undefined`.
- After a successful add, the updated packing list is displayed, including the new item.
- Example: adding "Sunglasses" with quantity 2 and category "Essential" shows a list that contains `Sunglasses | 2 | Essential | unpacked`.

**US-02: Edit an item**
As a traveler, I want to edit an item, so that I can correct information.

Acceptance criteria
- The traveler selects an existing item by name and can change its quantity and its category. The new values replace the old ones in the current trip.
- The new quantity must be a whole number greater than 0, otherwise the traveler is asked again.
- An empty category input keeps the old category.
- If the item does not exist, `Item is not in the packing List` is displayed and nothing changes.
- After a successful edit, the updated packing list is displayed.
- Example: changing the quantity of "Socks" from 14 to 4 shows `Socks | 4 | ...` in the list.

**US-03: Remove an item**
As a traveler, I want to remove an item, so that I can delete things I no longer need.

Acceptance criteria
- The traveler selects an existing item by name and it is removed from the packing list of the current trip.
- All other items stay unchanged.
- If the item does not exist, `Item is not in the packing List` is displayed and nothing changes.
- After a successful removal, the updated packing list is displayed.
- Example: removing "Wallet" shows a list without "Wallet" and with all other items still present.

### Noah Kleiner

**US-04: Show all items**
As a traveler, I want to see all items, so that I know what is on my packing list.

Acceptance criteria
- Every item of the current trip is displayed in a table with its name, quantity, category and packing status (`packed` or `unpacked`).
- All four fields are always displayed, for predefined items and for items the traveler added.
- If the list is empty, `Packing list is empty.` is displayed.
- Example: a new 3-day beach trip shows 8 rows, each with status `unpacked`.

**US-05: Show unpacked items**
As a traveler, I want to see only unpacked items, so that I know what I still need to pack.

Acceptance criteria
- On request, only items with the status unpacked are displayed (in the same table format as in US-04).
- Packed items are not shown.
- If all items are packed, `All items are packed.` is displayed. If the list is empty, `Packing list is empty.` is displayed.
- Displaying the unpacked items does not change the packing list.
- Example: with "Wallet" marked as packed, the displayed list contains all items except "Wallet".

**US-06: Search for an item**
As a traveler, I want to search for an item, so that I can quickly find it.

Acceptance criteria
- The traveler enters a name or part of a name. All items whose name contains the input are displayed.
- Upper/lower case and surrounding spaces are ignored.
- If no item matches, `No Item found.` is displayed.
- An empty search input is rejected with `Error: Please enter an item name.`
- Example: the input " SHIRT " finds "T-Shirt".

### Martin Merzaie

**US-07: Mark an item as packed**
As a traveler, I want to mark an item as packed, so that I know it is already in my luggage.

Acceptance criteria
- The traveler selects an existing item by name, and its status changes from unpacked to packed.
- A confirmation is displayed, e.g. `Wallet has been marked as packed.`
- If the item is already packed, `Wallet is already packed.` is displayed and nothing changes.
- If the item does not exist, `Error: Item does not exist.` is displayed.
- All other items stay unchanged.

**US-08: Mark an item as unpacked**
As a traveler, I want to mark an item as unpacked, so that I can correct the packing status.

Acceptance criteria
- The traveler selects an existing item by name, and its status changes from packed to unpacked.
- A confirmation is displayed, e.g. `Wallet has been marked as unpacked.`
- If the item is already unpacked, `Wallet is already unpacked.` is displayed and nothing changes.
- If the item does not exist, `Error: Item does not exist.` is displayed.
- All other items stay unchanged.

**US-09: Show packing progress**
As a traveler, I want to see my packing progress, so that I know how much I have already packed.

Acceptance criteria
- The program counts all items of the current trip and all items with the status packed, and calculates the percentage (packed / total × 100, rounded to a whole number).
- The result is displayed in the format `<packed> of <total> items packed - <percentage>%`.
- The text is red as long as items are unpacked and green when all items are packed.
- If the list is empty, `Error: Packing list is empty.` is displayed.

| Total items | Packed items | Output | Colour |
|---|---|---|---|
| 8 | 0 | `0 of 8 items packed - 0%` | red |
| 8 | 4 | `4 of 8 items packed - 50%` | red |
| 8 | 6 | `6 of 8 items packed - 75%` | red |
| 8 | 8 | `8 of 8 items packed - 100%` | green |
| 0 | 0 | `Error: Packing list is empty.` | default |

(The empty list can only occur after the traveler has deleted all items.)

### Aleksandar Filipovic

**US-10: Create and choose a trip**
As a traveler, I want to choose a trip with different locations and durations, so that I can create a packing list for my journey.

Acceptance criteria
- The traveler creates a trip by entering a destination (Beach or Skiing), a duration in days and a name for the trip.
- The destination is not case-sensitive. An empty destination is rejected with `No Trip was entered!`. A destination that is not predefined (e.g. "Paris") is rejected with `No Predefined Trip exists! / Check your spelling!`.
- The duration must be a whole number greater than 0. Input like `0`, `-3` or `seven` is rejected with `Please enter a valid number.` and the traveler is asked again.
- The trip name must not be empty (`No name was entered. Please name your trip.`) and must be unique (`The chosen name is already taken. Please choose a different name`).
- The packing list is filled in automatically and the quantity of every item is calculated from the duration (see "How quantities are calculated").
- Example: a 7-day beach trip contains Wallet 1, Charger 1, Underpants 11, Socks 14, Swimming-Trunks 7, T-Shirt 7, Shorts 4 and Flipflops 1.
- Several trips can exist at the same time. Changes to one trip (e.g. marking an item as packed) do not affect any other trip.
- The traveler can choose which trip is the current trip. The names of all trips are listed, and an unknown name is rejected with `Trip is not defined! / Check your spelling!` until a valid name is entered. The name of the current trip is shown above the menu.
- If no trip exists, the functions that need a trip show `No Trips defined. Please generate Trip.`

**US-11: Save data**
As a traveler, I want to save my packing lists, so that my data is not lost.

Acceptance criteria
- All trips are saved to the file `list_of_trips.json`.
- For every trip, the name, location, duration and all items are saved. For every item, the name, quantity, category and packing status are saved.
- Saving again overwrites the file with the current state of all trips, so changes made since the last save (e.g. new packing statuses) are included.
- After saving, `Your list of trips was saved successfully.` is displayed.
- If no trip exists, `No Data to save. Please generate Trip.` is displayed and no file is written.

**US-12: Load data**
As a traveler, I want to load my packing lists, so that I can continue where I stopped.

Acceptance criteria
- The program reads the trips from `list_of_trips.json`. The trips currently in memory are replaced by the loaded trips.
- All saved items and their packing statuses are restored exactly as they were saved (e.g. a packed "Wallet" is still packed).
- After loading, the number of loaded trips is displayed (e.g. `2 trip(s) loaded.`) and the traveler chooses which trip becomes the current trip.
- If the file does not exist, `No saved file found. Please generate a trip.` is displayed and the current trips stay unchanged.
- If the file is empty or damaged, `The save file is empty or damaged and could not be loaded.` is displayed and the current trips stay unchanged.

### Use cases

1. Create a trip (type, duration, name)
2. Choose the current trip
3. Show, search, add, edit and delete items
4. Mark items as packed or unpacked
5. Show the packing progress
6. Save and load all trips

---

## ✅ Project Requirements

The application fulfills the three mandatory criteria.

### 1. Interactive App (Console Input)

The application is controlled via the console. The main menu is implemented in `selection()` with a `while` loop and `if/elif` branches. After every action the menu is shown again, together with the name of the current trip.

| Option | Function | Story |
|---|---|---|
| 1 | Generate Trip | US-10 |
| 2 | Choose Packing-List | US-10 |
| 3 | Show Items | US-04 |
| 4 | Show unpacked Items | US-05 |
| 5 | Add Item | US-01 |
| 6 | Delete Item | US-03 |
| 7 | Edit Item | US-02 |
| 8 | Mark Item as packed | US-07 |
| 9 | Mark Item as unpacked | US-08 |
| 10 | Show packing progress | US-09 |
| 11 | Search Item | US-06 |
| 12 | Save Data | US-11 |
| 13 | Load Data | US-12 |
| 14 | Exit | – |

```python
Choice = input("Choose Function ")
if Choice == "1":
    Generate_Trip()
elif Choice == "2":
    if list_of_trips:
        choose_packinglist()
    else:
        print("No Trips defined. Please generate Trip.")
...
else:
    print("Function not definded!")
```

The menu input is compared as text, so letters or unknown numbers never crash the program.

### 2. Data Validation

All inputs are checked, and the traveler is asked again or returned to the menu with a message.

**Trip duration** (whole number above 0):

```python
while True:
    try:
        duration = int(input("How many days is your Trip? "))
        if duration <= 0:
            print("Please enter a valid number. ")
        else:
            break
    except ValueError:
        print("Please enter a valid number. ")
```

**Trip type** (not empty, only predefined types):

```python
if location.strip() == (""):
    print("No Trip was entered!")
    return None
if location.lower().strip() == "beach":
    chosen_trip = Beach_Trip
elif location.lower().strip() == "skiing":
    chosen_trip = Skiing_Trip
else:
    print("No Predefined Trip exists! / Check your spelling!")
    return None
```

**Trip name** (not empty, unique, case-insensitive):

```python
for trip in list_of_trips:
    if name.lower().strip() == trip["Name"].lower().strip():
        name_taken = True
```

**Choosing a trip** (repeats until the name exists, so the current trip can never be undefined):

```python
while True:
    packinglist_choice = input("Which trips packing-list would you like to select? ")
    for trips in list_of_trips:
        if trips["Name"].lower().strip() == packinglist_choice.lower().strip():
            filled_trip = trips
            return filled_trip
    print("Trip is not defined! / Check your spelling!")
```

**Items:** quantities are checked with the same `try/except` pattern as the duration. Item names are compared with `.lower().strip()`. The status is checked before it is changed (an already packed item is not packed again), and the progress function checks for an empty list, which prevents a division by zero.

### 3. File Processing

All trips are stored in the JSON file `list_of_trips.json`.

**Output (save):** the file is created or overwritten with all trips.

```python
def Save_Data():
    with open("list_of_trips.json", "w", encoding="utf-8") as file:
        json.dump(list_of_trips, file)
    print("Your list of trips was saved successfully.")
```

**Input (load):** the file is read and replaces the trips in memory. A missing or damaged file is handled with exceptions.

```python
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
```

Example of the saved data (shortened). `False` becomes `false` in the file and is restored as `False` when loading:

```json
[{"Name": "Summer", "Location": "Beach", "Duration": 5,
  "packing_list": [{"Name": "Wallet", "Quantity": 1, "Per Day": null,
                    "Category": "Essential", "Packing Status": false}]}]
```

---

## ⚙️ Implementation

### Technology

- Python **3.12 or later** (the menu uses an f-string with nested quotes, which older versions do not support)
- Development environment: Visual Studio Code, Git and GitHub
- Console application, no external libraries

### 📂 Repository Structure

```
packing_assistant/
├── Functions.py        # main menu, application logic, all user stories
├── General_Data.py     # predefined items, packing lists and trip templates
├── .gitignore          # files that Git ignores
└── README.md           # project documentation
```

`list_of_trips.json` is created in the folder from which the program is started the first time the traveler saves. It is listed in `.gitignore`, so every team member has their own save file.

### How to Run

1. Clone or download the repository.
2. Open the project folder in Visual Studio Code.
3. Open the integrated terminal in this folder.
4. Run `python Functions.py`.
5. Create a trip (option 1) or load saved trips (option 13), then use the menu.

### How quantities are calculated

Every predefined item in `General_Data.py` has a `Per Day` rate:

| Per Day | Meaning | Example (7 days) |
|---|---|---|
| `None` | the same amount for every trip: 1 piece | Wallet: 1 |
| `1` | one piece per day | T-Shirt: 7 |
| `2` | two pieces per day | Socks: 14 |
| `0.5` | one piece every two days, rounded up | Shorts: 4 (3.5 → 4) |
| `1.5` | one and a half pieces per day, rounded up | Underpants: 11 (10.5 → 11) |

```python
def calculate_quantity(item, duration):
    if item["Per Day"] is None:
        return 1
    else:
        return math.ceil(item["Per Day"] * duration)
```

`fill_packing_list()` first creates a deep copy of the trip template and then sets the quantity of every item in the copy. The templates in `General_Data.py` are therefore never changed, and trips cannot influence each other.

### Data Structures

| Data structure | Purpose |
|---|---|
| Dictionary | An item (name, quantity, category, status, rate) and a trip (name, location, duration, packing list). |
| List | A packing list (items) and the collection of all trips (`list_of_trips`). |
| String | Item names, trip names, categories. |
| Integer / Float | Quantities and durations are integers; the `Per Day` rate can be a float (e.g. 1.5). |
| Boolean | Packing status of an item (`True` = packed, `False` = unpacked). |

### Libraries Used

- `math`: `math.ceil()` rounds the calculated quantities up.
- `copy`: `deepcopy()` creates independent copies of the trip templates, so no item is shared between trips.
- `json`: `json.dump()` and `json.load()` save and load the trips.

All libraries belong to the Python standard library, so no installation is needed.

### Known Limitations

- Only the two trip types **Beach** and **Skiing** exist.
- The save file name is fixed (`list_of_trips.json`). Saving overwrites it with the current trips, and loading replaces the trips that are currently in memory. Unsaved trips are lost when loading.
- Trips cannot be renamed or deleted, and the duration of a trip cannot be changed afterwards.
- Items that the traveler adds have no `Per Day` rate, so their quantity does not depend on the duration.
- Item names are not checked for duplicates when adding an item. Functions that select an item by name use the first match.
- The coloured progress output uses ANSI codes. It works in the Visual Studio Code terminal, but some older terminals may show odd characters instead of colours.

---

## 👥 Team & Contributions

| Name | User stories | Contribution |
|---|---|---|
| Balthasar Weber | US-01 – US-03 | Item management: adding, editing and deleting items |
| Noah Kleiner | US-04 – US-06 | Showing all items, showing unpacked items, searching |
| Martin Merzaie | US-07 – US-09 | Packing status (packed/unpacked) and packing progress |
| Aleksandar Filipovic | US-10 – US-12 | Trip creation and selection, quantity calculation, saving and loading |

We worked together with Git and GitHub: each person developed their stories on their own branch, and the branches were merged into `main` through pull requests.