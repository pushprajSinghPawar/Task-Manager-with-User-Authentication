import tkinter as tk
from ui_pages.BasePage import BasePage


class LandingPage(BasePage):
    def __init__(self, app):
        super().__init__(app)

        tk.Label(self, text=f"Welcome, {app.current_user}", font=("Arial", 18)).pack(pady=20)

        tk.Button(self, text="Manage My Data", command=self.go_data).pack(pady=10)
        tk.Button(self, text="Account Settings", command=self.go_settings).pack(pady=10)
        tk.Button(self, text="Logout", command=self.go_logout).pack(pady=10)

    def go_data(self):
        from ui_pages.UserDataPage import UserDataPage
        self.switch(UserDataPage)

    def go_settings(self):
        from ui_pages.UserSettingsPage import UserSettingsPage
        self.switch(UserSettingsPage)

    def go_logout(self):
        from ui_pages.LoginPage import LoginPage
        self.switch(LoginPage)
