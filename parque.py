import tkinter as tk
from tkinter import messagebox, ttk

#Lista para almacenar los registros de clientes
lista = []
#Variable para acumular el total general de todos los pagos
total_general = 0

def calcular(edad, juegos):

    precio = juegos * 50  #Precio base sin descuento
    
    #Aplicar descuento según la edad
    if edad < 10:
        precio *= 0.75  #25% de descuento
    elif edad <= 17:
        precio *= 0.90  #10% de descuento
    
    return precio

def guardar():

    global total_general
    
    #Obtener datos de los campos
    nombre = e1.get()
    edad_txt = e2.get()
    juegos_txt = e3.get()

    if nombre.strip() == "" or edad_txt == "" or juegos_txt == "":
        messagebox.showerror("Error", "Campos vacíos")
        return

    if not all(c.isalpha() or c.isspace() for c in nombre):
        messagebox.showerror("Error", "El nombre solo debe contener letras")
        return
    
    try:
        edad = int(edad_txt)
        juegos = int(juegos_txt)
    except ValueError:
        messagebox.showerror("Error", "Datos inválidos. Edad y juegos deben ser números enteros")
        return
    
    #Validar rango de edad (0 a 100 años)
    if edad < 0 or edad > 100:
        messagebox.showerror("Error", "Edad inválida. Debe estar entre 0 y 100 años")
        return
    
    #Validar que la cantidad de juegos no sea negativa
    if juegos < 0:
        messagebox.showerror("Error", "Cantidad de juegos inválida")
        return
    
    #Calcular el pago total con descuento
    pago = round(calcular(edad, juegos), 2)
    
    #Acumular al total general
    total_general += pago
    
    #Almacenar en lista y agregar a la tabla
    lista.append((nombre, edad, juegos, pago))
    tabla.insert("", "end", values=(nombre, edad, juegos, f"${pago:,.2f}"))
    
    #Actualizar etiqueta del total general
    lbl_total.config(text=f"Total general: ${total_general:,.2f}")
    
    #Limpiar campos
    e1.delete(0, tk.END)
    e2.delete(0, tk.END)
    e3.delete(0, tk.END)
    e1.focus()

def abrir():
 
    global e1, e2, e3, tabla, lbl_total
    
    #Crear ventana secundaria
    v = tk.Toplevel()
    v.title("Venta de Juegos - Descuentos por Edad")
    v.configure(bg="#F5F5DC")
    v.geometry("650x550")
    v.resizable(False, False)
    
    color_guinda = "#800020"

    #Mostrar información de descuentos
    tk.Label(v, text="DESCUENTOS ESPECIALES", font=("Arial", 12, "bold"),
             fg=color_guinda, bg="#F5F5DC").grid(row=0, column=0, columnspan=2, pady=5)
    
    tk.Label(v, text="Menores de 10 años: 25% descuento | 10 a 17 años: 10% descuento | Mayores de 17: sin descuento",
             font=("Arial", 9), fg="#666666", bg="#F5F5DC").grid(row=1, column=0, columnspan=2, pady=(0, 10))
    
    #Campo Nombre
    tk.Label(v, text="Nombre:", font=("Arial", 10, "bold"),
             bg="#F5F5DC", fg="#333333").grid(row=2, column=0, padx=10, pady=8, sticky="e")
    e1 = tk.Entry(v, font=("Arial", 10), width=30)
    e1.grid(row=2, column=1, padx=10, pady=8)
    e1.focus()
    
    #Campo Edad
    tk.Label(v, text="Edad:", font=("Arial", 10, "bold"),
             bg="#F5F5DC", fg="#333333").grid(row=3, column=0, padx=10, pady=8, sticky="e")
    e2 = tk.Entry(v, font=("Arial", 10), width=30)
    e2.grid(row=3, column=1, padx=10, pady=8)
    
    #Campo Cantidad de Juegos
    tk.Label(v, text="Cantidad de juegos:", font=("Arial", 10, "bold"),
             bg="#F5F5DC", fg="#333333").grid(row=4, column=0, padx=10, pady=8, sticky="e")
    e3 = tk.Entry(v, font=("Arial", 10), width=30)
    e3.grid(row=4, column=1, padx=10, pady=8)

    #Botón Agregar
    tk.Button(v, text="Agregar Venta", command=guardar,
              bg=color_guinda, fg="white",
              font=("Arial", 11, "bold"),
              activebackground="#A04030",
              relief="raised", bd=2, width=20).grid(row=5, column=0, columnspan=2, pady=15)

    #Crear tabla para mostrar los registros
    tabla = ttk.Treeview(v, columns=("n", "e", "j", "p"), show="headings", height=8)
    tabla.heading("n", text="Cliente")
    tabla.heading("e", text="Edad")
    tabla.heading("j", text="Juegos")
    tabla.heading("p", text="Total a Pagar ($)")
    
    #Configurar el ancho de las columnas
    tabla.column("n", width=180)
    tabla.column("e", width=80)
    tabla.column("j", width=100)
    tabla.column("p", width=150)
    
    tabla.grid(row=6, column=0, columnspan=2, padx=10, pady=10)
    
    #Etiqueta para mostrar el total acumulado
    lbl_total = tk.Label(v, text="Total general: $0.00",
                         font=("Arial", 14, "bold"),
                         fg=color_guinda, bg="#F5F5DC")
    lbl_total.grid(row=7, column=0, columnspan=2, pady=10)
    
    #Botón Salir
    tk.Button(v, text="Salir", command=v.destroy,
              bg=color_guinda, fg="white",
              font=("Arial", 11, "bold"),
              activebackground="#A04030",
              relief="raised", bd=2, width=15).grid(row=8, column=0, columnspan=2, pady=10)
    
    #Configurar espaciado de columnas
    v.grid_columnconfigure(0, weight=1)
    v.grid_columnconfigure(1, weight=1)
    
    #Vincular tecla Enter para guardar
    v.bind("<Return>", lambda event: guardar())