import datetime # used for time and date
from menu import menu  # import to access menu from menu.py

shop_name = "Smart Restaurant"
history_file = "history.txt"  
feedback_file = "feedback.txt"

# save the order in the history.txt
def save_history(order, total_price, payment_method, mode="a"):
    try:
        time_of_order = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        with open(history_file, mode) as f:
            f.write(f"Order Time: {time_of_order}\n")
            for item in order.values():
                f.write(f"{item['name']} (x{item['quantity']}) - ${item['price'] * item['quantity']}\n")
            f.write(f"Total: ${total_price}\n")
            f.write(f"Payment Method: {payment_method}\n")
            f.write("-----\n")
    except Exception as e:
        print(f"Error saving history: {e}")

# view the history save in history.txt
def view_history():
    try:
        with open(history_file, "r") as f:
            data = f.read()
            if data.strip() == "":
                print("No history found.")
            else:
                print("\nOrder History:\n")
                print(data)
    except FileNotFoundError:
        print("No history file found.")
    except Exception as e:
        print(f"Error viewing history: {e}")

# show the order to user what he choose from menu
def list_history_orders():
    try:
        with open(history_file, "r") as f:
            orders = f.read().split("-----\n")

        clean_orders = [o.strip() for o in orders if o.strip() != ""]
        if not clean_orders:
            print("\nNo orders found.")
            return []

        print("\nYour Orders:")
        for i, order in enumerate(clean_orders, start=1):
            print(f"\nOrder {i}:")
            for line in order.splitlines():
                if "Order Time" in line or "Total:" in line or "Payment Method" in line:
                    continue
                print(line)
        return clean_orders
    except FileNotFoundError:
        print("\nNo history file found.")
        return []
    except Exception as e:
        print(f"Error showing orders: {e}")
        return []

# delete the history save in history.txt
def delete_history(order_number):
    try:
        with open(history_file, "r") as f:
            orders = f.read().split("-----\n")

        if order_number <= 0 or order_number > len(orders) - 1:
            print("Invalid order number.")
            return

        del orders[order_number - 1]

        with open(history_file, "w") as f:
            f.write("-----\n".join([o for o in orders if o.strip() != ""]))

        print(f"\nOrder {order_number} deleted successfully!")
        list_history_orders()  # show updated orders
    except FileNotFoundError:
        print("No history to delete.")
    except Exception as e:
        print(f"Error deleting history: {e}")

# update the history save in history.txt
def update_history(order_number):
    try:
        with open(history_file, "r") as f:
            orders = f.read().split("-----\n")

        if order_number <= 0 or order_number > len(orders) - 1:
            print("Invalid order number.")
            return

        print("\nUpdating Order...")
        new_order = take_order()

        if not new_order:
            print("No update done (empty order).")
            return

        new_total = sum(item["price"] * item["quantity"] for item in new_order.values())
        payment_method = choose_payment_method(new_total)

        if not payment_method:
            print("Update cancelled due to payment failure.")
            return

        new_order_text = f"Order Time: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        for item in new_order.values():
            new_order_text += f"{item['name']} (x{item['quantity']}) - ${item['price'] * item['quantity']}\n"
        new_order_text += f"Total: ${new_total}\n"
        new_order_text += f"Payment Method: {payment_method}\n"

        orders[order_number - 1] = new_order_text

        with open(history_file, "w") as f:
            f.write("-----\n".join([o.strip() for o in orders if o.strip() != ""]) + "\n-----\n")

        print("\nOrder Updated Successfully!")
        list_history_orders()  # show updated orders

    except FileNotFoundError:
        print("No history to update.")
    except Exception as e:
        print(f"Error updating history: {e}")

# show the menu to user to select item
def display_menu():
    try:
        print(f"\n---- {shop_name} Menu ----")
        for key, value in menu.items():
            print(f"{key}. {value['name']} - ${value['price']}")
        print("--------------------------")
    except Exception as e:
        print(f"Error displaying menu: {e}")

# take order from the user
def take_order():
    order = {}
    try:
        while True:
            display_menu()
            item = input("Enter item number (or 'done' to finish): ").strip()
            if item.lower() == "done":
                break
            elif item in menu:
                try:
                    quantity = int(input("Enter quantity: "))
                    if quantity <= 0:
                        print("Quantity must be greater than 0.")
                        continue
                    if item in order:
                        order[item]["quantity"] += quantity
                    else:
                        order[item] = {"name": menu[item]["name"], "price": menu[item]["price"], "quantity": quantity}
                except ValueError:
                    print("Invalid quantity. Please enter a number.")
            else:
                print("Invalid item number.")
    except Exception as e:
        print(f"Error taking order: {e}")
    return order

# give user to choose payment method
def choose_payment_method(total_price):
    while True:
        print("\nChoose Payment Method:")
        print("1. ATM")
        print("2. Cash on Delivery")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            account = input("Enter your ATM account number: ").strip()
            pin = input("Enter your ATM PIN: ").strip()
            try:
                amount = float(input("Enter the amount to pay: "))
                if amount == total_price:
                    print("Payment successful. Thank you!")
                    return "ATM"
                elif amount > total_price:
                    change = amount - total_price
                    print(f"Payment successful. Your change is: ${change}")
                    return "ATM"
                else:
                    print("Insufficient amount. Payment failed.")
                    return None
            except ValueError:
                print("Invalid amount entered.")
                return None

        elif choice == "2":
            print("Payment will be collected on delivery.")
            return "Cash on Delivery"

        else:
            print("Invalid choice, try again.")

# generate receipt based on the user order
def generate_receipt(order):
    try:
        total_price = sum(item["price"] * item["quantity"] for item in order.values())
        total_items = len(order)
        total_quantity = sum(item["quantity"] for item in order.values())
        time_of_order = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        print(f"\nYour total bill is: ${total_price}")
        payment_method = choose_payment_method(total_price)

        if not payment_method:
            print("Order cancelled due to payment failure.")
            return 0
        
        print(f"\n===== {shop_name} Receipt =====")
        print(f"Total items: {total_items}")
        print(f"Total quantity: {total_quantity}")
        print(f"Time of order: {time_of_order}")
        print(f"Total payment: ${total_price}")
        print(f"Payment Method: {payment_method}")
        print("===============================")

        save_history(order, total_price, payment_method)
        return total_price
    except Exception as e:
        print(f"Error generating receipt: {e}")
        return 0

# take feedback from the user what we want to add
def take_feedback():
    try:
        print("\nBefore you exit, we would love your feedback!")
        feedback = input("Enter any item name or suggestion you want to see in our menu (or press Enter to skip): ").strip()
        if feedback:
            with open(feedback_file, "a") as f:
                f.write(f"{feedback}\n")
            print("Thanks for your feedback! We will try to add this soon.")
        else:
            print("No feedback given.")
    except Exception as e:
        print(f"Error saving feedback: {e}")

# main program handle all the function
def main():
    while True:
        try:
            print(f"\n---- {shop_name} ----")
            print("1. New Order")
            print("2. View Order History")
            print("3. Delete an Order from History")
            print("4. Update an Order from History")
            print("5. Exit")

            choice = input("Enter choice: ").strip()

            if choice == "1":
                order = take_order()
                if order:
                    generate_receipt(order)
                else:
                    print("No items ordered.")
            elif choice == "2":
                view_history()
            elif choice == "3":
                orders = list_history_orders()
                if orders:
                    try:
                        order_number = int(input("\nEnter order number to delete: "))
                        delete_history(order_number)
                    except ValueError:
                        print("Invalid input. Please enter a number.")
            elif choice == "4":
                orders = list_history_orders()
                if orders:
                    try:
                        order_number = int(input("\nEnter order number to update: "))
                        update_history(order_number)
                    except ValueError:
                        print("Invalid input. Please enter a number.")
            elif choice == "5":
                take_feedback()
                print("Thank you for visiting Smart Restaurant!")
                break
            else:
                print("Invalid choice. Try again.")
        except Exception as e:
            print(f"Unexpected error in main menu: {e}")

if __name__ == "__main__":
    main()