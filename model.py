
import csv
from pathlib import Path
from datetime import datetime


class TransportationModel:
    """Manage transportation requests."""

    def __init__(self) -> None:
        """Initialize transportation records."""
        self.__records: list[dict[str, str]] = []

        self.file_path = Path(__file__).with_name(
            "transportation.csv"
        )

        self.fields = [
            "Client ID",
            "Destination",
            "Appointment Date",
            "Appointment Time",
            "Pickup Time",
            "Return Time"
        ]

    def validate(self, request: dict[str, str]) -> None:
        """Validate transportation information."""
        for field in self.fields:
            if not request.get(field):
                raise ValueError(f"{field} is required.")

            if not request[field].strip():
                raise ValueError(f"{field} is required.")

        if not request["Client ID"].isdigit():
            raise ValueError(
                "Client ID must contain numbers only."
            )

        try:
            datetime.strptime(
                request["Appointment Date"], "%m/%d/%Y"
            )

            appointment = datetime.strptime(
                request["Appointment Time"], "%H:%M"
            )

            pickup = datetime.strptime(
                request["Pickup Time"], "%H:%M"
            )

            return_time = datetime.strptime(
                request["Return Time"], "%H:%M"
            )

        except ValueError:
            raise ValueError(
                "Use MM/DD/YYYY for dates and HH:MM for times."
            )

        if not pickup < appointment < return_time:
            raise ValueError(
                "Pickup must be before the appointment "
                "and return must be afterward."
            )

    def add_request(self, request: dict[str, str]) -> None:
        """Add and save a transportation request."""
        self.validate(request)

        records = self.get_records()
        records.append(request.copy())

        self.save_records(records)

    def update_request(
        self, index: int, request: dict[str, str]
    ) -> None:
        """Update an existing transportation request."""
        self.validate(request)

        if not 0 <= index < len(self.__records):
            raise ValueError(
                "Please select a valid request."
            )

        records = self.get_records()
        records[index] = request.copy()

        self.save_records(records)

    def delete_request(self, index: int) -> None:
        """Delete a selected transportation request."""
        if not 0 <= index < len(self.__records):
            raise ValueError(
                "Please select a valid request."
            )

        records = self.get_records()
        records.pop(index)

        self.save_records(records)

    def get_records(self) -> list[dict[str, str]]:
        """Return copies of transportation records."""
        return [
            record.copy() for record in self.__records
        ]

    def save_records(
        self, records: list[dict[str, str]]
    ) -> None:
        """Save transportation records safely to CSV."""
        temp_path = self.file_path.with_suffix(".tmp")

        with open(
            temp_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file, fieldnames=self.fields
            )

            writer.writeheader()
            writer.writerows(records)

        temp_path.replace(self.file_path)
        self.__records = records

    def load_records(self) -> None:
        """Load saved transportation records."""
        if not self.file_path.exists():
            return

        with open(
            self.file_path,
            "r",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            if reader.fieldnames != self.fields:
                raise ValueError("Invalid CSV format.")

            records = list(reader)

            for record in records:
                self.validate(record)

            self.__records = records
