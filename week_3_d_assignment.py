print(f"{'='*3} Car Wash Service Calculator {'='*3}\nEnter service package: basic, deluxe, or premium")
print("Type 'done' when finished selecting services\n")
total=0
while True:
    a=input("Enter service package: ")
    if a=='done':
        break

    if a=='basic':
        price=10.00
    elif a=='deluxe':
        price=17.00
    elif a=='premium':
        price=25.00
    else:
        print("Invalid package. Try again.\n")
        continue
    total += price
    print(f"Price: ${price:.2f}\nCurrent total: ${total}")
subtotal=total
if subtotal>=45.00:
    final_total=subtotal-6.00
    membership=6.00
else:
    final_total=subtotal
    membership=0.00
print(f"\n{'='*3} Service Summary {'='*3}")
print(f"Subtotal: ${subtotal}\nMembership Savings: -${membership}")
print(f"Final Total: ${final_total}\n\nThank you for choosing our service!")