from base.base_page import BasePage
from selenium.webdriver.common.by import By

class AddressDetailsPage(BasePage):
    ADD_PRODUCT_LOCATOR=(By.XPATH,'//a[@data-product-id="1"]')
    
    CONTINUE_SHOPPING_LOCATOR=(By.XPATH,"//button[text()='Continue Shopping']")
    CART_BUTTON_LOCATOR=(By.XPATH,'//*[@id="header"]/div/div/div/div[2]/div/ul/li[3]/a')
    CART_LOCATOR=(By.XPATH,'//*[@id="cart_items"]/div')
    PROCEE_CHECKOUT_LOCATOR=(By.XPATH,'//*[@id="do_action"]/div[1]/div/div/a')
    DELIVERY_ADDRESS_LOCATOR=(By.XPATH,'//*[@id="address_delivery"]')
    BILLING_ADDRESS_LOCATOR=(By.XPATH,'//*[@id="address_invoice"]')
    
    def click_add_to_product(self):
        self.scroll_by()
        el=self.find(self.ADD_PRODUCT_LOCATOR)
        el.click()
        
    def click_cointine_shopping(self):
        self.click(self.CONTINUE_SHOPPING_LOCATOR)
        
    def click_cart_button(self):
        self.click(self.CART_BUTTON_LOCATOR)
        
    def verify_cart_page(self):
        return self.find(self.CART_LOCATOR).is_displayed()
    
    def click_checkout(self):
        self.click(self.PROCEE_CHECKOUT_LOCATOR)
        
    def verify_delivery_address(self):
        return self.find(self.DELIVERY_ADDRESS_LOCATOR).text
    
    def verify_billing_address(self):
        return self.find(self.BILLING_ADDRESS_LOCATOR).text
    
    
    