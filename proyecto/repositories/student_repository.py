from models.student import Student


class StudentRepository:
    """Capa de acceso a datos (almacenamiento en memoria)."""

    def __init__(self):
        self._students: list[Student] = []
        self._next_id = 1
        self._seed()

    def _seed(self):
        """Datos iniciales de ejemplo."""
        self.add("María Fernández", "Ingeniería de Sistemas")
        self.add("Luis Mamani", "Administración de Empresas")

    def get_all(self) -> list[Student]:
        return list(self._students)

    def add(self, name: str, career: str) -> Student:
        student = Student(self._next_id, name, career)
        self._students.append(student)
        self._next_id += 1
        return student

    def delete(self, student_id: int) -> bool:
        for student in self._students:
            if student.id == student_id:
                self._students.remove(student)
                return True
        return False
