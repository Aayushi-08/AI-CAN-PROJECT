import logging
import os


def setup_logger(config):

    os.makedirs("logs", exist_ok=True)

    logging.basicConfig(
        filename=config["file"],
        level=getattr(logging, config["level"]),
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    print("Logger initialized")
