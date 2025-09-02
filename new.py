from taipy import Gui
import pandas as pd

data = {
    "Date": pd.date_range("16-05-2024", periods=4, freq="D"),
    "Temp°C":[-15,-12.9,7.2,10.2],
    "Min":[-22,-19.7,2.7,6.5],
    "Max":[-8.6,-8.2,12.1,13.5]
}


title ="Bar graph website by Kofi using Taipy 🚀"
path ="line.jpg"
name_product="Apple"
max_product="200"
min_product="120"

def product1(state):
    print("Your input has been submitted!")


page = """

<|text-center|
<|{path}|image|>


<|{title}|hover_text= Welcome to my website Everyone|>


Name of the product: <|{name_product}|input|>

Max. price of the product: <|{max_product}|input|>

Min. price of the product: <|{min_product}|input|>

<|Submit|button|on_action=product1|>


<|{title}|hover_text= Here is your chart of the product|>

<|{data}|chart|nodes=lines|x=Date|y[1]=Temp°C|y[2]=Min|y[3]=Max|line[1]=dash|color[2]=blue|color[3]=red|>

>
"""

if __name__ == "__main__":
    app = Gui(page)
    app.run(use_reloader=True)
