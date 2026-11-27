"""Esta clase modela los datos de un empleado profesor."""
from dataclasses import dataclass, field
from uuid import UUID, uuid4


@dataclass
class Teacher:
    name: str
    subject: str
    uuid: UUID = field(default_factory=uuid4)
