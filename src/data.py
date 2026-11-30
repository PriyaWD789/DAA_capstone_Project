CAPACITY = 20

LOCATIONS = {
    0: "Depot",
    1: "Sector 14",
    2: "DLF Phase 3",
    3: "Cyber Hub",
    4: "Sohna Road",
    5: "Golf Course Rd",
    6: "MG Road",
}

PARCELS = [
    {"id": "P1", "item": "Medical supplies", "dest": 1, "weight": 4, "priority": 5, "deadline": 10},
    {"id": "P2", "item": "Clothes", "dest": 2, "weight": 3, "priority": 2, "deadline": 14},
    {"id": "P3", "item": "Office equipment", "dest": 3, "weight": 6, "priority": 4, "deadline": 12},
    {"id": "P4", "item": "Grocery box", "dest": 4, "weight": 5, "priority": 3, "deadline": 11},
    {"id": "P5", "item": "Documents", "dest": 5, "weight": 2, "priority": 5, "deadline": 13},
    {"id": "P6", "item": "Electronics", "dest": 6, "weight": 7, "priority": 4, "deadline": 16},
    {"id": "P7", "item": "Stationery", "dest": 3, "weight": 3, "priority": 1, "deadline": 18},
    {"id": "P8", "item": "Furniture parts", "dest": 5, "weight": 8, "priority": 3, "deadline": 17},
]

ROADS = [
    (0, 1, 4), (0, 2, 7), (0, 3, 12), (1, 2, 2), (1, 3, 5), (2, 4, 3),
    (3, 4, 6), (3, 5, 4), (4, 5, 2), (4, 6, 8), (5, 6, 3),
]


if __name__ == "__main__":
    print("ID  Item              Destination      Weight  Priority  Deadline")
    for p in PARCELS:
        print(f"{p['id']:<4}{p['item']:<18}{LOCATIONS[p['dest']]:<17}{p['weight']:<8}{p['priority']:<10}{p['deadline']}")
    print("Total weight:", sum(p["weight"] for p in PARCELS), "kg, van capacity:", CAPACITY, "kg")