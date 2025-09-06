from pages.home_page import HomePage
from pages.product_quantity_page import ProductQuantityPage
import pytest

@pytest.mark.usefixtures("init_driver")
class TestProductQuantity:
    def test_product_quantity(self):
        home=HomePage(self.driver)
        home.home_page()
        title=self.driver.title
        assert title == "Automation Exercise"
        print("Verifyed home pages successfully")
        
        quantity=ProductQuantityPage(self.driver)
        quantity.click_view_product_button()
        
        verify_product_details=quantity.verify_product_detail()
        assert verify_product_details is True
        print("Verifyed product details page opened successfully")
        
        quantity.increase_quantity('4')
        quantity.click_add_to_cart_button()
        quantity.click_view_cart_button()
        
        verify_product_display=quantity.verify_cart_product_name()
        assert 'Blue Top' in verify_product_display
        print("Verifyed product added to cart successfully")
        
        verify_prod_quantity=quantity.verify_product_quantity() 
        assert verify_prod_quantity == '4'
        print("Verifyed product quantity successfully")
        
