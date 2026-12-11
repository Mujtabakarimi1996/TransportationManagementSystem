
import tkinter as tk
from tkinter import messagebox

from model import TransportationModel
from view import TransportationView


class TransportationController:
    """Control transportation management operations."""

    def __init__(
        self,
        model: TransportationModel,
        view: TransportationView
    ) -> None:
        """Connect buttons and load saved records."""
        self.model = model
        self.view = view

        self.view.btn_add.config(command=self.add_request)
        self.view.btn_update.config(command=self.update_request)
        self.view.btn_delete.config(command=self.delete_request)
        self.view.btn_clear.config(command=self.clear_fields)

        self.view.table.bind(
            "<<TreeviewSelect>>", self.select_request
        )

        try:
            self.model.load_records()
            self.refresh_table()
        except (OSError, ValueError) as error:
            messagebox.showerror("Loading Error", str(error))

    def get_input(self) -> dict[str, str]:
        """Collect information from input fields."""
        return {
            field: entry.get().strip()
            for field, entry in self.view.entries.items()
        }

    def add_request(self) -> None:
        """Add a new transportation request."""
        try:
            self.model.add_request(self.get_input())
            self.refresh_table()
            self.clear_fields()

            messagebox.showinfo(
                "Success", "Transportation request added."
            )

        except (ValueError, OSError) as error:
            messagebox.showerror("Error", str(error))

    def get_selected_index(self) -> int:
        """Return the selected record index."""
        selected = self.view.table.selection()

        if not selected:
            raise ValueError("Please select a request first.")

        return int(selected[0])

    def update_request(self) -> None:
        """Update a selected transportation request."""
        try:
            index = self.get_selected_index()

            self.model.update_request(
                index, self.get_input()
            )

            self.refresh_table()
            self.clear_fields()

            messagebox.showinfo(
                "Success", "Transportation request updated."
            )

        except (ValueError, OSError) as error:
            messagebox.showerror("Error", str(error))

    def delete_request(self) -> None:
        """Delete a selected transportation request."""
        try:
            index = self.get_selected_index()

            confirm = messagebox.askyesno(
                "Confirm Delete",
                "Do you want to delete this request?"
            )

            if confirm:
                self.model.delete_request(index)
                self.refresh_table()
                self.clear_fields()

                messagebox.showinfo(
                    "Success", "Transportation request deleted."
                )

        except (ValueError, OSError) as error:
            messagebox.showerror("Error", str(error))

    def clear_fields(self) -> None:
        """Clear all input fields and table selections."""
        for entry in self.view.entries.values():
            entry.delete(0, tk.END)

        for item in self.view.table.selection():
            self.view.table.selection_remove(item)

    def refresh_table(self) -> None:
        """Display all saved transportation requests."""
        for item in self.view.table.get_children():
            self.view.table.delete(item)

        for index, record in enumerate(
            self.model.get_records()
        ):
            values = [
                record[field] for field in self.model.fields
            ]

            self.view.table.insert(
                "", "end", iid=str(index), values=values
            )

    def select_request(self, event: tk.Event) -> None:
        """Display selected request information in the form."""
        selected = self.view.table.selection()

        if not selected:
            return

        values = self.view.table.item(
            selected[0], "values"
        )

        for field, value in zip(
            self.model.fields, values
        ):
            entry = self.view.entries[field]
            entry.delete(0, tk.END)
            entry.insert(0, value)
