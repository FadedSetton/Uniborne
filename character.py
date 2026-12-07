import random, json

def create_character():
    """Function to create a new character from the user's selections."""
    
    print("=" * 40)
    print(f"{'CHARACTER CREATION':^24}")
    print("=" * 40)
    name = get_name()
    race = get_race()
    job = get_job()
    background = get_background()
    stats = get_base_stats(job)
    stats = apply_race_bonus(race, stats)
    gold = get_base_gold(background)
    level = 1
    max_hp = 10 * stats["CON"]
    max_mp = 10 * stats["INT"]
    hp = max_hp
    mp = max_mp
    equipment = get_base_equipment(job)
    inventory = get_starting_inventory(job)
    town = get_starting_town()
    
    
    
    character = {
        "name" : name,
        "race" : race,
        "job" : job,
        "background" : background,
        "stats" : stats,
        "gold" : gold,
        "level" : level,
        "max_hp" : max_hp,
        "max_mp" : max_mp,
        "hp" : hp,
        "mp" : mp,
        "equipment" : equipment,
        "inventory" : inventory,
        "town" : town
    }
    return character
    
def get_name():
    """Validates to make sure user entered something for a name and returns it."""
    
    while True:
        name = input("Enter your character's name: ").strip()
        if name != "":
            return name
        else:
            print("Invalid input. Please enter a name.")
            
def get_race():
    """Validates and gets user's selected race."""
    print("\nAVAILABLE RACES")
    print("-" * 40)
    
    print("[1] Human")
    print("[2] Elf")
    print("[3] Dwarf")
    print("[4] Goblin")
    races = ["Human", "Elf", "Dwarf", "Goblin"]    
    
    while True:
        race_choice = input("\nSelect your race: ").strip()
        if race_choice in ["1", "2", "3", "4"]:
            return races[int(race_choice) - 1]
        else:
            print("Selection invalid. Please select a number from list above.")
            
def get_job():
    """Validates and gets user's selected job."""
    print("\nAVAILABLE JOBS")
    print("-" * 40)
    
    print("[1] Warrior - Sword and Shield")
    print("[2] Rogue - Cloak and Daggers")
    print("[3] Wizard - Staff and Grimoire")
    print("[4] Ranger - Bow and Arrows")
    jobs = ["Warrior", "Rogue", "Wizard", "Ranger"]    
    
    while True:
        job_choice = input("\nSelect your job: ").strip()
        if job_choice in ["1", "2", "3", "4"]:
            return jobs[int(job_choice) - 1]
        else:
            print("Selection invalid. Please select a number from list above.")
            
def get_background():
    """Validates and gets user's selected background."""
    print("\nAVAILABLE BACKGROUNDS")
    print("-" * 40)
    
    print("[1] Wanderer - With no place to call home, you found that the world itself was the only real home you needed.")
    print("[2] Mercenary - Life on a battlefield consisting of constant war and bloodshed has tempered your spirit and body.")
    print("[3] Noble - 	Living on the stage of high society has taught you to be as cunning as you are proud.")
    print("[4] Scholar - Your thirst for knowledge led you to abandon most earthly ambitions in pursuit of expanding your mind.")
    print("[5] Slums - 	Being dealt a bad hand in life forced you to learn how to manipulate that hand to obtain a life worth living.")
    print("[6] Commoner - 	You've lived a common life. Nothing particularly good or bad has happened to you, yet the potential you hold is limitless.")
    backgrounds = ["Wanderer", "Mercenary", "Noble", "Scholar", "Slums", "Commoner"]
    
    while True:
        background_choice = input("\nSelect your background: ").strip()
        if background_choice in ["1", "2", "3", "4", "5", "6"]:
            return backgrounds[int(background_choice) - 1]
        else:
            print("Selection invalid. Please select a number from list above.")
            
def get_background_lore(background):
    """Return lore of character's selected background."""
    
    match background:
        case "Scholar":
            return "Your thirst for knowledge led you to abandon most earthly ambitions in pursuit of expanding your mind."
        case "Wanderer":
            return "With no place to call home, you found that the world itself was the only real home you needed."
        case "Noble":
            return "Living on the stage of high society has taught you to be as cunning as you are proud."
        case "Mercenary":
            return "Life on a battlefield consisting of constant war and bloodshed has tempered your spirit and body."
        case "Slums":
            return "Being dealt a bad hand in life forced you to learn how to manipulate that hand to obtain a life worth living."
        case "Commoner":
            return "You've lived a common life. Nothing particularly good or bad has happened to you, yet the potential you hold is limitless."
            
def get_base_stats(job):
    """Returns base stats based on user's selected job"""
    #All stats added equal 60 points.
    
    match job:
        case "Warrior":
            return {
                "STR": 15,
                "DEX": 10,
                "CON": 15,
                "INT": 5,
                "WIS": 5,
                "CHA": 10
            }
        case "Rogue":
            return {
                "STR": 8,
                "DEX": 18,
                "CON": 8,
                "INT": 8,
                "WIS": 6,
                "CHA": 12
            }
        case "Wizard":
            return {
                "STR": 5,
                "DEX": 7,
                "CON": 8,
                "INT": 20,
                "WIS": 15,
                "CHA": 5
            }
        case "Ranger":
            return {
                "STR": 10,
                "DEX": 15,
                "CON": 10,
                "INT": 5,
                "WIS": 15,
                "CHA": 5
            }
            
def apply_race_bonus(race, stats):
    """Applies bonus stat attributes based on user's selected race."""
    #Each race gets a total of plus 6 to stats
    
    match race:
        case "Human":
            stats["STR"] += 1
            stats["DEX"] += 1
            stats["CON"] += 1
            stats["INT"] += 1
            stats["WIS"] += 1
            stats["CHA"] += 1
        case "Elf":
            stats["DEX"] += 3
            stats["WIS"] += 3
        case "Dwarf":
            stats["STR"] += 3
            stats["CON"] += 3
        case "Goblin":
            stats["DEX"] += 3
            stats["INT"] += 1
            stats["CON"] += 2
    return stats

def get_base_gold(background):
    """Applies base amount of gold to user based on selected background."""
    gold = 0
    
    match background:
        case "Wanderer":
            gold = 50
        case "Mercenary":
            gold = 150
        case "Noble":
            gold = 300
        case "Scholar":
            gold = 125
        case "Slums":
            gold = 25
        case "Commoner":
            gold = 75
    return gold

def get_base_equipment(job):
    """Gives user's character their base gear based on selected job"""
    
    match job:
        case "Warrior":
            return {
                "main_hand": "Iron Sword",
                "off_hand": "Wooden Shield",
                "head": "Iron Helmet",
                "chest": "Iron Armor",
                "legs": "Iron Greaves",
                "feet": "Iron Boots"
            }
        case "Rogue":
            return {
                "main_hand": "Iron Dagger",
                "off_hand": "Iron Dagger",
                "head": "Leather Hood",
                "chest": "Leather Armor",
                "legs": "Leather Pants",
                "feet": "Leather Shoes"
            }
        case "Wizard":
            return {
                "main_hand": "Wooden Staff",
                "off_hand": "Novice Grimoire",
                "head": "Novice Wizard Hat",
                "chest": "Novice Robes",
                "legs": "Cloth Pants",
                "feet": "Cloth Shoes"
            }
        case "Ranger":
            return {
                "main_hand": "Wooden Longbow",
                "off_hand": "Basic Quiver",
                "head": "Leather Hood",
                "chest": "Leather Tunic",
                "legs": "Leather Greaves",
                "feet": "Leather Shoes"
            }
            
def get_starting_inventory(job):
    """Give user their starter inventory items, If Ranger a set of arrows is given."""
    
    inventory = {
        "Health Potions" : 5,
        "Mana Potions" : 3,
        "Bread" : 5,
        "Torch" : 1
    }
    
    if job == "Ranger":
        inventory["Iron Arrows"] = 30
    
    return inventory

def get_starting_town():
    """Chooses a random starting town for new character."""
    
    towns = ["Ashburg", "HordeStein", "Windwake"]
    selected_town = random.choice(towns)
    return selected_town

def save_character(character):
    """Saves created character's info to a local file."""
    
    #Converts the dictionary into a JSON string while preserving its structure.
    character_file = json.dumps(character, indent=4)
    
    with open("character.txt", "w") as f:
        f.write(character_file)
        
    print("Character successfully saved.")
    
def load_character():
    """Loads existing character from local file."""
    #Reads the saved string file and converts back into a dictionary for use.
    
    try:
        with open("character.txt","r")as f:
            character_file= f.read()
        character = json.loads(character_file)
        return character
    except FileNotFoundError:
        print("No existing character found.")
        return None
    except json.JSONDecodeError:
        print("Unable to load character, the save file is empty or invalid")
        return None
        
def confirm_new_character():
    """Checks for existing save before letting user create a new character."""
    #Meant to stop overwriting an existing character
    
    try:
        with open("character.txt", "r") as f:
            existing_save = f.read()
    except FileNotFoundError:
        return True
    
    if existing_save.strip() == "":
        return True
    
    print("An existing Character was found.")
    print("Creating a new character will overwrite existing save.")
    
    while True:
        choice = input("Would you like to continue? (Y/N): ").strip().upper()
        if choice == "Y":
            return True
        elif choice == "N":
            return False
        else:
            print("Invalid choice. Please select (Y/N).")
            
# ==================================================
# RESOURCES AND REFERENCES
# ==================================================

# Match/case statements:
# https://www.w3schools.com/python/ref_keyword_case.asp

# Dictionaries and nested dictionaries:
# https://www.w3schools.com/python/python_dictionaries.asp
# https://www.w3schools.com/python/python_dictionaries_nested.asp

# Dungeons & Dragons inspiration for racial stat bonuses,
# specifically for the Goblin race:
# https://dnd5e.wikidot.com/lineage:goblin

# JSON serialization and deserialization:
# https://www.w3schools.com/python/python_json.asp

# File handling for saving and loading character data:
# https://www.w3schools.com/python/python_file_write.asp

# ChatGPT - Assistance with looking for typos, Assisted with
# explaining the similarities of JavaScript's object function
# to Pythons dictionaries so I could create the character's dict.