import kivy
from kivy.app import App
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.properties import StringProperty

# Dark background
Window.clearcolor = (0.07, 0.07, 0.07, 1)

KV = '''
#:import dp kivy.metrics.dp

<LargeButton@Button>:
    font_size: dp(24)
    size_hint_y: None
    height: dp(60)
    background_normal: ''
    background_color: (0.2, 0.2, 0.2, 1)
    color: (1, 1, 1, 1)

<LargeLabel@Label>:
    font_size: dp(22)
    color: (1, 1, 1, 1)

BoxLayout:
    orientation: 'vertical'
    padding: dp(20)
    spacing: dp(15)

    LargeLabel:
        text: "Tip Calculator & Bill Splitter"
        size_hint_y: None
        height: dp(40)
        bold: True
        halign: 'center'
        valign: 'middle'
        text_size: self.size

    GridLayout:
        cols: 2
        row_default_height: dp(50)
        row_force_default: True
        spacing: dp(10)

        LargeLabel:
            text: "Bill Amount ($):"
            halign: 'right'
            valign: 'middle'
            text_size: self.size
        TextInput:
            id: bill_input
            hint_text: "e.g., 123.45"
            multiline: False
            font_size: dp(20)
            background_color: (0.15,0.15,0.15,1)
            foreground_color: (1,1,1,1)
            cursor_color: (1,1,1,1)

        LargeLabel:
            text: "Tip %:"
            halign: 'right'
            valign: 'middle'
            text_size: self.size
        TextInput:
            id: tip_input
            hint_text: "e.g., 15"
            multiline: False
            font_size: dp(20)
            background_color: (0.15,0.15,0.15,1)
            foreground_color: (1,1,1,1)
            cursor_color: (1,1,1,1)

        LargeLabel:
            text: "People:"
            halign: 'right'
            valign: 'middle'
            text_size: self.size
        TextInput:
            id: people_input
            hint_text: "e.g., 3"
            multiline: False
            font_size: dp(20)
            background_color: (0.15,0.15,0.15,1)
            foreground_color: (1,1,1,1)
            cursor_color: (1,1,1,1)

    BoxLayout:
        size_hint_y: None
        height: dp(70)
        spacing: dp(10)

        LargeButton:
            text: "Calculate"
            on_release: app.calculate()
        LargeButton:
            text: "Clear"
            on_release: app.clear_fields()

    GridLayout:
        cols: 1
        row_default_height: dp(40)
        row_force_default: True
        spacing: dp(5)

        LargeLabel:
            id: tip_amount_lbl
            text: "Tip Amount: $0.00"
        LargeLabel:
            id: total_with_tip_lbl
            text: "Total with Tip: $0.00"
        LargeLabel:
            id: per_person_lbl
            text: "Per Person: $0.00"
'''


class TipApp(App):
    def build(self):
        return Builder.load_string(KV)

    def calculate(self):
        try:
            bill = float(self.root.ids.bill_input.text)
            tip_percent = float(self.root.ids.tip_input.text) / 100.0
            people = int(self.root.ids.people_input.text)
            if people <= 0:
                raise ValueError("People must be > 0")
        except Exception:
            self.show_error()
            return

        tip_amount = bill * tip_percent
        total = bill + tip_amount
        per_person = total / people

        self.root.ids.tip_amount_lbl.text = f"Tip Amount: ${tip_amount:,.2f}"
        self.root.ids.total_with_tip_lbl.text = f"Total with Tip: ${total:,.2f}"
        self.root.ids.per_person_lbl.text = f"Per Person: ${per_person:,.2f}"

    def clear_fields(self):
        self.root.ids.bill_input.text = ''
        self.root.ids.tip_input.text = ''
        self.root.ids.people_input.text = ''
        self.root.ids.tip_amount_lbl.text = "Tip Amount: $0.00"
        self.root.ids.total_with_tip_lbl.text = "Total with Tip: $0.00"
        self.root.ids.per_person_lbl.text = "Per Person: $0.00"

    def show_error(self):
        self.root.ids.tip_amount_lbl.text = "Tip Amount: Invalid input"
        self.root.ids.total_with_tip_lbl.text = "Total with Tip: Invalid input"
        self.root.ids.per_person_lbl.text = "Per Person: Invalid input"


if __name__ == '__main__':
    TipApp().run()