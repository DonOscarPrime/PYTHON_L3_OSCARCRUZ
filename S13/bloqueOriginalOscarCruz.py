# ------------------ HISTORIAL DE ACCIONES ------------------
ultima_accion = []
# ------------------ FUNCIONES AUXILIARES ------------------
""" Revierte la última acción realizada restaurando los archivos a su ubicación original. """
def deshacer_accion():
    global ultima_accion
    if not ultima_accion:
        return {ultima_accion_vacia}
    # Mover cada archivo de regreso a su ubicación original
    for destino, origen in reversed(ultima_accion):
        if Path(destino).exists():
            shutil.move(destino, origen)
            
    # Obtener la carpeta base donde se organizó
    primer_origen = ultima_accion[0][1] 
    carpeta_base = Path(primer_origen).parent
    categorias = list(CATEGORIES.keys())
    categorias.append("Otros")  
    for categoria in categorias:
        ruta = carpeta_base / categoria  
        if not ruta.exists():
            continue
        if not ruta.is_dir():
            continue
        contenido = list(ruta.iterdir())
        if len(contenido) > 0:
            continue
        # Si está vacía, la eliminamos
        ruta.rmdir()
    # Borrar registro de la última acción
    ultima_accion = []
    return {msg_desacer_accion}