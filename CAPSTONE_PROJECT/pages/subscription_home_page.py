from base.base_page import BasePage
from selenium.webdriver.common.by import By

class SubscriptionHomePage(BasePage):
    SUBSCRIPTION_TEXT_LOCATOR=(By.XPATH,'//*[@id="footer"]/div[1]/div/div/div[2]/div/h2')
    EMAIL_ADD_LOCATOR=(By.XPATH,'//*[@id="susbscribe_email"]')
    ARROW_BUTTON_LOCATOR=(By.XPATH,'//*[@id="subscribe"]')
    SUCCESS_MESSAGE_LOCATOR=(By.XPATH,'//*[@id="success-subscribe"]/div')
    
    FULL_FLEGED_TEXT_LOCATOR=(By.XPATH,"//h2[contains(text(),'Full-Fledged practice website')]")
     
    def verify_subscription_text(self):
        self.scroll_to_bottom()
        return self.find(self.SUBSCRIPTION_TEXT_LOCATOR).text
    
    def enter_email(self,email):
        self.enter_value(self.EMAIL_ADD_LOCATOR,email)
        
    def click_arrow_button(self):
        self.click(self.ARROW_BUTTON_LOCATOR)
        
    def verify_subscription_success_message(self):
        return self.find(self.SUCCESS_MESSAGE_LOCATOR).text
    
    def verify_full_feleged_text(self):
        self.scroll_to_top()
        el=self.find(self.FULL_FLEGED_TEXT_LOCATOR)
        return el.text