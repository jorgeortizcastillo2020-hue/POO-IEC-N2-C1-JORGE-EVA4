"""Interfaz de usuario para las operaciones disponibles sobre users."""

from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_users import (
    formatear_direccion,
    formatear_empresa,
    get_users,
    get_user_by_id,
    post_users,
    update_user,
    delete_user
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


def _solicitar_email(mensaje):
    """Solicita un correo electrónico con un formato básico válido."""
    while True:
        correo = _solicitar_texto(mensaje)
        usuario, _, dominio = correo.partition('@')
        if usuario and '.' in dominio and ' ' not in correo:
            return correo
        print('Ingrese un correo válido (ejemplo: nombre@dominio.cl).')


def _solicitar_id_usuario():
    """Solicita un ID de usuario dentro del rango disponible."""
    while True:
        id_usuario = _solicitar_entero('Ingrese ID de usuario [1-10]: ')
        if 1 <= id_usuario <= 10:
            return id_usuario
        print('El ID de usuario debe estar entre 1 y 10.')


def _solicitar_datos_usuario(prefijo=''):
    """Solicita los campos de un usuario, incluidos address y company.

    Devuelve los valores en el orden que esperan post_users y update_user.
    """
    nombre = _solicitar_texto(f'{prefijo}Nombre completo: ')
    usuario = _solicitar_texto(f'{prefijo}Nombre de usuario: ')
    correo = _solicitar_email(f'{prefijo}Correo: ')

    print('Dirección')
    direccion = {
        'street': _solicitar_texto('Calle: '),
        'suite': _solicitar_texto('Departamento/Suite: '),
        'city': _solicitar_texto('Ciudad: '),
        'zipcode': _solicitar_texto('Código postal: ')
    }

    telefono = _solicitar_texto(f'{prefijo}Teléfono: ')
    sitio_web = _solicitar_texto(f'{prefijo}Sitio web: ')

    print('Empresa')
    empresa = {
        'name': _solicitar_texto('Nombre de la empresa: '),
        'catchPhrase': _solicitar_texto('Lema de la empresa: '),
        'bs': _solicitar_texto('Rubro de la empresa: ')
    }

    return nombre, usuario, correo, direccion, telefono, sitio_web, empresa


def obtener_users():
    """Consulta los usuarios en negocio y los muestra en una tabla."""
    tabla_users = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_users = get_users(tabla_users)

    if len(tabla_users.rows) > 0:
        print(tabla_users)


def obtener_user_por_id():
    """Solicita un ID y muestra el usuario correspondiente en detalle."""
    id_usuario = _solicitar_id_usuario()
    usuario = get_user_by_id(id_usuario)
    if usuario is None:
        return

    tabla_user = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_user.field_names = ['Campo', 'Valor']
    tabla_user.align['Campo'] = 'l'
    tabla_user.align['Valor'] = 'l'
    tabla_user.add_row(['Id', usuario['id']])
    tabla_user.add_row(['Nombre', usuario['name']])
    tabla_user.add_row(['Usuario', usuario['username']])
    tabla_user.add_row(['Correo', usuario['email']])
    tabla_user.add_row(['Dirección', formatear_direccion(usuario.get('address'))])
    tabla_user.add_row(['Teléfono', usuario.get('phone', '')])
    tabla_user.add_row(['Sitio web', usuario.get('website', '')])

    empresa = usuario.get('company') or {}
    tabla_user.add_row(['Empresa', formatear_empresa(empresa)])
    tabla_user.add_row(['Lema de la empresa', empresa.get('catchPhrase', '')])
    tabla_user.add_row(['Rubro de la empresa', empresa.get('bs', '')])
    print(tabla_user)


def crear_user():
    """Solicita los datos requeridos y crea un usuario."""
    datos = _solicitar_datos_usuario()

    post_users(*datos)


def actualizar_user():
    """Solicita los datos de un usuario y actualiza sus campos."""
    id_usuario = _solicitar_id_usuario()
    datos = _solicitar_datos_usuario('Nuevo ')

    update_user(id_usuario, *datos)


def eliminar_user():
    """Solicita el ID de un usuario y lo elimina."""
    id_usuario = _solicitar_id_usuario()
    delete_user(id_usuario)
