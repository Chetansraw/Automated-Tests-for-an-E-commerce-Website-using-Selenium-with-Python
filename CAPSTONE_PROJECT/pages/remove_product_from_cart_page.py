from base.base_page import BasePage
from selenium.webdriver.common.by import By

class RemoveProductCartPage(BasePage):
    ADD_TO_CART_LOCATOR=(By.XPATH,'/html/body/section[2]/div/div/div[2]/div[1]/div[2]/div/div[1]/div[1]/a')
    CONTINUE_SHOPPING_LOCATOR=(By.XPATH,'//*[@id="cartModal"]/div/div/div[3]/button')
    CART_BUTTON_LOCATOR=(By.XPATH,'//*[@id="header"]/div/div/div/div[2]/div/ul/li[3]/a')
    SHOPPING_CART_LOCATOR=(By.XPATH,'//*[@id="cart_items"]/div/div[1]/ol/li[2]')
    CROSS_BUTTON_LOCATOR=(By.XPATH,'//*[@id="product-1"]/td[6]/a')
    EMPTY_CART_LOCATOR=(By.XPATH,'//*[@id="empty_cart"]/p/b')
    
    def click_add_to_cart(self):
        self.scroll_by()
        el=self.find(self.ADD_TO_CART_LOCATOR)
        el.click()        
    def click_continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING_LOCATOR)
        
    def click_cart_button(self):
        self.click(self.CART_BUTTON_LOCATOR)
        
    def verify_cart_page(self):
        return self.find(self.SHOPPING_CART_LOCATOR).text
    
    def click_cross_button(self):
        self.click(self.CROSS_BUTTON_LOCATOR)
        
    def verify_product_removed(self):
        return self.get_text(self.EMPTY_CART_LOCATOR)