import tkinter as tk
from tkinter import messagebox, ttk

#Lista de meses del año para referencia
meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]

#Lista para almacenar registros
lista = []
#Variable global para acumular el total del día
total = 0

def calcular(mes, importe):
    
    if mes == "octubre":
        return importe * 0.85  #15% de descuento
    elif mes == "diciembre":
        return importe * 0.80  #20% de descuento
    elif mes == "julio":
        return importe * 0.90  #10% de descuento
    else:
        return importe         #Sin descuento

def guardar():
    global total

    #Obtener datos de los campos de entrada
    nombre = e1.get()
    mes = e2.get().lower()
    imp_txt = e3.get()

    if nombre.strip() == "":
        messagebox.showerror("Error", "Nombre vacío")
        return

    if not all(c.isalpha() or c.isspace() for c in nombre):
        messagebox.showerror("Error", "El nombre solo debe contener letras")
        return

    if mes == "" or imp_txt == "":
        messagebox.showerror("Error", "Campos vacíos")
        return

    try:
        imp = float(imp_txt)
    except ValueError:
        messagebox.showerror("Error", "Importe inválido. Debe ser un número")
        return

    if imp < 0:
        messagebox.showerror("Error", "El importe no puede ser negativo")
        return

    #Calcular el total final después del descuento
    total_final = round(calcular(mes, imp), 2)
    #Calcular el monto del descuento aplicado
    desc = round(imp - total_final, 2)

    #Acumular al total del día
    total += total_final

    #Insertar los datos en la tabla
    tabla.insert("", "end", values=(nombre, mes.capitalize(), f"${imp:,.2f}", 
                                     f"${desc:,.2f}", f"${total_final:,.2f}"))

    #Actualizar la etiqueta del total del día
    lbl.config(text=f"Total del día: ${total:,.2f}")

    # Limpiar los campos después de guardar
    e1.delete(0, tk.END)
    e2.delete(0, tk.END)
    e3.delete(0, tk.END)
    e1.focus()

def abrir():
    global e1, e2, e3, tabla, lbl

    #Crear ventana secundaria
    v = tk.Toplevel()
    v.configure(bg="#F5F5DC")
    v.geometry("700x550") 
    
    color_guinda = "#800020"
    
    #Mostrar información de descuentos
    info_descuentos = "📅 Descuentos especiales: Julio (10%) | Octubre (15%) | Diciembre (20%)"
    lbl_info = tk.Label(v, text=info_descuentos, font=("Arial", 9, "italic"),
                        fg=color_guinda, bg="#F5F5DC")
    lbl_info.grid(row=0, column=0, columnspan=2, pady=5)
    
    #Campo: Nombre del cliente
    tk.Label(v, text="Nombre del cliente:", font=("Arial", 10, "bold"),
             bg="#F5F5DC", fg="#333333").grid(row=1, column=0, padx=10, pady=8, sticky="e")
    e1 = tk.Entry(v, font=("Arial", 10), width=30)
    e1.grid(row=1, column=1, padx=10, pady=8)
    e1.focus()
    
    #Campo: Mes de la compra
    tk.Label(v, text="Mes de compra:", font=("Arial", 10, "bold"),
             bg="#F5F5DC", fg="#333333").grid(row=2, column=0, padx=10, pady=8, sticky="e")
    e2 = tk.Entry(v, font=("Arial", 10), width=30)
    e2.grid(row=2, column=1, padx=10, pady=8)
    
    #Campo: Importe de la compra
    tk.Label(v, text="Importe ($):", font=("Arial", 10, "bold"),
             bg="#F5F5DC", fg="#333333").grid(row=3, column=0, padx=10, pady=8, sticky="e")
    e3 = tk.Entry(v, font=("Arial", 10), width=30)
    e3.grid(row=3, column=1, padx=10, pady=8)
    
    #Botón Agregar
    btn_agregar = tk.Button(v, text="Agregar Venta", command=guardar,
                            bg=color_guinda, fg="white",
                            font=("Arial", 11, "bold"),
                            activebackground="#A04030",
                            activeforeground="white",
                            relief="raised", bd=2, width=20)
    btn_agregar.grid(row=4, column=0, columnspan=2, pady=15)
    
    #Crear tabla para mostrar las ventas con sus descuentos
    tabla = ttk.Treeview(v, columns=("n", "m", "i", "d", "t"), show="headings", height=10)
    tabla.heading("n", text="Cliente")
    tabla.heading("m", text="Mes")
    tabla.heading("i", text="Importe Original ($)")
    tabla.heading("d", text="Descuento ($)")
    tabla.heading("t", text="Total a Pagar ($)")
    
    #Ancho de las columnas
    tabla.column("n", width=120)
    tabla.column("m", width=100)
    tabla.column("i", width=120)
    tabla.column("d", width=110)
    tabla.column("t", width=120)
    
    tabla.grid(row=5, column=0, columnspan=2, padx=10, pady=10)
    
    #Etiqueta para mostrar el total acumulado del día
    lbl = tk.Label(v, text="Total del día: $0.00",
                   font=("Arial", 14, "bold"),
                   fg=color_guinda, bg="#F5F5DC")
    lbl.grid(row=6, column=0, columnspan=2, pady=10)
    
    #Botón Salir
    btn_salir = tk.Button(v, text="Salir", command=v.destroy,
                          bg=color_guinda, fg="white",
                          font=("Arial", 11, "bold"),
                          activebackground="#A04030",
                          activeforeground="white",
                          relief="raised", bd=2, width=15)
    btn_salir.grid(row=7, column=0, columnspan=2, pady=15)
    
    #Espaciado de las columnas
    v.grid_columnconfigure(0, weight=1)
    v.grid_columnconfigure(1, weight=1)