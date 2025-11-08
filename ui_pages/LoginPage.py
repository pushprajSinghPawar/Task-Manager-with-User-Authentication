import tkinter as tk
from tkinter import messagebox
from ui_pages.BasePage import BasePage


class LoginPage(BasePage):
    def __init__(self, app):
        super().__init__(app)

        tk.Label(self, text="Login", font=("Arial", 18)).pack(pady=20)

        tk.Label(self, text="Username").pack()
        self.username = tk.Entry(self)
        self.username.pack()

        tk.Label(self, text="Password").pack()
        self.password = tk.Entry(self, show="*")
        self.password.pack()

        tk.Button(self, text="Login", command=self.login).pack(pady=10)
        tk.Button(self, text="Register", command=self.go_register).pack()

    def login(self):
        u = self.username.get()
        p = self.password.get()

        if u in self.app.user_manager.users and self.app.user_manager.users[u] == p:
            self.app.current_user = u
            from ui_pages.LandingPage import LandingPage
            self.switch(LandingPage)
        else:
            messagebox.showerror("Error", "Invalid credentials")

    def go_register(self):
        from ui_pages.RegisterPage import RegisterPage
        self.switch(RegisterPage)
