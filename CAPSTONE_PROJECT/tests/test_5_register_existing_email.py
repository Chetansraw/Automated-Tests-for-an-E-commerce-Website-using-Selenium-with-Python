from pages.home_page import HomePage
from pages.registation_page import SignupPage
import pytest

@pytest.mark.usefixtures("init_driver")

class  TestExistingEmail:
    def test_existing_email(self):
        home=HomePage(self.driver)
        home.home_page()
        title=self.driver.title
        assert title =='Automation Exercise'
        print("Verifyed home page")
        
        signup=SignupPage(self.driver)
        signup.open_login()
        new_user_signup_text=signup.visible_new_user()
        assert 'New User Signup!' in new_user_signup_text
        print("Verifyed New User Signup!")
        
        signup.sign_up_text('chetan','chetan11sr@gmail.com')
        
        verify_email_error=signup.verify_email_already_exist()
        assert 'Email Address already exist!' in verify_email_error
        print("Verifyed Email Address already exist!")