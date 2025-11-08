import tkinter as tk
import os
import sys
from user_manager.UserManager import UserManager
from data_manager.DataManager import DataManager
from ui_pages.LoginPage import LoginPage


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Task Manager With User Authentication")
        self.geometry("500x400")

        # -----------------------------------------------
        # ICON LOADING THAT WORKS FOR EXE + PYTHON
        # -----------------------------------------------
        if getattr(sys, 'frozen', False):
            base_dir = sys._MEIPASS
        else:
            base_dir = os.path.dirname(__file__)

        icon_path = os.path.join(base_dir, "assets", "TM.ico")

        # Keep a reference to avoid garbage collection
        try:
            self.iconbitmap(default=icon_path)
        except Exception as e:
            print("ICON ERROR:", e)

        # -----------------------------------------------

        self.user_manager = UserManager("user.csv")
        self.data_manager = DataManager()

        self.current_user = None

        LoginPage(self).pack(fill="both", expand=True)


if __name__ == "__main__":
    app = App()
    app.mainloop()
