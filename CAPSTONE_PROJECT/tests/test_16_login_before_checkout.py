from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.checkout_page import CheckoutPage
import pytest

@pytest.mark.usefixtures("init_driver")
class TestLoginBeforeCheckout:
    def test_login_checkout(self):
        home=HomePage(self.driver)
        home.home_page()
        title=self.driver.title
        assert  title == 'Automation Exercise'
        print("Verifyed home page successfully")
        
        login=LoginPage(self.driver)
        login.Signup_login_click()
        login.login('chetan11sr@gmail.com','Test@123')
        
        verify_log_as=login.verify_logged()
        assert 'Chetan' in verify_log_as
        print("Verifyed logged as username is successfully")
        
        checkout=CheckoutPage(self.driver)
        checkout.click_add_product_to_cart()
        checkout.click_contine_shopping()
        checkout.click_cart_button()
        verify_cart=checkout.verify_cart_page()
        assert 'Shopping Cart' in verify_cart
        print("verifyed cart page successfully")
        
        checkout.click_proceed_checkout_button()
        verify_address=checkout.verify_address_details()
        assert 'Address Details' in verify_address
        verify_reviw=checkout.verify_review_your_order()
        assert 'Review Your Order' in verify_reviw
        print("verifyed address and review page successfully")
        checkout.enter_comment("please send the goods within 3 days")
        checkout.click_place_order_button()
        
        checkout.enter_payment_details('chetan','1234567891','234','11','2026')
        checkout.click_pay_confirm_order_button()
        verify_success=checkout.verify_succes_msg()
        assert 'Congratulations! Your order has been confirmed!' in verify_success
        print("verifyed places ordered successfully")
        