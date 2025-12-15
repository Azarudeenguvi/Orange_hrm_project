import os
from datetime import datetime


class Screenshot:
    def __init__(self,driver):
        self.driver=driver

    def get_screenshot(self,name):
        # create folder if not exists
        os.makedirs("screenshots", exist_ok=True)
        time_format=datetime.now().strftime("%Y%m%d-%H%M%S")
        file_name=f"screenshots/{name}_{time_format}.png"
        self.driver.save_screenshot(file_name)
        return file_name
