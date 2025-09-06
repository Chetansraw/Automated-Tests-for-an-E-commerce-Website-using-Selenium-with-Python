from pages.home_page import HomePage
from pages.registation_page import SignupPage
from pages.delete_page import DeletePage
from pages.checkout_page import CheckoutPage
import pytest
import time

@pytest.mark.usefixtures("init_driver")
class TestRegisterBeforeCheckout:
    def test_register_before_checkout(self):
        home=HomePage(self.driver)
        home.home_page()
        title=self.driver.title
        assert title =='Automation Exercise'
        
        signup=SignupPage(self.driver)
        signup.open_login()
        signup.sign_up_text('chetan','chetan1234@gmail.com')
        dob = {
            "days": "18",
            "months": "2",
            "years": "2019"
        }
        signup.fill_details('Mr','Test122',dob)
        signup.select_checkboxex()
        signup.account_information('chetan','rawat','wipro','rajendra nagar','kalugarh road','India','uk','ddn','248001','9929393484')
        verify_account_created=signup.visible_account_created()
        assert 'ACCOUNT CREATED!' in verify_account_created
        print("Verifyed Acccount Created")
        signup.click_continue()
        verify_logged=signup.logged_as()
        assert 'chetan' in verify_logged
        print("Verifyed logged username succesfully")
        
        time.sleep(2)
        
        checkout=CheckoutPage(self.driver)
        checkout.click_add_product_to_cart()
        checkout.click_contine_shopping()
        checkout.click_cart_button()
        verify_cartpage=checkout.verify_cart_page()
        assert 'Shopping Cart' in verify_cartpage
        print("Verifyed that cart page is displayed successfully") 
        
        checkout.click_proceed_checkout_button()
        verify_address=checkout.verify_address_details()
        assert 'Address Details' in verify_address
        verify_review=checkout.verify_review_your_order()
        assert 'Review Your Order' in verify_review
        print("Verifyed both address details and review your order successfully")
        
        checkout.enter_comment("please deliver the order within 3 days")
        checkout.click_place_order_button()
        checkout.enter_payment_details('chetan','1234567893','123','11','2028')
        checkout.click_pay_confirm_order_button()
        verify_success=checkout.verify_succes_msg()
        assert 'Congratulations! Your order has been confirmed!' in verify_success
        print("Verifyed the order placed successfully")
        
        
        
        delete=DeletePage(self.driver)
        delete.delete_account()
        verify_delete=delete.visible_ac_delete()
        assert 'ACCOUNT DELETED!' in verify_delete
        print("Verifyed Account Deleted successfully")
        delete.click_continue()    
            
        