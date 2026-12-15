"""Menús para seleccionar grupos de datos y operaciones de JSONPlaceholder."""

from auxiliares.menus import grupos
from presentación.presentacion_posts import (
    obtener_posts,
    obtener_post_por_id,
    crear_post,
    actualizar_post,
    eliminar_post
)
from presentación.presentacion_comments import (
    obtener_comments,
    obtener_comment_por_id,
    crear_comment,
    actualizar_comment,
    eliminar_comment
)
from presentación.presentacion_albums import (
    obtener_albums,
    obtener_album_por_id,
    crear_album,
    actualizar_album,
    eliminar_album
)
from presentación.presentacion_photos import (
    obtener_photos,
    obtener_photo_por_id,
    crear_photo,
    actualizar_photo,
    eliminar_photo
)
from presentación.presentacion_todos import (
    obtener_todos,
    obtener_todo_por_id,
    crear_todo,
    actualizar_todo,
    eliminar_todo
)
from presentación.presentacion_users import (
    obtener_users,
    obtener_user_por_id,
    crear_user,
    actualizar_user,
    eliminar_user
)


def _ejecutar_submenu(grupo, acciones):
    """Muestra el submenú de un grupo y ejecuta la operación elegida."""
    while True:
        print(f"\n=== Operaciones de {grupo} ===")
        for opcion, (metodo, _) in acciones.items():
            print(f"{opcion}. {metodo}")
        print("6. Volver al menú principal")

        seleccion = input("Seleccione una operación [1-6]: ").strip()
        if seleccion == "6":
            return
        if seleccion in acciones:
            acciones[seleccion][1]()
        else:
            print("Opción no válida. Intente nuevamente.")


def menu_posts():
    """Solicita y ejecuta una operación GET o CRUD para el grupo posts."""
    acciones = {
        "1": ("GET (todas)", obtener_posts),
        "2": ("GET por ID", obtener_post_por_id),
        "3": ("POST", crear_post),
        "4": ("PUT", actualizar_post),
        "5": ("DELETE", eliminar_post),
    }
    _ejecutar_submenu("posts", acciones)


def menu_comments():
    """Solicita y ejecuta una operación GET o CRUD para el grupo comments."""
    acciones = {
        "1": ("GET (todos)", obtener_comments),
        "2": ("GET por ID", obtener_comment_por_id),
        "3": ("POST", crear_comment),
        "4": ("PUT", actualizar_comment),
        "5": ("DELETE", eliminar_comment),
    }
    _ejecutar_submenu("comments", acciones)


def menu_albums():
    """Solicita y ejecuta una operación GET o CRUD para el grupo albums."""
    acciones = {
        "1": ("GET (todos)", obtener_albums),
        "2": ("GET por ID", obtener_album_por_id),
        "3": ("POST", crear_album),
        "4": ("PUT", actualizar_album),
        "5": ("DELETE", eliminar_album),
    }
    _ejecutar_submenu("albums", acciones)


def menu_photos():
    """Solicita y ejecuta una operación GET o CRUD para el grupo photos."""
    acciones = {
        "1": ("GET (todas)", obtener_photos),
        "2": ("GET por ID", obtener_photo_por_id),
        "3": ("POST", crear_photo),
        "4": ("PUT", actualizar_photo),
        "5": ("DELETE", eliminar_photo),
    }
    _ejecutar_submenu("photos", acciones)


def menu_todos():
    """Solicita y ejecuta una operación GET o CRUD para el grupo todos."""
    acciones = {
        "1": ("GET (todas)", obtener_todos),
        "2": ("GET por ID", obtener_todo_por_id),
        "3": ("POST", crear_todo),
        "4": ("PUT", actualizar_todo),
        "5": ("DELETE", eliminar_todo),
    }
    _ejecutar_submenu("todos", acciones)


def menu_users():
    """Solicita y ejecuta una operación GET o CRUD para el grupo users."""
    acciones = {
        "1": ("GET (todos)", obtener_users),
        "2": ("GET por ID", obtener_user_por_id),
        "3": ("POST", crear_user),
        "4": ("PUT", actualizar_user),
        "5": ("DELETE", eliminar_user),
    }
    _ejecutar_submenu("users", acciones)


submenus = {
    "posts": menu_posts,
    "comments": menu_comments,
    "albums": menu_albums,
    "photos": menu_photos,
    "todos": menu_todos,
    "users": menu_users,
}


def menu_principal():
    """Muestra el menú principal y abre el submenú del grupo elegido."""
    while True:
        print("\n=== Menú principal ===")
        for opcion, grupo in grupos.items():
            print(f"{opcion}. {grupo}")
        print("0. Salir")

        seleccion = input("Seleccione el grupo de datos [0-6]: ").strip()
        if seleccion == "0":
            print("Hasta luego.")
            return
        if seleccion in grupos:
            grupo = grupos[seleccion]
            print(f"Grupo seleccionado: {grupo}")
            submenus[grupo]()
            continue

        print("Opción no válida. Intente nuevamente.")
