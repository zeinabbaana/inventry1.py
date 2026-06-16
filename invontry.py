
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

products = []

root = tk.Tk()
root.title("Hayad SuperMarket Inventory Management System")
root.geometry("1000x700")
root.configure(bg="lightblue")

def update_clock():
    clock_lbl.config(text=datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    root.after(1000, update_clock)

def update_dashboard():
    total_products = len(products)
    total_qty = sum(p["qty"] for p in products)
    total_value = sum(p["qty"] * p["price"] for p in products)

    lbl_products.config(text=f"Total Products: {total_products}")
    lbl_qty.config(text=f"Total Quantity: {total_qty}")
    lbl_value.config(text=f"Inventory Value: ${total_value:.2f}")

def refresh_list():
    listbox.delete(0, tk.END)
    for p in products:
        listbox.insert(tk.END, f'{p["name"]} | {p["category"]} | Qty:{p["qty"]} | ${p["price"]}')
    update_dashboard()

def add_product():
    try:
        qty = int(entry_qty.get())
        price = float(entry_price.get())
    except:
        messagebox.showerror("Error", "Quantity/Price invalid")
        return

    products.append({
        "name": entry_name.get(),
        "category": category_var.get(),
        "qty": qty,
        "price": price
    })

    if qty < 5:
        messagebox.showwarning("Low Stock", f"{entry_name.get()} stock is low")

    refresh_list()

def delete_product():
    if not listbox.curselection():
        return
    products.pop(listbox.curselection()[0])
    refresh_list()

def report():
    text = "\n".join(
        f'{p["name"]} - Qty:{p["qty"]} - ${p["price"]}'
        for p in products
    ) or "No Products"
    messagebox.showinfo("Inventory Report", text)

title = tk.Label(root,text="HAYAD SUPERMARKET INVENTORY MANAGEMENT SYSTEM",
                 font=("Arial",18,"bold"),bg="navy",fg="white")
title.pack(fill="x")

clock_lbl = tk.Label(root,font=("Arial",11,"bold"),bg="lightblue")
clock_lbl.pack(pady=5)
update_clock()

dash = tk.Frame(root,bg="lightblue")
dash.pack()

lbl_products = tk.Label(dash,text="Total Products: 0",bg="lightblue")
lbl_products.grid(row=0,column=0,padx=20)

lbl_qty = tk.Label(dash,text="Total Quantity: 0",bg="lightblue")
lbl_qty.grid(row=0,column=1,padx=20)

lbl_value = tk.Label(dash,text="Inventory Value: $0",bg="lightblue")
lbl_value.grid(row=0,column=2,padx=20)

tk.Label(root,text="Product Name",bg="lightblue").pack()
entry_name = tk.Entry(root,width=40)
entry_name.pack()

tk.Label(root,text="Quantity",bg="lightblue").pack()
entry_qty = tk.Entry(root,width=40)
entry_qty.pack()

tk.Label(root,text="Price",bg="lightblue").pack()
entry_price = tk.Entry(root,width=40)
entry_price.pack()

category_var = tk.StringVar(value="Food")
tk.OptionMenu(root, category_var, "Food","Drinks","Electronics","Cosmetics").pack(pady=5)

btn_frame = tk.Frame(root,bg="lightblue")
btn_frame.pack(pady=10)

tk.Button(btn_frame,text="Add Product",command=add_product,bg="green",fg="white").grid(row=0,column=0,padx=5)
tk.Button(btn_frame,text="Delete Product",command=delete_product,bg="red",fg="white").grid(row=0,column=1,padx=5)
tk.Button(btn_frame,text="Report",command=report,bg="purple",fg="white").grid(row=0,column=2,padx=5)
tk.Button(btn_frame,text="Exit",command=root.destroy,bg="black",fg="white").grid(row=0,column=3,padx=5)

listbox = tk.Listbox(root,width=100,height=20)
listbox.pack(pady=10)

status = tk.Label(root,text="Welcome to Hayad SuperMarket",bd=1,relief="sunken",anchor="w")
status.pack(side="bottom",fill="x")

root.mainloop()
