from base.base_page import BasePage
from selenium.webdriver.common.by import By

class CheckoutPage(BasePage):
    ADD_PRODUCT_TO_CART_LOCATOR=(By.XPATH,"//a[@data-product-id='1']")
    CONTINUE_SHOPPING_LOCATOR=(By.XPATH,'//*[@id="cartModal"]/div/div/div[3]/button')
    CART_BUTTON_LOCATOR=(By.XPATH,'//*[@id="header"]/div/div/div/div[2]/div/ul/li[3]/a')
    SHOPPING_CART_LOCATOR=(By.XPATH,'//*[@id="cart_items"]/div/div[1]/ol/li[2]')
    PROCEED_CHECKOUT_BUTTON_LOCATOR=(By.XPATH,'//*[@id="do_action"]/div[1]/div/div/a')
    
    REGISTER_LOGIN_BUTTON_LOCATOR=(By.XPATH,'//*[@id="checkoutModal"]/div/div/div[2]/p[2]/a')
    
    ADDRESS_DETAILS_LOCATOR=(By.XPATH,'//*[@id="cart_items"]/div/div[2]/h2')
    REVIEW_YOUR_ORDER_LOCATOR=(By.XPATH,'//*[@id="cart_items"]/div/div[4]/h2')
    COMMENT_ARES_LOCATOR=(By.XPATH,'//*[@id="ordermsg"]/textarea')
    PLACE_ORDER_BUTTON_LOCATOR=(By.XPATH,'//*[@id="cart_items"]/div/div[7]/a')
    
    NAME_ON_CARD_LOCATOR=(By.XPATH,'//*[@id="payment-form"]/div[1]/div/input')
    CARD_NUMBER_LOCATOR=(By.XPATH,'//*[@id="payment-form"]/div[2]/div/input')
    CVC_LOCATOR=(By.XPATH,'//*[@id="payment-form"]/div[3]/div[1]/input')
    EXPIRY_MONTH_LOCATOR=(By.XPATH,'//*[@id="payment-form"]/div[3]/div[2]/input')
    EXPIRTY_YEAR_LOCATOR=(By.XPATH,'//*[@id="payment-form"]/div[3]/div[3]/input')
    PAY_CONFIRM_ORDER_BUTTON_LOCATOR=(By.XPATH,'//*[@id="submit"]')
    ORDER_PLACED_MSG_LOCATOR=(By.XPATH,'//*[@id="form"]/div/div/div/p')
    
    CART_PAGE_LOCATOR=(By.XPATH,'//*[@id="cart_items"]/div')
    DOWNLOAD_INVOICE_LOCATOR=(By.XPATH,"//a[text()='Download Invoice']")
    CONTINUE_LOCATOR=(By.XPATH,"//a[@data-qa='continue-button']")
    
    def click_add_product_to_cart(self):
        self.scroll_by()
        el=self.find(self.ADD_PRODUCT_TO_CART_LOCATOR)
        el.click()
        
    def click_contine_shopping(self):
        self.click(self.CONTINUE_SHOPPING_LOCATOR)
        
    def click_cart_button(self):
        self.click(self.CART_BUTTON_LOCATOR)
        
    def verify_cart_page(self):
        return self.find(self.SHOPPING_CART_LOCATOR).text
    
    def verify_cart(self):
        return self.find(self.CART_PAGE_LOCATOR).is_displayed()
    
    def click_proceed_checkout_button(self):
        self.click(self.PROCEED_CHECKOUT_BUTTON_LOCATOR)
        
    def clcick_register_login_button(self):
        self.click(self.REGISTER_LOGIN_BUTTON_LOCATOR)
        
    def verify_address_details(self):
        self.scroll_by()
        return self.find(self.ADDRESS_DETAILS_LOCATOR).text

    def verify_review_your_order(self):
        self.scroll_by()
        return self.find(self.REVIEW_YOUR_ORDER_LOCATOR).text
    
    def enter_comment(self,comment):
        self.scroll_by()
        self.enter_value(self.COMMENT_ARES_LOCATOR,comment)
        
    def click_place_order_button(self):
        self.click(self.PLACE_ORDER_BUTTON_LOCATOR)
        
    def enter_payment_details(self,name,card_number,cvc,exp_month,exp_year):
        self.enter_value(self.NAME_ON_CARD_LOCATOR,name)
        self.enter_value(self.CARD_NUMBER_LOCATOR,card_number)
        self.enter_value(self.CVC_LOCATOR,cvc)
        self.enter_value(self.EXPIRY_MONTH_LOCATOR,exp_month)
        self.enter_value(self.EXPIRTY_YEAR_LOCATOR,exp_year)
        
    def click_pay_confirm_order_button(self):
        self.scroll_to_bottom()
        
        self.click(self.PAY_CONFIRM_ORDER_BUTTON_LOCATOR)
        
    def verify_succes_msg(self):
        return self.find(self.ORDER_PLACED_MSG_LOCATOR).text    
    
    def click_download_invoice(self):
        self.click(self.DOWNLOAD_INVOICE_LOCATOR)
        
    def click_continue(self):
        self.click(self.CONTINUE_LOCATOR)