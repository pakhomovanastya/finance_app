import re
from kivy.app import App
from kivy.uix.screenmanager import Screen
from database.models import database
from peewee import IntegrityError, DatabaseError
from kivymd.uix.snackbar import MDSnackbar, MDSnackbarText
from kivy.metrics import dp
from notification import Notification

class AccountScreen(Screen, Notification):
    """Экран личного кабинета пользователя. 
    Позволяет просматривать и изменять личные данные пользователя."""

    def on_pre_enter(self):
        user = App.get_running_app().current_user

        if user is None:
            self.manager.current = "login"
            return

        # Заполняем поля формы данными из базы данных
        self.ids.email.text = user.email
        self.ids.first_name.text = user.first_name
        self.ids.last_name.text = user.last_name
        self.ids.phone_number.text = user.phone_number or ""

    def save_changes(self):
        user = App.get_running_app().current_user

        if user is None:
            self.manager.current = "login"
            return
        email = self.ids.email.text.strip()
        first_name = self.ids.first_name.text.strip()
        last_name = self.ids.last_name.text.strip()
        phone_number = self.ids.phone_number.text.strip()

        if not all([email, first_name, last_name]):
            self.show_warning("Ошибка в заполнении личных данных", "Заполните почту, имя и фамилию")
            return
        
        email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
        if not re.fullmatch(email_pattern, email):
            self.show_warning("Ошибка в заполнении почты", "Введите корректную почту")
            return
        
        if len(first_name) > 100 or len(last_name) > 100:
            self.show_error("Слишком длинное имя или фамилия")
            return
        
        if phone_number:
            phone_pattern = r"^\+?[0-9\s()\-]{7,20}$"

            if not re.fullmatch(phone_pattern, phone_number):
                self.show_warning("Ошибка в заполнении номера телефона","Проверьте номер телефона")
                return

        try:
            with database.connection_context():
                # Обновляем данные текущего пользователя.
                user.email = email
                user.first_name = first_name
                user.last_name = last_name
                user.phone_number = phone_number or None
                user.save()

                MDSnackbar(
                    MDSnackbarText(
                        text="Успешно сохранено"),
                    y=dp(24),
                    pos_hint={"center_x": 0.5},
                    size_hint_x=0.8,
                    background_color="#3FA945",
                    duration=3,
                    radius=[12, 12, 12, 12],
                    size = (dp(300), dp(50))
                ).open()
                
                
        except IntegrityError:
            self.show_warning("Ошибка регистрации", "Не удалось сохранить пользователя")
                    
        except DatabaseError:
            self.show_error("Не удалось подключиться к базе данных")

    def logout(self):
        """Завершает текущую пользовательскую сессию"""

        # Удаляем ссылку на авторизованного пользователя
        App.get_running_app().current_user = None
        self.manager.current = "login"