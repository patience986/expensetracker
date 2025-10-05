# main.py
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import NumericProperty, StringProperty, ListProperty
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivy.lang import Builder
from kivy_garden.graph import Graph, MeshLinePlot
import json, os

# ✅ Load the KV file (frontend layout)
Builder.load_file("expense.kv")


class ExpenseTracker(BoxLayout):
    balance = NumericProperty(0)
    message = StringProperty("")
    transactions = ListProperty([])

    data_file = "data/transactions.json"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.load_data()

    def add_income(self, amount):
        try:
            amount = float(amount)
            self.balance += amount
            self.transactions.append({"type": "income", "amount": amount})
            self.message = f"Income added: +{amount}"
            self.save_data()
        except ValueError:
            self.show_popup("Invalid input! Please enter a number.")

    def add_expense(self, amount):
        try:
            amount = float(amount)
            if amount > self.balance:
                self.show_popup("Not enough balance!")
            else:
                self.balance -= amount
                self.transactions.append({"type": "expense", "amount": amount})
                self.message = f"Expense added: -{amount}"
                self.save_data()
        except ValueError:
            self.show_popup("Invalid input! Please enter a number.")

    def show_popup(self, message):
        popup = Popup(title='Error',
                      content=Label(text=message),
                      size_hint=(None, None), size=(300, 200))
        popup.open()

    def save_data(self):
        os.makedirs("data", exist_ok=True)
        with open(self.data_file, "w") as f:
            json.dump({
                "balance": self.balance,
                "transactions": self.transactions
            }, f)

    def load_data(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, "r") as f:
                data = json.load(f)
                self.balance = data.get("balance", 0)
                self.transactions = data.get("transactions", [])


class ExpenseApp(App):
    def build(self):
        return ExpenseTracker()


if __name__ == "__main__":
    ExpenseApp().run()
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout

class ExpenseTracker(BoxLayout):
    pass

class ExpenseApp(App):
    def build(self):
        self.icon = "/icon.png"   # 👈 this sets the window icon
        return ExpenseTracker()

if __name__ == "__main__":
    ExpenseApp().run()
