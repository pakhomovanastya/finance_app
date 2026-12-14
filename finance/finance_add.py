from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen
from database.models import database, Finance, Card, Category
from kivy.uix.popup import Popup
from kivy.metrics import dp, sp
from peewee import DatabaseError
from notification import Notification
from decimal import Decimal

class FinanceAddScreen(Notification, Screen):
    def on_pre_enter(self, *args):
        self.load_cards()

    def load_cards(self):
        user = App.get_running_app().current_user
        if user is None:
            self.manager.current = "login"
            return
        try:
            with database.connection_context():
                cards = Card.select().where(Card.user == user).order_by(Card.id)
                self.ids.card.values = [card.card_name for card in cards]
                categories = Category.select()
                self.ids.category.values = [category.name for category in categories]
        except DatabaseError:
            self.show_error("Не удалось загрузить карты")

    def add_finance(self):
        user = App.get_running_app().current_user

        if user is None:
            self.manager.current = "login"
            return

        card_name = self.ids.card.text
        summa = self.ids.summa.text.strip()
        category = self.ids.category.text

        if card_name == "Выберите карту" or not summa or category == "Выберите категорию":
            self.show_error("Заполните все поля")
            return

        try:
            with database.connection_context():
                card = Card.get(
                    (Card.card_name == card_name) &
                    (Card.user == user))
                category = Category.get((Category.name == category))
                Finance.create(
                    card=card,
                    summa=Decimal(summa.replace(",", ".")),
                    category=category)
            self.ids.card.text = "Выберите карту"
            self.ids.category.text = "Выберите категорию"
            self.ids.summa.text = ""
            self.manager.current = "finance"

        except DatabaseError:
            self.show_error("Не удалось сохранить данные")