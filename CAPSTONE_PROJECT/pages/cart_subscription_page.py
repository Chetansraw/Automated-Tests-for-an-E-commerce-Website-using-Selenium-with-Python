from base.base_page import BasePage
from selenium.webdriver.common.by import By

class CartSubscriptionPage(BasePage):
    CART_BUTTON_LOCATOR=(By.XPATH,'//*[@id="header"]/div/div/div/div[2]/div/ul/li[3]/a')
    SUBSCRIPTION_TEXT_LOCATOR=(By.XPATH,'//*[@id="footer"]/div[1]/div/div/div[2]/div/h2')
    EMAIL_INPUT_LOCATOR=(By.XPATH,'//*[@id="susbscribe_email"]')
    ARROW_BUTTON_LOCATOR=(By.XPATH,'//*[@id="subscribe"]')
    SUCCESS_MESSAGE_LOCATOR=(By.XPATH,'//*[@id="success-subscribe"]/div')
    
    def click_cart_button(self):
        self.click(self.CART_BUTTON_LOCATOR)
        self.scroll_to_bottom()
        
    def verify_subscription_text(self):
        return self.find(self.SUBSCRIPTION_TEXT_LOCATOR).text
    
    def enter_email(self,email):
        self.enter_value(self.EMAIL_INPUT_LOCATOR,email)
        
    def click_arrow_button(self):
        self.click(self.ARROW_BUTTON_LOCATOR)
        
    def verify_success_message(self):
        return self.find(self.SUCCESS_MESSAGE_LOCATOR).text
    