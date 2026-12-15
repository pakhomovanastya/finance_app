from kivy.app import App
from kivy.uix.screenmanager import Screen
from database.models import database, Expense, Category
from peewee import DatabaseError, DoesNotExist
from notification import Notification

class PlanAddExpenseScreen(Screen, Notification):
    """Экран добавления нового запланированного расхода"""

    expense_id = None
    def on_pre_enter(self, *args):
        """При открытии формы загружает доступные категории"""
        self.load_categories()

    def load_categories(self):
        try:
            with database.connection_context():
                categories = Category.select().order_by(Category.priority)
                # Передаём названия категорий в Spinner
                self.ids.category_id.values = [category.name for category in categories]
        except DatabaseError:
            self.show_error("Не удалось загрузить категории")

    def add_expense(self):
        """Проверяет введённые данные и создаёт план расхода"""
        user = App.get_running_app().current_user
        
        if user is None:
            self.manager.current = "login"
            return

        # Получаем данные из полей формы
        name = self.ids.name.text.strip()
        summa = self.ids.summa.text.strip()
        category_name = self.ids.category_id.text.strip()
        year = self.ids.year.text.strip()
        month = self.ids.month.text.strip()

        if not name or not summa or category_name == "Выберите категорию":
            self.show_error("Заполните все поля")
            return

        try:
            summa = float(summa)
            year = int(year)
            month = int(month)

            if summa <= 0:
                self.show_error("Стоимость должна быть больше нуля")
                return

            if year < 2000 or year > 2100:
                self.show_error("Проверьте введённый год")
                return

            if month < 1 or month > 12:
                self.show_error("Месяц должен быть от 1 до 12")
                return
        except (ValueError, TypeError):
            self.show_error("Проверьте правильность введённых данных")
            return

        try:
            with database.connection_context():
                category = Category.get(Category.name == category_name)

                # если указан ID, обновляем существующую запись. в обычном режиме создания expense_id равен None
                if self.expense_id is not None:
                    expense = Expense.get(
                        (Expense.id == self.expense_id) &
                        (Expense.user == user))
                    expense.name = name
                    expense.summa = summa
                    expense.category = category
                    expense.year = year
                    expense.month = month
                    expense.save()
                else:
                    # Создаём новый план расхода
                    Expense.create(
                        name=name,
                        summa=summa,
                        category=category,
                        year=year,
                        month=month,
                        user=user)

            # Очищаем поля после успешного сохранения
            self.ids.name.text = ""
            self.ids.summa.text = ""
            self.ids.category_id.text = "Выберите категорию"
            self.ids.year.text = ""
            self.ids.month.text = ""

            self.manager.current = "plan"
            self.expense_id = None

        except DoesNotExist:
            self.show_error("Выбранная категория не найдена")

        except DatabaseError:
            self.show_error("Не удалось сохранить расход")