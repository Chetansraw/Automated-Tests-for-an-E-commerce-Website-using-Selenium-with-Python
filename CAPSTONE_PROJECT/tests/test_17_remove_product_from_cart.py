from pages.home_page import HomePage
from pages.remove_product_from_cart_page import RemoveProductCartPage
import pytest

@pytest.mark.usefixtures("init_driver")
class TestRemoveProduct:
    def test_remover_product(self):
        home=HomePage(self.driver)
        home.home_page()
        title=self.driver.title
        assert title =='Automation Exercise'
        print("Verifyed home page successfully")
        
        remove=RemoveProductCartPage(self.driver)
        remove.click_add_to_cart()
        remove.click_continue_shopping()
        remove.click_cart_button()
        verify_cart=remove.verify_cart_page()
        assert 'Shopping Cart' in verify_cart
        print("Verifyed cart page successfully")
        
        remove.click_cross_button()
        verify_productremoved=remove.verify_product_removed()
        assert 'Cart is empty!' in verify_productremoved
        print("Verifyed that product is removed from the cart successfully")