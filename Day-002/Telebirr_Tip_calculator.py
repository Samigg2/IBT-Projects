bill_total = 1200
people = 4

friends = ["Samuel", "John", "Abel", "Sara"]

def split_bill(total, people, tip_rate=0.10):
    tip = total * tip_rate
    final_total = total + tip
    share = final_total / people
    return share

amount = split_bill(bill_total, people)

print("Restaurant Bill:", bill_total, "ETB")
print("Each person pays:", round(amount, 2), "ETB\n")

for name in friends:
    print(name, "pays", round(amount, 2), "ETB")