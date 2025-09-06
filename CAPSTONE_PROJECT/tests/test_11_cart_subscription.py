from pages.cart_subscription_page import CartSubscriptionPage
from pages.home_page import HomePage
import pytest

@pytest.mark.usefixtures("init_driver")
class TestCartSubscription:
    def test_cart_subscription(self):
        home=HomePage(self.driver)
        home.home_page()
        title=self.driver.title
        assert title=="Automation Exercise"
        print("verfied home page")
        
        cart=CartSubscriptionPage(self.driver)
        cart.click_cart_button()
        verify_cart=cart.verify_subscription_text()
        assert 'SUBSCRIPTION' in verify_cart
        print("verified subscription")
        
        cart.enter_email('chetan1129@gmail.com')
        cart.click_arrow_button()
        
        verify_success_text=cart.verify_success_message()
        assert 'You have been successfully subscribed!' in verify_success_text
        print("verifiedsuccess message 'You have been successfully subscribed!' is visible")
        
