from pages.home_page import HomePage
from pages.registation_page import SignupPage
from pages.delete_page import DeletePage
from pages.address_details_page import AddressDetailsPage
import pytest

@pytest.mark.usefixtures("init_driver")
class TestAddressDetailsPage:
    def test_address_details(self):
        home=HomePage(self.driver)
        home.home_page()
        title=self.driver.title
        assert 'Automation Exercise' == title
        
        signup=SignupPage(self.driver)
        signup.open_login()
        signup.sign_up_text('Chetan','chetan9952@gmail.com')
        dob={
            "days":"2",
            "months":"1",
            "years":"2000"
        }
        signup.fill_details('Mr','Test123',dob)
        signup.select_checkboxex()
        signup.account_information('Chetan','Rawat','wipro','rajendra nagar','kalugarh road','India','uk','ddn','248001','9934556713')
        
        verify_acc_created=signup.visible_account_created()
        assert 'ACCOUNT CREATED!' in verify_acc_created
        print("Verifyed Account Created successfully")
        
        signup.click_continue()
        verify_log_as=signup.logged_as()
        assert 'Chetan' in verify_log_as
        print("Verifyed Logged as Username")
        
        address=AddressDetailsPage(self.driver)
        address.click_add_to_product()
        address.click_cointine_shopping()
        address.click_cart_button()
        
        verify_cartpage=address.verify_cart_page()
        assert verify_cartpage is True
        print("Verifyed Cart Page is displayes successfully")
        
        address.click_checkout()
        
        verify_delivery=address.verify_delivery_address().replace("YOUR DELIVERY ADDRESS", "").strip()
        verify_billing=address.verify_billing_address().replace("YOUR BILLING ADDRESS", "").strip()
        assert verify_delivery == verify_billing 
        print("Verifyed Delivery and Billing Address is same successfully")
        
        delete=DeletePage(self.driver)
        delete.delete_account()
        
        verify_del_acc=delete.visible_ac_delete()
        assert 'ACCOUNT DELETED!' in verify_del_acc
        print("Verifyed Account Deleted successfully")
        delete.click_continue()