import tkinter as tk
from tkinter import ttk
from ui_pages.BasePage import BasePage


class UserDataPage(BasePage):
    def __init__(self, app):
        super().__init__(app)

        tk.Label(self, text=f"{app.current_user}'s Tasks", font=("Arial", 18)).pack(pady=10)

        # Load data
        self.data = app.data_manager.load_user_data(app.current_user)

        # Treeview table setup
        columns = ("ID", "Title", "Description", "Status")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=12)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150, anchor="center")

        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        # Insert rows into table
        for row in self.data:
            self.tree.insert("", "end", values=row)

        # Buttons frame
        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=15)

        tk.Button(btn_frame, text="Add Task", command=self.add_task).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Edit", command=self.edit_task).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Mark Completed", command=self.mark_completed).grid(row=0, column=2, padx=5)
        tk.Button(btn_frame, text="Mark Uncompleted", command=self.mark_uncompleted).grid(row=0, column=3, padx=5)
        tk.Button(btn_frame, text="Delete", command=self.delete_task).grid(row=0, column=4, padx=5)
        tk.Button(btn_frame, text="Back", command=self.go_back).grid(row=0, column=5, padx=5)

    # ---------------------------------------------------------------------
    # FIXED: Reliable selection method that ALWAYS returns correct index
    # ---------------------------------------------------------------------
    def get_selected_index(self):
        selected = self.tree.selection()
        if not selected:
            return None
        
        values = self.tree.item(selected[0], "values")
        selected_task_id = str(values[0])  # ALWAYS STRING

        # Loop through self.data to match ID
        for idx, row in enumerate(self.data):
            if str(row[0]) == selected_task_id:
                return idx

        return None

    # ---------------------------------------------------------------------
    # ADD TASK
    # ---------------------------------------------------------------------
    def add_task(self):
        from ui_pages.DataForm import DataForm
        DataForm(self, "add")

    # ---------------------------------------------------------------------
    # EDIT TASK
    # ---------------------------------------------------------------------
    def edit_task(self):
        index = self.get_selected_index()
        if index is not None:
            from ui_pages.DataForm import DataForm
            DataForm(self, "edit", index)

    # ---------------------------------------------------------------------
    # MARK COMPLETED
    # ---------------------------------------------------------------------
    def mark_completed(self):
        index = self.get_selected_index()
        if index is not None:
            self.data[index][3] = "Completed"
            self.app.data_manager.write_user_data(self.app.current_user, self.data)
            self.switch(UserDataPage)

    # ---------------------------------------------------------------------
    # MARK UNCOMPLETED (Pending)
    # ---------------------------------------------------------------------
    def mark_uncompleted(self):
        index = self.get_selected_index()
        if index is not None:
            self.data[index][3] = "Pending"
            self.app.data_manager.write_user_data(self.app.current_user, self.data)
            self.switch(UserDataPage)

    # ---------------------------------------------------------------------
    # DELETE TASK
    # ---------------------------------------------------------------------
    def delete_task(self):
        index = self.get_selected_index()
        if index is not None:
            self.data.pop(index)
            self.app.data_manager.write_user_data(self.app.current_user, self.data)
            self.switch(UserDataPage)

    # ---------------------------------------------------------------------
    # GO BACK
    # ---------------------------------------------------------------------
    def go_back(self):
        from ui_pages.LandingPage import LandingPage
        self.switch(LandingPage)
