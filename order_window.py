import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from models import MenuStorage, OrderStorage
from entry_field import EntryField
import settings as s

class OrderWindow(tk.Toplevel):

    def __init__(self, parent):
        super().__init__(parent)  

        self.title(s.APP_NAME + " - Order Management")
        self.geometry("1200x850")
        self.configure(bg=s.BG)

        self.menu_storage = MenuStorage()
        self.order_storage = OrderStorage()
        self.current_order = []
        self.order_id = None
        self.status = tk.StringVar()
        self.status.set("Pending")
        self.total = tk.StringVar()
        self.total.set("Total: $0.00")

        self.create_widgets()
        self.refresh_menu()
        self.refresh_history()

    def create_widgets(self):
        title = tk.Label(self, text="Order Management")
        title.config(bg=s.BG, fg=s.HEADING)
        title.config(font=s.TITLE_FONT)
        title.pack(pady=10)

        content = tk.Frame(self, bg=s.BG)
        content.pack(fill=tk.BOTH, expand=1, padx=15)

        content.grid_columnconfigure(0, weight=1)
        content.grid_columnconfigure(1, weight=1)
        content.grid_rowconfigure(0, weight=1)
        content.grid_rowconfigure(1, weight=1)

        menu_frame = tk.Frame(content)
        menu_frame.config(bg=s.BG)
        menu_frame.grid(row=0, column=0, sticky=tk.W+tk.E+tk.N+tk.S, padx=5, pady=5)
        
        menu_label = tk.Label(menu_frame, text="Available Menu Items")
        menu_label.config(bg=s.BG, fg=s.HEADING)
        menu_label.config(font=s.HEADING_FONT)
        menu_label.pack(side=tk.TOP)
    
        self.menu_tree = ttk.Treeview(menu_frame, columns=["id", "name", "price"],
                                      selectmode="browse")

        self.menu_tree.heading("id", text="ID")
        self.menu_tree.heading("name", text="Name")
        self.menu_tree.heading("price", text="Price")

        self.menu_tree.column("id", width=40)
        self.menu_tree.column("name", width=180)
        self.menu_tree.column("price", width=70)

        self.menu_tree.pack(fill=tk.BOTH, expand=1, padx=10, pady=5)

        self.item_id = EntryField(menu_frame, label="Item ID", bg=s.BG)
        self.item_id.pack(pady=5)
        self.quantity = EntryField(menu_frame, label="Quantity", bg=s.BG)
        self.quantity.pack(pady=5)
        self.quantity.dataentry.set("1")

        tk.Button(menu_frame, text="Add to Order", command=self.add_item,
                  font=s.BUTTON_FONT, bg=s.BUTTON_BG, fg=s.HEADING).pack(ipadx=10, ipady=5, pady=5)

        tk.Button(menu_frame, text="Refresh Menu", command=self.refresh_menu,
                  font=s.BUTTON_FONT, bg=s.BUTTON_BG, fg=s.HEADING).pack(ipadx=10, ipady=5, pady=5)

        order_frame = tk.Frame(content)
        order_frame.config(bg=s.BG)
        order_frame.grid(row=0, column=1, sticky=tk.W+tk.E+tk.N+tk.S, padx=5, pady=5)
        
        order_label = tk.Label(order_frame, text="Current Order")
        order_label.config(bg=s.BG, fg=s.HEADING)
        order_label.config(font=s.HEADING_FONT)
        order_label.pack(side=tk.TOP)
        
        self.order_tree = ttk.Treeview(order_frame, columns=["name", "quantity", "price", "subtotal"],
                                       selectmode="browse")

        self.order_tree.heading("#0", text="Row ID")
        self.order_tree.heading("name", text="Name")
        self.order_tree.heading("quantity", text="Quantity")
        self.order_tree.heading("price", text="Price")
        self.order_tree.heading("subtotal", text="Subtotal")

        self.order_tree.column("name", width=140)
        self.order_tree.column("quantity", width=45)
        self.order_tree.column("price", width=65)
        self.order_tree.column("subtotal", width=80)

        self.order_tree.pack(fill=tk.BOTH, expand=1, padx=10, pady=5)
        self.row_id = EntryField(order_frame, label="Row ID", bg=s.BG)
        self.row_id.pack(pady=5)

        item_buttons = tk.Frame(order_frame)
        item_buttons.config(bg=s.BG)
        item_buttons.pack(pady=5)

        tk.Button(item_buttons, text="Update Quantity", command=self.update_quantity,
                  font=s.BUTTON_FONT, bg=s.BUTTON_BG, fg=s.HEADING).pack(side=tk.LEFT, ipadx=10, ipady=5, padx=5)
        tk.Button(item_buttons, text="Remove Item", command=self.remove_item,
                  font=s.BUTTON_FONT, bg=s.BUTTON_BG, fg=s.HEADING).pack(side=tk.LEFT, ipadx=10, ipady=5, padx=5)

        status_frame = tk.Frame(order_frame)
        status_frame.config(bg=s.BG)
        status_frame.pack(pady=5)

        status_label = tk.Label(status_frame, text="Status:")
        status_label.config(bg=s.BG, fg=s.TEXT)
        status_label.config(font=s.BODY_FONT)
        status_label.pack(side=tk.LEFT, padx=5)

        status_box = tk.OptionMenu(status_frame, self.status, "Pending", "Completed", "Cancelled")
        status_box.pack(side=tk.LEFT)
        
        total_label = tk.Label(order_frame, textvariable=self.total)
        total_label.config(bg=s.BG, fg=s.HEADING)
        total_label.config(font=s.HEADING_FONT)
        total_label.pack(pady=5)

        save_buttons = tk.Frame(order_frame)
        save_buttons.config(bg=s.BG)
        save_buttons.pack(pady=5)

        tk.Button(save_buttons, text="Save Order", command=self.save_order,
                  font=s.BUTTON_FONT, bg=s.BUTTON_BG, fg=s.HEADING).pack(side=tk.LEFT, ipadx=10, ipady=5, padx=5)
        tk.Button(save_buttons, text="New Order", command=self.new_order,
                  font=s.BUTTON_FONT, bg=s.BUTTON_BG, fg=s.HEADING).pack(side=tk.LEFT, ipadx=10, ipady=5, padx=5)

        history_frame = tk.Frame(content)
        history_frame.config(bg=s.BG)
        history_frame.grid(row=1, column=0, columnspan=2, sticky=tk.W+tk.E+tk.N+tk.S, padx=5, pady=5)
        
        history_label = tk.Label(history_frame, text="Order History")
        history_label.config(bg=s.BG, fg=s.HEADING)
        history_label.config(font=s.HEADING_FONT)
        history_label.pack(side=tk.TOP)

        self.history_tree = ttk.Treeview(history_frame, columns=["id", "quantity", "total", "status"],
                                         selectmode="browse")

        self.history_tree.heading("id", text="Order ID")
        self.history_tree.heading("quantity", text="Total Items")
        self.history_tree.heading("total", text="Total Price")
        self.history_tree.heading("status", text="Status")

        self.history_tree.pack(fill=tk.BOTH, expand=1, padx=10, pady=5)
        self.history_id = EntryField(history_frame, label="Order ID", bg=s.BG)
        self.history_id.pack(pady=5)

        history_buttons = tk.Frame(history_frame)
        history_buttons.config(bg=s.BG)
        history_buttons.pack(pady=5)

        tk.Button(history_buttons, text="View/Edit Order", command=self.edit_order,
                  font=s.BUTTON_FONT, bg=s.BUTTON_BG, fg=s.HEADING).pack(side=tk.LEFT, ipadx=10, ipady=5, padx=5)
        tk.Button(history_buttons, text="Delete Order", command=self.delete_order,
                  font=s.BUTTON_FONT, bg=s.BUTTON_BG, fg=s.HEADING).pack(side=tk.LEFT, ipadx=10, ipady=5, padx=5)

    def refresh_menu(self):
        for row in self.menu_tree.get_children():
            self.menu_tree.delete(row)

        for item in self.menu_storage.get_all_records():
            if item[5] == "Yes":
                self.menu_tree.insert("", "end", values=[item[0], item[1], item[4]])

    def get_quantity(self):
        try:
            quantity = int(self.quantity.get())
            if quantity <= 0:
                messagebox.showerror("Invalid Quantity", "Please enter a positive whole number.")
                return None

            return quantity

        except ValueError:
            messagebox.showerror("Invalid Quantity", "Please enter a positive whole number.")
            return None

    def add_item(self):
        item_id = self.item_id.get()
        if not item_id:
            messagebox.showwarning("No Selection", "Please select a menu item.")
            return

        quantity = self.get_quantity()

        if not quantity:
            return

        item = self.menu_storage.get_record(item_id)

        if not item:
            messagebox.showerror("Unavailable Item", "This item is no longer available.")
            self.refresh_menu()
            return
        
        if item[5] != "Yes":
            messagebox.showerror("Unavailable Item", "This item is no longer available.")
            self.refresh_menu()
            return

        name = item[1]
        price = float(item[4])
        for row in self.current_order:
            if row[0] == item_id and row[3] == price:
                row[2] = row[2] + quantity
                row[4] = row[2] * row[3]
                self.refresh_order()
                return

        subtotal = quantity * price
        self.current_order.append([item_id, name, quantity, price, subtotal])
        self.refresh_order()

    def refresh_order(self):
        for row in self.order_tree.get_children():
            self.order_tree.delete(row)
        total = 0

        for index, item in enumerate(self.current_order):
            values = [item[1], item[2], item[3], item[4]]
            self.order_tree.insert("", "end", iid=str(index), 
                                   text=str(index), values=values)

            total = total + item[4]

        self.total.set("Total: $" + str(total))

    def update_quantity(self):
        row_id = self.row_id.get()

        if not row_id:
            messagebox.showwarning("No Selection", "Please enter a Row ID.")
            return

        quantity = self.get_quantity()

        if not quantity:
            return

        for index, item in enumerate(self.current_order):
            if str(index) == row_id:
                item[2] = quantity
                item[4] = quantity * item[3]
                self.refresh_order()
                return

        messagebox.showwarning("Invalid Row ID", "Please enter a valid Row ID")

    def remove_item(self):
        row_id = self.row_id.get()

        if not row_id:
            messagebox.showwarning("No Selection", "Please enter a Row ID.")
            return

        for index, item in enumerate(self.current_order):
            if str(index) == row_id:
                del self.current_order[index]
                self.refresh_order()
                return
            
        messagebox.showwarning("Invalid Row ID", "Please enter a valid Row ID")

    def get_new_id(self):
        highest_id = 0

        for row in self.order_storage.get_all_records():
            order_id = int(row[0])
            if order_id > highest_id:
                highest_id = order_id

        return str(highest_id + 1)

    def save_order(self):
        if not self.current_order:
            messagebox.showwarning("Empty Order", "Please add at least one item.")
            return

        if self.order_id:
            self.order_id = self.get_new_id()

        records = []

        for item in self.current_order:
            record = [
                self.order_id,
                item[0],
                item[1],
                item[2],
                item[3],
                item[4],
                self.status.get()
            ]
            records.append(record)

        self.order_storage.save_record(records)

        messagebox.showinfo("Success", "Order saved successfully.")

        self.refresh_history()
        self.new_order()

    def refresh_history(self):
        for row in self.history_tree.get_children():
            self.history_tree.delete(row)

        orders = {}

        for row in self.order_storage.get_all_records():
            order_id = row[0]

            if order_id not in orders:
                orders[order_id] = [0, 0, row[6]]

            order = orders[order_id]
            orders[0] = orders[0] + int(row[3])
            orders[1] = orders[1] + float(row[5])

        for order_id in orders:
            order = orders[order_id]
            values = [order_id, order[0], "$" + str(order[1]), order[2]]
            self.history_tree.insert("", "end", values=values)

    def edit_order(self):
        order_id = self.history_id.get()
        if not order_id:
            messagebox.showwarning("No Selection", "Please enter an Order ID.")
            return

        records = self.order_storage.get_record(order_id)
        self.current_order = []

        for row in records:
            self.current_order.append([
                row[1],
                row[2],
                int(row[3]),
                float(row[4]),
                float(row[5])
            ])

        if records:
            self.status.set(records[0][6])
        self.refresh_order()

    def delete_order(self):
        order_id = self.history_id.get()

        if not order_id:
            messagebox.showwarning("No Selection", "Please enter an Order ID.")
            return

        confirm = messagebox.askyesno("Delete Order", "Are you sure you want to delete this order?")
        if confirm:
            self.order_storage.delete_record(order_id)

            if self.order_id == order_id:
                self.new_order()
            self.refresh_history()

    def new_order(self):
        self.current_order = []
        self.order_id = None
        self.status.set("Pending")
        self.quantity.dataentry.set("1")
        self.refresh_order()
