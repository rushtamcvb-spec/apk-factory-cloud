import kivy
from kivy.app import App
from kivy.lang import Builder

KV = '''
#:import utils kivy.utils

BoxLayout:
    orientation: 'vertical'
    padding: dp(20)
    spacing: dp(20)
    canvas.before:
        Color:
            rgba: utils.get_color_from_hex('#1e1e1e')
        Rectangle:
            pos: self.pos
            size: self.size

    Label:
        text: 'Tip Calculator & Bill Splitter'
        font_size: '32sp'
        color: 1,1,1,1
        size_hint_y: None
        height: self.texture_size[1]

    GridLayout:
        cols: 2
        row_default_height: dp(50)
        row_force_default: True
        spacing: dp(10)

        Label:
            text: 'Bill Amount ($):'
            halign: 'right'
            valign: 'middle'
            text_size: self.size
            color: 1,1,1,1

        TextInput:
            id: bill_input
            multiline: False
            input_filter: 'float'
            font_size: '24sp'
            background_color: .2,.2,.2,1
            foreground_color: 1,1,1,1
            cursor_color: 1,1,1,1

        Label:
            text: 'Tip %:'
            halign: 'right'
            valign: 'middle'
            text_size: self.size
            color: 1,1,1,1

        TextInput:
            id: tip_input
            multiline: False
            input_filter: 'float'
            font_size: '24sp'
            background_color: .2,.2,.2,1
            foreground_color: 1,1,1,1
            cursor_color: 1,1,1,1

        Label:
            text: 'Number of People:'
            halign: 'right'
            valign: 'middle'
            text_size: self.size
            color: 1,1,1,1

        TextInput:
            id: people_input
            multiline: False
            input_filter: 'int'
            font_size: '24sp'
            background_color: .2,.2,.2,1
            foreground_color: 1,1,1,1
            cursor_color: 1,1,1,1

    BoxLayout:
        size_hint_y: None
        height: dp(60)
        spacing: dp(10)

        Button:
            text: 'Calculate'
            background_normal: ''
            background_color: .25,.25,.25,1
            color: 1,1,1,1
            font_size: '24sp'
            on_release: app.calculate()

        Button:
            text: 'Clear'
            background_normal: ''
            background_color: .25,.25,.25,1
            color: 1,1,1,1
            font_size: '24sp'
            on_release: app.clear_fields()

    Label:
        id: result_label
        text: ''
        markup: True
        halign: 'center'
        valign: 'middle'
        text_size: self.size
        color: 1,1,1,1
        size_hint_y: None
        height: dp(120)
'''

class TipCalculatorApp(App):
    def build(self):
        return Builder.load_string(KV)

    def calculate(self):
        try:
            bill = float(self.root.ids.bill_input.text or 0)
            tip_percent = float(self.root.ids.tip_input.text or 0)
            people = int(self.root.ids.people_input.text or 1)
            if people <= 0:
                people = 1
        except Exception:
            self.root.ids.result_label.text = '[color=ff3333]Invalid input[/color]'
            return

        tip_amount = bill * tip_percent / 100
        total = bill + tip_amount
        per_person = total / people

        self.root.ids.result_label.text = (
            f'[b]Tip:[/b] ${tip_amount:.2f}\\n'
            f'[b]Total with Tip:[/b] ${total:.2f}\\n'
            f'[b]Each Pays:[/b] ${per_person:.2f}'
        )

    def clear_fields(self):
        self.root.ids.bill_input.text = ''
        self.root.ids.tip_input.text = ''
        self.root.ids.people_input.text = ''
        self.root.ids.result_label.text = ''

if __name__ == '__main__':
    TipCalculatorApp().run()