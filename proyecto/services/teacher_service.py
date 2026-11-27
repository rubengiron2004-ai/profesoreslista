"""Contiene la lógica de negocio de mi aplicación."""
from models.teacher import Teacher
from repositories.teacher_repository import TeacherRepository


class TeacherService:
    def __init__(self, repository: TeacherRepository) -> None:
        self.repository = repository

    def find_all(self) -> list[Teacher]:
        return self.repository.find_all()

    def create_one(self, name: str, subject: str) -> Teacher:
        name = name.strip()
        subject = subject.strip()

        if not name:
            raise ValueError("El nombre es obligatorio.")
        if not subject:
            raise ValueError("La materia es obligatoria.")

        teacher = Teacher(name, subject)
        self.repository.create_one(teacher)
        return teacher
