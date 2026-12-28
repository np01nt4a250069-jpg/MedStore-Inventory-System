

from datetime import datetime
from inventory_manager import write_inventory

def sell_medicine(inventory):
    """Sell medicine by entering medicine number (no list shown)."""
    cart = []
    grand_total = 0.0

    print("\n--- Sell Medicine ---")
    print("(Use Option 1 to see medicine numbers)")

    while True:
        choice = input("\nEnter medicine number to sell (or 'done' to finish): ").strip()
        if choice.lower() == 'done':
            break

        try:
            med_index = int(choice) - 1
            if med_index < 0 or med_index >= len(inventory):
                print("Invalid medicine number. Please try again.")
                continue
            found_item = inventory[med_index]
        except ValueError:
            print("Please enter a valid number or 'done'.")
            continue

        print(f"\nMedicine: {found_item['name']} ({found_item['brand']})")
        print(f"Available stock: {found_item['stock']} tablets")
        print("1. Tablet")
        print("2. Strip")
        unit_choice = input("Select unit type (1 or 2): ").strip()
        if unit_choice not in ("1", "2"):
            print("Invalid choice. Please select 1 or 2.")
            continue

        try:
            if unit_choice == "1":   # Tablet sale
                qty = int(input("Enter quantity (tablets): "))
                if qty <= 0 or qty > found_item["stock"]:
                    print(f"Invalid quantity. Must be between 1 and {found_item['stock']}.")
                    continue
                total = qty * found_item["price_tab"]
                discount = 0
                found_item["stock"] -= qty
                unit_type = "tablet"
            else:   # Strip sale
                qty = int(input("Enter number of strips: "))
                tablets_needed = qty * found_item["per_strip"]
                if qty <= 0 or tablets_needed > found_item["stock"]:
                    max_strips = found_item["stock"] // found_item["per_strip"]
                    print(f"Invalid quantity. Maximum strips available: {max_strips}")
                    continue
                total = qty * found_item["price_strip"]
                if qty >= 2:
                    discount = total * 0.05
                    total -= discount
                else:
                    discount = 0
                found_item["stock"] -= tablets_needed
                unit_type = "strip"

            cart.append({
                "name": found_item["name"],
                "brand": found_item["brand"],
                "unit": unit_type,
                "qty": qty,
                "discount": discount,
                "total": total
            })
            grand_total += total
            print(f"Added {qty} {unit_type}(s) of {found_item['name']}. Subtotal after discount: Rs. {total:.2f}")

        except ValueError:
            print("Invalid numeric input. Please enter whole numbers.")
            continue

    if not cart:
        print("No items sold. Invoice not generated.")
        return

    customer = input("\nEnter customer name: ").strip()
    if customer == "":
        customer = "Unknown Customer"

    # Console invoice
    print("\n" + "=" * 50)
    print("                SALE INVOICE")
    print("=" * 50)
    print(f"Customer: {customer}")
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 40)
    for item in cart:
        print(f"{item['name']} ({item['brand']})")
        print(f"  Unit: {item['unit']} | Quantity: {item['qty']}")
        if item['discount'] > 0:
            print(f"  Discount: Rs. {item['discount']:.2f}")
        print(f"  Amount: Rs. {item['total']:.2f}")
        print("-" * 25)
    print(f"GRAND TOTAL: Rs. {grand_total:.2f}")
    print("=" * 50)

    # Save invoice file
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{customer}_{timestamp}.txt"
    with open(filename, "w") as f:
        f.write("====== SALE INVOICE ======\n")
        f.write(f"Customer: {customer}\n")
        f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("-" * 40 + "\n")
        for item in cart:
            f.write(f"{item['name']} ({item['brand']})\n")
            f.write(f"  Unit: {item['unit']} | Quantity: {item['qty']}\n")
            if item['discount'] > 0:
                f.write(f"  Discount: Rs. {item['discount']:.2f}\n")
            f.write(f"  Amount: Rs. {item['total']:.2f}\n")
            f.write("-" * 25 + "\n")
        f.write(f"GRAND TOTAL: Rs. {grand_total:.2f}\n")
    print(f"\nSale complete! Invoice saved as: {filename}")

    write_inventory(inventory)


def restock_medicine(inventory):
    """Restock medicine by entering medicine number (no list shown)."""
    cart = []
    grand_total = 0.0

    print("\n--- Restock Medicine ---")
    print("(Use Option 1 to see medicine numbers)")

    while True:
        choice = input("\nEnter medicine number to restock (or 'done' to finish): ").strip()
        if choice.lower() == 'done':
            break

        try:
            med_index = int(choice) - 1
            if med_index < 0 or med_index >= len(inventory):
                print("Invalid medicine number. Try again.")
                continue
            found_item = inventory[med_index]
        except ValueError:
            print("Please enter a valid number or 'done'.")
            continue

        print(f"\nRestocking: {found_item['name']} ({found_item['brand']})")
        print("1. Tablet")
        print("2. Strip")
        unit_choice = input("Select unit type (1 or 2): ").strip()
        if unit_choice not in ("1", "2"):
            print("Invalid choice.")
            continue

        try:
            if unit_choice == "1":
                qty = int(input("Enter number of tablets to add: "))
                if qty <= 0:
                    print("Quantity must be positive.")
                    continue
                rate = found_item["price_tab"]
                total = qty * rate
                found_item["stock"] += qty
                unit_type = "tablet"
            else:
                qty = int(input("Enter number of strips to add: "))
                if qty <= 0:
                    print("Quantity must be positive.")
                    continue
                rate = found_item["price_strip"]
                total = qty * rate
                tablets_added = qty * found_item["per_strip"]
                found_item["stock"] += tablets_added
                unit_type = "strip"

            cart.append({
                "name": found_item["name"],
                "brand": found_item["brand"],
                "unit": unit_type,
                "qty": qty,
                "rate": rate,
                "total": total
            })
            grand_total += total
            print(f"Added {qty} {unit_type}(s) of {found_item['name']}. Subtotal: Rs. {total:.2f}")

        except ValueError:
            print("Invalid numeric input.")
            continue

    if not cart:
        print("No restock done. Invoice not generated.")
        return

    supplier = input("\nEnter supplier name: ").strip()
    if supplier == "":
        supplier = "Unknown Supplier"

    # Console restock summary
    print("\n" + "=" * 50)
    print("              RESTOCK INVOICE")
    print("=" * 50)
    print(f"Supplier: {supplier}")
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 40)
    for item in cart:
        print(f"{item['name']} ({item['brand']})")
        print(f"  Unit: {item['unit']} | Quantity: {item['qty']} | Rate: Rs. {item['rate']:.2f}/{item['unit']}")
        print(f"  Total: Rs. {item['total']:.2f}")
        print("-" * 25)
    print(f"GRAND TOTAL: Rs. {grand_total:.2f}")
    print("=" * 50)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"Restock_{supplier}_{timestamp}.txt"
    with open(filename, "w") as f:
        f.write("====== RESTOCK INVOICE ======\n")
        f.write(f"Supplier: {supplier}\n")
        f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("-" * 40 + "\n")
        for item in cart:
            f.write(f"{item['name']} ({item['brand']})\n")
            f.write(f"  Unit: {item['unit']} | Quantity: {item['qty']} | Rate: Rs. {item['rate']:.2f}/{item['unit']}\n")
            f.write(f"  Total: Rs. {item['total']:.2f}\n")
            f.write("-" * 25 + "\n")
        f.write(f"GRAND TOTAL: Rs. {grand_total:.2f}\n")
    print(f"\nRestock complete! Invoice saved as: {filename}")

    write_inventory(inventory)
