
from pages.product_page import ProductPage
from pages.home_page import HomePage
import  pytest

@pytest.mark.usefixtures("init_driver")

class TestProductPage:
    def test_productpage(self):
        home=HomePage(self.driver)
        home.home_page()
        title=self.driver.title
        assert title == 'Automation Exercise'
        print("verifyed home page")
        product=ProductPage(self.driver)
        product.click_product_button()
        
        verify_product_page=product.verify_all_products_text()
        assert 'ALL PRODUCTS' in verify_product_page
        print("verifyed product page")
        assert product.verify_product_list() is True
        print("verifyed product list")

        product.click_view_first_product()
        
        print(" User is landed to product detail page")
        
        verify_productname=product.verify_product_name()
        assert 'Blue Top' in verify_productname
        print("verifyed product name")
        verify_category=product.verify_category()
        assert 'Category: Women > Tops'in verify_category
        print("verifyed category")
        verify_price=product.verify_price()
        assert 'Rs. 500' in verify_price
        print("verifyed price")
        verify_availabilty=product.verify_availability()
        assert 'Availability: In Stock' in verify_availabilty
        print("verifyed availabilty")
        verify_condition=product.verify_condition()
        assert 'Condition: New' in verify_condition
        print("verifyed condition")
        verify_brand=product.verify_Brand()
        assert 'Brand: Polo' in verify_brand
        print("verifyed brand")
        



                