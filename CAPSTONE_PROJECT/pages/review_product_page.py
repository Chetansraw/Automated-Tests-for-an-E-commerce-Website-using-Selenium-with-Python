from base.base_page import BasePage
from selenium.webdriver.common.by import By

class ReviewPage(BasePage):
    PRODUCT_BUTTON_LOCATOR=(By.XPATH,'//*[@id="header"]/div/div/div/div[2]/div/ul/li[2]/a')
    PRODUCT_PAGE_TITLE_LOCATOR=(By.XPATH,'/html/body/section[2]/div/div/div[2]/div/h2')
    VIEW_PRODUCT__BUTTON_LOCATOR=(By.XPATH,'/html/body/section[2]/div/div/div[2]/div/div[2]/div/div[2]/ul/li/a')
    WRITE_REVIEW_LOCATOR=(By.XPATH,'/html/body/section/div/div/div[2]/div[3]/div[1]/ul/li/a')
    NAME_LOCATOR=(By.XPATH,'//*[@id="name"]')
    EMAIL_LOCATOR=(By.XPATH,'//*[@id="email"]')
    ADD_REVIEW_LOCATOR=(By.XPATH,'//*[@id="review"]')
    SUBMIT_BUTTON_LOCATOR=(By.XPATH,'//*[@id="button-review"]')
    SUCCESS_MESSAGE_LOCATOR=(By.XPATH,'//*[@id="review-section"]/div/div/span')
    
    def click_on_product_button(self):
        el=self.find(self.PRODUCT_BUTTON_LOCATOR)
        el.click()
        
    def verify_product_page_title(self):
        return self.find(self.PRODUCT_PAGE_TITLE_LOCATOR).text
    
    def click_view_product_button(self):
        self.scroll_by()
        self.click(self.VIEW_PRODUCT__BUTTON_LOCATOR)
        
    def verify_your_review(self):
        self.scroll_by()
        return self.find(self.WRITE_REVIEW_LOCATOR).text 
    
    def enter_details(self,name,email,review):
        self.enter_value(self.NAME_LOCATOR,name)
        self.enter_value(self.EMAIL_LOCATOR,email)
        self.enter_value(self.ADD_REVIEW_LOCATOR,review)
        
    def click_submit(self):
        self.click(self.SUBMIT_BUTTON_LOCATOR)
        
    def verify_success_message(self):
        return self.find(self.SUCCESS_MESSAGE_LOCATOR).text
       