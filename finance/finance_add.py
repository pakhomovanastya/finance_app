from kivy.app import App
from kivy.uix.screenmanager import Screen
from database.models import database, Finance, Card, Category
from peewee import DatabaseError, DoesNotExist
from notification import Notification
from decimal import Decimal, InvalidOperation

class FinanceAddScreen(Notification, Screen):
    """Экран добавления фактического расхода"""

    def on_pre_enter(self, *args):
        # перед открытием формы загружает карты и категории
        self.load_cards()

    def load_cards(self):
        """Загружает карты пользователя и список категорий"""
        user = App.get_running_app().current_user
        if user is None:
            self.manager.current = "login"
            return
        try:
            with database.connection_context():
                # Загружаем только карты текущего пользователя
                cards = Card.select().where(Card.user == user).order_by(Card.id)
                self.ids.card.values = [card.card_name for card in cards]

                # Загружаем доступные категории расходов
                categories = Category.select()
                self.ids.category.values = [category.name for category in categories]
        except DatabaseError:
            self.show_error("Не удалось загрузить карты")

    def add_finance(self):
        """Проверяет данные формы и сохраняет финансовую операцию"""
        user = App.get_running_app().current_user

        if user is None:
            self.manager.current = "login"
            return

        # Получаем значения из формы
        card_name = self.ids.card.text
        summa = self.ids.summa.text.strip()
        category = self.ids.category.text

        if card_name == "Выберите карту" or not summa or category == "Выберите категорию":
            self.show_error("Заполните все поля")
            return

        # Преобразуем сумму в Decimal, чтобы сохранить точность
        # при работе с денежными значениями.
        try:
            amount = Decimal(summa)
            if not amount.is_finite() or amount <= 0:
                self.show_error("Сумма должна быть больше нуля")
                return
        except InvalidOperation:
            self.show_error("Введите корректную сумму")
            return

        try:
            with database.connection_context():
                # проверяем, что выбранная карта принадлежит пользователю
                card = Card.get(
                    (Card.card_name == card_name) &
                    (Card.user == user))
                
                # Получаем выбранную категорию
                category = Category.get((Category.name == category))

                # Создаём запись о фактическом расходе
                Finance.create(
                    card=card,
                    summa=Decimal(summa.replace(",", ".")),
                    category=category)

            # Очищаем форму после успешного сохранения
            self.ids.card.text = "Выберите карту"
            self.ids.category.text = "Выберите категорию"
            self.ids.summa.text = ""
            self.manager.current = "finance"

        except DoesNotExist:
            self.show_error("Выбранная карта или категория не найдена")

        except DatabaseError:
            self.show_error("Не удалось сохранить данные")