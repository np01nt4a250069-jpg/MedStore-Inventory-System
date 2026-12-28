

from inventory_manager import read_inventory
from display_manager import display_inventory
from transaction_manager import sell_medicine, restock_medicine

def main():
    print("\n" + "=" * 60)
    print("      WELCOME TO MEDSTORE WHOLESALE SYSTEM")
    print("=" * 60)

    inventory = read_inventory()

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Display Available Medicines")
        print("2. Sell Medicine")
        print("3. Restock Medicine")
        print("4. Exit System")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            display_inventory(inventory)
        elif choice == "2":
            sell_medicine(inventory)
        elif choice == "3":
            restock_medicine(inventory)
        elif choice == "4":
            print("\nThank you for using MedStore Wholesale System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()
