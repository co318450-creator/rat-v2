from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button

class PyronApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        layout.add_widget(Label(text='PYRON', font_size=50, bold=True))
        layout.add_widget(Label(text='Base App Berhasil Jalan!', font_size=20))
        btn = Button(text='GAS!', size_hint=(1, 0.3))
        layout.add_widget(btn)
        return layout

if __name__ == '__main__':
    PyronApp().run()
