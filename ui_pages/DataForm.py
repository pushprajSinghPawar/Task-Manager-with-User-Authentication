import tkinter as tk


class DataForm(tk.Toplevel):
    def __init__(self, parent, mode, index=None):
        super().__init__(parent.app)

        self.parent = parent
        self.mode = mode
        self.index = index

        self.title("Task Form")
        self.geometry("400x350")

        tk.Label(self, text="Task Title").pack()
        self.title_entry = tk.Entry(self, width=50)
        self.title_entry.pack(pady=5)

        tk.Label(self, text="Task Description").pack()
        self.desc_text = tk.Text(self, width=50, height=8)
        self.desc_text.pack(pady=5)

        if mode == "edit":
            row = parent.data[index]
            self.title_entry.insert(0, row[1])
            self.desc_text.insert("1.0", row[2])

        tk.Button(self, text="Save", command=self.save).pack(pady=10)

    def save(self):
        username = self.parent.app.current_user
        dm = self.parent.app.data_manager

        title = self.title_entry.get()
        desc = self.desc_text.get("1.0", tk.END).strip()

        if self.mode == "add":
            new_id = dm.generate_task_id(username)
            new_row = [new_id, title, desc, "Pending"]
            self.parent.data.append(new_row)
        else:
            row = self.parent.data[self.index]
            row[1] = title
            row[2] = desc

        dm.write_user_data(username, self.parent.data)

        self.destroy()
        self.parent.switch(type(self.parent))
