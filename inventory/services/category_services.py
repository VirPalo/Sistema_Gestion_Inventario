# OBS: Que pasa con los productos asociados si elimino una category?
# // NO SE PUEDEN ELIMINAR CATEGORIAS CON PRODUCTOS ASOCIADOS

import copy
from inventory.entities.category import Category

# PRIMERO: Creo el diccionario de categories
categories = {}

def create_category(new_name):
    """Crea una nueva categoría, validando que no exista ya en el diccionario.

    Args:
        new_name (string): Nombre de la nueva categoria

    Returns:
        bool: Devuelve FALSE si la categoría ya existe en el dict y TRUE si la categoría se creó exitosamente.
    """
    if category_exists(new_name): #Valido que no exista ya en el diccionario
        return False
    
    category = Category(max(categories.keys(), default=0) + 1, new_name) # Creo el objeto category
    categories[category.category_id] = category # Lo agrego al diccionario
    return True
    

def list_categories():    
    """Devuelve el diccionario de categorias 

    Returns:
        dict: Diccionario de categorias
    """
    return copy.deepcopy(categories)

def category_exists(name_to_check):
    """Valida que el nombre no exista en el dict

    Args:
        name_to_check (string): Nombre de categoria
    Returns:
        bool: Devuelve FALSE si no existe el nombre dentro del diccionario de categorias y devuelve TRUE si ya existe.
    """
    return any(category.name.lower() == name_to_check.lower() for category in categories.values())

def edit_category(category_id_to_edit):
    #TO_DO: Implementar
    pass

