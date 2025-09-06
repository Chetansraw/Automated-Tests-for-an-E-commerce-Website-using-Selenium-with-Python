from base.base_page import BasePage
from selenium.webdriver.common.by import By

class CasePage(BasePage):
    TEST_CASE_BUTTON_LOCATOR=(By.XPATH,'//*[@id="header"]/div/div/div/div[2]/div/ul/li[5]/a')
    TEST_CASES_TEXT_LOCATOR=(By.XPATH,'//*[@id="form"]/div/div[1]/div/h2/b')
    
    def click_test_case_button(self):
        self.click(self.TEST_CASE_BUTTON_LOCATOR)
        
    def verify_test_case_text(self):
        return self.find(self.TEST_CASES_TEXT_LOCATOR).text