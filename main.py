# ==================================================
# Program: Uniborne
# Description: A retro-style interactive character sheet meant to allow a user to track their character using pop up gui. 
# Stylization of very old retro RPG games using Unicode as a base design. 
# Author: Christopher Munoz
# Date: 12/2/2026
# ==================================================
import character, gui 

def display_menu():
    """Displays the start up terminal for the program."""
    
    print("=" * 40)
    print(f"{'UNIBORNE':^20}")
    print("=" * 40)
    print("\n[1] New Character")
    print("[2] Load Existing Character")
    print("[3] Exit\n")
    print("=" * 40)
    
def get_menu_choices():
    """Retrieves and validates the user's menu choice"""
    
    while True:
        choice = input("Enter your selection: ").strip()
        if choice in ["1", "2", "3"]:
            return choice
        else:
            print("Invalid selection. Please try again.\n")
    
    
    
def main():
    """Controls the startup of program and flow of process."""
    while True:
        display_menu()
        menu_choice = get_menu_choices()
        
        match menu_choice:
            case "1":
                if character.confirm_new_character():
                    character_info = character.create_character()
                    character.save_character(character_info)
                    gui.display_character(character_info)
                else:
                    print("Character creation cancelled.")                
            case "2":
                character_info = character.load_character()
                if character_info is not None:
                    gui.display_character(character_info)
            case "3":
                print("Exiting...")
                break
    
if __name__ == "__main__":
    main()
    
# ==================================================
# RESOURCES AND REFERENCES
# ==================================================

# Match/case statements:
# https://www.w3schools.com/python/ref_keyword_case.asp

# Chatgpt: Helped with how to cite my resources for my project,
# and credit artist that was used for inspiration. 