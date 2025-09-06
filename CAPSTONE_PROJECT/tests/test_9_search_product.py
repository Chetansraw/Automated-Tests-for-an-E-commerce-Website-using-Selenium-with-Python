from pages.home_page import HomePage
from pages.product_page import ProductPage
import pytest

@pytest.mark.usefixtures("init_driver")
class TestSearchProduct:
    def test_search_product(self):
        home=HomePage(self.driver)
        home.home_page()
        title=self.driver.title
        assert 'Automation Exercise' ==title
        print("Verifyed home page")
        
        product=ProductPage(self.driver)
        product.click_product_button()
        
        verify_product_page=product.verify_all_products_text()
        assert 'ALL PRODUCTS' in verify_product_page
        print("verifyed product page")
        
        product.search_product('Blue Top')
        product.search_button()
        verify_search=product.verify_search_product()
        assert 'SEARCHED PRODUCTS' in verify_search
        print("verifyed search product")
        
        verify_all_product=product.verify_product_related_search()
        assert verify_all_product is True
        print("Verifyed all the products related to search are visible")

        