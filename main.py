import os

def setup_folders():
    """Ensure the project structure is correct"""
    folders = ['data', 'models', 'src']
    for folder in folders:
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"Created folder: {folder}")

def main_menu():
    setup_folders()
    while True:
        print("\n--- 🎙️ TALKIE MASTER CONTROL ---")
        print("1. Collect Data (Teach new signs)")
        print("2. Train AI (Update the brain)")
        print("3. Launch Talkie (Start interpreting)")
        print("4. Exit")
        
        choice = input("\nWhat would you like to do? (1-4): ")

        if choice == '1':
            os.system('python src/collect_data.py')
        elif choice == '2':
            os.system('python src/train_model.py')
        elif choice == '3':
            os.system('python src/talkie_main.py')
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main_menu()
