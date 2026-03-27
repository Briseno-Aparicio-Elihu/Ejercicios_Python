import tkinter as tk

def abrir():
    v = tk.Toplevel()
    v.title("Validar Números")
    v.configure(bg="#F5F5DC") 
    
    color_guinda = "#800020" 
    
    # Lista para almacenar todos los números ingresados
    lista = []
    
    #Contadores para números válidos según la condición
    correctos = 0     
    incorrectos = 0  
    
    def validar():
        nonlocal incorrectos, correctos
        
        #Obtener el texto ingresado en el Entry
        txt = e.get()
        
        #Validar si el campo está vacío
        if txt == "":
            l.config(text="Campo vacío")
            return
        try:
            n = int(txt)
        except ValueError:
            l.config(text="Número inválido")
            return
        
        #Agregar el número a la lista
        lista.append(n)
        
        #Clasificar según la condición (menor a 10)
        if n < 10:
            correctos += 1
            l.config(text="Correcto ✓")
        else:
            incorrectos += 1
            l.config(text="Incorrecto ✗")
        
        #Actualizar el historial con todos los datos y estadísticas
        hist.config(text=f"Datos: {lista}\nCorrectos: {correctos} | Incorrectos: {incorrectos}")
        
        #Limpiar el campo de entrada para el siguiente número
        e.delete(0, tk.END)
    
    #Campo de entrada para los números
    e = tk.Entry(v, font=("Arial", 12), width=20)
    e.grid(row=0, column=0, padx=10, pady=10)
    e.focus()
    
    #Botón de validar
    btn_validar = tk.Button(v, text="Validar", command=validar,
                           bg=color_guinda, fg="white", 
                           font=("Arial", 10, "bold"),
                           activebackground="#A04030",  # Color al pasar el mouse
                           activeforeground="white",
                           relief="raised", bd=2, width=15)
    btn_validar.grid(row=0, column=1, padx=10, pady=10)
    
    #Etiqueta para mostrar mensajes de validación
    l = tk.Label(v, text="", font=("Arial", 11), 
                 fg=color_guinda, bg="#F5F5DC")
    l.grid(row=1, column=0, columnspan=2, pady=5)
    
    #Etiqueta para mostrar el historial completo y estadísticas
    hist = tk.Label(v, text="", font=("Arial", 10), 
                    justify="left", bg="#F5F5DC", fg="#333333")
    hist.grid(row=2, column=0, columnspan=2, pady=10)
    
    #Botón Salir
    btn_salir = tk.Button(v, text="Salir", command=v.destroy,
                         bg=color_guinda, fg="white",
                         font=("Arial", 10, "bold"),
                         activebackground="#A04030",
                         activeforeground="white",
                         relief="raised", bd=2, width=15)
    btn_salir.grid(row=3, column=0, columnspan=2, pady=10)
    
    #Configurar el espaciado de las columnas
    v.grid_columnconfigure(0, weight=1)
    v.grid_columnconfigure(1, weight=1)
    
    #Configurar tamaño mínimo de la ventana
    v.minsize(350, 200)