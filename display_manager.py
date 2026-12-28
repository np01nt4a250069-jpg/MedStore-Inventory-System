
def display_inventory(inventory):
    """Prints all medicines with a serial number (1‑based)."""
    if not inventory:
        print("\nNo medicines found in inventory.")
        return

    print("\n" + "=" * 150)
    print("\t\t\t\tMEDSTORE INVENTORY LIST")
    print("=" * 150)
    print(f"{'No.':<4} {'Medicine Name':<28} {'Brand':<18} {'Stock (tabs)':<15} {'Stock (strips)':<14} {'Price/Tab':<12} {'Price/Strip':<15} {'Tabs/Strip':<12}")
    print("-" * 150)

    for idx, item in enumerate(inventory, start=1):
        stock_tablet = item["stock"]
        stock_strip = stock_tablet // item["per_strip"]
        print(f"{idx:<4} {item['name']:<28} {item['brand']:<18} {stock_tablet:<15} {stock_strip:<14} {item['price_tab']:<12} {item['price_strip']:<15} {item['per_strip']:<12}")

    print("\n")
