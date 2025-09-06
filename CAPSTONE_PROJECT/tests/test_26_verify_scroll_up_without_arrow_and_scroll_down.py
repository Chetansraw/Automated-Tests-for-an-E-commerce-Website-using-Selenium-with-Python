from pages.subscription_home_page import SubscriptionHomePage
from pages.home_page import HomePage
import pytest
import time
from base.base_page import BasePage

@pytest.mark.usefixtures("init_driver")
class TestScrollUpWithoutArrow:
    def test_scroll_up(self):
        base=BasePage(self.driver)
        
        home=HomePage(self.driver)
        home.home_page()
        title=self.driver.title
        assert 'Automation Exercise' == title
        
        time.sleep(2)
        
        subscription=SubscriptionHomePage(self.driver)
        verify_sub=subscription.verify_subscription_text()
        assert 'SUBSCRIPTION' in verify_sub
        print("Verifyed 'SUBSCRIPTION' is visible successfully")
        
        base.scroll_to_top()
        
        time.sleep(4)
        verify_full=subscription.verify_full_feleged_text()
        assert 'Full-Fledged practice website for Automation Engineers' in verify_full
        print("Verifyed that page is scrolled up and 'Full-Fledged practice website for Automation Engineers' text is visible on screen successfully")