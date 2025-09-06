from base.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

class CartPage(BasePage):
    PRODUCT_BUTTON_LOCATOR=(By.XPATH,'//*[@id="header"]/div/div/div/div[2]/div/ul/li[2]/a')
    FIRST_PRODUCT_LOCATOR=(By.XPATH,'/html/body/section[2]/div/div/div[2]/div/div[2]/div/div[1]/div[1]/a')
    SECOND_PRODUCT_LOCATOR=(By.XPATH,'/html/body/section[2]/div/div/div[2]/div/div[3]/div/div[1]/div[1]/a')
    CONTINUE_SHOPPING_LOCATOR=(By.XPATH,'//*[@id="cartModal"]/div/div/div[3]/button')
    VIEW_CART_LOCATOR=(By.XPATH,'//*[@id="cartModal"]/div/div/div[2]/p[2]')
    
    CART_PRODUCTS_LOCATOR=(By.XPATH,'//*[@id="cart_info"]')
    FIRST_PRODUCT_PRICE_LOCATOR=(By.XPATH,'//*[@id="product-1"]/td[3]')
    SECOND_PRODUCT_PRICE_LOCATOR=(By.XPATH,'//*[@id="product-2"]/td[3]')
    FIRST_PRODUCT_QUANTITY_LOCATOR=(By.XPATH,'//*[@id="product-1"]/td[4]')
    SECOND_PRODUCT_QUANTITY_LOCATOR=(By.XPATH,'//*[@id="product-2"]/td[4]')
    FIRST_PRODUCT_TOTAL_PRICE_LOCATOR=(By.XPATH,'//*[@id="product-1"]/td[5]')
    SECOND_PRODUCT_TOTAL_PRICE_LOCATOR=(By.XPATH,'//*[@id="product-2"]/td[5]')
    
    def click_product_button(self):
        self.click(self.PRODUCT_BUTTON_LOCATOR)
        
    def first_product_click(self):
        self.scroll_by()
        self.hover(self.FIRST_PRODUCT_LOCATOR)
        self.click(self.FIRST_PRODUCT_LOCATOR)
        
    def second_product_click(self):
        self.hover(self.SECOND_PRODUCT_LOCATOR)
        self.click(self.SECOND_PRODUCT_LOCATOR)
        
            
    def continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING_LOCATOR)
        
    def click_view_cart(self):
        self.click(self.VIEW_CART_LOCATOR)
        
    def verify_products(self):
        rows =self.find_all_element(self.CART_PRODUCTS_LOCATOR)
        return len(rows)>=1
    
    def verify_first_product_price(self):
        return self.find(self.FIRST_PRODUCT_PRICE_LOCATOR).text
    
    def verify_first_product_quantity(self):
        return self.find(self.FIRST_PRODUCT_QUANTITY_LOCATOR).text
    
    def verify_first_product_total_price(self):
        return self.find(self.FIRST_PRODUCT_TOTAL_PRICE_LOCATOR).text
    
    def verify_second_product_price(self):
        return self.find(self.SECOND_PRODUCT_PRICE_LOCATOR).text
    
    def verify_second_product_quantity(self):
        return self.find(self.SECOND_PRODUCT_QUANTITY_LOCATOR).text
    
    def verify_second_product_total_price(self):
        return self.find(self.SECOND_PRODUCT_TOTAL_PRICE_LOCATOR).text
    
         
           
        
    