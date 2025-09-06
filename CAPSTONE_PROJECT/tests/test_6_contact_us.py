from pages.contact_page import ContactPage
from pages.home_page import HomePage
import pytest

@pytest.mark.usefixtures("init_driver")

class TestContactUs:
    def test_contactus(self):
        home=HomePage(self.driver)
        home.home_page()
        title=self.driver.title
        assert title =='Automation Exercise'
        print("verifyed home page")
        
        contact=ContactPage(self.driver)
        contact.click_contact_us_button()
        verify_text=contact.verify_get_in_touch()
        assert "GET IN TOUCH" in verify_text
        print("verifyed get in touch ")
       

        contact.enter_text_coantactus( 'chetan',
            'chetan23sr@gmail.com',
            'important',
            'hello iam sending file')
        contact.upload_file(r'D:\producttesting\25VID1928\day38\CAPSTONE_PROJECT\example.text')
        contact.sumbit()
        contact.accept_alert()
        verify_success=contact.verify_success_text()
        assert 'Success! Your details have been submitted successfully.' in verify_success
        print("verifyed success message")
        contact.click_home_button()
        verify_home_page=self.driver.title
        assert 'Automation Exercise' in verify_home_page
        print("verifyed home page")