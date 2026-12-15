from kivy.app import App
from kivy.uix.screenmanager import Screen
from database.models import database, Expense, Category
from peewee import DatabaseError, DoesNotExist
from notification import Notification

class PlanEditExpenseScreen(Screen, Notification):
    """Экран редактирования ранее созданного запланированного расхода"""
    
    # id записи, которую необходимо отредактировать
    expense_id = None
    def on_pre_enter(self, *args):
        self.load_categories()
        if self.expense_id is not None:
            self.load_expense()

    def load_categories(self):
        """Заполняет выпадающий список категориями расходов"""
        try:
            with database.connection_context():
                categories = Category.select().order_by(Category.priority)
                self.ids.category_id.values = [category.name for category in categories]
        except DatabaseError:
            self.show_error("Не удалось загрузить категории")

    def load_expense(self):
        """Находит расход и отображает его данные в полях формы"""

        user = App.get_running_app().current_user
        try:
            with database.connection_context():
                # получаем запись расходов текущего пользователя
                expense = Expense.get(
                    (Expense.id == self.expense_id) &
                    (Expense.user == user))
                # заполняем форму текущими значениями записи
                self.ids.name.text = expense.name
                self.ids.summa.text = str(expense.summa)
                self.ids.category_id.text = expense.category.name
                self.ids.year.text = str(expense.year)
                self.ids.month.text = str(expense.month)
        except DoesNotExist:
            self.show_error("Расход не найден")
        except DatabaseError:
            self.show_error("Не удалось загрузить расход")

    def update_expanse(self):
        """Проверяет и сохраняет изменения выбранного расхода."""

        user = App.get_running_app().current_user

        if user is None:
            self.manager.current = "login"
            return

        # Получаем значения полей формы.
        name = self.ids.name.text.strip()
        summa = self.ids.summa.text.strip().replace(",", ".")
        category_name = self.ids.category_id.text.strip()
        year = self.ids.year.text.strip()
        month = self.ids.month.text.strip()

        if (
            not name or
            not summa or
            not year or
            not month or
            category_name == "Выберите категорию"
        ):
            self.show_error("Заполните все поля")
            return

        try:
            # Преобразуем значения в нужные типы.
            summa = float(summa)
            year = int(year)
            month = int(month)

            if summa <= 0:
                self.show_error("Стоимость должна быть больше нуля")
                return

            if not 2000 <= year <= 2100:
                self.show_error("Проверьте введённый год")
                return

            if not 1 <= month <= 12:
                self.show_error("Месяц должен быть от 1 до 12")
                return

            with database.connection_context():
                # Проверяем принадлежность записи текущему пользователю.
                expense = Expense.get(
                    (Expense.id == self.expense_id) &
                    (Expense.user == user)
                )

                category = Category.get(
                    Category.name == category_name
                )

                # Обновляем значения и сохраняем запись.
                expense.name = name
                expense.summa = summa
                expense.category = category
                expense.year = year
                expense.month = month
                expense.save()

            self.manager.current = "plan"

        except DoesNotExist:
            self.show_error("Расход или категория не найдены")

        except (ValueError, TypeError):
            self.show_error("Проверьте правильность введённых данных")

        except DatabaseError:
            self.show_error("Не удалось изменить расход")


