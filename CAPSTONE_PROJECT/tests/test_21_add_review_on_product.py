from pages.review_product_page import ReviewPage
import pytest


@pytest.mark.usefixtures("init_driver")
class TestReview:
    def test_add_review_on_product(self):
        review=ReviewPage(self.driver)
        review.click_on_product_button()
            
        verify_product_page=review.verify_product_page_title()
        assert 'ALL PRODUCTS' in verify_product_page
        print("Verifyed user navigated to ALL PRODUCTS page scuccessfully")
        
        review.click_view_product_button()
        verify_review_prod=review.verify_your_review()
        assert 'WRITE YOUR REVIEW' in verify_review_prod
        print("Verifyed user navigated to WRITE YOUR REVIEW page scuccessfully")
        
        review.enter_details('chetan','chetan11sr@gmail.com','this product is good')
        review.click_submit()
        
        verify_msg=review.verify_success_message()
        assert 'Thank you for your review.' in verify_msg
        print("Verifyed success message successfully")   
    