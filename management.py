
# Cafe Management System
import datetime

MENU = {
    "Coffee":80,"Tea":40,"Burger":120,"Pizza":250,
    "Sandwich":100,"French Fries":90,"Cold Drink":60
}

def show_menu():
    print("\n===== SANDHYA'S CAFE =====")
    for i,(item,price) in enumerate(MENU.items(),1):
        print(f"{i}. {item:<15} ₹{price}")

def take_order():
    order={}
    while True:
        item=input("\nEnter item (done to finish): ").title()
        if item.lower()=="done":
            break
        if item not in MENU:
            print("Item not available!")
            continue
        try:
            qty=int(input("Quantity: "))
            if qty<=0:
                print("Enter positive quantity.")
                continue
        except ValueError:
            print("Numbers only!")
            continue
        order[item]=order.get(item,0)+qty
    return order

def print_bill(name,order):
    subtotal=0
    print("\n========= BILL =========")
    print("Customer:",name)
    print("Date:",datetime.datetime.now().strftime("%d-%m-%Y %H:%M"))
    print("-"*30)
    for item,qty in order.items():
        amt=MENU[item]*qty
        subtotal+=amt
        print(f"{item:<15} x{qty:<2} ₹{amt}")
    gst=subtotal*0.05
    total=subtotal+gst
    print("-"*30)
    print(f"Subtotal : ₹{subtotal:.2f}")
    print(f"GST (5%) : ₹{gst:.2f}")
    print(f"Total    : ₹{total:.2f}")
    with open("orders.txt","a") as f:
        f.write(f"\n{name} {datetime.datetime.now()}\n")
        for item,qty in order.items():
            f.write(f"{item} x{qty}\n")
        f.write(f"Total: {total:.2f}\n"+"-"*30+"\n")

def main():
    while True:
        show_menu()
        name=input("Customer Name: ")
        order=take_order()
        if order:
            print_bill(name,order)
        else:
            print("No order placed.")
        if input("\nAnother customer? (yes/no): ").lower()!="yes":
            print("Thank you! Visit Again.")
            break

if __name__=="__main__":
    main()
