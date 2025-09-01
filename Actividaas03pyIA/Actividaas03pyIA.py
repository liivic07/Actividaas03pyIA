import tkinter as tk
from tkinter import messagebox

def Calcular_temps():
    try:
        # Obtenemos los valores ingresados
        celsius = tbcelsius.get()
        fahrenheit = tbFahrenheit.get()
        kelvin = tbKelvin.get()

        # Verificamos que solo un campo tenga valor
        campos = [bool(celsius), bool(fahrenheit), bool(kelvin)]
        if campos.count(True) != 1:
            messagebox.showwarning(title="Advertencia", message="Ingresa un solo valor para convertir.")
            return

        # Conversion desde Celsius
        if celsius:
            Ce = float(celsius)
            Fa = (Ce * 9/5) + 32
            Ke = Ce + 273.15
            tbFahrenheit.delete(0, tk.END)
            tbFahrenheit.insert(0, str(round(Fa, 2)))
            tbKelvin.delete(0, tk.END)
            tbKelvin.insert(0, str(round(Ke, 2)))

        # Conversion desde Fahrenheit
        elif fahrenheit:
            Fa = float(fahrenheit)
            Ce = (Fa - 32) * 5/9
            Ke = Ce + 273.15
            tbcelsius.delete(0, tk.END)
            tbcelsius.insert(0, str(round(Ce, 2)))
            tbKelvin.delete(0, tk.END)
            tbKelvin.insert(0, str(round(Ke, 2)))

        # Conversion desde Kelvin
        elif kelvin:
            Ke = float(kelvin)
            Ce = Ke - 273.15
            Fa = (Ce * 9/5) + 32
            tbcelsius.delete(0, tk.END)
            tbcelsius.insert(0, str(round(Ce, 2)))
            tbFahrenheit.delete(0, tk.END)
            tbFahrenheit.insert(0, str(round(Fa, 2)))

    except ValueError:
        messagebox.showerror(title="Error", message="Por favor ingresa un numero valido.")

def Limpiar():
    tbcelsius.delete(0, tk.END)
    tbFahrenheit.delete(0, tk.END)
    tbKelvin.delete(0, tk.END)
    messagebox.showinfo(title="Limpiar", message="Se han borrado los valores.")

# Configuracion de la ventana
ventana = tk.Tk()
ventana.title("Conversor Basico de Temperatura")

# Etiquetas
tk.Label(ventana, text="Celsius").grid(row=0, column=0, padx=10, pady=10)
tk.Label(ventana, text="Fahrenheit").grid(row=1, column=0, padx=10, pady=10)
tk.Label(ventana, text="Kelvin").grid(row=2, column=0, padx=10, pady=10)

# Entradas
tbcelsius = tk.Entry(ventana)
tbFahrenheit = tk.Entry(ventana)
tbKelvin = tk.Entry(ventana)

tbcelsius.grid(row=0, column=1, padx=10, pady=10)
tbFahrenheit.grid(row=1, column=1, padx=10, pady=10)
tbKelvin.grid(row=2, column=1, padx=10, pady=10)

# Botones
tk.Button(ventana, text="Calcular", command=Calcular_temps).grid(row=3, column=0, columnspan=2, pady=10)
tk.Button(ventana, text="Limpiar", command=Limpiar).grid(row=4, column=0, padx=10, pady=10)
tk.Button(ventana, text="Salir", command=ventana.quit).grid(row=4, column=1, padx=10, pady=10)

ventana.mainloop()

