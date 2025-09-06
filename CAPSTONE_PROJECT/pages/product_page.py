from base.base_page import BasePage
from selenium.webdriver.common.by import By

class ProductPage(BasePage):
    PRODUCT_BUTTON_LOCATOR=(By.XPATH,'//*[@id="header"]/div/div/div/div[2]/div/ul/li[2]/a')
    ALL_PRODUCTS_TEXT_LOCATOR=(By.XPATH,'/html/body/section[2]/div/div/div[2]/div')
    PRODUCT_LIST_LOCATOR = (By.CSS_SELECTOR, ".features_items")

    VIEW_FIRST_PRODUCT_LOCATOR=(By.XPATH,'/html/body/section[2]/div/div/div[2]/div/div[2]/div/div[2]/ul/li/a')
    PRODUCT_DETAIL_PAGE_LOCATOR=(By.XPATH,'/html/body/section/div/div/div[2]/div[2]')
    
    PRODUCT_NAME_LOCATOR=(By.XPATH,'/html/body/section/div/div/div[2]/div[2]/div[2]/div/h2')
    CATEGORY_LOCATOR=(By.XPATH,'/html/body/section/div/div/div[2]/div[2]/div[2]/div/p[1]')
    PRICE_LOCATOR=(By.XPATH,'/html/body/section/div/div/div[2]/div[2]/div[2]/div/span/span')
    AVAILABIILITY_LOCATOR=(By.XPATH,'/html/body/section/div/div/div[2]/div[2]/div[2]/div/p[2]')
    CONDITION_LOCATOR=(By.XPATH,'/html/body/section/div/div/div[2]/div[2]/div[2]/div/p[3]')
    BRAND_LOCATOR=(By.XPATH,'/html/body/section/div/div/div[2]/div[2]/div[2]/div/p[4]')
    
    SEARCH_PRODUCT_INPUT_LOCATOR=(By.XPATH,'//*[@id="search_product"]')
    SEARCH_BUTTON_LOCATOR=(By.XPATH,'//*[@id="submit_search"]')
    SEARCHED_PRODUCTS=(By.XPATH,'/html/body/section[2]/div/div/div[2]/div/h2')
    PRODUCT_RELATED_SEARCH=(By.XPATH,'/html/body/section[2]/div/div/div[2]/div')
    

    def click_product_button(self):
        self.click(self.PRODUCT_BUTTON_LOCATOR)
        
    def verify_all_products_text(self):
        return self.find(self.ALL_PRODUCTS_TEXT_LOCATOR).text
    
    def verify_product_list(self):
        return self.find(self.PRODUCT_LIST_LOCATOR).is_displayed()
    
    def click_view_first_product(self):
        self.scroll_by()
        el=self.find(self.VIEW_FIRST_PRODUCT_LOCATOR)
        el.click()
        
    def verify_product_name(self):
        return self.find(self.PRODUCT_NAME_LOCATOR).text
    
    def verify_category(self):
        return self.find(self.CATEGORY_LOCATOR).text
    
    def verify_price(self):
        return self.find(self.PRICE_LOCATOR).text
    
    def verify_availability(self):
        return self.find(self.AVAILABIILITY_LOCATOR).text
    
    def verify_condition(self):
        return self.find(self.CONDITION_LOCATOR).text
    
    def verify_Brand(self):
        return self.find(self.BRAND_LOCATOR).text
    
        
    def search_product(self,product_name):
         self.enter_value(self.SEARCH_PRODUCT_INPUT_LOCATOR,product_name)
    
    def search_button(self):
        self.click(self.SEARCH_BUTTON_LOCATOR)
        
    def verify_search_product(self):
        return self.find(self.SEARCHED_PRODUCTS).text
    
    def verify_product_related_search(self):
        return self.find(self.PRODUCT_RELATED_SEARCH).is_displayed()