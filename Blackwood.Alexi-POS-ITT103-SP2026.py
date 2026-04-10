import tkinter as tk
from tkinter import messagebox

# ---------------- PRODUCT DATA ---------------- #
products = {
    "Rice(1kg)": {"price": 200, "stock": 20},
    "Flour(1kg)": {"price": 150, "stock": 15},
    "Milk": {"price": 280, "stock": 25},
    "Wheat Bread": {"price": 600, "stock": 30},
    "Eggs": {"price": 300, "stock": 10},
    "Sugar": {"price": 180, "stock": 12},
    "Cooking Oil": {"price": 210, "stock": 8},
    "Powdered Soap": {"price": 400, "stock": 40},
    "Dishwashing Liquid": {"price": 230, "stock": 18},
    "Butter": {"price": 250, "stock": 9},
    "Condensed milk": {"price": 175, "stock": 27},
    "Chicken(1kg)": {"price": 280, "stock": 31},
    "Beef(1kg)": {"price": 980, "stock": 6},
    "Apples": {"price": 850, "stock": 22},
    "Bananas": {"price": 350, "stock": 12},
    "Potatoes": {"price": 220, "stock": 13},
    "Lettuce": {"price": 190, "stock": 17}
}

cart = {}

# ---------------- FUNCTIONS ---------------- #

def update_product_display():
    product_text.delete("1.0", tk.END)
    for item, details in products.items():
        product_text.insert(tk.END, f"{item} - ${details['price']} | Stock: {details['stock']}\n")


def update_cart_display():
    cart_text.delete("1.0", tk.END)
    total = 0

    for item, qty in cart.items():
        price = products[item]["price"]
        item_total = price * qty
        total += item_total
        cart_text.insert(tk.END, f"{item} x{qty} = ${item_total}\n")

    cart_text.insert(tk.END, f"\nSubtotal: ${total}")
    return total


def add_to_cart():
    item = product_var.get()

    try:
        qty = int(quantity_entry.get())
    except:
        messagebox.showerror("Error", "Enter a valid number")
        return

    if qty <= 0:
        messagebox.showerror("Error", "Quantity must be greater than 0")
        return

    if qty > products[item]["stock"]:
        messagebox.showerror("Error", "Not enough stock")
        return

    products[item]["stock"] -= qty
    cart[item] = cart.get(item, 0) + qty

    update_product_display()
    update_cart_display()

    if products[item]["stock"] < 5:
        messagebox.showwarning("Low Stock", f"{item} is running low!")

    messagebox.showinfo("Success", "Item added to cart")


def remove_item():
    item = product_var.get()

    if item in cart:
        products[item]["stock"] += cart[item]
        del cart[item]

        update_product_display()
        update_cart_display()
        messagebox.showinfo("Removed", "Item removed")
    else:
        messagebox.showerror("Error", "Item not in cart")


def checkout():
    subtotal = update_cart_display()
    tax = subtotal * 0.10
    total = subtotal + tax

    discount = 0
    if total > 5000:
        discount = total * 0.05
        total -= discount

    try:
        paid = float(payment_entry.get())
    except:
        messagebox.showerror("Error", "Enter valid payment")
        return

    if paid < total:
        messagebox.showerror("Error", "Insufficient payment")
        return

    change = paid - total

    receipt = "------ RECEIPT ------\nBest Buy Retail Store\n\n"

    for item, qty in cart.items():
        price = products[item]["price"]
        receipt += f"{item} x{qty} = ${price * qty}\n"

    receipt += f"\nSubtotal: ${subtotal}"
    receipt += f"\nTax: ${tax}"
    receipt += f"\nDiscount: ${discount}"
    receipt += f"\nTotal: ${total}"
    receipt += f"\nPaid: ${paid}"
    receipt += f"\nChange: ${change}"
    receipt += "\n\nThank you!\n--------------------"

    messagebox.showinfo("Receipt", receipt)

    cart.clear()
    update_cart_display()


# ---------------- GUI SETUP ---------------- #

root = tk.Tk()
root.title("Best Buy POS System")
root.geometry("600x500")

tk.Label(root, text="Select Product", font=("Arial", 12)).pack()

product_var = tk.StringVar(root)
product_var.set(list(products.keys())[0])

tk.OptionMenu(root, product_var, *products.keys()).pack()

tk.Label(root, text="Enter Quantity").pack()
quantity_entry = tk.Entry(root)
quantity_entry.pack()

tk.Button(root, text="Add to Cart", command=add_to_cart, width=20).pack(pady=5)
tk.Button(root, text="Remove Item", command=remove_item, width=20).pack(pady=5)

tk.Label(root, text="Products", font=("Arial", 12)).pack()
product_text = tk.Text(root, height=6, width=50)
product_text.pack()

tk.Label(root, text="Shopping Cart", font=("Arial", 12)).pack()
cart_text = tk.Text(root, height=6, width=50)
cart_text.pack()

tk.Label(root, text="Enter Payment").pack()
payment_entry = tk.Entry(root)
payment_entry.pack()

tk.Button(root, text="Checkout", command=checkout, width=20).pack(pady=10)

update_product_display()
update_cart_display()

root.mainloop()
