"""Interfaz de usuario para las operaciones disponibles sobre photos."""

from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_photos import (
    get_photos,
    get_photo_by_id,
    post_photos,
    update_photo,
    delete_photo
)


def _solicitar_entero(mensaje):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_texto(mensaje):
    """Solicita un texto y repite la entrada mientras esté vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print('Este campo no puede quedar vacío.')


def _solicitar_url(mensaje):
    """Solicita una URL que comience con http o https"""
    while True:
        url = _solicitar_texto(mensaje)
        if url.startswith(('http://', 'https://')) and ' ' not in url:
            return url
        print('Ingrese una URL válida que comience con http:// o https://.')


def _solicitar_id_photo():
    """Solicita un ID de foto dentro del rango disponible."""
    while True:
        id_photo = _solicitar_entero('Ingrese ID de la foto [1-5000]: ')
        if 1 <= id_photo <= 5000:
            return id_photo
        print('El ID de la foto debe estar entre 1 y 5000.')


def _solicitar_id_album():
    """Solicita el ID del álbum al que pertenece la foto."""
    while True:
        id_album = _solicitar_entero('Ingrese ID del álbum [1-100]: ')
        if 1 <= id_album <= 100:
            return id_album
        print('El ID del álbum debe estar entre 1 y 100.')


def obtener_photos():
    """Consulta las fotos en negocio y las muestra en una tabla."""
    tabla_photos = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_photos = get_photos(tabla_photos)

    if len(tabla_photos.rows) > 0:
        print(tabla_photos)


def obtener_photo_por_id():
    """Solicita un ID y muestra la foto correspondiente."""
    id_photo = _solicitar_id_photo()
    foto = get_photo_by_id(id_photo)
    if foto is None:
        return

    tabla_photo = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_photo.field_names = ['Id', 'Id Álbum', 'Título', 'URL', 'URL miniatura']
    tabla_photo.max_width = {'Título': 40, 'URL': 40, 'URL miniatura': 40}
    tabla_photo.add_row([
        foto['id'],
        foto['albumId'],
        foto['title'],
        foto['url'],
        foto['thumbnailUrl']
    ])
    print(tabla_photo)


def crear_photo():
    """Solicita los datos requeridos y crea una foto."""
    id_album = _solicitar_id_album()
    titulo = _solicitar_texto('Título de la foto: ')
    url = _solicitar_url('URL de la foto: ')
    miniatura = _solicitar_url('URL de la miniatura: ')

    post_photos(id_album, titulo, url, miniatura)


def actualizar_photo():
    """Solicita los datos de una foto y actualiza sus campos."""
    id_photo = _solicitar_id_photo()
    id_album = _solicitar_id_album()
    titulo = _solicitar_texto('Nuevo título de la foto: ')
    url = _solicitar_url('Nueva URL de la foto: ')
    miniatura = _solicitar_url('Nueva URL de la miniatura: ')

    update_photo(id_photo, id_album, titulo, url, miniatura)


def eliminar_photo():
    """Solicita el ID de una foto y la elimina."""
    id_photo = _solicitar_id_photo()
    delete_photo(id_photo)
