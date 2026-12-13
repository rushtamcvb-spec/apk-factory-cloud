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

    Label:
        text: 'Tip Calculator & Bill Splitter'
        font_size: '28sp'
        color: 1,1,1,1
        size_hint_y: None
        height: self.texture_size[1]

    GridLayout:
        cols: 2
        row_force_default: True
        row_default_height: dp(50)
        spacing: dp(10)

        Label:
            text: 'Bill Amount ($):'
            color: 1,1,1,1
        TextInput:
            id: bill_input
            hint_text: 'e.g., 123.45'
            multiline: False
            background_color: .2, .2, .2, 1
            foreground_color: 1,1,1,1
            font_size: '20sp'

        Label:
            text: 'Number of People:'
            color: 1,1,1,1
        TextInput:
            id: people_input
            hint_text: 'e.g., 4'
            multiline: False
            background_color: .2, .2, .2, 1
            foreground_color: 1,1,1,1
            font_size: '20sp'

        Label:
            text: 'Tip %:'
            color: 1,1,1,1
        TextInput:
            id: tip_input
            hint_text: 'e.g., 15'
            multiline: False
            background_color: .2, .2, .2, 1
            foreground_color: 1,1,1,1
            font_size: '20sp'

    GridLayout:
        cols: 4
        size_hint_y: None
        height: dp(70)
        spacing: dp(10)

        Button:
            text: '10%'
            background_normal: ''
            background_color: .2, .2, .2, 1
            color: 1,1,1,1
            font_size: '22sp'
            on_release: root.set_tip(10)
        Button:
            text: '15%'
            background_normal: ''
            background_color: .2, .2, .2, 1
            color: 1,1,1,1
            font_size: '22sp'
            on_release: root.set_tip(15)
        Button:
            text: '20%'
            background_normal: ''
            background_color: .2, .2, .2, 1
            color: 1,1,1,1
            font_size: '22sp'
            on_release: root.set_tip(20)
        Button:
            text: 'Custom'
            background_normal: ''
            background_color: .2, .2, .2, 1
            color: 1,1,1,1
            font_size: '22sp'
            on_release: root.open_custom_tip()

    Button:
        text: 'Calculate'
        size_hint_y: None
        height: dp(70)
        background_normal: ''
        background_color: .2, .2, .2, 1
        color: 1,1,1,1
        font_size: '22sp'
        on_release: root.calculate()

    BoxLayout:
        orientation: 'vertical'
        size_hint_y: None
        height: dp(150)
        spacing: dp(10)

        Label:
            id: tip_amount_label
            text: ''
            color: 1,1,1,1
            font_size: '20sp'
        Label:
            id: total_amount_label
            text: ''
            color: 1,1,1,1
            font_size: '20sp'
        Label:
            id: per_person_label
            text: ''
            color: 1,1,1,1
            font_size: '20sp'
'''

class MainScreen(BoxLayout