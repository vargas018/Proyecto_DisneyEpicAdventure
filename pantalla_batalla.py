import tkinter as tk
from tkinter import messagebox
import random
import estado
from personaje import esta_vivo, recibir_danio, restaurar_vida, guardar_estadisticas

BG_DEEP  = "#0d0d1a"
BG_MAIN  = "#1a1a2e"
BG_CARD  = "#16213e"
BG_PANEL = "#0f3460"
FG_WHITE = "#ffffff"
FG_LAVA  = "#ccd6f6"
FG_MUTED = "#8892b0"
FG_GOLD  = "#e2b96f"
RED      = "#e74c3c"
BLUE     = "#3498db"
GREEN    = "#2ecc71"
ACCENT   = "#e94560"
PURPLE   = "#533483"

_bat = {
    'indice_hollow':    0,
    'tierra':           '',
    'equipo_jugador':   [],
    'equipo_hollow':    [],
    'personaje_jugador': None,
    'personaje_hollow':  None,
    'log_mensajes':     [],
    'texto_log':        None,
}


def iniciar(indice_hollow):
    _bat['indice_hollow']     = indice_hollow
    _bat['tierra']            = estado.tierras[indice_hollow]
    _bat['equipo_jugador']    = estado.jugador['equipo']
    _bat['equipo_hollow']     = list(estado.hollows[indice_hollow])
    _bat['log_mensajes']      = []
    _bat['texto_log']         = None
    _bat['personaje_jugador'] = _buscar_vivo(_bat['equipo_jugador'], 0)
    _bat['personaje_hollow']  = _buscar_vivo(_bat['equipo_hollow'], 0)
    _construir_ui()


def _buscar_vivo(equipo, indice):
    if indice >= len(equipo): # Caso base: se recorrió todo el equipo
        return None
    if esta_vivo(equipo[indice]):  # Caso base: encontró un personaje vivo
        return equipo[indice]
    return _buscar_vivo(equipo, indice + 1)  # Caso recursivo: siguiente personaje
 

def _agregar_log(mensaje):
    _bat['texto_log'].config(state="normal")
    _bat['texto_log'].insert("end", mensaje + "\n")
    _bat['texto_log'].see("end")
    _bat['texto_log'].config(state="disabled")


def _log(mensaje):
    _bat['log_mensajes'].append(mensaje)
    _agregar_log(mensaje)


def _atacar():
    pj = _bat['personaje_jugador']
    ph = _bat['personaje_hollow']
    danio = recibir_danio(ph, pj['ataque'])
    _log(f"⚔  {pj['nombre']} ataca a {ph['nombre']} por {danio} de daño!")

    if not esta_vivo(ph):
        _log(f"💀 {ph['nombre']} quedó KO!")
        restaurar_vida(ph)
        _bat['equipo_jugador'].append(ph)
        _bat['equipo_hollow'].remove(ph)
        estado.jugador['puntaje'] += 1
        _log(f"✨ {ph['nombre']} ahora es tuyo!  Puntaje: {estado.jugador['puntaje']}")
        _turno_recursivo()
        return

    _turno_hollow()

# Ejecuta el turno del Hollow .
def _turno_hollow():
    pj = _bat['personaje_jugador']
    ph = _bat['personaje_hollow']
    accion = random.choice(["atacar", "atacar", "cambiar"])
# # Filtra personajes vivos del hollow que no sean el actual
    if accion == "cambiar":
        vivos = [p for p in _bat['equipo_hollow'] if esta_vivo(p) and p is not ph]
        if vivos:
            nuevo = random.choice(vivos)
            _log(f"🔄 Hollow cambia a {nuevo['nombre']}!")
            _bat['personaje_hollow'] = nuevo
            _construir_ui()
            return
# # Si no hay otros vivos, el hollow ataca igual
    danio = recibir_danio(pj, ph['ataque'])
    _log(f"🩸 {ph['nombre']} te ataca por {danio} de daño!")

    if not esta_vivo(pj):
        _log(f"💀 {pj['nombre']} quedó KO!")
        restaurar_vida(pj)
        _bat['equipo_hollow'].append(pj)
        _bat['equipo_jugador'].remove(pj)
        _log(f"😈 Hollow capturó a {pj['nombre']}!")
        _turno_recursivo()
        return

    _construir_ui()


def _turno_recursivo():
    siguiente_hollow  = _buscar_vivo(_bat['equipo_hollow'], 0)
    siguiente_jugador = _buscar_vivo(_bat['equipo_jugador'], 0)

    if siguiente_hollow is None:
        estado.hollows[_bat['indice_hollow']] = None
        messagebox.showinfo("¡Victoria!", f"Derrotaste al Hollow de {_bat['tierra']}!")
        for p in _bat['equipo_jugador']:
            restaurar_vida(p)
        if all(h is None for h in estado.hollows):
            guardar_estadisticas(
                estado.jugador['nombre'], estado.jugador['puntaje'],
                "VICTORIA", _bat['equipo_jugador']
            )
            messagebox.showinfo("¡Juego completado!", "¡Liberaste todas las tierras!")
        import pantalla_mapa
        _limpiar_ventana()
        estado.ventana.geometry("900x650")
        pantalla_mapa.iniciar()
        return

    if siguiente_jugador is None:
        guardar_estadisticas(
            estado.jugador['nombre'], estado.jugador['puntaje'],
            "DERROTA", estado.jugador['equipo']
        )
        messagebox.showinfo("Derrota", "Te quedaste sin personajes...")
        estado.hollows.clear()
        import launcher
        _limpiar_ventana()
        estado.ventana.geometry("1000x600")
        launcher.iniciar()
        return

    _bat['personaje_hollow']  = siguiente_hollow
    _bat['personaje_jugador'] = siguiente_jugador
    _construir_ui()


def _mostrar_cambio():
    vivos = [p for p in _bat['equipo_jugador']
             if esta_vivo(p) and p is not _bat['personaje_jugador']]
    if not vivos:
        messagebox.showwarning("Sin cambios", "¡No tenés otros personajes vivos!")
        return

    vc = tk.Toplevel(estado.ventana)
    vc.title("Cambiar personaje")
    vc.geometry("320x320")
    vc.configure(bg=BG_MAIN)
    vc.resizable(False, False)

    tk.Frame(vc, bg=ACCENT, height=3).pack(fill="x")
    tk.Label(vc, text="Elegir personaje",
             font=("Georgia", 13, "bold"),
             fg=FG_WHITE, bg=BG_MAIN).pack(pady=(14, 8))

    for p in vivos:
        pct   = p['vida'] / p['vida_max'] if p['vida_max'] > 0 else 0
        color = GREEN if pct > 0.5 else FG_GOLD if pct > 0.25 else RED
        btn = tk.Button(
            vc,
            text=f"{p['nombre']}   HP {p['vida']}/{p['vida_max']}",
            font=("Courier", 10, "bold"),
            bg=BG_CARD, fg=color,
            activebackground=BG_PANEL, activeforeground=FG_WHITE,
            bd=0, padx=10, pady=8, width=28, cursor="hand2",
            command=lambda per=p, v=vc: _cambiar_personaje(per, v)
        )
        btn.pack(pady=4, padx=20)

    tk.Frame(vc, bg=ACCENT, height=1).pack(fill="x", side="bottom")


def _cambiar_personaje(nuevo_personaje, ventana_cambio):
    ventana_cambio.destroy()
    _log(f"🔄 Cambiaste a {nuevo_personaje['nombre']}!")
    _bat['personaje_jugador'] = nuevo_personaje
    _turno_hollow()


def _barra_hp(parent, vida, vida_max, ancho=180):
    pct   = max(0, vida / vida_max) if vida_max > 0 else 0
    color = GREEN if pct > 0.5 else FG_GOLD if pct > 0.25 else RED
    contenedor = tk.Frame(parent, bg=BG_DEEP, width=ancho, height=12)
    contenedor.pack_propagate(False)
    contenedor.pack(pady=3)
    fill = tk.Frame(contenedor, bg=color, width=int(ancho * pct), height=12)
    fill.place(x=0, y=0)
    return contenedor


def _tarjeta_personaje(parent, titulo, personaje, color_nombre, bg=BG_CARD):
    frame = tk.Frame(parent, bg=bg, padx=18, pady=14)
    tk.Label(frame, text=titulo,
             font=("comfortaa", 9, "bold italic"),
             fg=FG_MUTED, bg=bg).pack()
    if personaje:
        tk.Label(frame, text=personaje['nombre'],
                 font=("comfortaa", 15, "bold"),
                 fg=color_nombre, bg=bg).pack(pady=(4, 2))
        _barra_hp(frame, personaje['vida'], personaje['vida_max'])
        tk.Label(frame,
                 text=f"HP  {personaje['vida']} / {personaje['vida_max']}",
                 font=("Courier", 9), fg=FG_LAVA, bg=bg).pack()
        tk.Label(frame,
                 text=f"ATK {personaje['ataque']}   DEF {personaje['defensa']}",
                 font=("Courier", 9), fg=FG_MUTED, bg=bg).pack(pady=(2, 0))
    else:
        tk.Label(frame, text="— sin personaje —",
                 font=("Courier", 10), fg=FG_MUTED, bg=bg).pack(pady=10)
    return frame


def _construir_ui():
    _limpiar_ventana()
    estado.ventana.configure(bg=BG_MAIN)

    pj     = _bat['personaje_jugador']
    ph     = _bat['personaje_hollow']
    nombre = estado.jugador['nombre']
    tierra = _bat['tierra']

    header = tk.Frame(estado.ventana, bg=BG_DEEP)
    header.pack(fill="x")
    tk.Frame(header, bg=ACCENT, height=3).pack(fill="x")
    tk.Label(header, text=f"  BATALLA EN  {tierra.upper()}   ",
             font=("comfortaa", 14, "bold"),
             fg=FG_WHITE, bg=BG_DEEP, pady=10).pack()
    tk.Frame(header, bg=BG_PANEL, height=1).pack(fill="x")

    arena = tk.Frame(estado.ventana, bg=BG_MAIN)
    arena.pack(pady=14, padx=20)

    card_j = _tarjeta_personaje(arena, titulo=f"Guardian: {nombre}",
                                 personaje=pj, color_nombre="#64b5f6", bg=BG_CARD)
    card_j.grid(row=0, column=0, padx=10)

    vs_frame = tk.Frame(arena, bg=BG_MAIN)
    vs_frame.grid(row=0, column=1, padx=20)
    tk.Label(vs_frame, text="VS",
             font=("comfortaa", 22, "bold"), fg=ACCENT, bg=BG_MAIN).pack()
    tk.Label(vs_frame, text="✦",
             font=("Arial", 12), fg=PURPLE, bg=BG_MAIN).pack()

    card_h = _tarjeta_personaje(arena, titulo="Hollow",
                                 personaje=ph, color_nombre=RED, bg=BG_CARD)
    card_h.grid(row=0, column=2, padx=10)

    log_frame = tk.Frame(estado.ventana, bg=BG_CARD, padx=6, pady=6)
    log_frame.pack(fill="x", padx=24, pady=(4, 8))
    tk.Label(log_frame, text="▸ Registro de batalla",
             font=("Courier", 8, "bold"), fg=FG_MUTED, bg=BG_CARD).pack(anchor="w", padx=4)

    _bat['texto_log'] = tk.Text(
        log_frame, height=7, width=68,
        font=("Courier", 9), bg=BG_DEEP, fg=FG_LAVA,
        insertbackground=FG_WHITE, relief="flat", bd=0, state="disabled"
    )
    _bat['texto_log'].pack(padx=4, pady=(2, 4))

    sb = tk.Scrollbar(log_frame, command=_bat['texto_log'].yview,
                      bg=BG_CARD, troughcolor=BG_DEEP,
                      activebackground=BG_PANEL, width=8)
    sb.pack(side="right", fill="y")
    _bat['texto_log'].configure(yscrollcommand=sb.set)

    for msg in _bat['log_mensajes']:
        _agregar_log(msg)

    btn_frame = tk.Frame(estado.ventana, bg=BG_MAIN)
    btn_frame.pack(pady=8)

    def estilo_btn(parent, texto, color, comando):
        b = tk.Button(parent, text=texto,
            font=("Georgia", 11, "bold"), bg=color, fg=FG_WHITE,
            activebackground=BG_DEEP, activeforeground=FG_WHITE,
            relief="flat", bd=0, padx=22, pady=10, cursor="hand2",
            command=comando)
        b.pack(side="left", padx=10)
        b.bind("<Enter>", lambda e: b.configure(bg=BG_PANEL))
        b.bind("<Leave>", lambda e: b.configure(bg=color))
        return b

    estilo_btn(btn_frame, "⚔  Atacar",  RED,  _atacar)
    estilo_btn(btn_frame, "🔄  Cambiar", BLUE, _mostrar_cambio)

    tk.Frame(estado.ventana, bg=BG_DEEP, height=2).pack(fill="x", side="bottom")
    pie = tk.Frame(estado.ventana, bg=BG_DEEP)
    pie.pack(fill="x", side="bottom")
    tk.Label(pie,
             text=f"Puntaje: {estado.jugador['puntaje']}   |   "
                  f"Tu equipo: {sum(1 for p in _bat['equipo_jugador'] if esta_vivo(p))} vivos   |   "
                  f"Hollows restantes: {sum(1 for p in _bat['equipo_hollow'] if esta_vivo(p))}",
             font=("Courier", 9), fg=FG_MUTED, bg=BG_DEEP, pady=5).pack()


def _limpiar_ventana():
    for widget in estado.ventana.winfo_children():
        widget.destroy()
