from pages.subscription_home_page import SubscriptionHomePage
from pages.home_page import HomePage
import pytest

@pytest.mark.usefixtures("init_driver")
class TestSubscription:
    def test_subscription_home_page(self):
        home=HomePage(self.driver)
        home.home_page()
        title=self.driver.title
        assert title == 'Automation Exercise'
        print("Verifying HomePage")
        
        
        subscription=SubscriptionHomePage(self.driver)
        verfiy_text_subscription=subscription.verify_subscription_text()
        assert 'SUBSCRIPTION' in verfiy_text_subscription
        print("Verifying Subscription text")
        
      
        subscription.enter_email('chetan2@gmail.com')
        subscription.click_arrow_button()
        
        
        verify_success_msg=subscription.verify_subscription_success_message()
        assert 'You have been successfully subscribed!' in verify_success_msg
        print("Verifying Subscription Success Message")