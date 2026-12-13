import kivy
from kivy.app import App
from kivy.lang import Builder
from kivy.core.window import Window

# Dark theme background
Window.clearcolor = (0.1, 0.1, 0.1, 1)

KV = '''
#:import dp kivy.metrics.dp

BoxLayout:
    orientation: 'vertical'
    padding: dp(20)
    spacing: dp(15)

    Label:
        text: 'Tip Calculator & Bill Splitter'
        font_size: dp(32)
        size_hint_y: None
        height: dp(50)
        color: 1, 1, 1, 1

    TextInput:
        id: bill_input
        hint_text: 'Total Bill Amount'
        font_size: dp(24)
        size_hint_y: None
        height: dp(70)
        background_normal: ''
        background_color: 0.2, 0.2, 0.2, 1
        foreground_color: 1, 1, 1, 1
        cursor_color: 1, 1, 1, 1
        multiline: False
        halign: 'center'
        input_filter: 'float'

    TextInput:
        id: tip_input
        hint_text: 'Tip % (e.g., 15)'
        font_size: dp(24)
        size_hint_y: None
        height: dp(70)
        background_normal: ''
        background_color: 0.2, 0.2, 0.2, 1
        foreground_color: 1, 1, 1, 1
        cursor_color: 1, 1, 1, 1
        multiline: False
        halign: 'center'
        input_filter: 'int'

    TextInput:
        id: people_input
        hint_text: 'Number of People'
        font_size: dp(24)
        size_hint_y: None
        height: dp(70)
        background_normal: ''
        background_color: 0.2, 0.2, 0.2, 1
        foreground_color: 1, 1, 1, 1
        cursor_color: 1, 1, 1, 1
        multiline: False
        halign: 'center'
        input_filter: 'int'

    Button:
        text: 'CALCULATE'
        font_size: dp(24)
        size_hint_y: None
        height: dp(70)
        background_normal: ''
        background_color: 0.3, 0.3, 0.3, 1
        color: 1, 1, 1, 1
        on_release: app.calculate()

    BoxLayout:
        orientation: 'vertical'
        size_hint_y: None
        height: dp(150)
        spacing: dp(10)

        Label:
            id: tip_amount_label
            text: 'Tip Amount: $0.00'
            font_size: dp(24)
            color: 1, 1, 1, 1

        Label:
            id: total_per_person_label
            text: 'Total per Person: $0.00'
            font_size: dp(24)
            color: 1, 1, 1, 1
'''

class TipSplitterApp(App):
    def build(self):
        return Builder.load_string(KV)

    def calculate(self):
        try:
            bill = float(self.root.ids.bill_input.text or 0)
            tip_percent = float(self.root.ids.tip_input.text or 0) / 100
            people = int(self.root.ids.people_input.text or 1)
            if people <= 0:
                people = 1
        except Exception:
            return

        tip_amount = bill * tip_percent
        total = bill + tip_amount
        per_person = total / people

        self.root.ids.tip_amount_label.text = f'Tip Amount: ${tip_amount:,.2f}'
        self.root.ids.total_per_person_label.text = f'Total per Person: ${per_person:,.2f}'

if __name__ == '__main__':
    TipSplitterApp().run()