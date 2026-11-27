from repositories.teacher_repository import TeacherRepository
from services.teacher_service import TeacherService
from ui.app_window import AppWindow


def main():
    repository = TeacherRepository()
    service = TeacherService(repository)

    app_window = AppWindow(service)

    app_window.mainloop()


if __name__ == "__main__":
    main()
