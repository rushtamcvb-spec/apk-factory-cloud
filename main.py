import kivy
from kivy.app import App
from kivy.lang import Builder
from kivy.properties import StringProperty

kivy.require('2.0.0')

KV = '''
#:import dp kivy.metrics.dp

<DarkLabel@Label>:
    color: 1, 1, 1, 1
    font_size: '20sp'

<DarkInput@TextInput>:
    background_color: .15, .15, .15, 1
    foreground_color: 1, 1, 1, 1
    cursor_color: 1, 1, 1, 1
    padding: dp(10), dp(10)
    font_size: '20sp'
    size_hint_y: None
    height: dp(50)
    multiline: False
    write_tab: False

BoxLayout:
    orientation: 'vertical'
    canvas.before:
        Color:
            rgba: .12, .12, .12, 1
        Rectangle:
            pos: self.pos
            size: self.size

    BoxLayout:
        size_hint_y: None
        height: dp(80)
        padding: dp(10)
        spacing: dp(10)
        DarkLabel:
            text: 'Tip Calculator & Bill Splitter'
            bold: True
            font_size: '28sp'
            halign: 'center'
            valign: 'middle'
            text_size: self.size

    GridLayout:
        cols: 2
        row_default_height: dp(60)
        row_force_default: True
        col_default_width: self.width / 2
        padding: dp(20)
        spacing: dp(15)

        DarkLabel:
            text: 'Total Bill ($):'
        DarkInput:
            id: bill_input
            hint_text: 'e.g., 123.45'

        DarkLabel:
            text: 'Tip %:'
        DarkInput:
            id: tip_input
            hint_text: 'e.g., 15'

        DarkLabel:
            text: 'People:'
        DarkInput:
            id: people_input
            hint_text: 'e.g., 3'

        Widget:
        Button:
            text: 'Calculate'
            size_hint_y: None
            height: dp(70)
            background_normal: ''
            background_color: .25, .5, .9, 1
            font_size: '22sp'
            on_release: app.calculate()

        Button:
            text: 'Clear'
            size_hint_y: None
            height: dp(70)
            background_normal: ''
            background_color: .8, .2, .2, 1
            font_size: '22sp'
            on_release: app.clear_fields()

    BoxLayout:
        orientation: 'vertical'
        size_hint_y: None
        height: dp(180)
        padding: dp(20)
        spacing: dp(10)

        DarkLabel:
            text: root.tip_amount
            font_size: '24sp'
            halign: 'center'
            valign: 'middle'
            text_size: self.size

        DarkLabel:
            text: root.total_per_person
            font_size: '24sp'
            halign: 'center'
            valign: 'middle'
            text_size: self.size
'''

class TipCalculatorApp(App):
    tip_amount = StringProperty('Tip Amount: $0.00')
    total_per_person = StringProperty('Each Person Pays: $0.00')

    def build(self):
        return Builder.load_string(KV)

    def calculate(self):
        try:
            bill = float(self.root.ids.bill_input.text)
            tip_percent = float(self.root.ids.tip_input.text) / 100.0
            people = int(self.root.ids.people_input.text)
            if people <= 0:
                raise ValueError
        except Exception:
            self.tip_amount = 'Invalid input!'
            self.total_per_person = ''
            return

        tip = bill * tip_percent
        total = bill + tip
        per_person = total / people

        self.tip_amount = f'Tip Amount: ${tip:.2f}'
        self.total_per_person = f'Each Person Pays: ${per_person:.2f}'

    def clear_fields(self):
        self.root.ids.bill_input.text = ''
        self.root.ids.tip_input.text = ''
        self.root.ids.people_input.text = ''
        self.tip_amount = 'Tip Amount: $0.00'
        self.total_per_person = 'Each Person Pays: $0.00'

if __name__ == '__main__':
    TipCalculatorApp().run()