import csv
import os


class UserManager:
    def __init__(self, filename="user.csv"):
        self.filename = filename
        self.users = self.load_users()

    def load_users(self):
        users = {}
        if os.path.exists(self.filename):
            with open(self.filename, newline="") as f:
                reader = csv.reader(f)
                next(reader, None)
                for row in reader:
                    if len(row) == 2:
                        users[row[0]] = row[1]
        return users

    def save_user(self, username, password):
        file_exists = os.path.exists(self.filename)
        with open(self.filename, "a", newline="") as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(["username", "password"])
            writer.writerow([username, password])

    def update_user(self, username, new_password):
        self.users[username] = new_password
        with open(self.filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["username", "password"])
            for user, pwd in self.users.items():
                writer.writerow([user, pwd])

    def delete_user(self, username):
        if username in self.users:
            del self.users[username]

        with open(self.filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["username", "password"])
            for user, pwd in self.users.items():
                writer.writerow([user, pwd])
