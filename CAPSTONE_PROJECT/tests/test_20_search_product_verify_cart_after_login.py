from pages.search_product_page import SearchProductPage
from pages.login_page import LoginPage
import pytest
import time

@pytest.mark.usefixtures("init_driver")
class TestSearchProduct:
    def test_search_product(self):
        search=SearchProductPage(self.driver)
        search.click_product_button()
        verify_all_prod=search.verify_all_product_page()
        assert 'ALL PRODUCTS' in verify_all_prod
        print("verifyed all product successfully")
        
        search.enter_product_name('Dress')
        search.click_search_button()
        

        verify_searched_prod=search.verify_searched_product()
        assert 'SEARCHED PRODUCTS' in verify_searched_prod
        print("Verifyed SEARCHED PRODUCTS successfully")
        
        verify_product_search=search.verify_search_product()
        assert  verify_product_search is True
        print("Verifyed  that  products related to search are visible successfully")
        
        search.click_product1_add_to_cart()
        search.click_continue_shopping()
        
        search.click_product2_add_to_cart()
        search.click_continue_shopping()
        
        search.click_product3_add_to_cart()
        search.click_continue_shopping()
        
        search.click_cart_button()
        
        verify_cart_prod=search.verify_cart_product()
        assert verify_cart_prod is True
        print("Verifyed that product is visisble to cart successfully")
        
        login=LoginPage(self.driver)
        login.Signup_login_click()
        
        login.login('chetan11sr@gmail.com','Test@123')
        
        search.click_cart_button()
        verify_car_produ=search.verify_again_cart_product()
        assert verify_car_produ is True
        print("Verifyed that product is visisble to cart successfully")
        
        search.click_cross_all_product()
        verify_empty=search.verify_cart_empty()
        assert verify_empty in "Cart is empty! Click here to buy products."
        print("Verifyed that cart is empty successfully")