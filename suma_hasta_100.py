import tkinter as tk

def abrir():
    #Crear ventana secundaria
    v = tk.Toplevel()
    v.configure(bg="#F5F5DC")
    v.geometry("400x270")
    v.resizable(False, False)

    color_guinda = "#800020"
    
    #Lista para almacenar todos los números ingresados
    lista = []
    #Variable para acumular la suma total
    suma = 0
    
    def agregar():
        nonlocal suma
        
         # Validar si ya se alcanzó el límite de 100
        
        if suma >= 100:
            l.config(text="Límite de 100 alcanzado. Use Reiniciar para continuar.")
            return
        
        txt = e.get()
        
        if txt == "":
            l.config(text="Campo vacío. Ingrese un número.")
            return
        
        try:
            n = int(txt)
        except ValueError:
            l.config(text="Número inválido. Debe ingresar un número entero.")
            return
        
        if n <= 0:
            l.config(text="El número debe ser positivo (mayor a 0).")
            return
        
        #Agregar el número a la lista y acumular la suma
        lista.append(n)
        suma += n
        
        #Formatear la lista para mejor visualización
        if len(lista) > 10:
            lista_texto = f"[{lista[0]}, {lista[1]}, ..., {lista[-2]}, {lista[-1]}]"
            lista_detalle = f" ({len(lista)} números)"
        else:
            lista_texto = str(lista)
            lista_detalle = ""
        
        #Mostrar la lista y la suma acumulada
        mensaje = f"Lista: {lista_texto}{lista_detalle}\nSuma acumulada: {suma}"
        l.config(text=mensaje)
        
        #Limpiar el campo de entrada
        e.delete(0, tk.END)
        e.focus()
    
    def reiniciar():
        nonlocal lista, suma
        
        #Reiniciar variables
        lista = []
        suma = 0
        
        #Limpiar el campo de entrada
        e.delete(0, tk.END)
        
        #Limpiar la etiqueta de resultados
        l.config(text="")
        
        #Colocar el foco en el campo de entrada
        e.focus()
    
    #Frame para organizar entrada y botones
    frame_superior = tk.Frame(v, bg="#F5F5DC")
    frame_superior.grid(row=0, column=0, columnspan=2, pady=10)
    
    #Etiqueta para el campo de entrada
    tk.Label(frame_superior, text="Número:", font=("Arial", 10),
             bg="#F5F5DC", fg="#333333").pack(side="left", padx=5)
    
    #Campo de entrada para los números
    e = tk.Entry(frame_superior, font=("Arial", 12), width=15, justify="center")
    e.pack(side="left", padx=5)
    e.focus()
    
    #Botón Agregar
    btn_agregar = tk.Button(frame_superior, text="Agregar", command=agregar,
                            bg=color_guinda, fg="white",
                            font=("Arial", 10),
                            activebackground="#A04030",
                            relief="raised", bd=2, width=10)
    btn_agregar.pack(side="left", padx=5)
    
    #Frame para botón reiniciar
    frame_control = tk.Frame(v, bg="#F5F5DC")
    frame_control.grid(row=1, column=0, columnspan=2, pady=5)
    
    #Botón Reiniciar
    btn_reiniciar = tk.Button(frame_control, text="Reiniciar", command=reiniciar,
                              bg=color_guinda, fg="white",
                              font=("Arial", 10),
                              activebackground="#A04030",
                              relief="raised", bd=2, width=10)
    btn_reiniciar.pack(side="left", padx=5)
    
    #Etiqueta para mostrar los resultados (lista y suma)
    l = tk.Label(v, text="", font=("Arial", 11),
                 bg="#F5F5DC", fg="#333333",
                 justify="left", wraplength=400)
    l.grid(row=2, column=0, columnspan=2, padx=20, pady=15)
    
    #Botón Salir
    btn_salir = tk.Button(v, text="Salir", command=v.destroy,
                          bg=color_guinda, fg="white",
                          font=("Arial", 10),
                          activebackground="#A04030",
                          relief="raised", bd=2, width=10)
    btn_salir.grid(row=3, column=0, columnspan=2, pady=10)
    
    #Configurar el espaciado de las columnas para centrar contenido
    v.grid_columnconfigure(0, weight=1)
    v.grid_columnconfigure(1, weight=1)
    
    #Vincular la tecla Enter para ejecutar la función agregar
    v.bind("<Return>", lambda event: agregar())