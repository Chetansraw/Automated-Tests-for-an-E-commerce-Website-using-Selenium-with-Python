from pages.login_page import LoginPage
from pages.home_page import HomePage

import pytest

@pytest.mark.usefixtures("init_driver")

class TestLogin:
    def test_login(self):
        home=HomePage(self.driver)
        home.home_page()
        
        title=self.driver.title
        assert title =='Automation Exercise'
        
        print("verifyed home page successfully")
        
        login_obj=LoginPage(self.driver)
        login_obj.Signup_login_click()
        
        login_text=login_obj.verify_login()
        assert 'Login to your account' in login_text
        print("verifyed login to account page successfully")
        
        login_obj.login('chetan11sr@gmail.com','Test@123')
        logged_as=login_obj.verify_logged()
        assert 'Logged in as Chetan' in logged_as
        print("verifyed logged as username successfully")
        