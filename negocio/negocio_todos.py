"""Operaciones de negocio para el recurso todos de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import todos_url


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def formatear_estado(completed):
    """Convierte el valor booleano completed en un texto legible."""
    return 'Completada' if completed else 'Pendiente'


def get_todos(tabla: PrettyTable):
    """Carga las tareas en la tabla recibida y la devuelve."""
    respuesta = requests.get(todos_url)

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Estado']
        tabla.max_width = {
            'Id': 10,
            'Id Usuario': 10,
            'Título': 60,
            'Estado': 12
        }

        for tarea in respuesta.json():
            tabla.add_row([
                tarea['id'],
                tarea['userId'],
                tarea['title'],
                formatear_estado(tarea['completed'])
            ])
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió tareas.')
    else:
        print(f'No se pudieron obtener las tareas (código HTTP {respuesta.status_code}).')

    return tabla


def get_todo_by_id(todo_id):
    """Obtiene y devuelve una tarea por su ID."""
    respuesta = requests.get(f'{todos_url}/{todo_id}')

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió la tarea {todo_id}.')
    else:
        print(f'No se pudo obtener la tarea {todo_id} (código HTTP {respuesta.status_code}).')

    return None


def post_todos(userId, title, completed):
    """Crea una tarea asociada al usuario indicado (completed es booleano)."""
    tarea = {
        'userId': userId,
        'title': title,
        'completed': completed
    }
    respuesta = requests.post(todos_url, json=tarea)

    if _respuesta_exitosa(respuesta):
        print('Tarea creada con éxito:')
        if respuesta.content:
            print(f'Info de la tarea: {respuesta.json()}')
    else:
        print(f'No se pudo crear la tarea (código HTTP {respuesta.status_code}).')


def update_todo(todo_id, user_id, title, completed):
    """Actualiza los datos de una tarea existente."""
    tarea = {
        'userId': user_id,
        'title': title,
        'completed': completed
    }
    respuesta = requests.put(f'{todos_url}/{todo_id}', json=tarea)

    if _respuesta_exitosa(respuesta):
        print('Tarea actualizada con éxito:')
        if respuesta.content:
            print(f'Info de la tarea: {respuesta.json()}')
    else:
        print(f'No se pudo actualizar la tarea (código HTTP {respuesta.status_code}).')


def delete_todo(todo_id):
    """Elimina la tarea indicada por su ID."""
    respuesta = requests.delete(f'{todos_url}/{todo_id}')

    if _respuesta_exitosa(respuesta):
        print(f'Tarea {todo_id} eliminada con éxito.')
    else:
        print(f'No se pudo eliminar la tarea (código HTTP {respuesta.status_code}).')
