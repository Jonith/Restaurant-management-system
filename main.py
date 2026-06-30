from tkinter import *
from tkinter import ttk,messagebox
from PIL import Image,ImageTk

class RestaurantManagementSystem:
    def __init__(self,root):
        self.root=root
        self.root.title("Restaurant Management System")
        self.root.geometry("1550x800+0+0")

        self.menuitems = {
            "Cheese Burger": 50,
            "Chicken Pizza": 100,
            "Lucky Meal": 150,
            "French Fries": 30,
            "Coke": 20,}
        
        self.exchange_rate = 82
        self.setupbackground(root)

        f1=ttk.Frame(self.root)
        f1.place(relx=0.5,rely=0.1,anchor=Tk.CENTER,width=800,height=600)

        ttk.Label(f1, text="Restaurant Management System", font=("times new roman", 30, "bold"), foreground="red").grid(row=0,columnspan=3,padx=10,pady=10)
        self.menulabels = {}

        self.menuquantitys={}

        for i,item, price in enumerate(self.menuitems.items(),start=1):
            Label=ttk.Label(f1, text=f"{item[0]} - ${item[1]}", font=("times new roman", 20, "bold)", foreground ="blue")
            Label.grid(row=i, column=0, padx=10, pady=10, sticky=W)
            self.menulabels[item[0]] = Label

            e1=ttk.Entry(f1, font=("times new roman", 20, "bold"), width=10)
            e1.grid(row=i, column=1, padx=10, pady=10)
            self.menuquantitys[item[0]] = e1

        self.currency=tk.StringVar()
        ttk.Label(f1, text="Select Currency:", font=("times new roman", 20, "bold"), foreground="blue").grid(row=len(self.menuitems)+1, column=0, padx=10, pady=10, sticky=W)
        currencydropdown = ttk.Combobox(f1, textvariable=self.currency, font=("times new roman", 20, "bold"), state="readonly")
        currencydropdown['values'] = ("USD", "INR")
        currencydropdown.grid(row=len(self.menuitems)+1, column=1, padx=10, pady=10)
        currencydropdown.current(0)

        self.currency.trace("w", self.update_prices)
        order_button = ttk.Button(f1, text="Place Order", command=self.place_order)
        order_button.grid(row=len(self.menuitems)+2, columnspan=3, padx=
                          
    def setupbackground(self, root):
        image = Image.open("piz.png")
        image = image.resize((1550, 800), Image.ANTIALIAS)
        self.bg_image = ImageTk.PhotoImage(image)
        bglabel = Label(root, image=self.bg_image)
        bglabel.place(x=0, y=0, relwidth=1, relheight=1)

    def update_menuprices(self, *args):
        selected_currency = self.currency.get()
        for item, price in self.menuitems.items():
            if selected_currency == "USD":
                display_price = price
            else:
                display_price = price * self.exchange_rate
            self.menulabels[item[0]].config(text=f"{item[0]} - ${display_price:.2f}")

    def place_order(self):
        total_amount = 0
        order_summary = "Order Summary:\n"
        currency = self.currency.get()
        if currency == "USD":
            for item, price in self.menuitems.items():
                quantity = self.menuquantitys[item[0]].get()
                if quantity:
                    total_amount += price * int(quantity)
                    order_summary += f"{item[0]} x {quantity} - ${price * int(quantity):.2f}\n"
        else:
            for item, price in self.menuitems.items():
                quantity = self.menuquantitys[item[0]].get()
                if quantity:
                    total_amount += price * int(quantity) * self.exchange_rate
                    order_summary += f"{item[0]} x {quantity} - ₹{price * int(quantity) * self.exchange_rate:.2f}\n"

if name == "__main__":
    root=tk.Tk()
    root.geometry("800x600+0+0")
    obj=RestaurantManagementSystem(root)
    root.mainloop()