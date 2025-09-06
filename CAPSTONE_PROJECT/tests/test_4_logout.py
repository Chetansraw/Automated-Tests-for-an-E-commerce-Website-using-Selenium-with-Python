from pages.login_page import LoginPage
from pages.home_page import HomePage
import pytest

@pytest.mark.usefixtures("init_driver")

class TestLogout:
    def test_logout(self):
        home =HomePage(self.driver)
        home.home_page()
        title=self.driver.title
        assert title == 'Automation Exercise'
        print("Verifyed tthe home page title")
        
        login_obj=LoginPage(self.driver)
        login_obj.Signup_login_click()
        login_acc_text=login_obj.verify_login()
        assert 'Login to your account' in login_acc_text
        print("Verifyed the login page title")
        
        login_obj.login("chetan11sr@gmail.com",'Test@123')
        
        logged_as_text=login_obj.verify_logged()
        assert 'Logged in as Chetan' in logged_as_text
        print("Verifyed the logged in as username")
        
        login_obj.logout_click()
        print("Verifyed the logout")
        
        login_text=login_obj.verify_login()
        assert 'Login to your account' in login_text
        print("Verifyed the login page ")