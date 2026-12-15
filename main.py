import tkinter as tk
from utils.storage import ensure_storage_dirs
from views.main_view import MainView


def main():
    ensure_storage_dirs()
    root = tk.Tk()
    MainView(root)
    root.mainloop()


if __name__ == "__main__":
    main()
