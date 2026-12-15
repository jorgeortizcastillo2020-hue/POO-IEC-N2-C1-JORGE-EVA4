"""Operaciones de negocio para el recurso comments de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import comments_url


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def get_comments(tabla: PrettyTable):
    """Carga los comentarios en la tabla recibida y la devuelve."""
    respuesta = requests.get(comments_url)

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id', 'Id Publicación', 'Nombre', 'Correo', 'Comentario']
        tabla.max_width = {
            'Id': 10,
            'Id Publicación': 14,
            'Nombre': 30,
            'Correo': 30,
            'Comentario': 80
        }

        for comentario in respuesta.json():
            tabla.add_row([
                comentario['id'],
                comentario['postId'],
                comentario['name'],
                comentario['email'],
                comentario['body']
            ])
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió comentarios.')
    else:
        print(f'No se pudieron obtener los comentarios (código HTTP {respuesta.status_code}).')

    return tabla


def get_comment_by_id(comment_id):
    """Obtiene y devuelve un comentario por su ID."""
    respuesta = requests.get(f'{comments_url}/{comment_id}')

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió el comentario {comment_id}.')
    else:
        print(f'No se pudo obtener el comentario {comment_id} (código HTTP {respuesta.status_code}).')

    return None


def post_comments(postId, name, email, body):
    """Crea un comentario asociado a la publicación indicada."""
    comentario = {
        'postId': postId,
        'name': name,
        'email': email,
        'body': body
    }
    respuesta = requests.post(comments_url, json=comentario)

    if _respuesta_exitosa(respuesta):
        print('Comentario creado con éxito:')
        if respuesta.content:
            print(f'Info del comentario: {respuesta.json()}')
    else:
        print(f'No se pudo crear el comentario (código HTTP {respuesta.status_code}).')


def update_comment(comment_id, post_id, name, email, body):
    """Actualiza los datos de un comentario existente."""
    comentario = {
        'postId': post_id,
        'name': name,
        'email': email,
        'body': body
    }
    respuesta = requests.put(f'{comments_url}/{comment_id}', json=comentario)

    if _respuesta_exitosa(respuesta):
        print('Comentario actualizado con éxito:')
        if respuesta.content:
            print(f'Info del comentario: {respuesta.json()}')
    else:
        print(f'No se pudo actualizar el comentario (código HTTP {respuesta.status_code}).')


def delete_comment(comment_id):
    """Elimina el comentario indicado por su ID."""
    respuesta = requests.delete(f'{comments_url}/{comment_id}')

    if _respuesta_exitosa(respuesta):
        print(f'Comentario {comment_id} eliminado con éxito.')
    else:
        print(f'No se pudo eliminar el comentario (código HTTP {respuesta.status_code}).')
