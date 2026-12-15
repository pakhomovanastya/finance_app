import re
from kivy.metrics import dp
from kivy.uix.screenmanager import Screen
from database.models import database, UserApp
from argon2 import PasswordHasher
from peewee import IntegrityError, DatabaseError
from kivymd.uix.snackbar import MDSnackbar, MDSnackbarText
from kivy.clock import Clock
from notification import Notification

# для безопасного хеширования паролей
ph = PasswordHasher()

class RegistrationScreen(Screen, Notification):
    """Экран регистрации нового пользователя. 
    Проверяет регистрационные данные и создаёт нового пользователя."""

    def register(self):
        # Получаем значения из полей формы
        email = self.ids.email.text
        first_name = self.ids.first_name.text
        last_name = self.ids.last_name.text
        phone_number = self.ids.phone_number.text
        password = self.ids.password.text

        if not all([email,first_name, last_name, phone_number, password]):
            self.show_warning("Ошибка регистрации", "Незаполнены все поля")
            return 
        
        email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

        if not re.fullmatch(email_pattern, email):
            self.show_warning("Ошибка регистрации", "Введите корректную почту")
            return

        if len(first_name) > 100 or len(last_name) > 100:
            self.show_warning("Ошибка регистрации", "Слишком длинное имя или фамилия")
            return

        if phone_number:
            phone_pattern = r"^\+?[0-9\s()\-]{7,20}$"

        if not re.fullmatch(phone_pattern, phone_number):
            self.show_warning("Ошибка регистрации", "Проверьте номер телефона")
            return

        if len(password) < 8:
            self.show_warning("Ошибка регистрации", "Пароль должен содержать минимум 8 символов")
            return
             
        print("Данные прошли проверку")

        try:
            with database.connection_context():
                # Создаём пользователя. Пароль сохраняется в виде хеша, сформированного библиотекой Argon2
                user_app = UserApp.create(
                    email=email,
                    first_name=first_name, 
                    last_name=last_name, 
                    phone_number=phone_number, 
                    password=ph.hash(password))
                
                MDSnackbar(
                    MDSnackbarText(
                        text="Успешная регистрация"),
                    y=dp(24),
                    pos_hint={"center_x": 0.5},
                    size_hint_x=0.8,
                    background_color="#3FA945",
                    duration=3,
                    radius=[12, 12, 12, 12],
                    size = (dp(300), dp(50))
                ).open()

                # Через три секунды возвращаем пользователя на экран входа
                Clock.schedule_once(lambda dt: setattr(self.manager, "current", "login"), 3)

        except IntegrityError:
            self.show_warning("Ошибка регистрации", "Не удалось сохранить пользователя")       
        except DatabaseError:
            self.show_warning("Ошибка регистрации", "Не удалось подключиться к базе данных")