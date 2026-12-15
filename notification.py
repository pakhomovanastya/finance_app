from kivy.uix.popup import Popup
from kivy.uix.label import Label

class Notification():
    """Общие методы для отображения сообщений пользователю"""
    def show_error(self, message):
        """Показывает пользователю сообщение об ошибке"""
        Popup(
            title= "Ошибка",
            content=Label(text= message),
            size_hint=(0.7, 0.3)).open()

    def show_warning(self, title_war, message):
        """Показывает предупреждение с указанным заголовком"""
        Popup(
            title= title_war,
            content=Label(text= message),
            size_hint=(0.7, 0.3)).open()