# Empleados profesores (Tkinter con POO + capas)

Arrancar: `python3 -B main.py`

Flujo: UI (AppWindow) -> Service (TeacherService) -> Repository (TeacherRepository) -> Model (Teacher)

Funcionalidad: listar los profesores en un Treeview (id, nombre, materia) y crear
nuevos profesores con un formulario de dos campos.

## Estructura del proyecto

```
proyecto/
│
├── repositories/
│   └── teacher_repository.py
│
├── services/
│   └── teacher_service.py
│
├── models/
│   └── teacher.py
│
├── ui/
│   └── app_window.py
│
└── main.py
```
