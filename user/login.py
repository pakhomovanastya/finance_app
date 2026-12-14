import re
from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen
from database.models import database, UserApp
from argon2.exceptions import VerificationError, InvalidHashError
from kivy.uix.popup import Popup
from peewee import DatabaseError, DoesNotExist
from argon2 import PasswordHasher
from notification import Notification

ph = PasswordHasher()

class LoginScreen(Screen, Notification):
    def login(self):
        email = self.ids.email.text
        password = self.ids.password.text
        try:
            with database.connection_context():
                            user_app = UserApp.get(UserApp.email == email)
                            ph.verify(user_app.password, password)
        except (DoesNotExist, VerificationError):
            self.show_warning("Ошибка авторизации", "Неверная почта или пароль")
            return 
        except (InvalidHashError, DatabaseError):
            self.show_warning("Ошибка авторизации", "Проблема с подключением к базе данных")
            return 
        print("Авторизация успешна")

        App.get_running_app().current_user = user_app
        self.manager.current = "plan"