import tkinter as tk


class BasePage(tk.Frame):
    def __init__(self, app):
        super().__init__(app)
        self.app = app

    def switch(self, page_class):
        self.destroy()
        page_class(self.app).pack(fill="both", expand=True)
