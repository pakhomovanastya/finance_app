from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen
from database.models import database, UserApp, Finance, Card, PlanIncome
from argon2.exceptions import VerificationError, InvalidHashError
from kivy.uix.popup import Popup
from peewee import DatabaseError, DoesNotExist
from kivy.metrics import sp
from notification import Notification
from kivy.factory import Factory


class FinanceScreen(Screen, Notification):
    def on_pre_enter(self, *args):
        self.load_finance()

    def load_finance(self):
        user = App.get_running_app().current_user

        if user is None:
            self.manager.current = "login"
            return

        try:
            with database.connection_context():
                finance = (
                    Finance.select(Finance, Card)
                    .join(Card)
                    .where(Card.user == user)
                    .order_by(Finance.created_at.desc())
                )
                self.show_finance(finance)

                incomes = (
                    PlanIncome.select()
                    .where(PlanIncome.user == user)
                    .order_by(PlanIncome.year.desc(), PlanIncome.month.desc())
                )
                self.show_incomes(incomes)

        except DatabaseError:
            self.show_error("Не удалось загрузить данные из базы данных")

    def delete_finance(self, finance_id):
        user = App.get_running_app().current_user

        try:
            with database.connection_context():
                operation = (
                    Finance.select()
                    .join(Card)
                    .where(
                        (Finance.id == finance_id) &
                        (Card.user == user)
                    )
                    .get()
                )
                operation.delete_instance()

            self.load_finance()

        except DoesNotExist:
            self.show_error("Расход не найден")
        except DatabaseError:
            self.show_error("Не удалось удалить расход")

    def delete_income(self, income_id):
        user = App.get_running_app().current_user

        try:
            with database.connection_context():
                income = PlanIncome.get(
                    (PlanIncome.id == income_id) &
                    (PlanIncome.user == user)
                )
                income.delete_instance()

            self.load_finance()

        except DoesNotExist:
            self.show_error("Доход не найден")
        except DatabaseError:
            self.show_error("Не удалось удалить доход")

    def show_finance(self, finance):
        table = self.ids.finance_table
        table.clear_widgets()

        headers = ["Карта", "Категория", "Сумма", "Дата", ""]

        for header in headers:
            table.add_widget(Label(
                text=header,
                font_size=sp(12),
                color=(1, 1, 1, 1),
                bold=True
            ))

        if not finance:
            table.add_widget(Label(
                text="Расходов пока нет",
                font_size=sp(14),
                color=(1, 1, 1, 1)
            ))
            for i in range(4):
                table.add_widget(Label(text=""))
            return

        for operation in finance:
            values = [
                operation.card.card_name,
                operation.category.name,
                str(operation.summa),
                operation.created_at.strftime("%d.%m.%Y %H:%M")
            ]

            for value in values:
                table.add_widget(Label(
                    text=str(value),
                    font_size=sp(12),
                    color=(1, 1, 1, 1)
                ))

            button_delete = Factory.DeleteFinanceButton(
                on_release=lambda button, finance_id=operation.id:
                    self.delete_finance(finance_id)
            )
            table.add_widget(button_delete)

    def show_incomes(self, incomes):
        table = self.ids.plan_income_table
        table.clear_widgets()

        headers = ["Сумма", "Месяц", "Год", ""]

        for header in headers:
            table.add_widget(Label(
                text=header,
                font_size=sp(12),
                color=(1, 1, 1, 1),
                bold=True
            ))

        if not incomes:
            table.add_widget(Label(
                text="Доходов пока нет",
                font_size=sp(14),
                color=(1, 1, 1, 1)
            ))
            for i in range(3):
                table.add_widget(Label(text=""))
            return

        for income in incomes:
            values = [
                str(income.summa),
                str(income.month),
                str(income.year)
            ]

            for value in values:
                table.add_widget(Label(
                    text=str(value),
                    font_size=sp(12),
                    color=(1, 1, 1, 1)
                ))

            button_delete = Factory.DeleteFinanceButton(
                on_release=lambda button, income_id=income.id:
                    self.delete_income(income_id)
            )
            table.add_widget(button_delete)
