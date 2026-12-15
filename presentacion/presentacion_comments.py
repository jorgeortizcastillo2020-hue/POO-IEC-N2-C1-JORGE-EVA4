"""Interfaz de usuario para las operaciones disponibles sobre comments."""

from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_comments import (
    get_comments,
    get_comment_by_id,
    post_comments,
    update_comment,
    delete_comment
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


def _solicitar_id_comment():
    """Solicita un ID de comentario dentro del rango disponible."""
    while True:
        id_comment = _solicitar_entero('Ingrese ID del comentario [1-500]: ')
        if 1 <= id_comment <= 500:
            return id_comment
        print('El ID del comentario debe estar entre 1 y 500.')


def _solicitar_id_post():
    """Solicita el ID de la publicación a la que pertenece el comentario."""
    while True:
        id_post = _solicitar_entero('Ingrese ID de la publicación [1-100]: ')
        if 1 <= id_post <= 100:
            return id_post
        print('El ID de la publicación debe estar entre 1 y 100.')


def obtener_comments():
    """Consulta los comentarios en negocio y los muestra en una tabla."""
    tabla_comments = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_comments = get_comments(tabla_comments)

    if len(tabla_comments.rows) > 0:
        print(tabla_comments)


def obtener_comment_por_id():
    """Solicita un ID y muestra el comentario correspondiente."""
    id_comment = _solicitar_id_comment()
    comentario = get_comment_by_id(id_comment)
    if comentario is None:
        return

    tabla_comment = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_comment.field_names = ['Id', 'Id Publicación', 'Nombre', 'Correo', 'Comentario']
    tabla_comment.max_width = {'Nombre': 30, 'Correo': 30, 'Comentario': 80}
    tabla_comment.add_row([
        comentario['id'],
        comentario['postId'],
        comentario['name'],
        comentario['email'],
        comentario['body']
    ])
    print(tabla_comment)


def crear_comment():
    """Solicita los datos requeridos y crea un comentario."""
    id_post = _solicitar_id_post()
    nombre = _solicitar_texto('Nombre del comentario: ')
    correo = _solicitar_email('Correo del autor: ')
    contenido = _solicitar_texto('Contenido del comentario: ')

    post_comments(id_post, nombre, correo, contenido)


def actualizar_comment():
    """Solicita los datos de un comentario y actualiza sus campos."""
    id_comment = _solicitar_id_comment()
    id_post = _solicitar_id_post()
    nombre = _solicitar_texto('Nuevo nombre del comentario: ')
    correo = _solicitar_email('Nuevo correo del autor: ')
    contenido = _solicitar_texto('Nuevo contenido del comentario: ')

    update_comment(id_comment, id_post, nombre, correo, contenido)


def eliminar_comment():
    """Solicita el ID de un comentario y lo elimina."""
    id_comment = _solicitar_id_comment()
    delete_comment(id_comment)
