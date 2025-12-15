import logging
import os

class Loggen:
    def log_gen(self):
        os.makedirs("logs",exist_ok=True)
        logger=logging.getLogger()
        logger.setLevel(logging.INFO)
        formatter=logging.Formatter(fmt="%(asctime)s - %(levelname)s - %(name)s - %(message)s")

        # logging in files
        file=logging.FileHandler("logs/test.log")
        file.setFormatter(formatter)
        logger.addHandler(file)

        return logger





