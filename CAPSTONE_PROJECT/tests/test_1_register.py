import pytest
from pages.home_page import HomePage
from pages.registation_page import SignupPage
import time
from pages.delete_page import DeletePage

@pytest.mark.usefixtures("init_driver")

class TestRegister:

    def test_register_user(self):
        try:
             homepage_obj = HomePage(self.driver)
             homepage_obj.home_page()
             title = self.driver.title
             assert "Automation Exercise" == title
             print("Verify that home page is visible successfully")

             res_obj = SignupPage(self.driver)
             res_obj.open_login()
             text_new_user = res_obj.visible_new_user()
             assert text_new_user == "New User Signup!" 
             print ("Verify 'New User Signup!' is visible")

             res_obj.sign_up_text("Chetan","chetan798@gmail.com")
             enter_ac_info_text = res_obj.visible_enter_account_information()
             assert enter_ac_info_text == "ENTER ACCOUNT INFORMATION"
             print("Verifyed ENTER ACCOUNT INFORMATION successfully" )

             dob = {
                "days": "18",
                "months": "2",
                 "years": "2019"
             }
             res_obj.fill_details("Mr", "Abcdef@123", dob)
             time.sleep(2)
             res_obj.select_checkboxex()
        
             time.sleep(2)
        
             res_obj.account_information("Chetan","Rawat","wipro","rajendra nagar","kalugarh road","India","uk","dehradun","248001","9927337013")
        
             time.sleep(2)
        
             account_create_text=res_obj.visible_account_created()
             assert account_create_text == "ACCOUNT CREATED!"
             print("Verifyed ACCOUNT CREATED! successfully")
        
             res_obj.click_continue()
        
             logged_as_text=res_obj.logged_as()
       
             print(logged_as_text)
      
             del_obj=DeletePage(self.driver)
             del_obj.delete_account()
        
             del_ac_text=del_obj.visible_ac_delete()
             assert del_ac_text == "ACCOUNT DELETED!"
             print("Verifyed ACCOUNT DELETED! successfully")
        
             del_obj.click_continue()
        
        
        except Exception as e:
            print(e)
            print("Test Failed")
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
       


    




    
    

    