import tkinter as tk
import random
import estado
from personaje import PERSONAJES_DATA, crear_personaje, esta_vivo


def iniciar():
    estado.ventana.title("Mapa - Disney's Epic Adventure")
    if not estado.hollows:
        _generar_hollows()
    _construir_ui()

#Genera aleatoriamente los equipos enemigos para las 5 tierras.
def _generar_hollows():
    nombres_jugador = [p['nombre'] for p in estado.jugador['equipo']]
    disponibles = [p for p in PERSONAJES_DATA if p[0] not in nombres_jugador]
    random.shuffle(disponibles)

    estado.hollows.clear()
    for _ in range(5):
        muestra = random.sample(disponibles, min(3, len(disponibles)))
        estado.hollows.append([crear_personaje(n, v, a, d) for n, v, a, d in muestra])


def _construir_ui():
    _limpiar_ventana()
    estado.ventana.configure(bg="#1a1a2e")

    nombre  = estado.jugador['nombre']
    equipo  = estado.jugador['equipo']
    puntaje = estado.jugador['puntaje']

    tk.Label(estado.ventana, bg="#1a1a2e", text=f"Guardian: {nombre}",
        font=("comfortaa", 16, "bold"), fg="white").pack(pady=5, padx=12)
    tk.Label(estado.ventana, bg="#1a1a2e",
        text=f" Puntaje: {puntaje} | Equipo: {len(equipo)} personajes",
        font=("comfortaa", 12), fg="white").pack(pady=5)
    tk.Label(estado.ventana, bg="#1a1a2e", text="Selecciona una tierra para pelear",
        font=("comfortaa", 14, "bold"), fg="white").pack(pady=15)

    frame_mapa = tk.Frame(estado.ventana, bg="#1a1a2e")
    frame_mapa.pack(pady=10)
# Dibuja un botón por cada tierra; rojo si tiene Hollow activo, verde si fue liberada
    for i, tierra in enumerate(estado.tierras):
        if i < len(estado.hollows) and estado.hollows[i] is not None:
            btn = tk.Button(frame_mapa,
                text=f"{tierra}\nHollow con {len(estado.hollows[i])} personajes",
                font=("comfortaa", 11, "bold"), width=20, height=3,
                bg="#e74c3c", fg="white", cursor="hand2",
                command=lambda idx=i: _ir_a_batalla(idx))
            btn.grid(row=i // 3, column=i % 3, padx=10, pady=10)
        else:
            btn = tk.Button(frame_mapa, text=f"{tierra}\nLiberada!",
                font=("comfortaa", 11, "bold"), width=20, height=3,
                bg="#2ecc71", fg="white", state="disabled")
            btn.grid(row=i // 3, column=i % 3, padx=10, pady=10)

    tk.Label(estado.ventana, bg="#1a1a2e", text="Tu equipo:",
        font=("comfortaa", 12, "bold"), fg="white").pack(pady=(20, 5))
    for p in equipo:
        estado_str = f"HP: {p['vida']}/{p['vida_max']}" if esta_vivo(p) else "KO"
        tk.Label(estado.ventana, bg="#1a1a2e",
            text=f"{p['nombre']} - {estado_str} | ATK:{p['ataque']} DEF:{p['defensa']}",
            font=("comfortaa", 10), fg="white").pack()


def _ir_a_batalla(indice_hollow):
    import pantalla_batalla
    estado.ventana.geometry("800x600")
    pantalla_batalla.iniciar(indice_hollow)


def _limpiar_ventana():
    for widget in estado.ventana.winfo_children():
        widget.destroy()
