from base.base_page import BasePage
from selenium.webdriver.common.by import By

class RecommendedItemsPage(BasePage):
    RECOMMENDED_ITEMS_TITLE_LOCATOR = (By.XPATH, "//h2[text()='recommended items']")
   
    ADD_TO_CART_LOCATOR = (By.XPATH, "//*[@id='recommended-item-carousel']//a[@data-product-id='1']")
    VIEW_CART_LOCATOR = (By.XPATH, '//*[@id="cartModal"]/div/div/div[2]/p[2]/a')
    PRODUCT_DISPLAY_LOCATOR = (By.XPATH, "//tr[starts-with(@id,'product-')]")

    def verify_recommended_items_title(self):
        self.scroll_by()
        return self.find(self.RECOMMENDED_ITEMS_TITLE_LOCATOR).text

    def click_add_to_cart(self):
        self.scroll_by_element(self.ADD_TO_CART_LOCATOR)
        el=self.find(self.ADD_TO_CART_LOCATOR)
        el.click()
        
    def click_view_cart(self):
        view=self.find(self.VIEW_CART_LOCATOR)
        view.click()
        
    def verify_product_display(self):
        products = self.find_all_element(self.PRODUCT_DISPLAY_LOCATOR)
        return len(products) > 0
