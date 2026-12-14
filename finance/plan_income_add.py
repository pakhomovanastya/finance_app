from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen
from database.models import database, PlanIncome
from kivy.uix.popup import Popup
from kivy.metrics import dp, sp
from peewee import DatabaseError
from notification import Notification

class PlanIncomeAddScreen(Notification, Screen):
    def add_income(self):
        user = App.get_running_app().current_user

        if user is None:
            self.manager.current = "login"
            return

        summa = self.ids.summa.text.strip()
        year = self.ids.year.text.strip()
        month = self.ids.month.text.strip()

        if not summa or not year or not month:
            self.show_error("Заполните все поля")
            return

        try:
            with database.connection_context():
                PlanIncome.create(
                    year = year,
                    summa=int(summa),
                    month = month,
                    user = user)
            self.ids.summa.text = ""
            self.ids.year.text = ""
            self.ids.month.text = ""
            self.manager.current = "finance"

        except DatabaseError:
            self.show_error("Не удалось сохранить данные")