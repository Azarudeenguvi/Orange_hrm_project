from selenium.webdriver.common.by import By
from Pages.Basepage import BasePage

class Homepage(BasePage):
    Admin_locator=By.XPATH,"//span[text()='Admin']"
    PIM_locator=By.XPATH,"//span[text()='PIM']"
    Leave_locator=By.XPATH,"//span[text()='Leave']"
    Time_locator=By.XPATH,"//span[text()='Time']"
    Recruitment_locator=By.XPATH,"//span[text()='Recruitment']"
    Myinfo_locator=By.XPATH,"//span[text()='My Info']"
    performance_locator=By.XPATH,"//span[text()='Performance']"
    Dashboard_locator=By.XPATH,"//span[text()='Dashboard']"

    def dashboard_page_validation(self):
        return self.url_validation('dashboard')

    def validate_menu_items(self):
        menu_items=[self.Admin_locator,self.PIM_locator,self.Leave_locator,self.Time_locator,
                    self.Recruitment_locator,self.Myinfo_locator,self.performance_locator,
                    self.Dashboard_locator]

        for locator in menu_items:
            try:
                self.isdisplayed(locator)
                self.is_clickable(locator)
            except Exception as e:
                print(f"Menu failed: {locator}")
                return False
        return True

    def click_admin(self):
        self.click(self.Admin_locator)

    def click_leave(self):
        self.click(self.Leave_locator)
