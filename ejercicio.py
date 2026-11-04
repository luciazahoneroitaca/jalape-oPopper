# EJERCICIO: documentar código Python
#
# Tareas:
#   1. Añade type hints a todas las funciones y métodos.
#   2. Escribe un docstring estilo Google en el módulo, en cada función,
#      en cada clase y en cada método público.
#   3. Incluye una sección Example con doctest en al menos 3 funciones/métodos.
#   4. Comprueba tu trabajo:
#        - Pasa el ratón sobre una función en VS Code.
#        - python -c "import ejercicio; help(ejercicio.Alumno)"
#        - python -m doctest -v ejercicio.py

from collections.abc import Sequence

def calcular_media(notas: Sequence[float]) -> float:
    """
    Args:
        Notas : lista con las notas
    Returns:
        Media de todas las notas
    Raises:
        ValueError: si la lista está vacía
    Example:
        >>> calcular_media([5.0,7.5])
        6.25
    """
    if not notas:
        raise ValueError("La lista de notas no puede estar vacía")
    return round(sum(notas) / len(notas), 2)


def es_aprobado(nota: float, minimo: float =5.0) -> bool:
    """
    Args:
        Nota: la nota del alumno
        Minimo: el minimo de nota para aprobar
    Returns:
        True si es aprobado
        False si es suspenso
    Example:
        >>> es_aprobado(6.0,5.0)
        True
    """
    return nota >= minimo


def clasificar_nota(nota: float)->str :
    """
    Args:
        nota: la nota del alumno
    Returns:
        La nota del alumno (aprobado,suspenso,notable)
    Raises:
        ValueError: si la nota es menor que 0 o mayor de 10
    Example:
        >>> clasificar_nota(4.00)
        'Suspenso'
    """
    if not 0 <= nota <= 10:
        raise ValueError("La nota debe estar entre 0 y 10")
    if nota < 5:
        return "Suspenso"
    if nota < 7:
        return "Aprobado"
    if nota < 9:
        return "Notable"
    return "Sobresaliente"


class Alumno:
    """Representa a un alumno con sus notas
    Attributes:
        Nombre: nombre del alumno
        Notas: Lista de notas registradas del alumno, entre 0 y 10

    Example
        >>> alumno = Alumno("ana",[7,9])
        >>> alumno.agregar_nota(8)
        >>> alumno.media()
        8.0
    
    """
    def __init__(self, nombre : str, notas: list[float] | None):
        """crea un alumno
        Args:
            Nombre: nombre del alumno
            Notas: notas iniciales. Si no se indica, empieza sin notas.
        """
        self.nombre = nombre
        self.notas = notas if notas is not None else []

    def agregar_nota(self, nota:float)->None:
        """Agrega una nota a la lista de notas del alumno
        Args:
            Nota: la nota que se va a agregar
        Raises:
            ValueError: si la nota es menor que 0 o mayor de 10
        """
        if not 0 <= nota <= 10:
            raise ValueError("La nota debe estar entre 0 y 10")
        self.notas.append(nota)

    def media(self) -> float:
        """Calcula la media del alumno
        Returns: 
            la media
        """
        return calcular_media(self.notas)

    def esta_aprobado(self) -> bool:
        """Determina si el alumno esta aprobado o no
        returns:
            True si es aprobado, false si es suspenso
        """
        return es_aprobado(self.media())


class Aula:
    """Representa a un aula con sus alumnos
    Attributes:
        Nombre: el nombre del aula
        Alumnos: lista de alumnos matriculados en el aula
    
    Example:
        >>> aula = Aula("Clase 1")
    """
    def __init__(self, nombre:str):
        """crea un aula
        Args:
            nombre: nombre del aula
            alumnos: lista de los alumnos matriculados
        """
        self.nombre = nombre
        self.alumnos = []

    def matricular(self, alumno: Alumno)->None:
        """ Matricula un alumno en el aula
        Args:
            alumno: alumno que se desea matricular
        """
        self.alumnos.append(alumno)

    def buscar_alumno(self, nombre:str)-> Alumno |  None:
        """Busca un alumno
        Args:
            Nombre: nombre del alumno que se va a buscar
        Returns:
            Si el alumno existe, devuelve el alumno. Si no existe no devuelve nada
        """
        for alumno in self.alumnos:
            if alumno.nombre.lower() == nombre.lower():
                return alumno
        return None

    def mejor_alumno(self) -> Alumno | None:
        """ Selecciona el alumno con la media más alta
        Returns:
            El alumno con la media más alta
        """
        if not self.alumnos:
            return None
        return max(self.alumnos, key=lambda alumno: alumno.media())

