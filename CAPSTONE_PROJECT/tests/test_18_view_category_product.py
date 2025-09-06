from pages.category_page import CategoriesPage
import pytest
import time 

@pytest.mark.usefixtures("init_driver")
class TestViewCategory:
    def test_view_category_product(self):
        category=CategoriesPage(self.driver)
        verify_category=category.verify_categories_left_side_bar()
        assert verify_category is True
        print("Verifyed that categories are visible on left side bar successfully")
        
        category.click_women_category()
        category.click_dress()
        verify_womencategory_page=category.verify_women_category_page()
        assert verify_womencategory_page in "WOMEN - DRESS PRODUCTS"
        print("Verifyed that category page is displayed and confirm text 'WOMEN - DRESS PRODUCTS' successfully")
        
        time.sleep(3)
        category.click_men_category()
        category.click_tshirt()
        verify_mencategory_page=category.verify_men_category_page()
        assert verify_mencategory_page in "MEN - TSHIRTS PRODUCTS"
        print("verifyed  that category page is displayed and confirm text 'MEN - DRESS PRODUCTS' successfully ")        