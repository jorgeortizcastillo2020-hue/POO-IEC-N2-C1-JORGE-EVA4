"""Operaciones de negocio para el recurso users de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import users_url


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def formatear_direccion(address):
    """Convierte el objeto anidado address en un texto de una línea."""
    if not address:
        return ''
    calle = f"{address.get('street', '')} {address.get('suite', '')}".strip()
    return f"{calle}, {address.get('city', '')}, {address.get('zipcode', '')}"


def formatear_empresa(company):
    """Convierte el objeto anidado company en un texto de una línea."""
    if not company:
        return ''
    return company.get('name', '')


def get_users(tabla: PrettyTable):
    """Carga los usuarios en la tabla recibida y la devuelve."""
    respuesta = requests.get(users_url)

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = [
            'Id', 'Nombre', 'Usuario', 'Correo',
            'Dirección', 'Teléfono', 'Sitio web', 'Empresa'
        ]
        tabla.max_width = {
            'Id': 5,
            'Nombre': 20,
            'Usuario': 15,
            'Correo': 25,
            'Dirección': 35,
            'Teléfono': 22,
            'Sitio web': 18,
            'Empresa': 22
        }

        for usuario in respuesta.json():
            tabla.add_row([
                usuario['id'],
                usuario['name'],
                usuario['username'],
                usuario['email'],
                formatear_direccion(usuario.get('address')),
                usuario.get('phone', ''),
                usuario.get('website', ''),
                formatear_empresa(usuario.get('company'))
            ])
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió usuarios.')
    else:
        print(f'No se pudieron obtener los usuarios (código HTTP {respuesta.status_code}).')

    return tabla


def get_user_by_id(user_id):
    """Obtiene y devuelve un usuario por su ID."""
    respuesta = requests.get(f'{users_url}/{user_id}')

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió el usuario {user_id}.')
    else:
        print(f'No se pudo obtener el usuario {user_id} (código HTTP {respuesta.status_code}).')

    return None


def _armar_usuario(name, username, email, address, phone, website, company):
    """Arma el cuerpo JSON de un usuario, con address y company anidados."""
    return {
        'name': name,
        'username': username,
        'email': email,
        'address': address,
        'phone': phone,
        'website': website,
        'company': company
    }


def post_users(name, username, email, address, phone, website, company):
    """Crea un usuario. address y company son diccionarios (objetos anidados)."""
    usuario = _armar_usuario(name, username, email, address, phone, website, company)
    respuesta = requests.post(users_url, json=usuario)

    if _respuesta_exitosa(respuesta):
        print('Usuario creado con éxito:')
        if respuesta.content:
            print(f'Info del usuario: {respuesta.json()}')
    else:
        print(f'No se pudo crear el usuario (código HTTP {respuesta.status_code}).')


def update_user(user_id, name, username, email, address, phone, website, company):
    """Actualiza los datos de un usuario existente."""
    usuario = _armar_usuario(name, username, email, address, phone, website, company)
    respuesta = requests.put(f'{users_url}/{user_id}', json=usuario)

    if _respuesta_exitosa(respuesta):
        print('Usuario actualizado con éxito:')
        if respuesta.content:
            print(f'Info del usuario: {respuesta.json()}')
    else:
        print(f'No se pudo actualizar el usuario (código HTTP {respuesta.status_code}).')


def delete_user(user_id):
    """Elimina el usuario indicado por su ID."""
    respuesta = requests.delete(f'{users_url}/{user_id}')

    if _respuesta_exitosa(respuesta):
        print(f'Usuario {user_id} eliminado con éxito.')
    else:
        print(f'No se pudo eliminar el usuario (código HTTP {respuesta.status_code}).')
