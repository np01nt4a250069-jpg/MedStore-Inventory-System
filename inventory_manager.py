

def read_inventory():
    """Reads Inventory.txt and returns a list of medicine dictionaries."""
    inventory = []
    try:
        with open("Inventory.txt", "r") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                data = line.split(", ")
                if len(data) == 6:
                    medicine = {
                        "name": data[0],
                        "brand": data[1],
                        "stock": int(data[2]),
                        "price_tab": int(data[3]),
                        "price_strip": int(data[4]),
                        "per_strip": int(data[5])
                    }
                    inventory.append(medicine)
    except FileNotFoundError:
        print("Inventory.txt not found. Creating default inventory...")
        default_data = [
            ["Paracetamol 500mg", "Lomus", 1170, 2, 20, 10],
            ["Cetirizine 10mg", "Quest", 133, 1, 12, 10],
            ["Amoxicillin 500mg", "Nepal Remedies", 500, 5, 45, 10],
            ["Pantoprazole 40mg", "Deurali-Janta", 600, 3, 30, 10],
            ["ORS Sachet", "Time Pharma", 897, 10, 100, 1],
            ["Ibuprofen 400mg", "Cipla", 950, 2, 18, 9],
            ["Azithromycin 500mg", "Sun Pharma", 300, 8, 72, 9],
            ["Metformin 500mg", "Lupin", 280, 3, 30, 12],
            ["Amlodipine 5mg", "Micro Labs", 650, 2, 20, 10],
            ["Diclofenac 50mg", "Intas", 500, 1, 10, 10],
            ["Rabeprazole 20mg", "Alkem", 400, 4, 36, 9],
            ["Vitamin C 500mg", "Himalaya", 800, 1, 10, 10],
            ["Calcium Tablets", "Abbott", 550, 2, 18, 9],
            ["Cough Syrup", "Dabur", 2088, 15, 150, 1],
            ["Insulin Injection", "Novo Nordisk", 200, 50, 450, 1]
        ]
        for d in default_data:
            medicine = {
                "name": d[0],
                "brand": d[1],
                "stock": d[2],
                "price_tab": d[3],
                "price_strip": d[4],
                "per_strip": d[5]
            }
            inventory.append(medicine)
        write_inventory(inventory)
    return inventory

def write_inventory(inventory):
    """Writes the current inventory list back to Inventory.txt."""
    with open("Inventory.txt", "w") as file:
        for item in inventory:
            line = f"{item['name']}, {item['brand']}, {item['stock']}, {item['price_tab']}, {item['price_strip']}, {item['per_strip']}\n"
            file.write(line)
