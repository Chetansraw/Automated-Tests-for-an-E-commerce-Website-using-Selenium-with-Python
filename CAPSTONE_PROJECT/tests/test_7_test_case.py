from pages.test_case_page import CasePage
from pages.home_page import HomePage
import pytest

@pytest.mark.usefixtures("init_driver")

class TestCase:
    def test_testcase(self):
        home=HomePage(self.driver)
        home.home_page()
        title=self.driver.title
        assert 'Automation Exercise' == title
        print("Verifyed the Home Page")
        
        test=CasePage(self.driver)
        test.click_test_case_button()
        verify_test_case=test.verify_test_case_text()
        assert 'TEST CASES' in verify_test_case
        print("Verifyed the Test Case Page")
        