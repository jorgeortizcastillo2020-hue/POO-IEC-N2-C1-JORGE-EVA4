"""Operaciones de negocio para el recurso photos de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import photos_url

# La API devuelve 5000 fotos; se muestran solo las primeras para no
# saturar la consola.
LIMITE_FILAS = 50


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def get_photos(tabla: PrettyTable):
    """Carga las primeras fotos en la tabla recibida y la devuelve."""
    respuesta = requests.get(photos_url)

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id', 'Id Álbum', 'Título', 'URL', 'URL miniatura']
        tabla.max_width = {
            'Id': 10,
            'Id Álbum': 10,
            'Título': 40,
            'URL': 40,
            'URL miniatura': 40
        }

        fotos = respuesta.json()
        for foto in fotos[:LIMITE_FILAS]:
            tabla.add_row([
                foto['id'],
                foto['albumId'],
                foto['title'],
                foto['url'],
                foto['thumbnailUrl']
            ])
        if len(fotos) > LIMITE_FILAS:
            print(f'Mostrando las primeras {LIMITE_FILAS} de {len(fotos)} fotos.')
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió fotos.')
    else:
        print(f'No se pudieron obtener las fotos (código HTTP {respuesta.status_code}).')

    return tabla


def get_photo_by_id(photo_id):
    """Obtiene y devuelve una foto por su ID."""
    respuesta = requests.get(f'{photos_url}/{photo_id}')

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió la foto {photo_id}.')
    else:
        print(f'No se pudo obtener la foto {photo_id} (código HTTP {respuesta.status_code}).')

    return None


def post_photos(albumId, title, url, thumbnailUrl):
    """Crea una foto asociada al álbum indicado."""
    foto = {
        'albumId': albumId,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnailUrl
    }
    respuesta = requests.post(photos_url, json=foto)

    if _respuesta_exitosa(respuesta):
        print('Foto creada con éxito:')
        if respuesta.content:
            print(f'Info de la foto: {respuesta.json()}')
    else:
        print(f'No se pudo crear la foto (código HTTP {respuesta.status_code}).')


def update_photo(photo_id, album_id, title, url, thumbnail_url):
    """Actualiza los datos de una foto existente."""
    foto = {
        'albumId': album_id,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnail_url
    }
    respuesta = requests.put(f'{photos_url}/{photo_id}', json=foto)

    if _respuesta_exitosa(respuesta):
        print('Foto actualizada con éxito:')
        if respuesta.content:
            print(f'Info de la foto: {respuesta.json()}')
    else:
        print(f'No se pudo actualizar la foto (código HTTP {respuesta.status_code}).')


def delete_photo(photo_id):
    """Elimina la foto indicada por su ID."""
    respuesta = requests.delete(f'{photos_url}/{photo_id}')

    if _respuesta_exitosa(respuesta):
        print(f'Foto {photo_id} eliminada con éxito.')
    else:
        print(f'No se pudo eliminar la foto (código HTTP {respuesta.status_code}).')
