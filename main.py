import kivy
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.properties import StringProperty, NumericProperty

kivy.require('2.0.0')
Window.clearcolor = (0.12, 0.12, 0.12, 1)  # dark background


class TipCalculator(BoxLayout):
    bill = NumericProperty(0.0)
    tip_percent = NumericProperty(15.0)
    people = NumericProperty(1)

    tip_amount = StringProperty("0.00")
    total_amount = StringProperty("0.00")
    per_person = StringProperty("0.00")

    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', padding=20, spacing=20, **kwargs)

        # --- Input fields ---
        input_grid = GridLayout(cols=2, row_force_default=True, row_default_height=60, spacing=10, size_hint_y=None)
        input_grid.bind(minimum_height=input_grid.setter('height'))

        # Bill
        input_grid.add_widget(Label(text='Bill Amount ($):', color=(1, 1, 1, 1), font_size='20sp', halign='right'))
        self.bill_input = TextInput(text='0.00', multiline=False, input_filter='float',
                                    font_size='20sp', background_color=(0.2, 0.2, 0.2, 1),
                                    foreground_color=(1, 1, 1, 1))
        input_grid.add_widget(self.bill_input)

        # Tip %
        input_grid.add_widget(Label(text='Tip %:', color=(1, 1, 1, 1), font_size='20sp', halign='right'))
        self.tip_input = TextInput(text='15', multiline=False, input_filter='int',
                                   font_size='20sp', background_color=(0.2, 0.2, 0.2, 1),
                                   foreground_color=(1, 1, 1, 1))
        input_grid.add_widget(self.tip_input)

        # People
        input_grid.add_widget(Label(text='Number of People:', color=(1, 1, 1, 1), font_size='20sp', halign='right'))
        self.people_input = TextInput(text='1', multiline=False, input_filter='int',
                                      font_size='20sp', background_color=(0.2, 0.2, 0.2, 1),
                                      foreground_color=(1, 1, 1, 1))
        input_grid.add_widget(self.people_input)

        self.add_widget(input_grid)

        # --- Result display ---
        result_grid = GridLayout(cols=2, row_force_default=True, row_default_height=50, spacing=10, size_hint_y=None)
        result_grid.bind(minimum_height=result_grid.setter('height'))

        result_grid.add_widget(Label(text='Tip Amount ($):', color=(0.8, 0.8, 0.8, 1), font_size='18sp'))
        self.tip_label = Label(text=self.tip_amount, color=(1, 1, 1, 1), font_size='18sp')
        result_grid.add_widget(self.tip_label)

        result_grid.add_widget(Label(text='Total Amount ($):', color=(0.8, 0.8, 0.8, 1), font_size='18sp'))
        self.total_label = Label(text=self.total_amount, color=(1, 1, 1, 1), font_size='18sp')
        result_grid.add_widget(self.total_label)

        result_grid.add_widget(Label(text='Per Person ($):', color=(0.8, 0.8, 0.8, 1), font_size='18sp'))
        self.per_person_label = Label(text=self.per_person, color=(1, 1, 1, 1), font_size='18sp')
        result_grid.add_widget(self.per_person_label)

        self.add_widget(result_grid)

        # --- Buttons ---
        button_grid = GridLayout(cols=2, spacing=20, size_hint_y=None, height=100)

        calc_btn = Button(text='Calculate',
                          background_normal='',
                          background_color=(0.25, 0.5, 0.9, 1),
                          color=(1, 1, 1, 1),
                          font_size='22sp')
        calc_btn.bind(on_release=self.calculate)
        button_grid.add_widget(calc_btn)

        reset_btn = Button(text='Reset',
                           background_normal='',
                           background_color=(0.6, 0.2, 0.2, 1),
                           color=(1, 1, 1, 1),
                           font_size='22sp')
        reset_btn.bind(on_release=self.reset_fields)
        button_grid.add_widget(reset_btn)

        self.add_widget(button_grid)

    def calculate(self, *args):
        try:
            self.bill = float(self.bill_input.text)
        except ValueError:
            self.bill = 0.0
        try:
            self.tip_percent = float(self.tip_input.text)
        except ValueError:
            self.tip_percent = 0.0
        try:
            self.people = int(self.people_input.text)
            if self.people <= 0:
                self.people = 1
        except ValueError:
            self.people = 1

        tip = self.bill * (self.tip_percent / 100.0)
        total = self.bill + tip
        per_person = total / self.people

        self.tip_amount = f"{tip:.2f}"
        self.total_amount = f"{total:.2f}"
        self.per_person = f"{per_person:.2f}"

        self.tip_label.text = self.tip_amount
        self.total_label.text = self.total_amount
        self.per_person_label.text = self.per_person

    def reset_fields(self, *args):
        self.bill_input.text = "0.00"
        self.tip_input.text = "15"
        self.people_input.text = "1"
        self.tip_label.text = "0.00"
        self.total_label.text = "0.00"
        self.per_person_label.text = "0.00"


class TipApp(App):
    def build(self):
        return TipCalculator()


if __name__ == '__main__':
    TipApp().run()