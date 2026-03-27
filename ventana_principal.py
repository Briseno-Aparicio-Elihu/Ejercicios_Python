import tkinter as tk

import sueldo
import parque
import tienda
import validar_numeros
import suma_n
import suma_acumulativa
import suma_hasta_100
import trabajadores

def abrir_menu():
    v = tk.Tk()
    v.title("Menu Principal")
    
    color_guinda = "#800020" 
    
    # Configurar color de fondo de la ventana
    v.configure(bg="#F5F5DC")
    
    #Título
    titulo = tk.Label(v, text="MENU PRINCIPAL", font=("Arial", 16, "bold"), 
                      fg=color_guinda, bg="#F5F5DC")
    titulo.grid(row=0, column=0, columnspan=2, pady=10)
    
    #Estilo común para los botones
    estilo_boton = {
        "width": 25,
        "bg": color_guinda,
        "fg": "white",
        "font": ("Arial", 10, "bold"),
        "activebackground": "#A04030",
        "activeforeground": "white",
        "relief": "raised",
        "bd": 2
    }

    tk.Button(v, text="1 Sueldos", command=sueldo.abrir, **estilo_boton).grid(row=1, column=0, padx=10, pady=5)
    tk.Button(v, text="2 Parque", command=parque.abrir, **estilo_boton).grid(row=1, column=1, padx=10, pady=5)

    tk.Button(v, text="3 Tienda", command=tienda.abrir, **estilo_boton).grid(row=2, column=0, padx=10, pady=5)
    tk.Button(v, text="4 Validar numeros", command=validar_numeros.abrir, **estilo_boton).grid(row=2, column=1, padx=10, pady=5)

    tk.Button(v, text="5 Suma n", command=suma_n.abrir, **estilo_boton).grid(row=3, column=0, padx=10, pady=5)
    tk.Button(v, text="6 Suma acumulativa", command=suma_acumulativa.abrir, **estilo_boton).grid(row=3, column=1, padx=10, pady=5)

    tk.Button(v, text="7 Suma hasta 100", command=suma_hasta_100.abrir, **estilo_boton).grid(row=4, column=0, padx=10, pady=5)
    tk.Button(v, text="8 Trabajadores", command=trabajadores.abrir, **estilo_boton).grid(row=4, column=1, padx=10, pady=5)

    #Botón Salir
    btn_salir = tk.Button(v, text="Salir", command=v.destroy, **estilo_boton)
    btn_salir.grid(row=5, column=0, columnspan=2, pady=10)
    
    #Configurar el grid para que se expanda correctamente
    v.grid_columnconfigure(0, weight=1)
    v.grid_columnconfigure(1, weight=1)
    
    v.mainloop()