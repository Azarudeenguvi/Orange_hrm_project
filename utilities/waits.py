from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec



class Waits:
    def __init__(self,driver):
        self.driver=driver
        self.wait=WebDriverWait(self.driver,20)

    def wait_for_click(self,locator):
        return self.wait.until(ec.element_to_be_clickable(locator))

    def wait_for_visible(self,locator):
        return self.wait.until(ec.visibility_of_element_located(locator))

    def wait_for_presence(self,locator):
        return self.wait.until(ec.presence_of_element_located(locator))

    def wait_for_url_contains(self,text):
        return self.wait.until(ec.url_contains(text))

    def wait_for_invisible(self,locator):
        return self.wait.until(ec.invisibility_of_element_located(locator))



