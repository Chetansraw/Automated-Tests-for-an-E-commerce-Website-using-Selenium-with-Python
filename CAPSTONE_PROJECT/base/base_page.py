from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains



class BasePage:
    def __init__(self,driver,timeout=10):
        self.driver=driver
        self.wait=WebDriverWait(self.driver,timeout)
        self.action=ActionChains(self.driver)
    
    def find(self,locator):
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    def find_all_element(self,locator):
        return self.wait.until(EC.visibility_of_all_elements_located(locator))
    
    def click(self,locator):
        element=self.wait.until(EC.element_to_be_clickable(locator))
        self.action.click(element).perform()
        
    def enter_value(self,locator,text):
        element=self.find(locator)
        element.clear()
        element.send_keys(text)
        
    def get_text(self,locator):
        element=self.find(locator)
        return element.text
    
    def scroll_by(self,x=0,y=500):
        self.driver.execute_script(f"window.scrollBy({x},{y})")
        
    def scroll_by_element(self,locator):
        element = self.find(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        
    def scroll_to_bottom(self):
        self.driver.execute_script("window.scrollTo(0,document.body.scrollHeight)")
    
    def scroll_to_top(self):
        self.driver.execute_script("window.scrollTo(0,0)")
        
    def hover(self,locator):
        element=self.find(locator)
        self.action.move_to_element(element).perform()
        
