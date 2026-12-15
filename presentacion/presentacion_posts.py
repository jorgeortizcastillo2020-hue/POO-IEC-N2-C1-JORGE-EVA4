"""Interfaz de usuario para las operaciones disponibles sobre posts."""

from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_posts import get_posts, get_post_by_id, post_posts, update_post, delete_post


def _solicitar_entero(mensaje):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_post():
    """Solicita un ID de publicación dentro del rango disponible."""
    while True:
        id_post = _solicitar_entero('Ingrese ID de la publicación [1-100]: ')
        if 1 <= id_post <= 100:
            return id_post
        print('El ID de la publicación debe estar entre 1 y 100.')


def obtener_posts():
    """Consulta las publicaciones en negocio y las muestra en una tabla."""
    tabla_posts = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_posts = get_posts(tabla_posts)

    if len(tabla_posts.rows) > 0:
        print(tabla_posts)


def obtener_post_por_id():
    """Solicita un ID y muestra la publicación correspondiente."""
    id_post = _solicitar_id_post()
    post = get_post_by_id(id_post)
    if post is None:
        return

    tabla_post = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_post.field_names = ['Id', 'Id Usuario', 'Título', 'Contenido']
    tabla_post.add_row([post['id'], post['userId'], post['title'], post['body']])
    print(tabla_post)


def crear_post():
    """Solicita los datos requeridos y crea una publicación."""
    id_usuario = _solicitar_entero('Ingrese ID de usuario [1-10]: ')
    titulo = input('Título de la Publicación: ')
    contenido = input('Contenido de la Publicación: ')
    
    post_posts(id_usuario,titulo,contenido)


def actualizar_post():
    """Solicita los datos de una publicación y actualiza sus campos."""
    id_post = _solicitar_id_post()
    id_usuario = _solicitar_entero('Ingrese ID de usuario [1-10]: ')
    titulo = input('Nuevo título de la Publicación: ')
    contenido = input('Nuevo contenido de la Publicación: ')

    update_post(id_post, id_usuario, titulo, contenido)


def eliminar_post():
    """Solicita el ID de una publicación y la elimina."""
    id_post = _solicitar_id_post()
    delete_post(id_post)