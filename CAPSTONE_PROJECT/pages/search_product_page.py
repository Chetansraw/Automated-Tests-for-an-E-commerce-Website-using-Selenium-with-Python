from base.base_page import BasePage
from selenium.webdriver.common.by import By
import time

class SearchProductPage(BasePage):
    PRODUCT_BUTTON_LOCATOR=(By.XPATH,'//*[@id="header"]/div/div/div/div[2]/div/ul/li[2]/a')
    ALL_PRODUCT_PAGE_LOCATOR=(By.XPATH,'/html/body/section[2]/div/div/div[2]/div/h2')
    SEARCH_INPUT_PRODUCT_LOCATOR=(By.XPATH,'//*[@id="search_product"]')
    SEARCH_BUTTON_LOCATOR=(By.XPATH,'//*[@id="submit_search"]')
    SEARCHED_PRODUCT_LOCATOR=(By.XPATH,'/html/body/section[2]/div/div/div[2]/div/h2')
    SEARCH_PRODUCT_LOCATOR=(By.XPATH,'/html/body/section[2]/div/div/div[2]/div/div[2]')
    
    ADD_PRODUCT_TOCART_LOCATOR=(By.XPATH,"//a[@data-product-id='3']")
    ADD_PRODUCT2_TOCART_LOCATOR=(By.XPATH,"//a[@data-product-id='4']")
    ADD_PRODUCT3_TOCART_LOCATOR=(By.XPATH,"//a[@data-product-id='16']")
    
    CONTINE_SHOPPING_LOCATOR=(By.XPATH,'//*[@id="cartModal"]/div/div/div[3]/button')
    CART_PRODUCT_LOCATOR=(By.XPATH,"//tr[@id='product-3' or @id ='product-4' or @id= 'product-16']")
    
    CART_BUTTON_LOCATOR=(By.XPATH,'//*[@id="header"]/div/div/div/div[2]/div/ul/li[3]/a')
    
    CROSS_BUTTON_LOCATOR = (By.XPATH, "//a[@class='cart_quantity_delete']")

    CART_EMPTY_LOCATOR=(By.XPATH,'//*[@id="empty_cart"]/p')
    
    AGAIN_CART_PRODUCT_LOCATOR=(By.XPATH,"//tr[@id='product-3' or @id ='product-4' or @id= 'product-16']")
    
    def click_product_button(self):
        self.click(self.PRODUCT_BUTTON_LOCATOR)
        
    def verify_all_product_page(self):
        return self.find(self.ALL_PRODUCT_PAGE_LOCATOR).text
        
    def enter_product_name(self,name):
        self.scroll_by()
        self.enter_value(self.SEARCH_INPUT_PRODUCT_LOCATOR,name)
        
    def click_search_button(self):
        self.click(self.SEARCH_BUTTON_LOCATOR)
    
    def verify_searched_product(self):
        self.scroll_by()
        return self.find(self.SEARCHED_PRODUCT_LOCATOR).text
        
    def verify_search_product(self):
        self.scroll_by()      
        return self.find(self.SEARCH_PRODUCT_LOCATOR).is_displayed()
    
    def click_product1_add_to_cart(self):
        self.scroll_by_element(self.ADD_PRODUCT_TOCART_LOCATOR)
        el=self.find(self.ADD_PRODUCT_TOCART_LOCATOR)
        el.click()
    
    def click_product2_add_to_cart(self):
        self.click(self.ADD_PRODUCT2_TOCART_LOCATOR)

    def click_product3_add_to_cart(self):
        self.click(self.ADD_PRODUCT3_TOCART_LOCATOR)
        
    def click_continue_shopping(self):
        self.click(self.CONTINE_SHOPPING_LOCATOR)
        
    def click_cart_button(self):
        el=self.find(self.CART_BUTTON_LOCATOR)
        el.click()
        
    def verify_cart_product(self):
        element= self.find_all_element(self.CART_PRODUCT_LOCATOR)
        return len(element)>0
    
    def click_cross_button(self):
        self.click(self.CROSS_BUTTON_LOCATOR)
        
    def click_cross_all_product(self):
        cross=self.find_all_element(self.CROSS_BUTTON_LOCATOR)
        for c in cross:
            c.click()
            time.sleep(2)
    def verify_cart_empty(self):
        return self.get_text(self.CART_EMPTY_LOCATOR)
    
    def verify_again_cart_product(self):
        el= self.find_all_element(self.AGAIN_CART_PRODUCT_LOCATOR)
        return len(el)>0