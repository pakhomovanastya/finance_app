from kivy.app import App
from kivy.uix.screenmanager import Screen
from database.models import database, PlanIncome
from peewee import DatabaseError
from notification import Notification
from decimal import Decimal, InvalidOperation

class PlanIncomeAddScreen(Notification, Screen):
    """Экран добавления запланированного дохода"""

    def add_income(self):
        """Проверяет сумму, год и месяц, затем сохраняет доход"""
        user = App.get_running_app().current_user

        if user is None:
            self.manager.current = "login"
            return

        # Получаем данные из формы
        summa = self.ids.summa.text.strip().replace(",", ".")
        year = self.ids.year.text.strip()
        month = self.ids.month.text.strip()

        if not summa or not year or not month:
            self.show_error("Заполните все поля")
            return

        try:
            summa = Decimal(summa)
            if not summa.is_finite() or summa <= 0:
                self.show_error("Сумма должна быть больше нуля")
                return
            if summa != summa.quantize(Decimal("0.01")):
                self.show_error("Укажите не более двух знаков после запятой")
                return
            if summa > Decimal("9999999999.99"):
                self.show_error("Слишком большая сумма")
                return
        except InvalidOperation:
            self.show_error("Введите корректную сумму")
            return

        try:
            year = int(year)
            month = int(month)
        except ValueError:
            self.show_error("Год и месяц должны быть числами")
            return

        if not 2000 <= year <= 2100:
            self.show_error("Введите год от 2000 до 2100")
            return
        if not 1 <= month <= 12:
            self.show_error("Месяц должен быть от 1 до 12")
            return

        try:
            with database.connection_context():
                # Создаём запись о доходе для текущего пользователя
                PlanIncome.create(
                    year = year,
                    summa=int(summa),
                    month = month,
                    user = user)

            # Очищаем поля после успешного сохранения
            self.ids.summa.text = ""
            self.ids.year.text = ""
            self.ids.month.text = ""
            self.manager.current = "finance"

        except DatabaseError:
            self.show_error("Не удалось сохранить данные")