from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen
from database.models import database, UserApp, Expense, Category
from kivy.uix.popup import Popup
from kivy.metrics import dp, sp
from peewee import DatabaseError, DoesNotExist
from notification import Notification

class PlanEditExpenseScreen(Screen, Notification):
    expense_id = None
    def on_pre_enter(self, *args):
        self.load_categories()
        if self.expense_id is not None:
            self.load_expense()

    def load_categories(self):
        try:
            with database.connection_context():
                categories = Category.select().order_by(Category.priority)
                self.ids.category_id.values = [category.name for category in categories]
        except DatabaseError:
            self.show_error("Не удалось загрузить категории")

    def load_expense(self):
        user = App.get_running_app().current_user
        try:
            with database.connection_context():
                expense = Expense.get(
                    (Expense.id == self.expense_id) &
                    (Expense.user == user))
                self.ids.name.text = expense.name
                self.ids.summa.text = str(expense.summa)
                self.ids.category_id.text = expense.category.name
                self.ids.year.text = str(expense.year)
                self.ids.month.text = str(expense.month)
        except DoesNotExist:
            self.show_error("Расход не найден")

    def update_expanse(self):
        user =  App.get_running_app().current_user
        try:
            with database.connection_context():
                expense = Expense.get((Expense.id == self.expense_id) & (Expense.user == user))

                expense.name = self.ids.name.text
                expense.summa = float(self.ids.summa.text.replace(",", "."))

                category = Category.get((Category.name == self.ids.category_id.text))

                expense.category = category
                expense.year = int(self.ids.year.text)
                expense.month = int(self.ids.month.text)
                expense.save()
                self.manager.current = "plan"

        except DoesNotExist:
            self.show_error("Расход или категория не найдены")

        except (ValueError, TypeError):
            self.show_error("Проверьте правильность введённых данных")

        except DatabaseError:
            self.show_error("Не удалось изменить расход")


