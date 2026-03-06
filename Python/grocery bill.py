# Price list
Prices = {
    "Sugar(1kg)": 40,
    "Biscuit packet(each)": 20,
    "Sprite Drink(1lt)": 40,
    "Instant Chapathi": 70,
    "Almond(1kg)": 600,
    "Dove soap(per piece)": 90,
    "Lays packet(per each)": 20,
    "Peanuts(1kg)": 75,
    "Rice(1kg)": 55,
    "Oreo(each)": 90
}
total_amount = 0
print("Enter quantities for the items:\n")
for item in Prices:
    print(f"{item} (price: Rs. {Prices[item]}):", end=" ")
    qty = int(input())
    item_total = qty * Prices[item]
    total_amount += item_total
    print(f"...... {item} total: Rs. {item_total}\n")
print("======== Bill =========")
print(f"\nGrand Total: Rs. {total_amount}")