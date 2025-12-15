import time

import pytest

from Pages.Homepage import Homepage
from Pages.login_page import Login
from config.config import config
from utilities.Excel_read import invalid_data,valid_data
from Pages.Adminpage import Admin
from Pages.my_info_page import Myinfo
from Pages.Leavepage import Leave
from Pages.Claimpage import Claim

class TestCase:

    #Verify homepage url is accessible
    def test_open_url(self,setup):
        url=Login(setup)
        url.open_url(config.Base_url)

    #validating username and password and login button fields
    def test_validate_username_and_password(self,setup):
        login = Login(setup)
        assert login.validate_field_username()
        assert login.validate_field_password()
        assert login.validate_login_button()

    #Trying login with invalid credentials and user should not allowed login
    # error message should appears
    @pytest.mark.parametrize('username,password',invalid_data())
    def test_unsuccessful_login(self,setup,username,password):
        login=Login(setup)
        login.enter_username(username)
        login.enter_password(password)
        login.click_login_btn()
        assert login.invalid_text(),"logged in successful"

    #Login with the valid credentials and user redirected to homepage.
    @pytest.mark.parametrize('username,password',valid_data())
    def test_successful_login(self,setup,username,password):
        login = Login(setup)
        login.enter_username(username)
        login.enter_password(password)
        login.click_login_btn()
        home= Homepage(setup)
        assert home.dashboard_page_validation()

    #validating the menu items in homepage
    def test_verify_visible_and_clickable_of_menu_items(self,setup):
        menu_items=Homepage(setup)
        assert menu_items.validate_menu_items()

    #adding user from admin
    def test_add_user_from_Admin(self,setup):
        user=Homepage(setup)
        user.click_admin()
        user=Admin(setup)
        user.validate_admin_screen()
        user.click_add_button()
        user.validate_add_user_screen()
        user.click_userrole()
        user.click_admin()
        user.click_status()
        user.click_enabled()
        user.enter_free_text('t')
        user.click_employee_name()
        user.type_username('azar1234')
        user.type_password('demo123')
        user.type_confirm_password('demo123')
        user.click_submit()
        user.validate_adminpage('viewSystemUsers')

    #verifying the added users
    def test_verify_added_users(self,setup):
        verify=Admin(setup)
        user = Homepage(setup)
        user.click_admin()
        verify.validate_admin_screen()
        verify.search_user_name('azar1234')
        verify.search_click()
        #assertion used to verify the user
        assert 'azar1234'==verify.get_username(),'username not matched or not found'

    #deleteting the added user
    def test_delete_user(self,setup):
        delete=Admin(setup)
        delete.delete_click()
        delete.yes_delete_user()
        assert 'No Records Found'==delete.get_no_users(),"usersname is listed"

    #validating the menuitems in myinfo
    def test_validate_sub_menu_items_in_myinfo(self,setup):
        myinfo=Myinfo(setup)
        myinfo.click_myinfo()
        myinfo.validate_my_info_submenu()

   # assign leave to the employee
    def test_assign_leave(self,setup):
        leave = Homepage(setup)
        leave.click_leave()
        leave=Leave(setup)
        leave.click_assign_leave()
        leave.select_Employee_name('ter')
        leave.select_leave_type()
        leave.select_leave_option()
        leave.enter_from_date('2025-10-12')
        leave.click_assign()
        leave.confirm_leave()

    #Assign claim and validate it
    def test_claim(self,setup):
        claim=Claim(setup)
        claim.click_claim_menu()
        claim.validate_claim_screen()
        claim.click_assign_claim()
        claim.validate_assign_claim_screen()
        claim.select_employee_name('t')
        claim.select_event_type()
        claim.select_currency_type()
        claim.click_create_button()
        claim.wait_for_screen_load()
        claim.add_text_validate()

    #logout the user and validate the logout
    def test_logout(self,setup):
        logout=Admin(setup)
        logout.click_profile_menu()
        logout.click_logout_button()
        logout=Login(setup)
        logout.validate_login_button()






