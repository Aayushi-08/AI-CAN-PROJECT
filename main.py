import yaml

from infrastructure.logger import setup_logger

from application.signal_controller import SignalController

from presentation.ui import MainUI


def load_config():

    with open("config.yaml", "r") as f:

        return yaml.safe_load(f)


def main():

    config = load_config()

    setup_logger(config["logging"])

    controller = SignalController(config)

    ui = MainUI(controller)

    ui.run()


if __name__ == "__main__":

    main()
