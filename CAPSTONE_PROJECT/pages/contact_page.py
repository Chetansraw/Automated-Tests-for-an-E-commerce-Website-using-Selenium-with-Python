from base.base_page import BasePage
from selenium.webdriver.common.by import By

class ContactPage(BasePage):
    CONTACT_US_BUTTON_LOCATOR=(By.XPATH,'//*[@id="header"]/div/div/div/div[2]/div/ul/li[8]/a')
    GET_IN_TOUCH_LOCATOR=(By.XPATH,'//*[@id="contact-page"]/div[2]/div[1]/div/h2')
    NAME_LOCATOR=(By.XPATH,'//*[@id="contact-us-form"]/div[1]/input')
    EMAIL_LOCATOR=(By.XPATH,'//*[@id="contact-us-form"]/div[2]/input')
    SUBJECT_LOCATOR=(By.XPATH,'//*[@id="contact-us-form"]/div[3]/input')
    MESSAGE_LOCATOR=(By.XPATH,'//*[@id="message"]')
    CHOOSE_FILE_LOCATOR=(By.XPATH,'//*[@id="contact-us-form"]/div[5]/input')
    SUBMIT_BUTTON_LOCATOR=(By.XPATH,'//*[@id="contact-us-form"]/div[6]/input')
    SUCCESS_MESSAGE_LOCATOR=(By.XPATH,'//*[@id="contact-page"]/div[2]/div[1]/div/div[2]')
    HOME_BUTTON_LOCATOR=(By.XPATH,'//*[@id="form-section"]/a')
    
    def click_contact_us_button(self):
        self.click(self.CONTACT_US_BUTTON_LOCATOR)
        
    def verify_get_in_touch(self):
        return self.find(self.GET_IN_TOUCH_LOCATOR).text
    
    def enter_text_coantactus(self,name,email,subject,meessage):
        self.enter_value(self.NAME_LOCATOR,name)
        self.enter_value(self.EMAIL_LOCATOR,email)
        self.enter_value(self.SUBJECT_LOCATOR,subject)
        self.enter_value(self.MESSAGE_LOCATOR,meessage)
        
    def upload_file(self,file_path):
        self.find(self.CHOOSE_FILE_LOCATOR).send_keys(file_path)
        
    def sumbit(self):
        self.click(self.SUBMIT_BUTTON_LOCATOR)
        
    def accept_alert(self):
        alert=self.driver.switch_to.alert
        alert.accept()
        
    def verify_success_text(self):
        return self.find(self.SUCCESS_MESSAGE_LOCATOR).text
        
    def click_home_button(self):
        self.click(self.HOME_BUTTON_LOCATOR)