from logging import exception

from Pages.Basepage import BasePage
from selenium.webdriver.common.by import By

class Myinfo(BasePage):

    My_info_click_locator=By.XPATH,"//span[text()='My Info']"
    Personal_details_locator=By.XPATH,"//a[text()='Personal Details']"
    Contact_details_locator=By.XPATH,"//a[text()='Contact Details']"
    Emergency_contact_locator=By.XPATH,"//a[text()='Emergency Contacts']"


    def validate_my_info_submenu(self):
        my_info_items=[self.Personal_details_locator,self.Contact_details_locator,
                       self.Emergency_contact_locator]
        for locator in my_info_items:
            try:
                self.isdisplayed(locator)
                self.is_clickable(locator)
            except exception as e:
                print(f"my_info_items :{locator} is failed")
                return False

        return True

    def click_myinfo(self):
        self.click(self.My_info_click_locator)

