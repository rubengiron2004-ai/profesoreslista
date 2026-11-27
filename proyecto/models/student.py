class Student:
    """Modelo de dominio: representa un estudiante."""

    def __init__(self, id: int, name: str, career: str):
        self.id = id
        self.name = name
        self.career = career

    def __repr__(self) -> str:
        return f"Student(id={self.id}, name={self.name!r}, career={self.career!r})"
