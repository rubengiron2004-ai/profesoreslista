from models.student import Student
from repositories.student_repository import StudentRepository


class StudentService:
    """Capa de lógica de negocio. La UI solo habla con esta clase."""

    def __init__(self, repository: StudentRepository):
        self._repository = repository

    def get_all_students(self) -> list[Student]:
        return self._repository.get_all()

    def create_student(self, name: str, career: str) -> Student:
        name = name.strip()
        career = career.strip()

        if not name:
            raise ValueError("El nombre es obligatorio.")
        if not career:
            raise ValueError("La carrera es obligatoria.")

        return self._repository.add(name, career)

    def delete_student(self, student_id: int) -> None:
        if not self._repository.delete(student_id):
            raise ValueError("El estudiante no existe.")
