import tkinter as tk
from tkinter import ttk


class TransportationView(tk.Tk):
    """Create the transportation management interface."""

    def __init__(self) -> None:
        """Initialize the application window."""
        super().__init__()

        self.title("Transportation Management System")
        self.geometry("900x600")

        ttk.Label(
            self,
            text="Transportation Management System",
            font=("Arial", 22, "bold")
        ).pack(pady=20)

        self.form = ttk.Frame(self)
        self.form.pack(pady=10)

        self.entries: dict[str, ttk.Entry] = {}

        fields = [
            "Client ID",
            "Destination",
            "Appointment Date",
            "Appointment Time",
            "Pickup Time",
            "Return Time"
        ]

        for row, field in enumerate(fields):
            ttk.Label(self.form, text=field).grid(
                row=row, column=0, padx=10,
                pady=5, sticky="w"
            )

            entry = ttk.Entry(self.form, width=35)
            entry.grid(row=row, column=1, pady=5)

            self.entries[field] = entry

        button_frame = ttk.Frame(self)
        button_frame.pack(pady=15)

        self.btn_add = ttk.Button(
            button_frame, text="Add Request"
        )
        self.btn_add.pack(side="left", padx=5)

        self.btn_update = ttk.Button(
            button_frame, text="Update"
        )
        self.btn_update.pack(side="left", padx=5)

        self.btn_delete = ttk.Button(
            button_frame, text="Delete"
        )
        self.btn_delete.pack(side="left", padx=5)

        self.btn_clear = ttk.Button(
            button_frame, text="Clear"
        )
        self.btn_clear.pack(side="left", padx=5)

        self.table = ttk.Treeview(
            self, columns=fields, show="headings"
        )

        for field in fields:
            self.table.heading(field, text=field)
            self.table.column(field, width=130)

        self.table.pack(
            fill="both", expand=True, padx=20, pady=10
        )