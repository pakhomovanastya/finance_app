from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen
from database.models import database, Card
from peewee import DatabaseError
from notification import Notification

class CardAddScreen(Notification, Screen):
    """Экран просмотра и добавления банковских карт"""

    def on_pre_enter(self, *args):
        """При открытии экрана загружает список карт"""
        self.load_card()

    def load_card(self):
            try:
                user = App.get_running_app().current_user
                with database.connection_context():
                    # Выбираем только карты текущего пользователя
                    cards = Card.select().where(Card.user == user).order_by(Card.id)

                    # Очищаем таблицу перед повторным заполнением
                    table = self.ids.table
                    table.clear_widgets()
                    for card in cards:
                        table.add_widget(Label(text=str(card.id)))
                        table.add_widget(Label(text=str(card.card_name)))
            except DatabaseError:
                self.show_error("Не удалось загрузить карты")


    def card_add(self):
        """Проверяет название карты и сохраняет новую запись"""
        user = App.get_running_app().current_user
            
        if user is None:
            self.manager.current = "login"
            return

        card_name = self.ids.card.text.strip()
        user_id = user.id

        if not card_name:
            self.show_warning("Ошибка", "Введите название карты")
            return

        if len(card_name) > 100:
            self.show_warning("Ошибка", "Название карты не должно превышать 100 символов")
            return
        
        try:
            with database.connection_context():
                # Привязываем новую карту к текущему пользователю
                Card.create(
                    card_name = card_name,
                    user_id = user_id)
            self.ids.card.text = ""

            self.manager.current = "account"
        except DatabaseError:
            self.show_error("Не удалось сохранить данные")

        