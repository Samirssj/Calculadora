import tkinter as tk
from tkinter import ttk

#Colores de la interfaz
BG_COLOR = "#8a8585"
BTN_COLOR = "#ffffff"
BTN_HOVER = "#535151"
TEXT_COLOR = "#000000"
ORANGE = "#ff9f0a"

#Ventana principal
root = tk.Tk()
root.title("Calculadora Apple Style")
root.geometry("320x450")
root.minsize(280, 400)
root.config(bg=BG_COLOR)

#Entrada de las variables
expression = ""

def press(num):
    global expression
    expression += str(num)
    input_text.set(expression)

def equal():
    global expression
    try:
        result = str(eval(expression))
        input_text.set(result)
        expression = result
    except:
        input_text.set("Error")
        expression = ""

def clear():
    global expression
    expression = ""
    input_text.set("")

#Entrada de texto
input_text = tk.StringVar()
entry_frame = tk.Frame(root, bg=BG_COLOR)
entry_frame.pack(expand=True, fill="both")

entry = tk.Entry(entry_frame, textvariable=input_text, font=("SF Pro Display", 28),
                 bg=BG_COLOR, fg=TEXT_COLOR, bd=0, justify="right")
entry.pack(expand=True, fill="both", ipady=20, padx=10, pady=10)

#Contenedor de botones 
button_frame = tk.Frame(root, bg=BG_COLOR)
button_frame.pack(expand=True, fill="both")

#Botones
buttons = [
    ("C", 1, 0, ORANGE), ("÷", 1, 1, ORANGE), ("×", 1, 2, ORANGE), ("-", 1, 3, ORANGE),
    ("7", 2, 0, BTN_COLOR), ("8", 2, 1, BTN_COLOR), ("9", 2, 2, BTN_COLOR), ("+", 2, 3, ORANGE),
    ("4", 3, 0, BTN_COLOR), ("5", 3, 1, BTN_COLOR), ("6", 3, 2, BTN_COLOR), ("=", 3, 3, ORANGE),
    ("1", 4, 0, BTN_COLOR), ("2", 4, 1, BTN_COLOR), ("3", 4, 2, BTN_COLOR), (".", 4, 3, BTN_COLOR),
    ("0", 5, 0, BTN_COLOR)
]

def create_button(text, row, col, color):
    btn = tk.Button(button_frame, text=text, bg=color, fg=TEXT_COLOR, font=("SF Pro Display", 20),
                    borderwidth=0, relief="flat", activebackground=BTN_HOVER)
    btn.grid(row=row, column=col, sticky="nsew", padx=4, pady=4)
    
    #Funciones
    if text == "C":
        btn.config(command=clear)
    elif text == "=":
        btn.config(command=equal)
    elif text == "÷":
        btn.config(command=lambda: press("/"))
    elif text == "×":
        btn.config(command=lambda: press("*"))
    else:
        btn.config(command=lambda: press(text))

#dinamica de los botones
for (text, row, col, color) in buttons:
    create_button(text, row, col, color)

# Botón "0" ocupa más columnas
button_frame.grid_columnconfigure(0, weight=1)
button_frame.grid_columnconfigure(1, weight=1)
button_frame.grid_columnconfigure(2, weight=1)
button_frame.grid_columnconfigure(3, weight=1)
button_frame.grid_rowconfigure(1, weight=1)
button_frame.grid_rowconfigure(2, weight=1)
button_frame.grid_rowconfigure(3, weight=1)
button_frame.grid_rowconfigure(4, weight=1)
button_frame.grid_rowconfigure(5, weight=1)

btn0 = tk.Button(button_frame, text="0", bg=BTN_COLOR, fg=TEXT_COLOR, font=("SF Pro Display", 20),
                 borderwidth=0, relief="flat", activebackground=BTN_HOVER, command=lambda: press("0"))
btn0.grid(row=5, column=0, columnspan=2, sticky="nsew", padx=4, pady=4)

root.mainloop()
