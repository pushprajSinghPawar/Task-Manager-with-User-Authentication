import tkinter as tk
from tkinter import messagebox
from ui_pages.BasePage import BasePage


class RegisterPage(BasePage):
    def __init__(self, app):
        super().__init__(app)

        tk.Label(self, text="Register", font=("Arial", 18)).pack(pady=20)

        tk.Label(self, text="Username").pack()
        self.username = tk.Entry(self)
        self.username.pack()

        tk.Label(self, text="Password").pack()
        self.password = tk.Entry(self, show="*")
        self.password.pack()

        tk.Button(self, text="Register", command=self.register_user).pack(pady=10)
        tk.Button(self, text="Back to Login", command=self.go_login).pack()

    def register_user(self):
        u = self.username.get()
        p = self.password.get()

        if u in self.app.user_manager.users:
            messagebox.showerror("Error", "User already exists")
            return

        self.app.user_manager.users[u] = p
        self.app.user_manager.save_user(u, p)
        self.app.data_manager.create_user_data_file(u)

        messagebox.showinfo("Success", "Registration successful")

        from ui_pages.LoginPage import LoginPage
        self.switch(LoginPage)

    def go_login(self):
        from ui_pages.LoginPage import LoginPage
        self.switch(LoginPage)
