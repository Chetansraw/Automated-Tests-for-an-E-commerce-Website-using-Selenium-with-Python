from selenium.webdriver.common.by import By
from base.base_page import BasePage
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.select import Select

class SignupPage(BasePage):
    SIGNUP_LOGIN_CLICK = (By.XPATH, '//*[@id="header"]/div/div/div/div[2]/div/ul/li[4]/a') 
    SIGNUP_NAME = (By.XPATH,'//*[@id="form"]/div/div/div[3]/div/form/input[2]')
    SIGNUP_EMAIL = (By.XPATH,'//*[@id="form"]/div/div/div[3]/div/form/input[3]')
    SIGNUP = (By.XPATH,'//*[@id="form"]/div/div/div[3]/div/form/button')
    NEW_USER_SIGNUP_LOCATOR = (By.XPATH,'//*[@id="form"]/div/div/div[3]/div/h2')
    ENTER_ACCOUNT_LOCATOR = (By.XPATH,'//*[@id="form"]/div/div/div/div[1]/h2/b')

    EMAIL_ALREADY_EXIST_LOCATOR=(By.XPATH,'//*[@id="form"]/div/div/div[3]/div/form/p')     

    ENTER_ACCOUNT_LOCATOR = (By.XPATH,'//*[@id="form"]/div/div/div/div[1]/h2/b')
    PASSWORD_LOCATOR = (By.ID, "password")
    MR_TITLE_LOCATOR = (By.ID, "id_gender1")
    MRS_TITLE_LOCATOR = (By.ID, "id_gender2")
    DOB_LOCATOR = {
          "days": (By.ID, "days"),
          "months": (By.ID, "months"),
          "years": (By.ID, "years")
     }
    NEWSLETTER_LOCATOR = (By.ID, "newsletter")
    OPTIN_LOCATOR = (By.ID, "optin")
    
    FIRST_NAME_LOCATOR=(By.XPATH,"//*[@id='first_name']")
    LAST_NAME_LOCATOR=(By.XPATH,"//*[@id='last_name']")
    COMPANY_LOCATOR=(By.XPATH,"//*[@id='company']")
    ADDRESS1_LOCATOR=(By.XPATH,"//*[@id='address1']")
    ADDRESS2_LOCATOR=(By.XPATH,"//*[@id='address2']")
    COUNTRY_LOCATOR=(By.XPATH,'//*[@id="country"]')
    CITY_LOCATOR=(By.XPATH,"//*[@id='city']")
    STATE_LOCATOR=(By.XPATH,"//*[@id='state']")
    ZIP_LOCATOR=(By.XPATH,"//*[@id='zipcode']")
    MOBILE_NUMBER_LOCATOR=(By.XPATH,"//*[@id='mobile_number']")
    CREATE_ACCOUNT_LOCATOR=(By.XPATH,"//*[@id='form']/div/div/div/div/form/button")
    
    ACCOUNT_CREATED_LOCATOR = (By.XPATH, '//*[@id="form"]/div/div/div/h2/b')
    CONTINUE_LOCATOR = (By.XPATH, '//*[@id="form"]/div/div/div/div/a')
    LOGGED_AS_LOCATOR = (By.XPATH, '//*[@id="header"]/div/div/div/div[2]/div/ul/li[10]/a')
    DELETE_AC_LOCATOR = (By.XPATH, '//*[@id="header"]/div/div/div/div[2]/div/ul/li[5]/a')
    
    def open_login(self):
         self.click(self.SIGNUP_LOGIN_CLICK)

    def SignUp(self,email,text):
         self.open_login()
         self.send_keys(self.SIGNUP_EMAIL,email)
         self.send_keys(text)
         self.click(self.SIGNUP)

    def visible_new_user(self):
         return self.find(self.NEW_USER_SIGNUP_LOCATOR).text
    
    def sign_up_text(self, name, email):
         self.enter_value(self.SIGNUP_NAME,name)
         self.enter_value(self.SIGNUP_EMAIL,email)
         self.click(self.SIGNUP)
        # print("Registration Successful")
     
     
    def visible_enter_account_information(self):
         return self.find(self.ENTER_ACCOUNT_LOCATOR).text
     
    
    def fill_details(self, title, password, dob):
          if title.lower() == "mr":
               self.click(self.MR_TITLE_LOCATOR)
          else :
               self.click(self.MRS_TITLE_LOCATOR)
               
          self.enter_value(self.PASSWORD_LOCATOR, password)
          
          for key, value in self.DOB_LOCATOR.items():
               dropdown = self.find(value)
               selector = Select(dropdown)
               selector.select_by_value(dob[key])
     
    def select_checkboxex(self):
          self.click(self.NEWSLETTER_LOCATOR)
          self.click(self.OPTIN_LOCATOR)
          
    def account_information(self,fname,lname,company,address1,address2,country,state,city,zipcode,mobile_number):
         self.scroll_by(0,200)
         self.enter_value(self.FIRST_NAME_LOCATOR,fname)
         self.enter_value(self.LAST_NAME_LOCATOR,lname)
         self.enter_value(self.COMPANY_LOCATOR,company)
         self.enter_value(self.ADDRESS1_LOCATOR,address1)
         self.enter_value(self.ADDRESS2_LOCATOR,address2)
         
         dropdown = self.find(self.COUNTRY_LOCATOR)
         select = Select(dropdown)
         select.select_by_visible_text(country)
         
         self.scroll_by(0,500)
         self.enter_value(self.STATE_LOCATOR,state)
         self.enter_value(self.CITY_LOCATOR,city)
         self.enter_value(self.ZIP_LOCATOR,zipcode)
         self.enter_value(self.MOBILE_NUMBER_LOCATOR,mobile_number)
         self.click(self.CREATE_ACCOUNT_LOCATOR)
        # print("Account Information Entered")
         
         
    def visible_account_created(self):
         return self.find(self.ACCOUNT_CREATED_LOCATOR).text
    
    def click_continue(self):
         self.click(self.CONTINUE_LOCATOR)
         
    def logged_as(self):
          return self.find(self.LOGGED_AS_LOCATOR).text
     
    def delete_acc(self):
          self.click(self.DELETE_AC_LOCATOR)
          
          
    def verify_email_already_exist(self):
          return self.find(self.EMAIL_ALREADY_EXIST_LOCATOR).text

          

         
         
         
         
         
         
         
        