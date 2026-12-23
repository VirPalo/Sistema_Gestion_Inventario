from inventory.services.category_services import create_category, list_categories

# --------------- Funciones auxiliares -------------
def print_categories():
    """Muestra por consola el dict de categorias. Devuelve True si no es vacio, o False si lo es.

    Returns:
        bool: Devuelve FALSE si el dict esta vacio y TRUE si existen categorias cargadas.
    """
    # Me traigo el dict de services
    categories_copy = list_categories()
                    
    # Si el dict es vacio devuelve False
    if not categories_copy:
        print("No existen categorías guardadas.")
        return False
    
    # En caso contrario, devuelve True
    print("------ Lista de categorias -----")
    for k, v in categories_copy.items():
        print(f'{k} - {v.name}')
    return True
        
# --------------- Funcion Menu Categoria - CRUD ---------
def category_menu():
    while True:
        
        print('\n_____ Menu Categoria ____\n')
        print('Seleccione una opción: ')
        print('1 - Crear Categoria')
        print('2 - Listar Categoria')
        print('3 - Editar Categoria')
        print('4 - Eliminar Categoria')
        print('0 - Salir al Menu Principal')
        
        opc = input("\nIngrese una opcion: ")
        
        match opc:
            case "1":
                new_name = input("\nIngrese el nombre de la categoria que desea agregar: ")
                new_name = new_name.strip()
                
                if not new_name or not all(word.isalpha() for word in new_name.split()):
                    print("Debe ingresar un nombre alfabetico válido.")
                else:
                    resultado = create_category(new_name)
                    if resultado:
                        print("Categoria creada correctamente.")
                    else:
                        print("La categoría ya existe.")
                
            
            case "2":
                print_categories()
                        
            case "3":
                # Primero, llamo a la funcion para mostrar el dictionario de categorias y salgo si es vacio
                if not print_categories():
                    continue
                                
                # Segundo, pido que ingrese por teclado el id de la lista que desea editar
                # VER ESTE PUNTO. SIN TERMINAR. CONTINUAR DESDE ACA.
                while True:
                    try:
                        category_id_to_edit = int(input("\nIngrese el ID que desea editar: "))
                        break                    
                    except ValueError:
                        print("ID ingresado incorrectamente.")
                        opt = input("Desea intentar otra vez? S/N")
                        if opt.lower() == "n":
                            break
                        
                        
                # Tercero, llamo a services
                
            
            case "4":
                pass
            
            case "0":
                print('Regresando al menu principal...')
                break
            
            case _:
                print("Opcion inválida. Intente nuevamente!")
                

