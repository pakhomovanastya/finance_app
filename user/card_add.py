import re
from kivy.app import App
from kivy.uix.label import Label
from kivy.metrics import dp
from kivy.uix.screenmanager import Screen
from database.models import database, Card
from kivy.uix.popup import Popup
from peewee import IntegrityError, DatabaseError
from kivymd.uix.snackbar import MDSnackbar, MDSnackbarText
from kivy.metrics import dp
from notification import Notification

class CardAddScreen(Notification, Screen):
    def on_pre_enter(self, *args):
        self.load_card()

    def load_card(self):
            try:
                user = App.get_running_app().current_user
                with database.connection_context():
                    cards = Card.select().where(Card.user == user).order_by(Card.id)
                    table = self.ids.table
                    table.clear_widgets()
                    for card in cards:
                        table.add_widget(Label(text=str(card.id)))
                        table.add_widget(Label(text=str(card.card_name)))
            except DatabaseError:
                self.show_error("Не удалось загрузить карты")


    def card_add(self):
        user = App.get_running_app().current_user
            
        if user is None:
            self.manager.current = "login"
            return

        card_name = self.ids.card.text.strip()
        user_id = user.id
        
        try:
            with database.connection_context():
                Card.create(
                    card_name = card_name,
                    user_id = user_id)
            self.ids.card.text = ""

            self.manager.current = "account"
        except DatabaseError:
            self.show_error("Не удалось сохранить данные")

        