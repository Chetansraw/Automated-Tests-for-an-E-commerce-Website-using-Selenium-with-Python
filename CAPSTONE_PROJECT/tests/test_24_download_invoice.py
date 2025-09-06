from pages.home_page import HomePage
from pages.checkout_page import CheckoutPage
from pages.registation_page import SignupPage
from pages.delete_page import DeletePage
import pytest
import os

@pytest.mark.usefixtures("init_driver")

class TestDownloadInvoice:
    def test_download_invoice(self):
        home=HomePage(self.driver)
        home.home_page()
        title=self.driver.title
        assert 'Automation Exercise' in title
        print("Verifyed the home page successfully")
        
        checkout=CheckoutPage(self.driver)
        checkout.click_add_product_to_cart()
        checkout.click_contine_shopping()
        checkout.click_cart_button()
        
        verify_cartpage=checkout.verify_cart()
        assert verify_cartpage is True  
        print("Verifyed the cart page dispalyed successfully")

        checkout.click_proceed_checkout_button()
        checkout.clcick_register_login_button()
        
        signup=SignupPage(self.driver)
        signup.sign_up_text('Chetan','rawat1@gmail.com')
        
        dob={
            "days":"2",
            "months":"1",
            "years":"2000"
        }
        signup.fill_details('Mr','test123',dob)
        
        signup.select_checkboxex()
        signup.account_information('Chetan',
                                   'rawat',
                                   'wipro'
                                   ,'rajendranagar',
                                   'kalugarh road',
                                   'India','uk','ddn',
                                   '248001','1234567890')
       
        verify_acc=signup.visible_account_created()
        assert 'ACCOUNT CREATED' in verify_acc
        print("Verifyed the account created successfully")
        
        signup.click_continue()
        
        verify_log=signup.logged_as()
        assert 'Chetan' in verify_log
        print("Verifyed the logged as username successfully")
        
        checkout.click_cart_button()
        checkout.click_proceed_checkout_button()
        
        verify_address=checkout.verify_address_details()
        assert 'Address Details' in verify_address
        print("Verifyed the address details successfully")
        
        verify_review=checkout.verify_review_your_order()
        assert 'Review Your Order' in verify_review
        print("Verifyed the review your order successfully")
        
        checkout.enter_comment("please deilver order fast")
        checkout.click_place_order_button()
        
        checkout.enter_payment_details('chetan',
                                       '345623451234','020',
                                       '11','2029')
        checkout.click_pay_confirm_order_button()
        
        verify_sucess=checkout.verify_succes_msg()
        assert 'Congratulations! Your order has been confirmed!' in verify_sucess
        print("Verifyed the succes message successfully")
        
        checkout.click_download_invoice()
        
        download_path=r"C:\Users\Luci_itachi\Downloads"
        file_name="invoice.txt"
        
        file_path=os.path.join(download_path, file_name)       

        for i in range(5):
            if os.path.exists(file_path):
                print("Invoice download successfully")
                assert True
                break
            else:
                print("Invoice download failed")
                
        
        checkout.click_continue()
        
        delete=DeletePage(self.driver)
        delete.delete_account()
        
        verify_del=delete.visible_ac_delete()
        assert 'ACCOUNT DELETED!' in verify_del
        print("Verifyed the account deleted successfully")
        
        delete.click_continue()