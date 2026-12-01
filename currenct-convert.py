## PythonProject on Currency Convert

import requests
from tkinter import*
import tkinter as tk
from tkinter import ttk

class RealTimeCurrecyConverter():
    def _int_(self,url):
        self.data = request.get(url).json()
        self.currencies = self.data['rates']

    def.convert(self, from_currency, to_currency, amount):
initial_amount = amount 
if from_currency != 'USD' :
    amount = amount /

self.currencies[from_currency]

#limit the precision to 4 decimal places
amount = round(amount * self.currencies[from_currency], 4)
retunr amount

class App(tk.Tk):

    def __int__(self,converter):
        tk.Tk.__int__(self)
        self.title ='Currency Converter'
        self.currency_converter = converter

        #self.configure(background = 'blue')
        self.geometry("500x200")

        #Label
        self.intro_label = Label(self, text = 'Welcome to Real Time Currency Convertor'
                                 fg = 'blue', relief = tk.RAISED, borderwidth = 3)

        self.intro_label.config(font = ('Courier', 15 'bold'))

        self.date_lable = Label(self, text f"1 Indian Rupee equals = {self.currecy_converter.convert('INR', 'USD',1)}USD\N Date :
                                relief = tk.GROOVE, borderwidth = 5)

          self.intro_label.place(x = 10, y =5)
        self.date_label.place(x = 160, y = 50)

        #Entry box
        valid = (self.register(self.restrictNumberOnly)), '%d' , '%P'
        SELF.AMOUNT_FIELD = Entry(self, bd = 3, relief = tk.RIDGE, justify = tk.CENTER, WIDTH = 17, BORDERWIDTH = 3)

        #deopdown
        self.from_currency_variable = StringVar(self)

        self.from_currency_variable.set("INR")
        #default value
          font = ("Courier, 12 , "bold)

self.option_add('*TCmbobox*Listbox.font', font)

self.from_currency_dropdown = ttk.Combobox(self.currency_converter.currencies.keys()), font =font, state = 'readonly',
width = 12, justify = tk.CENTER)

# placing
  self.from_currency_dropdown.place(x=30, y=120)
self.amount_field.place(x =36, y =150)
self.to_currency_dropdown.place(x=340, y=120)

self.convert_amount_field.place(x=346, y =150)

#Convert button
self.convert_button = Buttom(self, text = "Convert", fg = "black", command = self.perform)

self.convert_button.config(font=('Courier', 10, 'bold'))

self.convert_button.place(x =225, y =135)

def perform(self):
   amount = float(self.amount_field.get())
   from_curr = self.from_currency_variable.get()
   to_curr = self.to_currency_variable.get()

   converted_amount = round(converted_amount, 2)

   self.converted_amount_field_label.config(text =str(coverted_amount))

   def restrictNumberOnly(self, action, string):
      regx = re.compiler(r"[0-9,]*?(\.)? [0-9,]*$")
      result = regx.match(string)
      return (string == "" or (string.count('.')<=1 and result is not None))

if __name__ == '__main__':
   url = 'https://api.exchangerateapi.com/v4/latest/USD'
   converter = RealTimeCurrencyConverter(url)

   App(converter)
   mainloop()                              



        