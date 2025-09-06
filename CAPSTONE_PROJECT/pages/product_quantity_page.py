from base.base_page import BasePage
from selenium.webdriver.common.by import By

class ProductQuantityPage(BasePage):
    VIEW_PRODUCT_BUTTON=(By.XPATH,'/html/body/section[2]/div/div/div[2]/div/div[2]/div/div[2]/ul/li/a')
    PRODUCT_DETAIL_LOCATOR=(By.XPATH,'/html/body/section/div/div/div[2]/div[2]/div[2]/div/h2')
    QUANTITY_LOCATOR=(By.XPATH,'//*[@id="quantity"]')
    ADD_TO_CART_BUTTON_LOCATOR=(By.XPATH,'/html/body/section/div/div/div[2]/div[2]/div[2]/div/span/button')
    VIEW_CART_BUTTON_LOCATOR=(By.XPATH,'//*[@id="cartModal"]/div/div/div[2]/p[2]/a/u')
    
    CART_PRODUCT_NAME_LOCATOR=(By.XPATH,'//*[@id="product-1"]/td[2]/h4/a')
    CART_PRODUCT_QUANTITY_LOCATOR=(By.XPATH,'//*[@id="product-1"]/td[4]')
    
    def click_view_product_button(self):
        self.scroll_by()
        el=self.find(self.VIEW_PRODUCT_BUTTON)
        el.click()
        
    def verify_product_detail(self):
        return self.find(self.PRODUCT_DETAIL_LOCATOR).is_displayed()
    
    def increase_quantity(self,quantity):
        self.enter_value(self.QUANTITY_LOCATOR,quantity)
        
    def click_add_to_cart_button(self):
        self.scroll_by()
        el=self.find(self.ADD_TO_CART_BUTTON_LOCATOR)
        el.click()
        
    def click_view_cart_button(self):
        self.click(self.VIEW_CART_BUTTON_LOCATOR)
        
    def verify_cart_product_name(self):
        return self.find(self.CART_PRODUCT_NAME_LOCATOR).text
    
    def verify_product_quantity(self):
        return self.find(self.CART_PRODUCT_QUANTITY_LOCATOR).text