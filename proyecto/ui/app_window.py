import tkinter as tk
from tkinter import ttk, messagebox

from services.teacher_service import TeacherService


class AppWindow(tk.Tk):
    """Ventana principal. Solo interactúa con el service, nunca con los datos."""

    def __init__(self, service: TeacherService) -> None:
        super().__init__()
        # Inyección del servicio
        self.service = service

        # Config de mi app
        self.title("Empleados Profesores")
        self.geometry("700x450")

        # Creación de widgets
        self.create_widget()

    def create_widget(self):
        """Inicializa todos los widgets."""
        self.render_entries()

        self.insert_btn = tk.Button(
            self, text="Crear profesor", command=self.insert_teacher)
        self.insert_btn.pack(pady=8)

        self.create_data_table()
        self.render_data_table()

    def render_entries(self):
        """Renderiza los campos de entrada y las etiquetas de texto."""
        label_name = tk.Label(self, text="Nombre del profesor")
        label_name.pack(pady=(10, 0))

        self.entry_name = tk.Entry(self, width=40)
        self.entry_name.pack()

        label_subject = tk.Label(self, text="Materia que dicta")
        label_subject.pack(pady=(10, 0))

        self.entry_subject = tk.Entry(self, width=40)
        self.entry_subject.pack()

    def clear_entries(self):
        """Limpia los campos de entrada y deja el foco en el primero."""
        self.entry_name.delete(0, "end")
        self.entry_subject.delete(0, "end")
        self.entry_name.focus()

    def insert_teacher(self):
        """Captura los datos, llama al service y refresca la tabla."""
        name = self.entry_name.get()
        subject = self.entry_subject.get()

        try:
            self.service.create_one(name, subject)
        except ValueError as error:
            messagebox.showwarning("Datos inválidos", str(error))
            return

        self.render_data_table()
        self.clear_entries()

    def create_data_table(self):
        """Crea y configura la tabla."""
        frame = tk.Frame(self)
        frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        self.tree = ttk.Treeview(
            frame, columns=("uuid", "name", "subject"), show="headings")

        self.tree.column("uuid", anchor="center", width=260)
        self.tree.column("name", anchor="center", width=200)
        self.tree.column("subject", anchor="center", width=180)

        self.tree.heading("uuid", text="ID")
        self.tree.heading("name", text="Nombre")
        self.tree.heading("subject", text="Materia")

        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def render_data_table(self):
        """Limpia la tabla y la vuelve a llenar con los datos del service."""
        teachers = self.service.find_all()

        for item in self.tree.get_children():
            self.tree.delete(item)

        for teacher in teachers:
            self.tree.insert("", "end", values=(
                str(teacher.uuid), teacher.name, teacher.subject))
