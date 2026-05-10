import tkinter as tk
from tkinter import messagebox, ttk
import estado
from personaje import PERSONAJES_DATA, crear_personaje

#todas empiezan vacias para despues agregar algo y que no se pierda o resetee
_vars_checkbox = []
_nombre_jugador = None
_avatar_selec = None
_label_contador = None
_btn_iniciar = None

#    Punto de entrada de la pantalla de selección. Reinicia la lista de checkboxes y construye la interfaz
def iniciar():
    global _vars_checkbox
    _vars_checkbox = []
    estado.ventana.title("Disney's Epic Adventure - Selección")
    _construir_ui()


def _construir_ui():
    global _nombre_jugador, _avatar_selec, _label_contador, _btn_iniciar, _vars_checkbox

    _limpiar_ventana()

    _nombre_jugador = tk.StringVar()
    _avatar_selec = tk.StringVar(value="Avatar 1")

    s = ttk.Style()
    s.configure("Iniciar.TButton", foreground="#2ecc71", font=("comfortaa", 12, "bold"))
    s.map("Iniciar.TButton", foreground=[("active", "#27ae60")])

    canvas = tk.Canvas(estado.ventana, width=800, height=900, bg="#1a1a2e", highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    canvas.create_text(400, 35, text="Disney's Epic Adventure",
        font=("comfortaa", 26, "bold"), fill="#f1c40f")

    canvas.create_text(400, 70, text="Ingresa un nombre",
        font=("comfortaa", 14, "bold"), fill="#f1c40f")

    entry_name = tk.Entry(estado.ventana, textvariable=_nombre_jugador,
        font=("comfortaa", 12, "bold"), width=20, fg="Black",
        relief="flat", bg="#e6e9ed", bd=2)
    canvas.create_window(400, 105, window=entry_name)

    canvas.create_text(400, 140, text="Elige un avatar",
        font=("comfortaa", 12, "bold"), fill="#f1c40f")

    frame_avatares = tk.Frame(estado.ventana, bg="#1a1a2e")
    for va in ["Caveira", "Rodrigo De Paul", "Jeff bezos"]:
        tk.Radiobutton(frame_avatares, text=va, variable=_avatar_selec,
            value=va, font=("comfortaa", 12), bg="#1a1a2e", fg="white",
            cursor="hand2", selectcolor="#2c3e50", activebackground="#1a1a2e",
            activeforeground="white").pack(side="left", padx=15)
    canvas.create_window(400, 180, window=frame_avatares)

    canvas.create_text(400, 210, text="Elige exactamente 3",
        font=("comfortaa", 12, "bold"), fill="#f1c40f")

    _vars_checkbox = []
    frame_lista = tk.Frame(estado.ventana, bg="#2c3e50", bd=2, relief="groove")
    for nombre, vida, ataque, defensa in PERSONAJES_DATA:
        var = tk.BooleanVar()
        _vars_checkbox.append((var, nombre))
        fila = tk.Frame(frame_lista, bg="#2c3e50")
        fila.pack(anchor="w", padx=10, pady=2, fill="x")
        tk.Checkbutton(fila, variable=var, bg="#2c3e50", fg="black",
            activebackground="#b5b5b5", cursor="hand2",
            command=_validar_seleccion).pack(side="left")
        tk.Label(fila,
            text=f"{nombre:<18} HP: {vida:>3} ATK:{ataque:>3} DEF:{defensa:>3}",
            font=("comfortaa", 10), bg="#2c3e50", fg="#ecf0f1").pack(side="left")
    canvas.create_window(400, 480, window=frame_lista, width=500, height=480)

    _label_contador = tk.Label(estado.ventana, text="seleccionados: 0 / 3",
        font=("comfortaa", 12), fg="gray", bg="#1a1a2e")
    canvas.create_window(400, 780, window=_label_contador)

    _btn_iniciar = tk.Button(estado.ventana, text="Juego nuevo",
        font=("comfortaa", 13, "bold"), width=12, bg="#2ecc48",
        state="disabled", fg="white", activebackground="red",
        activeforeground="red", cursor="hand2", relief="flat",
        command=_iniciar_juego)
    canvas.create_window(400, 830, window=_btn_iniciar)

#    Se ejecuta cada vez que el jugador marca o desmarca un checkbox. Cuenta cuántos personajes están seleccionados y actualiza el contador y
 #   el estado del botón de inicio
def _validar_seleccion():
    cantidad = sum(1 for var, _ in _vars_checkbox if var.get())
    _label_contador.config(text=f"seleccionados: {cantidad} / 3")
    if cantidad == 3:
        _label_contador.config(fg="#2ecc71")
        _btn_iniciar.config(state="normal")
    elif cantidad > 3:
        messagebox.showwarning("Número inválido", "Elige exactamente 3 personajes")
        _label_contador.config(fg="#e74c3c")
        _btn_iniciar.config(state="disabled")
    else:
        color = "#e74c3c" if cantidad > 0 else "gray"
        _label_contador.config(fg=color)
        _btn_iniciar.config(state="disabled")

#Valida el nombre del jugador y construye el equipo inicial seleccionado.
def _iniciar_juego():
    nombre = _nombre_jugador.get().strip()
    if not nombre:
        messagebox.showwarning("Falta nombre", "Por favor ingresa un nombre")
        return
   # Construye la lista de personajes seleccionados buscando sus datos en PERSONAJES_DATA
    seleccionados = []
    for var, nom in _vars_checkbox:
        if var.get():
            for n, v, a, d in PERSONAJES_DATA:
                if n == nom:
                    seleccionados.append(crear_personaje(n, v, a, d))
 # Inicializa el estado global del jugador
    estado.jugador['nombre'] = nombre
    estado.jugador['avatar'] = _avatar_selec.get()
    estado.jugador['equipo'] = seleccionados
    estado.jugador['puntaje'] = 0
    estado.hollows.clear()

    import pantalla_mapa
    _limpiar_ventana()
    estado.ventana.geometry("900x650")
    pantalla_mapa.iniciar()


def _limpiar_ventana():
    for widget in estado.ventana.winfo_children():
        widget.destroy()
