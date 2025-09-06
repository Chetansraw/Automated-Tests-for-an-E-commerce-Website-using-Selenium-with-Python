from pages.login_page import LoginPage
from pages.home_page import HomePage
import pytest

@pytest.mark.usefixtures("init_driver")

class TestIncoreectLogin:
    def test_incorrect_login(self):
        home=HomePage(self.driver)
        home.home_page()
        
        title=self.driver.title
        assert title =='Automation Exercise'
        print("verifyed home page title")
        
        login_obj=LoginPage(self.driver)
        login_obj.Signup_login_click()
        
        login_acc_text=login_obj.verify_login()
        assert 'Login to your account' in login_acc_text
        print("verifyed login to your account")
        
        login_obj.login("chetan@example.com",'123445')
        
        incorrect_login=login_obj.verrfy_incorrect_login()
        assert 'Your email or password is incorrect!' in incorrect_login
        print("verifyed incorrect login")
        self.driver.save_screenshot("incorrect_login.png")