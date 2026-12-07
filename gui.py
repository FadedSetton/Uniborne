import tkinter as tk, artwork, character as char

def change_page(option, character_frame, character):
    """Changes window to show selected page based on button press."""
    for widget in character_frame.winfo_children():
        widget.destroy()

    #Match/case for button selection each will bring user to a different page related to their character
    match option:
        case "CHARACTER":
            character_art = artwork.get_character_art(character["job"])
            
            artwork_label = tk.Label(
                character_frame,
                text=character_art,
                font=("Consolas", 10, "bold"),
                bg="black",
                fg="white",
                justify="left"
            )
            artwork_label.pack(expand=True)
            
        case "EQUIPMENT":
            equipment = character["equipment"]
            
            equipment_title = tk.Label(
                character_frame,
                text= "EQUIPMENT",
                font= ("Consolas", 18, "bold"),
                bg="black",
                fg="white",
            )
            equipment_title.pack(pady=15)
            
            divider = tk.Frame(character_frame, bg="grey", height=1)
            divider.pack(fill="x", padx=15, pady=(0, 10))
            
            for slot, item in equipment.items():
                slot_label = tk.Label(
                    character_frame,
                    text=slot.replace("_", " ").upper(),
                    font=("Consolas", 10, "bold"),
                    bg="black",
                    fg="grey"
                )
                slot_label.pack(anchor="w", padx=15, pady=(8, 0))
                
                item_label = tk.Label(
                    character_frame,
                    text=item,
                    font=("Consolas", 12),
                    bg="black",
                    fg="white"
                )
                item_label.pack(anchor="w", padx=15, pady=(0, 10))
        
        case "INVENTORY":
            inventory = character["inventory"]
            
            inventory_title = tk.Label(
                character_frame,
                text= "INVENTORY",
                font= ("Consolas", 18, "bold"),
                bg="black",
                fg="white",
            )
            inventory_title.pack(pady=15)
            divider = tk.Frame(character_frame, bg="grey", height=1)
            divider.pack(fill="x", padx=15, pady=(0, 10))
            
            for item, quantity in inventory.items():
                item_frame = tk.Frame(character_frame, bg="black")
                item_frame.pack(fill="x", padx=15, pady=(0,10))
                
                item_label = tk.Label(
                    item_frame,
                    text=item,
                    font=("Consolas", 12),
                    bg="black",
                    fg="white"
                )
                item_label.pack(side="left")
                
                quantity_label = tk.Label(
                    item_frame,
                    text=f"x{quantity}",
                    font=("Consolas", 12),
                    bg="black",
                    fg="grey"
                )
                quantity_label.pack(side="right")
                
        case "STATS":
            stats = character["stats"]

            stats_title = tk.Label(
                character_frame,
                text="STATS",
                font= ("Consolas", 18, "bold"),
                bg="black",
                fg="white",
            )
            stats_title.pack(pady=15)
            divider = tk.Frame(character_frame, bg="grey", height=1)
            divider.pack(fill="x", padx=15, pady=(0, 10))
            
            for stat, value in stats.items():
                stats_frame = tk.Frame(character_frame,bg="black")
                stats_frame.pack(fill="x", padx=15, pady=18)
                
                stats_label = tk.Label(
                    stats_frame,
                    text=stat,
                    font=("Consolas", 12, "bold"),
                    bg="black",
                    fg="white",
                    width=4,
                    anchor="w"
                )
                stats_label.pack(side="left")
                
                stat_width = (value / 25) * 220
                
                stats_bar = tk.Canvas(
                    stats_frame,
                    width=220,
                    height=14,
                    background="#333333",
                    highlightthickness=0
                )
                stats_bar.create_rectangle(0, 0, stat_width, 14, fill="white", outline="")
                stats_bar.pack(side="left")
                
                value_label = tk.Label(
                    stats_frame,
                    text=value,
                    font=("Consolas", 12),
                    bg="black",
                    fg="white",
                    width=3
                )
                value_label.pack(side="left", padx=10)
        
        case "BACKGROUND":
            background = character["background"]
            
            background_title = tk.Label(
                character_frame,
                text= "BACKGROUND",
                font= ("Consolas", 18, "bold"),
                bg="black",
                fg="white",
            )
            background_title.pack(pady=15)
            divider = tk.Frame(character_frame, bg="grey", height=1)
            divider.pack(fill="x", padx=15, pady=(0, 10))
            
            background_label = tk.Label(
                character_frame,
                text= background.upper(),
                font=("Consolas", 16, "bold"),
                bg="black",
                fg="white"
            )
            background_label.pack(pady=15)
            
            lore = char.get_background_lore(background)
            
            lore_label = tk.Label(
                character_frame,
                text= lore,
                font=("Consolas", 14),
                bg="black",
                fg="white",
                wraplength= 280,
                justify="left"
            )
            lore_label.pack(padx=15, pady=10)

def display_character(character):
    """Displays the user's character in a GUI."""
    
    #sets up base for the gui window.
    window = tk.Tk()
    window.title("UNIBORNE")
    window.geometry("600x825")
    window.configure(bg="black")
    window.resizable(False, False)
    
    #set up label to have the window display title of program
    title = tk.Label(
        window,
        text="UNIBORNE",
        font=("Consolas", 28, "bold"),
        bg="black",
        fg="white"
    )
    title.pack(pady=20)
    
    #Sets up frame for to hold character's name, race, job, level, gold, hp, and mp 
    info_frame = tk.Frame(window, bg="black")
    info_frame.pack(fill="x", padx=20,pady=5)
    
    #Sets up footer frame to display the character's location
    location_frame = tk.Frame(window, bg="black")
    location_frame.pack(side="bottom", padx=20, pady=(0, 15))
    divider = tk.Frame(location_frame, bg="grey", height=1)
    divider.pack(fill="x", padx=15, pady=(0, 10))
    
    location_title = tk.Label(
        location_frame,
        text="CURRENT LOCATION",
        font=("Consolas", 10, "bold"),
        bg="black",
        fg="grey"
    )
    location_title.pack(pady=0)
    
    location_label = tk.Label(
        location_frame,
        text= character["town"],
        font=("Consolas", 16, "bold"),
        bg="black",
        fg="white"
    )
    location_label.pack(pady=0)
    
    #Sets main frame for window meant for character art
    main_frame = tk.Frame(window, bg="black")
    main_frame.pack(fill="both", expand=True, padx=20, pady=10)
    
    #Creates two child frames for the main frame
    character_frame = tk.Frame(main_frame, bg="black", highlightbackground="grey", highlightthickness=1)
    navigation_frame = tk.Frame(main_frame, bg="black", width=200, highlightbackground="grey", highlightthickness=1)
    character_frame.pack(side="left", fill="both", expand=True)
    navigation_frame.pack(side="right", fill="y", padx=(10, 0))
    navigation_frame.pack_propagate(False)
    
    #Adds labels to info_frame listing the character's name, race, job, and level
    name_label = tk.Label(
        info_frame,
        text=character["name"],
        font=("Consolas", 20, "bold"),
        bg="black",
        fg="white",
    )
    name_label.pack(pady=2.5)
    
    class_label = tk.Label(
            info_frame,
            text=f'{character["race"]} / {character["job"]} / LVL {character["level"]:02d}',
            font=("Consolas", 14, "bold"),
            bg="black",
            fg="white",
        )
    class_label.pack(pady=0)
    
    #Hp frame to put number next to hp and not under
    hp_frame = tk.Frame(info_frame, bg="black")
    hp_frame.pack(pady=5)
    
    #Adds a label to show health in a numerical way and a canvas for a health bar.
    hp_label = tk.Label(
        hp_frame,
        text=f'HP: {character["hp"]}/{character["max_hp"]}',
        font=("Consolas", 10, "bold"),
        width=12,
        anchor="w",
        bg="black",
        fg="white"
    )
    hp_label.pack(side="left", padx=5)

    #Canvas to create a health bar, 
    hp_segments = int((character["hp"] / character["max_hp"]) * 24)
    hp_bar = tk.Canvas(
        hp_frame,
        width=244,
        height=20,
        bg="black",
        highlightthickness=1,
        highlightbackground="white"
    )
    for i in range(hp_segments):
        x = 3+(i * 10)
        hp_bar.create_rectangle(x, 3, x+9, 19, fill="red", outline="")
    hp_bar.pack(side="left")
    
    #Mp frame to put number next to mp and not under
    mp_frame = tk.Frame(info_frame, bg="black")
    mp_frame.pack(pady=5)
    
    #Adds a label to show mp in a numerical way and a canvas for a mp bar.
    mp_label = tk.Label(
        mp_frame,
        text=f'MP: {character["mp"]}/{character["max_mp"]}',
        font=("Consolas", 10, "bold"),
        width=12,
        anchor="w",
        bg="black",
        fg="white"
    )
    mp_label.pack(side="left", padx=5)

    #Canvas to create a mp bar, 
    mp_segments = int((character["mp"] / character["max_mp"]) * 24)
    mp_bar = tk.Canvas(
        mp_frame,
        width=244,
        height=20,
        bg="black",
        highlightthickness=1,
        highlightbackground="white"
    )
    for i in range(mp_segments):
        x = 3+(i * 10)
        mp_bar.create_rectangle(x, 3, x+9, 19, fill="blue", outline="")
    mp_bar.pack(side="left")

    #label for gold value
    gold_label = tk.Label(
            info_frame,
            text=f'Gold: {character["gold"]}',
            font=("Consolas", 14, "bold"),
            bg="black",
            fg="yellow",
        )
    gold_label.pack(pady=0)
    
    change_page("CHARACTER", character_frame, character)
    
    navigation_buttons = [
        "CHARACTER",
        "EQUIPMENT",
        "INVENTORY",
        "STATS",
        "BACKGROUND"
    ]
    
    for option in navigation_buttons:
        button = tk.Button(
            navigation_frame,
            text=option,
            font=("Consolas", 14, "bold"),
            bg="black",
            fg="white",
            command=lambda option=option: change_page(option, character_frame, character)
        )    
        button.pack(fill="both", expand=True, padx=10, pady=8)
    
    #maintaining window
    window.mainloop()
    
# ==================================================
# RESOURCES AND REFERENCES
# ==================================================

# Match/case statements:
# https://www.w3schools.com/python/ref_keyword_case.asp

# Dictionaries and nested dictionaries:
# https://www.w3schools.com/python/python_dictionaries.asp
# https://www.w3schools.com/python/python_dictionaries_nested.asp

# Tkinter graphical user interface:
# https://www.w3schools.com/python/python_tkinter.asp

# Tkinter layout and widget positioning:
# https://www.w3schools.com/python/python_tkinter_layout.asp

# Tkinter labels:
# https://www.w3schools.com/python/python_tkinter_label.asp

# Tkinter canvas for HP, MP, and attribute bars:
# https://www.w3schools.com/python/python_tkinter_canvas.asp

# Tkinter navigation buttons:
# https://www.w3schools.com/python/python_tkinter_button.asp

# Lambda functions for navigation button commands:
# https://www.w3schools.com/python/python_lambda.asp

# ChatGPT - Assistance with looking for typos,
# Assisted with explaining Tkinter and it's methods/properites.
# Assisted with explaining how widgets are python's JSX.