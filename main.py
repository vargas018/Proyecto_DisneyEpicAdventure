import tkinter as tk
import shutil
import os
import estado
import launcher

_DIR = os.path.dirname(os.path.abspath(__file__))

# Copia el pgn original sin que este en la carpeta
_src = os.path.join(_DIR, "..", "Proyectos de Progra final", "fondolauncher.png")
_dst = os.path.join(_DIR, "fondolauncher.png")
if not os.path.exists(_dst) and os.path.exists(_src):
    shutil.copy(_src, _dst)

#codgio principal para lanzar el juego
if __name__ == "__main__":
    ventana = tk.Tk()
    estado.ventana = ventana
    launcher.iniciar()
    ventana.mainloop()
