from base.base_page import BasePage
from selenium.webdriver.common.by import By

class HomePage(BasePage):
    
    HOME_PAPAGE_LOCATOR=(By.XPATH, '//*[@id="header"]/div/div/div/div[2]/div/ul/li[1]/a')
    ARROW_UP_BUTTON_LOCATOR=(By.XPATH,'//*[@id="scrollUp"]')
    
    FULL_FLEGED_TEXT_LOCATOR=(By.XPATH,"//h2[contains(text(),'Full-Fledged practice website')]")
    
    def home_page(self):
        self.click(self.HOME_PAPAGE_LOCATOR)
        
    def click_arrow_up_button(self):
        self.click(self.ARROW_UP_BUTTON_LOCATOR)    
    
    def verify_full_feleged_text(self):
        el=self.find(self.FULL_FLEGED_TEXT_LOCATOR)
        return el.text