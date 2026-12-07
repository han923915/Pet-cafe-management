import tkinter as tk

class EntryField(tk.Frame):
    def __init__(self,parent,label,**kwargs):
        super().__init__(parent,**kwargs)
#store the text entered by user
        self.dataentry = tk.StringVar()

        self.title = tk.Label(self, text=label, width=12)
        self.title.grid(row=0, column=0, padx=8, sticky=(tk.W + tk.E))

        self.field = tk.Entry(self, width=35, textvariable=self.dataentry)
        self.field.grid(row=0, column=1, padx=12, sticky=(tk.W +tk.E))
#clear the input box
    def reset(self):
        self.dataentry.set("")
#Get the text entered by the user
    def get(self):
        return self.dataentry.get()