import tkinter as tk
from tkinter import messagebox
from ui_pages.BasePage import BasePage


class UserSettingsPage(BasePage):
    def __init__(self, app):
        super().__init__(app)

        tk.Label(self, text="Account Settings", font=("Arial", 18)).pack(pady=20)

        tk.Label(self, text="New Password").pack()
        self.newpwd = tk.Entry(self, show="*")
        self.newpwd.pack()

        tk.Button(self, text="Update Password", command=self.update_pwd).pack(pady=10)
        tk.Button(self, text="Delete Account", command=self.delete_account).pack(pady=10)
        tk.Button(self, text="Back", command=self.go_back).pack(pady=10)

    def update_pwd(self):
        pwd = self.newpwd.get()
        self.app.user_manager.update_user(self.app.current_user, pwd)
        messagebox.showinfo("Success", "Password updated")

    def delete_account(self):
        confirm = messagebox.askyesno("Warning", "Delete your account?")
        if confirm:
            self.app.user_manager.delete_user(self.app.current_user)
            self.app.data_manager.delete_user_data(self.app.current_user)
            self.app.current_user = None
            from ui_pages.LoginPage import LoginPage
            self.switch(LoginPage)

    def go_back(self):
        from ui_pages.LandingPage import LandingPage
        self.switch(LandingPage)
