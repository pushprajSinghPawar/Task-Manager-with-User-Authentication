import csv
import os


class DataManager:
    def __init__(self):
        pass

    def data_file(self, username):
        return f"data{username}.csv"

    def create_user_data_file(self, username):
        filename = self.data_file(username)
        if not os.path.exists(filename):
            with open(filename, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["task_id", "title", "description", "status"])  # Updated fields

    def load_user_data(self, username):
        filename = self.data_file(username)
        data = []
        if os.path.exists(filename):
            with open(filename, newline="") as f:
                reader = csv.reader(f)
                next(reader, None)
                for row in reader:
                    data.append(row)
        return data

    def write_user_data(self, username, rows):
        filename = self.data_file(username)
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["task_id", "title", "description", "status"])
            writer.writerows(rows)

    def generate_task_id(self, username):
        data = self.load_user_data(username)
        if not data:
            return "1"
        last_id = int(data[-1][0])
        return str(last_id + 1)
