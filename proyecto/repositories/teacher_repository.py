"""Se encarga de gestionar el almacenamiento de los datos en memoria."""

from models.teacher import Teacher


class TeacherRepository:
    def __init__(self) -> None:
        # Simula mi base de datos
        self._teachers: list[Teacher] = [
            Teacher("Roberto Salvatierra", "Matemáticas"),
            Teacher("Carmen Vargas", "Lenguaje"),
            Teacher("Jorge Condori", "Física"),
        ]

    def find_all(self) -> list[Teacher]:
        """Retorna todos los profesores registrados."""
        return list(self._teachers)

    def create_one(self, teacher: Teacher) -> None:
        """Guarda un nuevo profesor."""
        self._teachers.append(teacher)
