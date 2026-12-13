import kivy
from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.popup import Popup
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

kivy.require('2.0.0')

KV = '''
#:import dp kivy.metrics.dp

<DarkLabel@Label>:
    color: 1, 1, 1, 1
    font_size: '20sp'

<DarkButton@Button>:
    background_normal: ''
    background_color: .2, .2, .2, 1
    color: 1, 1, 1, 1
    font_size: '22sp'
    size_hint_y: None
    height: dp(60)

<MainScreen>:
    orientation: 'vertical'
    padding: dp(20)
    spacing: dp(20)
    canvas.before:
        Color:
            rgba: .1, .1, .1, 1
        Rectangle:
            pos: self.pos
            size: self.size

    DarkLabel:
        text: 'Tip Calculator & Bill Splitter'
        font_size: '28sp'
        size_hint_y: None
        height: self.texture_size[1]

    GridLayout:
        cols: 2
        row_force_default: True
        row_default_height: dp(50)
        spacing: dp(10)

        DarkLabel:
            text: 'Bill Amount ($):'
        TextInput:
            id: bill_input
            hint_text: 'e.g., 123.45'
            multiline: False
            input_filter: 'float'
            background_color: .2, .2, .2, 1
            foreground_color: 1,1,1,1
            font_size: '20sp'

        DarkLabel:
            text: 'Number of People:'
        TextInput:
            id: people_input
            hint_text: 'e.g., 4'
            multiline: False
            input_filter: 'int'
            background_color: .2, .2, .2, 1
            foreground_color: 1,1,1,1
            font_size: '20sp'

        DarkLabel:
            text: 'Tip %:'
        TextInput:
            id: tip_input
            hint_text: 'e.g., 15'
            multiline: False
            input_filter: 'int'
            background_color: .2, .2, .2, 1
            foreground_color: 1,1,1,1
            font_size: '20sp'

    GridLayout:
        cols: 4
        size_hint_y: None
        height: dp(70)
        spacing: dp(10)

        DarkButton:
            text: '10%'
            on_release: root.set_tip(10)
        DarkButton:
            text: '15%'
            on_release: root.set_tip(15)
        DarkButton:
            text: '20%'
            on_release: root.set_tip(20)
        DarkButton:
            text: 'Custom'
            on_release: root.open_custom_tip()

    DarkButton:
        text: 'Calculate'
        size_hint_y: None
        height: dp(70)
        on_release: root.calculate()

    BoxLayout:
        orientation: 'vertical'
        size_hint_y: None
        height: dp(150)
        spacing: dp(10)

        DarkLabel:
            id: tip_amount_label
            text: ''
        DarkLabel:
            id: total_amount_label
            text: ''
        DarkLabel:
            id: per_person_label
            text: ''
'''

class MainScreen(BoxLayout):
    def set_tip(self, percent):
        self.ids.tip_input.text = str(percent)

    def open_custom_tip(self):
        content = BoxLayout(orientation='vertical', padding=10, spacing=10)
        tip_input = TextInput(
            hint_text='Enter tip %',
            multiline=False,
            input_filter='int',
            font_size='20sp',
            background_color=(.2, .2, .2, 1),
            foreground_color=(1, 1, 1, 1)
        )
        ok_btn = Button(
            text='OK',
            size_hint_y=None,
            height=40,
            background_normal='',
            background_color=(.2, .2, .2, 1),
            color=(1, 1, 1, 1)
        )
        content.add_widget(tip_input)
        content.add_widget(ok_btn)

        popup = Popup(title='Custom Tip', content=content,
                      size_hint=(.8, .4), auto_dismiss=False)

        def set_custom(instance):
            if tip_input.text:
                self.ids.tip_input.text = tip_input.text
            popup.dismiss()
        ok_btn.bind(on_release=set_custom)
        popup.open()

    def calculate(self):
        try:
            bill = float(self.ids.bill_input.text)
            people = int(self.ids.people_input.text)
            tip_percent = float(self.ids.tip_input.text)
            if people <= 0:
                raise ValueError
        except Exception:
            self.ids.tip_amount_label.text = '[color=ff3333]Invalid input[/color]'
            self.ids.total_amount_label.text = ''
            self.ids.per_person_label.text = ''
            return

        tip_amount = bill * tip_percent / 100.0
        total = bill + tip_amount
        per_person = total / people

        self.ids.tip_amount_label.text = f'Tip Amount: ${tip_amount:.2f}'
        self.ids.total_amount_label.text = f'Total Amount: ${total:.2f}'
        self.ids.per_person_label.text = f'Per Person: ${per_person:.2f}'

class TipSplitterApp(App):
    def build(self):
        self.title = 'Tip Calculator & Splitter'
        from kivy.core.window import Window
        Window.clearcolor = (.1, .1, .1, 1)
        Builder.load_string(KV)
        return MainScreen()

if __name__ == '__main__':
    TipSplitterApp().run()