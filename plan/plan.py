from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen
from database.models import database, Expense
from kivy.metrics import sp
from peewee import DatabaseError, DoesNotExist
from notification import Notification
from kivy.factory import Factory

class PlanScreen(Screen, Notification):
    """Экран просмотра и управления запланированными расходами"""

    def on_pre_enter(self, *args):
        """При открытии экрана загружает список расходов"""
        self.load_expenses()

    def load_expenses(self):
        user = App.get_running_app().current_user

        if user is None:
            self.manager.current = "login"
            return

        try:
            with database.connection_context():
                # Сортируем записи сначала по году, затем по месяцу
                expenses = Expense.select().where(Expense.user == user).order_by(Expense.year.desc(), Expense.month.desc())
                self.expenses = list(expenses)
                self.show_expenses(expenses)

        except DatabaseError:
            self.show_error("Не удалось загрузить расходы из базы данных")
            return

    def delete_expense(self, expense_id):
        user = App.get_running_app().current_user
        try:
            with database.connection_context():
                # Проверяем ID расхода и его владельца
                expense = Expense.get((Expense.id == expense_id) & (Expense.user == user))
                expense.delete_instance()
            # Обновляем таблицу после удаления
            self.load_expenses()

        except DoesNotExist:
            self.show_error("Расход не найден")

        except:
            self.show_error("Не удалось удалить расход")

    def edit_expense(self, expense_id):
        """Передаёт ID выбранного расхода на экран редактирования"""
        screen = self.manager.get_screen("plan_edit_expense")
        screen.expense_id = expense_id
        self.manager.current = "plan_edit_expense"


    def show_expenses(self, expenses):
        """Формирует таблицу расходов и кнопки"""
        table = self.ids.expenses_table
        table.clear_widgets()

        headers = [
            "Название",
            "Категория",
            "Сумма",
            "Месяц",
            "Год",
            "",
            ""
        ]

        for header in headers:
            table.add_widget(
                Label(
                    text=header,
                    font_size=sp(12),
                    color=(1, 1, 1, 1),
                    bold=True
                    ))

        if not expenses:
            table.add_widget(
                Label(
                    text="Расходов пока нет",
                    font_size=sp(14),
                    color=(1, 1, 1, 1)
                    ))
            return
        for expense in expenses:
            values = [
                expense.name,
                expense.category.name,
                str(expense.summa),
                str(expense.month),
                str(expense.year)]
            for value in values:
                table.add_widget(
                    Label(
                        text=str(value),
                        font_size=sp(12),
                        color=(1, 1, 1, 1)))

            # Создаём кнопку редактирования и удаления
            button_edit = Factory.EditExpenseButton(on_release=lambda button, expense_id=expense.id: self.edit_expense(expense_id))
            table.add_widget(button_edit)

            button_delete = Factory.DeleteExpenseButton(on_release=lambda button, expense_id=expense.id: self.delete_expense(expense_id))
            table.add_widget(button_delete)