from kivy.uix.popup import Popup
from kivy.uix.label import Label

class Notification():
    def show_error(self, message):
        Popup(
            title= "Ошибка",
            content=Label(text= message),
            size_hint=(0.7, 0.3)).open()

    def show_warning(self, title_war, message):
        Popup(
            title= title_war,
            content=Label(text= message),
            size_hint=(0.7, 0.3)).open()