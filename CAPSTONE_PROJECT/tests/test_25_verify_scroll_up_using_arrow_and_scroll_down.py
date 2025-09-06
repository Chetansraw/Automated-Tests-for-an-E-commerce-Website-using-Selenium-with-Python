from pages.subscription_home_page import SubscriptionHomePage
from pages.home_page import HomePage
import pytest
import time

@pytest.mark.usefixtures("init_driver")
class TestVerifyScrollUpWithArrow:
    def test_scroll(self):
        home=HomePage(self.driver)
        home.home_page()
        title=self.driver.title
        assert 'Automation Exercise'== title
        print("Verifyes home page successfully")
        
        time.sleep(1)
        
        subscription=SubscriptionHomePage(self.driver)
        verify_sub=subscription.verify_subscription_text()
        assert 'SUBSCRIPTION' in verify_sub 
        print("Verifyed SUBSCRIPTION is visible successfully")
        
        time.sleep(2)
        
        home.click_arrow_up_button()
        print("verifyed that the page is scrolled up")
        
        time.sleep(1)
        verify_text=home.verify_full_feleged_text()
        assert 'Full-Fledged practice website for Automation Engineers' in verify_text
        print("Verifyed Full-Fledged practice website for Automation Engineers is visible on screen successfully")
          