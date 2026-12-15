from kivy.app import App
from kivy.uix.screenmanager import Screen
from database.models import database, UserApp
from argon2.exceptions import VerificationError, InvalidHashError
from peewee import DatabaseError, DoesNotExist
from argon2 import PasswordHasher
from notification import Notification

# объект для проверки хешированных паролей
ph = PasswordHasher()

class LoginScreen(Screen, Notification):
    """Экран авторизации пользователя. 
    Проверяет данные пользователя и выполняет вход в приложение"""

    def login(self):
        email = self.ids.email.text
        password = self.ids.password.text
        try:
            with database.connection_context():
                            user_app = UserApp.get(UserApp.email == email)

                            # Сравниваем введённый пароль с сохранённым хешем
                            ph.verify(user_app.password, password)
        except (DoesNotExist, VerificationError):
            self.show_warning("Ошибка авторизации", "Неверная почта или пароль")
            return 
        except (InvalidHashError, DatabaseError):
            self.show_warning("Ошибка авторизации", "Проблема с подключением к базе данных")
            return 
        print("Авторизация успешна")

        # Сохраняем авторизованного пользователя в основном классе приложения
        App.get_running_app().current_user = user_app
        self.manager.current = "plan"