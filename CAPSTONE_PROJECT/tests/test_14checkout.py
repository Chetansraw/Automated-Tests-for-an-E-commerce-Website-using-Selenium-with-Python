from pages.home_page import HomePage
from pages.checkout_page import CheckoutPage
from pages.registation_page import SignupPage
import pytest
from pages.delete_page import DeletePage
import time

@pytest.mark.usefixtures("init_driver")
class TestCheckout:
    def test_checkout(self):
        home=HomePage(self.driver)
        home.home_page()
        title=self.driver.title
        assert title == 'Automation Exercise'
        print("Verfiyed home page visible successfully")
        
        checkout=CheckoutPage(self.driver)
        checkout.click_add_product_to_cart()
        checkout.click_contine_shopping()
        checkout.click_cart_button()
        verify_cartpage=checkout.verify_cart_page()
        assert 'Shopping Cart' in verify_cartpage
        print("Verfiyed cart page visible successfully")
        
        checkout.click_proceed_checkout_button()
        checkout.clcick_register_login_button()
        
        signup=SignupPage(self.driver)
        signup.sign_up_text('Chetan','chetan15623@gmail.com')
        
        dob = {
            "days": "18",
            "months": "2",
            "years": "1909"
        }
        signup.fill_details('Mr','test123',dob)
        signup.select_checkboxex()
        
        signup.account_information('Chetan','Rawat','wipro','rajendra nager','kalugarh rod','India','uk','ddn','248001','99234556677')
        
        verify_account=signup.visible_account_created()
        assert 'ACCOUNT CREATED!' in verify_account
        print("Verfiyed account created successfully")
        signup.click_continue()
        
        verify_logged=signup.logged_as()
        assert 'Chetan' in verify_logged
        print("Verfiyed logged username successfully")
        
        checkout.click_cart_button()
        checkout.click_proceed_checkout_button()
        
        time.sleep(2)
        verify_address=checkout.verify_address_details()
        assert 'Address Details' in verify_address
        print("Verfiyed address details successfully")
        
        verify_review=checkout.verify_review_your_order()
        assert 'Review Your Order' in verify_review
        print("Verfiyed review your order successfully")
        
        checkout.enter_comment("please send product within 3 days")
        checkout.click_place_order_button()
        
        checkout.enter_payment_details('chetan','6070890567898','345','11','27')
        checkout.click_pay_confirm_order_button()
        verify_order=checkout.verify_succes_msg()
        assert 'Congratulations! Your order has been confirmed!' in verify_order
        print("Verfiyed order placed successfully")
        
        time.sleep(2)
        
        delete=DeletePage(self.driver)
        delete.delete_account()
        verify_delete_acc=delete.visible_ac_delete()
        assert 'ACCOUNT DELETED!' in verify_delete_acc
        print("Verfiyed account deleted successfully")
         
        delete.click_continue()
        