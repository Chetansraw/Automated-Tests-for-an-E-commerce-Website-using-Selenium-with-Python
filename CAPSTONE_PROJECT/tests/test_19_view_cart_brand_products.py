from pages.brands_page import BrandPage
import pytest

@pytest.mark.usefixtures("init_driver")
class TestBrandProduct:
    def test_view_cart_brand_product(self):
        brand=BrandPage(self.driver)
        brand.click_product_button()
        
        verify_brand=brand.verify_brands_left_side_bar()
        assert verify_brand is True
        print("Verifyed that Brands are visible on left side bar successfully")
        
        brand.click_first_brand()
        
        verify_first_brand_title=brand.verify_first_brand_page()
        assert verify_first_brand_title in "BRAND - MADAME PRODUCTS"
        print("Verifyed user navigated to first brand page sucessfully")
        
        verify_first_product=brand.verify_first_brand_product()
        assert verify_first_product is True    
        print("Verifyed user navigayed to brand products are dispalyed successfully")
        
        brand.click_second_brand()
        
        verify_second_brand_title=brand.verify_second_brand_page()
        assert verify_second_brand_title in "BRAND - BABYHUG PRODUCTS"
        print("Verifyed that user navigated to second brand page sucessfully")
        
        verify_second_product=brand.verify_second_brand_product()
        assert verify_second_product is True
        print("Verifyed user navigated to brand products are displayed successfully")