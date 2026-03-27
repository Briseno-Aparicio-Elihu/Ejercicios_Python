import tkinter as tk

def abrir():
    # Crear ventana secundaria
    v = tk.Toplevel()
    v.title("Suma Acumulativa")
    v.configure(bg="#F5F5DC")
    v.geometry("450x250")
    v.resizable(False, False)
    
    color_guinda = "#800020"
    
    #Lista para almacenar los números ingresados
    lista = []
    #Variable para acumular la suma total
    suma = 0

    def agregar():
        nonlocal suma, lista

        #Obtener y validar el número ingresado
        try:
            n = int(e.get())
        except ValueError:
            l.config(text="Número inválido")
            return

        #Si el número es 0, reiniciar y mostrar resumen
        if n == 0:
            #Mostrar resumen antes de reiniciar
            l.config(text=f"Resumen final\nLista: {lista}\nCantidad: {len(lista)}\nSuma total: {suma}")
            
            #Reiniciar variables
            lista.clear()
            suma = 0
            e.delete(0, tk.END)
            return

        #Agregar número a la lista y acumular suma
        lista.append(n)
        suma += n

        #Mostrar la suma actual
        l.config(text=f"Suma acumulada: {suma}")

        #Limpiar campo de entrada
        e.delete(0, tk.END)

    #Campo de entrada
    e = tk.Entry(v, font=("Arial", 12), width=20, justify="center")
    e.grid(row=0, column=0, padx=10, pady=10)
    e.focus()

    #Botón Agregar
    tk.Button(v, text="Agregar", command=agregar,
              bg=color_guinda, fg="white",
              font=("Arial", 10, "bold"),
              activebackground="#A04030",
              relief="raised", bd=2, width=12).grid(row=0, column=1, padx=10, pady=10)

    #Etiqueta para mostrar resultados
    l = tk.Label(v, text="", font=("Arial", 11),
                 bg="#F5F5DC", fg="#333333",
                 justify="left", wraplength=400)
    l.grid(row=1, column=0, columnspan=2, pady=15)

    #Botón Salir
    tk.Button(v, text="Salir", command=v.destroy,
              bg=color_guinda, fg="white",
              font=("Arial", 10, "bold"),
              activebackground="#A04030",
              relief="raised", bd=2, width=12).grid(row=2, column=0, columnspan=2, pady=10)

    #Configurar espaciado de columnas
    v.grid_columnconfigure(0, weight=1)
    v.grid_columnconfigure(1, weight=1)
    
    #Vincular tecla Enter para agregar
    v.bind("<Return>", lambda event: agregar())