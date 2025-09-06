from pages.recommended_items_page import RecommendedItemsPage
import pytest
import time
@pytest.mark.usefixtures("init_driver")
class TestRecommendedItemsPage:
    def test_recommended_item(self):
        recommended=RecommendedItemsPage(self.driver)
        verify_recom=recommended.verify_recommended_items_title()
        assert 'RECOMMENDED ITEMS' in verify_recom
        print("Verifyed Recommended Items Title successfully")
        
        recommended.click_add_to_cart()
        time.sleep(2)
        recommended.click_view_cart()
        verify_product=recommended.verify_product_display()
        assert verify_product is True
        print("Verifyed Product Display successfully")