from base.base_page import BasePage
from selenium.webdriver.common.by import By

class BrandPage(BasePage):
    PRODUCT_BUTTON_LOCATOR=(By.XPATH,'//*[@id="header"]/div/div/div/div[2]/div/ul/li[2]/a')
    
    BRANDS_LEFT_SIDE_BAR_LOCATOR=(By.XPATH,'/html/body/section[2]/div/div/div[1]/div/div[3]')
    
    FIRST_BRAND_NAME_LOCATOR=(By.XPATH,"// a[@href='/brand_products/Madame']")
    FIRST_BRAND_PRODUCT_TITLE_LOCATOR=(By.XPATH,'/html/body/section/div/div[2]/div[2]/div/h2')
    FIRST_BRAND_PRODUCT_LOCATOR=(By.XPATH,'/html/body/section/div/div[2]/div[2]/div')
    
    SECOND_BRAND_NAME_LOCATOR=(By.XPATH,'/html/body/section/div/div[2]/div[1]/div[1]/div[2]/div/ul/li[5]/a')
    SECOND_BRAND_PRODUCT_TITLE_LOCATOR=(By.XPATH,'/html/body/section/div/div[2]/div[2]/div/h2')
    SECOND_BRAND_PRODUCT_LOCATOR=(By.XPATH,'/html/body/section/div/div[2]/div[2]/div')
    
    def click_product_button(self):
        self.click(self.PRODUCT_BUTTON_LOCATOR)
        
    def verify_brands_left_side_bar(self):
        self.scroll_by()
        return self.find(self.BRANDS_LEFT_SIDE_BAR_LOCATOR).is_displayed()
    
    def click_first_brand(self):
        self.click(self.FIRST_BRAND_NAME_LOCATOR)
        
    def verify_first_brand_page(self):
        return self.get_text(self.FIRST_BRAND_PRODUCT_TITLE_LOCATOR)
        
    def verify_first_brand_product(self):
        return  self.find(self.FIRST_BRAND_PRODUCT_LOCATOR).is_displayed()
    
    def click_second_brand(self):
        self.click(self.SECOND_BRAND_NAME_LOCATOR)
        
    def verify_second_brand_page(self):
        return self.get_text(self.SECOND_BRAND_PRODUCT_TITLE_LOCATOR)
    
    def verify_second_brand_product(self):
        return self.find(self.SECOND_BRAND_PRODUCT_LOCATOR).is_displayed()    
       
    