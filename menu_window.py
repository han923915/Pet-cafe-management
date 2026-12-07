import tkinter as tk
import tkinter.ttk as ttk
from tkinter import messagebox
import entry_field
from models import MenuStorage
import settings as s

class MenuWindow(tk.Toplevel):
    def __init__(self,parent):
        super().__init__(parent)

        self.title("Menu Management")
        self.geometry("1000x650")
        self.configure(bg=s.BG)

        self.storage = MenuStorage()

        label = tk.Label(self, text="Cafe Menu Management")
        label.config(bg=s.BG, fg=s.HEADING)
        label.config(font=s.TITLE_FONT)
        label.grid(row=0, column=0, pady=12)

        menu_table = tk.Frame(self)
        menu_table.grid(row=1, column=0)

#add scrollbars 
        scrollbarx = tk.Scrollbar(menu_table, orient=tk.HORIZONTAL)
        scrollbary = tk.Scrollbar(menu_table, orient=tk.VERTICAL)

#show information for each menu item
        self.tree = ttk.Treeview(menu_table, columns=("item_id","name","category","allergens","price","available"),
                                 selectmode="browse",yscrollcommand=scrollbary.set, xscrollcommand=scrollbarx.set)

        scrollbary.config(command=self.tree.yview)
        scrollbary.pack(side=tk.RIGHT, fill=tk.Y)
        scrollbarx.config(command=self.tree.xview)
        scrollbarx.pack(side=tk.BOTTOM, fill=tk.X)

#set the name of each column
        self.tree.heading("item_id",text="Item ID",anchor=tk.W)
        self.tree.heading("name",text="Name",anchor=tk.W)
        self.tree.heading("category",text="Category",anchor=tk.W)
        self.tree.heading("allergens",text="Allergens",anchor=tk.W)
        self.tree.heading("price",text="Price",anchor=tk.W)
        self.tree.heading("available",text="Available",anchor=tk.W)

#give each column space for content
        self.tree.column('#0',stretch=tk.NO,minwidth=0,width=0)
        self.tree.column('#1',stretch=tk.NO,minwidth=0,width=80)
        self.tree.column('#2',stretch=tk.NO,minwidth=0,width=180)
        self.tree.column('#3',stretch=tk.NO,minwidth=0,width=120)
        self.tree.column('#4',stretch=tk.NO,minwidth=0,width=220)
        self.tree.column('#5',stretch=tk.NO,minwidth=0,width=100)
        self.tree.column('#6',stretch=tk.NO,minwidth=0,width=100)

        self.tree.bind('<<TreeviewSelect>>',self.on_select)
        self.tree.pack()
        self.selected = []

        all_records = self.storage.get_all_records()

        for record in all_records:
            self.tree.insert("","end",values=record)

        self.data = {}
        self.data['Item ID'] = entry_field.EntryField(self, label='Item ID')
        self.data['Item ID'].grid(row=2, column=0, pady=2)

        self.data['Name'] = entry_field.EntryField(self, label='Name')
        self.data['Name'].grid(row=3, column=0, pady=2)

        self.data['Category'] = entry_field.EntryField(self, label='Category')
        self.data['Category'].grid(row=4, column=0, pady=2)

        self.data['Allergens'] = entry_field.EntryField(self, label='Allergens')
        self.data['Allergens'].grid(row=5, column=0, pady=2)

        self.data['Price'] = entry_field.EntryField(self, label='Price')
        self.data['Price'].grid(row=6, column=0, pady=2)

        self.data['Available'] = entry_field.EntryField(self, label='Available')
        self.data['Available'].grid(row=7, column=0, pady=2)

        #new csv input
        self.data['CSV File'] = entry_field.EntryField(self,label='CSV File')
        self.data['CSV File'].grid(row=8,column=0,pady=2)

        buttons = tk.Frame(self)
        buttons.grid(row=9, column=0, pady=10)

        add_button = tk.Button(buttons, text="Add Item",
                               command=self.add_item)
        add_button.grid(row=0, column=0, padx=5)
        edit_button = tk.Button(buttons, text="Edit Item",
                                command=self.edit_item)
        edit_button.grid(row=0, column=1, padx=5)
        delete_button = tk.Button(buttons, text="Delete Item",
                                  command=self.delete_selected)
        delete_button.grid(row=0, column=2, padx=5)
        clear_button = tk.Button(buttons, text="Clear",
                                 command=self.reset)
        clear_button.grid(row=0, column=3, padx=5)
        import_button = tk.Button(buttons, text="Import CSV",
                                  command=self.import_menu)
        import_button.grid(row=0, column=4, padx=5)


    def on_select(self,event):
        self.selected = event.widget.selection()

        if self.selected:
            idx = self.selected[0]
            record_id = self.tree.item(idx)['values'][0]
            record = self.storage.get_record(str(record_id))

            if record:
                self.data['Item ID'].dataentry.set(record[0])
                self.data['Name'].dataentry.set(record[1])
                self.data['Category'].dataentry.set(record[2])
                self.data['Allergens'].dataentry.set(record[3])
                self.data['Price'].dataentry.set(record[4])
                self.data['Available'].dataentry.set(record[5])

#collect information entered by user
    def add_item(self):
        record = [
            self.data['Item ID'].get(),
            self.data['Name'].get(),
            self.data['Category'].get(),
            self.data['Allergens'].get(),
            self.data['Price'].get(),
            self.data['Available'].get()
        ]

#save the items, update table and clear fields
        self.storage.save_record(record)
        self.refresh()
        self.reset()

    def refresh(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        all_records = self.storage.get_all_records()

        for record in all_records:
            self.tree.insert("","end", values=record)

    def reset(self):
        for key in self.data:
            self.data[key].reset()

    def edit_item(self):
        if self.selected:
            idx = self.selected[0]
            record_id = self.tree.item(idx)['values'][0]

            record = [
                str(record_id),
                self.data['Name'].get(),
                self.data['Category'].get(),
                self.data['Allergens'].get(),
                self.data['Price'].get(),
                self.data['Available'].get()
            ]

#save changes and update table
            self.storage.save_record(record)
            self.refresh()
            self.reset()

    def delete_selected(self):
        if self.selected:
#ask user before deleting item 
            response = messagebox.askyesno("Delete Item", "Are you sure you want to delete this item?")
#only continue if user says yes
            if response:
                for idx in self.selected:
                    record_id = self.tree.item(idx)['values'][0]
                    self.storage.delete_record(str(record_id))
                    self.tree.delete(idx)
#clear the selection and input fields
                self.selected = []
                self.reset()

    def import_menu(self):
        filename = self.data['CSV File'].get()
        self.storage.import_csv(filename)
        self.refresh()
        self.reset()