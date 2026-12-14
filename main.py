from kivy.lang import Builder
from kivymd.app import MDApp

from user.login import LoginScreen
from user.registration import RegistrationScreen
from user.account import AccountScreen
from finance.finance import FinanceScreen
from finance.finance_add import FinanceAddScreen
from plan.plan import PlanScreen
from plan.plan_add_expense import PlanAddExpenseScreen
from user.card_add import CardAddScreen
from finance.plan_income_add import PlanIncomeAddScreen
from plan.plan_edit_expense import PlanEditExpenseScreen

class LoginApp(MDApp):
    current_user = None

    def build(self):
        return Builder.load_file("main.kv")
        

if __name__ == "__main__":
    LoginApp().run()