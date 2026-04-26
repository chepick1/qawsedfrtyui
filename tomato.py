from turtle import Screen

from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.screenmanager import ScreenManager, Screen


class MenuScreen(Screen):
    def __init__(self, **kw):
        super(MenuScreen,self).__init__(**kw)
        self.box = BoxLayout(orientation="horizontal")
        self.box.add_widget(Button(text='мику',on_press=lambda x: set_screen('left_screen')))
        self.box.add_widget(Button(text='тето',on_press=lambda x: set_screen('right_screen')))
        self.add_widget(self.box)

class Left(Screen):
    def __init__(self, **kw):
        super(Left,self).__init__(**kw)
        self.box = BoxLayout(orientation="horizontal")
        back = Button(text='назад в меню',on_press=lambda x: set_screen('menu'))
        self.image = Image(source='miky.jpg')
        self.box.add_widget(back)
        self.box.add_widget(self.image)
        self.add_widget(self.box)

class Right(Screen):
    def __init__(self, **kw):
        super(Right,self).__init__(**kw)
        self.box = BoxLayout(orientation="horizontal")
        back = Button(text='назад в меню',on_press=lambda x: set_screen('menu'))
        self.image = Image(source='teto.jpg')
        self.box.add_widget(back)
        self.box.add_widget(self.image)
        self.add_widget(self.box)

def set_screen(screen):
    sm.current = screen

sm = ScreenManager()
sm.add_widget(MenuScreen(name='menu'))
sm.add_widget(Left(name='left_screen'))
sm.add_widget(Right(name='right_screen'))

class MainApp(App):
    def build(self):
        return sm
MainApp().run()









