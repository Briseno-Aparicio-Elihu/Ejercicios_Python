import tkinter as tk
from tkinter import ttk, messagebox

#Lista para almacenar los datos de los trabajadores
lista = []
#Variable global para acumular el total pagado por la empresa
total_empresa = 0

def calcular(hn, p, he, h):
    normal = hn * p
    extra = he * (p * 1.5)
    bono = h * 0.5
    total = normal + extra + bono
    return normal, extra, bono, total

def guardar():
    global total_empresa

    try:
        #Obtener y validar nombre
        nombre = e1.get()
        if not nombre.replace(" ", "").isalpha():
            messagebox.showerror("Error", "El nombre solo debe contener letras")
            return
        
        #Obtener los valores numéricos
        hn = float(e2.get())   #Horas normales
        p = float(e3.get())    #Pago por hora
        he = float(e4.get())   #Horas extras
        h = int(e5.get())      #Número de hijos
    except ValueError:
        messagebox.showerror("Error", "Datos inválidos. Verifique los campos numéricos")
        return

    #Validar que los datos sean positivos y el nombre no esté vacío
    if nombre == "" or hn < 0 or p < 0 or he < 0 or h < 0:
        messagebox.showerror("Error", "Datos incorrectos. Todos los valores deben ser positivos")
        return

    #Calcular los componentes del sueldo
    n, ex, b, t = calcular(hn, p, he, h)

    #Redondear a 2 decimales para mejor presentación
    n = round(n, 2)
    ex = round(ex, 2)
    b = round(b, 2)
    t = round(t, 2)

    #Acumular el total de la empresa
    total_empresa += t

    #Insertar los datos en la tabla
    tabla.insert("", "end", values=(nombre, n, ex, b, t))

    #Actualizar la etiqueta del total de la empresa
    lbl.config(text=f"Total empresa: ${total_empresa:.2f}")
    
    #Limpiar los campos después de guardar
    e1.delete(0, tk.END)
    e2.delete(0, tk.END)
    e3.delete(0, tk.END)
    e4.delete(0, tk.END)
    e5.delete(0, tk.END)
    e1.focus()

def abrir():
    global e1, e2, e3, e4, e5, tabla, lbl

    #Crear ventana secundaria
    v = tk.Toplevel()
    v.title("Gestión de Sueldos")
    v.configure(bg="#F5F5DC") 
    #Tamaño adecuado para mostrar todos los elementos
    v.geometry("600x600")
    color_guinda = "#800020" 
    
    #Etiquetas y campos de entrada
    tk.Label(v, text="Nombre:", font=("Arial", 10, "bold"), 
             bg="#F5F5DC", fg="#333333").grid(row=0, column=0, padx=10, pady=8, sticky="e")
    e1 = tk.Entry(v, font=("Arial", 10), width=30)
    e1.grid(row=0, column=1, padx=10, pady=8)
    e1.focus()
    
    tk.Label(v, text="Horas normales:", font=("Arial", 10, "bold"), 
             bg="#F5F5DC", fg="#333333").grid(row=1, column=0, padx=10, pady=8, sticky="e")
    e2 = tk.Entry(v, font=("Arial", 10), width=30)
    e2.grid(row=1, column=1, padx=10, pady=8)
    
    tk.Label(v, text="Pago por hora:", font=("Arial", 10, "bold"), 
             bg="#F5F5DC", fg="#333333").grid(row=2, column=0, padx=10, pady=8, sticky="e")
    e3 = tk.Entry(v, font=("Arial", 10), width=30)
    e3.grid(row=2, column=1, padx=10, pady=8)
    
    tk.Label(v, text="Horas extras:", font=("Arial", 10, "bold"), 
             bg="#F5F5DC", fg="#333333").grid(row=3, column=0, padx=10, pady=8, sticky="e")
    e4 = tk.Entry(v, font=("Arial", 10), width=30)
    e4.grid(row=3, column=1, padx=10, pady=8)
    
    tk.Label(v, text="Número de hijos:", font=("Arial", 10, "bold"), 
             bg="#F5F5DC", fg="#333333").grid(row=4, column=0, padx=10, pady=8, sticky="e")
    e5 = tk.Entry(v, font=("Arial", 10), width=30)
    e5.grid(row=4, column=1, padx=10, pady=8)
    
    #Botón Agregar
    btn_agregar = tk.Button(v, text="Agregar Trabajador", command=guardar,
                           bg=color_guinda, fg="white",
                           font=("Arial", 11, "bold"),
                           activebackground="#A04030",
                           activeforeground="white",
                           relief="raised", bd=2, width=25)
    btn_agregar.grid(row=5, column=0, columnspan=2, pady=15)
    
    #Crear tabla para mostrar los sueldos calculados
    tabla = ttk.Treeview(v, columns=("n", "pn", "pe", "b", "t"), show="headings", height=10)
    tabla.heading("n", text="Nombre")
    tabla.heading("pn", text="Sueldo Normal ($)")
    tabla.heading("pe", text="Horas Extra ($)")
    tabla.heading("b", text="Bono por Hijos ($)")
    tabla.heading("t", text="Total a Pagar ($)")
    
    #Configurar el ancho de las columnas
    tabla.column("n", width=120)
    tabla.column("pn", width=120)
    tabla.column("pe", width=120)
    tabla.column("b", width=120)
    tabla.column("t", width=120)
    
    tabla.grid(row=6, column=0, columnspan=2, padx=10, pady=10)
    
    #Etiqueta para mostrar el total acumulado de la empresa
    lbl = tk.Label(v, text="Total empresa: $0.00", 
                   font=("Arial", 14, "bold"),
                   fg=color_guinda, bg="#F5F5DC")
    lbl.grid(row=7, column=0, columnspan=2, pady=10)
    
    #Botón Salir
    btn_salir = tk.Button(v, text="Salir", command=v.destroy,
                         bg=color_guinda, fg="white",
                         font=("Arial", 11, "bold"),
                         activebackground="#A04030",
                         activeforeground="white",
                         relief="raised", bd=2, width=15)
    btn_salir.grid(row=8, column=0, columnspan=2, pady=15)
    
    #Configurar el espaciado de las columnas
    v.grid_columnconfigure(0, weight=1)
    v.grid_columnconfigure(1, weight=1)