from playwright.sync_api import Page
from pages.home_page import homepage

def test_home_page(page:Page):
        
    homee_page=homepage(page)
    homee_page.check_homepage()
        
    page.goto("https://chipsafetymanager.tech/")
    homee_page.check_homepage()
    
        