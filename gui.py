import tkinter as tk

def display_character(character):
    """Displays the user's character in a GUI."""
    
    #sets up base for the gui window.
    window = tk.Tk()
    window.title("UNIBORNE")
    window.geometry("600x800")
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
    
    #Sets main frame for window
    main_frame = tk.Frame(window, bg="black")
    main_frame.pack(fill="both", expand=True, padx=20, pady=10)
    
    #Creates two child frames for the main frame
    character_frame = tk.Frame(main_frame, bg="black")
    navigation_frame = tk.Frame(main_frame, bg="black")
    character_frame.pack(side="left", fill="both", expand=True)
    navigation_frame.pack(side="right", fill="y", padx=10)
    
    #Adds labels to character_frame listing the character's name, race, job, level, and gold
    name_label = tk.Label(
        character_frame,
        text=character["name"],
        font=("Consolas", 20, "bold"),
        bg="black",
        fg="white",
    )
    name_label.pack(pady=2.5)
    
    class_label = tk.Label(
            character_frame,
            text=f'{character["race"]} | {character["job"]}',
            font=("Consolas", 14, "bold"),
            bg="black",
            fg="white",
        )
    class_label.pack(pady=0)
    
    level_label = tk.Label(
            character_frame,
            text=f'Level: {character["level"]}',
            font=("Consolas", 14, "bold"),
            bg="black",
            fg="white",
        )
    level_label.pack(pady=0)

    gold_label = tk.Label(
            character_frame,
            text=f'Gold: {character["gold"]}',
            font=("Consolas", 14, "bold"),
            bg="black",
            fg="yellow",
        )
    gold_label.pack(pady=0)

    
    
    window.mainloop()
     