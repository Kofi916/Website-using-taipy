from taipy import Gui
import pandas as pd

data = {
    "Date": pd.date_range("16-05-2024", periods=4, freq="D"),
    "Min":[220,190.7,242.7,166.5],
    "Max":[420.2,311.2,412.1,345.5]
}


title ="Bar graph website by Kofi using Taipy 🚀"
path ="line.jpg"
name_product="Apple"
max_product="200"
min_product="120"

def product1(state):
    print("Your input has been submitted!")
    print(state.path)
    print(state.max_product)

    with open("my_data.txt", "a") as f:
        f.write(f"Product name: {state.name_product}, Max price: {state.max_product}, Min price: {state.min_product}\n")


page = """

<|text-center|
<|{path}|image|>

<|{title}|hover_text= Welcome to my website Everyone|>


Name of the product: <|{name_product}|input|>

Max. price of the product: <|{max_product}|input|>

Min. price of the product: <|{min_product}|input|>

<|Submit|button|on_action=product1|>


<|{title}|hover_text= Here is your chart of the product|>

<|{data}|chart|nodes=lines|x=Date|y[1]=Min|y[2]=Max|line[1]=dash|color[2]=blue||>

|>
"""

if __name__ == "__main__":
    app = Gui(page)
    app.run(use_reloader=True)
