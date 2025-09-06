from base.base_page import BasePage
from selenium.webdriver.common.by import By

class LoginPage(BasePage):
    SIGNUP_LOGIN_BUTTON_LOCATOR=(By.XPATH,'//*[@id="header"]/div/div/div/div[2]/div/ul/li[4]/a')
    LOGIN_TITLE_LOCATOR=(By.XPATH,'//*[@id="form"]/div/div/div[1]/div/h2')
    EMAIL_LOCATOR=(By.XPATH,'//*[@id="form"]/div/div/div[1]/div/form/input[2]')
    PASSWORD_LOCATOR=(By.XPATH,'//*[@id="form"]/div/div/div[1]/div/form/input[3]')
    LOGIN_BUTTON_LOCATOR=(By.XPATH,'//*[@id="form"]/div/div/div[1]/div/form/button')
    
    LOGGED_TILTLE_LOCATOR=(By.XPATH,'//*[@id="header"]/div/div/div/div[2]/div/ul/li[10]/a')
    
    INCORRECT_LOGIN_LOCATOR=(By.XPATH,'//*[@id="form"]/div/div/div[1]/div/form/p')
    
    LOGOUT_BUTTON_LOCATOR=(By.XPATH,'//*[@id="header"]/div/div/div/div[2]/div/ul/li[4]/a')
    
    def Signup_login_click(self):
        self.click(self.SIGNUP_LOGIN_BUTTON_LOCATOR)
        
    def verify_login(self):
        return self.find(self.LOGIN_TITLE_LOCATOR).text
    
    def login(self,email,password):
        self.enter_value(self.EMAIL_LOCATOR,email)
        self.enter_value(self.PASSWORD_LOCATOR,password)
        self.click(self.LOGIN_BUTTON_LOCATOR)   
        
    def verify_logged(self):
        return self.find(self.LOGGED_TILTLE_LOCATOR).text
    
    def verrfy_incorrect_login(self):
        return self.find(self.INCORRECT_LOGIN_LOCATOR).text
    
    def logout_click(self):
        self.click(self.LOGOUT_BUTTON_LOCATOR)