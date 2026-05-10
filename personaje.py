import os
# esta es la ruta de la carpeta del proyecto
_DIR = os.path.dirname(os.path.abspath(__file__))

PERSONAJES_DATA = [
    ("Socrates", 140, 20, 11),
    ("Wescol",   100, 15, 12),
    ("La K",     120, 22, 12),
    ("Pirlo",    126, 18, 11),
    ("trump",     85, 30, 12),
    ("Javanka",   70, 14, 13),
    ("Toledo",   130, 13,  8),
    ("Gima",      86, 20,  9),
    ("rubiuh",   180, 12, 11),
    ("Stiven",   100, 15,  7),
    ("Mulan",    130, 17, 11),
    ("Hercules", 140, 14,  7),
    ("Buzz",      90, 10, 15),
    ("Platon",    95, 13, 12),
    ("Aribela",   87,  9, 15),
]


def crear_personaje(nombre, vida, ataque, defensa):
    return {
        'nombre': nombre,
        'vida_max': vida,
        'vida': vida,
        'ataque': ataque,
        'defensa': defensa,
    }


def esta_vivo(p):
    return p['vida'] > 0

#Aplica daño a un personaje y retorna el daño real recibido
def recibir_danio(p, atk_enemigo):
    danio = max(atk_enemigo - p['defensa'], 1)
    p['vida'] = max(p['vida'] - danio, 0)
    return danio


def restaurar_vida(p):
    p['vida'] = p['vida_max']

#Escribe el resultado de la partida al final del archivo estadisticas.txt.
def guardar_estadisticas(nombre, puntaje, resultado, equipo):
    ruta = os.path.join(_DIR, "estadisticas.txt")
    with open(ruta, "a", encoding="utf-8") as f:
        f.write(f"Jugador  : {nombre}\n")
        f.write(f"Resultado: {resultado}\n")
        f.write(f"Puntaje  : {puntaje}\n")
        f.write("Equipo final:\n")
        for p in equipo:
            estado_str = f"HP {p['vida']}/{p['vida_max']}" if esta_vivo(p) else "KO"
            f.write(f"  {p['nombre']} ({estado_str})\n")
        f.write("\n")
