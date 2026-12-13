# Environment tweaks to avoid libffi build issues in pythonforandroid
import os
os.environ.setdefault('PYTHON_FOR_ANDROID_DISABLE_LIBFFI', '1')
os.environ.setdefault('PYTHONFORANDROID_DISABLE_LIBFFI', '1')

import kivy
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.properties import StringProperty

kivy.require('2.0.0')


class CalculatorScreen(BoxLayout):
    result_text = StringProperty("")

    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', padding=20, spacing=20, **kwargs)

        # Input fields
        self.inputs = GridLayout(cols=2,
                                 row_force_default=True,
                                 row_default_height=60,
                                 spacing=10,
                                 size_hint_y=None)
        self.inputs.bind(minimum_height=self.inputs.setter('height'))

        self._add_field("Bill Amount ($):", "bill")
        self._add_field("Tip %:", "tip")
        self._add_field("People:", "people")

        self.add_widget(self.inputs)

        # Calculate button
        calc_btn = Button(text="CALCULATE",
                          size_hint_y=None,
                          height=80,
                          background_normal='',
                          background_color=(0.2, 0.6, 0.9, 1),
                          color=(1, 1, 1, 1),
                          font_size='24sp')
        calc_btn.bind(on_release=self.calculate)
        self.add_widget(calc_btn)

        # Result label
        self.result_label = Label(text=self.result_text,
                                  halign='center',
                                  valign='middle',
                                  color=(1, 1, 1, 1),
                                  font_size='22sp')
        self.result_label.bind(texture_size=self.result_label.setter('size'))
        self.add_widget(self.result_label)

    def _add_field(self, label_text, attr_name):
        lbl = Label(text=label_text,
                    halign='right',
                    valign='middle',
                    color=(1, 1, 1, 1),
                    font_size='20sp')
        lbl.bind(size=lbl.setter('text_size'))
        ti = TextInput(multiline=False,
                       input_filter='float',
                       font_size='20sp',
                       background_normal='',
                       background_color=(0.15, 0.15, 0.15, 1),
                       foreground_color=(1, 1, 1, 1),
                       cursor_color=(1, 1, 1, 1))
        setattr(self, f"{attr_name}_input", ti)
        self.inputs.add_widget(lbl)
        self.inputs.add_widget(ti)

    def calculate(self, *args):
        try:
            bill = float(self.bill_input.text)
            tip_percent = float(self.tip_input.text) / 100.0
            people = int(float(self.people_input.text))
            if people <= 0:
                raise ValueError
        except Exception:
            self.result_label.text = "[color=ff3333]Invalid input[/color]"
            self.result_label.markup = True
            return

        tip_amount = bill * tip_percent
        total = bill + tip_amount
        per_person = total / people

        self.result_label.text = (
            f"[b]Tip:[/b] ${tip_amount:.2f}\n"
            f"[b]Total:[/b] ${total:.2f}\n"
            f"[b]Each Pays:[/b] ${per_person:.2f}"
        )
        self.result_label.markup = True


class TipCalculatorApp(App):
    def build(self):
        root = CalculatorScreen()
        # Dark background
        with root.canvas.before:
            from kivy.graphics import Color, Rectangle
            Color(0.09, 0.09, 0.09, 1)
            self.rect = Rectangle(pos=root.pos, size=root.size)
        root.bind(size=self._update_rect, pos=self._update_rect)
        return root

    def _update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size


if __name__ == '__main__':
    TipCalculatorApp().run()