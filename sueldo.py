import tkinter as tk
from tkinter import messagebox, ttk

#Lista para almacenar los registros de trabajadores
lista = []

def calcular(sueldo):
 
    if sueldo < 4000:
        return sueldo * 0.15
    elif sueldo <= 7000:
        return sueldo * 0.10
    else:
        return sueldo * 0.08

def guardar():

    #Obtener datos de los campos
    nombre = e1.get()
    sueldo_txt = e2.get()

    if nombre.strip() == "" or sueldo_txt == "":
        messagebox.showerror("Error", "Campos vacíos")
        return
    
    if not all(c.isalpha() or c.isspace() for c in nombre):
        messagebox.showerror("Error", "El nombre solo debe contener letras")
        return

    try:
        sueldo = float(sueldo_txt)
    except ValueError:
        messagebox.showerror("Error", "Sueldo inválido")
        return
    
    if sueldo < 0:
        messagebox.showerror("Error", "Número negativo")
        return

    #Calcular aumento y total
    aumento = calcular(sueldo)
    total = sueldo + aumento

    #Redondear a 2 decimales
    aumento = round(aumento, 2)
    total = round(total, 2)

    #Almacenar en lista y agregar a la tabla
    lista.append((nombre, sueldo, aumento, total))
    tabla.insert("", "end", values=(nombre, f"${sueldo:,.2f}", f"${aumento:,.2f}", f"${total:,.2f}"))

    #Limpiar campos
    e1.delete(0, tk.END)
    e2.delete(0, tk.END)
    e1.focus()

def abrir():
    global e1, e2, tabla

    #Crear ventana secundaria
    v = tk.Toplevel()
    v.title("Gestión de Sueldos")
    v.configure(bg="#F5F5DC") 
    v.geometry("600x450")
    v.resizable(False, False)
    
    color_guinda = "#800020"
    
    #Campo Nombre
    tk.Label(v, text="Nombre:", font=("Arial", 10, "bold"),
             bg="#F5F5DC", fg="#333333").grid(row=0, column=0, padx=10, pady=10, sticky="e")
    e1 = tk.Entry(v, font=("Arial", 10), width=30)
    e1.grid(row=0, column=1, padx=10, pady=10)
    e1.focus()
    
    #Campo Sueldo
    tk.Label(v, text="Sueldo base ($):", font=("Arial", 10, "bold"),
             bg="#F5F5DC", fg="#333333").grid(row=1, column=0, padx=10, pady=10, sticky="e")
    e2 = tk.Entry(v, font=("Arial", 10), width=30)
    e2.grid(row=1, column=1, padx=10, pady=10)
    
    #Botón Agregar
    tk.Button(v, text="Agregar Trabajador", command=guardar,
              bg=color_guinda, fg="white",
              font=("Arial", 11, "bold"),
              activebackground="#A04030",
              relief="raised", bd=2, width=20).grid(row=2, column=0, columnspan=2, pady=15)
    
    #Crear tabla para mostrar los registros
    tabla = ttk.Treeview(v, columns=("n", "s", "a", "t"), show="headings", height=8)
    tabla.heading("n", text="Nombre")
    tabla.heading("s", text="Sueldo Base ($)")
    tabla.heading("a", text="Aumento ($)")
    tabla.heading("t", text="Total a Pagar ($)")
    
    #Configurar el ancho de las columnas
    tabla.column("n", width=150)
    tabla.column("s", width=120)
    tabla.column("a", width=120)
    tabla.column("t", width=120)
    
    tabla.grid(row=3, column=0, columnspan=2, padx=10, pady=10)
    
    #Botón Salir
    tk.Button(v, text="Salir", command=v.destroy,
              bg=color_guinda, fg="white",
              font=("Arial", 11, "bold"),
              activebackground="#A04030",
              relief="raised", bd=2, width=15).grid(row=4, column=0, columnspan=2, pady=10)
    
    #Configurar espaciado de columnas
    v.grid_columnconfigure(0, weight=1)
    v.grid_columnconfigure(1, weight=1)
    
    #Vincular tecla Enter para guardar
    v.bind("<Return>", lambda event: guardar())