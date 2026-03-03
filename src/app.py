import tkinter as tk
from tkinter import ttk
import converter as conv

def convert():
    try:
        value = float(entry_value.get())
    except ValueError:
        result_label.config(text="Błąd: podaj liczbę.")
        return

    option = combo.get()

    if option == "Celsius → Fahrenheit":
        result = conv.celsius_to_fahrenheit(value)
    elif option == "Fahrenheit → Celsius":
        result = conv.fahrenheit_to_celsius(value)
    elif option == "Kilometry → Mile":
        result = conv.km_to_miles(value)
    elif option == "Mile → Kilometry":
        result = conv.miles_to_km(value)
    elif option == "Kilogramy → Funty":
        result = conv.kg_to_pounds(value)
    elif option == "Funty → Kilogramy":
        result = conv.pounds_to_kg(value)
    else:
        result_label.config(text="Wybierz konwersję.")
        return

    result_label.config(text=f"Wynik: {result:.2f}")

root = tk.Tk()
root.title("Konwerter jednostek")
root.geometry("300x200")

label = tk.Label(root, text="Wartość:")
label.pack()

entry_value = tk.Entry(root)
entry_value.pack()

combo = ttk.Combobox(root, values=[
    "Celsius → Fahrenheit",
    "Fahrenheit → Celsius",
    "Kilometry → Mile",
    "Mile → Kilometry",
    "Kilogramy → Funty",
    "Funty → Kilogramy"
])
combo.pack()

button = tk.Button(root, text="Konwertuj", command=convert)
button.pack()

result_label = tk.Label(root, text="Wynik:")
result_label.pack()

root.mainloop()
