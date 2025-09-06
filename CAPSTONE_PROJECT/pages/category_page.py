from base.base_page import BasePage
from selenium.webdriver.common.by import By

class CategoriesPage(BasePage):
    CATEGORIES_LEFT_SIDE_BAR_LOCATOR=(By.XPATH,'//*[@id="accordian"]')
    WOMEN_CATEGORY_LOCATOR=(By.XPATH,'//*[@id="accordian"]/div[1]/div[1]/h4/a')
    DRESS_LOCATOR=(By.XPATH,'//*[@id="Women"]/div/ul/li[1]/a')
    WOMEN_CATEGORY_PAGE_LOCATOR=(By.XPATH,'/html/body/section/div/div[2]/div[2]/div/h2')
    
    MEN_CATEGORY_LOCATOR=(By.XPATH,'//*[@id="accordian"]/div[2]/div[1]/h4/a')
    TSHIRT_LOCATOR=(By.XPATH,'//*[@id="Men"]/div/ul/li[1]/a')
    MEN_CATEGORY_PAGE_LOCATOR=(By.XPATH,'/html/body/section/div/div[2]/div[2]/div/h2')
    
    def verify_categories_left_side_bar(self):
        self.scroll_by()
        return self.find(self.CATEGORIES_LEFT_SIDE_BAR_LOCATOR).is_displayed()
    
    def click_women_category(self):
        self.scroll_by()
        self.click(self.WOMEN_CATEGORY_LOCATOR)
        
    def click_dress(self):
        self.click(self.DRESS_LOCATOR)
    
    def verify_women_category_page(self):
        return self.get_text(self.WOMEN_CATEGORY_LOCATOR)
    
    def click_men_category(self):
        self.click(self.MEN_CATEGORY_LOCATOR)
    
    def click_tshirt(self):
        self.click(self.TSHIRT_LOCATOR)
        
    def verify_men_category_page(self):
        return self.get_text(self.MEN_CATEGORY_PAGE_LOCATOR)
    
    
    
    