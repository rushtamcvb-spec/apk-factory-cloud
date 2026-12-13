import kivy
kivy.require('2.0.0')  # ensure compatible Kivy version

from kivy.app import App
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.properties import StringProperty
from kivy.uix.boxlayout import BoxLayout

# Dark mode background
Window.clearcolor = (0.1, 0.1, 0.1, 1)

KV = '''
#:import dp kivy.metrics.dp

<CalculatorScreen>:
    orientation: 'vertical'
    padding: dp(20)
    spacing: dp(20)

    BoxLayout:
        size_hint_y: None
        height: dp(60)
        Label:
            text: "Bill Amount"
            color: 1,1,1,1
            font_size: dp(24)
            size_hint_x: .4
            halign: 'right'
            valign: 'middle'
            text_size: self.size
        TextInput:
            id: bill_input
            hint_text: "e.g., 123.45"
            multiline: False
            input_filter: 'float'
            font_size: dp(24)
            background_color: .2, .2, .2, 1
            foreground_color: 1,1,1,1
            cursor_color: 1,1,1,1
            size_hint_x: .6

    BoxLayout:
        size_hint_y: None
        height: dp(60)
        Label:
            text: "Tip %"
            color: 1,1,1,1
            font_size: dp(24)
            size_hint_x: .4
            halign: 'right'
            valign: 'middle'
            text_size: self.size
        TextInput:
            id: tip_input
            hint_text: "e.g., 15"
            multiline: False
            input_filter: 'int'
            font_size: dp(24)
            background_color: .2, .2, .2, 1
            foreground_color: 1,1,1,1
            cursor_color: 1,1,1,1
            size_hint_x: .6

    BoxLayout:
        size_hint_y: None
        height: dp(60)
        Label:
            text: "People"
            color: 1,1,1,1
            font_size: dp(24)
            size_hint_x: .4
            halign: 'right'
            valign: 'middle'
            text_size: self.size
        TextInput:
            id: people_input
            hint_text: "e.g., 3"
            multiline: False
            input_filter: 'int'
            font_size: dp(24)
            background_color: .2, .2, .2, 1
            foreground_color: 1,1,1,1
            cursor_color: 1,1,1,1
            size_hint_x: .6

    Button:
        text: "Calculate"
        size_hint_y: None
        height: dp(80)
        font_size: dp(32)
        background_normal: ''
        background_color: .3, .6, .9, 1
        on_release: root.calculate()

    BoxLayout:
        orientation: 'vertical'
        size_hint_y: None
        height: dp(150)
        spacing: dp(10)

        Label:
            text: root.tip_amount_text
            color: 1,1,1,1
            font_size: dp(28)
            halign: 'center'
            valign: 'middle'
            text_size: self.size

        Label:
            text: root.total_per_person_text
            color: 1,1,1,1
            font_size: dp(28)
            halign: 'center'
            valign: 'middle'
            text_size: self.size
'''

class CalculatorScreen(BoxLayout):
    tip_amount_text = StringProperty("Tip: $0.00")
    total_per_person_text = StringProperty("Each Pays: $0.00")

    def calculate(self):
        try:
            bill = float(self.ids.bill_input.text or 0)
            tip_percent = float(self.ids.tip_input.text or 0) / 100.0
            people = int(self.ids.people_input.text or 1)
            if people <= 0:
                people = 1
        except ValueError:
            self.tip_amount_text = "Invalid input!"
            self.total_per_person_text = ""
            return

        tip_amount = bill * tip_percent
        total = bill + tip_amount
        per_person = total / people

        self.tip_amount_text = f"Tip: ${tip_amount:,.2f}"
        self.total_per_person_text = f"Each Pays: ${per_person:,.2f}"

class TipSplitterApp(App):
    def build(self):
        Builder.load_string(KV)
        return CalculatorScreen()

if __name__ == '__main__':
    TipSplitterApp().run()