import generator
import ui

def start_app():
    ui.display_header()
    
    try:
        # 1. Get Inputs
        length = int(input("Enter password length (e.g. 16): "))
        digits = input("Include numbers? (y/n): ").lower() == 'y'
        special = input("Include symbols? (y/n): ").lower() == 'y'
        
        # 2. Call Logic from generator.py
        pwd, ent = generator.generate_password(length, digits, special)
        
        # 3. Call UI from ui.py
        ui.show_result(pwd, ent)
        
    except ValueError:
        print("❌ Error: Please enter a valid number for length.")

if __name__ == "__main__":
    start_app()