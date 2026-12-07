import tkinter as tk
import settings as s
from order_window import OrderWindow
from menu_window import MenuWindow

#create main window and show the cafe name at the top
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(s.APP_NAME + " - Order Management System")
        self.geometry("1000x650")
        self.configure(bg=s.BG)
        self.create_widgets()

    def create_widgets(self):
        title = tk.Label(self, text=s.APP_NAME)
        title.config(bg=s.BG, fg=s.HEADING)
        title.config(font=s.TITLE_FONT)
        title.pack(pady=20)

        subtitle = tk.Label(self, text="Cafe Order Management System")
        subtitle.config(bg=s.BG, fg=s.TEXT)
        subtitle.config(font=s.BODY_FONT)
        subtitle.pack(pady=15)

#buttons for opening two management windows and close application
        tk.Button(self, text="Menu Management", command=self.open_menu,
                  font=s.BUTTON_FONT, bg=s.BUTTON_BG, fg=s.HEADING).pack(ipadx=10, ipady=5, pady=10)
        tk.Button(self, text="Order Management", command=self.open_orders,
                  font=s.BUTTON_FONT, bg=s.BUTTON_BG, fg=s.HEADING).pack(ipadx=10, ipady=5, pady=10)
        tk.Button(self, text="Exit", command=self.quit,
                  font=s.BUTTON_FONT, bg=s.BUTTON_BG, fg=s.HEADING).pack(ipadx=10, ipady=5, pady=10)

#open the menu management and order management window
    def open_menu(self):
        MenuWindow(self)

    def open_orders(self):
        OrderWindow(self)

if __name__ == "__main__":
    app = App()
    app.mainloop()