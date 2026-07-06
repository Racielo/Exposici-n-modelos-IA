# Lista principal donde se guardan todos los libros de la biblioteca
biblioteca: list = []

# Diccionario que lleva el registro de los préstamos de cada usuario
usuarios: dict = {}


# ── 1. AGREGAR LIBRO ─────────────────────────────────────────────────
def agregar_libro(titulo: str, autor: str, genero: str, copias: int = 1) -> None:
    """
    Registra un libro nuevo en la biblioteca.
    Si ya existe uno con el mismo título, simplemente suma las copias indicadas.
    El parámetro 'copias' es opcional y vale 1 por defecto.
    """
    # Verificar si el título ya está registrado
    for libro in biblioteca:
        if libro["titulo"].lower() == titulo.lower():
            # Ya existe: se incrementan las copias disponibles
            libro["copias"] += copias
            print(f"'{titulo}' ya estaba registrado. Copias actuales: {libro['copias']}")
            return

    # No existe todavía: se crea el registro y se añade a la lista
    nuevo_libro: dict = {
        "titulo" : titulo,
        "autor"  : autor,
        "genero" : genero,
        "copias" : copias,
        # Tupla con los datos clave (se usa por ser un valor inmutable)
        "info"   : (titulo, autor, genero)
    }
    biblioteca.append(nuevo_libro)
    print(f"Se registró '{titulo}' con {copias} copia(s).")


# ── 2. BUSCAR LIBROS (con yield) ──────────────────────────────────────
def buscar_libros(criterio: str, valor: str):
    """
    Generador que busca coincidencias por 'titulo', 'autor' o 'genero'.
    Emplea yield para ir entregando cada coincidencia conforme se encuentra,
    evitando guardar todos los resultados en memoria de golpe.
    """
    # Recorrer cada libro y comparar el campo solicitado (ignorando mayúsculas)
    for libro in biblioteca:
        if valor.lower() in libro[criterio].lower():
            yield libro   # ← se entrega el libro encontrado y se pausa la función


def mostrar_busqueda(criterio: str, valor: str) -> None:
    """Imprime en pantalla los resultados obtenidos de una búsqueda."""
    # Convertimos el generador en una lista de resultados
    resultados = list(buscar_libros(criterio, valor))

    if not resultados:
        print(f" No hay coincidencias para {criterio} = '{valor}'.")
        return

    print(f"\n Coincidencias para {criterio} = '{valor}':")
    print("-" * 50)
    for libro in resultados:
        print(f"  Título  : {libro['titulo']}")
        print(f"  Autor   : {libro['autor']}")
        print(f"  Género  : {libro['genero']}")
        print(f"  Copias  : {libro['copias']}")
        print("-" * 50)


# ── 3. PRESTAR LIBRO ─────────────────────────────────────────────────
def prestar_libro(titulo: str, usuario: str) -> None:
    """
    Realiza el préstamo de un libro si hay copias disponibles.
    Resta 1 a las copias del libro y guarda el préstamo en el diccionario usuarios.
    """
    # Si el usuario no está registrado, se crea con una lista vacía de préstamos
    if usuario not in usuarios:
        usuarios[usuario] = []

    # Localizar el libro solicitado dentro de la biblioteca
    for libro in biblioteca:
        if libro["titulo"].lower() == titulo.lower():
            # Confirmar que existan copias disponibles
            if libro["copias"] > 0:
                libro["copias"] -= 1                   # Se descuenta una copia
                usuarios[usuario].append(libro["titulo"])  # Se anota el préstamo
                print(f"'{libro['titulo']}' fue prestado a '{usuario}'. Copias restantes: {libro['copias']}")
            else:
                print(f"Ya no quedan copias disponibles de '{titulo}'.")
            return

    # Si terminó el ciclo sin encontrar coincidencias
    print(f"'{titulo}' no está registrado en la biblioteca.")


#  4. DEVOLVER LIBRO 
def devolver_libro(titulo: str, usuario: str) -> None:
    """
    Procesa la devolución de un libro.
    Suma 1 a las copias disponibles y borra el préstamo de la lista del usuario.
    """
    # Confirmar que el usuario tenga ese libro como préstamo activo
    if usuario not in usuarios or titulo not in usuarios[usuario]:
        print(f"error'{usuario}' no tiene prestado el libro '{titulo}'.")
        return

    # Localizar el libro y registrar la devolución
    for libro in biblioteca:
        if libro["titulo"].lower() == titulo.lower():
            libro["copias"] += 1                        # Se devuelve la copia
            usuarios[usuario].remove(titulo)            # Se borra de la lista del usuario
            print(f" '{titulo}' fue devuelto por '{usuario}'. Copias disponibles: {libro['copias']}")
            return


# ── 5. MOSTRAR LIBROS DISPONIBLES (con yield) ────────────────────────
def libros_disponibles():
    """
    Generador que produce únicamente los libros con copias disponibles (>0).
    Se usa yield para recorrer la lista de manera eficiente.
    """
    for libro in biblioteca:
        if libro["copias"] > 0:
            yield libro   # ← solo se entregan libros que tengan copias en stock


def mostrar_disponibles() -> None:
    """Imprime todos los libros que actualmente tienen copias disponibles."""
    print("\n CATÁLOGO DE LIBROS DISPONIBLES")
    print("=" * 50)

    # Se transforma el generador en lista para poder verificar si está vacía
    disponibles = list(libros_disponibles())

    if not disponibles:
        print("Por ahora no hay libros disponibles.")
        return

    for i, libro in enumerate(disponibles, start=1):
        # Se desempaqueta la tupla 'info' para mostrar los datos principales
        titulo, autor, genero = libro["info"]
        print(f"{i}. {titulo}")
        print(f"   Autor  : {autor}")
        print(f"   Género : {genero}")
        print(f"   Copias : {libro['copias']}")
        print("-" * 50)


# ── 6. MOSTRAR LIBROS DE UN USUARIO ──────────────────────────────────
def mostrar_prestamos(usuario: str) -> None:
    """Lista los libros que un usuario tiene actualmente en préstamo."""
    if usuario not in usuarios or not usuarios[usuario]:
        print(f"'{usuario}' no tiene libros en préstamo.")
        return

    print(f"\n Préstamos activos de '{usuario}':")
    for titulo in usuarios[usuario]:
        print(f"  - {titulo}")


# ── MENÚ PRINCIPAL ────────────────────────────────────────────────────
def mostrar_menu() -> None:
    """Despliega las opciones disponibles del sistema."""
    print("\n___________________________________________")
    print("       SISTEMA DE GESTIÓN DE BIBLIOTECA    ")
    print("_____________________________________________")
    print("1. Registrar libro")
    print("2. Buscar libro")
    print("3. Prestar libro")
    print("4. Devolver libro")
    print("5. Ver libros disponibles")
    print("6. Consultar préstamos de un usuario")
    print("7. Salir")
    print("______________________________________________")


def main() -> None:
    """Función principal que controla el flujo del programa."""

    # Se cargan algunos libros de ejemplo para no iniciar con la biblioteca vacía
    agregar_libro("Cien años de soledad", "Gabriel García Márquez", "Novela", 3)
    agregar_libro("El principito",         "Antoine de Saint-Exupéry", "Ficción", 2)
    agregar_libro("Don Quijote",           "Miguel de Cervantes",      "Clásico", 1)
    agregar_libro("1984",                  "George Orwell",            "Distopía", 2)

    salir: bool = False

    # El ciclo continúa hasta que se elija la opción 7
    while not salir:
        mostrar_menu()

        try:
            opcion: int = int(input("Elige una opción (1-7): "))
        except ValueError:
            # El usuario escribió algo que no es un número
            print("Ingresa un número del 1 al 7.")
            continue

        if opcion == 1:
            # ── Registrar libro ──
            print("\n-- Registrar Libro --")
            titulo  = input("Título  : ").strip()
            autor   = input("Autor   : ").strip()
            genero  = input("Género  : ").strip()
            try:
                copias = int(input("Copias (Enter = 1): ") or "1")  # parámetro opcional
            except ValueError:
                copias = 1
            agregar_libro(titulo, autor, genero, copias)

        elif opcion == 2:
            # ── Buscar libro ──
            print("\n-- Buscar Libro --")
            print("Buscar por: 1) Título   2) Autor   3) Género")
            try:
                sub = int(input("Elige (1-3): "))
            except ValueError:
                sub = 0

            # Relacionar la elección con la clave correspondiente del diccionario
            campos = {1: "titulo", 2: "autor", 3: "genero"}
            if sub in campos:
                valor = input(f"Ingresa el {campos[sub]}: ").strip()
                mostrar_busqueda(campos[sub], valor)
            else:
                print("Opción no válida.")

        elif opcion == 3:
            # ── Prestar libro ──
            print("\n-- Prestar Libro --")
            titulo  = input("Título del libro : ").strip()
            usuario = input("Nombre de usuario: ").strip()
            prestar_libro(titulo, usuario)

        elif opcion == 4:
            # ── Devolver libro ──
            print("\n-- Devolver Libro --")
            titulo  = input("Título del libro : ").strip()
            usuario = input("Nombre de usuario: ").strip()
            devolver_libro(titulo, usuario)

        elif opcion == 5:
            # ── Ver disponibles ──
            mostrar_disponibles()

        elif opcion == 6:
            # ── Consultar préstamos de usuario ──
            print("\n-- Préstamos de Usuario --")
            usuario = input("Nombre de usuario: ").strip()
            mostrar_prestamos(usuario)

        elif opcion == 7:
            # ── Salir ──
            salir = True
            print("\n¡Hasta luego! Gracias por usar el sistema de biblioteca.")

        else:
            print("Opción no válida. Elige del 1 al 7.")


# Punto de entrada: solo se ejecuta si se corre el archivo directamente
if __name__ == "__main__":
    main()