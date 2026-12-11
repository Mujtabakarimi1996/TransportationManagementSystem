
from model import TransportationModel
from view import TransportationView
from controller import TransportationController


def main() -> None:
    """Launch the transportation management system."""

    model = TransportationModel()
    view = TransportationView()
    controller = TransportationController(model, view)

    view.mainloop()


if __name__ == "__main__":
    main()
