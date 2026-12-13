import kivy
from kivy.app import App
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.properties import ObjectProperty

# Dark background
Window.clearcolor = (0.12, 0.12, 0.12, 1)

KV = '''
#:import dp kivy.metrics.dp

<DarkButton@Button>:
    background_normal: ''
    background_color: 0.25, 0.25, 0.25, 1
    color: 1, 1, 1, 1
    font_size: dp(24)
    size_hint_y: None
    height: dp(60)

<DarkLabel@Label>:
    color: 1, 1, 1, 1
    font_size: dp(20)

BoxLayout:
    orientation: 'vertical'
    padding: dp(20)
    spacing: dp(20)

    DarkLabel:
        text: 'Tip Calculator & Bill Splitter'
        font_size: dp(32)
        size_hint_y: None
        height: self.texture_size[1]

    GridLayout:
        cols: 2
        row_default_height: dp(50)
        row_force_default: True
        spacing: dp(10)

        DarkLabel:
            text: 'Bill Amount ($):'
            halign: 'right'
            valign: 'middle'
            text_size: self.size

        TextInput:
            id: bill_input
            multiline: False
            input_filter: 'float'
            font_size: dp(24)
            background_color: 0.2,0.2,0.2,1
            foreground_color: 1,1,1,1
            cursor_color: 1,1,1,1

        DarkLabel:
            text: 'Tip %:'
            halign: 'right'
            valign: 'middle'
            text_size: self.size

        TextInput:
            id: tip_input
            multiline: False
            input_filter: 'float'
            font_size: dp(24)
            background_color: 0.2,0.2,0.2,1
            foreground_color: 1,1,1,1
            cursor_color: 1,1,1,1

        DarkLabel:
            text: 'Number of People:'
            halign: 'right'
            valign: 'middle'
            text_size: self.size

        TextInput:
            id: people_input
            multiline: False
            input_filter: 'int'
            font_size: dp(24)
            background_color: 0.2,0.2,0.2,1
            foreground_color: 1,1,1,1
            cursor_color: 1,1,1,1

    GridLayout:
        cols: 2
        spacing: dp(10)
        size_hint_y: None
        height: dp(70)

        DarkButton:
            text: 'Calculate'
            on_release: app.calculate()

        DarkButton:
            text: 'Clear'
            on_release: app.clear_fields()

    DarkLabel:
        id: result_label
        text: ''
        halign: 'center'
        valign: 'middle'
        text_size: self.size
        size_hint_y: None
        height: dp(120)
'''

class TipCalculatorApp(App):
    bill_input = ObjectProperty(None)
    tip_input = ObjectProperty(None)
    people_input = ObjectProperty(None)
    result_label = ObjectProperty(None)

    def build(self):
        return Builder.load_string(KV)

    def calculate(self):
        try:
            bill = float(self.root.ids.bill_input.text or 0)
            tip_percent = float(self.root.ids.tip_input.text or 0)
            people = int(self.root.ids.people_input.text or 1)
            if people <= 0:
                people = 1
        except ValueError:
            self.root.ids.result_label.text = '[color=ff3333]Invalid input[/color]'
            return

        tip_amount = bill * tip_percent / 100
        total = bill + tip_amount
        per_person = total / people

        self.root.ids.result_label.text = (
            f'[b]Tip:[/b] ${tip_amount:.2f}\n'
            f'[b]Total with Tip:[/b] ${total:.2f}\n'
            f'[b]Each Pays:[/b] ${per_person:.2f}'
        )

    def clear_fields(self):
        self.root.ids.bill_input.text = ''
        self.root.ids.tip_input.text = ''
        self.root.ids.people_input.text = ''
        self.root.ids.result_label.text = ''

if __name__ == '__main__':
    TipCalculatorApp().run()