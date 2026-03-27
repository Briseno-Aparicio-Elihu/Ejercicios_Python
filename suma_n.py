import tkinter as tk
from tkinter import messagebox

def abrir():
 
    #Crear ventana secundaria
    v = tk.Toplevel()
    v.configure(bg="#F5F5DC")
    v.geometry("450x350") 
    v.resizable(False, False)  #Evitar redimensionamiento

    color_guinda = "#800020" 
    
    def calc():
        
        try:
            #Intentar convertir el texto ingresado a número entero
            n = int(e.get())
        except ValueError:
            #Si no es un número válido, mostrar error
            messagebox.showerror("Error", "Número inválido. Debe ingresar un número entero")
            return
        
        #Validar que el número sea positivo (mayor a 0)
        if n <= 0:
            messagebox.showerror("Error", "Debe ser un número positivo mayor a 0")
            return
        
        #Generar la lista de números del 1 al N usando range
        numeros = list(range(1, n + 1))
        
        #Calcular la suma de todos los números de la secuencia
        suma = sum(numeros)
        
        #Formatear la secuencia para mejor visualización
        #Si la secuencia es muy larga, mostrar los primeros y últimos elementos
        if len(numeros) > 20:
            seq_text = f"[{numeros[0]}, {numeros[1]}, ..., {numeros[-2]}, {numeros[-1]}]"
            seq_detalle = f"({len(numeros)} números)"
        else:
            seq_text = str(numeros)
            seq_detalle = ""
        
        #Actualizar la etiqueta con los resultados
        resultado = f"Secuencia: {seq_text}\n"
        if seq_detalle:
            resultado += f"{seq_detalle}\n"
        resultado += f"Suma total: {suma:,}"
        
        l.config(text=resultado)
        
        #Limpiar el campo de entrada para el siguiente cálculo
        e.delete(0, tk.END)
        e.focus()
    
    #Título descriptivo de la funcionalidad
    titulo = tk.Label(v, text="SUMA ACUMULATIVA DEL 1 AL N", 
                      font=("Arial", 12, "bold"),
                      fg=color_guinda, bg="#F5F5DC")
    titulo.grid(row=0, column=0, columnspan=2, pady=10)
    
    #Subtítulo con explicación
    subtitulo = tk.Label(v, text="Ingrese un número N y se sumarán todos los números del 1 al N",
                         font=("Arial", 9, "italic"),
                         fg="#666666", bg="#F5F5DC")
    subtitulo.grid(row=1, column=0, columnspan=2, pady=(0, 10))
    
    #Etiqueta para el campo de entrada
    tk.Label(v, text="Ingrese un número N:", font=("Arial", 10, "bold"),
             bg="#F5F5DC", fg="#333333").grid(row=2, column=0, padx=10, pady=10, sticky="e")
    
    #Campo de entrada para el número
    e = tk.Entry(v, font=("Arial", 12), width=20, justify="center")
    e.grid(row=2, column=1, padx=10, pady=10)
    e.focus()
    
    #Botón Calcular
    btn_calcular = tk.Button(v, text="Calcular Suma", command=calc,
                             bg=color_guinda, fg="white",
                             font=("Arial", 10, "bold"),
                             activebackground="#A04030",
                             activeforeground="white",
                             relief="raised", bd=2, width=15)
    btn_calcular.grid(row=3, column=0, columnspan=2, pady=10)
    
    #Etiqueta para mostrar los resultados (secuencia y suma)
    l = tk.Label(v, text="", font=("Arial", 11),
                 bg="#F5F5DC", fg="#333333",
                 justify="left", wraplength=400)  # wraplength permite saltos de línea
    l.grid(row=4, column=0, columnspan=2, padx=20, pady=15)
    
    #Botón Salir
    btn_salir = tk.Button(v, text="Salir", command=v.destroy,
                          bg=color_guinda, fg="white",
                          font=("Arial", 10, "bold"),
                          activebackground="#A04030",
                          activeforeground="white",
                          relief="raised", bd=2, width=12)
    btn_salir.grid(row=5, column=0, columnspan=2, pady=10)
    
    #Configurar el espaciado de las columnas para centrar contenido
    v.grid_columnconfigure(0, weight=1)
    v.grid_columnconfigure(1, weight=1)
    
    #Vincular la tecla Enter para ejecutar el cálculo
    v.bind("<Return>", lambda event: calc())