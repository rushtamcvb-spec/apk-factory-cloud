import kivy
from kivy.app import App
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.metrics import dp

# Dark background
Window.clearcolor = (0.1, 0.1, 0.1, 1)

KV = '''
#:import dp kivy.metrics.dp

BoxLayout:
    orientation: 'vertical'
    padding: dp(20)
    spacing: dp(20)

    Label:
        text: "Tip Calculator & Bill Splitter"
        font_size: '32sp'
        color: 1, 1, 1, 1
        size_hint_y: None
        height: self.texture_size[1]

    GridLayout:
        cols: 2
        row_default_height: dp(60)
        row_force_default: True
        spacing: dp(10)

        Label:
            text: "Bill Amount"
            color: 0.8, 0.8, 0.8, 1
            halign: 'right'
            valign: 'middle'
            text_size: self.size
        TextInput:
            id: bill_input
            hint_text: "e.g., 123.45"
            multiline: False
            font_size: '20sp'
            background_normal: ''
            background_color: 0.2,0.2,0.2,1
            foreground_color: 1,1,1,1
            cursor_color: 1,1,1,1

        Label:
            text: "Tip %"
            color: 0.8, 0.8, 0.8, 1
            halign: 'right'
            valign: 'middle'
            text_size: self.size
        TextInput:
            id: tip_input
            hint_text: "e.g., 15"
            multiline: False
            input_filter: 'int'
            font_size: '20sp'
            background_normal: ''
            background_color: 0.2,0.2,0.2,1
            foreground_color: 1,1,1,1
            cursor_color: 1,1,1,1

        Label:
            text: "People"
            color: 0.8, 0.8, 0.8, 1
            halign: 'right'
            valign: 'middle'
            text_size: self.size
        TextInput:
            id: people_input
            hint_text: "e.g., 3"
            multiline: False
            input_filter: 'int'
            font_size: '20sp'
            background_normal: ''
            background_color: 0.2,0.2,0.2,1
            foreground_color: 1,1,1,1
            cursor_color: 1,1,1,1

    Button:
        text: "CALCULATE"
        size_hint_y: None
        height: dp(80)
        font_size: '28sp'
        background_normal: ''
        background_color: 0.3,0.6,0.9,1
        color: 1,1,1,1
        on_release: app.calculate()

    GridLayout:
        cols: 1
        row_default_height: dp(50)
        row_force_default: True
        spacing: dp(5)

        Label:
            id: tip_amount_lbl
            text: "Tip Amount: $0.00"
            font_size: '22sp'
            color: 0.9,0.9,0.9,1
            halign: 'center'
            valign: 'middle'
            text_size: self.size

        Label:
            id: total_per_person_lbl
            text: "Total per Person: $0.00"
            font_size: '22sp'
            color: 0.9,0.9,0.9,1
            halign: 'center'
            valign: 'middle'
            text_size: self.size
'''

class TipSplitterApp(App):
    def build(self):
        return Builder.load_string(KV)

    def calculate(self):
        try:
            bill_text = self.root.ids.bill_input.text.strip()
            bill = float(bill_text) if bill_text else 0.0

            tip_text = self.root.ids.tip_input.text.strip()
            tip_percent = float(tip_text) / 100.0 if tip_text else 0.0

            people_text = self.root.ids.people_input.text.strip()
            people = int(people_text) if people_text else 1
            if people <= 0:
                people = 1
        except ValueError:
            # Invalid numeric entry; ignore calculation
            return

        tip_amount = bill * tip_percent
        total = bill + tip_amount
        per_person = total / people

        self.root.ids.tip_amount_lbl.text = f"Tip Amount: ${tip_amount:,.2f}"
        self.root.ids.total_per_person_lbl.text = f"Total per Person: ${per_person:,.2f}"

if __name__ == '__main__':
    TipSplitterApp().run()