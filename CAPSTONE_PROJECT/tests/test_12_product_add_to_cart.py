from pages.home_page import HomePage
from pages.product_add_to_cart_page import CartPage
import pytest

@pytest.mark.usefixtures("init_driver")
class TestCartPage:
    def test_add_to_cart(self):
        home=HomePage(self.driver)
        home.home_page()
        title=self.driver.title
        assert title=="Automation Exercise"
        print("Verifyed home page successfully")
        
        cart=CartPage(self.driver)
        cart.click_product_button()
        cart.first_product_click()
        cart.continue_shopping()
        
        cart.second_product_click()
        cart.click_view_cart()
        
        verify_both_product=cart.verify_products()
        assert verify_both_product
        print("Verifyed both products successfully")
        
        verify_first_prod_price=cart.verify_first_product_price()
        assert verify_first_prod_price in 'Rs. 500'
        print("Verifyed first product price successfully")
        
        verify_first_prod_quantity=cart.verify_first_product_quantity()
        assert verify_first_prod_quantity in '1'
        print("Verifyed first product quantity successfully")
        
        verify_first_prod_total_price=cart.verify_first_product_total_price()
        assert verify_first_prod_total_price in 'Rs. 500'
        print("Verifyed total price successfully")
        
        verify_second_prod_price=cart.verify_second_product_price()
        assert verify_second_prod_price in 'Rs. 400'
        print("Verifyed second product quantity successfully ")
        
        verify_second_prod_quantity=cart.verify_first_product_quantity()
        assert verify_second_prod_quantity in '1'
        print("Verifyed second product quantity successfully")
        
        verify_second_prod_total_price=cart.verify_second_product_total_price()
        assert verify_second_prod_total_price in 'Rs. 400'
        print("Verifyed second product total price successfully")
        
        
        