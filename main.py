from kivy.lang import Builder
from kivymd.app import MDApp

# импорт экранов нужен для регистрации классов, они используются в KV файлах
from user.login import LoginScreen
from user.registration import RegistrationScreen
from user.account import AccountScreen
from user.card_add import CardAddScreen

from finance.finance import FinanceScreen
from finance.finance_add import FinanceAddScreen
from finance.plan_income_add import PlanIncomeAddScreen

from plan.plan import PlanScreen
from plan.plan_add_expense import PlanAddExpenseScreen
from plan.plan_edit_expense import PlanEditExpenseScreen

class LoginApp(MDApp):
    """Основной класс приложения"""
    current_user = None

    def build(self):
        """Загружает главный KV-файл с описанием экранов"""
        return Builder.load_file("main.kv")
        

if __name__ == "__main__":
    LoginApp().run()