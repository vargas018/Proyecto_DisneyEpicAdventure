import tkinter as tk
from tkinter import messagebox
import os # es el modulo para cargar archivos
import estado # importa el modulo de estado para acceder a la ventana y datos del jugador

_DIR = os.path.dirname(os.path.abspath(__file__))
_img_fondo = None  # referencia global para evitar garbage collection


def iniciar():
    estado.ventana.title("Disney's Epic Adventure")
    estado.ventana.geometry("1000x600")
    estado.ventana.resizable(False, False)
    _construir_ui()


def _construir_ui():
    global _img_fondo
    _limpiar_ventana()

    canvas = tk.Canvas(estado.ventana, width=1000, height=600, highlightthickness=0)
    _img_fondo = tk.PhotoImage(file=os.path.join(_DIR, "fondolauncher.png"))
    canvas.create_image(500, 340, image=_img_fondo)
    canvas.pack(fill="both", expand=True)

    btn_about = tk.Button(estado.ventana, text="About",
        font=("comfortaa", 12, "bold"), width=12,
        fg="white", bg="#e38424", activebackground="#2980b9",
        activeforeground="white", relief="flat", cursor="hand2",
        command=_mostrar_about)
    canvas.create_window(500, 500, window=btn_about)

    btn_comenzar = tk.Button(estado.ventana, text="Iniciar Juego",
        font=("comfortaa", 14, "bold"), width=12,
        bg="#3762b3", fg="white", activebackground="#27ae60",
        activeforeground="white", relief="flat", cursor="hand2",
        command=_iniciar_juego)
    canvas.create_window(500, 550, window=btn_comenzar)


def _mostrar_about():
    messagebox.showinfo("About", "Disney's Epic Adventure/Proyecto1/Jose Vargas")


def _iniciar_juego():
    import pantalla_inicio
    _limpiar_ventana()
    estado.ventana.geometry("800x900")
    pantalla_inicio.iniciar()


def _limpiar_ventana():
    for widget in estado.ventana.winfo_children():
        widget.destroy()
