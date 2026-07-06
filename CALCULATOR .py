#!/usr/bin/env python
# coding: utf-8

# In[1]:


from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.textfield import MDTextField

class CalculatorApp(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "BlueGray"
        
        layout = MDBoxLayout(orientation='vertical', padding=20, spacing=20)
        
        # Display Screen
        self.result = MDTextField(
            hint_text="Enter calculation",
            halign="right",
            font_size="40sp",
            readonly=True
        )
        layout.add_widget(self.result)
        
        # Buttons Grid (Short version for you)
        buttons = [
            ['7', '8', '9', '/'],
            ['4', '5', '6', '*'],
            ['1', '2', '3', '-'],
            ['C', '0', '=', '+']
        ]
        
        for row in buttons:
            h_layout = MDBoxLayout(spacing=10)
            for label in row:
                btn = MDRaisedButton(
                    text=label,
                    size_hint=(1, 1),
                    on_release=self.on_button_press
                )
                h_layout.add_widget(btn)
            layout.add_widget(h_layout)
            
        return layout

    def on_button_press(self, instance):
        current = self.result.text
        button_text = instance.text
        
        if button_text == 'C':
            self.result.text = ""
        elif button_text == '=':
            try:
                self.result.text = str(eval(current))
            except:
                self.result.text = "Error"
        else:
            self.result.text += button_text

if name == "main":
    CalculatorApp().run()


# In[ ]:




